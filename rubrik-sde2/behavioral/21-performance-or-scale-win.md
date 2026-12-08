# 21. A performance or scale win

Index: [00-index](00-index.md) · Related: [04-walk-me-through-your-project](04-walk-me-through-your-project.md), [22-your-multithreading-experience](22-your-multithreading-experience.md)

## 1. The question

- "Tell me about a time you improved performance."
- "Tell me about a time you made something scale."
- Rubrik doc: "Scalability and performance considerations in past work."

## 2. What the interviewer listens for

- You measure first.
- You find the real bottleneck, not the assumed one.
- You say how you measured, with a method and a fair comparison.
- You say the limits honestly: what did not improve.
- You can name the next step.

## 3. Best story and source

**A dashboard that froze for about 3 seconds (Infor).** I moved parsing and math into a pool of Web Workers.
Source: `/Users/nvchinta/.kiro/crew/workspace/interview-prep/infor/04-web-workers-dashboard.md` (Safe STAR and safe answers) and `/Users/nvchinta/.kiro/crew/workspace/interview-prep/infor/00-overview.md` section 0.3. I use only those safe numbers.

## 4. STAR-style answer (about 2 minutes)

**Situation.** "At Infor, one screen was a district labor dashboard. A district manager compares forecast, scheduled and actual labor for many stores. That is about 650,000 numbers. After the data arrived, the page froze for a few seconds. Clicks did nothing."

**Task.** "Keep the page responsive while it loads. The API belonged to another team, and UX owned the design. My part was profiling, the worker code, the data transforms and tests. A senior engineer reviewed my design and code."

**Action.** "I measured first. I used the Chrome DevTools Performance panel with the CPU slowed 4 times, like a slower office laptop.

The API calls were not the problem. They already ran in parallel, and waiting on the network does not block the page. The cost was what we did with the data: parse a big JSON response, make a date object per row, group and sum in loops. All of that ran on the main thread, which also handles clicks and drawing.

So I moved that work into a small pool of Web Workers, about one per spare CPU core. Each worker took a group of stores, parsed its data and did the math. It sent back plain number arrays, handed over without copying. The main thread only drew the page.

I handled edge cases. If the user changed a filter, I cancelled old work and dropped old results. A failed worker could restart."

**Result.** "Main-thread blocking after the data arrived fell from about 3 seconds to about 150 milliseconds. I used DevTools and the Long Tasks API on the same 40-store test data, with the CPU slowed 4 times, and took the middle of 5 runs. Users could scroll and click while the data loaded."

**Lessons learned.** "Profile before you fix. I almost tuned the API calls, and the profile showed the cost was CPU work. Workers help with CPU work, not with waiting on a network. And keep heavy logic in plain functions, so it is easy to test."

## 5. 30-second version

"A district dashboard froze for about 3 seconds. I profiled it and found that parsing and math, not the network, were the cost. I moved them into a pool of Web Workers. Main-thread blocking fell from about 3 seconds to about 150 ms, measured with DevTools on the same data, CPU slowed 4 times, median of 5 runs."

## 6. Follow-ups

**"Did blocking go to zero?"**
"No. Drawing the page still takes some main-thread time. About 150 ms is the honest number. Saying 'eliminated' would be too strong."

**"Don't HTTP calls already run in parallel?"**
"Yes. Waiting on HTTP does not block the page. Parsing the response does. Workers fixed the parsing and the math."

**"Why not chunk the work on the main thread?"**
"That keeps the work on the same thread, so the page still stutters, and it adds scheduling code. Workers move the work off the main thread. See [22-your-multithreading-experience](22-your-multithreading-experience.md) for what I did and did not build."

**"What would you do next?"**
"Move the summing to the server, so less data travels. That API belonged to another team, so I wrote it up as a follow-up."

**"How did you pick the pool size?"**
"About one worker per spare core. [CONFIRM: your real rule.]"

## 7. Backup story

**Log queries (SuperPe).** I changed the S3 layout to partitions by service, date and hour, and Athena scanned much less. [CONFIRM: practice value, P99 from about 180 seconds to about 24.] See [09-tight-deadline](09-tight-deadline.md). Or: **PDF generation about 40% faster** (the PDF number; the P99 figures 8.0 to 4.8 seconds are [CONFIRM: practice values]), see [12-a-mistake-or-failure](12-a-mistake-or-failure.md).

## 8. [CONFIRM] in this file

1. Whether the UI was Angular (the prep file asks). Say "our web UI" if unsure.
2. Who made the HTTP call, the worker or the main thread. Say "each worker got its data".
3. Do not say "eliminated blocking". Say "from about 3 seconds to about 150 ms".
4. Pool-size rule.
