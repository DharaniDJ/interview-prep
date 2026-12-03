# Review round 1, line infor-d (Infor project 4: web workers dashboard)

Reviewed: DELIV/infor/04-web-workers-dashboard.md (60,142 bytes) against the prep file (all sections, all question groups A to R), coverage-map.md and term-map.md. Context read: infor/00-overview.md numbers N0, N20 to N24 and 0.3 to 0.7; DELIV/infor/README.md and 00-context.md for consistency.

## Counts

| Item | Count |
|---|---|
| Open questions, must | 3 |
| Open questions, should | 14 |
| Open questions, total | 17 |
| Rule violations | 6 |
| Earlier questions | none (round 1) |
| Lint | 0 violations (run on the DELIV file) |
| number_coverage.py | 11 of 446 prep figures missing. All 11 are section references (0.2, 0.3, 0.4, 0.7, 3.1, 3.2, 3.4, 3.8), not data. No open question from it. |
| Coverage-map rows spot-checked | 34 of 50 (all section 3.x, 4A to 4R groups, 5, 6). 31 hold. 3 have gaps: 4A (A5), 4G (G3, G4), 4P (P1, P13); see below. |

Overall: the file is deep and well built. Section 9 flows, numbers and arithmetic match the prep. The gaps below are specific facts that a question in the prep bank asks for and the text lacks, one timeline and incident framing problem, and drafting-history text in section 22.

## Open questions

| ID | Severity | DELIV file and section | Prep reference | Question | What would resolve it |
|---|---|---|---|---|---|
| R1-01 | must | 04, section 1, 2, 9.1, 17 (the view's labor series) | Section 4R R12; 4P P24 | The file never says where the "forecast" series comes from. Prep R12: it is the per-department, per-interval staff requirement from the forecasting and schedule optimization module (project 2), hours are added unrounded, the dashboard shows the gap against the schedule, and how the display rounds is not known. Can a reader explain the link between the dashboard and the forecast module? | Add to section 2 or 6 one short paragraph: forecast series = per-department, per-interval requirement from the forecasting module; the page adds unrounded hours and shows the gap to the schedule; display rounding not recorded. Keep it consistent with infor 02. |
| R1-02 | must | 04, section 16 (rows 3 and 4) | Section 7 review log; 3.10 | The 401 row ("One 401 per worker caused several refreshes", cause "four workers failed together") is not a recorded finding. Prep 3.10 and P8 give single-flight refresh as a design rule, and the review log lists no such bug. Rows 2 to 6 are labelled "Review", so a reader takes them as real code-review findings or bugs. Are they real incidents or design points? | Reword the lead-in and the first column to say these are design problems the team considered and designed against (prep review log: cancel never acknowledged, one week length per group, queued groups and old promise, NaN padding). Move the 401 row to section 10 as a design rule or label it a design point, not a bug. Keep "No production incident is recorded". |
| R1-03 | must | 04, section 20 and section 17 (Period column) | Section 3.14, K1, 8 item 20 | Timeline dates are not in the prep. The prep gives only "Dec 2021 to Jan 2022", about six weeks, and the step plan (K3) without dates. The file dates "Built the worker with one store group, then the pool" to Dec 2021, "Added cancel ... tests" to Dec to Jan, "QA repeated the performance check ... shipped" to Jan 2022, and "Lab runs, Dec 2021 to Jan 2022" in section 17. The Nov 2021 row (Angular 13) is out of order and is not a project milestone. Which dates are backed by the prep? | Show the plan order (profile, one-group worker, pool, cancel and fallback, tests) as steps inside "Dec 2021 to Jan 2022, about six weeks", with no split month. Say the ship date is not known. Move the Angular 13 fact out of the timeline (it is in section 3). |
| R1-04 | should | 04, section 2, 12, 9.1 | Section 4A A5 | A5 asks what async/await does and why it was not enough. The file says calls are "asynchronous" but never says that async/await only helps with waiting: code after the await (parse, math) still runs on the main thread in one go, so async code can still freeze a page. | Add two sentences to section 2 (technical correction) or 12. |
| R1-05 | should | 04, section 2, 13, 17 | Section 4P P1; section 6 Do not claim | The prep says a spinner animated only with CSS transforms keeps turning on the compositor while the main thread is blocked, so a frozen spinner is not proof, and that the "Page Unresponsive" hang dialog needs a much longer freeze than about 2 s (Chromium input-acknowledgement timeout). The file has neither fact. How does a reader know what freeze evidence is valid? | Add a short "what the freeze looked like and what does not prove it" paragraph: what froze was clicks and scroll; proof is the longest task; the hang dialog does not appear at about 2 s. |
| R1-06 | should | 04, section 12 | Section 4N N6 | N6: would this matter on a fast desktop? Prep: less, since without slowdown the freeze was shorter, but many users had normal office laptops and the 4 times slowdown matched what they saw on the main thread. Missing. | Add to section 12 or 17. |
| R1-07 | should | 04, section 9.6, 17 | Section 4G G3, G4 | G3: why median of 5 (other tabs, garbage collection, machine warming up; the median ignores one odd run either way; a 20 times gap cannot be explained by run noise). G4: why 4 times (developer machines were faster than many users' laptops; the setting slows only the main thread, which is what the number is about). The file has only a glossary line and "like a slower office laptop". | Add the reasons to section 9.6 or 17. |
| R1-08 | should | 04, section 18 (Who fetches), 12 | Section 4B B3; P4; table row | Option 3 detail is thin: the HTTP client asks for an ArrayBuffer, the main thread skips the parse, the bytes move without a copy, and the worker then runs a text decoder and JSON parse. Prep also says it avoids 8 extra change-detection passes only if wrapped outside the zone. The file has the zone point but not the decoder and parse steps. | Add one numbered mini-flow for option 3 to section 9 (or the table cell). |
| R1-09 | should | 04, section 6 | Section 4P P13 | P13: adding many small values in 32 bit drifts, which is why sums run in 64 bit and only per-interval values are stored as 32 bit. The file gives the 64-bit rule and the exactness of quarter-hour values but not the drift reason as a failure case. | Add one sentence stating the drift case. |
| R1-10 | should | 04, section 7 or 12 | Section 4C C1 | C1: what a worker cannot do: no DOM, no window or document, no local storage; what it can use: fetch, timers, IndexedDB, web sockets. The file gives no-DOM and fetch and a glossary line. Local storage and web sockets are missing. | Complete the list in section 7 or glossary. |
| R1-11 | should | 04, section 9.2, 5 | Section 3.4 notes; 3.7 | Worker/pool protocol details: result buffers list (`.buffers`) is the transfer list; typed arrays are not transferable themselves; after the post the worker's buffers have length 0 "and that is expected". Section 7 has most of it. Missing: the pool's handling of a hung worker in the middle of a request (timeout path inside the queue) and that a group's `error` message carries status 0 for network failure. Is the status-0 rule stated? Section 5 says "HTTP status or 0" but not what 0 means. | State that 0 means a non-HTTP failure (network error or crash), in section 7. |
| R1-12 | should | 04, section 9.5, 15, 17 | Section 4G G9; O2; 4Q P2 | The path from lab number to real-user evidence is split across sections. P2: a click that lands during a task waits for it to end, so the worst input delay is about the longest task; the Event Timing API measures input delay for real users. Section 17 has the first half; section 15 the second. Is the link between them stated? | Add one sentence in section 17 pointing to section 15 and vice versa. |
| R1-13 | should | 04, section 6 and 12 | Section 3.8 (IDS grid); 4D D5, P16 | Grid detail: the grid accepts the full dataset and puts only visible rows in the DOM; row heights must be fixed (the file has this in section 18 only as a trade-off). The file says "virtual-scrolled grid" without saying that the full dataset is still passed in and that building 2,240 row objects takes a few ms. Section 18 has it. Low risk; add a cross-reference in section 6. | Cross-reference only. |
| R1-14 | should | 04, section 22 | Section 7 review log; 0.3 | Section 22 lists disagreements the prep itself has: prep section 2 says "about 3 seconds instead of about 6" while section 6 and N23 say 6.5 s to 2.8 s. This pair is the real figure difference and it is missing; other rows are not figures (see V-5). | Add the row "Time to usable: 6.5 s to 2.8 s used; the story text rounds to about 3 s and about 6 s". |
| R1-15 | should | 04, section 9.2 (steps 3 to 6) | Section 3.7 note | Prep: worker listeners added outside the zone; zone captured at listener time. Covered. Missing: pool "ensureWorkers" also posts init with the token on worker re-creation and the token message handling for a cookie-only app (nothing posted). Section 9.4 covers refresh; section 11 covers recreate. Gap is the cookie-only no-op for init at creation. | One sentence in section 9.2 step 3. |
| R1-16 | should | 04, section 4 and 3 | Section 4J J1, J2 | Requirements list in J2 has four items (responsive, numbers unchanged, same look, no API change). Section 3 has them. J1 "product owner raised" is in section 4. Fine. Gap: where the 40-store test district came from ("sized for a large district by the test team and the product owner") appears only as "QA test data sized for a large district". Prep P22 gives who sized it as unconfirmed, so the file should say the production district size is not known. | Add "production district sizes are not known; 40 stores is test data" to section 17 lead-in. |
| R1-17 | should | 04, section 20, 14 | Section 4K K2 | K2: what was cut to make the date: chart rendering in a worker, a cache, a performance check in the pipeline. Section 19 item 8 has this; section 14 and 20 do not mention the cut in the schedule. | Cross-reference from section 14. |

Notes on the three coverage-map rows that overstate coverage:

- Row "4A. A1 to A8": A5 is not covered (R1-04).
- Row "4G. G1 to G9": G3 and G4 reasons missing (R1-07).
- Row "4P. P1 to P25": P1 and P13 not covered (R1-05, R1-09). P24 and P25 are covered (section 17 end; section 6 daylight-saving weeks), but the cross-link to the earlier forecasting fix in P25 and R13 is not stated (R1-01 asks for the forecast link; add the shared lesson: the week length depends on the store's own clock changes).

## Rule violations

| ID | DELIV file:line | Text | Rule |
|---|---|---|---|
| V-1 | 04:385 | "...the design problems found in review rounds, with their fixes." | 3.3 and 3.6: refers to review history of the prep, not to the project; a reader of the metadata has no review rounds to refer to. Reword to "design points the team handled". |
| V-2 | 04:501 | "An earlier review round had about 27K rows per call before the two-endpoint split was applied" | 3.6: section 22 is for figures in sources that differ, not drafting history. Remove or recast as a real alternative figure. |
| V-3 | 04:504 | "A first draft said it was measured with throttling; it was corrected..." | 3.6, same. Remove drafting history; keep the fact that throttling does not slow workers (already in section 12). |
| V-4 | 04:506 | "The ArrayBuffer-transfer design is described as the better choice in hindsight" (in a figures table, row "Which side fetches") | 3.6: not a figure. Also the row "Eliminating UI blocking" (line 505) and "Debounce" (line 503) are not differing figures. Remove them. |
| V-5 | 04:202 | "Design idea; who could flip it and whether it was used is not recorded" | 3.4: "not recorded" belongs in the hand-over, not in the text. Say "A design idea; no use is described." |
| V-6 | 04:478 | "(exact date not recorded)" | 3.4, same. Drop the parenthesis. |

No names, aliases, emails, URLs outside the Public references table, tracking IDs or tags found by lint or by reading. Public API names (forkJoin, HttpClient, ArrayBuffer, Float32Array, and so on) are allowed. "Infor Design System", "WFM", "LFSO" are the employer's own product names used by sibling files, so they are kept. No first-person or "you" text found. Ownership text: sections 4 and 13 name roles (QA, senior engineer, UX, API team) only for facts, which is allowed.

## Design details the writer added beyond the prep files

The handover says none. Reading shows these items that are not in the prep:

| Item | Where | Check |
|---|---|---|
| Timeline dates for each phase (Dec, Jan) | 20, 17 | Not in prep; see R1-03. No contradiction. |
| "Jan 2022" for QA repeat and release | 20 | Not in prep. |
| The 401 row framed as a review finding | 16 | Not in the prep review log; see R1-02. |
| Retention statement, "nothing is written to disk" | 6 | In prep E6 and H5. Fine. |
| "Idempotent math: retries are safe" | 10 | Derived from the pure-function design; fits the prep. Fine. |
| "Core count may be under-reported" | 8 | Prep fact 9. Fine. |

No added detail contradicts the prep. One check passed: Sections 6 and 17 arithmetic (215,040; 645,120; 53,760; 430,080; 648,960; 2,595,840; 60,480; 161,280; 3.7 s) all agree with prep section 6.
