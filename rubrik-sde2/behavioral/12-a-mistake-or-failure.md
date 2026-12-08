# 12. A mistake or failure

Index: [00-index](00-index.md) · Related: [16-critical-feedback](16-critical-feedback.md), [25-strengths-and-weaknesses](25-strengths-and-weaknesses.md)

## 1. The question

- "Tell me about a time you made a mistake."
- "Tell me about a time you failed."
- "What would you do differently?"
- The Rubrik doc says: "It's okay to make mistakes; focus on how you handle them and learn from them."

## 2. What the interviewer listens for

- A real mistake with a real cost, not a hidden brag.
- You own it. No blame.
- What you did in the first hours, and what you changed for good.
- A concrete habit that is different today.

## 3. Best story and source

**The PDF speed-up that broke real statements (SuperPe).** I replaced a slow PDF path and shipped it to everyone with only simple test files and no second reviewer.
Source: `/Users/nvchinta/.kiro/crew/workspace/interview-prep/superpe-mewt/01-bank-statements-microservice.md` (sections 7 and 14) and the behavioral PDF (Questions 12 and 15). I follow the prep file where they differ: XHTML2PDF (the PDF also says PyPDF2), a rollback, and P99 in seconds (the PDF says 100 ms to 60 ms).

## 4. STAR-style answer (about 2 minutes)

**Situation.** "At SuperPe, business owners downloaded PDF bank statements. Support kept getting four kinds of complaints: slow PDFs, tables cut at page edges, columns out of line, and missing characters in some names. It was not my main area. But it hurt users, so I asked my manager to let me own the four groups. I was given [CONFIRM: practice value, two sprints]."

**Task.** "Find each root cause and fix it without changing any statement data."

**Action.** "I profiled the old path. It used Pandas and Matplotlib to make a PDF, which is heavy for a simple table. I tested three libraries and picked XHTML2PDF for speed and layout control.

Here is the mistake. My test set had only short, simple statements. I judged the change low risk, because the numbers did not change. We had no review rule for that kind of change, and I shipped it to everyone with no second reviewer. Speed improved. A few days later, my manager and a senior engineer showed me complex statements with broken page splits and bad alignment.

I did not defend it. I rolled it back and asked for the broken cases. I built [CONFIRM: practice values, 32] sanitized test statements from [CONFIRM: six] bank formats. I fixed page breaks with repeated headers, set stable column widths, and added a font with the missing characters. I also escaped free-text notes. For the second release, the senior engineer reviewed it, and I used a feature flag to release in stages. [CONFIRM: practice values: internal accounts, then 10%, 50%, then everyone, with the old path kept for a week.]"

**Result.** "PDF generation became about 40% faster, and it stayed faster after the fixes. [CONFIRM: practice values: P99 from about 8.0 seconds to about 4.8, weekly statement tickets from 18 to 5, and no repeats in four weeks.]"

**Lessons learned.** "Speed is one part of quality. A faster wrong document is worse. Test data must match real user shapes. And any change that touches output users see needs a second reviewer and a staged release. I now do both."

**Safe version (say this until you confirm the numbers).** "I made PDF statements about 40% faster, but I tested only simple files. Complex statements broke, so I rolled back and fixed page breaks, column widths and fonts. I built a bigger test set from real bank formats. I don't remember the exact counts. What I know is the order: rollback, real test data, review, staged release."

## 5. 30-second version

"At SuperPe, I made PDF statements 40% faster, but I tested only simple files and shipped without a second reviewer. Complex statements broke. I rolled back, built a larger test set from real bank formats, fixed the layout, and released in stages with a review. The result stayed about 40% faster."

## 6. Follow-ups

**"Why did you ship without a review?"**
"I judged it low risk because it only changed how the PDF is drawn. We had no formal gate for that kind of change, and I had access. That was my mistake. I did not ask for a second pair of eyes."

**"Did customers see broken PDFs?"**
"[CONFIRM.] The prep file says my manager and a senior engineer found it a few days after the release. Say what you remember about user impact. Do not guess."

**"Why XHTML2PDF and not the others?"**
"WeasyPrint had better CSS but was slower on our 1,000-row tests and needed heavy native libraries in Lambda. PDFKit needed an external binary and was harder to style. XHTML2PDF fit our Python service."

**"What do you do now before a release?"**
"I test with real shapes, I ask for a review on user-visible output, and I release in stages with the old path behind a flag. I watch P95, P99, errors and tickets."

**"What is a mistake you are still learning from?"**
"Estimating. I missed a launch by four weeks on the AI quality gate because I only counted code. See [07-agile-and-estimation](07-agile-and-estimation.md)."

## 7. Backup story

**A wrong marketplace ID in a config lookup (Amazon).** I wrote code in July that sent a marketplace ID where the config store expected a country. I found and fixed it in September, in two small changes. Source: `/Users/nvchinta/.kiro/crew/workspace/interview-prep/dynamic-brd.md`, Q29 and the CR table. I do not know how many users it affected [CONFIRM]. A second backup: a pinning change that called a gateway not yet available in one production region, so launches failed until the team switched to the older client. Lesson: check every new dependency in every region before release.

## 8. [CONFIRM] in this file

1. SuperPe numbers (8.0 to 4.8 s, 18 to 5, 32 files, 10/50/100) are practice values.
2. Whether customers saw the broken PDFs.
3. The two backup stories: confirm facts before telling them.
