# Review round 2, line infor-d (Infor project 4: web workers dashboard)

Reviewed: DELIV/infor/04-web-workers-dashboard.md (63,499 bytes, 523 lines) against the whole prep file (header, SAFE MODE, sections 0 to 9, question groups A to R), coverage-map.md, term-map.md, review-round-1.md and response-round-1.md. Context read: DELIV/infor README.md, 00-context.md, glossary.md, and the grep of 02 and 03 for the LFSO and volume-driver facts.

## Counts

| Item | Count |
|---|---|
| Open questions, must | 2 |
| Open questions, should | 11 |
| Open questions, total | 13 |
| Rule violations | 5 |
| Earlier questions (R1-01 to R1-17, V-1 to V-6) | 22 resolved, 1 partly (R1-03), 0 not resolved. 23 earlier IDs in all. |
| Lint | 0 violations (run on the DELIV file) |
| number_coverage.py | 11 of 446 prep figures missing. All 11 are section references (0.2, 0.3, 0.4, 0.7, 3.1, 3.2, 3.4, 3.8), not data. No open question from it. |
| Coverage-map rows spot-checked | 36 of 52, against the DELIV text. 33 hold. 3 have gaps: 3.4 (worker reply rules), 3.5 (parser and bad rows), 4D (D4, D6). See R2-02, R2-04, R2-05, R2-11. |

Overall: round 1 fixes are real. Each "resolved" claim was tested against the text (table below). The file now holds the prep answers for A5, G3, G4, B3, C1, P1, P13, N6, R12, R13 and P2 as the response says. Remaining gaps are one wrong cross-reference, the failure and decision rules inside the worker, three small data-handling facts, and a few minor prep answers. Round 1's rule problems were removed, but the same kind of text (bullet-wording verdicts, source notes) is still in the file.

## Open questions

| ID | Severity | DELIV file and section | Prep reference | Question | What would resolve it |
|---|---|---|---|---|---|
| R2-01 | must | 04, section 2 ("Where the forecast series comes from"); check sections 17, 18 | Section 4R R12, R14; 4P P24 | The text calls LFSO "the integration project's service". The sibling files say the opposite: LFSO is project 2 (the defects file), and the integration service with the ERP and payroll APIs is project 3. A reader following the link would open the wrong project. Which project is the forecast module, and which is the integration service? | Reword: "LFSO, the forecasting and schedule optimization module (project 2)". In sections 17 and 18 say "the ERP integration service (project 3)". Keep the DST lesson sentence, which matches 02 (92, 96 and 100 slots). |
| R2-02 | must | 04, sections 7 and 9.2 (step 4), 9.5 | Section 3.4 sketch and notes; 4C C8 | The template says each flow step must say which step decides each outcome. The worker's reply rule is not stated as a rule: a load ends in "cancelled" when the abort signal was set, in "error" otherwise (status from the failed response, or 0), and in "result" only when both calls of the group succeeded. The text never says that a group holds two calls (plan and actuals) fetched together, so a failure of either call fails the whole group, or that a non-OK response is turned into an error carrying its status before the parse. Where does a reader learn this? | Add three short sentences to 9.2 step 4 or section 7: (a) both calls start together and any one failure fails the group; (b) a non-OK response becomes an error with its status; (c) in the failure path, an abort gives "cancelled", anything else gives "error" with the status or 0. |
| R2-03 | should | 04, sections 5, 6, 9.1 (steps 3) | Section 2 Situation; 3.6; 4A A8 | "Variance in percent" and "coverage gaps" are named four times (sections 2, 5, 9.1 and 6) but never defined. Which series is compared with which, what the sign means, what happens when the base is 0, and what makes a coverage gap? A new engineer cannot say what the variance array holds. | Add one short definition for each to section 6 (Buffers), or state in the hand-over that the prep gives no formula. If added, use only the three series and words the prep uses (forecast, scheduled, actual) and no new numbers. |
| R2-04 | should | 04, section 6 (Slot index), 18 | Section 3.5 | The parser is described only as "read straight from the string". The prep gives its rule: fixed character positions for year to minute, the character at position 19 decides "Z" or an offset, seconds are not read (all rows are on 15-minute marks), the sign and the hours and minutes of the offset are subtracted, and only one known format is handled. What happens with any other format? Why are seconds ignored? | Add three sentences to section 6, in the text or as a mini table (position, field). Say "one known format; others are not handled" as the trade-off already says "hand-written parser for one known format". |
| R2-05 | should | 04, sections 6, 10, 13 | Section 3.11 item 1; 3.5 | Section 13 lists tests for "missing intervals" and "nulls", and section 6 says padding is zero. The text never says what the sum does with a missing interval, a null value, or a row whose slot falls outside 0 to the store's week length. Is it counted as 0, skipped, or an error? | One sentence in section 6 or 10 saying what the aggregation does for each case, or the hand-over lists it as not recorded. |
| R2-06 | should | 04, section 8 (Pool size) | Section 3.7 sketch; 3.0 fact 9 | The sizing rule is given, but not the edge cases in the prep's code: when the browser does not report a core count the pool assumes 2 (so 1 worker), and the result is never below 1. Section 8 only says the count "may be under-reported". What size does the pool take when the count is missing? | Add one sentence: missing count is read as 2; size is at least 1; at most 4. |
| R2-07 | should | 04, section 20 (step 5), 14 | Section 4K K1, K3 | The prep says most of the time went to "the transforms and the tests". The timeline says "most of the time went to steps 4 and 5", and step 4 is cancel, stale results, retries and the fallback, not the transforms. The prep plan (K3) has no separate transforms step. Is the split right? | Reword the note to the prep's words: most of the time went to the transforms and the tests; keep the order profile, one group, pool, cancel and fallback, tests; place the transforms inside "tests and transforms" without naming a step number for the time claim. |
| R2-08 | should | 04, sections 2 and 3 | Section 4D D4, D6, D7 | D4: why the worker uses plain fetch (the HTTP client lives in Angular's dependency injection on the main thread, and the worker has no Angular). D6: Angular 12 with TypeScript 4. Neither is in the text; section 7 says only that interceptors do not run in a worker. Why can the worker not simply reuse the HTTP client? | Add one sentence to section 7 for D4 and "TypeScript 4" to the product line in section 2. |
| R2-09 | should | 04, section 13 (item 3) | Section 4R R6 | R6 has two checks of a real transfer: the real-browser test of length 0 (present) and a developer-tools look at the main thread, with no large copy task when the result lands. The second is missing. | One sentence in section 13 item 3. |
| R2-10 | should | 04, sections 17 and 8 | Section 4G G7; 3.9 | G7 gives the meaning of "usable" with an analogy to Time to Interactive for one view. The first open of the route skips the debounce (3.9) so that the debounce adds nothing to the time-to-usable figure. Section 8 says the first open skips the debounce but section 17's row does not link the two, and the analogy is missing. Does the debounce count in the 2.8 s? | Add to the section 17 row: the first open skips the 250 ms wait, so it is not inside the 2.8 s; the measure is like Time to Interactive, but for one view. |
| R2-11 | should | 04, sections 8, 9.5, 15 | Section 0 facts 7 and 11 | Two small platform facts from the prep are lost. Fact 7: the Event Timing API (Chrome 76 and later) is what measures real input delay. Fact 11: the Angular guide's example of a place without workers is server-side rendering, and the generated snippet is guarded by a check that workers exist. Section 8 has the guard; section 9.5 and 15 name neither SSR nor the Chrome version. | Add "Chrome 76 and later" to section 15 and "for example server-side rendering" to the fallback row of 9.5. |
| R2-12 | should | 04, Glossary "Public references" (and glossary.md of the folder, which this file does not own) | Section 9 Sources | The prep cites two Chromium issues: no CPU throttling on worker threads, and the hang dialog's input-acknowledgement timeout. The text states both facts (sections 9.6 step 4 and 12) but the references table lacks both, and lacks the IDS virtual scroll page. Can a reader check these two claims? | Add the two issue titles and links and the IDS virtual scroll link to the table (public links are allowed there). |
| R2-13 | should | 04, section 7 (Interfaces) | Section 3.4 notes | Small worker rules: the worker keeps a map of running loads by request ID, so a cancel finds the right controller; an unknown message type is ignored; an init or a token message only replaces the stored token and gets no reply; the entry is removed when the load ends. The text has the messages but not these rules. | One short paragraph under the message table. |

## Rule violations

| ID | DELIV file:line | Text | Rule |
|---|---|---|---|
| V2-1 | 04:7 | "An earlier wording of the same bullet said ... Both parts of that wording were corrected" | 3.3: a bullet-wording verdict. The coverage map marks bullet-wording verdicts as skipped. State the facts only (the calls were parallel; about 150 ms remains) in section 2. |
| V2-2 | 04:41 to 47 (table "Part of the original bullet wording / Check / Verdict") | Column "Verdict" with "Technically wrong", "Realistic", "Name the metric", "Replace with the measured before and after" | 3.3: bullet-wording verdicts. Keep the Check column as facts (for example "HTTP calls are asynchronous; workers help with parsing and math") in a table headed "Claim, fact". Drop the Verdict column. |
| V2-3 | 04:486 | "The sources give the order of the steps but no dates for each step, and no ship date." | 3.4 and 3.7: a source note in the text. Say "Dates for the single steps and the ship date are not part of this description" in the hand-over, not here; the text can just give the order and "about six weeks". |
| V2-4 | 04:27 | "How the display rounds the numbers is not known." and "The old dashboard is not claimed to have had the same defect; the new code was written to avoid it." | 3.4: "not recorded" statements belong in the hand-over. Also, "not claimed" is interview coaching wording (prep R13: "I won't claim it did"). Reword to facts: "Display rounding is not described. The new code gives each store its own week length." |
| V2-5 | 04:490 | "Moved to a short frontend task in the WFM web UI" | 3.3: personal background (prep L3, the first frontend task), which the coverage map marks skipped. Start step 1 at "Profiled the labor dashboard". |

No names, aliases, emails, URLs outside the Public references table, tracking IDs, code identifiers or tags found by lint or by reading the whole file. Public names (Angular, webpack, Karma, Jasmine, Float32Array, ArrayBuffer, TextDecoder, PerformanceObserver, HttpClient) are allowed. "Infor Design System", "WFM" and "LFSO" are the employer's product names. No first-person text. Ownership text: roles only (QA, UX, API team, senior engineer, product owner).

## Earlier questions

Each "resolved" claim was tested against the DELIV text, not the response.

| ID | Status | Note |
|---|---|---|
| R1-01 | resolved | Forecast series source, unrounded hours, gap to the schedule and the DST lesson are in section 2. Test: the wording that says LFSO is "the integration project's service" is wrong; see R2-01 (new). |
| R1-02 | resolved | Section 16 lead-in says design points, not bugs; the 401 single-flight rule is in section 10 and says "a design rule, not a bug". Section 9.4 and 18 consistent. |
| R1-03 | partly | The timeline has steps with no split months and no ship date, the Angular 13 row is gone, section 17 says "six-week project". Two leftovers: the "most of the time" note names steps 4 and 5 (R2-07); the sentence "The sources give the order..." is a source note (V2-3). |
| R1-04 | resolved | Section 2: async and await helps with waiting, the code after the await still runs on the main thread. |
| R1-05 | resolved | Section 9.6 step 4: what froze, the CSS spinner, the hang dialog timeout. Checked against prep P1 and the "Do not claim" list. |
| R1-06 | resolved | Section 9.6 step 5. |
| R1-07 | resolved | Section 9.6 step 7 has both reasons (median of 5, 4 times). |
| R1-08 | resolved | Section 9.2: five-step mini-flow for the ArrayBuffer option, with the text decoder, the zone cost and the interceptors. |
| R1-09 | resolved | Section 6 (Buffers): 32-bit drift, 64-bit sums. |
| R1-10 | resolved | Section 7: no DOM, window, document or local storage; can use fetch, timers, IndexedDB, web sockets. |
| R1-11 | resolved | Section 7 table: status 0 means not an HTTP response (network error or crash). The pool's timeout is in sections 8, 9.5 and 10. |
| R1-12 | resolved | Section 17 (longest task row) points to section 15; section 15 points back to section 17. |
| R1-13 | resolved | Section 6 (Grid rows): full dataset in, visible rows only, fixed row heights, 2,240 rows built in a few ms. |
| R1-14 | resolved | Section 22 has the 6.5 s to 2.8 s versus about 6 s and about 3 s row, plus the bytes row and chart-points row. No drafting history left. |
| R1-15 | resolved | Section 9.2 step 3: cookie-only app posts nothing at creation. Section 11 covers recreate with init. |
| R1-16 | resolved | Section 17 lead-in: production sizes unknown, 40 stores is test data. |
| R1-17 | resolved | Section 14: three cuts (chart rendering in a worker, a cache, a pipeline check). |
| V-1 | resolved | Section 16 now reads "design points the team handled". |
| V-2 | resolved | Gone from section 22. |
| V-3 | resolved | Gone from section 22. |
| V-4 | resolved | Gone from section 22. |
| V-5 | resolved | Section 8 kill-switch row: "A design idea; no use of it is described." |
| V-6 | resolved | Section 20 has no date parenthesis. |

Arithmetic re-checked after the fix round: 215,040; 645,120; 53,760; 430,080; 648,960; 2,595,840; 60,480; 161,280; 3.7 s; 0.6%; 18,063,360. All agree with prep section 6 and between sections 6, 12 and 17. Pool-size table, debounce arithmetic (5 clicks in 2 s is about 400 ms), and 150 ms from at least five tasks agree.

## Design details the writer added beyond the prep files

The hand-over says none. Reading shows these; none contradicts the prep:

| Item | Where | Check |
|---|---|---|
| Wording "a text decoder, then the JSON parse" for the ArrayBuffer option | 9.2 | In prep B3. Fine. |
| "Idempotent math: retries are safe" | 10 | Derived from the pure-function design. Fits the prep. |
| "A group much bigger than the rest ... size groups by row count" | 10 | Prep R9. Fine. |
| Section 18 "Week start source" row detail (parts-formatting loop) | 18 | Prep R8, P12. Fine. |
| Timeline step grouping (steps 1 to 6) | 20 | Order from prep K3; step 5 grouping is the writer's; see R2-07. |
| Hand-over still says "section 20 dates are the prep's ... 'Jan 2022' ... approximation" | handover-v1.md | Out of date after fix round 1: the timeline has no month split now. Not a DELIV problem; the hand-over note could be fixed or left. |

## Notes for the fix round

- Fix R2-01 first. It is one clause and the only cross-file error.
- R2-02 and R2-03 to R2-05 are the facts a new engineer asks for when rebuilding the worker and the aggregation. Where the prep is silent (variance and coverage formula, missing-row handling), say "not recorded" in the response file, and add nothing invented.
- The rest are one-sentence additions. Keep every fix inside the template.
