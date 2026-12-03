#### Hop 10. Review, confirm and lock

| # | Part and job | Input | Output | Rule or condition |
|---|---|---|---|---|
| 51 | Review step. Draws the shared wizard review | The components and the form values | A read-only table from the same components: one block per step, hidden fields left out, toggles shown with their children, collections shown as their rows | The visibility transform runs on the components before the table is drawn, so review cannot drift from the form. Edit goes to the edit hook; confirm opens the standalone review page |
| 52 | Confirm gate. Decides whether Confirm is offered | Launch summary, product type, launch id and version, edit flag, whether values changed | Confirm enabled or disabled | Offered only while the BRD intake task is waiting, not after this session submitted, and not when the launch is paused. The BRD edit lock applies when downstream tasks already consumed the BRD; the criteria are defined per product type and the check fails closed when the task list is missing |
| 53 | Standalone review page | Launch id, version, feature id | A read-only review and a Confirm button | Mounts its own config provider (same default versions, page id = feature id) and seeds a form twice (defaults, then saved). Confirm is disabled when edit is not allowed (the business permission check for the edit operation on the client business) or the gate says so |
| 54 | Confirm hook. Builds the submit call | Workflow execution id, task execution id, the built answers | POST submit-launch-input for the BRD intake task | Needs a workflow execution id. Adds three keys: requirements-confirmation-complete = "true", the submitter, and two document links. Task status SUCCESS. The edit flag is set when the version equals the summary's draft version |
| 55 | Gateway and console activity (as hop 3b) | The POST with the launch-id header | The shared submit handler | Exactly one of launch id or wave id |
| 56 | Single-launch submit processor. Saves and publishes | The request | A launch record update and a notification | Reads the record by id and version; validates the client inputs; if the record is inactive and the request is an edit, deactivates the active record and activates this one; writes the record; for an active submit of a non-BRD task also updates the draft; then publishes the task-completion message. A new workflow execution id and task execution id are generated when the edit flag is true. A validation failure returns a validation error and publishes nothing |
| 57 | Event publication | Task id, status code, task status, is-edit-request flag, marketplace code, product type, launch id and version, execution ids, message | One message on the client-input-update SNS topic | One message per submit. No check stops two confirms on the same version from publishing twice |
| 58 | After submit (browser) | Submit result | Cached get-launch-input and get-launch-summary entries invalidated; the BRD intake task marked submitted for this launch and version; navigation to the dashboard with a "requested step" state of onboarding | The dashboard consumes the requested step once |
| 59 | Failure paths | Errors | A validation message; or, for an invalid-input error (the record version moved), the cached components are evicted from session storage and the page shows "Configuration was updated elsewhere - please review again."; anything else gives a retry message | The eviction uses the provider's default versions, not the submit's. Two people editing at once produce a version mismatch, not an overwrite |

#### Hop 10b. Event to workflow: the confirm message completes the intake task

| # | Part and job | Input | Output | Rule or condition |
|---|---|---|---|---|
| 60 | SNS topic to SQS queue. Delivers the message | The submit notification | A queue message | Visibility timeout 180 seconds; retention 14 days; after 3 failed receives the message goes to a dead-letter queue that keeps it 14 days |
| 61 | User-interaction listener Lambda. Reads one message at a time (batch size 1) | The queue message | A parsed notification | Needs launch id, version, task id, status code and a message; a missing one fails the message. Any processing error is rethrown so the message retries and then reaches the dead-letter queue |
| 62 | Event listener. Branches on the edit flag | The notification | An edit preparation (hop 11b), then normal processing | Edit requests are prepared before the task is processed |
| 63 | Processor lookup | Task id | The processor for that task, or the default processor | One processor per task id |
| 64 | Processor setup. Finds the task's execution record | Workflow execution id from the notification, or looked up from the launch id and version; task execution id, or the latest record for the task id | The in-progress task execution record | None |
| 65 | Processor process. Task-specific work | The notification | For the BRD intake task: reads the launch inputs, maps them to business use cases, then writes the acceptance-case ids, test-case ids and the use cases with no test mapping back to the launch record | Runs only when the status code is SUCCESS. A failure inside it is logged and does not stop the next step |
| 66 | Processor post-process. Closes the record | The notification | The task record with status, end time and message | Uses the task status from the message, else converts the status code. Only the fields the listener owns are updated, so a task token stored at the same time is not overwritten |
| 67 | Send task success. Resumes the workflow | The stored task token | A success call to Step Functions, which marks the BRD intake task done and lets the next tasks start | Only when the status is success or skipped. If the token is not stored yet, a metric is emitted and the task executor resumes the workflow when it stores the token |

#### Hop 11. Edit after submit

| # | Part and job | Input | Output | Rule or condition |
|---|---|---|---|---|
| 68 | Edit hook | Edit click on a step | True at once, or a clone call | Returns true at once before submit or when the URL is already on a draft |
| 69 | Clone call | Launch id, active version, operation type feature-adoption edit | PUT clone-launch-input; the draft's launch version | A failure or a response without a version shows an error toast and cancels navigation |
| 70 | Back-end replicator. Makes the draft | The active record | A draft record | Increments the version for that operation type, sets the active flag off, writes the client onboarding version, resets the onboarding-complete flag to "false" if present, sets the adoption status to in progress. Since September 16, 2026 onboarding need not be complete first |
| 71 | Browser. Points the page at the draft | The draft version | URL version = draft; both providers re-seed; summary and launch-input queries invalidated | None |
| 72 | Confirm the draft | Same as hop 10 | Submit with the edit flag true | The back end swaps the active records and the message carries a new workflow execution id |

#### Hop 11b. Edit restart: a confirmed draft starts a new run

| # | Part and job | Input | Output | Rule or condition |
|---|---|---|---|---|
| 73 | Edit request processor. Reads the old workflow record | Launch id | The latest workflow execution record | None |
| 74 | Edit request processor, workflow engine path. Restarts the workflow | Launch id, new version, new workflow execution id, workflow id, marketplace, product type, stage, change number | A new run, with the edited task in the list of nodes to skip | The edited task is the BRD intake, which the client just completed, so it is skipped, not re-run. The old run is replaced by the restart. Whether the new run replays the same pinned graph is decided by the workflow start library (Flow 4) |
| 75 | Edit request processor, legacy path (workflows not on the engine) | The old record | The old record set inactive, status canceled, end time set; a copy of it written with the new version and new execution id | Used only for older workflows |
| 76 | Edit request processor. Cancels what is in flight | Tasks of the old run in progress | Each cancelled by a handler for its task type | Open tickets are resolved and approvals are cancelled (handlers by type: ticket, task tracker, approval, default) |
| 77 | Edit request processor. Inserts the edited task | The notification | An in-progress task record for the edited task | So the normal message processing finds a record to close |
| 78 | Event listener. Continues as in hop 10b | The notification | For an engine-run edit, only the task-specific processing runs; the record updates are done by the engine's own task preprocessor | An error in that processing is logged and not rethrown |

Why re-run the whole workflow on edit: it is the pattern the launch platform already used, so it was known and tested. The cost is that every task re-runs even for one changed answer, and feature owners are told so. Partial re-runs need a dynamic orchestrator, which is future work.

```
Config store editor -> snapshot packages -> service package + S3 refresher
Browser: dashboard -> config provider -> data hook -> GET page components
  -> API gateway -> authorizer -> console activity -> handler
  -> launch read + aggregate -> provider factory -> feature provider -> config-store source
  <- UI component list
Browser: form seed -> configuration step -> build form -> form step -> dynamic form
  -> switch -> input -> form-hook wrapper -> design-system control
  Save    -> save-payload builder -> PATCH update-launch-input -> gateway -> update handler
             -> update processor (validate, merge, write) -> launch-input table
  Confirm -> POST submit-launch-input (BRD intake) -> submit processor -> SNS -> SQS
             -> listener Lambda -> processor -> task record -> Step Functions task success
  Edit    -> PUT clone-launch-input -> draft -> Confirm (edit flag)
             -> listener: restart workflow (skip the BRD intake) + cancel in-flight tasks
```

#### Summary of the rendering path

The page-components API returns a list of UI components. Each says which control to draw, which key it saves to, its options, its rules and when to show it. The browser fetches the list once and caches it for ten minutes. The shared form engine turns each component into a form field. A switch picks the control and draws it with the design system. React Hook Form holds the answers; show and hide rules run again on every answer. On Save the same tree is walked to build what is saved, and hidden fields are saved as "delete" so old answers do not stay. One JSON list therefore decides what the client sees, what is checked and what is saved.

Nine parts of the browser path: fetch and cache; share through context; translate JSON to form fields; fill values in three layers; draw; react to answers; check; save; review, lock and confirm.

Gaps in this path: an unknown component id is dropped silently; the data hook has no static fallback; the wire fields visible-when, non-standard marker, collection definition and width are not mapped from config records.

What the client sees when something goes wrong:

| Case | What the client sees |
|---|---|
| Still loading | A spinner |
| API error | "We couldn't load this configuration. Please refresh and try again." |
| Empty list | "Unable to load the feature configuration..." and a console warning |
| Unknown component id | The field is skipped with no error (known gap) |
| Save fails | A warning toast; the answers stay on the page |

Visibility is checked twice, when drawing and when saving. Drawing decides what the client sees; saving decides what to delete. Both read the same rule from the JSON, so they agree.

Performance of the browser path: the form is built once per config with a memo, the list is cached for 10 minutes and the response is about 1.2 KB. Unit tests exist for each engine part (the field translator, the form builder, the field-rule builder, the hydrate step and the dynamic form component), and the configuration step has its own tests (296 lines in its first code review).

#### Providers behind the page-components API

| Provider | Page ids | Source | Output |
|---|---|---|---|
| Launch BRD provider | One fixed id for the launch BRD | Static JSON in the package, product overrides, compliance fields | Components plus metadata (Flow 1) |
| Feature provider | Every feature id in the BRD table | Config-store BRD table | Components plus metadata (hop 4) |
| Select-systems provider | The select-systems page id | The aggregated launch map | One component whose props carry the task list |
| Payment providers (two) | Two payment page ids from the first version of the API (2025) | Static payment input definitions | A component list for payment inputs. Their internals are not recorded beyond the page kinds |

