# Review round 3 (last), line infor-d (Infor project 4: web workers dashboard)

Reviewed: DELIV/infor/04-web-workers-dashboard.md (about 65 KB, 22 sections plus Glossary and Public references) against the whole prep file (SAFE MODE, sections 0 to 9, question groups A to R, 3.1 to 3.14 sketches), coverage-map.md, term-map.md, handover-v1.md, review-round-1/2.md and response-round-1/2.md. Context: rule 3.4 (non-Amazon line) lets the writer add design detail that fits the prep and public tool docs, and derive a number from prep numbers with the math shown.

## Counts

| Item | Count |
|---|---|
| Open questions, must | 2 (R3-01, R3-02) |
| Open questions, should | 4 (R3-03 to R3-06) |
| Open questions, total | 6 |
| Rule violations | 6 (V3-1 to V3-6; none is a name, URL, ID, tag or code identifier) |
| Earlier questions (R2-01 to R2-13, V2-1 to V2-5) | 16 resolved, 0 partly, 2 not resolved (R2-03, R2-05; both reopened below as R3-01, R3-02). R1 items were closed in round 2. |
| Lint | 0 violations (run on the DELIV file). `--camel` list holds only public names (ArrayBuffer, Float32Array, OnPush, PerformanceObserver, HttpClient, forkJoin and the like). |
| number_coverage.py | 11 of 446 prep figures missing. All 11 are section references (0.2, 0.3, 0.4, 0.7, 3.1, 3.2, 3.4, 3.8), not data. No open question from it. |
| Coverage-map rows spot-checked | 38 of about 56, against the DELIV text. 36 hold. 2 have small gaps: 4G G6 (what the 80 ms task is, R3-04) and 4N N9 (scope word "overhauled", R3-05). |
| Arithmetic re-checked | 215,040; 645,120; 53,760; 430,080; 162,240 floats; 648,960 and 2,595,840 bytes; 0.6%; 161,280; 2,240 x 27 = 60,480; 18,063,360; 1,100 x 2 x 96 x 7 = 1,478,400 (about 1.5 million). All agree between prep and sections 6, 12, 17. DST arithmetic (668, 672, 676, 167/168/169 hours) agrees. |

Overall: every round 2 fix was tested against the text and holds. The file is close to final. What is left is the two "not recorded" items (the worker's variance and coverage-gap rules, and what the sum does with a missing, null or out-of-range row). Rule 3.4 can settle both without a new number; the proposed answers are below. Four smaller points and six wording points remain.

## Open questions

| ID | Severity | DELIV file and section | Prep reference | Question | What would resolve it |
|---|---|---|---|---|---|
| R3-01 | must | 04, sections 2, 5, 6 (Buffers), 9.2 step 5, 13 item 1 | Section 2 Situation ("variance in percent", "gaps where coverage was too low"); 3.2; 3.6 ("a variance array"); 3.11 ("rounding of variance"); 4A A8; 4J J3 ("over or under the forecast"); 4R R12 ("the gap against the schedule") | Variance and coverage gaps are named in seven places and are the two derived outputs of the aggregation module, but no rule is given: which series is compared with which, what the sign means, what happens when the base is 0, at what level (interval, hour, day) it is computed, what makes a coverage gap, and in which step (worker or main thread) it is produced. A new engineer cannot rebuild the variance array or explain a "gap" row. Round 2 marked this "not recorded". Rule 3.4 allows it: the prep words fix the three series and the meaning. | Add one short "Derived measures" paragraph to section 6 (Buffers) and one clause in 9.2 step 5. Proposed, from the prep's own words and no new numbers: (a) coverage gap at an interval = forecast minus scheduled when scheduled is below forecast, otherwise 0 (A8: gaps show understaffed; R12: gap against the schedule); gap totals are summed per hour, day and department like the other series. (b) variance in percent = (actual minus forecast) divided by forecast x 100 (J3: labor over or under the forecast), computed from the 64-bit hour, day and department sums, not from the 32-bit interval values, then shown at 2 decimals (E8: displayed values at 2 decimals; 3.11 tests "rounding of variance"). (c) when the forecast base is 0 the variance is left blank, not 0 or infinity, so no NaN reaches a total (same NaN rule as the padding rule). (d) both are produced inside the worker's aggregation module (3.1 lists "variance, gaps" in the worker step), per store, so the main thread only merges. List this under "design detail added (rule 3.4)" in the response file. If the writer prefers scheduled against forecast for the variance, say so and use it everywhere; do not leave it open. |
| R3-02 | must | 04, sections 6 (Slot index, Padding rule), 10, 13 item 1 | Section 3.11 item 1 ("missing intervals, nulls"); 3.5; 3.6 ("a new Float32Array starts at 0"; "a bug that reads too far adds nothing instead of NaN") | Section 13 lists tests for "missing intervals" and "nulls", but nothing says what the sum does for a missing interval, a null value, a row whose slot is below 0 or at or past the store's week length, or a repeated row. Is each counted as 0, skipped, or an error? A reader cannot explain what the test asserts. Round 2 marked this "not recorded". Rule 3.4 allows it. | Add one short list to section 6 (after the slot index) and a pointer in 10. Proposed, from the prep's own mechanics and no new numbers: (a) a missing interval is never written, so its slot keeps the starting value 0 and adds 0 to every rollup (the typed array starts at 0); (b) a null value is skipped, not added, so it cannot turn a total into NaN; (c) a row whose slot is outside 0 to the store's own week length minus 1 is skipped, so it never writes into padding or into the next store's block; (d) a row with an unreadable start time (a format other than the one known format) is skipped, not guessed. State that skipped rows are not counted as errors and the group still returns a result. Say plainly that these are the rules the tests check. List under "design detail added (rule 3.4)". |
| R3-03 | should | 04, section 6 (Chart points, Grid rows), 9.2 step 5 | Section 3.6 (hourly stride 169; 167, 168 or 169 hours); 3.8 (district line by store-local hour; fall week repeated 1 a.m. added into one point; spring week missing 2 a.m. adds nothing; DST store's "1 a.m. (2nd)" column) | The text says the repeated 1 a.m. hour is "added into the one 1 a.m. point" and the missing 2 a.m. adds nothing, but not how the aggregation knows which real hour is the repeated or missing one. The store sends only its week start and week length. How does a slot index become an hour of the store-local week, and how does the district line line up a 676-slot store with a 672-slot store? | Add 3 sentences to section 6 (Chart points), using only prep facts: the week starts on Sunday at the store's local midnight (prep 3.5, "Sunday 00:00 in America/Chicago") and both clock changes in the prep (March 14, November 7) fall on that first Sunday. So the hour of the store-local week is the real hour counted from the week start, shifted by one after 1 a.m. on the first day when the week is 676 slots (the repeated hour maps to the same local hour) and shifted the other way after 2 a.m. when it is 668. The week length tells the aggregation which case applies, so no extra field is needed. If the writer judges this goes beyond the prep, say in the response that the mapping is a rule-3.4 design detail. |
| R3-04 | should | 04, section 17 (longest task row) and 12 ("Size of main thread work left") | Section 4G G6 ("About 80 milliseconds, mostly drawing the charts and the first grid rows"); 4B B10 | The text gives the 80 ms figure and the "at least five tasks" arithmetic, but not what the longest remaining task was. G6 and B10 say it was mostly the chart draw and the first grid rows. | Add to the longest-task row: "the longest task left is mostly the chart draw and the first grid rows". Keep the "split was not logged" note already in the arithmetic. |
| R3-05 | should | 04, section 3 (In scope) or section 2 | Section 4N N9 ("It's one screen's data path... I didn't redesign the frontend") | The bullet says "overhauled". The prep's answer gives the scope: the data path of one screen, from the fetch to the arrays, not the whole frontend. The text lists in scope and out of scope but never states this scope in one sentence, so a reader cannot say how big the change was. | One sentence in section 3: "The change rebuilt the data path of one screen, from the fetch to the number arrays; it did not redesign the frontend or the screen." |
| R3-06 | should | handover-v1.md (work file, not DELIV); response file for round 3 | Rule 9.4 and 10.5 | The hand-over still says "design detail added beyond the prep files: none" and mentions a "Jan 2022 approximation" that is no longer in the file. After rounds 1 and 2 the file has additions (parser table, pool edge cases, worker rules, Chromium links), all from the prep, and soon the R3-01 to R3-03 rules, which are rule-3.4 details. | In the round 3 response, list every design detail added (R3-01 formulas, R3-02 row rules, R3-03 hour mapping) and fix the stale lines in the hand-over or state they are superseded. |

## Rule violations

| ID | DELIV file:line | Text | Rule |
|---|---|---|---|
| V3-1 | 04:526 | "7. Use precise words. "Eliminated" was too strong; the measured number is the honest claim." | 3.3: a bullet-wording verdict (coaching). Replace with a fact lesson, for example: "Name what the number measures. Main-thread blocking is the measured result; it is not the same as page load time or zero blocking." |
| V3-2 | 04:527 | "8. Learn fast from docs. Web Workers were new: the MDN worker guide and the Angular guide plus a small demo with a transfer, checked in the developer tools that the buffer really moved, came before the real code." | 3.3: personal background and who-did-what (the prep's M3 and L3 stories are marked skipped in the coverage map). Rewrite as a neutral lesson: "Check a new browser feature with a small demo first, and confirm in the developer tools that a transferred buffer really moves (length 0 on the sender)." Drop "were new". |
| V3-3 | 04:225 | "A design idea; no use of it is described" | 3.4 and 3.7: a source note. The fact is already in the row. Remove the sentence; the hand-over holds the "no use described" note. |
| V3-4 | 04:138 | Back-ticked "`week start`" and "`intervals in a week`" (also the message names init, token, load, cancel, result, error, cancelled in the section 5 and 7 tables) | 4.2: these are the code's field and message-type names in code font. Write them as plain words without code font: "the store's week start (a UTC instant)", "the store's week length in intervals", and "an init message", "a load message" and so on. The message table can stay if the names are plain words, not code-font names. |
| V3-5 | 04:241 | "forkJoin of 8 HttpClient calls" | 4.2: a function name. HttpClient is a public name and allowed; forkJoin is a public RxJS operator but is a function name. Write "a join of 8 HttpClient calls (wait for all)". |
| V3-6 | 04:39 | "The technical correction behind the wording." and the Claim and Fact table above it | 3.3: points at the bullet's wording. The facts are right and are kept. Rename the lead-in "How the work splits between waiting and computing" and keep the table headed "Common claim, fact". |

No names, aliases, emails, URLs outside the Public references table, tracking IDs, tags, or first-person text found by lint or by reading the whole file. Roles only (district manager, QA engineers, UX team, API team, senior engineer, product owner). Employer product names (Infor Design System, WFM, LFSO) are allowed. No leftover team nicknames or product code names in plain lowercase were found. "Parker" and other Amazon terms do not apply to this line.

## Final full walk of the prep file

| Prep part | Result |
|---|---|
| SAFE MODE (bullet, 60 s version, STAR, risky questions) | Every fact is in sections 1, 2, 4, 9.6, 17, 18, 19. Speaker, who-did-what, coaching skipped as marked. |
| Section 0 (correction, verdict table, facts 1 to 13) | Covered in section 2, 3, 7, 8, 9, 12, 15. Fact 7 (Chrome 76) and fact 11 (server-side rendering) are present since round 2. |
| 1 and 2 (model story) | Covered in 1, 2, 3, 9, 17. |
| 3.1 to 3.14 | Covered. Gaps only where noted: derived measures (R3-01), bad rows (R3-02), hour mapping (R3-03). The worker sketch rules, the parser table, the pool size edge cases and the 401 single flight are all present. |
| 4A to 4R (about 160 questions) | Walked group by group. Answerable from the text, with R3-04 (G6) and R3-05 (N9) as the only small gaps. J1, J4, L1 to L3, M3, N9 wording, P22 who sized the data: ownership or coaching, skipped as marked or kept as role facts. |
| 5 (components, decisions, known gaps) | Sections 5, 18, 19 match row by row. |
| 6 (metrics, arithmetic, do not claim) | Section 17 and 22. The "do not claim" list is kept only as facts in "What the results do not say". Acceptable. |
| 7, 8 (review log, owner questions) | Skipped: ownership or coaching. |
| 9 (sources) | All 17 public links are in the Public references table, including the two Chromium issues and the virtual scroll page. |

## Consistency

No contradiction found between sections or with the prep. Checked: 250 ms debounce and first-open skip (5, 8, 9.2, 9.3, 17); 30 s timeout and one retry (8, 9.5, 10); pool size and edge cases (5, 8, 12, 17); week length 668, 672, 676 and hours 167, 168, 169 (6, 18, 22); 2.6 MB (6, 12, 17); LFSO is project 2 and the ERP integration service is project 3 (2, 17, 18, 19); 1.5 million raw rows against 650K output (17). Section 22 lists the three differing figures and no others are needed.

## Earlier questions

| ID | Status | Note |
|---|---|---|
| R2-01 | resolved | Section 2 names LFSO as project 2; sections 17 and 18 name the ERP integration service as project 3. |
| R2-02 | resolved | Section 7 "Worker rules" holds the reply rules. |
| R2-03 | not | The response says "not recorded". Reopened as R3-01 because rule 3.4 allows the formulas. |
| R2-04 | resolved | Character table and one known format are in section 6. |
| R2-05 | not | The response says "not recorded". Reopened as R3-02 because rule 3.4 allows the rules. |
| R2-06 | resolved | Section 8: missing count read as 2, at least 1, at most 4. |
| R2-07 | resolved | Sections 14 and 20 use the prep's words. |
| R2-08 | resolved | Plain fetch reason in section 7; TypeScript 4 in section 2. |
| R2-09 | resolved | Section 13 item 3. |
| R2-10 | resolved | Section 17 row. |
| R2-11 | resolved | Chrome 76 in section 15; server-side rendering in 9.5. |
| R2-12 | resolved | Public references table. |
| R2-13 | resolved | Section 7 worker rules. |
| V2-1 | resolved | Opening paragraph states facts only. |
| V2-2 | resolved | Table is "Claim, Fact". |
| V2-3 | resolved | No source-note sentence in section 20. |
| V2-4 | resolved | Rounding and "not claimed" sentences gone. |
| V2-5 | resolved | Timeline step 1 starts at profiling. |

## Design details the writer added beyond the prep files

The hand-over says none. Reading shows these. None contradicts the prep.

| Item | Where | Check |
|---|---|---|
| Hourly rollup stride and the 25-hour column | 6 | In prep 3.6 and 3.8. |
| "Idempotent math: retries are safe" | 10 | Follows from the pure-function design. Fits the prep. |
| Section 16 framed as "design points, not bugs" | 16 | Matches the prep (no incidents recorded). |
| Section 9.2 "alternative with ArrayBuffer" five steps | 9.2 | Expansion of prep B3 and P4. Fits. |
| Debounce, abort and single-flight explanations | 9.3, 9.4 | Prep 3.9, 3.10, P6, P8. Fits. |
| Pending additions (not yet in the file) | R3-01, R3-02, R3-03 | Rule-3.4 design details; each must be listed in response-round-3.md. |

## Notes for fix round 3

- Fix R3-01 and R3-02 first; they close the two items the earlier rounds marked "not recorded". Use only the prep's three series, its words and no new numbers.
- R3-03 to R3-05 are one to three sentences each. V3-1 to V3-6 are wording edits.
- After the fixes, re-run the lint and the stamp. Fix round 3 is checked by the stamp and the integrator only.
