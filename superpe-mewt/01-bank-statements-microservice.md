# Interview Prep: Bank Statements Microservice

**Company:** Mewt, now SuperPe  
**Role:** Full-time Software Engineer  
**Location:** Bengaluru, India  
**Tenure:** May 2022 through November 2022  
**Tech team:** About 15 people, including interns  
**Working project dates:** May through June 2022

> This is a practice narrative. The PDF supports the main PDF-generation story. Exact dates, service names, traffic, ticket counts, and p95/p99 values are realistic values added for practice.

---

## 1. Updated resume bullet

> **Resolved four high-impact defects in Mewt’s Bank Statement PDF flow through root-cause analysis, replacing a heavy Pandas path with XHTML2PDF and adding real-world regression tests; cut p99 generation time 40% and weekly statement tickets 72%.**

Shorter version:

> **Resolved four Bank Statement PDF defects, cutting p99 generation time 40% and weekly support tickets 72% through a lighter renderer and stronger regression tests.**

---

## 2. Company and product context

“Mewt was a Bengaluru fintech for Indian small businesses. It brought several business-bank accounts into one app. Business owners used the app to view money, make transfers, accept payments, and download statements.

In June 2022, Mewt raised a $4.6 million seed round. Quona Capital led the round. The company said it worked with more than 200,000 businesses across 600-plus cities.

I worked there full time from May through November 2022. The tech team had about 15 people, including interns.”

---

## 3. What the service did

The interview name is `bank-statement-service`.

It is a clear label, not a proven internal name.

The service did five jobs:

1. Check that the user owned the business account.
2. Read normalized transactions from a bank integration layer.
3. Build the selected statement period.
4. Render a PDF with the Mewt layout.
5. Return a short-lived S3 download link.

### Working stack

- Python 3.9
- AWS Lambda
- Amazon API Gateway
- A bank-partner integration API
- Amazon S3 for generated documents
- Amazon CloudWatch for logs and timing
- Pandas plus Matplotlib in the old PDF path
- XHTML2PDF in the final PDF path
- `pytest` for automated tests

These are practice stack choices. Python is supported by the PDF-library story.

---

## 4. Numbers to remember

| Metric | Before | After | Change |
|---|---:|---:|---:|
| PDF p99 time | 8.0 seconds | 4.8 seconds | 40% faster |
| PDF p95 time | 5.0 seconds | 3.0 seconds | 40% faster |
| PDF median time | 2.5 seconds | 1.5 seconds | 40% faster |
| Weekly statement tickets | 18 | 5 | 72% lower |
| Test statement set | 6 simple files | 32 files | 6 bank formats |
| Repeat defects | 4 groups | 0 repeats | Four-week check |

These values are realistic practice values.

The older PDF says 100 ms became 60 ms. That is also 40%.

This pack uses seconds because users would rarely report 100 ms.

---

## 5. Thirty-second answer

“At Mewt, customers reported four PDF problems: slow generation, cut tables, poor alignment, and missing special characters. I traced them to a heavy Pandas path, weak page-break rules, dynamic column widths, and a missing Unicode font.

I replaced the renderer with XHTML2PDF and added 32 sanitized statement fixtures. P99 fell from eight seconds to 4.8 seconds. Weekly tickets fell from 18 to five. I learned that faster output is useless if real documents break.”

---

## 6. Sixty-second answer

“At Mewt, small-business owners downloaded PDF statements from several linked bank accounts. Support grouped four common problems. PDFs were slow, long tables were cut across pages, some columns moved out of line, and some Indian names or symbols were missing.

I followed request IDs through CloudWatch and profiled the PDF path. The old code built a Pandas DataFrame and used Matplotlib’s PDF backend. Cold imports and warm table conversion both added work. I compared WeasyPrint, Python PDFKit, and XHTML2PDF. XHTML2PDF gave the best balance for speed, layout control, and our current Python code.

A few days after I shipped the first version to everyone, my manager and a senior engineer found broken multi-page statements. I accepted the feedback, rolled back, and built 32 sanitized fixtures across six bank formats. I added page-break, width, and Unicode-font fixes.

The final release cut p99 PDF time from eight seconds to 4.8 seconds. P95 fell from five seconds to three. Weekly statement tickets fell from 18 to five. The lesson was to test real document shapes, not only happy paths.”

---

## 7. Main STAR speech

### Situation

“I joined Mewt as a full-time Software Engineer in May 2022. The tech team had around 15 people, including interns. One of my first areas was the Bank Statement service.

Our users were small-business owners. They linked accounts from different banks and downloaded statements for bookkeeping and cash-flow checks.

Support saw four repeated PDF complaints. Generation was slow. Long tables were cut between pages. Columns became misaligned. Some names and currency symbols did not render.

The problem affected trust. A financial statement must be fast, but it must also look correct.”

### Task

“The PDF path was not my main area, but these tickets hurt users. I asked my manager to let me own the four groups. My manager gave me two sprints.

I had to find each root cause, keep the existing statement data unchanged, and improve the PDF path without breaking any bank layout.

I worked with one support lead, one senior backend engineer, and a product manager. My direct work covered profiling, library testing, code changes, automated tests, rollout, and monitoring.”

### Action

“I first grouped the reports by symptom. Support gave me request times, account types, and screenshots. I used request IDs to find the matching CloudWatch logs. I recreated each case with sanitized statement data.

The first root cause was the PDF path. The old service built a Pandas DataFrame, styled it, and used Matplotlib’s PDF backend. On cold starts, the Pandas import dominated. On warm requests, DataFrame conversion and styling used most of the time.

I made small prototypes with WeasyPrint, Python PDFKit, and XHTML2PDF. I compared p50, p95, and p99 time, memory, page breaks, CSS support, and package size. WeasyPrint had the best CSS, but it was slower on our 1,000-row tests and needed heavy native libraries in Lambda. PDFKit needed the `wkhtmltopdf` binary, and its table styling was harder to control. XHTML2PDF fitted our Python service and was lighter.

I moved the statement rows into a normal HTML template. XHTML2PDF rendered that template into the PDF.

My first test set covered only short statements. I also shipped that first version to everyone without a second reviewer. We had no review gate for this kind of change, and I judged it low-risk because statement values did not change. Speed improved. A few days later, my manager and a senior engineer showed me complex statements with broken page splits and misaligned text. I did not defend the change. I rolled it back, asked for the broken cases, and fixed the real gaps.

For long tables, I added clear page-break rules and repeated table headers. For alignment, I calculated stable column widths before rendering. For missing characters, I embedded a Unicode fallback font. I also escaped free-text transaction notes before putting them into HTML.

I built 32 sanitized golden files across six bank formats. The tests compared row counts, totals, page count, required labels, and extracted text. A small visual review checked alignment and page breaks.

For the second release, the senior engineer reviewed the change. A feature flag keyed on an account-ID hash moved traffic from internal accounts to 10%, 50%, then everyone. I watched p95 and p99 generation time, errors, memory, and ticket tags. The old Pandas-and-Matplotlib path stayed behind the flag for one week.”

### Result

“The final p99 PDF time fell from eight seconds to 4.8 seconds. That was a 40% reduction.

P95 fell from five seconds to three seconds.

Weekly statement tickets fell from 18 to five. That was about a 72% reduction.

All four defect groups passed the new test set. None returned during the next four weeks.

The same statement data and totals stayed unchanged. Only the rendering path changed.”

### Lessons learned

“First, performance is only one part of quality. A faster wrong document is worse.

Second, test data must match real user shapes. Six simple files were not enough.

Third, critical feedback is useful when I act on it quickly.

Fourth, a library choice needs speed, output quality, and operating cost.”

---

## 8. Architecture

```mermaid
flowchart LR
    A[Mobile app] --> B[API Gateway]
    B --> C[Statement Lambda]
    C --> D[Access check]
    D --> E[Bank adapter]
    E --> F[Normalized rows]
    F --> G[HTML template]
    G --> H[XHTML2PDF]
    H --> I[S3 document]
    I --> J[Short link]
    C --> K[CloudWatch]
```

### End-to-end flow

1. The app sends account, start date, and end date.
2. The API checks the user’s business and account access.
3. The bank adapter returns normalized posted transactions.
4. The service checks dates, ordering, and statement totals.
5. The template escapes text and builds a stable table.
6. XHTML2PDF renders the PDF.
7. The service writes the PDF into private S3 storage.
8. The app receives a short-lived download link.

---

## 9. The four defects

| Defect | User symptom | Root cause | Final fix |
|---|---|---|---|
| Slow PDF | Download waited several seconds | Pandas loaded for simple table work | Replaced with HTML plus XHTML2PDF |
| Cut tables | Rows split or disappeared at page edges | Missing page-break rules | Repeated headers and controlled page breaks |
| Bad alignment | Columns moved on large statements | Widths followed changing text | Stable width rules and text wrapping |
| Missing text | Names or symbols appeared blank | Default font lacked characters | Embedded Unicode fallback font |

### Why these defects fit one story

All four lived in the PDF rendering path.

One test set could cover them together.

The service did not change financial transaction values.

---

## 10. Library choice

| Option | Good part | Main cost | Decision |
|---|---|---|---|
| Pandas | Easy table shaping | Heavy for PDF work | Remove from request path |
| WeasyPrint | Strong HTML and CSS | Native packages and larger build | Rejected for this service |
| Python PDFKit | Familiar HTML conversion | External binary and packaging | Rejected for simpler deploys |
| XHTML2PDF | Python fit and enough layout control | Limited modern CSS | Selected and tested deeply |
| PyPDF2 | Good for editing existing PDFs | Poor fit for HTML table rendering | Not selected |

### PDF conflict in the behavioral file

The behavioral PDF uses both XHTML2PDF and PyPDF2.

This version keeps XHTML2PDF because it fits the described work.

---

## 11. Testing

### Unit tests

- Date range validation
- Posted transaction ordering
- Empty statements
- Negative and reversed transactions
- Unicode text escaping
- Column width rules
- Page header repetition

### Golden-file tests

The 32-file set covered:

- six bank formats;
- one-page and multi-page statements;
- long merchant names;
- Indian names and currency symbols;
- large credit and debit values;
- reversals and refunds;
- empty descriptions;
- 1,000-plus transaction rows.

### Performance tests

- Warm p50, p95, and p99 duration
- Cold-start duration
- Peak memory
- Output file size
- 1, 100, 500, and 1,000-row statements

### Release checks

- Feature flag split traffic using an account-ID hash.
- Internal accounts
- 10% traffic
- 50% traffic
- Full traffic
- Old renderer ready for rollback

---

## 12. Data and security

Bank statements may contain sensitive financial data.

The design used these controls:

- Every request checked business and account ownership.
- Logs stored request IDs, not statement rows.
- Test fixtures used sanitized data.
- Generated PDFs stayed in private S3 storage.
- Download links expired after fifteen minutes.
- S3 objects expired after seven days.
- HTML values were escaped before rendering.
- The service never trusted a client-supplied S3 key.
- Access logs supported later review.

### Upstream bank-data rule

The bank partner owned the source transaction data.

The service owned normalization and rendering.

If totals differed, we compared our normalized copy with the source response.

We never changed a bank balance to make reconciliation pass.

---

## 13. Metric proof

### PDF time

```text
(8.0 - 4.8) / 8.0 × 100 = 40%
```

The p99 value captures the slowest one percent of requests.

P95 still moved from 5.0 seconds to 3.0 seconds.

### Ticket reduction

```text
(18 - 5) / 18 × 100 = 72.2%
```

The comparison used four weeks before and four weeks after.

### Guard against weak claims

Traffic growth can change raw ticket counts.

A better measure is tickets per 10,000 statement downloads.

Use the raw weekly values only as practice numbers.

---

## 14. Critical-feedback story

### Question

“Tell me about critical feedback you received.”

### Answer

“My first renderer change improved speed, but my test data was too simple. My manager and a senior engineer showed me two complex statements with broken tables.

I accepted that I had optimized one measure while missing output quality. I rolled back the new path, asked for more examples, and built a 32-file test set.

I fixed page breaks, widths, and Unicode fonts. The final version kept the 40% speed gain and passed every layout case.

The lesson was simple. I now test real user shapes before calling an optimization complete.”

---

## 15. Question bank

### Product and ownership

1. **What did the service do?**  
   It built downloadable PDFs from normalized bank transactions.

2. **Did you build the service?**  
   No. I worked on the team that ran it and volunteered for these defects.

3. **Was this full-time work?**  
   Yes. I was a full-time Software Engineer.

4. **How large was the tech team?**  
   Around 15 people, including interns.

5. **Who worked with you?**  
   A senior backend engineer, support lead, and product manager.

6. **When did this happen?**  
   The fixes ran from late May through June. I tracked tickets through July.

7. **Why did it matter?**  
   Businesses used statements for bookkeeping and cash-flow checks.

8. **Why call these the top four defects?**  
   They were the four largest PDF ticket groups during two sprints.

### Root-cause analysis

9. **How did you start?**  
   I grouped tickets, found request IDs, and recreated each shape.

10. **How did you find the slow code?**  
    I timed imports, data shaping, templating, and rendering separately.

11. **How did you know the bank was not slow?**  
    Source-data time stayed stable. Rendering consumed the slow section.

12. **What was the hardest bug?**  
    Multi-page tables, because simple files never showed it.

13. **Why did the first tests miss it?**  
    They used short statements with simple text.

14. **How did support help?**  
    Support gave timestamps, account shapes, and screenshots.

15. **Did you use customer data locally?**  
    No. I recreated the shapes with sanitized values.

16. **What was your five-whys chain?**  
    Slow download led to heavy rendering, then an unsuitable library.

### PDF design

17. **Why was Pandas slow?**  
    The service loaded a large data library for simple table work.

18. **Why XHTML2PDF?**  
    It fitted Python, supported our layout, and packaged simply.

19. **Why not WeasyPrint?**  
    It was slower on our largest statements and needed heavy native libraries.

20. **Why not PDFKit?**  
    It needed an external binary and added deployment work.

21. **Why not PyPDF2?**  
    It edits PDFs well but does not render HTML tables well.

22. **How did you repeat table headers?**  
    The template marked header rows for each new page.

23. **How did you stop row cuts?**  
    I applied page-break rules to table groups.

24. **How did you fix alignment?**  
    I used fixed column rules and wrapped long text.

25. **How did you fix special characters?**  
    I embedded a Unicode fallback font.

26. **Did the output remain identical?**  
    Values did. Layout improved for large and Unicode cases.

27. **How did you prevent HTML injection?**  
    I escaped every bank and user text field.

### Data correctness

28. **Who owned the ledger?**  
    A bank or banking partner owned the source records.

29. **What data did your service store?**  
    It used normalized rows and stored generated PDFs briefly.

30. **How did you check totals?**  
    Credits, debits, and balances matched the normalized input.

31. **What if source data was wrong?**  
    We raised the mismatch with the bank partner.

32. **How did you handle pending transactions?**  
    The statement followed the product rule for posted entries.

33. **How did you handle timezones?**  
    User periods used IST. Source timestamps were normalized first.

34. **Could another user change the account ID?**  
    The API checked business membership and account ownership.

### Testing and release

35. **How many test files did you use?**  
    Thirty-two sanitized files across six bank formats.

36. **What did automated PDF tests check?**  
    Text, totals, page count, headers, and required labels.

37. **How did you check visual layout?**  
    We reviewed a small golden set after each renderer change.

38. **How did you load test it?**  
    I used statements from one to 1,000 rows.

39. **How did you release safely?**  
    Internal users, then 10%, 50%, and full traffic.

40. **What was the rollback?**  
    The old Pandas-and-Matplotlib path stayed behind the flag for one week.

41. **What did you monitor?**  
    p95, p99, errors, memory, PDF size, and ticket tags.

42. **Did your first release fail?**  
    It improved speed but broke complex layouts.

43. **What did you do first?**  
    I rolled it back and expanded the test set.

### Metrics

44. **How did you get 40%?**  
    P99 fell from eight seconds to 4.8 seconds.

45. **Why p99?**  
    It captured rare slow statements hidden by the average and p95.

46. **How did tickets change?**  
    Weekly PDF tickets fell from 18 to five.

47. **Could another change explain that?**  
    We checked the same ticket tags and equal four-week windows.

48. **Did CPU cost fall?**  
    Memory and duration fell, but the resume omits unproven cost.

### Team and behavior

49. **Did anyone disagree with your library choice?**  
    The senior engineer challenged complex-layout support.

50. **How did you handle that feedback?**  
    I accepted it, rolled back, and added real-world tests.

51. **What deadline did you have?**  
    Two sprints for the four defect groups.

52. **How did four projects fit about six months?**  
    This came first. The projects were scoped and sequential.

53. **What did you sacrifice?**  
    I delayed visual cleanup until correctness tests passed.

54. **What would you do differently?**  
    Build the real-layout test set before comparing libraries.

55. **What was your largest mistake?**  
    I judged the first version using only simple statements.

56. **How did you regain trust?**  
    I acted quickly and made the missing checks permanent.

57. **Why did you leave after about six months?**  
    Use your real reason. Keep the answer short and neutral.

58. **What did this teach you?**  
    Performance, correctness, and presentation must ship together.

59. **Why did you ship the first version to everyone?**  
    We had no review gate. I judged layout risk too narrowly.

60. **Pandas cannot render PDFs. What did the old path do?**  
    Pandas built the table. Matplotlib’s PDF backend rendered it.

61. **Why were warm requests also slow?**  
    Every request still built and styled a new DataFrame.

62. **How many statements ran each day?**  
    About 3,000 on normal weekdays, with month-end peaks.

---

## 16. Sources

- Behavioral PDF, pages 15–17, 48–51, and 58–61: `/Users/nvchinta/.kiro/crew/uploads/118ab7473f7c40299dcba14c5d12a86d_Amazon_behavioural_dj.pdf`
- [Entrackr: Mewt’s June 2022 seed round](https://entrackr.com/2022/06/mewt-raises-4-6-mn-in-seed-round/)
- [Forbes profile: Mewt](https://www.forbes.com/profile/mewt/)

Public-source text was rephrased.