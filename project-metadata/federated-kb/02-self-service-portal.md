# Federated KB: self-service portal

The portal is the React/TypeScript part of Federated KB, inside the portal's admin console. Parts shared with the pipeline (data model, queue, workflow, Bedrock, metrics) are in file 01. This file says "see file 01" for them.

## 1. Summary

The pipeline alone was not enough. Without a UI, someone still had to drop files into S3 and set metadata by hand, which is an engineering dependency. The portal lets a non-engineer register a knowledge base, upload documents or connect an S3 bucket, see status, sync and delete, with access control.

It adds a "Knowledge Base" card next to the existing app registry card in the admin console, behind a feature flag. There are four pages: a dashboard listing all knowledge bases, a register form, an add-sources page and a detail page. Files never go through the API. The backend writes the file's row as pending and returns a pre-signed S3 PUT URL that lasts 60 minutes, and the browser uploads straight to S3. The page waits for the uploads, then opens the detail page, while ingestion into Parker, the AI assistant, runs in the background. The detail page shows an upload status and a Parker ingestion status with a Refresh button. A pending upload older than 2 minutes shows as "Upload Failed". A permissions hook hides delete from viewers.

Result: 19 knowledge bases are registered, 2 sources use manual upload (most teams connect an S3 bucket), and a bug bash with 10 testers logged 31 bugs before launch.

## 2. Context and problem

- **Before.** Adding content to Parker meant asking the platform team. No UI existed. Teams with documents in S3 could not connect them.
- **After.** A team does everything in the admin console: register, add sources, check status, sync, delete.
- The admin console is the portal's admin app. It began with one job: the app registry, where a team registers its console into the portal. Knowledge base management became the second card. Building inside it reuses the tenant model, login, navigation and permissions, and gives admins one place for both console registration and knowledge bases.

## 3. Goals, requirements and constraints

**Functional**
- Register a knowledge base (team, name, description, domain, team reference link).
- Add sources: upload files (with tags and a source link) or register a team S3 bucket.
- Show upload and Parker ingestion status per source.
- Sync a bucket on demand. Delete a source.
- Access control: viewers can use the pages, only admins can delete.

**Non-functional**
- Phase 1 speed: ship working pieces, cut Edit.
- Metrics on every API (success, failure, latency) and a dashboard.
- A 95% line-coverage gate on the website.

**Constraints**
- Files must not pass through the API (payload limits, base64 overhead).
- The S3 upload cannot report progress with fetch.
- No server-side per-knowledge-base permission model in phase 1.

**Out of scope:** edit knowledge base (cut after the bug bash), auto-polling, progress bar, upload size limit, per-knowledge-base authorization.

## 4. Users and use cases

| User | Use case |
|---|---|
| Content owner with Can View | Register a knowledge base, upload files, add a bucket, press Sync Now, read status |
| Content owner with Can Delete (admin) | Everything above, plus delete a source |
| Platform engineer | Read the same status to find stuck documents |

Product's first users in mind were finance teams such as tax and accounting. The reason to add a UI was to make Parker useful across the org's domains without the platform team as the bottleneck. Teams learned the tool through simple steps: register, add a source, check status.

## 5. Architecture

| Component | Role | Technology |
|---|---|---|
| Admin console website | Pages: dashboard, register, add sources, detail | React 18, TypeScript, the company's React design system (version 8), hosted as a static site |
| Form handling | Forms and validation | react-hook-form |
| Routing | Pages and permission and flag checks per route | react-router v6 |
| Data hooks | Fetch calls with a TTL cache; no Redux | Small custom hooks, axios as a dependency |
| Permissions hook | Reads tenant permissions Can View and Can Delete | A hook over the portal's permission context |
| Facade | Posts to the knowledge base service | Browser to the portal's routing layer to the service |
| Knowledge base service | Register, update, get, list | Java, Smithy-modeled API |
| Knowledge base table, raw bucket | See file 01 | DynamoDB, S3 |

```
Browser (admin console pages, behind feature flags)
   | register / update / get / list  (alias passed in a request header)
   v
knowledge base service ---> knowledge base table
   | pre-signed PUT url (60 min)
   v
Browser ---- PUT file ----> raw bucket ---- S3 event ----> pipeline (file 01, section 9.1)
Browser <--- get: statuses --- knowledge base table  <--- pipeline writes status
```

The portal talks to the pipeline only through S3 and DynamoDB. Neither calls the other, so they deploy independently.

**Pages (fields, checks and states)**

| Page | Content | Checks and states |
|---|---|---|
| Dashboard | Table of all knowledge bases with columns knowledge base name (a link to the detail page), domain, team, created by and last updated. Every column sorts. Three text filters (knowledge base, domain, team) and a name filter sit above the table. A register button opens the form. Page size comes from a shared list of sizes. | Empty text "no knowledge bases registered yet"; the sort by name failed in the bug bash and is now fixed |
| Register form | Team name, knowledge base name, domain (dropdown), description, team reference link | Letters-only on names, duplicate-name and whitespace checks, Create disabled until valid; a failed call shows an error toast. |
| Add sources: upload tab | File picker, tags (typed as text, split on commas), optional source link, a warning about confidential content | Allowed file types, name characters, duplicate names in one request; toast on error |
| Add sources: S3 tab (second flag) | Bucket name, region selector, description, tags, source link, setup instructions with the bucket policy and key policy template | Bucket name and description required (also on the server) |
| Detail page | Header and sources table (9 columns, 10 or 25 rows per page; see section 6), Refresh button, delete link, Sync Now. For an S3 source the ingestion column shows "Synced N files" or "Pending first sync" and the upload column shows the sync status or an error text. | Missing id redirects to the dashboard; a bad id shows one error; toasts "Sync initiated. This may take a few minutes." and "Source deletion initiated."; "Upload Failed" after 2 minutes pending |

The domain dropdown is the service's domain list (13 values: catalog and pricing, commerce, customer experience, data and analytics, finance automation, marketing, quality assurance, royalty and contracts, accounting, tax, payments, legal, other). It changed after the April bug bash, when the dropdown listed a different set. The nine domains in the adoption metrics are the domains in use, not the full list.

**Environments.** Beta and prod. Beta testing needed a browser extension for flag overrides.

## 6. Data model

The portal shows rows from the knowledge base table (file 01, section 6). The detail page's sources table has these columns: source name, source type, region, tags, upload status, Parker ingestion status, uploaded by, last updated, actions.

- Manual sources carry tags, upload status, ingestion status, source link and upload-requested time.
- S3 sources carry description, bucket name, tags, sync status, last sync time, last sync file count and error message. The bucket region is sent with the add-bucket call and stored on the bucket row, but the get API's bucket branch copies description, name, tags, source link, sync status, last sync time, file count and error message and does not copy the region. The portal reads the region from that response, so the region column always shows a dash (manual rows have no region either).
- A manual source row is created as "pending" before the upload URL is returned, so something always exists to show.
- Upload-requested time drives the 2-minute stale rule.

**Sample document row (words):** source = document plus file name; upload status pending; ingestion status pending; tags "payments, policy"; version 1; upload-requested time now.

## 7. Interfaces

| API | Inputs | Output |
|---|---|---|
| Register knowledge base | Action create/update/delete; team name, knowledge base name, description, domain, source link | Knowledge base id and action created |
| Update knowledge base | Knowledge base id and an action: generate upload URLs (list of files with optional source link and tags), remove source, add S3 bucket, sync S3 bucket | Per-file upload URL, raw-bucket path and expiry; or a status |
| Get knowledge base | Knowledge base id | The header and every source |
| List knowledge bases | none | All knowledge bases |

Auth: the pages need the tenant permission Can View. The service reads the caller's alias from a header set by the routing layer. Inside an API call there is no permission or ownership check.

Server-side checks added later: required-field validation on register (team name, knowledge base name, description, domain and source link must be present, otherwise an invalid-input error).

## 8. Configuration, flags and environments

| Item | Value |
|---|---|
| Main feature flag (portal hub) | The treatment group sees the admin routes. Control users keep the old onboard pages |
| Second feature flag | Gates the S3 tab |
| Route filtering | Dashboard, register, details and add-sources routes need the flag (treatment group) and the tenant permission Can View. The old onboard routes redirect Treatment-group users to a landing page that links to the admin pages. Three redirect routes have no flag configuration |
| Allowed file extensions | pdf, doc, docx, txt, md, json, log |
| File name rule | Letters, digits, underscore, dot, dash. Anything else becomes an underscore |
| Pre-signed URL lifetime | 60 minutes |
| Stale-upload rule | Pending longer than 2 minutes shows "Upload Failed" |
| Test gate | 95% line coverage |

## 9. End-to-end flows

### 9.1 Knowledge base registration

**Trigger:** a user with Can View opens the register page (under the flagged route) and submits.

1. Browser opens the register page. The route needs the main flag in the treatment group and Can View on the admin console tenant.
2. The form collects team name, knowledge base name, domain (dropdown), description and team reference link. Client rules: letters-only checks on team and knowledge base names, duplicate-name check, whitespace check, Create button disabled until valid.
3. The facade posts the register request (action create).
4. The service routes by action (delete, update or create). Create validates the required fields. A blank field gives an invalid-input exception, shown as a toast.
5. It creates a random id and writes the knowledge base row with version "1" and created and updated dates. It returns the id and "created".
6. The UI navigates to the add-sources page with the id.

Update needs an id, loads the row, replaces fields and increments the version. Unknown id gives not found. Anything else gives an internal server error "Failed to register knowledge base". In the UI, Edit was removed from phase 1 after the bug bash. Delete removes only table rows.

```
user -> form -> register API (create) -> validate -> table.put(knowledge base row)
     <- id <- navigate to add sources
```

### 9.2 Manual upload

**Trigger:** a person selects files on the add-sources page and clicks Upload Files.

1. The page shows a disclaimer: do not upload sensitive or confidential information; uploaded data is stored in S3 and synced with Parker's knowledge base. It is a warning, not an enforced check.
2. Client checks: name characters, allowed extensions, and two files with the same name in one request are rejected.
3. On submit the page builds a list of files (file name, optional source link, tags split on commas) and calls the update API once with the generate-upload-URL action.
4. The service checks the id is not blank and that the knowledge base row exists.
5. For each file it rejects blank names, names that do not match the allowed pattern, and duplicates in the request. It sets the source to "document" plus the file name and the raw key to the knowledge base id, the upload folder and the file name.
6. If a row for that source exists, it sets upload status pending, ingestion status pending, version plus 1, last updated by, tags, source link, updated date and upload-requested time. If not, it creates the row with version "1". The row exists before the URL is returned.
7. It presigns a PUT for the raw bucket and key (60 minutes). The response lists, for each file, the source, the upload URL, the raw-bucket path and the expiry.
8. The browser sends a fetch PUT for each entry and waits for all of them. A thrown error is only logged. The code does not check the response status, so a 403 or 400 from S3 is silent until the 2-minute stale check. Then it opens the detail page.
9. The PUT lands in the raw bucket. CORS allows PUT from the configured origins. The S3 event starts the pipeline (file 01, section 9.1).
10. After that pipeline's step 5f the upload status becomes success. Later the ingestion status becomes synced.

Edge cases:
- Re-uploading the same file name overwrites the file and metadata and increments the version.
- Closing the tab mid-upload leaves the row pending, shown as "Upload Failed" after 2 minutes.
- No size limit, no file-count cap, no progress bar (fetch cannot report upload progress). XHR upload.onprogress or axios onUploadProgress could add one (axios is already a dependency). Very large files would need S3 multipart upload with a pre-signed URL per part, which can resume and avoids the 5 GB limit of a single PUT.
- A pre-signed URL avoids the API Gateway and Lambda payload limits and base64 overhead, so the service never touches file bytes.

```
browser -> update API (generate upload URL, files[]) -> write document rows (pending) -> presign PUT x N
browser <- upload URLs
browser -> raw bucket PUT (key: kb id, upload folder, file name)   (waits for all PUTs)
browser -> detail page
raw bucket -> S3 event -> pipeline
```

### 9.3 Delete (portal side)

1. The sources table shows a delete link only if the source is not an S3 bucket, its upload status is not deleted or deletion pending, and its ingestion status is synced. The page passes the delete handler only when Can Delete is true. This hide-until-synced rule came from the bug bash.
2. A modal asks "Are you sure you want to delete ...? This action cannot be undone."
3. The page ignores a second click on the same source and calls the update API with remove-source.
4. The service marks the rows and deletes the raw object. The page shows the toast "Source deletion initiated." The rest is in file 01, section 9.2.

### 9.4 Bucket registration and Sync Now (portal side)

1. The S3 tab is behind the second flag. It shows setup instructions (a bucket policy for the pipeline's role; for SSE-KMS a key policy template) and a region selector.
2. Submit calls the update API with add-S3-bucket. The service requires bucket name and description and rejects a repeat bucket. It does not test access. File 01, section 9.3 has the sync.
3. Sync Now is shown on S3 rows to anyone who can view. It calls the update API with sync-bucket. Toast: "Sync initiated. This may take a few minutes."
4. S3 rows show the sync status (or "Error: <message>"), and "Synced N files" when a last sync time exists, else "Pending first sync". Delete is disabled on S3 rows.

### 9.5 Status shown in the portal

**Trigger:** a person opens the detail page or clicks Refresh.

1. The route is the details page with a knowledge base id in the query string. A missing id redirects to the dashboard.
2. Page load and the Refresh button both call the get API. There is no timer and no automatic polling.
3. The service queries all rows of the knowledge base, takes the knowledge base row for the header (not found if absent) and maps every other row to a source.
4. The sources table builds the rows and columns.
5. Stale-upload rule: if a manual source's upload status is pending and the upload-requested time is older than 2 minutes, the upload status cell shows "Upload Failed". The browser computes it; the backend never writes it.
6. The Parker ingestion value comes from the knowledge base table. The service writes pending when a row is created or re-uploaded; the synchronizer writes synced or error (and deleted after a delete); the service writes deleting on a remove request. While the pipeline works, the row stays pending, because the pipeline does not write to this table until the synchronizer finishes. The tracking table's "processed" status is never shown. No component writes a "processing" value (file 01, section 6 has the full state table).

Edge cases: status can lag Bedrock (90% processed versus 9% synced in the tracking table), because failed syncs and manual full re-syncs do not update the knowledge base table. Why no auto-polling: speed for phase 1. Next: poll with backoff (5, 10, 20 s), stop at a final status, pause when the tab is hidden.

### 9.6 Access control

1. At login the portal checks tenant operations once with the corporate authorization service and stores the result in a signed cookie that lasts 15 minutes (entries look like "tenant: Can View").
2. Route definitions mark the knowledge base routes with "needs tenant permission Can View on the admin console tenant". So any user with Can View can register knowledge bases, upload, add S3 buckets and press Sync Now.
3. The permissions hook asks the portal's permission context whether the signed-in person has Can View and Can Delete on that tenant.
4. The detail page passes the delete handler to the table only when Can Delete is true.
5. The service never checks permission or ownership (next: store the owning team on the knowledge base row and check it on every write).

**Designed versus shipped.** The design proposed a dedicated permission group with Portal Admin and Portal Viewer roles. A senior engineer answered "for the time being, yes" to tenant-level access (anyone uploads, admins delete). A teammate suggested two operations (edit/delete and view). The shipped operations are Can View and Can Delete on the existing admin console tenant.

**What a tenant permission is.** A tenant is an app inside the portal, for example the launch workflow app, a documentation app or the admin console. Each tenant defines its own actions such as Can View or Can Delete. Access comes through the owning team's permission group, which is the company's group for ownership. Permission checks are per tenant, not per knowledge base. Whole apps can also be gated by locks, and portal-wide roles such as Admin exist. Business permissions use a separate cookie.

**Questions on direct API use.** A viewer could call the update API directly without the UI and the server would not check delete rights.

### 9.7 Feature-flag gating

1. Two flag names exist, one for the hub and one for the S3 tab.
2. Route definitions attach the flag to the dashboard, register, details, add-sources and old onboard routes. Treatment-group users see the admin routes. The old onboard paths show a redirect page for the treatment group. Control users get the old onboard pages.
3. The route property is handled by the app shell. A feature-gate component exists in the shared components package.
4. A bug-bash bug asked for a soft landing page for control users instead of a blank screen.
5. Turning the flag off hides the UI. The pipeline keeps running.

## 10. Reliability and error handling

- A bad knowledge base id on the detail page used to show endless error toasts and now shows one error. A missing id redirects to the dashboard.
- Upload errors are silent for 2 minutes (no response check). Fix: check the response and show an error at once. An expired URL gives a silent 403.
- Delete confirmation, and a repeated delete click is ignored.
- Row-before-URL design: the row is written as pending before the URL is returned, so there is always something to show.
- A re-upload overwrites the same S3 key, so duplicates are harmless.
- Close-tab-mid-upload leaves pending and then "Upload Failed".

## 11. Security and access control

See section 9.6 and file 01, section 11. Frontend specifics:
- The server picks the key, so a user cannot write into another knowledge base's path.
- The disclaimer on the upload page warns about confidential content but is not enforced.
- File type and name checks at the client are a convenience; the service repeats the name checks.
- Access is tenant-level with two permissions (Can View and Can Delete); only delete is gated in the pages. Getting a permission: through the owning team's permission group (a denied user is redirected to the portal platform's access-request page; the design planned two roles, admin and viewer, under one permission group, and the built version uses the two tenant permissions); a new grant shows within 15 minutes, when the signed cookie renews.

## 12. Performance, scale and cost

- Direct-to-S3 upload keeps files off the API.
- The get API is one partition query; list is a scan, fine for tens of knowledge bases.
- p50 latency: list 15 ms, get 31 ms, register 97 ms, update 283 ms, over 99.8% success, from about 1,500 calls.
- No progress bar and no multipart upload.
- Upload to searchable time is not measured.

## 13. Testing and quality

- Jest and React Testing Library, with a 95% line-coverage gate. Cypress and Nightwatch are set up.
- A bug bash on April 16, 2026 with 10 testers. The bug table has 31 rows: 14 P0, 13 P1 and 4 without priority; all 14 P0 rows are marked fixed. Pre-requisites for testers: the browser extension and a flag override.
- Integration test of the upload flow in the pipeline package (file 01).
- Test cases for the flag gating (control and treatment) were in the bug bash.
- A bug-bash tester logged a bug on sorting the knowledge base list by name (P1, fixed).
- The testers ran a written test-case list in seven areas: landing page (two cards), dashboard, register form, add sources (file rules, tags, optional source link, several files), detail page (including a missing id and an empty sources table), edit mode and delete (visibility rules, confirmation, double-click guard), plus the flag cases.

## 14. Build, CI/CD, deployment and rollout

- The website has its own pipeline and deploys as a static site in us-west-2. The backend service has a separate pipeline with full continuous deployment, health-alarm gates and integration tests (file 01, section 14).
- Rollout is by the flag: The treatment group sees the pages first. Rollback: switch the flag off.

## 15. Monitoring, alarms and operations

- Success, failure and latency metrics on every portal API with a dashboard.
- Service alarms on P90 latency above 300 ms and fault rate above 0.2% (Sev-3), rebuilt after the old ones were found to watch unpublished metrics (file 01, section 15).
- Operations: a platform engineer reads the same status column. Re-upload or a full ingestion job repairs stuck rows.

## 16. Incidents, bugs and fixes

| Date | What broke | Cause | Fix | Result |
|---|---|---|---|---|
| Bug bash, April 16, 2026 | A user could blank out a knowledge base's fields in edit mode, and then the knowledge base would not open | Edit mode let a user save empty required fields | Edit removed from phase 1; required-field checks on create (client and server) | Fixed |
| Bug bash | Files with special characters failed to upload to S3 | S3 upload fails for names with special characters | File name rule: letters, digits, underscore, dot, dash; others become underscore | Fixed |
| Bug bash | XML, WebP and CSV files parsed badly in Parker | Poor parsing results for those formats | Removed from allowed types (now pdf, doc, docx, txt, md, json, log) | Fixed |
| Bug bash | Delete had no confirmation; users could delete before ingestion completed | Delete ran on one click and was offered for any source | Confirmation modal; delete hidden until ingestion is synced | Fixed |
| Bug bash | No way to see updated status | The page loaded status once and had no refresh | Refresh button on the detail page; redirect to the detail page after upload | Fixed |
| Bug bash | A bad id on the detail page showed endless error toasts | A get call for an unknown id failed and each failure raised a toast | One error; a missing id redirects to the dashboard | Fixed |
| Bug bash | Control users saw a blank screen under the flag | The pages sit on a route that is hidden for control users, so the page was empty | A soft landing or old pages for control  | Reported |
| Ongoing | A failed S3 PUT is silent for 2 minutes | The code does not check the response status | Proposed: check the response and show an error | Not shipped |
| Ongoing | Status can lag Bedrock | See file 01, section 16 | Proposed: reconciler | Not shipped |

Bug bash counts: 31 bugs from 10 testers. 14 P0 rows, all fixed. 13 P1 rows: 4 are marked fixed (the required-field message on the domain list, sorting by name, the refresh button for status, and the create button disabled until the form is valid) and 9 have no status; two of those 9 carry a reviewer note ("expected", and that special characters become an underscore because the S3 upload fails). 4 rows without priority, which are duplicates (3 marked fixed). Another count gives 17 P0 (section 22).

| Theme in the bug table | What it covered |
|---|---|
| Layout | Spacing and alignment on the pages |
| Hidden route | Empty page for control users under the flag |
| Breadcrumb and links | Breadcrumb trail and link validation |
| Edit | Blank fields in edit mode, which led to cutting Edit from phase 1 |
| File handling | Allowed file types and file name characters |
| Delete | Confirmation and when the delete link shows |
| Upload and status | Redirect after upload, refresh, status label names |
| Flag | Soft landing for control users |
| Form fields | Tags validation and the free-text team name |

## 17. Metrics and results

| Number | Meaning | How measured | Period |
|---|---|---|---|
| 19 knowledge bases, 18 teams, 9 domains | Registered | Table rows | As of Oct 28, 2026 |
| 2 | Sources that use manual upload; the rest connect an S3 bucket (18 of 19 knowledge bases have one) | Document and bucket rows | As of Oct 28 |
| 31 bugs, 10 testers | Bug bash | Bug list | April 16, 2026 |
| 15 / 31 / 97 / 283 ms | p50 latency of list, get, register and update; over 99.8% success; about 1,500 calls | Service metrics | Window |
| 60 minutes | Pre-signed URL lifetime | Service setting | n/a |
| 2 minutes | Stale-upload threshold in the UI | Website code | n/a |
| First register on July 16; 5, 13, 1, 0 new knowledge bases per month, July to October | Adoption | Created dates | Jul to Oct 2026 |

Pipeline metrics (events, errors, throttling, sync efficiency) are in file 01, section 17.

## 18. Decisions and trade-offs

| Decision | Options | Chosen | Why | Trade-off |
|---|---|---|---|---|
| Where to build | New app, inside the admin console | Inside the admin console | Reuses tenant, login, navigation and permissions; one place for admins | Shares the console's release train |
| Upload path | Through the API (base64), pre-signed URL | Pre-signed PUT, asynchronous ingestion | No payload limits; user waits only for S3 upload, not for Parker ingestion which can take minutes. Chosen in the March 9 product meeting | No size limit; status needs a stale check |
| Status updates | Auto-poll, WebSockets or push, Refresh button | Refresh button plus stale check | Speed for phase 1; changes take minutes, not milliseconds | Not real time |
| Access | Per-knowledge-base roles, tenant permissions | Tenant Can View and Can Delete | Reuse; faster; risk written down and fix planned | No server-side check |
| Phase 1 scope | Keep Edit, cut Edit | Cut Edit | Do not ship it half done | Lifecycle not complete |
| File types | Any, a short list | Pdf, doc, docx, txt, md, json, log | What Bedrock parses well; XML, WebP and CSV dropped | Fewer formats |
| Delete visibility | Always, after synced | After synced only | Prevents deleting before the document exists in Bedrock | A stuck document cannot be deleted from the UI |
| Bucket access check at registration | Test at registration, first check at sync | First check at sync (no validation API in code) | Simpler | Errors appear a week later unless Sync Now is used |
| Source choice | A team workspace product, S3, manual upload | Manual upload then S3 | The workspace product had no export API | Wikis not covered |
| Forms and data | Redux, hooks | Hooks with a TTL cache, react-hook-form | Small app | None noted |

## 19. Known limits and future work

1. No auto-polling; status needs a click.
2. No upload progress bar.
3. A failed S3 PUT is not detected immediately.
4. No upload size limit; no multipart for very large files.
5. No per-knowledge-base authorization on the server.
6. A bucket-access check is missing at registration.
7. A bucket's region never shows in the sources table (the get API does not return it).
8. Edit knowledge base was cut.
9. Only manual sources can be deleted in the UI; S3 files cannot.
10. Deleting a knowledge base leaves its documents in Bedrock.
11. A dashboard scan for listing; a sparse index would help at scale.
12. Future: poll with backoff, XHR or axios progress, multipart upload, owner check on every write API, an MCP server for Parker's knowledge base.

## 20. Timeline

| Date | Milestone |
|---|---|
| March 9, 2026 | Product meeting: asynchronous upload chosen |
| Early March 2026 | Design document and proof of concept |
| March 20, 2026 | Knowledge base APIs implemented |
| March 25, 2026 | Dashboard and flag route filtering |
| April 7, 2026 | Register page |
| April 8, 2026 | Remove-source (delete) backend |
| April 16, 2026 | Bug bash |
| April 23 to 28, 2026 | Server-side required-field validation; client name and file-type rules |
| June 22 to 24, 2026 | S3 tab and KMS key policy template |
| July 16, 2026 | First knowledge base registered in prod |
| July 29, 2026 | Sync Now and bucket region |
| July 30, 2026 | First federated traffic |

## 21. Lessons learned

1. Put real users in front of it early. The bug bash found things the team had not thought of, such as blanking out a knowledge base's fields.
2. It is fine to cut scope for a first launch. Edit was taken out of phase 1 instead of shipping it half done.
3. Check the response of every network call, even a direct S3 PUT. A silent 403 hides failures.
4. A status screen needs a repair path behind it; otherwise it shows stale values.
5. Say what the system does in plain terms: status is refreshed by a button, access has two tenant permissions, and only ingestion (not the browser upload) is asynchronous.

## 22. Where sources give different figures

| Topic | Figure used above | Other figure | Note |
|---|---|---|---|
| P0 bugs | 14 P0 rows in the bug table | 17 P0 in another count | The table has 31 rows: 14 P0, 13 P1, 4 without priority |
| Bucket access check API | Not present in the current service model or routes | A check API that confirms the pipeline's role can read a bucket | A May 2026 commit message names a bucket-access check class, but the change contains no such class and no code of that name exists, so it was never built |
| Where the upload status text comes from | Computed in the browser | A backend status | The backend never writes "Upload Failed" |
| Ingestion status labels | pending, synced, error, deleting, deleted | synced, processing, error | No component writes processing |
| Status refresh | Refresh button and stale check | Automatic polling | There is no automatic polling |
| Access model | Tenant-level view and delete | Two roles (planned) | Two tenant permissions are built, checked in the pages only |
