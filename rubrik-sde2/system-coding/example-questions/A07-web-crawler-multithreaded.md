# A07: Web crawler, single-threaded, then multithreaded

Family: pools and graph walk. Source: pack System Coding bank, row A7. Difficulty in the pack: **Medium**. Tier: **1** (item 6).

Back to the [questions index](00-index.md). Related: [A05 queue and thread pool](A05-bounded-queue-and-thread-pool.md), [A08 submit work, block until complete](A08-submit-work-block-until-complete.md), [A01 dependency job scheduler](A01-dependency-job-scheduler.md), [lesson: graphs, BFS and DFS](../../algorithm-coding/lessons/17-graphs-bfs-dfs.md), [lesson: thread pools and shutdown](../lessons/2-concurrency/12-thread-pools-and-shutdown.md).

Source: the pack names "Web Crawler Multithreaded, LC 1242 (single-threaded LC 1236 in screening)" in bank A7 and as Tier 1 item 6. The two numbers are settled: they come from your pack (bank A7), and the handoff lists 1242 too. The exact problem wording is not settled: I did not open leetcode.com, so the wording is `[GUESS]`. The rules below are the pack's and the usual statement of these problems. `[GUESS: check the exact LeetCode wording before the interview]` The handoff (Q17) adds: avoid duplicates, stay in one host, stop when no work remains, and count work in flight.

## 1. The prompt

Screening (LC 1236): "Given a start URL and an `HtmlParser` with `getUrls(url)`, return all URLs under the same hostname as the start URL, reached by following links."

Main round (LC 1242): "Same task, but use many threads."

Hostname rule: `http://news.site.com/a` and `http://news.site.com/b` share a hostname. `http://other.com/x` does not. Ports and `www.` are part of the name. Paths do not matter.

## 2. What the interviewer tests

| They watch for | Why |
|---|---|
| Visited set, checked and added in one step | Else two threads crawl the same page. |
| Same-hostname filter | The easy rule that people forget. |
| Stop when work runs out | The hard part: queue empty does not mean done. Other threads may still add links. |
| Fetch outside the lock | Network time must not block other threads. |
| In-flight counter | It is how you know "no more work is coming". |
| No leaked threads, exceptions handled | Clean exit. |

## 3. Clarifying questions (with defaults)

| Question | Default |
|---|---|
| Is a "hostname" with a different port the same? | No. Compare the text between `//` and the next `/`. |
| Do URLs end with `#fragment`? | Assume the parser already gives clean URLs. |
| Can the graph have cycles? | Yes. The visited set handles it. |
| How many threads? | A small fixed number, for example 4 to 8. |
| What if `getUrls` raises? | Stop the crawl and raise that error. (Other choice: skip the page. Ask.) |
| Return order? | Any order. I sort it in tests. |
| A link with no host, such as `mailto:x`? | Skip it. Its hostname is empty. |
| May I use a thread pool class? | Ask. I use plain threads. |

## 4. Assumptions

- `getUrls(url)` is slow (network) and thread-safe. It may raise.
- The web graph is finite.
- The GIL does not make `if url not in seen: seen.add(url)` atomic across threads. Two threads can both pass the `if`.

## 5. The API

```text
crawl_single(start_url, web) -> sorted list of URLs        # LC 1236 shape
Crawler(web, workers=4, max_depth=None, min_delay=0.0, disallowed=None).crawl(start_url)
    LC 1242 shape + follow-ups
PoolCrawler(web, workers=4).crawl(start_url)
    the same answer with a shared job queue and a pending counter
web.get_urls(url) -> list of URLs                          # the HtmlParser
```

## 6. The single-threaded version

### Brute force

DFS or BFS with a `visited` set. For each page, call `get_urls`, and for each link with the same hostname that is not visited, add it and go on. The set is the whole trick: without it, a cycle runs forever.

### Better

BFS with a `deque`. It does not blow the recursion stack on long chains. It also maps well to the multithreaded version, since "the queue of work" becomes shared. The screening answer is below, inside the same script as the multithreaded one.

## 7. Thought process: make it multithreaded

1. What is shared? The `queue` of work, the `seen` set, and a count of pages being fetched (`in_flight`). One lock guards all three.
2. What must be atomic? "If not seen, add to seen and to the queue." Do it under the lock.
3. What do workers do while the queue is empty? Do not quit yet. Another worker may be fetching a page that will add links. So: wait while `queue is empty and in_flight > 0`.
4. When is it done? `queue is empty and in_flight == 0`. Then every worker returns.
5. Fetching happens outside the lock. Only the bookkeeping is inside.
6. A `Condition` on the same lock. When a worker adds links or finishes, `notify_all`. Sleepers re-check in a `while`.
7. Order inside the worker: pop the URL and add 1 to `in_flight` **in the same locked step**. If you pop first and add later, another worker can see "empty and zero in flight" and quit too early. That is the classic bug.
8. Error: store the first exception (keep it, do not overwrite), wake all, stop.
9. A link that is not a normal URL (`mailto:x`) has no `//`. `hostname` returns `""` for it and the link is skipped. Without that guard, the crash happens inside the locked bookkeeping. The worker dies with `in_flight` still counted, and every other worker waits forever. The bookkeeping is also in `try/finally`, so the count always drops and everyone always wakes.

## 8. The thread-safe code

Contains the screening version (`crawl_single`) and the multithreaded `Crawler`, with the depth limit, politeness and robots-style rules as options.

```python
import threading
import time
from collections import deque


# Fake web: a dict of url -> list of links. get_urls(url) is the "HtmlParser".
class FakeWeb:
    def __init__(self, graph, delay=0.0):
        self.graph = graph
        self.delay = delay
        self._lock = threading.Lock()
        self.fetch_counts = {}

    def get_urls(self, url):
        # Pretend to wait for the network.
        if self.delay:
            time.sleep(self.delay)
        with self._lock:
            self.fetch_counts[url] = self.fetch_counts.get(url, 0) + 1
        return list(self.graph.get(url, []))


def hostname(url):
    # "http://news.site.com/a/b" -> "news.site.com". "mailto:x" -> "" (no host).
    parts = url.split("/")
    return parts[2] if len(parts) > 2 else ""


# ---- LC 1236 (screening): single-threaded BFS ----
def crawl_single(start_url, web):
    host = hostname(start_url)
    seen = {start_url}
    queue = deque([start_url])
    while queue:
        url = queue.popleft()
        for nxt in web.get_urls(url):
            if nxt not in seen and hostname(nxt) == host:
                seen.add(nxt)
                queue.append(nxt)
    return sorted(seen)


# ---- LC 1242: multithreaded crawler ----
# One Condition (with its Lock) guards: _queue, _seen, _in_flight, _result.
# Fetching happens OUTSIDE the lock.
# Options: max_depth, min_delay (politeness per host), disallowed (robots-like
# path prefixes per host).
class Crawler:
    def __init__(self, web, workers=4, max_depth=None, min_delay=0.0,
                 disallowed=None):
        self._web = web
        self._workers = workers
        self._max_depth = max_depth
        self._min_delay = min_delay
        self._disallowed = disallowed or {}
        self._cond = threading.Condition(threading.Lock())
        self._queue = deque()
        self._seen = set()
        self._in_flight = 0
        self._error = None
        # Politeness: next time a host may be hit. Guarded by _polite lock.
        self._polite = threading.Lock()
        self._next_ok = {}

    def _allowed(self, url):
        path = "/" + "/".join(url.split("/")[3:])
        return not any(path.startswith(p) for p in self._disallowed.get(hostname(url), []))

    # Reserve a time slot for this host, then sleep outside the lock.
    def _be_polite(self, host):
        if not self._min_delay:
            return
        with self._polite:
            now = time.monotonic()
            slot = max(now, self._next_ok.get(host, now))
            self._next_ok[host] = slot + self._min_delay
        wait = slot - time.monotonic()
        if wait > 0:
            time.sleep(wait)

    def crawl(self, start_url):
        self._host = hostname(start_url)
        if self._allowed(start_url):
            self._seen.add(start_url)
            self._queue.append((start_url, 0))
        threads = [threading.Thread(target=self._worker, name=f"crawl-{i}")
                   for i in range(self._workers)]
        for t in threads:
            t.start()
        for t in threads:
            t.join()
        if self._error:
            raise self._error
        return sorted(self._seen)

    def _worker(self):
        while True:
            with self._cond:
                # Wait while there is no work but another worker may add some.
                while not self._queue and self._in_flight > 0 and not self._error:
                    self._cond.wait()
                if self._error or not self._queue:
                    # Nothing queued and nothing in flight: done. Tell the rest.
                    self._cond.notify_all()
                    return
                url, depth = self._queue.popleft()
                self._in_flight += 1
            links = []
            try:
                self._be_polite(hostname(url))
                links = self._web.get_urls(url)
            except BaseException as e:
                with self._cond:
                    # Keep the FIRST error only.
                    if self._error is None:
                        self._error = e
            with self._cond:
                # try/finally: even if the bookkeeping fails, the count drops and everyone wakes.
                try:
                    if depth != self._max_depth:
                        for nxt in links:
                            host = hostname(nxt)
                            if (host != "" and host == self._host
                                    and nxt not in self._seen and self._allowed(nxt)):
                                self._seen.add(nxt)
                                self._queue.append((nxt, depth + 1))
                except BaseException as e:
                    if self._error is None:
                        self._error = e
                finally:
                    self._in_flight -= 1
                    # New work, or the last worker finished: wake everyone to re-check.
                    self._cond.notify_all()


# ---- Pool-style variant: a shared job queue with fixed workers, like the A05 pool ----
# (Scripts are self-contained, so this is a small version of the A05 idea.)
# Each page is one job. A "pending" counter plays the role of in_flight. Lock + Condition guard seen, pending, error.
class PoolCrawler:
    def __init__(self, web, workers=4):
        self._web = web
        self._cond = threading.Condition(threading.Lock())
        self._seen = set()
        self._pending = 0
        self._error = None
        self._jobs = deque()
        self._closed = False
        self._threads = [threading.Thread(target=self._run, name=f"crawl-{i}")
                         for i in range(workers)]

    # Caller holds the lock. Count the task BEFORE it is visible to workers.
    def _add(self, url):
        if url not in self._seen:
            self._seen.add(url)
            self._pending += 1
            self._jobs.append(url)
            self._cond.notify()

    def _run(self):
        while True:
            with self._cond:
                while not self._jobs and not self._closed:
                    self._cond.wait()
                if not self._jobs:
                    return
                url = self._jobs.popleft()
            links, err = [], None
            try:
                links = self._web.get_urls(url)
            except BaseException as e:
                err = e
            with self._cond:
                if err is not None and self._error is None:
                    self._error = err
                for nxt in links:
                    if hostname(nxt) == self._host != "":
                        self._add(nxt)
                self._pending -= 1
                # Nothing pending: the crawl is complete. Tell every worker to leave.
                if self._pending == 0:
                    self._closed = True
                    self._cond.notify_all()

    def crawl(self, start_url):
        self._host = hostname(start_url)
        with self._cond:
            self._add(start_url)
        for t in self._threads:
            t.start()
        for t in self._threads:
            t.join()
        if self._error:
            raise self._error
        return sorted(self._seen)


def make_graph():
    h = "http://news.site.com"
    return {
        f"{h}": [f"{h}/a", f"{h}/b", "http://other.com/x"],
        f"{h}/a": [f"{h}/c", f"{h}"],
        f"{h}/b": [f"{h}/c", f"{h}/private/p"],
        f"{h}/c": [f"{h}/d"],
        f"{h}/d": [f"{h}/a"],
        f"{h}/private/p": [f"{h}/e"],
        "http://other.com/x": [f"{h}/zzz"],
    }


if __name__ == "__main__":
    h = "http://news.site.com"
    full = sorted([h, f"{h}/a", f"{h}/b", f"{h}/c", f"{h}/d",
                   f"{h}/private/p", f"{h}/e"])

    # Single-threaded.
    assert crawl_single(h, FakeWeb(make_graph())) == full

    # Multithreaded gives the same set and fetches each page exactly once.
    web = FakeWeb(make_graph(), delay=0.01)
    assert Crawler(web, workers=4).crawl(h) == full
    assert all(v == 1 for v in web.fetch_counts.values()), web.fetch_counts
    assert "http://other.com/x" not in web.fetch_counts

    # Start page with no links; a cycle; a start page that is unknown.
    assert Crawler(FakeWeb({h: []})).crawl(h) == [h]
    assert Crawler(FakeWeb({h: [h]})).crawl(h) == [h]

    # Depth limit: depth 1 = start page and its direct links only.
    assert Crawler(FakeWeb(make_graph()), max_depth=1).crawl(h) == sorted(
        [h, f"{h}/a", f"{h}/b"])

    # robots-like rule: do not enter /private.
    got = Crawler(FakeWeb(make_graph()), disallowed={"news.site.com": ["/private"]}).crawl(h)
    assert f"{h}/private/p" not in got and f"{h}/e" not in got

    # Politeness: 5 pages on one host, 0.05 s apart -> at least 0.2 s total.
    t0 = time.monotonic()
    Crawler(FakeWeb(make_graph()), workers=4, min_delay=0.05).crawl(h)
    assert time.monotonic() - t0 >= 0.2

    # A link with no host (mailto:) must not hang or crash the crawl.
    g = make_graph()
    g[h] = g[h] + ["mailto:x", "javascript:void(0)"]
    t0 = time.monotonic()
    assert Crawler(FakeWeb(g), workers=3).crawl(h) == full
    assert time.monotonic() - t0 < 5
    assert crawl_single(h, FakeWeb(g)) == full
    assert hostname("mailto:x") == ""

    # Pool-style crawler: same answer, every page fetched once.
    web = FakeWeb(make_graph(), delay=0.01)
    assert PoolCrawler(web, workers=4).crawl(h) == full
    assert all(v == 1 for v in web.fetch_counts.values()), web.fetch_counts

    # An exception in a fetch stops the crawl and is re-raised; no stuck threads.
    class Bad(FakeWeb):
        def get_urls(self, url):
            if url.endswith("/c"):
                raise RuntimeError("fetch failed")
            return super().get_urls(url)

    try:
        Crawler(Bad(make_graph()), workers=3).crawl(h)
        assert False
    except RuntimeError:
        pass
    assert not [t for t in threading.enumerate() if t.name.startswith("crawl-")]

    # Two fetches fail: the FIRST error is the one raised.
    class TwoBad(FakeWeb):
        def get_urls(self, url):
            if url.endswith("/a"):
                raise RuntimeError("first")
            if url.endswith("/b"):
                time.sleep(0.2)
                raise KeyError("second")
            return super().get_urls(url)

    try:
        Crawler(TwoBad(make_graph()), workers=4).crawl(h)
        assert False
    except RuntimeError as e:
        assert str(e) == "first"

    # Stress: a 40 x 40 grid-like graph, 8 workers, vs the single-threaded answer.
    host = "http://big.com"
    graph = {}
    for i in range(40):
        for j in range(40):
            graph[f"{host}/{i}/{j}"] = [f"{host}/{(i + 1) % 40}/{j}",
                                        f"{host}/{i}/{(j + 1) % 40}",
                                        f"http://x{i}.com/off"]
    start = f"{host}/0/0"
    expect = crawl_single(start, FakeWeb(graph))
    assert len(expect) == 1600
    web = FakeWeb(graph, delay=0.001)
    t0 = time.monotonic()
    assert Crawler(web, workers=8).crawl(start) == expect
    elapsed = time.monotonic() - t0
    assert all(v == 1 for v in web.fetch_counts.values())
    assert len(web.fetch_counts) == 1600
    print(f"A07 all tests passed (1600 pages, 8 workers, {elapsed:.2f}s)")
```

## 9. What each lock guards, and why no deadlock or starvation

| Lock | Guards | Held while |
|---|---|---|
| `Crawler._cond` | `_queue`, `_seen`, `_in_flight`, `_error` | pop, or adding new links. Never during a fetch. |
| `Crawler._polite` | `_next_ok` (next allowed time per host) | reading and updating one dict entry. The sleep happens after release. |
| `FakeWeb._lock` | `fetch_counts` (test helper only) | one counter update |

**No deadlock.** A worker never holds `_cond` and `_polite` at the same time. It does not hold any lock during `get_urls` or `sleep`.

**Termination.** The last worker to finish a page sets `in_flight` to 0 with an empty queue and calls `notify_all`. Every sleeper wakes, sees "empty and nothing in flight", and returns. No worker sleeps forever.

**Starvation.** None that matters. Any worker can take any URL.

## 10. Dry run

Graph: `H` links to `A`, `B`. `A` links to `C`. `B` links to `C`. Two workers, W1 and W2.

| Step | queue | in_flight | What happens |
|---|---|---|---|
| 0 | [H] | 0 | seen={H} |
| 1 | [] | 1 | W1 pops H. W2 sees empty, in_flight=1, so it waits. |
| 2 | [A,B] | 0 | W1 gets links from H, adds A and B to seen and queue, in_flight back to 0, notify_all. |
| 3 | [B] | 1 | W1 pops A. |
| 4 | [] | 2 | W2 wakes and pops B. |
| 5 | [C] | 1 | W1 finishes A, adds C (new). |
| 6 | [] | 2 | W2 finishes B: C already seen, skipped. W1 pops C. |
| 7 | [] | 0 | C finishes, no links. Both workers see empty and 0 in flight, return. |

Each page is fetched once.

## 11. Tests (real output)

The script checks, in order:

1. `crawl_single` returns the right set (also drops `other.com`).
2. `Crawler` with 4 workers returns the same set, and each page was fetched exactly once. The off-host page was never fetched.
3. Edge cases: a page with no links; a page that links to itself.
4. Depth limit 1: start page and its direct links only.
5. robots-style rule: `/private` is not entered, and nothing behind it is reached.
6. Politeness: 0.05 s between hits on one host. Five pages take at least 0.2 s.
7. A page with `mailto:` and `javascript:` links: no hang, same result.
8. `PoolCrawler` (shared job queue, pending counter): same result, each page fetched once.
9. An exception in a fetch is re-raised, and no `crawl-*` thread is left. With two failing fetches, the first error is the one raised.
10. Stress: 1600 pages (a 40 x 40 wrap-around grid), 8 workers. Same result as single-threaded. Each page is fetched once.

Test run:

```text
A07 all tests passed (1600 pages, 8 workers, 0.26s)
```

## 12. Complexity

Let V be pages reached and E links seen.

| Part | Compute | Waiting |
|---|---|---|
| Single-threaded | O(V + E) set and queue work, plus V fetches in a row | V x fetch time |
| Multithreaded | the same O(V + E) bookkeeping under one lock | about (V x fetch time) / W when fetches dominate, W workers |
| Space | O(V) for `seen`, O(V) worst case for the queue | |

The lock work is tiny next to the fetch, so the speed-up is close to W until the lock or the network is the limit.

## 13. How to present in a 45-minute round

| Minutes | What you do |
|---|---|
| 0-4 | Clarify hostname rule, errors, thread count. |
| 4-14 | Single-threaded BFS (the LC 1236 answer). State complexity. Test on a cycle. |
| 14-20 | Say what is shared. Show the race on `seen` and the early-exit trap. |
| 20-34 | Write the worker loop with `Condition`, `in_flight`, fetch outside the lock. |
| 34-40 | Run tests: set equality, once-only fetches, exception. |
| 40-45 | Follow-ups: depth limit, politeness, robots.txt. |

## 14. Follow-ups with spoken answers

**Depth limit.** "Put `(url, depth)` in the queue. Do not add the links of a page whose depth equals the maximum. It is a one-line check in the locked part."

**Politeness.** "Keep the next allowed time per host. Before a fetch, a worker reserves a slot under a small lock, then sleeps outside the lock. Slots are `min_delay` apart, so even with 8 workers one host sees one request per `min_delay`. With many hosts, the delay is per host, not global. For this task all pages share one host, so it slows everything. That is the point."

**robots.txt.** "Fetch `/robots.txt` once per host, cache the rules, and check each path before queueing it. Here I use a `disallowed` map of path prefixes as a stand-in. A real parser needs more rules (allow, wildcards, crawl-delay). I would use a library for that, not write it. `[GUESS]` the interviewer only wants the idea: fetch once, cache, check before adding to the queue."

**Exceptions.** "A failed fetch stores the first error, wakes everyone, and the workers stop. `crawl` raises it after joining all threads. Another policy is to skip the page and count the failure. Ask which one they want."

**Timeouts.** "Real fetches need a network timeout inside `get_urls`. A thread stuck in a fetch cannot be killed in Python. A whole-crawl deadline: workers check `time.monotonic()` before taking a new URL."

**Scale and memory.** "`seen` holds every URL. For billions, use a Bloom filter (a false positive skips a page) or shard by hash of hostname across machines. The queue becomes a disk-backed or distributed queue. A frontier per host also helps politeness."

**Shutdown.** "Workers exit when the work is gone, or when an error is set. `crawl` joins all of them."

**Pool version.** "Same idea, different shape. Each page is one job in a shared queue. A `pending` counter replaces `in_flight`. I add a URL to `seen` and raise `pending` in the same locked step, before any worker can see the job. When `pending` drops to 0, the crawl is complete and every worker is told to leave. `PoolCrawler` in the script does this, and its test gives the same result with each page fetched once. It is a small version of the [A05](A05-bounded-queue-and-thread-pool.md) idea, because scripts here do not import each other." Its limit: it does not stop early on an error.

## 15. Common mistakes

- `if url not in seen` outside the lock, then `add` later.
- Quitting when the queue is empty while other workers are still fetching.
- Adding to `in_flight` after leaving the lock.
- Fetching while holding the lock (the crawl is then single-threaded).
- Comparing the whole URL prefix instead of the hostname.
- Recursion for DFS: a long chain overflows the stack.
- Forgetting to `notify_all` when the last worker finishes. Sleepers hang.
- Calling `url.split("/")[2]` on a link without `//` (`mailto:x`): `IndexError` inside the lock, and the crawl hangs.
- Overwriting the stored error, so the last error wins instead of the first.
- `if` instead of `while` around `wait`.

## 16. Say it like this

"I start with the screening version. It is a BFS with a visited set. For each page I call getUrls. I keep a link only if its hostname matches the start URL and I have not seen it. The set stops cycles. That is O of V plus E.

For threads, three things are shared: the queue, the visited set, and a counter of pages being fetched. One lock guards them. The fetch itself happens outside the lock.

The hard part is stopping. An empty queue does not mean we are done, because a worker that is still fetching may add more links. So workers wait while the queue is empty and the in-flight count is above zero. When the queue is empty and the count is zero, everyone leaves.

I take the URL and add one to in-flight in the same locked step. If I did it in two steps, another worker could quit too early.

When a worker finishes, it adds new links, subtracts one, and wakes everyone. For the tests I check the same result as the single-threaded version, and that each page was fetched once."

## 17. Sources and notes

- Pack: bank A7, Tier 1 item 6. Handoff Q17: topic list only.
- LC 1236 and 1242: numbers settled by the pack and the handoff. The exact problem statement is `[GUESS]` (not opened).
- The graph and `FakeWeb` are mine (invented test data).
- Run on Python 3.12.9. The 0.26 s timing in the output is machine-dependent.
