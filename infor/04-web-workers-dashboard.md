# Interview Prep: Web Workers for the Labor Dashboard (Infor, Dec 2021 – Jan 2022)

Resume bullet under review:

> Optimized frontend performance by implementing web workers for concurrent API calls, eliminating UI blocking on data-heavy dashboard views.

Speaker: Dharani Chinta, Associate Software Engineer, Infor (India) Pvt. Ltd, Hyderabad (Jun 2021 – May 2022). Team: Infor Workforce Management (WFM).

Read `00-overview.md` first. Names marked *(made up)* are examples. Numbers come from the numbers model (overview, section 5: N0 and N20–N24). Items marked **[CONFIRM]** need your real answer (section 8). In this file, question IDs are written as "question N4" so they don't mix with the metric IDs (N20–N24).

---

## SAFE MODE: say this part in the interview

Numbers match `00-overview.md` section 0.3. Rules are in overview section 0.1.
Everything below this section is background. Don't quote its numbers or stories until you confirm them.

### Bullet (weight: Medium; lead with it for frontend roles, from overview 0.2)

*Overhauled dashboard data loading by moving fetch, parse and aggregation of ~650K labor values into a Web Worker pool, cutting main-thread blocking from ~3 s to ~150 ms.*

Numbers you may say:

- about 650,000 values
- main-thread blocking from about 3 seconds to about 150 milliseconds

How to back them: overview 0.3.

### Safe 60-second version

"At Infor, I worked on Workforce Management. One screen was a district labor dashboard. It compared forecast, scheduled and actual labor for many stores. It used 15-minute blocks for a whole week. That is about 650,000 numbers.

After the data arrived, the page froze for a few seconds. You could not click or scroll. I profiled it in Chrome DevTools. The network was fine. The API calls already ran in parallel. The time went to parsing the big JSON and doing the math on the main thread.

So I moved that work into a small pool of Web Workers. A worker is a background thread in the browser. Each worker took a group of stores, got its data, parsed it and did the math. The workers sent back compact number arrays, handed over without copying. The main thread only drew the page. Main-thread blocking dropped from about 3 seconds to about 150 milliseconds."

### Safe STAR speech (about 4 minutes)

**Situation.** "At Infor, I was an associate engineer on Workforce Management. The product forecasts how busy each store will be. Then it builds staff schedules. Our web UI was built in Angular **[CONFIRM]**.

One screen was a district labor dashboard. A district manager looks after a group of stores. The screen compared three things: forecast labor, scheduled labor and actual labor. It showed them per store and per department. It used 15-minute blocks for a week. So it had about 650,000 numbers.

The problem was simple to see. After the data arrived, the page froze for a few seconds. Clicks did nothing. Scrolling stopped."

**Task.** "My task was to make the page stay responsive while it loaded. The API belonged to another team, and their release was already planned. UX owned the screen design, so the screen had to look the same. My part was the profiling, the worker code, the data transforms and the tests. A senior engineer reviewed my design and my code."

**Action.** "First, I measured. I used the Chrome DevTools Performance panel. I slowed the CPU 4 times. That is like a slower office laptop.

The profile surprised me a little. The API calls were not the problem. They already ran in parallel. Waiting for an HTTP call does not block the page. The problem was what we did with the data. We parsed a big JSON response. We made a date object for every row. We grouped and summed in loops. All of that ran on the main thread. The main thread is the one thread that also handles clicks and drawing.

So I moved that work into Web Workers. A worker is a background thread with no access to the page. I used a small pool, about one worker per spare CPU core. Each worker took a group of stores, got its data, parsed it and did the math.

Then it sent back the results as plain number arrays. Those can be handed to the main thread without copying. The main thread only had to draw the charts and the grid.

I also handled the edge cases. If the user changed a filter, old work was cancelled and old results were dropped. If a worker failed, we could restart it. And the same math code could run on the main thread as a fallback. That math was a plain TypeScript module, so I could unit test it."

**Result.** "Main-thread blocking after the data arrived went from about 3 seconds to about 150 milliseconds. We measured it with Chrome DevTools and the Long Tasks API. We used the same 40-store test data. We slowed the CPU 4 times. And we took the middle result of 5 runs. Users could scroll and click while the data loaded."

**Lessons.**
1. "Profile before you fix. I almost tuned the API calls. The profile showed the real cost was CPU work."
2. "Use the right words. Waiting on the network doesn't block the page. Workers help with CPU work, not with waiting."
3. "Keep the heavy logic in plain functions. Then it runs in a worker, on the main thread, or in a unit test."

### Safe answers for the risky questions

**"Your resume says workers for concurrent API calls. Don't HTTP calls already run in parallel?"**
"Yes, they do. Waiting for an HTTP call doesn't block the page. Our Angular HttpClient calls were async and already parallel before my change. Parsing the response does block. Workers fixed the parsing and the math. I've since made the wording clearer."

**"Your bullet says the UI blocking is gone. Did you really remove all of it?"**
"No, not all of it. Drawing the page still takes some main-thread time. It went from about 3 seconds to about 150 milliseconds. That word was too strong. The measured number is the honest version."

**"How did you measure it?"**
"Chrome DevTools Performance panel, plus the Long Tasks API. A long task is main-thread work of 50 milliseconds or more. We added up the part of each long task over 50 milliseconds. Same 40-store test data, CPU slowed 4 times, middle result of 5 runs."

**"How do you know it felt smooth, and not just faster?"**
"A click can't be handled while a long task runs. So the worst wait for a click is about as long as the longest task. Before, one task ran for a long time. After, every task was short. That is why the page felt responsive." *(The exact longest-task numbers (N22) are background. Say them only once you confirm them.)*

**"Where does 650,000 come from?"**
"Simple math. 40 stores, 8 departments, and 7 days of 15-minute intervals. Then times 3 series: forecast, scheduled and actual."

**"Was it really 40 stores in production?"**
"40 stores was our test data for a large district. I don't want to claim a production district size I can't back up."

**"Why not do the math on the server?"**
"That is the better long-term fix. Less data would travel. But the API belonged to another team, and their release was already planned. So I wrote it up as a follow-up."

**"Why not just break the work into small chunks on the main thread?"**
"That keeps the page responsive, but the total work stays the same, and it takes longer. Workers run the work on other cores. The same math could also run on the main thread in small chunks, as a fallback."

**"How did the user experience change?"**
"The page no longer froze while loading. You could scroll and click while the data loaded."

**"Who did what?"**
"I did the profiling, the worker pool, the data transforms, the cancel logic and the tests. UX owned the design. Another team owned the APIs. QA ran the performance checks. A senior engineer reviewed my work."

**"What was the hardest part?"**
"Cancelling old work. If the user changed a filter, an old result could arrive late and overwrite the new one. So every request got an ID, and the page only accepted the latest one."

**"How did auth work inside the worker?"**
"Angular adds the login details for normal page calls, with its interceptors. A worker doesn't get those. So any call made from a worker has to handle auth on its own. It sends a 401 back to the page. The page owns the token refresh, in one place."

**"Which browsers?"**
"We supported current Chrome and Edge. Workers run in both."

**"What would you do differently?"**
"Push the math to the server, so less data travels. And add a performance check to the pipeline, so the freeze can't come back quietly."

---

## 0. Read this first: does the bullet make sense?

**Short answer: the idea is real, but the original wording is technically wrong in one place.** Web Workers are the standard browser tool for moving CPU-heavy work off the main thread. MDN and the Angular guide both describe this use. But "web workers for concurrent API calls" points at the wrong problem. HTTP calls (`fetch`, or `XMLHttpRequest`, which Angular 12's `HttpClient` uses under the hood) are already asynchronous. Waiting for them does not block the page, and many can run at the same time from the main thread. A sharp frontend interviewer will catch this in one question.

### The technical correction, in plain words

"The browser has one main thread for each page. It runs our JavaScript, and it also handles clicks, layout and painting. If our code runs for a long time, the page cannot respond. A network call is different. When Angular's HttpClient sends a request, the browser does the waiting somewhere else. The main thread is free until the response comes back. So the API calls were not the reason for the freeze. The freeze came from the CPU work after the data arrived: `JSON.parse` of about 18 MB, a `new Date()` for every row, grouping loops and big change-detection passes. Workers fix CPU work, because they run it on another thread."

The honest one-liner: **"The API calls were already parallel. The problem was what we did with the data."**

### Verdict table

| Part of the ORIGINAL bullet | Check against the docs | Verdict |
|---|---|---|
| "Optimized frontend performance" | Vague. Which metric? Main-thread blocking (like Total Blocking Time) is a standard lab metric that matches this fix. | Fix: name the metric |
| "by implementing web workers" | MDN: workers run scripts on a background thread; they can use `fetch`; they cannot touch the DOM. Angular CLI has `ng generate web-worker`. | Realistic |
| "for concurrent API calls" | HTTP calls are asynchronous and do not block the main thread while waiting. Concurrency of calls does not need workers. Workers help with parsing and math. | **Fix: technically wrong** |
| "eliminating UI blocking" | Rendering still uses the main thread. You can reduce blocking, not remove it. An absolute word that a measured result beats. | Fix: give the number |
| "on data-heavy dashboard views" | ~215K (store, department, interval) slots, ~650K values, ~18 MB JSON per view (N20). That is data-heavy for a browser. | Realistic |

### Facts from the docs that shape the design

1. **Workers have no DOM.** They run in their own global scope (`self`, not `window`). So the worker does data work only. The page draws. (MDN, Using Web Workers.)
2. **Workers can fetch.** `fetch` and `XMLHttpRequest` work inside a worker. So the worker can download the data itself, and the 18 MB response text never touches the main thread. Relative URLs in a worker resolve against the worker script's URL, not the page's `<base href>`, so the page should send absolute URLs.
3. **Messages are copied by default.** `postMessage` uses the structured clone algorithm. It deep-copies the data. Class prototypes and functions do not survive the trip. Copying a big object graph also costs main-thread time on the receiving side.
4. **An `ArrayBuffer` can be transferred, not copied.** In a transfer, the memory moves to the other thread, and the sender's buffer becomes empty (length 0). Typed arrays like `Float32Array` are not transferable themselves; you transfer their `.buffer`. (MDN, Transferable objects.)
5. **A long task is main-thread work of 50 ms or more.** The browser cannot stop a task in the middle, so input waits. A `PerformanceObserver` with type `longtask` reports them in Chrome and Edge. Chrome does not buffer old `longtask` entries for late observers, so the observer must start before the view opens. (MDN, PerformanceLongTaskTiming.)
6. **Blocking time = the part of each long task over 50 ms.** Total Blocking Time adds these up. A 250 ms task counts as 200 ms. (web.dev, TBT.)
7. **The worst input delay is bounded by the longest task.** A click that lands during a task waits for it to end. So cutting the longest task from ~1.9 s to ~80 ms (N22) caps the worst wait. The Event Timing API (`PerformanceObserver` type `event`, Chrome 76+) measures real input delay, if you want it from real users. By default it reports only events of 104 ms or more. You can pass `durationThreshold` to go lower, down to 16 ms. (MDN, PerformanceEventTiming.)
8. **DevTools CPU throttling does not slow worker threads.** It is a known Chromium issue: no throttler is attached to worker threads. So throttled runs are fair for main-thread numbers (N21, N22), but they make total load time look better than it is. So in the model, N23 is measured without throttling on a real office laptop. **[CONFIRM]**
9. **`navigator.hardwareConcurrency`** gives the number of logical processors. Browsers may report fewer. Don't treat it as exact. (MDN.)
10. **`SharedArrayBuffer` needs cross-origin isolation.** The page must send COOP and COEP headers (required in Chrome from version 92, mid-2021). That was a big change for a product with many embedded parts, so we did not use shared memory. (MDN.)
11. **The Angular guide warns about environments without workers** (for example server-side rendering). It says to keep a fallback that runs the same computation another way. The `ng generate web-worker` schematic even adds a usage snippet guarded by `typeof Worker !== 'undefined'` to a matching component, if one exists.
12. **Angular 12 bundles the worker with webpack 5.** `ng generate web-worker` adds a `tsconfig.worker.json` and creates the worker with `new Worker(new URL('./x.worker', import.meta.url))`. The worker source uses ES `import`s, but webpack ships it as a classic worker script, so no `{ type: 'module' }` is needed.
13. **Angular dropped IE11.** Angular 12 deprecated IE11 support, and Angular 13 (November 2021) removed it. IE11 does support dedicated workers, but it lacks `fetch`, `AbortController` and native Promises without polyfills.

### Suggested bullet (from overview 0.2)

*Overhauled dashboard data loading by moving fetch, parse and aggregation of ~650K labor values into a Web Worker pool, cutting main-thread blocking from ~3 s to ~150 ms.*

Why it is better:

- It names what moved: fetch, parse and aggregation. That is the correct technical story.
- It sizes the data (~650K values), so "data-heavy" is concrete.
- It replaces "eliminating" with a measured before and after.
- "Overhauled" is honest for an associate: you rebuilt the data path of one screen, not the whole frontend.

No-number fallback (overview 0.2): *"...so data-heavy dashboards no longer froze while loading."*

---

## 1. The 60-second version (model version: say the SAFE MODE one until you confirm)

"At Infor, I worked on Workforce Management, in Angular for this task. The district dashboard showed three numbers: forecast, scheduled and actual labor. It covered 40 stores and 8 departments. It used 15-minute blocks for a whole week. That is about 650,000 numbers. They came from 8 API calls, about 18 MB of JSON.

After the data arrived, the page froze. With the CPU slowed 4 times, the main thread was blocked for about 3 seconds. I profiled it. The 8 calls already ran in parallel. The long tasks came from `JSON.parse`, about 430,000 date objects, grouping loops and change detection.

So I built a pool of up to four Web Workers. Each worker fetches its group of stores, parses it, and adds it up. It sends back number arrays, handed over without a copy. The main thread only draws. Blocking dropped from about 3 seconds to about 150 milliseconds. The longest task went from about 1.9 seconds to about 80 milliseconds. So no click had to wait long."

---

## 2. Main STAR speech (model version: say the SAFE MODE one until you confirm)

### Situation (about 1 minute)

"In December 2021, I moved to a short frontend task on Infor Workforce Management. **[CONFIRM month]** The web UI was Angular, version 12 I think, with the Infor Design System components. **[CONFIRM]**

The screen was a district labor dashboard. *(made up name)* A district manager looks after a group of stores. The screen showed three series: forecast labor, scheduled labor and actual labor. It showed them for every store and department, in 15-minute blocks, for a week. Then it rolled them up by hour, day and department. It showed the variance in percent. It also showed the gaps where coverage was too low. There were charts on top and a data grid below.

Our test data for a large district had 40 stores. 40 stores, times 8 departments, times 672 blocks a week. That is about 215,000 slots. With three series, about 650,000 numbers.

After the data arrived, the page froze for a few seconds. Clicks did nothing. Scrolling stopped."

### Task (about 30 seconds)

"My task was to make the page responsive during and after loading. There were two limits. The API belonged to another team, and their release was already planned. And UX owned the design, so the screen had to look the same. My part was the profiling, the worker pool, the data transforms, the cancel logic and the tests. A senior engineer reviewed the design. QA ran the performance checks."

### Action (about 2 minutes)

"First, I measured. I recorded the page in the Chrome DevTools Performance panel, with the CPU slowed 4 times.

The network part looked fine. 8 requests went out together and came back in parallel. Then the main thread went red. One task took about 1.9 seconds. In total, about 3 seconds were blocking time. The flame chart showed where it went. `JSON.parse` on about 18 MB. About 430,000 `new Date()` calls, one per row. Grouping loops that copied objects. Sorting. And Angular change detection over big arrays.

So the fix was not about the API calls. They were already parallel. The fix was to move the CPU work off the main thread.

I generated a worker with the Angular CLI. Then I built a small pool. *(made up name: `LaborWorkerPool`)* The size is the number of cores minus one, with a limit of four. I split the stores into 4 groups of 10. Each worker fetched its own group. **[CONFIRM who made the HTTP call]** That way the 18 MB of response text never reached the main thread.

Inside the worker, I avoided the expensive parts. I did not make a date object per row. I worked out each row's slot number from the store's own week start. That also handles daylight-saving weeks. On those, one day has 92 or 100 blocks. Then I wrote the results into `Float32Array` buffers. Those are plain arrays of numbers. I sent them back as transferables. That means the memory moves without a copy.

On the main thread, Angular redraws the page after every event by default. So I told Angular to ignore the worker messages, and redraw only once, at the end. The grid only drew the rows on screen. **[CONFIRM the grid feature]**

Last, the edge cases. Every request had an ID. If the user changed a filter, the old download was aborted, and any late result was dropped. A worker that stopped answering was replaced. If workers were not available, the same functions ran on the main thread in small chunks."

### Result (about 1 minute)

"Main-thread blocking after the data arrived dropped from about 3,000 milliseconds to about 150. That is about 95% less. The longest single task went from about 1.9 seconds to about 80 milliseconds. A click waits at most for the task that is running. So the worst wait for a click went from almost 2 seconds to under 100 milliseconds.

We measured with DevTools and a `PerformanceObserver` for long tasks. We used the same 40-store test data in QA. We slowed the CPU 4 times. We took the middle result of 5 runs. QA repeated the check.

For users, the page no longer froze. They could scroll and switch tabs while the data loaded." *(Only if asked, and only once confirmed: "On a normal office laptop, without any slowdown, the page became usable in about 3 seconds instead of about 6." That is N23.)*

### Lessons learned (about 40 seconds)

1. "**Profile first.** My first guess was the API calls. The profile showed CPU work. Without measuring, I would have fixed the wrong thing."
2. "**Know what blocks and what doesn't.** Waiting on the network does not block. Running code does. That one idea decided the design."
3. "**Moving work is not the same as removing work.** Workers moved the work. The bigger win long-term is sending less data, so the math belongs on the server."
4. "**Pure functions pay off.** The math was plain TypeScript with no browser APIs. So it ran in the worker, in the fallback, and in fast unit tests."
5. "**Know your tools' limits.** DevTools slowdown doesn't slow workers. So I used it only for main-thread numbers."

---

## 3. Deep-dive notes (use these when they ask for more)

### 3.1 Before and after, step by step

```
BEFORE (all CPU work on the main thread)
  main thread: route opens -> forkJoin of 8 HttpClient calls (XHR; already parallel; waiting does NOT block)
               -> each response: JSON.parse (~2.25 MB each) + new Date() per row (~54K rows)  [long tasks]
               -> when all 8 are back: group, sum, spread-copy, sort, variance, gaps          [one ~1.9 s task]
               -> Angular change detection over big arrays + grid/chart render               [more long tasks]
  user: clicks and scroll wait (~3 s of blocking time at 4x CPU slowdown)

AFTER (main thread only draws)
  main thread: filter change -> 250 ms debounce (first open: none) -> LaborWorkerPool.load(groups, requestId)   (made up name)
               -> postMessage to a free worker: { type:'load', requestId, group, urls (absolute), stores }
  worker 1..N (N = min(cores - 1, 4)), one store group (10 stores) at a time:
               -> fetch its 2 calls together (Promise.all), with the token from 'init' (or the session cookie)
               -> parse JSON, map each row to a slot index from that store's week start (no Date objects)
               -> sum into Float32Array buffers (intervals, hours, days, department totals)
               -> postMessage(result, [buffers])   // transfer: memory moves, no copy
  main thread: drop results whose requestId is old
               -> when all groups are done: zone.run(...) once -> OnPush components -> charts + virtual grid
  user: filters and navigation respond (~150 ms of blocking; longest task ~80 ms)
```

Plain words: "Before, the page did the waiting and the thinking. The waiting was fine. The thinking froze the page. After, the workers do both. The page only draws."

### 3.2 Where the 3 seconds went (model breakdown, background only)

At 4× CPU slowdown, same 40-store data. Numbers add up to N21 and N22. **[CONFIRM: you will not remember this split; use it only to explain the idea]**

| Main-thread work | Task shape | Blocking time (part over 50 ms) |
|---|---|---|
| 8 response handlers: `JSON.parse` of ~2.25 MB + `new Date()` per row (~54K rows each) | 8 tasks of ~160 ms | 8 × ~110 = ~880 ms |
| Final grouping, spread copies, sorting, variance, coverage gaps, then the first change-detection pass | 1 task of ~1,900 ms (N22) | ~1,850 ms |
| Grid and chart rendering, follow-up change detection | a few tasks | ~270 ms |
| **Total** | | **~3,000 ms (N21)** |

How the 8 calls split (model) *(made up endpoint layout)* **[CONFIRM the real calls]**:

- 2 endpoints × 4 store groups of 10 stores = 8 calls.
  - The "plan" endpoint returns forecast and scheduled: 2 values per row.
  - The "actuals" endpoint returns actual: 1 value per row.
- Each call covers 10 stores × 8 departments × 672 intervals = **53,760 rows (~54K)**.
- Total rows: 8 × 53,760 = **430,080 row objects (~430K)**, so ~430K `new Date()` calls before the fix.
- Values: 215,040 slots × 2 (plan) + 215,040 × 1 (actuals) = **645,120 (~650K)**. Same as N20.
- Bytes: 18 MB ÷ 8 ≈ 2.25 MB per response; 18,000,000 ÷ 430,080 ≈ **42 bytes per row**. That fits only a compact shape: the store and department sit once on a parent object, and each interval row is a UTC timestamp plus one or two numbers with one-letter keys. **[CONFIRM the real shape]**
  - Plan row: `{"t":"2021-12-13T15:15:00Z","f":1.25,"s":1.5},` = **46 bytes** (with its comma).
  - Actual row: `{"t":"2021-12-13T15:15:00Z","a":1.25},` = **38 bytes**.
  - Half the rows are each kind, so the average is (46 + 38) ÷ 2 = **42 bytes**. 430,080 × 42 ≈ 18.1 MB. The parent objects add a few KB.
  - Real values vary in length (`0` overnight, `1.375` with three decimals), so treat it as "about 40 to 45 bytes a row".

### 3.3 Creating the worker (Angular 12 CLI)

```bash
ng generate web-worker dashboard/labor
# adds tsconfig.worker.json and "webWorkerTsConfig" in angular.json (if not there yet)
# creates src/app/dashboard/labor.worker.ts
# if a component named "labor" exists there, adds a usage snippet guarded by typeof Worker !== 'undefined'
```

The page creates it with:

```ts
const worker = new Worker(new URL('./labor.worker', import.meta.url));
```

`import.meta.url` is the second argument to `URL`, not to `Worker`. Angular 12's CLI uses webpack 5. Webpack sees this pattern and builds the worker as its own bundle. The worker source can `import` normal TypeScript modules, but the shipped file is a classic worker script, so there is no `{ type: 'module' }`.

```
src/app/dashboard/
  labor-aggregate.ts        pure functions: parse rows, slot index, sum, roll up  (no DOM, no Angular)
  labor-aggregate.spec.ts   unit tests with fixtures (normal week, DST weeks, mixed time zones, missing rows)
  labor.worker.ts           message handling + fetch, calls labor-aggregate
  labor-worker-pool.ts      Angular service: create workers, split groups, cancel, merge, fallback
```

### 3.4 The worker (sketch)

```ts
/// <reference lib="webworker" />
import { aggregateGroup, GroupResult, StoreWeek } from './labor-aggregate';

class HttpError extends Error {
  constructor(readonly status: number) { super(`HTTP ${status}`); }
}

let token = '';
const running = new Map<number, AbortController>();

addEventListener('message', async ({ data }) => {
  if (data.type === 'init' || data.type === 'token') { token = data.token; return; }
  if (data.type === 'cancel') { running.get(data.requestId)?.abort(); return; }
  if (data.type !== 'load') { return; }

  const ctrl = new AbortController();
  running.set(data.requestId, ctrl);
  try {
    // 2 calls per group, both at once. URLs are absolute: in a worker,
    // relative URLs resolve against the worker script, not the page.
    const bodies = await Promise.all(data.urls.map((url: string) =>
      fetch(url, { headers: { Authorization: `Bearer ${token}` }, signal: ctrl.signal })
        .then(r => {
          if (!r.ok) { throw new HttpError(r.status); }
          return r.json();                       // the parse runs here, off the main thread
        })));
    // per-store week start and length: a group can mix time zones (e.g. Arizona + Texas)
    const stores: StoreWeek[] = data.stores;     // { id, weekStartUtc, intervalsInWeek }
    const result: GroupResult = aggregateGroup(bodies, stores);
    postMessage({ type: 'result', requestId: data.requestId, group: data.group, result },
                result.buffers);                 // transfer list: the buffers move, no copy
  } catch (e) {
    if (ctrl.signal.aborted) {
      // always answer, so the pool knows this worker is free again
      postMessage({ type: 'cancelled', requestId: data.requestId, group: data.group });
    } else {
      postMessage({ type: 'error', requestId: data.requestId, group: data.group,
                    status: e instanceof HttpError ? e.status : 0 });
    }
  } finally {
    running.delete(data.requestId);
  }
});
```

Notes:

- Every `load` ends with exactly one reply: `result`, `error` or `cancelled`. The pool frees the worker on any of them.
- `postMessage(message, transfer)` in a dedicated worker takes the transfer list as the second argument. After the call, the worker's buffers have length 0. That is expected.
- `GroupResult` holds typed arrays plus small plain fields (store IDs, labels). Typed arrays are not transferable themselves. Their `.buffer` is. So `result.buffers` is a list of `ArrayBuffer`s.
- No class instances cross the boundary. Structured clone drops prototypes, so the page would get plain objects anyway.
- A `cancel` message can only be read when the worker's own event loop is free. Abort stops the download and the parse wait. If the worker is already inside the synchronous `aggregateGroup`, it finishes (tens of milliseconds at full speed for 10 stores), posts the result, and the page drops the stale ID.

### 3.5 The slot index (no `Date` per row)

In the model, the API rows had ISO timestamps in UTC, for example `2021-12-13T15:15:00Z` (09:15 in Dallas). The parser also accepts the offset form, `2021-12-13T09:15:00-06:00`. **[CONFIRM the real format]** Making a `Date` for each of ~430K rows was slow. So the worker reads the numbers straight from the string and uses `Date.UTC`, which returns a number and makes no object.

```ts
const INTERVAL_MS = 15 * 60 * 1000;   // 900,000

export function toUtcMs(s: string): number {
  const local = Date.UTC(+s.slice(0, 4), +s.slice(5, 7) - 1, +s.slice(8, 10),
                         +s.slice(11, 13), +s.slice(14, 16));
  if (s[19] === 'Z') { return local; }
  const sign = s[19] === '-' ? -1 : 1;
  const offsetMin = sign * (+s.slice(20, 22) * 60 + +s.slice(23, 25));
  return local - offsetMin * 60_000;   // 09:15 at -06:00 is 15:15 UTC
}

export function slotIndex(rowStart: string, weekStartUtc: number): number {
  return Math.round((toUtcMs(rowStart) - weekStartUtc) / INTERVAL_MS);
}
```

Why this handles daylight saving: the index counts real 15-minute steps from **that store's** week start. A spring week has 668 slots (one day has 92). A fall week has 676 (one day has 100). A normal week has 672.

**Week start and week length are per store, not per group.** A group can mix time zones. For example, an Arizona store (no daylight saving) and a Texas store in the week of Nov 7, 2021: Arizona has 672 slots and Texas has 676. Each store's `weekStartUtc` is also different. So the page sends `{ id, weekStartUtc, intervalsInWeek }` for every store.

Where the week start comes from (model): the store list from the server sends each store's `weekStartUtc` (the UTC instant of that store's local week start) and `intervalsInWeek`. **[CONFIRM]** That is the simplest honest design. The browser can't do it directly: `Intl.DateTimeFormat` formats an instant in a zone, but it can't turn "Sunday 00:00 in America/Chicago" into UTC. In 2021 that took a small time-zone library (moment-timezone or Luxon) or a `formatToParts` loop. We don't use the user's laptop time zone, and never `new Date(localString)`; a district manager in Chicago may look at a store in Phoenix.

`intervalsInWeek` = `(next weekStartUtc − weekStartUtc) ÷ 900,000`, so it is 668, 672 or 676 by itself.

### 3.6 The buffer layout (padded stride)

One `Float32Array` per store group for the interval series. Every store gets the longest possible week, **676 slots**, so the index stays one formula:

```
index = ((store * DEPTS + dept) * SERIES + series) * STRIDE + slot
  DEPTS = 8, SERIES = 3 (0 forecast, 1 scheduled, 2 actual), STRIDE = 676
  slots past that store's intervalsInWeek are padding (668 or 672 used; 676 in a fall week)
size per 10-store group = 10 * 8 * 3 * 676 = 162,240 floats = 648,960 bytes
```

**Padding rule: fill with 0, and never read it.** Every loop over a store's slots stops at that store's `intervalsInWeek`, never at `STRIDE`. Padding is filled with 0 (a new `Float32Array` starts at 0 anyway), so a bug that reads past the end adds nothing instead of turning a whole district total into `NaN`. A unit test sums a spring-week store (668 slots) and checks that the total is finite and matches a hand count.

Plus small rollup buffers (hour, day, department totals) and a variance array. Hourly rollups use a stride of 169 (a fall week has 169 hours, a spring week 167, a normal week 168). Sums are done in normal JavaScript numbers (64-bit) and stored as 32-bit floats. Labor hours per interval are small numbers, so 32-bit precision (about 7 digits) is enough for display. Totals for the grid are kept as 64-bit values in a small `Float64Array`. **[CONFIRM the real layout]**

Why typed arrays: no per-row object, small memory, fast loops, and they can be transferred.

### 3.7 The pool on the main thread (sketch)

```ts
@Injectable({ providedIn: 'root' })
export class LaborWorkerPool implements OnDestroy {          // (made up name)
  private readonly size = Math.max(1, Math.min((navigator.hardwareConcurrency || 2) - 1, 4));
  private workers: Worker[] = [];
  private latest = 0;

  constructor(private zone: NgZone, private auth: AuthService) {}

  load(groups: StoreGroup[]): Promise<MergedResult> {
    const requestId = ++this.latest;
    this.cancelOthers(requestId);                   // posts { type:'cancel' } to busy workers
    return this.runQueue(groups, requestId)         // each free worker takes the next group
      .then(results => {
        if (requestId !== this.latest) { throw new StaleResult(); }   // a newer filter won
        return this.zone.run(() => merge(results)); // re-enter Angular once
      });
    // the caller catches StaleResult and ignores it (no error toast, no unhandled rejection)
  }
  // ensureWorkers(): inside zone.runOutsideAngular(...), creates workers with
  //   new Worker(new URL('./labor.worker', import.meta.url)), adds the 'message' and 'error'
  //   listeners, and posts { type:'init', token }. The zone is captured when the listener is
  //   added, so worker messages never start change detection.
  // runQueue(): frees a worker on 'result', 'error' or 'cancelled'; 30 s timeout per group;
  //   on timeout -> terminate, recreate, retry once
  // cancelOthers(): also drops the old request's groups still waiting in the queue (with 3 workers
  //   and 4 groups, one waits), and rejects the old runQueue promise with StaleResult, so it settles
  //   instead of waiting forever for groups that will never run
  // ngOnDestroy(): terminate all workers
}
```

Pool size: `min(cores − 1, 4)` (N24). "Minus one" leaves a core for the main thread and the browser. The cap of 4 is because there were only 4 store groups in the large test district, and more workers cost start-up time and memory. On an 8-thread laptop that is 4 workers. On a 4-thread laptop, 3 workers, and the fourth group waits for a free worker. On a 2-thread laptop, 1 worker: the main thread still gets only short tasks, so blocking still drops, but total time does not improve much.

Merging: each result carries its group number, so the order they arrive in does not matter. `merge` places each group's buffers into the district view and adds up the district totals.

### 3.8 Angular side: zone, change detection, grid, charts

- **Zone.** Angular's zone.js runs change detection after async callbacks it tracks. zone.js patches `addEventListener` and `onmessage` on `Worker`, and the zone is captured when the listener is registered. So the part that really avoids change detection is **registering the worker listeners inside `runOutsideAngular`**. Then the pool re-enters with `zone.run` once, when all groups are done. (A `.then` added later in an Angular zone would trigger change detection anyway, so `zone.run` there is just explicit.)
- **OnPush.** The chart and grid components use `ChangeDetectionStrategy.OnPush`. They update only when their input reference changes. The pool gives a new result object each time, never a mutated one.
- **What a grid row is.** One row per store, department and day: 40 × 8 × 7 = **2,240 rows**. The columns are the hours of that day plus a day total. **[CONFIRM]** With 25 hour columns (see the DST note below), a day total and a label, that is 2,240 × 27 = ~60,000 cells. Too many to draw at once, so virtual scrolling was worth it.
- **DST days in the grid (model plan).** A time-change day has 23 or 25 hours. The grid uses 25 hour columns. On the fall day (Nov 7, 2021), a DST store's row fills a 25th column, "1 a.m. (2nd)". On the spring day (Mar 14), the "2 a.m." cell is blank for DST stores. Arizona rows never use those cells. The day total is always the sum of that row's real hours. **[CONFIRM how the real grid showed it]**
- **Grid.** The IDS datagrid has a `virtualized` option **[CONFIRM which grid and option you used]**. It still takes the full dataset, but it only puts the visible rows in the DOM. Building 2,240 small row objects from the buffers is cheap (a few milliseconds). The expensive part was DOM, and virtualization removes it.
- **Charts.** The chart gets hourly rollups (168 points per series; a single DST store has 167 or 169 in a DST week, while the district line stays at 168, see below), not 672 points per interval, unless the user zooms into one day. **[CONFIRM]**
- **District chart with mixed zones (model rule).** The district line adds up 40 stores by **store-local hour**: "Monday 9 a.m." means 9 a.m. at each store, even though Phoenix and Dallas reach it at different instants. That matches how a manager reads a staffing chart. The chart has 168 points. In the fall week, a DST store's repeated 1 a.m. hour is added into the one "1 a.m." point. In the spring week, its missing 2 a.m. hour adds nothing. **[CONFIRM]** The IDS charts draw with SVG and DOM (D3-based), not canvas. **[CONFIRM against the IDS charts docs]**

### 3.9 Cancel and stale results

- Week and district changes are **debounced by about 250 ms**. That merges clicks closer than 250 ms. Clicks about 400 ms apart are not merged: each one starts a load, and the cancel path below does the real work. The first open of the route skips the debounce, so it adds nothing to the time-to-usable number.
- Each `load` gets a new `requestId`. The latest one wins.
- On a filter change (another week, another district), the pool posts `{ type: 'cancel', requestId }` for the old one. The worker calls `abort()` on its `AbortController`, so the `fetch` stops. The worker replies `cancelled`, and the pool frees it right away. The new groups don't wait behind old ones.
- The pool also removes the old request's groups that are still in the queue, and rejects the old promise as stale. The caller ignores a stale rejection, so there is no error toast and no promise left hanging.
- If the worker is already in the math, the cancel waits until the math ends. Then the result arrives, and the page drops it, because its ID is not the latest. **"Abort stops the download. If the worker is already in the math, it finishes, posts, and the page drops the stale ID."**
- Stronger option, if instant cancel of CPU work ever matters: `terminate()` the busy worker and create a new one. It costs tens of milliseconds. We kept terminate for hung workers only.
- Department and store filters inside the same week did not need a new fetch. The page re-filtered the buffers it already had. Only a new week or district needed new data.

### 3.10 Failure handling

| Failure | What happens |
|---|---|
| API returns 401 | The worker posts an `error` with status 401. The page runs **one** token refresh (single flight: a shared promise, so 4 workers hitting 401 together cause one refresh, not four). Then it sends `{ type:'token' }` to every worker and retries each failed group once. |
| API returns 5xx or a network error | The group fails. The page shows the normal error message with a retry button. Groups that worked stay on screen, marked partial. **[CONFIRM]** |
| A worker throws (bug) | The `error` event fires on the page. The pool terminates that worker, creates a new one, and retries the group once. A second failure shows the error message. |
| A worker hangs | 30-second timeout per group. Then terminate, recreate, retry once. |
| Workers cannot be created (no `Worker`, CSP block) | Fallback: `HttpClient` on the main thread, then the same `labor-aggregate` functions, one store at a time, yielding with `setTimeout(0)` between stores. It reduces blocking, but it does not meet the target: each 2.25 MB response parse is still one long task (roughly 100–160 ms at 4× slowdown). |
| The user leaves the page | `ngOnDestroy` cancels all work and terminates the workers. |

### 3.11 How I tested it

1. **Unit tests of the pure module** (Karma and Jasmine, the Angular default then **[CONFIRM]**): normal week, spring and fall DST weeks, a group mixing an Arizona store with a Texas store in the Nov 7 week, missing intervals, nulls, rounding of variance. Also: a spring-week store's total is finite and matches a hand count (padding is never read); the Nov 7 grid row for a Texas store fills the "1 a.m. (2nd)" column and the Arizona row leaves it blank; the district hourly chart has 168 points in both DST weeks.
2. **Same-answer test.** I kept the old aggregation code as a test helper. Both versions ran on the same fixture. Every total had to match within a small tolerance (float32), for example a relative error under 1e-5 **[CONFIRM the real tolerance]**. Exact equality fails because Float32 values and a different adding order round differently. This showed the rewrite did not change the numbers on screen.
3. **Worker protocol test.** The message handler was a plain function, so the test called it directly with fake `fetch` and `postMessage`. Checked: cancel sends `cancelled`, 401, stale IDs, and that buffers are in the transfer list. To prove a real transfer, a test in a real browser checks `buffer.byteLength === 0` on the sender after `postMessage`.
4. **Pool test.** A fake `Worker` class: out-of-order results, a hung worker, a failed worker, a cancel that frees the worker, a cancel that drops a queued group and settles the old promise, 4 workers getting 401 at once (one refresh), and the fallback path.
5. **Performance check.** A small script with a `PerformanceObserver` for `longtask`, started before the route opened. Same QA data, CPU slowed 4×, 5 runs, median. Main-thread numbers only. QA repeated it on their machines. The time-to-usable check (N23) ran without throttling on a mid-range 4-core office laptop. **[CONFIRM]**

### 3.12 Security

- **Cookie or token.** If the app used an HttpOnly session cookie, a same-origin worker `fetch` sends it by itself (`credentials: 'same-origin'` is the default). Then nothing is passed to the worker. If the app used a bearer token, the page passed it in an `init` message. **[CONFIRM how auth really worked]**
- **Token safety.** The worker holds the token in memory only. Never in a URL, never in `localStorage`. A message to a same-origin dedicated worker can't be read by other origins. If an attacker has XSS on the page, they already have the token there. So the worker adds no new exposure.
- **Interceptors.** Angular's HTTP interceptors do not run inside a worker. So the worker adds the header itself and sends 401s back to the page, which owns the refresh.
- **CSP.** Two parts. Creating the worker is checked by the page's `worker-src` (falling back to `child-src`, then `script-src`); our worker file is same-origin, so `'self'` covers it. What the worker itself may fetch is checked by the CSP on the worker script's own response (CSP Level 3). The worker file is served with the same headers as the rest of our app, so the same policy applies. No `blob:` workers. **[CONFIRM the product's CSP]**
- **Data.** This view shows hours per store and department. No employee names. **[CONFIRM]** Nothing was cached to disk.

### 3.13 Accessibility while loading

These were suggested in review, and small to add. **[CONFIRM who added them]**

- The dashboard region has `aria-busy="true"` while loading, and `false` when done.
- A polite live region says "Labor data loaded" once, not on every group.
- Because the main thread stays free, keyboard focus and screen-reader output keep working during the load.

### 3.14 Deploy and run

It shipped as a normal frontend release with the rest of the WFM web UI. A settings flag could switch the dashboard back to the main-thread path, in case of a problem in a client environment. **[CONFIRM, or drop it]** No server change was needed.

---

## 4. Question bank with spoken answers

> **Safe mode:** concept answers here (event loop, workers, transfer, design reasons) are safe. Any answer with **[CONFIRM]**, an exact count beyond overview 0.3, or a story about a specific event is not safe yet. For those, use the SAFE MODE answers at the top of this file.

### A. Basics

**A1. What is the main thread?**
"It is the one thread that runs a page's JavaScript. It also handles clicks, layout and painting. If my code keeps it busy, the page can't respond. That is what 'the page froze' means."

**A2. Explain the event loop in simple words.**
"The browser keeps a queue of tasks. The main thread takes one task, runs it to the end, then takes the next. Clicks, timers and network responses all wait in that queue. A task can't be stopped in the middle. So one long task makes everything else wait."

**A3. What is a Web Worker?**
"A background thread for JavaScript in the browser. It has its own global scope and no access to the page's DOM. The page and the worker talk with messages. It is good for CPU-heavy work like parsing and math."

**A4. Why doesn't an HTTP call block the UI?**
"Because the browser does the network waiting outside our JavaScript. Angular's HttpClient used XMLHttpRequest in Angular 12, and both XHR and `fetch` are async. The main thread is free until the response comes back. Only the code that runs on the response uses the main thread."

**A5. Then what does async/await do, and why wasn't it enough?**
"Async/await is a nicer way to write promise code. It helps with waiting, not with work. When the data comes back, the parsing and math still run on the main thread in one go. So async code can still freeze the page if the work after the await is heavy."

**A6. What is a long task?**
"Main-thread work that runs 50 milliseconds or more. The browser can't interrupt it, so input waits. Chrome shows long tasks in DevTools, and the Long Tasks API reports them to code."

**A7. What is blocking time?**
"For each long task, the part over 50 milliseconds. A 250 millisecond task has 200 milliseconds of blocking time. Total Blocking Time adds them all up. It tells you how long the page was unable to respond quickly."

**A8. What is the labor dashboard, in business words?**
"It shows a district manager three things for each store and department. How much labor the forecast said we need. How much was scheduled. And how much was actually worked. The gaps show where stores are understaffed or overstaffed."

### B. Design and architecture

**B1. Walk me through the design.**
"The page asks a small pool of workers to load the data. Each worker takes a group of stores. It fetches its data, parses it and adds it up. It sends back typed arrays as transferables, so there is no copy. The page drops old results, re-enters Angular once, and draws the charts and grid."

**B2. Why did the worker do the fetch, not the page?**
"If the page fetched with normal JSON, it would parse 18 megabytes on the main thread. That is the freeze. Letting the worker fetch means the big text never touches the main thread. The price was auth and error handling written a second time in the worker, because Angular's interceptors don't run there. There was a third option, which I cover next." **[CONFIRM who made the HTTP call]**

**B3. Why not keep HttpClient, ask for `responseType: 'arraybuffer'`, and transfer the raw bytes to the worker?**
"That was a real option, and a good one. It keeps the interceptors for auth, refresh, errors and logging. The main thread does no parse, and the buffer moves without a copy. The worker then runs `TextDecoder` and `JSON.parse`. Worker-fetch saved one hop and kept even the download events off the main thread. It also avoided 8 extra change-detection passes: each HttpClient response finishes inside Angular's zone, unless you wrap it outside. But the duplicated auth was the price. Today I'd probably pick the ArrayBuffer transfer." **[CONFIRM which one you actually built]**

**B4. Why a pool and not one worker?**
"One worker would fix the freeze, but it would do all the work alone. With several workers, groups of stores run on several cores at the same time. So the data is ready sooner, not just off the main thread."

**B5. How did you choose the pool size?**
"Cores minus one, capped at four. Minus one leaves room for the main thread and the browser. The cap is four because the large test district had four store groups. More workers also cost start-up time and memory. On a 2-core laptop it's one worker. Blocking still drops, but total time doesn't improve much." **(N24)**

**B6. How did you split the work?**
"Into 4 store groups of 10 stores. Stores are independent, so no worker needs another worker's data. The district totals are just sums of the group totals. That made merging simple."

**B7. Why split by store and not by series or by day?**
"Each API call already returned data per store group. Splitting by store meant each worker owned whole calls. Splitting by day or series would have meant cutting responses up after parsing, which is the expensive part."

**B8. How do you merge results that arrive in any order?**
"Each result carries its group number. The pool waits until all groups are done. Then it puts each group's buffers in its slot and adds the district totals. Order doesn't matter."

**B9. Why typed arrays and not normal objects?**
"Hundreds of thousands of small objects cost memory and time to create, copy and walk. A typed array is one block of numbers. It is fast to loop over. And its buffer can be transferred, so the page gets it without a copy."

**B10. What did the main thread still do?**
"Draw. It built the grid rows, drew the charts, and ran change detection once. That is the remaining 150 milliseconds or so of blocking."

**B11. Why not render the charts in a worker too, with OffscreenCanvas?**
"Our chart components drew with SVG and the DOM, not canvas. So OffscreenCanvas didn't apply. Moving to it would mean a new chart library. And the remaining main-thread time, about 150 milliseconds, didn't justify that." **[CONFIRM the chart type]**

**B12. Did you consider SharedArrayBuffer?**
"Yes, briefly. It lets threads share memory with no transfer at all. But it needs the page to be cross-origin isolated, with COOP and COEP headers. That could break embedded parts of the product. Transfers were already almost free, so we didn't need it."

**B13. Why not WebAssembly?**
"Wasm can make math faster. But our cost was mostly parsing JSON and making objects. Wasm doesn't remove the parse, and it would still block the main thread if it ran there. Workers solved the real problem with plain TypeScript the team could maintain."

**B14. Did workers make the network faster?**
"No. Workers share the page's connections to the same server. On HTTP/1.1, Chrome allows about 6 connections per host, so 8 calls queue a little, before and after. Same connections, same calls. The gain was all CPU."

### C. Web Workers in depth

**C1. What can't a worker do?**
"It can't touch the DOM. It can't read `window` or `document`. It can't use things like `localStorage`. It can use `fetch`, timers, IndexedDB and web sockets."

**C2. How does `postMessage` send data?**
"By default it copies the data with the structured clone algorithm. That is a deep copy. Functions and DOM nodes can't be cloned, and class prototypes are lost. For an `ArrayBuffer`, you can transfer it instead of copying it."

**C3. What does 'transferable' mean?**
"The memory is handed over to the other thread without copying. The sender's buffer becomes empty, length zero. So it is fast even for megabytes."

**C4. Can you transfer a Float32Array?**
"Not the typed array itself. You transfer its `.buffer`, the `ArrayBuffer` under it. You send the array or the buffer in the message, and put the buffer in the transfer list."

**C5. What's the cost of starting a worker?**
"The browser loads and runs the worker script, and the worker gets its own memory. It is tens of milliseconds, not seconds. So we created the pool once and reused it. **[CONFIRM: we did not log start-up time]**"

**C6. How much memory did the workers use?**
"Each worker holds its group's parsed JSON for a moment, about a quarter of the data. After the parse, the result is about 650 kilobytes of floats per group. The parsed objects are freed after the sums. I don't have exact memory numbers to give you."

**C7. Dedicated vs shared worker?**
"A dedicated worker belongs to one page. A shared worker is for sharing across tabs. We had nothing to share across tabs, and a dedicated worker is simpler to reason about. So dedicated."

**C8. How do you handle errors in a worker?**
"Inside, I catch errors and post a typed error message with the status. If the worker itself crashes, the page gets an `error` event. Then the pool terminates it, makes a new one and retries once."

**C9. How do you debug a worker?**
"Chrome DevTools shows each worker as its own thread. You can set breakpoints in the worker file and see its console logs. The Performance panel shows worker tracks too. It is harder than normal code, so I kept the logic in pure functions I could test without a worker."

**C10. Why not `requestIdleCallback` or chunking only?**
"Chunking keeps the page responsive, because each chunk is short. But the total work stays the same, and it all runs on one core. So the data is ready later, not sooner. And one big `JSON.parse` can't be chunked. We kept chunking only as the fallback."

**C11. How do workers and the CPU throttling in DevTools interact?**
"DevTools slows only the main thread. Workers run at full speed. It's a known Chromium issue. So the blocking number is fair, because the main thread really did less. But a throttled load-time number would flatter the workers. For that one, I trust a run on a real office laptop without throttling."

### D. Angular

**D1. How do you add a worker in Angular?**
"`ng generate web-worker` and a location. It adds a worker tsconfig and a worker file. The page creates it with `new Worker(new URL('./labor.worker', import.meta.url))`. In Angular 12, the CLI uses webpack 5. It bundles the worker as a classic worker, so `import` works without `{ type: 'module' }`."

**D2. What is NgZone, and why run outside it?**
"Angular's zone notices async events and runs change detection after them. Worker messages count. The zone is captured when you add the listener. So I added the worker listeners inside `runOutsideAngular`. Then I re-entered once with `zone.run`, when all data was ready."

**D3. What is OnPush?**
"A change detection mode. The component is checked only when its input reference changes, or an event happens inside it. Our results were always new objects, never changed in place. So OnPush skipped most of the checks."

**D4. Why didn't HttpClient work inside the worker?**
"HttpClient lives in Angular's dependency injection on the main thread. The worker has no Angular. So the worker used plain `fetch`. The cost was that interceptors didn't run there. Auth headers and error handling had to be added in the worker." **[CONFIRM who made the HTTP call]**

**D5. How did virtual scrolling help?**
"A grid row was one store, department and day, so about 2,240 rows with hour columns. That's tens of thousands of cells. Virtual scrolling only puts the visible rows in the DOM. The grid still gets all rows, but the DOM stays small. On a time-change day, a row has 23 or 25 hours, so the grid needs a 25th hour column. **[CONFIRM the row unit and the grid feature]**"

**D6. Which Angular version?**
"Angular 12, I believe, with TypeScript 4. **[CONFIRM]** The `new URL(..., import.meta.url)` worker syntax works there."

**D7. How did the Infor Design System fit in?**
"The UI used the Infor Design System components through their Angular wrappers. UX owned the screen design. My change didn't touch how it looked. Only how the data got there. **[CONFIRM]**"

### E. Data

**E1. What data did the view use?**
"Per store, per department, per 15-minute interval, for one week: forecast labor, scheduled labor and actual labor. Plus store details like time zone and week start. Then rollups by hour, day and department."

**E2. How big was it?**
"For our large test district, about 650,000 values. 40 stores, times 8 departments, times 672 intervals, is about 215,000 slots. Times 3 series. About 18 megabytes of JSON, about 2 compressed." **(N20)**

**E3. How many rows per API call?**
"Two endpoints, plan and actuals, for each of 4 store groups. So 8 calls. Each call had about 54,000 rows: 10 stores, 8 departments, 672 intervals. In total about 430,000 rows. Plan rows had 2 values and actual rows 1, so 650,000 values."

**E4. Where did 672 come from?**
"96 fifteen-minute intervals a day, times 7 days. In a daylight-saving week it is 668 or 676, because one day has 23 or 25 hours."

**E5. How did you handle daylight saving?**
"I didn't make a date per row. I counted real 15-minute steps from each store's own week start. So a short or long day just has fewer or more slots. Every store was padded to 676 slots, so the index math stays one formula."

**E6. Was there personal data?**
"This view showed hours per store and department, not per person. So no employee names. **[CONFIRM]** We didn't save the data to the browser's disk."

**E7. Why Float32 and not Float64?**
"Half the memory. Labor hours per interval are small numbers, and 32-bit floats keep about 7 digits. That is plenty for display. Totals were added in 64-bit, and the grid totals stayed 64-bit."

**E8. How did you know the new numbers were correct?**
"I kept the old aggregation code in a test. Both versions ran on the same fixture data. Every total had to match within a small tolerance. QA also compared screens before and after."

### F. Reliability and edge cases

**F1. What happens if the user changes a filter while loading?**
"Week and district changes wait about 250 milliseconds first, so clicks closer than that start one load. Slower clicks each start a load, and cancel handles them. Each load has an ID. The old download is aborted, and the worker replies 'cancelled', so it's free again. Any late result is dropped because its ID is old."

**F2. What if one API call fails?**
"That group reports an error. The page shows the normal error message with retry. **[CONFIRM: whether partial results stayed on screen]**"

**F3. What if a worker hangs?**
"Each group has a timeout. After it, the pool terminates the worker, creates a new one, and retries once."

**F4. What if the browser can't create workers?**
"The same functions run on the main thread, one store at a time, with a short yield between stores. It is slower, and each response parse is still a long task. So it's a safety net, not the same result. The Angular guide also says to keep a fallback."

**F5. What if the token expires during a load?**
"The workers get a 401 and tell the page. The page runs one refresh, even if four workers failed at once. Then it sends the new token to all workers, and each failed group retries once." **[CONFIRM the auth setup and who made the HTTP call]**

**F6. Do workers leak when you leave the page?**
"No. When the dashboard is destroyed, the pool cancels everything and terminates the workers."

### G. Performance and measurement

**G1. How did you profile?**
"Chrome DevTools Performance panel, in a clean window, with the CPU slowed 4×. I recorded from opening the view until it was idle. The network part looked fine. The main thread showed long tasks in parse, date creation, grouping and change detection."

**G2. How did you measure the 3 seconds and the 150 milliseconds?**
"A `PerformanceObserver` for long tasks. I started it before I opened the route, because Chrome doesn't give late observers the old entries. For each long task, I took the part over 50 milliseconds and added them up. Same 40-store data in QA, CPU slowed 4×, median of 5 runs." **(N21)**

**G3. Why the median of 5?**
"Single runs vary. Other tabs, garbage collection, the machine warming up. The median ignores one odd run in either direction. And with a 20 times gap between before and after, run noise can't explain it."

**G4. Why slow the CPU 4×?**
"Our developer machines were faster than many users' laptops. 4× slowdown is the standard DevTools setting to see the problem the way slower machines see it. It slows the main thread only, which is exactly what this number is about."

**G5. Didn't you just move the work? Is the total time better?**
"Yes, it moved, and that's the point for responsiveness. We also removed some work: no date objects, no spread copies, no big change-detection passes. For total time, I don't use the throttled runs, because throttling doesn't slow workers. On a normal office laptop without throttling, the view was usable in about 2.8 seconds instead of about 6.5. **[CONFIRM]**" **(N23)**

**G6. What was the longest single task after the change?**
"About 80 milliseconds, mostly drawing the charts and the first grid rows. Before, it was about 1.9 seconds. **[CONFIRM]**" **(N22)**

**G7. What does 'usable' mean in the 6.5 to 2.8 seconds?**
"From opening the view until the grid showed data and the main thread stayed free of long tasks. So a click would respond right away. It is like Time to Interactive, but for one view. Measured without throttling, on a real laptop." **[CONFIRM N23]**

**G8. Did the network time change?**
"Not really. The same 8 calls ran in parallel before and after, over the same connections. The gain was all CPU work."

**G9. How would you stop the freeze from coming back?**
"Add the long-task check to the test pipeline, with a budget. If blocking time goes over it, the build warns. I didn't build that then. It's on my improvement list."

### H. Security

**H1. Isn't it risky to put the token in a worker?**
"The worker runs in our own origin, same as the page. It holds the token in memory only, not in a URL or storage. Other origins can't read messages to a same-origin dedicated worker. And if an attacker had XSS, they'd already have the token on the page. So the worker adds no new exposure. **[CONFIRM the real auth setup]**"

**H2. What if the app used cookies instead of a token?**
"Then it's simpler. A same-origin `fetch` from a worker sends the session cookie by itself. Nothing has to be passed to the worker at all."

**H3. What about Content Security Policy?**
"Creating the worker is checked by `worker-src`, and our worker file is same-origin, so `'self'` allows it. What the worker fetches is governed by the policy on the worker script's own response. That file is served with the same headers as our app, so the same policy applies. No `blob:` workers."

**H4. Could the worker call other sites?**
"Only what its own CSP allows, and CORS still applies. It only called our own API URLs, given by the page."

**H5. Did you cache data in the browser?**
"No. Data lived in memory for the page's life. Nothing went to local storage or IndexedDB."

### I. Testing

**I1. How did you test the worker code?**
"Most of the logic was in pure functions, so I tested them like any TypeScript. The worker's message handler was also a plain function. The test called it with fake fetch and fake postMessage."

**I2. What test cases mattered most?**
"Daylight-saving weeks, a group mixing time zones, missing intervals, and cancel during load. And one same-answer test: old and new code on the same data had to give the same totals."

**I3. How did you test the pool?**
"With a fake Worker class. I made results arrive out of order, made one worker hang, and made one fail. I checked that a cancel frees the worker. I checked the merge, the timeout and the retry."

**I4. How did QA test it?**
"QA ran the performance check on their machines with the same data. They also compared the screens with the old version for a few districts and weeks."

**I5. Did you write an end-to-end test?**
"We had UI tests for the dashboard already. They kept passing, because the screen looked the same. **[CONFIRM the tool]** The performance check was a separate script."

### J. Requirements and stakeholders

**J1. Who asked for this?**
"The product owner raised it, because district managers found the screen slow. **[CONFIRM]** UX owned the design. My lead gave me the task."

**J2. What were the requirements?**
"The page must stay responsive while it loads. The numbers must not change. The screen must look the same. And no API change in that release."

**J3. Who uses the dashboard?**
"District managers, who look after a group of stores. They check where labor was over or under the forecast, and where coverage was short."

**J4. Did you talk to the API team?**
"Yes. I asked if they could return rolled-up data. Their release was already planned, so we agreed to raise it as a later item. **[CONFIRM]**"

**J5. How did you agree on 'done'?**
"A measured target on the same test data: no long freeze after the data arrives, and the same numbers on screen. QA checked both."

### K. Deadlines

**K1. How long did it take?**
"About six weeks over December and January, with the holidays in between. **[CONFIRM]** Profiling was the first few days. Most of the time went to the transforms and the tests. I had review help on the pool and the error paths."

**K2. What did you cut to make the date?**
"Chart rendering in a worker, a cache for weeks already loaded, and a performance check in the pipeline. They were nice to have. The freeze fix was the must."

**K3. How did you plan it?**
"Profile first, then the worker with one group, then the pool, then cancel and fallback, then tests. Each step could ship on its own if needed."

### L. Team

**L1. Who did what?**
"I did the profiling, the worker pool, the transforms, the typed-array transfer, the cancel logic and the tests. UX owned the design. Another team owned the APIs. QA ran the performance checks. A senior engineer reviewed my design and code."

**L2. How did code review go?**
"My reviewer pushed me to test the fallback path and the stale-result path. Both made the code better. **[CONFIRM, or keep it general]**"

**L3. Was this your first frontend work?**
"Mostly backend before it, in Java. **[CONFIRM]** I knew Angular basics. I read the MDN worker docs and the Angular guide, and built a small demo first."

### M. Behavioral (design decisions, not invented incidents)

**M1. Tell me about a time you dove deep into data.**
"Before changing the dashboard, I profiled it. My first guess was the API calls. The profile showed the network was fine. The time went to parsing and math on the main thread. So I fixed that, not the calls."

**M2. Tell me about a trade-off you made.**
"Doing the math in the browser versus on the server. The server is better long-term. But the API team's release was already planned. So I did it in workers, and wrote down the server change as a follow-up."

**M3. Tell me about learning something fast.**
"I hadn't used Web Workers before. I read the MDN guide and the Angular guide. I built a tiny demo with a transfer, and checked in DevTools that the buffer really moved. Then I wrote the real code."

**M4. Tell me about something you'd change.**
"Who makes the HTTP call. In my model of it, the worker made the call. So the worker had its own copy of the auth header and the 401 handling, outside Angular's interceptors. Letting HttpClient fetch an ArrayBuffer and transfer it would have kept the interceptors. Since then, I look harder at what crosses a thread boundary, and what it costs." **[CONFIRM who made the HTTP call and whether auth was a token]** *Safe fallback: "I'd look harder at what crosses the thread boundary. For example, whether the page or the worker should make the HTTP call, because that decides where auth lives."*

**M5. How did you make sure you didn't break anything?**
"The same-answer test. The old code and the new code ran on the same data, and every total had to match. Plus QA compared screens."

**M6. Tell me about simplifying something.**
"The old code made an object and a date for every row, and copied objects in loops. The new code just counts slots and adds numbers into arrays. It's simpler and faster."

### N. Hard follow-ups on the bullet

**N1. "Web workers for concurrent API calls" is wrong. HTTP calls are already concurrent.**
"You're right, and I want to be precise. The calls were already parallel before my change. Waiting for them doesn't block the page. Parsing does. The workers fixed the CPU work after the data arrived. The worker does fetch its own data, but only so the big text never hits the main thread." **[CONFIRM who made the HTTP call]** *Safe fallback: end at "The workers fixed the CPU work after the data arrived."*

**N2. "Eliminating UI blocking." Really eliminated?**
"No. About 3 seconds became about 150 milliseconds. Drawing still uses the main thread. The measured number is the honest claim."

**N3. 95% sounds big. How do I know you didn't pick a good run?**
"Median of 5 runs, same data, same CPU setting, before and after. The gap is about 20 times, far more than run noise. And QA ran the same check on their machines."

**N4. Long tasks only count the main thread. Of course it dropped when you moved work away.**
"Yes, that is exactly what the metric is for. Responsiveness depends on the main thread. Total CPU is about the same or a bit higher. For total time, I'd only trust an unthrottled run on a real laptop, because DevTools throttling doesn't slow workers. **[CONFIRM the N23 run before quoting it]**"

**N5. Is 40 stores real?**
"40 stores was our test district, sized for a large district. I can't speak for every client's district size."

**N6. Would this matter on a fast desktop?**
"Less. Without CPU slowdown, the freeze was shorter. But many users had normal office laptops. The slowed test matched what they saw on the main thread."

**N7. Why not paging? Load one store at a time.**
"The view's point is comparing stores side by side, with district totals. The totals need all the data. Paging moves the cost, it doesn't remove it. The real fix is server rollups."

**N8. Why did the frontend get 18 MB at all?**
"Because the API returned interval data, not rollups. That's the real root cause. Workers were the fix we could ship that release. The server rollup was the follow-up."

**N9. You say 'overhauled'. Isn't that a big word for one screen?**
"It's one screen's data path. I rebuilt how it loads and computes data, from the fetch to the arrays. I didn't redesign the frontend. I'm happy to say 'rebuilt' if that's clearer."

**N10. Did it reach production?**
"It shipped with a regular frontend release. **[CONFIRM: or say it shipped after QA's checks]**"

### O. Future and improvements

**O1. What would you do next?**
"Move the rollups to the server, so the browser gets hours and days, not intervals. Add the long-task check to the pipeline. And log real user timings."

**O2. How would you measure real users, not just the lab?**
"Use a `PerformanceObserver` in production for long tasks, and for input delay with the Event Timing API. By default, Event Timing only reports events of 104 milliseconds or more. After the fix, most clicks are faster, so they'd send no entry. So I'd set a low `durationThreshold`, like 16 milliseconds, or count a missing entry as fast. Send a small sample to monitoring. Today I'd also look at Interaction to Next Paint, which Chrome later made a Core Web Vital."

**O3. Could the worker cache data?**
"Yes, a later idea. Keep the last week's buffers, so switching back is instant. We didn't need it for the freeze."

**O4. How would this design change with server-side rollups?**
"The worker would get much less data. Maybe we wouldn't need a pool, just one worker or none. That's a good result. The best optimization is less work."

**O5. Would you still fetch in the worker?**
"Probably not. I'd let HttpClient fetch an ArrayBuffer and transfer it to the worker. That keeps one auth path."

### P. Bar-raiser follow-ups (round 1)

**P1. "Your spinner is CSS. CSS transforms run on the compositor. Why did it freeze?"**
"Fair point. A spinner animated only with CSS transforms keeps turning even when the main thread is blocked. So I don't use the spinner as proof. What froze was clicks and scrolling. And the measured proof is the longest task." **[CONFIRM: only mention a frozen spinner if it was not a pure CSS transform animation]**

**P2. "Prove responsiveness with a number, not a feeling."**
"A click can't run while a long task runs. So the worst input delay is about as long as the longest task. That went from about 1.9 seconds to about 80 milliseconds. For real users, I'd add the Event Timing API to measure input delay directly." **[CONFIRM N22]** *Safe fallback: "Before, one task ran for a long time. After, every task was short."*

**P3. "JSON.parse in a worker costs the same CPU. What did you actually gain?"**
"The CPU moved to another core. Total CPU is about the same, maybe a bit more. But the main thread only receives transferred buffers, which is almost free, and then it draws. Responsiveness depends only on the main thread. That's the gain."

**P4. "Why not fetch on the page as an ArrayBuffer and transfer it to the worker?"**
"That's a valid design, and it keeps the interceptors. The main thread skips the parse, and the bytes move without a copy. We had the worker fetch, which saved a hop but duplicated auth. Today I'd probably choose the ArrayBuffer transfer." **[CONFIRM which one you built]**

**P5. "DevTools throttling doesn't slow workers. Isn't your 2.8 s number fake?"**
"A throttled 2.8 seconds would flatter the workers, yes. So I don't use throttled runs for total time. The 3 seconds to 150 milliseconds is still fair, because it's main-thread only. The 2.8 seconds is from an unthrottled run on a 4-core office laptop." **[CONFIRM]** *Safe fallback: "I only claim the main-thread number. I'd re-check total time on a real slow laptop."*

**P6. "User clicks week, week, district, week, week in 2 seconds. Walk me through every message."**
"Week and district changes are debounced by about 250 milliseconds. But five clicks in 2 seconds are about 400 milliseconds apart, so the debounce doesn't merge them. The cancel path does the work. Each click starts a load, and the request ID goes up. The pool sends 'cancel' to busy workers. Each one aborts its download and replies 'cancelled', so it's free. The old request's queued groups are dropped, and its promise is rejected as stale, which the page ignores. A worker already in the math finishes, and the page drops its stale result. The page renders once, for the last filter."

**P7. "Your worker is mid-aggregation and gets a cancel. When does it see it?"**
"Only after the math ends. The worker has its own single-threaded event loop. For 10 stores, that's tens of milliseconds at full speed. If instant cancel ever mattered, I'd terminate the worker and start a new one."

**P8. "How does the token get into the worker, and what if 4 workers get a 401 together?"**
"With a bearer token, the page sends it in an init message, and the worker keeps it in memory. On 401, the page runs one shared refresh, not four. Then it sends the new token to every worker, and each group retries once. With a session cookie, the worker's fetch sends it by itself." **[CONFIRM the auth setup]**

**P9. "Why not paginate or lazy-load stores as the user scrolls?"**
"The district totals and the side-by-side comparison need all stores. So paging just moves the cost to later. It doesn't remove it. The real fix is rollups on the server."

**P10. "The API team said no rollups. Could you ask for a smaller payload, like fewer fields?"**
"Each row was already small, about 40 to 45 bytes. It was a timestamp and one or two numbers. Gzip already cut it about 9 to 1, because the keys repeat. A column-based format or rollups would help most. That was part of the follow-up ask." **[CONFIRM the follow-up]**

**P11. "An Arizona store and a Texas store are in the same group in DST week. What breaks?"**
"Nothing, if week start and length are per store. Arizona has no daylight saving, so it has 672 slots in the Nov 7 week. Texas has 676. Every store is padded to 676 slots, so the index formula stays the same. I'd have a unit test with that mix." **[CONFIRM: say 'I had a test' only if you remember it]**

**P12. "Where does each store's week start in UTC come from? The browser doesn't know the store's rules."**
"The simplest honest design: the store list from the server sends each store's week start as a UTC instant, plus the week length. The browser's `Intl` can format a time in a zone, but it can't turn 'Sunday midnight in Chicago' into UTC by itself. That needs a small time-zone library or a server value. We never use the user's laptop time zone." **[CONFIRM the source]**

**P13. "Float32 for labor hours: show me a case where it's wrong."**
"Adding many small values in 32-bit drifts. That's why sums are done in 64-bit, and only the per-interval values are stored as 32-bit. Quarter-hour values like 0.25 or 1.75 are exact in binary anyway."

**P14. "Is the Angular CLI worker a module worker?"**
"The source uses ES imports. But in Angular 12, webpack 5 bundles it as a classic worker. The schematic doesn't add `type: 'module'`."

**P15. "Which exact line keeps zone.js from running change detection on worker messages?"**
"Adding the worker listeners inside `runOutsideAngular`. zone.js patches the Worker's listeners, and the zone is captured when you add the listener. A `.then` later in Angular's zone would still trigger change detection. So the listener setup is the line that matters."

**P16. "How many grid rows, and did the IDS datagrid really need virtualization?"**
"A row was one store, department and day. So 40 times 8 times 7, about 2,240 rows, with a column for each hour. That's tens of thousands of cells, so yes. The grid's virtualized mode still takes all the rows, but only draws the visible ones." **[CONFIRM the row unit and the option]**

**P17. "What happens on a 2-core laptop?"**
"The pool has 1 worker. The main thread still gets only short tasks, so blocking still drops. The OS shares the two cores. But total time doesn't improve much."

**P18. "Did workers get extra HTTP connections?"**
"No. Workers share the page's connections to the same server. So network time didn't change. Same connections, same calls."

**P19. "Memory: 4 workers each holding a parsed response. Did you check the heap?"**
"I don't have a number to give you. I'd check it in the DevTools Memory panel, one worker target at a time. `performance.measureUserAgentSpecificMemory` needs cross-origin isolation, so it likely wasn't an option for us."

**P20. "Why not structured-clone plain objects and use OnPush? Was transfer really needed?"**
"Cloning about 650,000 values as objects costs main-thread time to rebuild them. That would bring a long task back. The typed arrays are about 2.6 megabytes, in four buffers of about 650 kilobytes. The transfer just hands them over."

**P21. "Your kill switch: who could flip it, and was it ever used?"**
"I'm not sure of those details now, so I won't claim it. The design idea was a settings flag to go back to the old path, in case of a client problem." **[CONFIRM, or drop the flag from the story]**

**P22. "Who decided the 40-store test district, and how does it compare to a real big district?"**
"QA and the product owner sized the test data for a large district. I don't want to claim real production district sizes." **[CONFIRM who sized it]**

**P23. "What did your senior reviewer change in your design?"**
"They pushed me to test the fallback and the stale-result path. That made those paths solid." **[CONFIRM]** *Safe fallback: "Review made the error and cancel paths stronger."*

**P24. "Your volume API takes 1.5 million rows a week. Your dashboard shows 650,000 numbers for 40 stores. How do they relate?"**
"They're different stages of the same flow. 1.5 million is the raw input: 1,100 stores, 2 volume drivers, 672 intervals. The forecast turns that into labor per department. The 650,000 is the output for one district: 40 stores, 8 departments, 672 intervals, 3 series."

**P25. "Your fall-back day has 100 intervals. Your dashboard math uses 672 a week. What happens in the week of November 7?"**
"That week has 676 intervals for most stores: 6 days of 96, plus one day of 100. The worker uses each store's own week length, so the buffers fit. Arizona stores stay at 672. It's the same daylight-saving lesson as my LFSO fix."

### R. Fresh-interviewer follow-ups (round 2)

**R1. "150 ms of blocking with an 80 ms longest task means at least five long tasks after the fix. What were they?"**
"Right. Each task adds at most 30 milliseconds over the 50 limit, so 150 needs at least five. In my model, they're the result merges, the chart draw, the first grid paint and one change-detection pass. That split is a model, not something I logged." **[CONFIRM N21 and N22]** *Safe fallback: "After the fix, a few short tasks were left. Mostly drawing. None was long."*

**R2. "N23 saved 3.7 seconds, but the network didn't change. Where did the time go on that laptop?"**
"It was CPU time. An office laptop without throttling is roughly as slow as a fast dev machine at 4 times slowdown. So the old main-thread work was several seconds there too. After the fix, that work ran in 3 workers, at the same time as the downloads. That's a model of the run, not a measured breakdown." **[CONFIRM N23]** *Safe fallback: "I only claim the main-thread number. I'd re-measure total time before quoting it."*

**R3. "Nov 7: how does your grid show a 25-hour day for a Dallas store next to a Phoenix store?"**
"The grid needs room for 25 hours. A Dallas row fills an extra '1 a.m. (2nd)' column that day. A Phoenix row leaves it blank, because Arizona doesn't change clocks. The day total is the sum of the row's real hours. I'd test both rows in the same fixture." **[CONFIRM how the real grid showed it]**

**R4. "Your buffers are padded. What stops padding from reaching a district total?"**
"Two things. Every loop stops at that store's own week length, not at the padded length. And the padding is zero, not NaN, so even a bug that reads too far adds nothing. I'd keep a unit test that sums a spring-week store and checks the total is finite and right."

**R5. "Two filter changes 400 ms apart. Does your 250 ms debounce help?"**
"No. 400 is more than 250, so both clicks start a load. The cancel path handles it. The first load's busy workers get 'cancel', abort the download and reply 'cancelled'. Its queued groups are dropped, and its promise is rejected as stale, which the page ignores. Only the second load's result is drawn."

**R6. "How did you test that the transfer really happened?"**
"After `postMessage` with a transfer list, the sender's buffer has length zero. So a test in a real browser checks `byteLength` is zero after the send. In DevTools, I'd also check there's no big copy task on the main thread when the result lands."

**R7. "Why Float32 if a value like 1.37 isn't exact in binary?"**
"Float32 keeps about 7 digits. The screen shows 2 decimals. So the error is far below what anyone sees. Sums run in 64-bit, so error doesn't build up. And the same-answer test compares with a tolerance, not exact equality."

**R8. "How do you turn 'Sunday 00:00 in America/Chicago' into UTC in a 2021 browser?"**
"Best is to have the server send it as a UTC instant. In the browser, `Intl` can format a time in a zone, but it can't go the other way by itself. So you'd use a small library like Luxon or moment-timezone, or a `formatToParts` loop. Never `new Date` on a local string, because that uses the laptop's zone." **[CONFIRM which one you used]**

**R9. "What if one store group is much bigger than the others?"**
"Then that group finishes last, and it sets the total time. The fix is to size groups by row count, not store count. Or use more, smaller groups with the same pool, so a free worker picks up the next one."

**R10. "How close is 'within tolerance' in your same-answer test?"**
"In the model, a relative error under one in a hundred thousand on totals. Displayed values must match at 2 decimals. Exact equality fails, because Float32 and a different adding order round a little differently." **[CONFIRM the real tolerance]** *Safe fallback: "Totals had to match within a small tolerance, at the precision shown on screen."*

**R11. "Your workers hold a token. What happens on `terminate()` and recreate?"**
"The token goes away with the old worker. A new worker gets an 'init' message with the current token before it gets any work. So it never runs with no token or an old one." **[CONFIRM the token path; with a session cookie, there is nothing to pass]**

**R12. "Is the dashboard's 'forecast' series your LFSO staff requirement? Does it show fractions?" (cross: bullet 2 → 4)**
"Yes, in the model it's the per-department, per-interval requirement from LFSO. The dashboard adds unrounded hours and shows the gap against the schedule. How it rounded for display, I'd need to confirm." **[CONFIRM the series source and the rounding; skip the rounding part if that wasn't one of your LFSO defects]**

**R13. "You fixed a 96-blocks-a-day bug in LFSO. Did the old dashboard have the same bug?" (cross: bullet 2 → 4)**
"I won't claim it did. I made sure the new worker code didn't. Each store gets its own week start and week length: 668, 672 or 676 blocks, padded to 676. And I'd test an Arizona store and a Texas store in the Nov 7 week. It's the same lesson as LFSO."

**R14. "You built a backend service in bullet 3. Why not add a rollup endpoint instead of Web Workers?" (cross: bullet 3 ↔ 4)**
"The dashboard API belonged to another team, and their release was already planned. My service was for integration, not reporting. So workers were the fix in my scope. I wrote up the server rollup as a follow-up, because moving work isn't the same as removing it."

---

## 5. Technical notes, decisions and trade-offs

### Components

| Component | Job |
|---|---|
| `labor-aggregate.ts` *(made up)* | Pure TypeScript: parse rows, slot index, sums, rollups, variance, coverage gaps. Per-store week start and length; padded stride of 676. No DOM, no Angular. |
| `labor.worker.ts` *(made up)* | Message protocol (`init`, `token`, `load`, `cancel` in; `result`, `error`, `cancelled` out); fetch with absolute URLs, Bearer token and `AbortController`; calls `labor-aggregate`; posts results with a transfer list |
| `LaborWorkerPool` *(made up)* | Angular service: creates `min(cores − 1, 4)` workers and their listeners outside the zone; queue of store groups; request IDs; frees a worker on any reply; timeouts, restart, retry once; single-flight token refresh; merge; fallback |
| Dashboard components | OnPush; 250 ms debounce on week and district; charts take hourly rollups; grid of ~2,240 rows with virtual scrolling |
| Fallback path | `HttpClient` + the same functions, one store per chunk, `setTimeout(0)` between chunks |
| Perf check script | `PerformanceObserver` for `longtask`, started before the route; sums the part over 50 ms; 5 runs, median; throttled only for main-thread numbers |

### Decisions and trade-offs

| Decision | Options | Chosen | Why | Cost |
|---|---|---|---|---|
| Where the CPU work runs | Main thread, chunked main thread, Web Workers, server | Web Workers (chunked main thread as fallback) | Removes long tasks and uses other cores; no API change needed | Two code paths; harder debugging |
| Long-term home of the math | Browser, server | Browser now, server as a follow-up | The API team's release was already planned; the browser could re-filter without a refetch | 18 MB still travels; noted as a known gap |
| Who fetches | (1) Page fetches JSON and posts objects; (2) worker fetches; (3) HttpClient fetches `responseType: 'arraybuffer'` and transfers the bytes | (2) Worker fetches **[CONFIRM]** | The 18 MB text never lands on the main thread; one hop fewer; download events off the main thread; no change-detection pass per response (with option 3, each of the 8 HttpClient responses finishes inside Angular's zone unless wrapped outside it) | Angular interceptors don't run; auth and error handling duplicated. Option 3 avoids that at near-zero main-thread cost, and is what I'd pick today |
| Auth in the worker | Session cookie, bearer token by message | Depends on the app **[CONFIRM]** | Cookie: sent by the same-origin fetch, nothing to pass. Token: memory only, same exposure as the page | Token path needs a single-flight refresh fan-out |
| Workers | One, a pool | Pool of `min(cores − 1, 4)` | Groups run in parallel; leaves a core for the page; 4 groups in the big test district | Start-up time and memory per worker |
| Split | By store group, by series, by day | 4 groups of 10 stores | Each call already returned a store group; stores are independent; totals are sums | Uneven groups finish at different times |
| Message format | Plain objects (structured clone), JSON string, typed arrays + transfer | Typed arrays + transfer | Zero-copy move; no per-row objects; small memory | Index math for the layout; buffer is empty on the sender after transfer |
| Shared memory | `SharedArrayBuffer`, transfer | Transfer | Shared memory needs cross-origin isolation (COOP and COEP headers), risky for embedded parts | One move per result instead of sharing |
| Dates | `new Date()` per row, a date library, index from `Date.UTC` | Index from `Date.UTC` and each store's week start | No object per row; DST-correct because it counts real 15-minute steps | Hand-written parser for one known format; must be tested |
| Week length | One per group, one per store | Per store, padded stride of 676 | A group can mix time zones (Arizona has no DST) | ~0.6% padding |
| Precision | Float64, Float32 | Float32 for series, Float64 for sums and totals | Half the memory; display needs ~3 digits | Tiny rounding; same-answer test uses a tolerance |
| Change detection | Default, OnPush + listeners outside the zone | OnPush, worker listeners registered outside the zone, one `zone.run` | Avoids many full checks over big inputs | Must keep inputs immutable |
| Grid | Render all rows, virtual scrolling | Virtual scrolling for ~2,240 rows **[CONFIRM]** | Only visible rows in the DOM | Row heights must be fixed |
| Charts | Main thread, OffscreenCanvas in a worker | Main thread with hourly rollups | The charts were SVG/DOM, not canvas **[CONFIRM]**, so OffscreenCanvas didn't apply; it would need a new chart library; ~150 ms left didn't justify it | Some main-thread time stays |
| Worker type | Dedicated, shared | Dedicated | Nothing to share across tabs; simpler to reason about | — |
| Stale work | Ignore, request IDs, request IDs + abort + ack, terminate | Debounce + request IDs + `AbortController` + `cancelled` ack; terminate only for hung workers | Old results never overwrite new; the worker is freed at once; no wasted downloads | CPU stage can't be interrupted; its result is dropped |
| Fallback | None, chunked main thread | Chunked main thread with the same functions | The Angular guide recommends a fallback; CSP or odd environments | Slower; each parse is still a long task |
| Browsers | Include IE11, Chrome and Edge only | Chrome and Edge **[CONFIRM]** | Product support list; Angular 12 deprecated IE11 and Angular 13 (Nov 2021) removed it; IE11 also lacks `fetch` and `AbortController` without polyfills | — |
| Faster math | WebAssembly, TypeScript | TypeScript | Cost was parsing and objects, not arithmetic; team skills | — |

### Known gaps (good "what would you improve" answers)

1. The browser still downloads ~18 MB for a big district. Server-side rollups are the real fix.
2. No performance budget in the pipeline, so the freeze could come back without anyone noticing.
3. No real-user timing (long tasks, Event Timing), only lab runs.
4. Auth and error handling exist twice: in Angular interceptors and in the worker. The ArrayBuffer-transfer design would remove that.
5. The fallback path is slower and only covered by unit tests.
6. No cache when the user switches back to a week already loaded.
7. No heap measurement per worker.

---

## 6. Metrics with justification

All numbers are from the overview's numbers model (N0, N20–N24). **[CONFIRM each]**

| Metric | Value | How it was measured | How to say it | Confidence |
|---|---|---|---|---|
| Client size (N0) | ~1,100 stores, ~8 departments a store, ~2 volume drivers a store, 15-minute intervals (96 a day) | Client setup | Don't say the store count (overview 0.7) | Model |
| Data in the district view (N20) | 40 stores × 8 departments × 672 intervals = ~215K slots; × 3 series = ~645K values (~650K); 8 API calls; ~18 MB JSON (~2 MB gzipped) | Arithmetic and the DevTools Network panel | "about 650,000 numbers" | Derived |
| Main-thread blocking after data arrives (N21) | ~3,000 ms → ~150 ms (−95%) | `PerformanceObserver` for `longtask` (started before the route) + DevTools Performance; sum of the part over 50 ms; same 40-store QA data; CPU 4× slower; median of 5 runs. Main thread only; throttling doesn't slow workers, which doesn't matter for this number. | "from about 3 seconds to about 150 milliseconds" | Model |
| Longest single task (N22) | ~1,900 ms → ~80 ms | Same | Only if asked, after confirming. Its meaning: the cap on the worst input delay. SAFE words: "Before, one task ran for a long time. After, every task was short." | Model |
| Open view → responds to clicks (N23) | ~6.5 s → ~2.8 s | **No throttling**, mid-range 4-core office laptop (pool of 3), same 40-store data, median of 5 runs, so the workers ran at real speed; from route start until the grid showed data and no long tasks followed | Only if asked, after confirming | Model |
| Pool size (N24) | `min(cores − 1, 4)` | Code | "cores minus one, at most four" | Model |
| Calls and rows (background) | 2 endpoints × 4 groups = 8 calls; ~54K rows and ~2.25 MB per call; ~430K rows in total; ~42 bytes per row | Arithmetic below | Only if asked | Derived |
| Result size (background) | ~2.6 MB of Float32 interval buffers for the district (padded); ~649 KB per 10-store group | Arithmetic below | Only if asked | Derived |
| Grid rows (background) | ~2,240 (store × department × day) | Arithmetic below **[CONFIRM the row unit]** | Only if asked | Derived |
| Blocking split (background) | ~880 + ~1,850 + ~270 = ~3,000 ms | Model of the before profile (section 3.2) | Don't say it | Model |

### Arithmetic checks

- 7 days × 96 intervals = 672 intervals a week.
- 40 × 8 = 320 store-departments; 320 × 672 = 215,040 slots (~215K).
- 215,040 × 3 series = 645,120 values (~650K).
- Rows per call: 10 stores × 8 × 672 = 53,760 (~54K). 8 calls × 53,760 = 430,080 rows (~430K). So ~430K `new Date()` calls before the fix.
- Values from rows: plan 215,040 rows × 2 + actuals 215,040 rows × 1 = 645,120. Same as N20.
- 18 MB ÷ 8 = 2.25 MB per call. 18,000,000 ÷ 430,080 ≈ 41.9 bytes per row (~42). Model row shapes: plan row 46 bytes, actual row 38 bytes (with commas); (46 + 38) ÷ 2 = 42; 430,080 × 42 = 18,063,360 bytes (~18 MB). 18 MB → ~2 MB gzipped is about 9:1, normal for repetitive JSON.
- (3,000 − 150) ÷ 3,000 = 0.95, so −95%. 3,000 ÷ 150 = 20× gap.
- After the fix: longest task ~80 ms adds at most 80 − 50 = 30 ms of blocking; 150 ÷ 30 = 5, so at least five long tasks (question R1).
- Debounce: 5 clicks in 2 s ≈ 400 ms apart > 250 ms, so the debounce does not merge them (question R5).
- N23: 6.5 − 2.8 = 3.7 s saved (question R2).
- Pool: 8 threads → min(7, 4) = 4. 4 threads → min(3, 4) = 3. 2 threads → min(1, 4) = 1.
- Padded buffer per 10-store group: 10 × 8 × 3 × 676 = 162,240 floats × 4 bytes = 648,960 bytes. × 4 groups = 2,595,840 bytes (~2.6 MB). Padding: 676 ÷ 672 − 1 ≈ 0.6%.
- Hourly rollups for the chart: 168 hours a normal week (167 spring, 169 fall). District level: 40 × 8 × 168 × 3 = 161,280 hourly values.
- DST weeks: spring 6 × 96 + 92 = 668; fall 6 × 96 + 100 = 676. Week of Nov 7, 2021: 676 for DST stores, 672 for Arizona.
- Grid rows: 40 × 8 × 7 = 2,240. Cells: 2,240 × 27 (25 hour columns for DST days + total + label) = 60,480 (~60,000).
- Blocking model: 8 tasks × (160 − 50) = 880; 1,900 − 50 = 1,850; + ~270 = ~3,000.
- N24 vs N23: the N23 laptop has 4 cores, so the pool had 3 workers and the fourth group waited.

### Do not claim

- "Workers made the API calls concurrent" or "faster". The calls were already parallel, over the same connections. Workers fixed CPU work.
- "A fetch never blocks." Say "waiting for an HTTP call doesn't block". And our old code used HttpClient (XHR), not `fetch`.
- "Eliminated UI blocking" or "zero blocking". About 150 ms remains.
- "95% faster page". It is 95% less main-thread blocking. The load time is a different number (N23).
- Any total-time number from a throttled run. DevTools throttling doesn't slow workers.
- The 6.5 s → 2.8 s number, unless you confirm the unthrottled laptop run.
- "The spinner froze" as proof. A pure CSS transform spinner keeps turning anyway.
- "Chrome showed Page Unresponsive." The hang dialog needs a much longer freeze than ~2 s.
- Production user numbers. All numbers are from lab runs on QA test data.
- "40-store districts in production" or the client's store count.
- Memory savings in MB. Not measured.
- Who made the HTTP call (worker or page), or "I wrote auth twice", unless you remember it.
- "I designed the dashboard". UX owned the design. You rebuilt the data path.
- Core Web Vitals or INP results. INP did not exist as a metric when this work was done.

---

## 7. Review log

| Round | Critic | Found | Fixed |
|---|---|---|---|
| 1 | Bar raiser + fact-checker | Row math vs 2-endpoint split (27K vs 54K rows); DevTools throttling caveat left open; spinner proof breakable; cancel never acked; one week length per group; ArrayBuffer-transfer option missing; "Page Unresponsive" impossible at ~2 s; OffscreenCanvas/SharedWorker reasons wrong; `new Worker` parentheses; 18 minor items; 23 new questions | 54K rows/call, ~430K rows, ~42 B/row; "throttling does not slow workers", N23 now unthrottled; spinner dropped, longest-task-caps-input-delay answer added; `cancelled` ack, debounce, terminate option; per-store week start/length, 676 stride; option 3 added (B3, table); dialog removed; SVG/DOM and "nothing to share" reasons; D1 fixed + webpack 5 classic-worker note; minors applied; group P answers all 23 |
| 1 | Cross-file auditor | "A fetch never blocks" absolute; plain-English rewrites #7, #8, #16, #17, #19; "transferables" unexplained; long task "50 ms or more"; number questions 9 and 10 | Reworded to "waiting for an HTTP call doesn't block"; rewrites applied; "handed over without copying" added; definition aligned; P24 and P25 added |
| 2 | Fresh interviewer + verifier | Who-fetched and auth answers disagreed (SAFE STAR stated worker-fetch; M4 "wrote auth twice" untagged; SAFE auth "I'd need to check"); 42 B/row example didn't average 42; debounce vs 400 ms clicks; cancel left queued groups and the old promise; NaN padding; 23/25-hour grid and mixed-zone district chart; `Intl` can't map local week start to UTC; fact 8 and P11 stated model facts; Event Timing 104 ms default; option-3 zone cost; 11 new questions | SAFE uses overview 0.4 "got its data"; M4, B2, N1, §2 tagged [CONFIRM] with fallbacks; SAFE auth is a design answer; row shapes 46 + 38 = 42 B avg (UTC timestamps); cancel path named for 400 ms clicks, first open skips debounce; queued-group drop + stale reject; pad with 0 and loop to `intervalsInWeek`; 25-column grid + store-local-hour chart [CONFIRM]; server `weekStartUtc` or a time-zone library; tags added; `durationThreshold` (16 ms) in fact 7 and O2; zone cost in B3 and table; group R |
| 2 | Cross-file auditor | SAFE leaks: N22-in-disguise "well over a second", "fetched that data itself", "kept a chunked version", Angular unconfirmed, header wording; sentence #9 (auth jargon); cross questions 5, 6, 7 | SAFE lines rewritten as asked; §8 item 1 "Was it Angular at all?"; header "until you confirm them"; auth answer simplified; R12–R14 added |
| 3 | Final verifier | SAFE question heading quoted "eliminating"; fact 8 grammar; D4, F5, G7 stated worker-fetch / N23 without tags; P10 bytes vs 3.2; P16 wording; per-store vs district chart points | Heading reworded; fact 8 fixed; [CONFIRM] tags added; P10 "about 40 to 45 bytes"; P16 "a column for each hour"; 3.8 Charts clarified (district line stays 168) |

---

## 8. Things only you can answer [CONFIRM]

1. Was it Angular at all? Then the Angular version (12 or 13) and TypeScript version.
2. Did the UI use the Infor Design System (IDS Enterprise and the enterprise-ng Angular wrappers)? Which grid, and did it use the `virtualized` option?
3. What a grid row was (store × department × day, ~2,240 rows, is the model).
4. Were the charts SVG/DOM (IDS charts) or canvas?
5. The dashboard's real name, and who the users were (district managers?).
6. How many API calls, what they returned (plan + actuals?), the row shape and the real timestamp format.
7. Who fetched: the worker, or HttpClient with `responseType: 'arraybuffer'` and a transfer? The model says the worker. If you built the ArrayBuffer transfer instead, change the model text in §1, §2 Action, 3.1, 3.4, B2, B3, M4, N1, P4 and the "Who fetches" table row. The SAFE MODE wording ("got its data") works for both.
8. How auth worked: an HttpOnly session cookie or a bearer token? How 401s and token refresh were handled. (With a cookie, nothing was duplicated except the 401 and error handling. Then M4 changes too.)
9. Where each store's time zone and week start came from (the store list with a UTC `weekStartUtc`? a time-zone library?). How the grid showed a 23- or 25-hour day, and how the district chart lined up stores in different zones.
10. Did the spinner freeze? Only mention it if it was not a pure CSS transform animation. Otherwise drop it.
11. Real measured numbers: blocking time, longest task. Was the time-to-usable (N23) run really unthrottled on a 4-core office laptop?
12. Pool size rule and the store-group size you used.
13. Did partial results stay on screen when one group failed?
14. Was there a settings flag to switch back to the main-thread path? Who could flip it? If you don't know, drop it.
15. Who added the accessibility parts (`aria-busy`, live region)?
16. Supported browsers (Chrome and Edge only?), and the product's CSP.
17. Did the view show any employee-level data?
18. Test tools (Karma and Jasmine? which UI test tool?), and the tolerance in the same-answer test.
19. Who raised the problem (product owner? support?), who sized the 40-store test district, and whether the API team agreed to a server rollup later.
20. How long it took (about six weeks over December and January?), and whether it shipped to production.
21. Was this your first frontend task? (question L3)
22. What your reviewer pushed on (question L2 / P23).

---

## 9. Sources

- MDN, Using Web Workers (separate global scope, no DOM access, messages are copied, `fetch` and XHR in workers, `new URL(..., import.meta.url)` with bundlers): [developer.mozilla.org](https://developer.mozilla.org/en-US/docs/Web/API/Web_Workers_API/Using_web_workers)
- MDN, Transferable objects (zero-copy move of an `ArrayBuffer`, sender becomes length 0, typed arrays transfer their `.buffer`): [developer.mozilla.org](https://developer.mozilla.org/en-US/docs/Web/API/Web_Workers_API/Transferable_objects)
- MDN, The structured clone algorithm (deep copy for `postMessage`; functions and DOM nodes fail; prototypes not kept): [developer.mozilla.org](https://developer.mozilla.org/en-US/docs/Web/API/Web_Workers_API/Structured_clone_algorithm)
- MDN, PerformanceLongTaskTiming (long task is 50 ms or more; `PerformanceObserver` with type `longtask`): [developer.mozilla.org](https://developer.mozilla.org/en-US/docs/Web/API/PerformanceLongTaskTiming)
- MDN, PerformanceEventTiming (Event Timing API for input delay): [developer.mozilla.org](https://developer.mozilla.org/en-US/docs/Web/API/PerformanceEventTiming)
- web.dev, Total Blocking Time (blocking time is the part over 50 ms; sum of long tasks; lab metric): [web.dev](https://web.dev/articles/tbt)
- Chrome DevTools, Analyze runtime performance (Performance panel, 4× CPU slowdown setting): [developer.chrome.com](https://developer.chrome.com/docs/devtools/performance)
- Chromium issue: CPU throttling is not applied to worker threads: [issues.chromium.org](https://issues.chromium.org/issues/383348380)
- Chromium issue: the hang dialog's input-acknowledgement timeout: [issues.chromium.org](https://issues.chromium.org/issues/41412487)
- Angular, Web workers guide (`ng generate web-worker`, scaffold code, keep a fallback where workers are not supported): [angular.dev](https://angular.dev/ecosystem/web-workers) (same content as the older angular.io/guide/web-worker page)
- Angular blog, Angular v13 is now available (IE11 support removed; it was deprecated in v12): [blog.angular.io](https://blog.angular.io/angular-v13-is-now-available-cce66f7bc296)
- MDN, `navigator.hardwareConcurrency` (logical processors; browsers may report fewer; worker pool example): [developer.mozilla.org](https://developer.mozilla.org/en-US/docs/Web/API/Navigator/hardwareConcurrency)
- MDN, `SharedArrayBuffer` (needs a secure context and cross-origin isolation): [developer.mozilla.org](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/SharedArrayBuffer)
- MDN, CSP `worker-src` (which sources may create workers): [developer.mozilla.org](https://developer.mozilla.org/en-US/docs/Web/HTTP/Headers/Content-Security-Policy/worker-src)
- Infor Design System Angular wrappers (enterprise-ng): [github.com/infor-design/enterprise-ng](https://github.com/infor-design/enterprise-ng); IDS data grid: [design.infor.com](https://design.infor.com/web-components/data-grid/); IDS virtual scroll component: [design.infor.com](https://design.infor.com/web-components/virtual-scroll/)
- Microsoft, Internet Explorer 11 desktop app end of support on June 15, 2022 for certain Windows 10 versions: [learn.microsoft.com](https://learn.microsoft.com/en-us/lifecycle/announcements/internet-explorer-11-end-of-support)

Content from these sources was rephrased for compliance with licensing restrictions.
