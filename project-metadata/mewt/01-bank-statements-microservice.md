# Bank Statements Microservice: PDF Defect Fixes

Company: Mewt (now SuperPe). Working dates: late May to June 2022, with ticket tracking into July 2022. The first release and the rollback fall within late May to June 2022.

## 1. Summary

The bank statement service lets a small-business owner download a PDF statement for any period, across several linked bank accounts. Support grouped four repeated PDF complaints: slow generation, tables cut at page edges, columns out of line, and names or currency symbols missing. The team found a root cause for each group. The old path built a Pandas DataFrame and rendered it with the Matplotlib PDF backend, which was heavy for simple table work. The team replaced it with an HTML template rendered by XHTML2PDF, and added page-break rules, stable column widths, a Unicode fallback font and HTML escaping. A first release to all users was rolled back after reviewers found broken multi-page statements. A second release, backed by 32 sanitized statement files across six bank formats and a staged rollout behind a feature flag, held. P99 generation time fell from 8.0 to 4.8 seconds (40%), p95 fell from 5.0 to 3.0 seconds, and weekly statement tickets fell from 18 to 5 (about 72%). No defect group returned during the next four weeks.

## 2. Context and problem

Before: the service loaded a large data library to shape a table, styled a DataFrame and rendered it through a plotting library's PDF backend. Cold starts paid for the Pandas import. Warm requests still paid for building and styling a new DataFrame each time. Long tables had no page-break rules, column widths followed the text, and the default font lacked some Indian-name and currency characters. Text fields were not escaped for HTML once HTML became the input.

After: statement rows go into a normal HTML template, with repeated table headers, controlled page breaks, fixed column rules, an embedded fallback font and escaped text. XHTML2PDF renders the PDF.

Why it mattered: business owners used statements for bookkeeping and cash-flow checks. A financial document must be fast and also look correct. About 3,000 statements were generated on a normal weekday, with month-end peaks.

Company context: Mewt was a Bengaluru fintech for Indian small and medium businesses. It brought several business-bank accounts into one app, where owners viewed money, made transfers, accepted payments and downloaded statements. It raised a 4.6 million US dollar seed round, led by Quona Capital, in June 2022. It claimed more than 200,000 businesses across more than 600 cities. The tech team had about 15 people, including interns.

## 3. Goals, requirements and constraints

| Kind | Item |
|---|---|
| Functional | Check the requester owns the business account; read normalized posted transactions from a bank integration layer; build the chosen period; render the PDF in the company layout; return a short-lived download link. |
| Functional | Fix the four defect groups: slow PDF, cut tables, bad alignment, missing characters. |
| Non-functional | Lower generation time at the tail (p99), keep memory and package size reasonable for Lambda, keep output correct on every bank layout. |
| Constraint | Statement data and totals must not change. Only the rendering path changes. |
| Constraint | The bank partner owns source transaction data; the service owns normalization and rendering. Balances are never altered to make a reconciliation pass. |
| Constraint | Two sprints of time for the four defect groups. These were the four largest PDF ticket groups over those two sprints, which is why they were treated as the top four. |
| In scope | PDF rendering, templates, fonts, tests, rollout, monitoring. |
| Out of scope | Ledger data, bank integrations, visual redesign beyond correctness (visual cleanup was delayed until correctness tests passed), cost claims for CPU (not proven). |

## 4. Users and use cases

| User | Use case |
|---|---|
| Small-business owner | Downloads a statement for a period from the app for bookkeeping and cash-flow checks. |
| Support staff | Receive complaints and tickets; give request times, account shapes and screenshots to engineers. |
| Backend engineers | Work on the rendering path; a senior backend engineer reviews the second release. |
| Product manager | Agrees priorities and the customer-facing result. |

A support lead, a senior backend engineer and a product manager were involved. The support lead supplied request times, account types and screenshots; the senior backend engineer reviewed the second release and challenged complex-layout support in the first; the product manager agreed priorities and the customer-facing result.

## 5. Architecture

| Component | Role | Technology |
|---|---|---|
| Mobile app | Sends account, start date and end date | Mobile client |
| API front door | Receives the request | Amazon API Gateway |
| Statement Lambda | Orchestrates the steps below | Python 3.9 on AWS Lambda. The timeout is set above the old p99 of 8 seconds and under the 29-second API Gateway integration limit. WeasyPrint was rejected because its native libraries would need a layer or a container image, which means a larger build and extra packaging (a container image would avoid the package size limit at the cost of a heavier build and a slower cold start) |
| Access check | Confirms business and account ownership | Service code |
| Bank adapter | Returns normalized posted transactions from the bank partner API | A bank-partner integration API |
| HTML template | Builds a stable table from rows | HTML template with escaping |
| PDF renderer | Turns HTML into PDF | XHTML2PDF (before: Pandas plus Matplotlib PDF backend) |
| Document store | Holds the generated PDF privately | Amazon S3 |
| Logs | Request IDs, timing | Amazon CloudWatch |
| Tests | Unit, golden-file and performance tests | pytest |

```text
App -> API Gateway -> Statement Lambda
          |-> access check
          |-> bank adapter -> normalized rows
          |-> HTML template -> XHTML2PDF -> PDF
          |-> private S3 object -> short-lived link -> app
          '-> CloudWatch (request ID, timings)
```

Environments: a feature flag chose between the new renderer and the old Pandas-and-Matplotlib path. The statement Lambda hashes the account ID at the start of each request and compares the result with the current rollout stage, so each account stays on one path. The rollout stage is kept in a configuration value that the Lambda reads when it starts.

Short-lived link: a time-limited signed link to the private S3 object (the usual S3 presigned link), valid for 15 minutes.

## 6. Data model

| Entity | Fields and notes | Retention |
|---|---|---|
| Normalized transaction row | Posted date, description, credit, debit, running balance, reversal or refund markers. The bank layer returns posted transactions only. The statement lists posted entries; an entry still pending at the period end is left out and appears in the next statement once it is posted. Source timestamps are normalized first, and user periods use IST. | Not stored by the service beyond the request |
| Statement request | Business, account, start date, end date, request ID | Request ID kept in logs, not statement rows |
| Generated PDF | Private S3 object | Objects expire after 7 days |
| Download link | Short-lived link to the object | Expires after 15 minutes |
| Test fixture | Sanitized statement data, one per layout case | Kept with the tests |

The service stores normalized rows only during the request and stores generated PDFs briefly.

## 7. Interfaces

| Interface | Detail |
|---|---|
| Client to service | HTTPS request through API Gateway with account, start date and end date. |
| Service to bank layer | Call to a bank-partner integration API that returns normalized posted transactions. |
| Service to S3 | Write of the PDF into private storage; the key is chosen by the service, never taken from the client. |
| Service to client | Short-lived download link. |
| Auth | Every request checks business membership and account ownership. The caller's identity reaches the API as described in the backend monorepo file, section 7. A client cannot change the account ID to reach another account. |

## 8. Configuration, flags and environments

| Item | Detail |
|---|---|
| Feature flag | Keyed on a hash of the account ID. Stages: internal accounts, 10%, 50%, everyone. |
| Old renderer | The Pandas-and-Matplotlib path stayed behind the flag for one week as the rollback. |
| Fonts | An embedded Unicode fallback font is part of the package. |
| Link and object lifetimes | 15 minutes for the link, 7 days for the S3 object. |

## 9. End-to-end flows

### 9.1 Generate a statement

Trigger: the owner taps download for a period.

1. App: sends account, start date, end date. Output: HTTPS request.
2. API Gateway: forwards to the statement Lambda. Output: invocation with request ID.
3. Access check: confirms the requester belongs to the business and owns the account. Rule: otherwise reject. This step decides who may download.
4. Bank adapter: fetches normalized posted transactions for the period. Output: ordered rows. Source-data time stays stable and is not the slow part.
5. Validation: input is the ordered rows. It checks date range, ordering and statement totals against the normalized input (credits, debits, balances). Output: validated rows. A mismatch is raised with the bank partner; balances are never edited.
6. Template: escapes every bank and user text field, repeats header rows on each page, applies stable column widths and page-break rules for table groups. Output: HTML.
7. XHTML2PDF: renders the HTML with the embedded Unicode fallback font. Output: PDF.
8. Document store: input is the PDF. It writes the PDF to private S3 under a key the service chose. Output: a stored private object.
9. Service: input is the object key. It creates a presigned link valid for 15 minutes, returns it to the app and logs request ID and timings, never statement rows. Output: the download link.

Failure paths: invalid dates are rejected at step 5; a mismatch in totals is investigated with the bank partner; an unauthorized account fails at step 3. Other failure handling:

| Failure | Behavior |
|---|---|
| Bank adapter times out or errors (step 4) | No PDF is made; the Lambda returns an error to the app, which can ask again |
| Bank adapter returns no rows | An empty statement is rendered (unit tests cover empty statements) |
| S3 write fails (step 8) | No link is returned; the Lambda returns an error |
| Lambda runs out of time | The API front door returns a timeout error; no link is returned |

Value parity between the old and new renderers was checked on the 32 golden files by comparing row counts, totals, page count, required labels and extracted text. Values stayed identical; layout improved for large and Unicode cases.

```text
App    API GW    Lambda     Bank layer    Template/PDF    S3
 |--req-->|--call-->|--rows?-->|             |             |
 |        |         |<--rows---|             |             |
 |        |         |--escape,layout-------->|             |
 |        |         |<--PDF------------------|             |
 |        |         |--put (private)-------------------->  |
 |<--short-lived link------------------------------------|
```

### 9.2 Defect investigation

1. Support supplies request times, account types and screenshots. Output: tickets with timing and shape.
2. Engineers group tickets by symptom and find the request ID in CloudWatch. Output: grouped tickets with log lines.
3. Each case is recreated with sanitized statement data; real customer data is not used locally. Output: a reproducible case per group.
4. Imports, data shaping, templating and rendering are timed separately. Output: timings. Rendering is found to be the slow section; source-data time stayed stable, so the bank layer was not the cause.
5. Prototypes of three libraries are compared, then the chosen path is built (flow 9.3).

The hardest defect was multi-page tables, because simple files never showed it. The five-whys chain for the slow download: the download waits several seconds, because rendering is heavy, because the renderer builds and styles a DataFrame through a plotting library, because the library is unsuitable for simple table work.

```text
Support -> engineers: times, shapes, screenshots
Engineers -> CloudWatch: request ID -> log lines
Engineers -> sanitized recreation -> timing per stage -> rendering is slow
Engineers -> three prototypes -> chosen library
```

### 9.3 Release and rollback

1. First version: input is the HTML renderer plus a 6-file short-statement test set; output is a release to everyone without a second reviewer (no review gate existed for this kind of change, and statement values did not change).
2. A few days later a manager and a senior engineer found complex statements with broken page splits and misaligned text. The senior engineer also challenged whether the library supported complex layouts.
3. The change was rolled back (output: the old path serving all traffic), the broken cases were collected, and fixes were built for page breaks, widths and fonts. The answer to the challenge was the rollback plus more real-shape tests.
4. A 32-file set was built, a senior engineer reviewed the second release, and the flag moved traffic: internal accounts, 10%, 50%, everyone.
5. p95 and p99 time, errors, memory and ticket tags were watched at each stage; a bad reading means moving the flag back to the old path.

```text
Release 1 (all users) -> reviewers find broken tables -> rollback
  -> collect cases -> fixes + 32 files -> reviewed release 2
  -> flag: internal -> 10% -> 50% -> all (watch p95/p99, errors, memory, tickets)
```

## 10. Reliability and error handling

| Risk | Control |
|---|---|
| New renderer breaks a layout | Feature flag; old path kept one week; rollback to the old path |
| Wrong totals | Totals checked against normalized input; mismatches raised with the bank partner |
| HTML injection through text fields | Every bank and user text field is escaped |
| Missing characters | Unicode fallback font embedded |
| Cut tables | Page-break rules and repeated headers |
| Moving columns | Stable width rules and wrapped long text |
| Pending entries | Statement follows the product rule for posted entries |
| Time zones | Source timestamps normalized first; user periods in IST |
| Bank layer or S3 fails, or Lambda times out | Error returned, no link issued; the owner can request again (see section 9.1) |

## 11. Security and access control

- Every request checks business and account ownership.
- Logs hold request IDs, not statement rows.
- Test fixtures use sanitized data.
- Generated PDFs stay in private S3 storage; links expire after 15 minutes and objects after 7 days.
- Text is escaped before it enters HTML.
- The service never trusts a client-supplied S3 key.
- Access logs support later review.
- Source data is owned by the bank partner; the service owns normalization and rendering.

## 12. Performance, scale and cost

- Volume: about 3,000 statements on normal weekdays, with month-end peaks.
- Old path: cold starts dominated by the Pandas import; warm requests slowed by building and styling a DataFrame each time.
- Library tests used p50, p95 and p99 time, memory, page breaks, CSS support and package size, on statements of 1, 100, 500 and 1,000 rows. WeasyPrint had the best CSS but was slower on the 1,000-row tests and needed heavy native libraries in Lambda.
- Cost: memory and duration fell, but no CPU-cost saving is claimed because it was not proven.

## 13. Testing and quality

| Layer | What it covers |
|---|---|
| Unit tests | Date range validation; posted transaction ordering; empty statements; negative and reversed transactions; Unicode text escaping; column width rules; page header repetition |
| Golden-file tests | 32 sanitized files across six bank formats: one-page and multi-page statements; long merchant names; Indian names and currency symbols; large credit and debit values; reversals and refunds; empty descriptions; statements of 1,000 or more rows. Checks compare row counts, totals, page count, required labels and extracted text. |
| Visual review | Six files, one per bank format, taken from the 32 golden files; the author of the change and a senior reviewer look at alignment and page breaks after each renderer change |
| Performance tests | Warm p50, p95, p99 duration; cold-start duration; peak memory; output file size; 1, 100, 500 and 1,000-row statements |
| Release checks | Flag stages with the old renderer ready for rollback |

The first test set had only 6 short, simple files. That gap let the first release break complex statements.

## 14. Build, CI/CD, deployment and rollout

- The feature flag split traffic by account-ID hash: internal accounts, then 10%, 50% and all traffic.
- Metrics watched at each stage: p95 and p99 generation time, errors, memory, PDF size and ticket tags.
- A senior engineer reviewed the second release.
- The old Pandas-and-Matplotlib path remained behind the flag for one week as the rollback.

## 15. Monitoring, alarms and operations

- CloudWatch logs carry request IDs and timings. Engineers followed a request ID from a ticket to its log lines.
- Watched during rollout: p95 and p99 time, errors, memory, file size and ticket tags.
- Ticket counts were compared over four weeks before and four weeks after, using the same ticket tags.

## 16. Incidents, bugs and fixes

| Date | What broke | Cause | Fix | Result |
|---|---|---|---|---|
| Late May to June 2022 | PDF downloads slow | Pandas loaded for simple table work; warm requests rebuilt and styled a DataFrame | HTML plus XHTML2PDF | p99 8.0 to 4.8 s |
| Late May to June 2022 | Rows split or disappeared at page edges | Missing page-break rules | Repeated headers and controlled page breaks | Defect group closed |
| Late May to June 2022 | Columns moved on large statements | Widths followed changing text | Stable width rules and text wrapping | Defect group closed |
| Late May to June 2022 | Names or symbols blank | Default font lacked characters | Embedded Unicode fallback font | Defect group closed |
| A few days after the first release (within late May to June 2022) | Complex multi-page statements broken after the first version shipped to everyone | First test set had only short simple statements; no second reviewer | Rollback, 32-file test set, second release with review and staged rollout | No repeat for four weeks |

All four lived in the PDF rendering path, so one test set covered them together. The service never changed transaction values.

## 17. Metrics and results

| Number | Meaning | How measured | Period |
|---|---|---|---|
| p99 generation time 8.0 s to 4.8 s (40% lower) | Time that 99% of statement requests meet or beat | Request timing in logs; `(8.0 - 4.8) / 8.0 = 40%` | Before and after the release |
| p95 5.0 s to 3.0 s (40%) | Time that 95% meet or beat | Same | Same |
| p50 2.5 s to 1.5 s (40%) | Median generation time | Same | Same |
| Weekly statement tickets 18 to 5 (about 72%) | PDF statement tickets per week | `(18 - 5) / 18 = 72.2%`; four weeks before and four after, same ticket tags | Four-week windows, tracked into July 2022 |
| Test files 6 to 32 | Sanitized statement files across six bank formats | Count of fixtures | At release |
| Repeat defects 4 groups to 0 | Defect groups that came back | Ticket tags | Four weeks after release |
| Daily volume about 3,000 | Statements on normal weekdays | Estimate | Weekdays |

Why p99: it captures rare slow statements that the average and p95 hide. Traffic growth can change raw ticket counts, so a better measure is tickets per 10,000 statement downloads; the weekly counts are raw counts, not adjusted for traffic. If volume stayed flat at about 3,000 statements a weekday, that is about 15,000 a week (3,000 x 5), so 18 tickets is about 12 per 10,000 downloads (18 / 15,000 x 10,000) and 5 tickets is about 3.3 per 10,000. Month-end peaks add volume, and week-by-week volume before and after the release was not measured, so these rates are approximate.

## 18. Decisions and trade-offs

| Decision | Options | Chosen | Why | Trade-off |
|---|---|---|---|---|
| Renderer library | Pandas path, WeasyPrint, Python PDFKit, XHTML2PDF, PyPDF2 | XHTML2PDF | Fits the Python service, enough layout control, simple packaging, lighter | Limited modern CSS |
| Pandas | Keep or remove from the request path | Remove | Heavy for table work | Needed a template path |
| WeasyPrint | Strong HTML and CSS | Rejected | Slower on 1,000-row tests, native libraries and larger build in Lambda | Better CSS lost |
| Python PDFKit | Familiar HTML conversion | Rejected | Needs the wkhtmltopdf binary; table styling harder to control; packaging | Simpler deploys chosen |
| PyPDF2 | Edits existing PDFs | Not selected | Poor fit for rendering HTML tables | None |
| Rollout | Ship to everyone or stage | Stage with a flag | First all-at-once release broke layouts | Slower release |
| Tests | Simple files or real shapes | 32 real-shaped files | Layout bugs only showed on multi-page tables | More test upkeep |


Disagreement: after the first release a senior engineer challenged whether XHTML2PDF handled complex layouts. The team accepted the challenge, rolled back, and added real-shape tests (the 32 files) before releasing again; the library stayed because the second release passed those tests.

Process choices: the team delayed visual cleanup until correctness tests passed; building the real-layout test set before comparing libraries would have been better; the first version was judged only on simple statements.

## 19. Known limits and future work

- XHTML2PDF supports limited modern CSS.
- Tickets-per-download would be a stronger support measure than raw weekly counts.
- Cost savings in CPU are not claimed.
- Build the real-layout test set before comparing libraries.

## 20. Timeline

| Date | Milestone |
|---|---|
| January 2022 | Mewt launch (public claim) |
| May 2022 | Tech team about 15; statement work starts |
| Late May to June 2022 | Four PDF defect groups worked over two sprints; first release, rollback a few days later, then the second release with 32 files and staged rollout |
| June 2022 | Seed round reported |
| July 2022 | Ticket tracking continued |

## 21. Lessons learned

- Performance is one part of quality; a faster wrong document is worse.
- Test data must match real user shapes; six simple files were not enough.
- Critical feedback helps when acted on quickly: roll back, collect cases, fix.
- A library choice needs speed, output quality and operating cost together.
- A review gate and a staged rollout are needed even for a change that leaves data unchanged.

## 22. Where sources give different figures

| Item | Figure used | Other figure |
|---|---|---|
| Statement speed | 8.0 to 4.8 s at p99, 5.0 to 3.0 s at p95 | 100 ms to 60 ms in another account; both are a 40% change |
| PDF library | XHTML2PDF | Another account also names PyPDF2 |
