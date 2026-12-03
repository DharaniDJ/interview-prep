# Coverage map, line infor-d

Prep file: infor/04-web-workers-dashboard.md. DELIV file: infor/04-web-workers-dashboard.md (shown as D, section number).

| Prep file | Section heading or question | Topic in plain words | Where covered | Status |
|---|---|---|---|---|
| 04 | Title and resume bullet | Project, dates, the bullet | D header, 1 | covered |
| 04 | Speaker and team line, "Read 00-overview first", made-up and CONFIRM markers | Who, which team, how numbers were derived | skipped: ownership or coaching | skipped: ownership or coaching |
| 04 | SAFE MODE: Bullet | Resume bullet and the two safe numbers | D header, 17 | covered |
| 04 | SAFE MODE: Safe 60-second version | Short story: dashboard, freeze, profile, pool, result | 1, 2 | covered |
| 04 | SAFE MODE: Safe STAR speech (Situation, Task, Action, Result) | Context, limits, actions, result | 1, 2, 3, 9.2, 9.6, 17 | covered |
| 04 | SAFE MODE: Lessons (1 to 3) | Profile first, use right words, keep logic pure | 21 | covered |
| 04 | SAFE MODE: Safe answers (parallel calls, "eliminating", measuring, smooth, 650,000, 40 stores, server math, chunking, user experience, who did what, hardest part, auth, browsers, differently) | Facts behind each answer | 2, 3, 9.3, 9.4, 12, 17, 18, 19; who-did-what part is skipped: ownership or coaching | covered |
| 04 | 0. Read this first (short answer) | Idea is real, wording wrong in one place | 2 | covered |
| 04 | 0. The technical correction in plain words | Main thread, network waits, CPU work after data | 2 | covered |
| 04 | 0. Verdict table | Original wording vs docs | 2 | covered |
| 04 | 0. Facts from the docs 1 to 13 (no DOM, fetch in worker, copy vs transfer, long tasks, blocking time, input delay, throttling, hardwareConcurrency, SharedArrayBuffer, fallback, webpack 5, IE11) | Platform facts behind the design | 2, 3, 7, 8, 12, 15, 17 | covered |
| 04 | 0. Suggested bullet and why better | Bullet wording and no-number fallback | D header, 2; bullet-wording verdicts skipped: ownership or coaching | skipped: ownership or coaching |
| 04 | 1. The 60-second version | Model story: 8 calls, 18 MB, 650K, pool of four, results | 1, 9.2, 17 | covered |
| 04 | 2. Main STAR: Situation, Task, Action, Result, Lessons | Full story with Angular 12, screen, numbers, edge cases | 1, 2, 3, 9, 17, 21 | covered |
| 04 | 3.1 Before and after, step by step | Flow before and after | 9.1, 9.2 | covered |
| 04 | 3.2 Where the 3 seconds went | Blocking split, 8 calls split, bytes per row | 6, 9.1, 17, 22 | covered |
| 04 | 3.3 Creating the worker (Angular 12 CLI) | CLI command, worker creation, source layout | 8, 5 | covered |
| 04 | 3.4 The worker (sketch) | Message protocol, fetch, abort, replies, transfer | 5, 7, 9.2, 9.3 | covered |
| 04 | 3.5 The slot index (no Date per row) | Timestamp parsing, slot index, DST, per-store week start | 6, 18 | covered |
| 04 | 3.6 The buffer layout (padded stride) | Stride 676, index formula, padding rule, sizes | 6, 17 | covered |
| 04 | 3.7 The pool on the main thread (sketch) | Pool size, queue, request IDs, timeouts, merge | 5, 8, 9.2, 9.3 | covered |
| 04 | 3.8 Angular side: zone, change detection, grid, charts | Zone, OnPush, grid rows, DST columns, charts, district chart | 6, 9.2, 18 | covered |
| 04 | 3.9 Cancel and stale results | Debounce, request ID, abort, ack, terminate | 9.3, 10 | covered |
| 04 | 3.10 Failure handling | 401, 5xx, worker throws, hang, no workers, leave page | 9.4, 9.5, 10 | covered |
| 04 | 3.11 How I tested it (1 to 5) | Unit, same-answer, protocol, pool, performance tests | 13 | covered |
| 04 | 3.12 Security | Cookie or token, CSP, interceptors, data | 7, 8, 11 | covered |
| 04 | 3.13 Accessibility while loading | Busy marker, live region, keyboard | 9.7 | covered |
| 04 | 3.14 Deploy and run | Release with WFM UI, settings flag | 14, 8 | covered |
| 04 | 4A. A1 to A8 | Main thread, event loop, worker, HTTP not blocking, async, long task, blocking time, dashboard in business words | 2 (async and await), 4, 12, Glossary | covered |
| 04 | 4B. B1 to B14 | Design walkthrough, who fetches, option 3, pool, size, split, merge, typed arrays, main-thread work, OffscreenCanvas, SharedArrayBuffer, WebAssembly, network | 5, 6, 9.2, 12, 18 | covered |
| 04 | 4C. C1 to C11 | Worker limits, postMessage, transfer, Float32Array, start-up, memory, dedicated vs shared, errors, debugging, chunking, throttling | 7, 9.5, 12, 13, 18 | covered |
| 04 | 4D. D1 to D7 | CLI, zone, OnPush, HttpClient in worker, virtual scrolling, Angular version, design system | 5, 8, 9.2, 18 | covered |
| 04 | 4E. E1 to E8 | Data, size, rows per call, 672, DST, personal data, Float32, correctness | 4, 6, 11, 13, 17 | covered |
| 04 | 4F. F1 to F6 | Filter change, API failure, hang, no workers, token expiry, leaks | 9.3, 9.4, 9.5, 10 | covered |
| 04 | 4G. G1 to G9 | Profiling, measuring, median of 5, 4x slowdown, total time, longest task, usable, network, preventing regression | 9.6 (median and 4 times reasons), 12, 15, 17, 19 | covered |
| 04 | 4H. H1 to H5 | Token in worker, cookies, CSP, other sites, caching | 8, 11 | covered |
| 04 | 4I. I1 to I5 | Tests of worker, pool, QA, end-to-end | 13 | covered |
| 04 | 4J. J1 to J5 | Who raised it, requirements, users, API team, definition of done | 3, 4, 19; who-raised and who-talked parts partly skipped: ownership or coaching | covered |
| 04 | 4K. K1 to K3 | Duration, cuts, plan | 14, 19, 20 | covered |
| 04 | 4L. L1 to L3 | Who did what, review, first frontend task | 13, 21; who-did-what and personal background skipped: ownership or coaching | skipped: ownership or coaching |
| 04 | 4M. M1 to M6 | Behavioral: deep dive, trade-off, learning, change, safety, simplifying | 18, 21 | covered |
| 04 | 4N. N1 to N10 | Hard follow-ups on the bullet: wording, 95%, main-thread metric, 40 stores, desktop, paging, 18 MB, overhauled, production | 2, 9.6 (N6), 12, 17, 18, 19 | covered |
| 04 | 4O. O1 to O5 | Future: server rollups, real-user measurement, cache, design change, ArrayBuffer fetch | 15, 18, 19 | covered |
| 04 | 4P. P1 to P25 | Bar-raiser follow-ups: spinner, input delay, CPU cost, fetch design, throttling, rapid filter changes, cancel timing, token and 401, paging, payload, DST mix, week start, Float32, module worker, zone line, grid rows, 2 cores, connections, memory, transfer need, kill switch, test district, review, volume vs dashboard, Nov 7 | 2, 6, 8, 9.2 to 9.6, 12, 17, 18 | covered |
| 04 | 4R. R1 to R14 | Fresh-interviewer follow-ups: five tasks, N23 time, 25-hour grid, padding, debounce, transfer test, Float32 rounding, local week start, uneven groups, tolerance, token on restart, forecast series, 96-block fix, rollup endpoint | 2 (forecast series), 6, 9.3, 10, 12, 13, 17, 18 | covered |
| 04 | 5. Components table | Components and jobs | 5 | covered |
| 04 | 5. Decisions and trade-offs table | Decision, options, chosen, why, cost | 18 | covered |
| 04 | 5. Known gaps | Seven gaps | 19 | covered |
| 04 | 6. Metrics with justification table | N0 and N20 to N24 plus background | 17, 5, 6, 8 | covered |
| 04 | 6. Arithmetic checks | Derivations | 17 | covered |
| 04 | 6. Do not claim | What the numbers do not say | 17 (what the results do not say), 2 | covered |
| 04 | 7. Review log | Review rounds and fixes | 16 (design problems), 22 | skipped: ownership or coaching |
| 04 | 8. Things only you can answer | Open questions for the person | skipped: ownership or coaching | skipped: ownership or coaching |
| 04 | 9. Sources | Public docs | Glossary, Public references | covered |

Fix round 1 additions: P1 in 9.6 step 4; P13 in 6 (Buffers); R12 and P25 in 2 (forecast series); B3 option 3 flow in 9.2; C1 in 7; timeline in 20 (steps, no dates).

| ROOT/infor/04-web-workers-dashboard.md | 3.4 worker rules; 3.5 parser; 3.7 pool size edge cases; D4; D6; R6; G7 (round 2 additions) | Worker reply rules, timestamp parser positions, pool size fallback, why plain fetch, TypeScript 4, developer-tools check of transfer, meaning of usable | 04 sections 7, 6, 8, 2, 13, 17 | covered |
