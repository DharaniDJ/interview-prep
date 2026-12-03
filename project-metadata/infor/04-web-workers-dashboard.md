# Web Workers for the labor dashboard (Infor, Dec 2021 to Jan 2022)

Resume bullet this file explains:

> Overhauled dashboard data loading by moving fetch, parse and aggregation of ~650K labor values into a Web Worker pool, cutting main-thread blocking from ~3 s to ~150 ms.

The 8 API calls already ran in parallel before the change, and about 150 ms of main-thread blocking remains after it. Section 2 explains why.

All numbers in this file come from lab runs on test data for a large district, not from production users. They are one consistent set of figures. Section 17 gives the meaning, unit, period and method of each.

## 1. Summary

The Workforce Management web UI had a district labor dashboard. It compared forecast, scheduled and actual labor for about 40 stores, 8 departments each, in 15-minute blocks for one week. That is about 650,000 numbers, delivered by 8 API calls as about 18 MB of JSON. After the data arrived, the page froze for about 3 seconds (CPU slowed 4 times): clicks did nothing and scrolling stopped.

Profiling showed that the network was not the problem. The 8 calls already ran in parallel, and waiting for an HTTP call does not block the page. The cost was CPU work on the main thread: parsing about 18 MB of JSON, creating about 430,000 date objects (one per row), grouping and sorting loops, and Angular change detection over big arrays.

The team moved that work into a pool of Web Workers (background browser threads with no access to the page). Each worker takes a group of 10 stores, fetches that group's data, parses it, and sums it into typed number arrays (Float32Array). It hands the arrays back to the main thread by transfer, which moves the memory without copying it. The main thread only draws the charts and the grid. Old work is cancelled when a filter changes, failed or hung workers are replaced, and the same math can run on the main thread as a fallback.

Result: main-thread blocking after the data arrives fell from about 3,000 ms to about 150 ms (about 95% less), and the longest single task fell from about 1,900 ms to about 80 ms. The API, the screen design and the numbers on screen did not change.

## 2. Context and problem

**Product.** Infor Workforce Management (WFM) forecasts how busy each store will be and then builds staff schedules. The web UI was built in Angular (version 12, with TypeScript 4) with the Infor Design System components. The retail client behind the test data was a Fortune 500 US retailer with about 1,100 stores, about 8 departments per store, about 2 volume drivers per store and forecasts in 15-minute intervals (96 a day).

**The screen.** A district manager looks after a group of stores. The labor dashboard showed three series for every store and department: forecast labor, scheduled labor and actual labor. It used 15-minute blocks for a whole week, rolled them up by hour, day and department, showed variance in percent, and showed the gaps where coverage was too low. Charts were on top and a data grid was below.

**Where the forecast series comes from.** The forecast series is the per-department, per-interval staff requirement produced by the forecasting and schedule optimization module (LFSO, project 2 of this folder). The dashboard adds those hours unrounded and shows the gap against the schedule. The same lesson applies to the forecast module and the dashboard: the length of a store's week depends on that store's own clock changes, so a fixed 96 blocks a day or 672 a week is wrong in daylight-saving weeks. The new code gives each store its own week length.

**Before.**

- The page requested the data with 8 parallel calls and waited for all of them.
- On the main thread, each response was parsed (about 2.25 MB each, about 54,000 rows each) and every row got a date object.
- When all 8 responses were in, one large task grouped, summed, copied, sorted and computed variance and coverage gaps.
- Angular change detection and the grid and chart rendering followed.
- Result: about 3,000 ms of blocking time at 4 times CPU slowdown, including one task of about 1,900 ms.

**After.** The same 8 calls run inside workers. Parsing, date handling and summing happen off the main thread. The main thread receives about 2.6 MB of transferred number arrays, redraws once, and stays responsive.

**How the work splits between waiting and computing.** The browser has one main thread per page. It runs the page's JavaScript and also handles clicks, layout and painting. A network request is different: the browser does the waiting elsewhere, and the main thread is free until the response arrives. So concurrent API calls do not need workers. The async and await syntax is only a clearer way to write promise code: it helps with waiting, not with work. When the data comes back, the code after the await (parsing and math) still runs on the main thread in one go, so async code can still freeze a page when that work is heavy. Workers help with CPU work (parsing and math). The freeze came from what the code did with the data after it arrived. Also, rendering still uses the main thread, so blocking can be reduced but not removed.

| Claim | Fact |
|---|---|
| Frontend performance work needs a named metric | Main-thread blocking (like Total Blocking Time) is the standard lab metric that fits this fix |
| Web workers run code on a background thread | Workers run scripts on a background thread, can use fetch, cannot touch the DOM. The Angular CLI can generate one |
| Workers make API calls concurrent | HTTP calls are already asynchronous and parallel; workers help with parsing and math |
| Workers remove UI blocking | Drawing still uses the main thread; about 150 ms remains |
| The views are data-heavy | About 215K slots, about 650K values, about 18 MB of JSON per view |

**Why the root cause was not fixed on the server.** The API returned interval data, not rollups, which is why about 18 MB reached the browser. The API belonged to another team and their release was already planned. Rollups on the server are the better long-term fix, and were written up as a follow-up (section 19).

## 3. Goals, requirements and constraints

**Functional goals**

- The page stays responsive during and after loading: users can scroll, click and switch tabs while data loads.
- The numbers on screen do not change.
- The screen looks the same. The design belonged to the UX team.

**Constraints**

- Scope: the change rebuilt the data path of one screen, from the fetch to the number arrays. It did not redesign the frontend or the screen.
- No API change in that release. The API belonged to another team.
- Supported browsers: current Chrome and Edge. Both support workers. Angular 12 had deprecated Internet Explorer 11 and Angular 13 (November 2021) removed it. Internet Explorer 11 also lacks fetch, AbortController and native Promises without polyfills.
- No shared memory across threads. Shared memory (SharedArrayBuffer) needs cross-origin isolation (COOP and COEP headers, required in Chrome from version 92, mid-2021), a large change for a product with many embedded parts.
- Same-origin worker file, so the page's Content Security Policy allows it.

**Definition of done.** A measured target on the same test data: no long freeze after the data arrives, and the same numbers on screen. QA checked both.

**In scope:** profiling, the worker, the worker pool, the data transforms, request cancel, error handling, the fallback path, tests and a performance check script.

**Out of scope:** server-side rollups, API changes, redesign of the screen, rendering charts in a worker, a cache for weeks already loaded, a performance check inside the build pipeline, and real-user timing. These are listed in section 19.

**Non-functional goals:** a main-thread long-task budget, correct handling of daylight-saving weeks and mixed time zones, safe handling of the login token, and no data written to the browser's disk.

## 4. Users and use cases

| User | Use |
|---|---|
| District manager | Looks after a group of stores. Checks where labor was over or under the forecast, and where coverage was short, per store and department, across a week |
| Product owner | Raised the slow screen as a problem for district managers |
| UX team | Owned the screen design |
| QA engineers | Ran the performance check on their machines with the same data, and compared screens before and after for a few districts and weeks |
| API team | Owned the APIs the dashboard calls |

Use cases:

1. Open the dashboard for a district and a week and see forecast, scheduled and actual labor.
2. Change the week or the district while data is loading (the old load must not overwrite the new one).
3. Filter by department or store within the same week without a new download.
4. Use the page (scroll, click) while data loads.
5. Read daylight-saving weeks correctly, including districts that mix time zones.

Data shown is hours per store and department. It has no employee-level data and no names.

## 5. Architecture

| Component | Role | Technology |
|---|---|---|
| Aggregation module | Pure functions: read rows, compute the slot index, sum, roll up by hour, day and department, compute variance and coverage gaps. Uses each store's own week start and length and a padded stride of 676. No DOM, no Angular | Plain TypeScript |
| Worker | Handles messages from the page; fetches with absolute URLs, a bearer token and an abort controller; calls the aggregation module; posts results with a transfer list | Web Worker (Angular CLI generated, bundled by webpack 5 as a classic worker) |
| Worker pool service | Creates workers and their listeners outside the Angular zone; queue of store groups; request IDs; frees a worker on any reply; timeouts, restart, retry once; single-flight token refresh; merge; fallback | Angular service |
| Dashboard components | Charts and a virtual-scrolled grid; OnPush change detection; 250 ms debounce on week and district change; charts take hourly rollups | Angular, Infor Design System |
| Fallback path | Main-thread HTTP client plus the same aggregation functions, one store per chunk, with a zero-delay timer yield between chunks | Angular HttpClient |
| Performance check script | Observer for long tasks started before the route opens; sums the part of each long task over 50 ms; 5 runs, median | PerformanceObserver |

Messages from the page to a worker: init (carries the token), token (a refreshed token), load (a store group, its absolute URLs, a request ID and each store's week data) and cancel (a request ID). Messages back: result, error (with an HTTP status or 0) and cancelled.

Text diagram of the data path after the change:

```
user changes week/district
  -> 250 ms debounce (first open of the route: no debounce)
  -> pool: new request ID, cancel older work
  -> main thread posts "load" to a free worker
       worker 1..N (N = min(cores - 1, 4)), one store group (10 stores) at a time:
         fetch 2 calls together (plan + actuals) with the token
         parse JSON
         map each row to a slot index (no date objects)
         sum into Float32Array buffers (interval, hour, day, department)
         post result with the buffers in the transfer list (memory moves, no copy)
  -> main thread: drop results with an old request ID
  -> when all groups are done: re-enter the Angular zone once
  -> OnPush charts + virtual grid draw
```

**Environments.** The change shipped as a normal frontend release with the rest of the WFM web UI, in current Chrome and Edge. Tests ran on QA test data sized like a large district.

## 6. Data model

**Input rows.** Two endpoints feed the view, each called for 4 store groups of 10 stores, so 8 calls.

| Endpoint | Row content | Values per row |
|---|---|---|
| Plan | Interval start time (UTC timestamp), forecast, scheduled | 2 |
| Actuals | Interval start time (UTC timestamp), actual | 1 |

Each call covers 10 stores x 8 departments x 672 intervals = 53,760 rows. Store and department sit once on a parent object. Each interval row is a compact object with a UTC timestamp and one or two numbers under one-letter keys. Example plan row: a timestamp such as 2021-12-13T15:15:00Z (09:15 in Dallas) plus a forecast of 1.25 and a scheduled value of 1.5. That row is 46 bytes with its comma. An actual row is 38 bytes. Half the rows are each kind, so the average is 42 bytes. The parser also accepts the offset form of a timestamp (for example 09:15 at an offset of minus six hours).

**Store details from the server.** For each store: its identifier, the week start as a UTC instant (the instant of that store's local week start) and the week length in intervals (668, 672 or 676, derived as the next week start minus this week start, divided by 900,000 ms). A group can mix time zones, so these are per store, not per group.

**Slot index.** One slot is one 15-minute interval. The index is the number of real 15-minute steps from the store's own week start: round((row start in UTC ms minus week start in UTC ms) divided by 900,000). A normal week has 672 slots. A spring week has 668 (one day has 92). A fall week has 676 (one day has 100). Counting real steps handles daylight saving without date objects. The week of November 7, 2021 had 676 slots for stores that change clocks and 672 for Arizona stores, which do not.

The row start is read straight from the string with a UTC date function that returns a number (no object is made per row). For the offset form, the offset in minutes is subtracted.

| Characters (0-based) | Field |
|---|---|
| 0 to 3 | Year |
| 5 to 6 | Month |
| 8 to 9 | Day |
| 11 to 12 | Hour |
| 14 to 15 | Minute |
| 19 | "Z" means UTC; "+" or "-" starts an offset |
| 20 to 21 and 23 to 24 | Offset hours and minutes. Offset in minutes = sign x (hours x 60 + minutes); it is subtracted from the local time to give UTC |

Seconds are not read, because every row starts on a 15-minute mark. The parser handles one known timestamp format; other formats are not handled.

**Buffers (padded stride).** One Float32Array per store group holds the interval series. Every store gets the longest possible week, 676 slots, so the index stays one formula:

```
index = ((store * 8 + department) * 3 + series) * 676 + slot
series: 0 forecast, 1 scheduled, 2 actual
size per 10-store group = 10 * 8 * 3 * 676 = 162,240 floats = 648,960 bytes
4 groups = 2,595,840 bytes (about 2.6 MB)
padding cost = 676 / 672 - 1, about 0.6%
```

- Rules for bad rows (what the tests check; skipped rows are not counted as errors and the group still returns a result):
  - A missing interval is never written, so its slot keeps the starting value 0 and adds 0 to every rollup.
  - A null value is skipped, not added, so it cannot turn a total into NaN.
  - A row whose slot is below 0 or at or past that store's own week length is skipped, so it never writes into padding or into the next store's block.
  - A row with an unreadable start time (any format other than the one known format) is skipped, not guessed.
- Padding rule: padding slots are 0 and are never read. Every loop over a store's slots stops at that store's own week length, never at the stride. Zero padding means a bug that reads too far adds nothing instead of turning a district total into NaN.
- Derived measures (design rules, produced inside the worker's aggregation step for each store, so the main thread only merges):
  - Coverage gap at an interval = forecast minus scheduled when scheduled is below forecast, otherwise 0. Gaps show understaffing. Gap totals are summed per hour, day and department like the other series.
  - Variance in percent = (actual minus forecast) divided by forecast, times 100: labor over or under the forecast. It is computed from the 64-bit hour, day and department sums, not from the 32-bit interval values, and shown at 2 decimals. When the forecast base is 0, the variance is left blank (not 0, not infinity), so no NaN reaches a total.
- Small rollup buffers hold hour, day and department totals, and a variance array. Hourly rollups use a stride of 169 (a fall week has 169 hours, a spring week 167, a normal week 168).
- Per-interval values are stored as 32-bit floats (about 7 digits, enough for display; a value such as 1.37 is not exact in binary, but the error is far below the 2 decimals shown, and adding many small values in 32-bit drifts, which is why sums run in 64-bit and only per-interval values are stored as 32-bit; quarter-hour values such as 0.25 or 1.75 are exact in binary). Sums are computed in normal 64-bit JavaScript numbers. Grid totals are kept as 64-bit values in a small Float64Array.
- Why typed arrays: no per-row object, small memory, fast loops, and their underlying buffers can be transferred.

**Grid rows.** The grid takes the full dataset and puts only the visible rows in the page; building the 2,240 row objects from the buffers takes a few ms, and row heights must be fixed (section 18). One grid row per store, department and day: 40 x 8 x 7 = 2,240 rows. Columns are the hours of the day plus a day total. With 25 hour columns (for time-change days), a day total and a label, that is 2,240 x 27 = 60,480 cells (about 60,000). Time-change days have 23 or 25 hours, so the grid has a 25th hour column: on the fall day (November 7, 2021) a store that changes clocks fills a column named for the second 1 a.m., and Arizona rows leave it blank. On the spring day (March 14) the 2 a.m. cell is blank for stores that change clocks. The day total is the sum of that row's real hours.

**Chart points.** Charts get hourly rollups (168 points per series in a normal week; one store has 167 or 169 in a DST week), not 672 points per interval, unless a manager zooms into one day. The week starts on Sunday at the store's local midnight, and both clock changes in the data (March 14 and November 7) fall on that first Sunday. So the hour of the store-local week is the real hour counted from the week start. In a 676-slot week it is shifted by one after 1 a.m. on the first day, so the repeated hour maps to the same local hour. In a 668-slot week it is shifted the other way after 2 a.m. The week length tells the aggregation which case applies, so no extra field is needed. This mapping fits the data. The district line adds the stores by store-local hour ("Monday 9 a.m." means 9 a.m. at each store, even though Phoenix and Dallas reach it at different instants), which matches how a manager reads a staffing chart. It has 168 points. In the fall week a clock-changing store's repeated 1 a.m. hour is added into the one 1 a.m. point; in the spring week its missing 2 a.m. hour adds nothing. Hourly district values: 40 x 8 x 168 x 3 = 161,280.

**Retention.** Data lives in memory for the life of the page. Nothing is written to local storage, IndexedDB or disk.

## 7. Interfaces

**Page to worker, worker to page.** Messages use postMessage. By default, postMessage deep-copies data (the structured clone algorithm): functions and DOM nodes cannot be cloned and class prototypes are lost. An ArrayBuffer can instead be transferred: the memory moves to the other thread and the sender's buffer becomes empty (length 0). Typed arrays are not transferable themselves; their underlying buffer is. Every load message ends with exactly one reply (result, error or cancelled), and the pool frees the worker on any of them.

| Message | Direction | Content |
|---|---|---|
| init | page to worker | The bearer token (when a token is used) |
| token | page to worker | A refreshed token |
| load | page to worker | Request ID, group number, absolute URLs, stores with week start and week length |
| cancel | page to worker | Request ID |
| result | worker to page | Request ID, group number, typed-array buffers (transferred) and small plain fields (store IDs, labels) |
| error | worker to page | Request ID, group number, HTTP status, or 0 when the failure is not an HTTP response (a network error or a crash) |
| cancelled | worker to page | Request ID, group number |

A result carries typed arrays plus small plain fields. No class instances cross the boundary.

**Worker rules.**

- The worker keeps a map of running loads by request ID, so a cancel finds the right abort controller. The entry is removed when the load ends, whatever the outcome.
- An init or token message only replaces the stored token and gets no reply. A message of an unknown type is ignored.
- Both calls of a group (plan and actuals) start together. If either fails, the whole group fails.
- A response that is not OK is turned into an error that carries its HTTP status, before any parse.
- In the failure path, if the abort signal was set the reply is cancelled. Otherwise the reply is error, with the HTTP status or 0. A result is posted only when both calls succeeded.
- The worker uses plain fetch because the HTTP client lives in Angular's dependency injection on the main thread, and the worker has no Angular.

**URLs are absolute.** Inside a worker, a relative URL resolves against the worker script's address, not the page's base address, so the page sends absolute URLs.

**API contract.** Two endpoints, plan and actuals, per store group, JSON, one week. The dashboard API belonged to another team and did not change.

**Authentication.**

- If the app used an HttpOnly session cookie, a same-origin worker fetch sends it by itself (credentials default to same-origin), so nothing is passed to the worker.
- If the app used a bearer token, the page sends it in the init message. The worker keeps it in memory only: never in a URL, never in local storage.
- Angular's HTTP interceptors do not run inside a worker. The worker adds the header itself and sends 401 responses back to the page, which owns the token refresh in one place.

**Fetch inside the worker.** The worker uses fetch with an abort controller. Both fetch and XMLHttpRequest work inside a worker. A worker cannot use the DOM, the window or document objects, or local storage; it can use fetch, timers, IndexedDB and web sockets. Because the worker fetches and parses, the 18 MB of response text never touches the main thread.

## 8. Configuration, flags and environments

| Setting | Value | Meaning |
|---|---|---|
| Pool size | min(CPU cores minus 1, 4) | Leaves a core for the main thread and browser; 4 because the large test district had 4 store groups; more workers cost start-up time and memory |
| Store group size | 10 stores | Each API call already returned a store group |
| Debounce | about 250 ms on week and district changes | Merges clicks closer than 250 ms; the first open of the route skips it |
| Group timeout | 30 s per group | Then terminate, recreate and retry once |
| Retries | once per failed group (worker crash, hang, or 401 after a token refresh) | A second failure shows the error message |
| Long-task threshold | 50 ms | A long task is main-thread work of 50 ms or more. A 250 ms task counts as 200 ms of blocking time |
| Performance runs | 5 runs, median, CPU slowed 4 times for main-thread numbers | See section 13 |
| Kill switch | A settings flag could switch the dashboard back to the main-thread path in case of a problem in a client environment | Fallback to the old path |

Core count comes from the browser's logical-processor count, which browsers may report as fewer than the real number, so it is not treated as exact. When the browser reports no count, the pool reads it as 2 (so 1 worker). The size is never below 1 and never above 4.

Pool size by machine: 8 threads gives min(7, 4) = 4 workers; 4 threads gives 3 workers (the fourth group waits for a free worker); 2 threads gives 1 worker (the main thread still gets only short tasks, so blocking still drops, but total time does not improve much).

**Content Security Policy.** Creating a worker is checked by the page's worker-src (falling back to child-src, then script-src). The worker file is same-origin, so self covers it. What the worker itself may fetch is governed by the policy on the worker script's own response (CSP Level 3). The worker file is served with the same headers as the rest of the app, so the same policy applies. No blob workers.

**Browser worker creation.** The Angular CLI command to generate a worker adds a worker TypeScript config and a reference in the build config, and creates a worker source file. If a component of the matching name exists, it adds a usage snippet guarded by a check that workers exist. The page creates the worker with the `new Worker(new URL(<worker file>, import.meta.url))` pattern. Angular 12 uses webpack 5, which sees this pattern and builds the worker as its own bundle. The worker source uses normal ES imports, but the shipped file is a classic worker script, so no module-type option is needed.

## 9. End-to-end flows

### 9.1 Before the change: load on the main thread

Trigger: the route opens.

1. Route and page: a join of 8 HttpClient calls (wait for all) (XMLHttpRequest underneath). They are asynchronous and parallel. Waiting does not block.
2. Each response handler: runs JSON parse of about 2.25 MB and makes a date object per row (about 54,000 rows each). Eight tasks of about 160 ms each.
3. When all 8 are back: one task of about 1,900 ms groups, sums, copies objects with spread, sorts, computes variance and coverage gaps.
4. Angular change detection over big arrays, then grid and chart rendering. A few more long tasks.
5. User input waits for each task: about 3,000 ms of blocking time at 4 times CPU slowdown.

```
main thread: route -> 8 parallel calls (wait is free)
             -> 8 x parse+dates (~160 ms) -> 1 x group/sort (~1,900 ms)
             -> change detection + render
user: clicks and scroll wait
```

Model of where the 3,000 ms went (at 4 times CPU slowdown, same 40-store data):

| Main-thread work | Task shape | Blocking time (the part over 50 ms) |
|---|---|---|
| 8 response handlers: parse of about 2.25 MB plus a date object per row (about 54K rows each) | 8 tasks of about 160 ms | 8 x about 110 = about 880 ms |
| Final grouping, spread copies, sorting, variance, coverage gaps, then the first change-detection pass | 1 task of about 1,900 ms | about 1,850 ms |
| Grid and chart rendering, follow-up change detection | a few tasks | about 270 ms |
| Total | | about 3,000 ms |

This split is a model of the before profile: it adds up to the measured totals, but it was not logged task by task.

### 9.2 After the change: load in the worker pool

Trigger: the route opens, or a manager changes the week or the district.

1. Dashboard component: on a week or district change, waits about 250 ms (the first open skips the wait) and asks the pool to load all store groups. Input: the groups. Output: a promise for the merged result.
2. Pool: increments the request ID (the latest one wins), tells busy workers to cancel older work, and puts the groups in a queue. Each free worker takes the next group.
3. Pool, on first use: creates workers inside the "outside Angular" zone, adds message and error listeners, and posts init with the token. For an app that uses only a session cookie, nothing is posted at creation (no token to pass).
4. Worker, on a load message: starts an abort controller for the request ID and fetches both of its group's calls at once (plan and actuals), with absolute URLs and the token. Output: two JSON bodies, parsed inside the worker.
5. Aggregation module (inside the worker): for every row, computes the slot index from that store's own week start (no date objects) and adds the values into the group's Float32Array buffers (interval, hour, day, department). The decision about which slot a row belongs in is made here, per store. Output: a result with typed arrays.
6. Worker: posts the result with the buffers in the transfer list. The buffers move without a copy and become empty on the worker side.
7. Pool: on any reply (result, error or cancelled) frees the worker and gives it the next queued group. It discards results whose request ID is not the latest.
8. Pool, when all groups are done: merges the groups (each result carries its group number, so arrival order does not matter), places each group's buffers into the district view, adds up the district totals, and re-enters the Angular zone once.
9. Dashboard components: OnPush charts and the virtual grid draw from the new result object. Because results are always new objects, never changed in place, OnPush skips most checks.

```
page                      pool                        workers (1..N)
 | filter change           |                             |
 |--250 ms debounce------->| new request ID, cancel old  |
 |                         |--load(group, id, urls)----->| fetch x2, parse, sum
 |                         |<--result(buffers moved)-----|
 |                         |  drop if id is old          |
 |<--zone.run once---------| merge groups                |
 | draw charts + grid      |                             |
```

The alternative where the HTTP client fetches an ArrayBuffer (option 3 in section 18) would run like this:

1. The HTTP client asks for the response as an ArrayBuffer, so the main thread skips the JSON parse.
2. The page posts the buffer to a worker with a transfer: the bytes move without a copy.
3. The worker runs a text decoder, then the JSON parse, then the same aggregation functions.
4. Each of the 8 HTTP client responses ends inside Angular's zone, which would add 8 extra change-detection passes unless the calls are wrapped outside the zone.
5. Interceptors for authorization, refresh, errors and logging keep working, because the page still makes the call.

Department and store filters inside the same week need no new fetch: the page re-filters the buffers it already has. Only a new week or district needs new data.

Why the zone matters: Angular's zone library runs change detection after async callbacks it tracks, and it patches worker message listeners. The zone is captured when the listener is added. So the step that actually avoids change detection on worker messages is adding the listeners inside the "outside Angular" zone. A promise handler added later in the Angular zone would trigger change detection anyway, so re-entering the zone once at the end is explicit.

### 9.3 Cancel and stale results

Trigger: a manager changes a filter while a load is running.

1. Debounce: week and district changes are debounced by about 250 ms, which merges clicks closer than that. Clicks about 400 ms apart are not merged (five clicks in 2 seconds are about 400 ms apart): each starts a load and the cancel path does the work.
2. Pool: gives the new load a new request ID and posts cancel for the old one to busy workers.
3. Worker: aborts its fetch (the download stops) and replies cancelled. The pool frees it at once, so new groups do not wait behind old ones.
4. Pool: removes the old request's groups still waiting in the queue (with 3 workers and 4 groups, one waits) and rejects the old promise as stale, so it settles instead of waiting forever. The caller ignores a stale rejection: no error message, no unhandled rejection.
5. A worker already inside the math: a cancel message can only be read when the worker's own event loop is free, so the worker finishes (tens of milliseconds at full speed for 10 stores), posts its result, and the page drops it because its request ID is old.
6. The page renders once, for the last filter.

Abort stops the download and the wait for parsing. It does not interrupt the synchronous math. A stronger option, if instant cancel of CPU work ever mattered, is to terminate the busy worker and create a new one (tens of milliseconds); it was kept for hung workers only.

### 9.4 Login token expiry (401)

1. Worker: a fetch returns 401. It posts an error with status 401.
2. Pool: runs one token refresh, single flight (one shared promise), so four workers hitting 401 together cause one refresh, not four.
3. Pool: sends a token message with the new token to every worker.
4. Pool: retries each failed group once. With a session cookie there is nothing to pass to workers.

### 9.5 Worker failure, hang and unavailable workers

| Failure | What happens |
|---|---|
| API returns 5xx or a network error | The group fails. The page shows the normal error message with a retry button. Groups that worked stay on screen, marked partial |
| A worker throws (a bug) | The error event fires on the page. The pool terminates that worker, creates a new one (which first gets init with the current token) and retries the group once. A second failure shows the error message |
| A worker hangs | 30 second timeout per group. Terminate, recreate, retry once |
| Workers cannot be created (no Worker support, for example server-side rendering, or a policy block) | Fallback: the HTTP client on the main thread, then the same aggregation functions, one store at a time, yielding with a zero-delay timer between stores. This reduces blocking but does not meet the target: each 2.25 MB parse is still one long task (roughly 100 to 160 ms at 4 times slowdown) |
| The manager leaves the page | The pool cancels all work and terminates the workers when the dashboard is destroyed |

### 9.6 How the freeze was found and measured

1. Record the page in the browser performance panel in a clean window, CPU slowed 4 times (like a slower office laptop), from opening the view until idle.
2. Network track: 8 requests went out together and returned in parallel. No problem.
3. Main thread track: one task of about 1.9 seconds and about 3 seconds of total blocking time. The flame chart named JSON parse of about 18 MB, about 430,000 date creations, grouping loops that copied objects, sorting and Angular change detection.
4. What counts as proof of the freeze: what froze was clicks and scrolling, and the measured proof is the longest task. A spinner animated only with CSS transforms keeps turning on the compositor while the main thread is blocked, so a frozen spinner is not proof and a spinner that keeps turning is not evidence of no freeze. The browser's "page unresponsive" dialog needs a much longer freeze than about 2 s (the input-acknowledgement timeout in Chromium), so its absence proves nothing either.
5. Would it matter on a fast desktop? Less: without CPU slowdown the freeze was shorter. Many users had normal office laptops, and the 4 times slowdown matched what they saw on the main thread.
6. Conclusion: the API calls were not the cause. Move the CPU work off the main thread.
7. Measure: a long-task observer started before the route opens (the browser does not hand old long-task entries to a late observer), sums the part of each long task over 50 ms, same 40-store QA data, CPU slowed 4 times, median of 5 runs.
   - Why the median of 5: single runs vary (other tabs, garbage collection, the machine warming up). The median ignores one odd run in either direction. A 20 times gap between before and after cannot be explained by run noise.
   - Why 4 times: developer machines were faster than many users' laptops, and 4 times is the standard developer-tools setting for seeing the problem as slower machines see it. It slows the main thread only, which is exactly what this number is about.

### 9.7 Accessibility while loading

- The dashboard region is marked busy while loading and not busy when done.
- A polite live region announces "labor data loaded" once, not once per group.
- Because the main thread stays free, keyboard focus and screen-reader output keep working during the load.

## 10. Reliability and error handling

- **Every request has an ID.** The latest ID wins. Results with an old ID are dropped. This stops a late result from overwriting a newer one.
- **Every load gets exactly one reply** (result, error or cancelled), so the pool always knows when a worker is free.
- **Abort controllers** stop old downloads. Queued groups of an old request are removed and its promise is rejected as stale, so nothing is left waiting.
- **Timeouts and restarts.** 30 seconds per group. A hung or crashed worker is terminated and recreated, then the group is retried once. A new worker gets the current token before any work.
- **Single-flight token refresh.** A shared promise means one refresh for many 401 responses. Without it, four workers that hit 401 together would trigger four refreshes. This is a design rule, not a bug that was found; the refreshed token is then sent to every worker.
- **Partial results.** When one group fails with a server error or a network error, groups that worked stay on screen, marked partial, and the error message offers a retry.
- **Fallback.** The same pure functions run on the main thread in small chunks if workers cannot be created. The Angular guide on workers recommends such a fallback. It is slower and only covered by unit tests.
- **Clean-up.** The pool cancels everything and terminates workers when the dashboard is destroyed.
- **No ordering assumptions.** Groups can finish in any order; each result carries its group number.
- **Uneven groups.** A group much bigger than the rest finishes last and sets the total time. The remedy is to size groups by row count, or to use more, smaller groups with the same pool so a free worker takes the next one. The 4 groups of 10 stores were even.
- **Bad rows.** Missing, null, out-of-range and unreadable rows are skipped by fixed rules (section 6), so one bad row does not fail a group.
- **Idempotent math.** The aggregation functions are pure: the same input gives the same output, which makes retries safe.

## 11. Security and access control

- **Token handling.** The worker holds the token in memory only. Never in a URL, never in local storage. Messages to a same-origin dedicated worker cannot be read by other origins. If an attacker had XSS on the page, the token would already be exposed there, so the worker adds no new exposure.
- **Cookie option.** With an HttpOnly session cookie, a same-origin worker fetch sends the cookie automatically and nothing is passed to the worker.
- **Interceptors.** Angular's HTTP interceptors do not run in a worker, so the worker adds the authorization header itself and sends 401 responses back to the page, which owns the refresh.
- **Terminate and recreate.** The token goes away with the old worker; the new worker receives an init message with the current token before any work.
- **Content Security Policy.** See section 8: worker creation is governed by worker-src; what a worker fetches is governed by the policy on the worker script's response; the worker file is same-origin; no blob workers.
- **Which sites a worker can call.** Only what its own policy allows, and CORS still applies. It called only the app's own API URLs, given by the page.
- **Data.** The view shows hours per store and department, with no employee names or employee-level data. Nothing is cached in browser storage or IndexedDB.

## 12. Performance, scale and cost

- **Data size.** For the large test district: about 215K store-department-interval slots, about 650K values, 8 calls, about 430K rows, about 18 MB of JSON (about 2 MB gzipped, roughly 9 to 1, normal for repetitive JSON).
- **Network did not change.** Workers share the page's connections to the same server. On HTTP/1.1, Chrome allows about 6 connections per host, so 8 calls queue a little, before and after. The gain was all CPU work. Workers did not make the API calls faster or more concurrent.
- **Why a pool, not one worker.** One worker would fix the freeze but do all the work alone. Several workers run groups on several cores at once, so data is ready sooner, not just off the main thread.
- **Worker start-up.** The browser loads and runs the worker script and the worker gets its own memory: tens of milliseconds, not seconds. The pool is created once and reused. Start-up time was not logged.
- **Memory.** Each worker holds its group's parsed JSON for a moment (about a quarter of the data). After the parse, the result is about 650 KB of floats per group. Parsed objects are freed after the sums. No heap measurement per worker was taken; it could be checked in the browser memory panel one worker target at a time. The memory measuring API for pages needs cross-origin isolation, so it was likely not an option.
- **Why Float32.** Half the memory of Float64. Display needs about 3 digits.
- **Total CPU.** Total CPU is about the same, maybe a bit higher, because parse work moved to other cores. Responsiveness depends only on the main thread, which is what the gain is. Some work was also removed: no date objects per row, no spread copies, and far fewer change-detection passes.
- **Total time.** Throttled DevTools runs do not slow workers (a known Chromium issue: no throttler is attached to worker threads), so throttled load time would flatter the workers. Total time to usable was therefore measured without throttling (section 17).
- **Cost.** No server change, no extra infrastructure. The costs are extra code (two paths), harder debugging and about 0.6% padding.
- **Why not WebAssembly.** The cost was parsing JSON and making objects, not arithmetic. WebAssembly does not remove the parse and would still block the main thread if run there. Plain TypeScript was maintainable by the team.
- **Why not OffscreenCanvas.** The charts drew with SVG and the DOM (D3-based), not canvas, so it did not apply. Moving to it would mean a new chart library, and the remaining main-thread time of about 150 ms did not justify that.
- **Why not paging.** The view compares stores side by side with district totals, which need all the data. Paging moves the cost later and does not remove it. The real fix is server rollups.
- **Why not chunking only.** Chunking on the main thread keeps the page responsive, but total work stays the same, runs on one core and takes longer, and a single JSON parse cannot be chunked. It is the fallback only.
- **Worker pool on slow machines.** On a 2-thread laptop the pool has 1 worker: blocking still drops, but total time does not improve much.
- **Size of main thread work left.** About 150 ms of blocking, from at least five short tasks (merges, chart draw, first grid paint and a change-detection pass; see section 17).

## 13. Testing and quality

1. **Unit tests of the pure module** (Karma and Jasmine, the Angular default): normal week, spring and fall daylight-saving weeks, a group mixing an Arizona store with a Texas store in the November 7 week, missing intervals, nulls, rounding of variance. Also: a spring-week store's total is finite and matches a hand count (padding is never read); the November 7 grid row for a Texas store fills the second 1 a.m. column while the Arizona row leaves it blank; the district hourly chart has 168 points in both daylight-saving weeks.
2. **Same-answer test.** The old aggregation code was kept as a test helper. Both versions ran on the same fixture. Every total had to match within a small tolerance, for example a relative error under one in a hundred thousand, and displayed values at 2 decimals. Exact equality fails because 32-bit values and a different adding order round differently.
3. **Worker protocol test.** The message handler is a plain function, so the test calls it with fake fetch and fake postMessage. It checks that cancel produces the cancelled reply, 401 handling, stale IDs and that buffers are in the transfer list. A test in a real browser checks that the sender's buffer has length 0 after the send, which proves a real transfer. In the browser developer tools, the main thread also shows no large copy task when the result lands.
4. **Pool test.** A fake Worker class: out-of-order results, a hung worker, a failed worker, a cancel that frees the worker, a cancel that drops a queued group and settles the old promise, four workers getting 401 at once (one refresh) and the fallback path.
5. **Performance check.** A small script with a long-task observer started before the route opens. Same QA data, CPU slowed 4 times, 5 runs, median. Main-thread numbers only. QA repeated it on their machines. The time-to-usable check ran without throttling on a mid-range 4-core office laptop.
6. **UI tests.** Existing UI tests for the dashboard kept passing because the screen looked the same. QA also compared screens before and after for a few districts and weeks.
7. **Debugging.** Browser developer tools show each worker as its own thread, with breakpoints in the worker file, its console and a track in the performance panel. It is harder than normal code, so logic was kept in pure functions that can be tested without a worker.
8. **Code review.** A senior engineer reviewed the design and the code. Review pushed for tests of the fallback path and of the stale-result path.

## 14. Build, CI/CD, deployment and rollout

- The worker is generated with the Angular CLI and bundled by webpack 5 as a classic worker script.
- It shipped as a normal frontend release with the rest of the WFM web UI. No server change was needed.
- A settings flag could switch the dashboard back to the main-thread path in case of a problem in a client environment.
- No performance budget was added to the build pipeline (section 19). To make the date, three items were cut: chart rendering in a worker, a cache for weeks already loaded, and a performance check in the pipeline.
- Time taken: about six weeks over December and January, with holidays in between. Profiling took the first few days. Most of the time went to the transforms and the tests. Plan: profile first, then the worker with one group, then the pool, then cancel and fallback, then tests and transforms; each step could ship on its own if needed.

## 15. Monitoring, alarms and operations

- No production monitoring was added. All numbers are lab runs on QA test data.
- To catch the freeze coming back, a long-task check with a budget could be added to the test pipeline; if blocking time goes over it, the build warns. It was not built.
- To measure real users (the field counterpart of the lab long-task numbers in section 17, since a click during a task waits for the task to end): a PerformanceObserver in production for long tasks, and the Event Timing API (Chrome 76 and later) for input delay. By default Event Timing reports only events of 104 ms or more, so after the fix most clicks would send no entry. Set a low duration threshold (down to 16 ms) or count a missing entry as fast. Send a small sample to monitoring. Interaction to Next Paint, which Chrome later made a Core Web Vital, did not exist as a metric when this work was done.
- Heap use per worker was not measured.

## 16. Incidents, bugs and fixes

No production incidents are recorded. The table lists the problem that started the work, then design points the team handled while building. The design points are problems the team foresaw and designed against; they are not bugs found in production.

| When | What broke or could break | Cause | Fix | Result |
|---|---|---|---|---|
| Start of the project | Page froze about 3 s after data arrived | CPU work on the main thread: JSON parse, a date object per row, grouping, sorting, change detection | Worker pool with typed-array transfer | Blocking about 150 ms |
| Design point | Late result could overwrite a newer filter's result | Old requests kept running after a filter change | Request IDs, abort controller, cancelled reply, queued-group removal, stale rejection | Only the latest result is drawn |
| Design point | A group mixing time zones had the wrong week length | One week length per group | Week start and length per store, stride padded to 676 | Daylight-saving weeks and mixed zones correct |
| Design point | Cancel left queued groups and a hanging promise | Cancel only reached busy workers | Remove queued groups and reject the old promise as stale | Promise settles, no error message |
| Design point | A padded slot could poison totals with NaN | Padding read by a loop that stopped at the stride | Zero padding and loops that stop at each store's own week length | Totals finite and equal to a hand count |

## 17. Metrics and results

All numbers are lab results on QA test data sized for a large district (40 stores). None are production user numbers. Production district sizes are not known; 40 stores is test data.

| Number | Meaning | How measured | Period |
|---|---|---|---|
| About 215,000 slots (215,040) and about 650K values (645,120; also written about 645K) | Values in the district view: 40 stores x 8 departments x 672 intervals = 215,040 slots, times 3 series | Arithmetic and the browser network panel | One week of data |
| 8 calls, about 54K rows each (53,760), about 430K rows (430,080) | 2 endpoints x 4 store groups; each call is 10 stores x 8 x 672 | Arithmetic | One load |
| About 18 MB JSON, about 2 MB gzipped | Response bytes for the whole view; about 2.25 MB per call; about 42 bytes per row (about 40 to 45) | Network panel and arithmetic | One load |
| Main-thread blocking about 3,000 ms to about 150 ms (about 95% less; a 20 times gap) | Sum, over every long task, of the part over 50 ms, after data arrives | Long-task observer started before the route, plus the performance panel; same 40-store QA data; CPU slowed 4 times; median of 5 runs. Main thread only | Lab runs during the six-week project (Dec 2021 to Jan 2022) |
| Longest single task about 1,900 ms to about 80 ms (the longest task left is mostly the chart draw and the first grid rows) | Caps the worst wait for a click: a click that lands during a task waits for it to end, so the worst input delay is about the longest task. Real users' input delay would be measured with the Event Timing API (section 15) | Same method | Same |
| Time from opening the view until it responds to clicks, about 6.5 s to about 2.8 s (3.7 s saved) | From route start until the grid showed data and no long tasks followed. The first open of the route skips the 250 ms debounce, so the wait is not inside the 2.8 s. The measure is like Time to Interactive, but for one view | Without throttling, mid-range 4-core office laptop (pool of 3 workers), same 40-store data, median of 5 runs | Lab runs |
| Pool size min(cores minus 1, 4) | Worker count: 8 threads gives 4, 4 threads gives 3, 2 threads gives 1 | The pool's sizing rule | Fixed rule |
| About 2.6 MB of result buffers | 4 groups x 648,960 bytes (10 x 8 x 3 x 676 floats each, padded) | Arithmetic | One load |
| About 2,240 grid rows, about 60,480 cells | 40 x 8 x 7 rows; x 27 columns | Arithmetic | One view |
| 161,280 hourly district values | 40 x 8 x 168 x 3 | Arithmetic | One week |
| 0.6% padding | 676 divided by 672 minus 1 | Arithmetic | Fixed |

Arithmetic checks:

- 7 days x 96 intervals = 672 intervals a week; daylight-saving weeks: spring 6 x 96 + 92 = 668, fall 6 x 96 + 100 = 676.
- 40 x 8 = 320 store-departments; 320 x 672 = 215,040 slots; x 3 series = 645,120 values.
- Rows per call: 10 x 8 x 672 = 53,760; 8 calls = 430,080 rows, so about 430K date creations before the fix.
- Values from rows: plan 215,040 rows x 2 + actuals 215,040 rows x 1 = 645,120.
- 18 MB divided by 8 = 2.25 MB per call; 18,000,000 divided by 430,080 is about 41.9 bytes per row. Plan row 46 bytes, actual row 38 bytes; average 42; 430,080 x 42 = 18,063,360 bytes (about 18.1 MB; the parent objects add a few KB). Real values vary in length (0 overnight, 1.375 with three decimals), so treat it as about 40 to 45 bytes a row.
- (3,000 minus 150) divided by 3,000 = 0.95, so 95% less; 3,000 divided by 150 = 20 times.
- With a longest task of 80 ms, each task adds at most 80 minus 50 = 30 ms of blocking, so 150 ms needs at least 5 long tasks. They are modeled as result merges, the chart draw, the first grid paint and one change-detection pass; the split was not logged.
- Debounce: 5 clicks in 2 s are about 400 ms apart, more than 250 ms, so debounce does not merge them.
- 6.5 minus 2.8 = 3.7 s saved. The unthrottled laptop is roughly as slow as a fast developer machine at 4 times slowdown, so old main-thread work was several seconds there too; after the fix that work ran in 3 workers, at the same time as the downloads. This is a model of the run, not a measured breakdown.
- Float totals (about 649 KB per 10-store group): 10 x 8 x 3 x 676 = 162,240 floats x 4 bytes = 648,960 bytes; x 4 groups = 2,595,840 bytes.

What the results do not say: they are not production user numbers; not a 95% faster page (the load-time change is the separate 6.5 s to 2.8 s figure); not zero blocking; not network speed-up; no memory savings in MB (not measured); no Core Web Vitals or Interaction to Next Paint results.

How a related number is related: the raw volume input of the ERP integration service (project 3) is about 1.5 million rows a week (1,100 stores x 2 volume drivers x 96 intervals x 7 days). That is the input to the forecast. The 650,000 here is the output for one district: 40 stores, 8 departments, 672 intervals, 3 series.

## 18. Decisions and trade-offs

| Decision | Options | Chosen | Why | Trade-off |
|---|---|---|---|---|
| Where the CPU work runs | Main thread, chunked main thread, Web Workers, server | Web Workers (chunked main thread as fallback) | Removes long tasks and uses other cores; no API change needed | Two code paths; harder debugging |
| Long-term home of the math | Browser, server | Browser now, server as a follow-up | The API team's release was already planned; the browser can re-filter without a refetch | 18 MB still travels |
| Who fetches | (1) The page fetches JSON and posts objects; (2) the worker fetches; (3) the HTTP client fetches an ArrayBuffer and transfers the bytes to a worker | (2) the worker fetches | The 18 MB text never lands on the main thread; one hop fewer; download events stay off the main thread; no change-detection pass per response (with option 3 each of the 8 HTTP client responses finishes inside Angular's zone unless wrapped outside it) | Interceptors do not run in a worker; authentication and error handling are written twice. Option 3 avoids that at near-zero main-thread cost and keeps interceptors for auth, refresh, errors and logging; it is the better design in hindsight |
| Auth in the worker | Session cookie, bearer token by message | Depends on the app | Cookie: sent by the same-origin fetch, nothing to pass. Token: memory only, same exposure as the page | The token path needs a single-flight refresh fan-out |
| Workers | One, a pool | Pool of min(cores minus 1, 4) | Groups run in parallel; a core stays free for the page; 4 groups in the big district | Start-up time and memory per worker |
| Split | By store group, series, or day | 4 groups of 10 stores | Each call already returned a store group; stores are independent; totals are sums; splitting by day or series would cut up responses after the expensive parse | Uneven groups finish at different times |
| Message format | Plain objects (structured clone), JSON string, typed arrays with transfer | Typed arrays with transfer | Zero-copy move; no per-row objects; small memory. Cloning 650K values as objects would cost main-thread time to rebuild and bring a long task back | Index math for the layout; buffer is empty on the sender after the transfer |
| Shared memory | SharedArrayBuffer, transfer | Transfer | Shared memory needs cross-origin isolation, risky for embedded parts; transfers were already almost free | One move per result |
| Dates | A date object per row, a date library, index from a UTC date function | Index from the UTC date function and each store's week start | No object per row; correct in daylight-saving weeks because it counts real 15-minute steps | Hand-written parser for one known format; must be tested |
| Week length | One per group, one per store | Per store, padded stride of 676 | A group can mix time zones (Arizona has no daylight saving) | About 0.6% padding |
| Precision | Float64, Float32 | Float32 for series, Float64 for sums and totals | Half the memory; display needs about 3 digits | Tiny rounding; same-answer test uses a tolerance |
| Change detection | Default, OnPush with listeners outside the zone | OnPush, worker listeners added outside the zone, one zone re-entry | Avoids many full checks over big inputs | Inputs must stay immutable |
| Grid | Render all rows, virtual scrolling | Virtual scrolling for about 2,240 rows | Only visible rows in the DOM; building 2,240 small row objects from the buffers is cheap (a few ms), the DOM was the expensive part | Row heights must be fixed |
| Charts | Main thread, OffscreenCanvas in a worker | Main thread with hourly rollups | Charts were SVG and DOM, not canvas, so OffscreenCanvas did not apply; it would need a new chart library; about 150 ms left did not justify it | Some main-thread time stays |
| Worker type | Dedicated, shared | Dedicated | Nothing to share across tabs; simpler to reason about | None |
| Stale work | Ignore, request IDs, request IDs with abort and acknowledgement, terminate | Debounce, request IDs, abort controller and a cancelled acknowledgement; terminate only for hung workers | Old results never overwrite new; the worker is freed at once; no wasted downloads | The CPU stage cannot be interrupted; its result is dropped |
| Fallback | None, chunked main thread | Chunked main thread with the same functions | The Angular guide recommends a fallback; policy blocks or odd environments | Slower; each parse is still a long task |
| Browsers | Include Internet Explorer 11, Chrome and Edge only | Chrome and Edge | The product support list; Angular 13 removed Internet Explorer 11, which also lacks fetch and AbortController without polyfills | None |
| Faster math | WebAssembly, TypeScript | TypeScript | The cost was parsing and objects, not arithmetic; team skills | None |
| Week start source | Browser computes it, server sends it, a time-zone library | Server sends each store's week start as a UTC instant plus the week length | The browser's international date API can format an instant in a zone but cannot turn "Sunday midnight in Chicago" into UTC; in 2021 that needed a small time-zone library or a parts-formatting loop. The viewer's laptop time zone is never used and a local string is never parsed into a date, because a manager in Chicago may look at a store in Phoenix | Needs a server value |

Reasons not to use two other designs: a server-side rollup endpoint was not added because the dashboard API belonged to another team and their release was already planned, and the team's own service (the ERP integration service, project 3) was for integration, not reporting; so workers were the fix within scope and the rollup became a follow-up, since moving work is not the same as removing it. Splitting by series or by day was rejected because it would cut responses after parsing.

## 19. Known limits and future work

1. The browser still downloads about 18 MB for a big district. Server-side rollups are the real fix; they would send hours and days, not intervals, and the pool might shrink to one worker or none. The best optimization is less work. The API team was asked about rollups; their release was already planned, so it was raised as a later item.
2. No performance budget in the pipeline, so the freeze could come back unnoticed. Add the long-task check to the test pipeline with a budget.
3. No real-user timing (long tasks, Event Timing), only lab runs.
4. Authentication and error handling exist twice: in Angular interceptors and in the worker. The ArrayBuffer-transfer design would remove that.
5. The fallback path is slower and covered only by unit tests.
6. No cache when a manager switches back to a week already loaded (the worker could keep the last week's buffers).
7. No heap measurement per worker.
8. Chart rendering in a worker was cut to make the date; so were the cache and the pipeline check.
9. A payload that is smaller per row (a column-based format, or rollups) would help most; each row was already small (about 40 to 45 bytes) and gzip cut it about 9 to 1.
10. Group sizes by row count rather than store count if groups become uneven.

## 20. Timeline

The project took about six weeks, from December 2021 to January 2022, with holidays in between.

| Step | Milestone |
|---|---|
| 1 | Profiled the labor dashboard; found the cost was CPU work, not the API calls (the first few days) |
| 2 | Built the worker with one store group |
| 3 | Built the pool |
| 4 | Added cancel, stale-result handling, retries and the fallback |
| 5 | Added the transforms for daylight-saving weeks and mixed time zones; unit, protocol, pool and same-answer tests (the transforms and the tests took most of the time) |
| 6 | QA repeated the performance check; the change shipped with a regular frontend release |

## 21. Lessons learned

1. **Profile first.** The first guess was the API calls; the profile showed CPU work. Without measuring, the wrong thing would have been fixed.
2. **Know what blocks and what does not.** Waiting on the network does not block; running code does. Workers help CPU work, not waiting. That one idea decided the design.
3. **Moving work is not removing work.** Workers moved the work. The bigger long-term win is sending less data, so the math belongs on the server.
4. **Pure functions pay off.** The math was plain TypeScript with no browser APIs. So it runs in the worker, in the fallback and in fast unit tests.
5. **Know tool limits.** The browser's CPU slowdown does not slow workers, so it was used only for main-thread numbers.
6. **Look at what crosses a thread boundary and what it costs.** Whether the page or the worker makes the HTTP call decides where authentication lives. Letting the HTTP client fetch an ArrayBuffer and transferring it would have kept one authentication path.
7. **Name what the number measures.** Main-thread blocking after the data arrives is the measured result. It is not the same as page load time or zero blocking.
8. **Check a new browser feature with a small demo first.** Confirm in the developer tools that a transferred buffer really moves (its length is 0 on the sender), then write the real code.
9. **Simplify.** The old code made an object and a date for every row and copied objects in loops. The new code counts slots and adds numbers into arrays.
10. **Prove "nothing broke".** The same-answer test and QA's screen comparison.

## 22. Where sources give different figures

| Figure | Used in the text | Other figure in the sources |
|---|---|---|
| Bytes per JSON row | About 42 on average (46 for a plan row, 38 for an actual row) | "About 40 to 45 bytes a row" in one place, because real values vary in length |
| Time to usable | 6.5 s to 2.8 s (measured without throttling) | The short story text rounds this to about 6 s and about 3 s |
| District chart points | 168 (store-local hours) | A single clock-changing store has 167 or 169 in a DST week |

## Glossary

| Term | Meaning |
|---|---|
| Main thread | The one thread per page that runs the page's JavaScript and also handles clicks, layout and painting |
| Event loop | A queue of tasks; the main thread takes one, runs it to the end, then takes the next. A task cannot be stopped in the middle |
| Long task | Main-thread work of 50 ms or more |
| Blocking time | For each long task, the part over 50 ms; summed over all long tasks (the idea behind Total Blocking Time) |
| Web Worker | A background JavaScript thread with its own global scope and no DOM access; it talks to the page by messages and can use fetch, timers and IndexedDB |
| Dedicated worker | A worker that belongs to one page (a shared worker serves several tabs) |
| Structured clone | The deep-copy algorithm postMessage uses by default |
| Transferable object | An object (such as an ArrayBuffer) whose memory is handed to the other thread without copying; the sender's buffer becomes empty |
| Typed array | A block of numbers such as Float32Array; transfer moves its underlying ArrayBuffer |
| SharedArrayBuffer | Memory shared between threads; needs cross-origin isolation (COOP and COEP headers) |
| Cross-origin isolation | A page mode set by response headers that some powerful browser features require |
| Slot index | The number of real 15-minute steps from a store's own week start |
| Interval | A 15-minute block; 96 a day, 672 a week |
| DST week | A week with a clock change: 668 intervals in spring, 676 in fall |
| Padded stride | Every store gets room for the longest week (676 slots) in the buffer, so one index formula works |
| Zone (Angular) | The library that runs change detection after async callbacks |
| OnPush | An Angular change detection mode: a component is checked only when its input reference changes or an event happens inside it |
| Virtual scrolling | Only the visible rows are put in the DOM |
| Single flight | One shared promise so that many failures cause only one token refresh |
| Debounce | Wait a short time after the last change before acting |
| Median of 5 | The middle result of five runs, ignoring one odd run in either direction |
| CPU throttling | A developer tools setting that slows the main thread (here 4 times); it does not slow worker threads |
| Volume driver | A forecast input such as sales or transactions |
| WFM, LFSO | The workforce management product and its forecasting and schedule optimization module |
| IDS | The component library the UI used (Infor Design System with Angular wrappers) |

### Public references

| Title | Public link |
|---|---|
| MDN, Using Web Workers | https://developer.mozilla.org/en-US/docs/Web/API/Web_Workers_API/Using_web_workers |
| MDN, Transferable objects | https://developer.mozilla.org/en-US/docs/Web/API/Web_Workers_API/Transferable_objects |
| MDN, The structured clone algorithm | https://developer.mozilla.org/en-US/docs/Web/API/Web_Workers_API/Structured_clone_algorithm |
| MDN, PerformanceLongTaskTiming | https://developer.mozilla.org/en-US/docs/Web/API/PerformanceLongTaskTiming |
| MDN, PerformanceEventTiming | https://developer.mozilla.org/en-US/docs/Web/API/PerformanceEventTiming |
| web.dev, Total Blocking Time | https://web.dev/articles/tbt |
| Chrome DevTools, Analyze runtime performance | https://developer.chrome.com/docs/devtools/performance |
| Angular, Web workers guide | https://angular.dev/ecosystem/web-workers |
| Angular blog, Angular v13 is now available | https://blog.angular.io/angular-v13-is-now-available-cce66f7bc296 |
| MDN, navigator.hardwareConcurrency | https://developer.mozilla.org/en-US/docs/Web/API/Navigator/hardwareConcurrency |
| MDN, SharedArrayBuffer | https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/SharedArrayBuffer |
| MDN, Content-Security-Policy worker-src | https://developer.mozilla.org/en-US/docs/Web/HTTP/Headers/Content-Security-Policy/worker-src |
| Infor Design System Angular wrappers | https://github.com/infor-design/enterprise-ng |
| Infor Design System data grid | https://design.infor.com/web-components/data-grid/ |
| Infor Design System virtual scroll | https://design.infor.com/web-components/virtual-scroll/ |
| Chromium issue, CPU throttling is not applied to worker threads | https://issues.chromium.org/issues/383348380 |
| Chromium issue, the hang dialog's input-acknowledgement timeout | https://issues.chromium.org/issues/41412487 |
| Microsoft, Internet Explorer 11 end of support | https://learn.microsoft.com/en-us/lifecycle/announcements/internet-explorer-11-end-of-support |
