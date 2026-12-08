# S00: Request counter by IP over a time window

Family: counters and time windows. Source: the sample question in the Rubrik interview doc (System coding, item a). Level: no difficulty is given in the doc. Tier: not tiered (not in the research pack's tier lists). It is the only System Coding sample in Rubrik's own doc, so it sits early in the practice order.

Back to the [questions index](00-index.md). Related: [A04 reader-writer lock](A04-reader-writer-lock.md), [A17 snapshot map](A17-snapshot-map.md), [locks lesson](../lessons/2-concurrency/03-locks.md), [lock-based data structures](../lessons/2-concurrency/04-lock-based-data-structures.md).

## 1. The prompt

> Implement a thread-safe data structure which can keep track of the number of incoming requests grouped by IP Address over a time window. Add support for grouping by other attributes such as BrowserAgent.

The same doc says: use the language of your choice, and **libraries are not allowed; use the basic thread constructs**. Ask your interviewer which classes are allowed. In this file I use only `threading.Thread`, `threading.Lock`, `dict`, `deque` and `time.monotonic`.

## 2. What the interviewer tests

| They look at | What a good answer shows |
|---|---|
| Data structure choice | A per-key window, not one global list that you scan |
| Memory | Old data is removed. Memory does not grow forever |
| Time | You know `time.monotonic` vs wall clock |
| Generality | "Group by IP" and "group by BrowserAgent" use the same code |
| Thread safety | You say what each lock guards. You know `count += 1` is not atomic |
| Scale | You can talk about lock striping and the cost of reads |
| Process | Single-threaded first, then thread-safe |

## 3. Clarifying questions to ask (with the default I use)

| Question | Default answer I assume |
|---|---|
| What does "over a time window" mean: the last 60 s (sliding) or each calendar minute (fixed)? | Sliding: the last W seconds up to now |
| Is W fixed, or does each query pick W? | Each query picks W, but W is at most a `max_window` set at start |
| Exact count, or is an error of one bucket (for example 1 s) fine? | Fine. I make the bucket size a parameter |
| What is an "attribute"? Fixed list (ip, browser) or any string key? | Any key in a dict. The list of group-bys is given at construction |
| Do we also need "IP and browser together"? | Yes, support it as a composite key. It costs one more index |
| Reads vs writes: which is more common? | Writes (every request). Reads are rare (dashboards) |
| One machine or many? | One process. Many machines is a follow-up |
| Can an event miss an attribute (no BrowserAgent)? | Yes. It is counted in the indexes it can fill, skipped in the others |
| Do we need old data after the window? | No. We can delete it |
| Are the library classes (`queue`, `concurrent.futures`) allowed? | No. Only Thread, Lock and plain containers |

## 4. Assumptions (say them out loud)

1. One process, many threads calling `record`.
2. Time comes from `time.monotonic()`. It never goes back, even if the system clock is changed. The clock is injected, so tests can fake it.
3. Bucket size B and `max_window` W are set at start. A query window can be any value up to W.
4. Counts are exact to the bucket. An event can stay in the count up to B seconds longer than the exact window. This is an assumption I would confirm. [GUESS] that the interviewer accepts this; if not, use the exact variant below (a deque of timestamps).
5. The set of group-bys is fixed at start, for example `[("ip",), ("browser",), ("ip", "browser")]`.

## 5. The API

```text
record(attrs: dict)                    # attrs like {"ip": "1.2.3.4", "browser": "chrome"}
count(group, key, window) -> int       # count(("ip",), "1.2.3.4", 60)
counts_by(group, window) -> dict       # counts_by(("browser",), 60) -> {("chrome",): 12, ...}
sweep()                                # remove idle keys (memory)
```

A `group` is a tuple of attribute names. A `key` is the tuple of their values. That one idea covers "by IP", "by BrowserAgent" and "by IP and BrowserAgent".

## 6. Single-threaded versions

### 6.1 Brute force: a list of all events

Think of a notebook where you write one line for every visitor. To count visitors from one IP in the last minute, you read the whole notebook.

```python
# Brute force: keep every event in a list, scan it on every query.
import time


class RequestCounterBrute:
    def __init__(self, clock=time.monotonic):
        # Injected clock, so tests can fake time.
        self._clock = clock
        # Every event ever seen: (timestamp, attrs dict). Grows forever.
        self._events = []

    def record(self, attrs):
        # O(1) append.
        self._events.append((self._clock(), dict(attrs)))

    def count(self, attribute, value, window):
        # Events newer than (now - window).
        cutoff = self._clock() - window
        # O(N) scan of all events. This is the slow part.
        return sum(1 for ts, a in self._events if ts > cutoff and a.get(attribute) == value)


if __name__ == "__main__":
    # Fake clock that we move by hand.
    t = [100.0]
    c = RequestCounterBrute(clock=lambda: t[0])
    c.record({"ip": "1.1.1.1", "browser": "chrome"})
    t[0] += 30
    c.record({"ip": "1.1.1.1", "browser": "firefox"})
    c.record({"ip": "2.2.2.2", "browser": "chrome"})
    # Window 60 sees all three events.
    assert c.count("ip", "1.1.1.1", 60) == 2
    assert c.count("browser", "chrome", 60) == 2
    # Window 10 only sees the two newest events.
    assert c.count("ip", "1.1.1.1", 10) == 1
    print("brute force OK")
```

Test run:

```text
$ python3 s00_brute.py
brute force OK
```
Result: PASS

Cost: `record` is O(1). `count` is O(N) where N is all events ever seen. Memory is O(N) and never shrinks. This fails the "over a time window" idea: old events are never removed.

### 6.2 Exact variant, still simple: a deque of timestamps per key

Per key, keep a `deque` of timestamps. On `record`, append. On `count`, pop from the left while the oldest is older than the window, then return `len`. Query and memory are O(events in window). This is exact, but one very busy IP costs one entry per request. For 10,000 requests per second and a 60 s window, that is 600,000 timestamps for that one IP. [This is arithmetic, not a measurement.]

If the interviewer says "exact, not approximate", this is the answer. It is short, so here is the full code. It uses one lock. It is checked against the brute force on 2,000 random queries and on the window edge (an event exactly `window` old is out).

```python
# Exact variant: per key, a deque of raw timestamps. One entry per request. One lock.
import random
import threading
import time
from collections import deque


class ExactRequestCounter:
    def __init__(self, groups, max_window=60.0, clock=time.monotonic):
        self._groups = [tuple(g) for g in groups]
        self._max_window = max_window
        self._clock = clock
        # One lock guards _index and every deque in it.
        self._lock = threading.Lock()
        # group -> key tuple -> deque of timestamps (oldest on the left).
        self._index = {g: {} for g in self._groups}

    def record(self, attrs):
        with self._lock:
            # Clock is read inside the lock, so timestamps in each deque stay sorted.
            now = self._clock()
            for g in self._groups:
                if any(a not in attrs for a in g):
                    continue
                stamps = self._index[g].setdefault(tuple(attrs[a] for a in g), deque())
                stamps.append(now)
                # Evict what is older than the largest window we support.
                while stamps[0] <= now - self._max_window:
                    stamps.popleft()

    def count(self, group, key, window):
        if window > self._max_window:
            raise ValueError("window larger than max_window")
        key = key if isinstance(key, tuple) else (key,)
        with self._lock:
            now = self._clock()
            stamps = self._index[tuple(group)].get(key)
            if not stamps:
                return 0
            # Walk from the newest stamp back until one is too old. Cost: O(count in window).
            total = 0
            for ts in reversed(stamps):
                if ts <= now - window:
                    break
                total += 1
            return total

    def memory_entries(self):
        # One entry per request still in the window. This is the price of being exact.
        with self._lock:
            return sum(len(d) for idx in self._index.values() for d in idx.values())


class BruteCounter:
    # Reference answer: keep everything, scan everything.
    def __init__(self, clock):
        self._clock = clock
        self.events = []

    def record(self, attrs):
        self.events.append((self._clock(), dict(attrs)))

    def count(self, attribute, value, window):
        now = self._clock()
        return sum(1 for ts, a in self.events if ts > now - window and a.get(attribute) == value)


if __name__ == "__main__":
    # Fake clock, random events, compare with the brute force on 2,000 random queries.
    t = [1000.0]
    clock = lambda: t[0]
    exact = ExactRequestCounter([("ip",), ("browser",)], max_window=60, clock=clock)
    brute = BruteCounter(clock)
    rng = random.Random(5)
    ips = ["1.1.1.1", "2.2.2.2", "3.3.3.3"]
    browsers = ["chrome", "firefox"]
    for _ in range(2000):
        t[0] += rng.random() * 0.5
        ev = {"ip": rng.choice(ips), "browser": rng.choice(browsers)}
        exact.record(ev)
        brute.record(ev)
        if rng.random() < 0.5:
            w = rng.choice([1, 5, 30, 60])
            ip = rng.choice(ips)
            assert exact.count(("ip",), ip, w) == brute.count("ip", ip, w)
            br = rng.choice(browsers)
            assert exact.count(("browser",), br, w) == brute.count("browser", br, w)
    print("exact matches brute force on random queries")

    # Exact means exact: an event right at the window edge is out, one tick inside is in.
    t[0] = 5000.0
    e = ExactRequestCounter([("ip",)], max_window=60, clock=clock)
    e.record({"ip": "x"})
    t[0] += 59.9
    assert e.count(("ip",), "x", 60) == 1
    t[0] += 0.1
    assert e.count(("ip",), "x", 60) == 0
    # Memory: one entry per request in the window (the bucket version keeps one per second).
    t[0] = 9000.0
    m = ExactRequestCounter([("ip",)], max_window=60, clock=clock)
    for _ in range(1000):
        m.record({"ip": "busy"})
    assert m.memory_entries() == 1000
    print("memory: 1000 requests in one second = 1000 entries")

    # Threads: 8 x 2,000 records on the real clock. Nothing is lost.
    before = threading.active_count()
    c = ExactRequestCounter([("ip",)], max_window=3600)

    def work():
        for _ in range(2000):
            c.record({"ip": "10.0.0.1"})

    ts = [threading.Thread(target=work) for _ in range(8)]
    for x in ts:
        x.start()
    for x in ts:
        x.join()
    assert c.count(("ip",), "10.0.0.1", 3600) == 16000
    assert threading.active_count() == before
    print("threads ok: 16000 of 16000 counted")
```

Test run:

```text
$ python3 s00_exact.py
exact matches brute force on random queries
memory: 1000 requests in one second = 1000 entries
threads ok: 16000 of 16000 counted
```
Result: PASS

| | Buckets (6.3) | Exact (6.2) |
|---|---|---|
| Count error | Up to one bucket | None |
| Memory per key | At most W/B entries | One entry per request in the window |
| `count` cost | O(W/B) | O(requests in window) |
| Use when | Many requests per key, an error of 1 bucket is fine | Few requests per key, or the count must be exact |

### 6.3 Better: time buckets (what I code)

Think of a row of 60 boxes on a shelf, one per second. Each request puts a pebble in the current second's box. To count the last 10 seconds, add up 10 boxes. Old boxes are thrown away.

Per key we keep a `deque` of `[bucket_id, count]`. `bucket_id = floor(now / B)`.

```mermaid
flowchart LR
  A[record: ip=1.1.1.1, browser=chrome] --> B[index ip: key 1.1.1.1]
  A --> C[index browser: key chrome]
  A --> D[index ip+browser: key 1.1.1.1, chrome]
  B --> E["deque: [1000,2] [1005,1]"]
```

| Operation | Cost |
|---|---|
| `record` | O(G) for G indexes, each O(1) amortized (append or increment, evict from the left) |
| `count` one key | O(B_w) where B_w = window / bucket size (at most 60 here) |
| `counts_by` | O(K x B_w) for K keys |
| Memory | O(K x W/B) at most, because old buckets are evicted |

```python
# Better, single-threaded: per key, a deque of time buckets.
import time
from collections import deque


class RequestCounter:
    def __init__(self, groups, bucket_seconds=1.0, max_window=60.0, clock=time.monotonic):
        # groups: list of tuples of attribute names, e.g. [("ip",), ("browser",), ("ip", "browser")].
        self._groups = [tuple(g) for g in groups]
        self._bucket = bucket_seconds
        self._max_window = max_window
        self._clock = clock
        # How many buckets we ever keep per key.
        self._max_buckets = int(-(-max_window // bucket_seconds))
        # One index per group: key tuple -> deque of [bucket_id, count].
        self._index = {g: {} for g in self._groups}

    def _bucket_id(self, now):
        # Which time slot this moment falls in.
        return int(now // self._bucket)

    def _evict(self, buckets, cur_id):
        # Drop buckets that are older than the largest window we support.
        while buckets and buckets[0][0] <= cur_id - self._max_buckets:
            buckets.popleft()

    def record(self, attrs):
        cur_id = self._bucket_id(self._clock())
        for g in self._groups:
            # Skip this index if the event lacks one of the attributes.
            if any(a not in attrs for a in g):
                continue
            key = tuple(attrs[a] for a in g)
            buckets = self._index[g].setdefault(key, deque())
            # Same slot as the last one: just add 1.
            if buckets and buckets[-1][0] == cur_id:
                buckets[-1][1] += 1
            else:
                buckets.append([cur_id, 1])
            self._evict(buckets, cur_id)

    def _count_key(self, buckets, cur_id, window):
        # Number of buckets inside the window.
        n = int(-(-window // self._bucket))
        # Sum from the newest bucket backwards, stop at the first old one.
        total = 0
        for b_id, c in reversed(buckets):
            if b_id <= cur_id - n:
                break
            total += c
        return total

    def count(self, group, key, window):
        if window > self._max_window:
            raise ValueError("window larger than max_window")
        cur_id = self._bucket_id(self._clock())
        buckets = self._index[tuple(group)].get(tuple(key) if isinstance(key, tuple) else (key,))
        return self._count_key(buckets, cur_id, window) if buckets else 0

    def counts_by(self, group, window):
        # Group-by query: key -> count for every key with a non-zero count.
        cur_id = self._bucket_id(self._clock())
        out = {}
        for key, buckets in self._index[tuple(group)].items():
            n = self._count_key(buckets, cur_id, window)
            if n:
                out[key] = n
        return out

    def sweep(self):
        # Remove keys that have no live bucket. Frees memory of idle keys.
        cur_id = self._bucket_id(self._clock())
        for idx in self._index.values():
            for key in list(idx):
                self._evict(idx[key], cur_id)
                if not idx[key]:
                    del idx[key]


if __name__ == "__main__":
    t = [1000.0]
    c = RequestCounter([("ip",), ("browser",), ("ip", "browser")], bucket_seconds=1, max_window=60, clock=lambda: t[0])
    c.record({"ip": "1.1.1.1", "browser": "chrome"})
    c.record({"ip": "1.1.1.1", "browser": "chrome"})
    t[0] += 5
    c.record({"ip": "1.1.1.1", "browser": "firefox"})
    c.record({"ip": "2.2.2.2", "browser": "chrome"})
    # Window 60 sees everything.
    assert c.count(("ip",), "1.1.1.1", 60) == 3
    # Window 3 sees only the last two events (the first two are 5 s old).
    assert c.counts_by(("ip",), 3) == {("1.1.1.1",): 1, ("2.2.2.2",): 1}
    # Group by any attribute, and by a pair of attributes.
    assert c.counts_by(("browser",), 60) == {("chrome",): 3, ("firefox",): 1}
    assert c.count(("ip", "browser"), ("1.1.1.1", "chrome"), 60) == 2
    # An event with no browser only updates the ip index.
    c.record({"ip": "3.3.3.3"})
    assert c.count(("ip",), "3.3.3.3", 60) == 1 and ("3.3.3.3", "x") not in c._index[("ip", "browser")]
    # Too-large window is refused.
    try:
        c.count(("ip",), "1.1.1.1", 61)
        raise SystemExit("expected ValueError")
    except ValueError:
        pass
    # After 100 s everything is evicted; sweep frees the keys.
    t[0] += 100
    assert c.counts_by(("ip",), 60) == {}
    c.sweep()
    assert all(len(idx) == 0 for idx in c._index.values())
    print("buckets OK")
```

Test run:

```text
$ python3 s00_buckets.py
buckets OK
```
Result: PASS

### 6.4 Grouping by any attribute: one index per attribute, or composite keys?

| Choice | Good | Bad |
|---|---|---|
| One index per attribute (`ip`, `browser`) | Cheap: O(G) per record. Answers "by IP" and "by browser" | Cannot answer "IP and browser together" |
| One composite index (`ip`, `browser`) | Answers the pair | Cannot answer "by browser only" without adding up many keys |
| Both (what the code does: a list of group tuples) | Any listed question is O(1) key lookup | Memory and write cost grow with the number of indexes |
| Store raw events and group at query time | Any group-by, even unplanned | Slow queries, memory = all events in window |

My default: one index per group tuple that the product needs. Say the trade-off.

## 7. Thought process: make it thread-safe

1. Name the shared state: the dicts and the deques. Two threads can touch the same deque.
2. Find the multi-step updates. `record` does: read the clock, read last bucket, compare id, increment or append, evict. That is a check-then-act. Two threads can both see "no bucket for this second" and both append, giving two buckets with the same id. The clock read is part of it: if a thread reads the time and then waits for the lock, another thread with a newer time can append first. Then the deque holds `[101, 100]`, and the "stop at the first old bucket" scan is wrong. So **read the clock inside the lock**.
3. The GIL does not save us. The GIL makes one bytecode step safe, not a group of steps. `buckets[-1][1] += 1` is load, add, store: another thread can run between them and a count is lost.
4. Simplest fix: one lock for everything. Correct, easy to explain. Start here in the interview.
5. Measure the need: all requests wait for one lock. Fix by lock striping: split the keys into N stripes, each with its own lock. A key always maps to the same stripe, so two threads only wait for each other if they hit the same stripe.
6. Keep the rule: **hold at most one lock at a time**. `record` touches several indexes, so it takes the stripe locks one after another, never nested. No nesting means no lock-order cycle, so no deadlock.
7. Decide what a reader sees. `counts_by` locks stripe 1, reads, unlocks, then stripe 2... Each key is exact. The whole result is not one instant snapshot. For a dashboard that is fine. If not, take all stripe locks in index order (0, 1, 2...) so every thread uses the same order.

Say: "The GIL does not make multi-step updates atomic, so I still need the lock." (This follows from the code above: the check-then-act in `record` has gaps between steps.)

## 8. Thread-safe code (lock striping)

```python
# Thread-safe request counter. Lock striping: N locks, each guards one slice of the keys.
import threading
import time
from collections import deque


class _Stripe:
    def __init__(self):
        # This lock guards `data` of this stripe, and nothing else.
        self.lock = threading.Lock()
        # (group, key) -> deque of [bucket_id, count]
        self.data = {}


class ThreadSafeRequestCounter:
    def __init__(self, groups, bucket_seconds=1.0, max_window=60.0, stripes=16, clock=time.monotonic):
        self._groups = [tuple(g) for g in groups]
        self._bucket = bucket_seconds
        self._clock = clock
        self._max_window = max_window
        self._max_buckets = int(-(-max_window // bucket_seconds))
        # Fixed list of stripes. Never changes after init, so reading it needs no lock.
        self._stripes = [_Stripe() for _ in range(stripes)]

    def _stripe_for(self, group, key):
        # Same (group, key) always maps to the same stripe, so one key = one lock.
        return self._stripes[hash((group, key)) % len(self._stripes)]

    def _cur_id(self):
        return int(self._clock() // self._bucket)

    def record(self, attrs):
        for g in self._groups:
            if any(a not in attrs for a in g):
                continue
            key = tuple(attrs[a] for a in g)
            stripe = self._stripe_for(g, key)
            # Hold ONE stripe lock at a time, so two locks are never nested: no deadlock.
            with stripe.lock:
                # Read the clock INSIDE the lock. If we read it before the lock, a slow thread
                # can append an older bucket after a newer one, and the deque is out of order.
                cur_id = self._cur_id()
                buckets = stripe.data.setdefault((g, key), deque())
                if buckets and buckets[-1][0] == cur_id:
                    buckets[-1][1] += 1
                else:
                    buckets.append([cur_id, 1])
                # Evict old buckets while we already hold the lock.
                while buckets[0][0] <= cur_id - self._max_buckets:
                    buckets.popleft()

    def _sum(self, buckets, cur_id, window):
        n = int(-(-window // self._bucket))
        total = 0
        for b_id, c in reversed(buckets):
            if b_id <= cur_id - n:
                break
            total += c
        return total

    def count(self, group, key, window):
        if window > self._max_window:
            raise ValueError("window larger than max_window")
        group = tuple(group)
        key = key if isinstance(key, tuple) else (key,)
        cur_id = self._cur_id()
        stripe = self._stripe_for(group, key)
        with stripe.lock:
            buckets = stripe.data.get((group, key))
            return self._sum(buckets, cur_id, window) if buckets else 0

    def counts_by(self, group, window):
        group = tuple(group)
        cur_id = self._cur_id()
        out = {}
        # Visit stripes one by one. The result is not one global snapshot, but each key is exact.
        for stripe in self._stripes:
            with stripe.lock:
                for (g, key), buckets in stripe.data.items():
                    if g == group:
                        n = self._sum(buckets, cur_id, window)
                        if n:
                            out[key] = n
        return out

    def sweep(self):
        cur_id = self._cur_id()
        for stripe in self._stripes:
            with stripe.lock:
                for k in list(stripe.data):
                    b = stripe.data[k]
                    while b and b[0][0] <= cur_id - self._max_buckets:
                        b.popleft()
                    if not b:
                        del stripe.data[k]

    def key_count(self):
        # Number of live keys across all stripes (for memory checks).
        total = 0
        for stripe in self._stripes:
            with stripe.lock:
                total += len(stripe.data)
        return total


def _stress(stripes):
    groups = [("ip",), ("browser",), ("ip", "browser")]
    c = ThreadSafeRequestCounter(groups, bucket_seconds=1, max_window=3600, stripes=stripes)
    n_threads, per_thread = 8, 5000
    ips = [f"10.0.0.{i}" for i in range(10)]
    browsers = ["chrome", "firefox", "safari"]

    def work(tid):
        for i in range(per_thread):
            c.record({"ip": ips[(tid + i) % 10], "browser": browsers[i % 3]})

    threads = [threading.Thread(target=work, args=(t,)) for t in range(n_threads)]
    # A reader thread runs at the same time as the writers. It must never crash or see a negative number.
    stop = []
    reads = [0]

    def reader():
        while not stop:
            assert all(v >= 0 for v in c.counts_by(("ip",), 3600).values())
            reads[0] += 1

    rt = threading.Thread(target=reader)
    start = time.monotonic()
    rt.start()
    for t in threads:
        t.start()
    for t in threads:
        t.join()
    stop.append(1)
    rt.join()
    assert reads[0] > 0
    took = time.monotonic() - start
    total = n_threads * per_thread
    # Every index must add up to the total number of events.
    assert sum(c.counts_by(("ip",), 3600).values()) == total
    assert sum(c.counts_by(("browser",), 3600).values()) == total
    assert sum(c.counts_by(("ip", "browser"), 3600).values()) == total
    return total, took


if __name__ == "__main__":
    # Deterministic part: fake clock, same checks as the single-threaded version.
    t = [1000.0]
    c = ThreadSafeRequestCounter([("ip",), ("browser",)], bucket_seconds=1, max_window=60, stripes=4, clock=lambda: t[0])
    c.record({"ip": "1.1.1.1", "browser": "chrome"})
    t[0] += 5
    c.record({"ip": "1.1.1.1", "browser": "firefox"})
    assert c.count(("ip",), "1.1.1.1", 60) == 2
    assert c.count(("ip",), "1.1.1.1", 3) == 1
    assert c.counts_by(("browser",), 60) == {("chrome",): 1, ("firefox",): 1}
    t[0] += 100
    assert c.counts_by(("ip",), 60) == {}
    c.sweep()
    assert c.key_count() == 0
    # Stress: 8 threads x 5000 records. Compare 1 lock with 16 stripes.
    before = threading.active_count()
    for stripes in (1, 16):
        total, took = _stress(stripes)
        print(f"stripes={stripes:2d} events={total} ok, {took:.2f}s")
    # Ordering: the clock moves one bucket on every call. Buckets in each deque must stay sorted.
    tick = [0]
    tick_lock = threading.Lock()

    def counting_clock():
        # This lock is taken while a stripe lock is held. The order is always stripe -> clock, never back, so no deadlock.
        with tick_lock:
            tick[0] += 1
            return float(tick[0])

    o = ThreadSafeRequestCounter([("ip",)], bucket_seconds=1, max_window=10**9, stripes=1, clock=counting_clock)

    def spam():
        for _ in range(2000):
            o.record({"ip": "9.9.9.9"})

    ts = [threading.Thread(target=spam) for _ in range(8)]
    for x in ts:
        x.start()
    for x in ts:
        x.join()
    ids = [b[0] for b in o._stripes[0].data[(("ip",), ("9.9.9.9",))]]
    assert len(ids) == 16000 and ids == sorted(ids), "buckets out of order"
    print("ordering ok: 16000 buckets, sorted")
    # Deterministic ordering test: the FIRST clock call is slow (0.1 s). A second thread starts
    # 0.02 s later and gets a newer time. With the clock read inside the lock, the slow thread
    # still appends first, so the buckets stay sorted.
    calls = [0]
    calls_lock = threading.Lock()

    def slow_first_clock():
        with calls_lock:
            calls[0] += 1
            n = calls[0]
        if n == 1:
            time.sleep(0.1)
        return float(n)

    d = ThreadSafeRequestCounter([("ip",)], bucket_seconds=1, max_window=10**9, stripes=1, clock=slow_first_clock)
    first = threading.Thread(target=lambda: d.record({"ip": "7.7.7.7"}))
    second = threading.Thread(target=lambda: d.record({"ip": "7.7.7.7"}))
    first.start()
    time.sleep(0.02)
    second.start()
    first.join()
    second.join()
    ids = [b[0] for b in d._stripes[0].data[(("ip",), ("7.7.7.7",))]]
    assert ids == sorted(ids) and len(ids) == 2, ids
    print("slow-clock ordering ok:", ids)
    # No thread is left behind.
    assert threading.active_count() == before
    print("thread-safe counter OK")
```

## 9. What each lock guards, and why no deadlock or starvation

| Lock | Guards | Held while |
|---|---|---|
| `stripe.lock` (one per stripe) | `stripe.data`: all deques whose `(group, key)` hashes to this stripe | One key update, one key read, or one scan of this stripe |
| `self._stripes` list | Nothing. It is never changed after `__init__`, so reading it needs no lock | n/a |

| Question | Answer |
|---|---|
| Deadlock? | No thread ever holds two locks. The four deadlock conditions (mutual exclusion, hold-and-wait, no preemption, circular wait) need hold-and-wait. We have none. OSTEP's chapter on concurrency bugs lists these four conditions and says to break one of them. |
| Starvation? | Critical sections are tiny and have no waiting inside. A Python `Lock` has no promise of FIFO order, so in theory a thread can lose the race many times. I did not measure fairness, so I make no claim about it. |
| Clock lock order | The test clock has its own lock. The order is always stripe lock, then clock lock, never the other way. So no cycle |
| Work under the lock | Only dict and deque operations. No I/O, no callbacks, no sleeping |
| `counts_by` | Holds one stripe at a time. A writer waits at most for one stripe scan |

## 10. Dry run

Fake clock, B = 1 s, max_window = 60 s, groups = ip and browser.

| Step | Event | ip index | browser index |
|---|---|---|---|
| t=1000 | record 1.1.1.1 / chrome | `1.1.1.1: [[1000,1]]` | `chrome: [[1000,1]]` |
| t=1000 | record 1.1.1.1 / chrome | `1.1.1.1: [[1000,2]]` | `chrome: [[1000,2]]` |
| t=1005 | record 1.1.1.1 / firefox | `1.1.1.1: [[1000,2],[1005,1]]` | `firefox: [[1005,1]]` |
| t=1005 | `count(ip, 1.1.1.1, window=3)` | cutoff id = 1005 - 3 = 1002. Newest bucket 1005 > 1002: add 1. Next bucket 1000 <= 1002: stop. Result **1** | |
| t=1005 | `count(ip, 1.1.1.1, window=60)` | both buckets inside: 2 + 1 = **3** | |
| t=1105 | `counts_by(ip, 60)` | every bucket is older than 60 s: **{}**. `sweep()` then deletes the empty keys | |

## 11. Tests

What the script checks:

| Kind | Check |
|---|---|
| Ordering and time | Fake clock: window 60 sees all events, window 3 sees only the recent ones |
| Grouping | By ip, by browser, by (ip, browser) |
| Edge cases | Event with a missing attribute; window larger than `max_window`; everything expired; `sweep` frees keys |
| Concurrent stress | 8 threads x 5,000 records over 10 IPs and 3 browsers, while a reader thread runs `counts_by` until the writers end. Every index must sum to 40,000 |
| Bucket order | Two tests. (1) 8 threads, a clock that moves one bucket per call: buckets stay sorted. (2) The first clock call sleeps 0.1 s, a second thread starts 0.02 s later: buckets must be `[1, 2]`. I ran test (2) on a version that reads the clock before the lock, and it failed with `[2, 1]`. Test (1) did not catch that old version in 3 runs, so (2) is the real guard |
| Threads | Active thread count is the same before and after |

Test run (real output of the thread-safe script):

```text
$ python3 s00_threadsafe.py
stripes= 1 events=40000 ok, 0.22s
stripes=16 events=40000 ok, 0.28s
ordering ok: 16000 buckets, sorted
slow-clock ordering ok: [1, 2]
thread-safe counter OK
```
Result: PASS

Note on the numbers: 16 stripes was not faster than 1 stripe (in my runs the two times were close and changed from run to run; the order of the two was not stable). This is what I would expect in CPython, because the GIL lets only one thread run Python code at a time and the critical sections are short. Striping helps when work inside the lock is slow or when the runtime has real parallelism. Say this honestly if asked; do not promise a speed-up.

## 12. Complexity

| | Time (compute) | Waiting |
|---|---|---|
| `record` | O(G) average. G = number of indexes (3 here) | Wait only for the stripe lock if another thread holds it. Held for a few dict steps |
| `count` | O(W/B) buckets | Same |
| `counts_by` | O(K x W/B) | One stripe at a time |
| Space | O(K x W/B) buckets, K = distinct keys in window | n/a |

Compute and waiting are different. Compute is the loop work above. Waiting is only lock contention. There is no sleep and no I/O in this design.

## 13. How to present it in a 45-minute round

| Minute | Do |
|---|---|
| 0-5 | Read the prompt. Ask the clarifying questions. Say the assumptions. Ask which classes are allowed |
| 5-8 | Write the API. Say "by IP", "by browser" and "both" are one idea: group tuple |
| 8-12 | Say the brute force (list of events, O(N) query) and why it fails |
| 12-25 | Code the bucket version, single-threaded, with an injected clock |
| 25-28 | Run a quick fake-clock test |
| 28-38 | Make it thread-safe: one lock first, say what it guards. Then say the striping idea |
| 38-42 | Run the stress test. Explain why no deadlock |
| 42-45 | Follow-ups: scale, memory, fairness |

If time is short: stop at the one-lock version and describe striping in words. A working one-lock version beats a half-written striped one. (The research pack says running out of time on the thread-safe step has cost candidates the round.)

## 14. Follow-ups, with spoken answers

**Q: Why `time.monotonic` and not `time.time`?**
"`time.time` can jump when the system clock is changed, for example by NTP. A jump back could make old events look new. `monotonic` only goes forward, so window math stays correct. The price: it has no calendar meaning, so I cannot print it as a date."

**Q: How does it scale to many cores or many machines?**
"On one machine, I split the keys over stripes so threads do not all wait for one lock. In CPython the GIL limits real speed-up, so I would say that and measure. On many machines I keep a local counter per machine and add the numbers at query time. Or I hash the IP to one machine, so each IP lives on exactly one node. The first is simple and fast to write; the second gives exact per-key counts without merging."

**Q: Memory limits? A million IPs?**
"Memory is keys times buckets. A million IPs x 60 buckets is 60 million small lists, too much. I can use a bigger bucket (5 s gives 12 buckets). I run `sweep` often to remove idle keys. For a hard cap I limit the number of keys and drop the least recently seen. If exact counts do not matter I use an approximate structure like a count-min sketch. I would say it is approximate and what the error is."

**Q: Reads block writes? A long `counts_by` scan?**
"`counts_by` locks one stripe at a time, so a writer waits for at most one stripe scan. If scans are long I copy the stripe's data under the lock and sum outside it. The price is a copy."

**Q: Fairness and starvation?**
"Every critical section is short and has no waiting inside it, so one thread cannot hold a lock for long. Python's `Lock` does not promise first-come first-served. If I needed fairness I would put a ticket number in front of the lock. I would only add that if I saw the problem."

**Q: What if `record` must be atomic across the three indexes?**
"Right now a reader can see the IP index updated but the browser index not yet. If that matters I take all the needed stripe locks in a fixed order (by stripe number) and hold them together. A fixed order keeps it deadlock-free. The price is more contention."

**Q: Shutdown?**
"There are no background threads, so nothing to stop. If I add a background sweeper thread, I give it a stop flag guarded by a Condition, wait with a timeout, and join it in `close()`."

**Q: Exceptions?**
"`record` can fail only on a bad `attrs`. I use `with lock`, so the lock is released even when an exception is raised."

**Q: Timeouts?**
"No call here blocks except on the lock. I could add `lock.acquire(timeout=...)` for `counts_by` so a dashboard does not hang. I would return an error, not a partial answer."

## 15. Common mistakes

| Mistake | Fix |
|---|---|
| One global list of events, scanned on every query | Per-key buckets |
| Never deleting old data | Evict on write, `sweep` for idle keys |
| `time.time()` for window math | `time.monotonic()` |
| Reading `buckets[-1]` outside the lock | Read and write inside the same lock |
| Reading the clock before taking the lock | A slow thread appends an older bucket after a newer one. Read the clock inside the lock |
| `if key not in d: d[key] = ...` without the lock | Check-then-act. Put it under the lock; `setdefault` inside the lock |
| Holding two stripe locks in random order | Hold one, or lock in index order |
| Saying "the GIL makes it safe" | The GIL does not make multi-step updates atomic |
| Writing separate code for IP and BrowserAgent | One code path with a group tuple |
| Calling a user callback while holding the lock | Never call out while locked |

## 16. Say it like this

"The goal is to count requests per IP in a time window, and the same for BrowserAgent or any other attribute. I will ask a few things first. Is the window sliding? Is a count that is off by one bucket fine? Can I use only Thread and Lock?

First, the simple way. I store every event in a list. A query scans the list. That is O(N) and memory never shrinks, so I will not use it.

My idea: for each key, I keep a small deque of time buckets. One bucket is one second. A request adds one to the current bucket. To count the last 60 seconds, I add up at most 60 buckets. Old buckets are deleted when I write. So the cost is small and memory is bounded.

To group by any attribute, I use a group tuple like ip, or browser, or ip and browser. One index per tuple. The code is the same for all of them.

I use time.monotonic, so a clock change cannot break the window.

Now threads. The GIL does not make multi-step updates atomic. Record does read, compare, then write. Two threads can interleave there. So I add a lock. First, one lock, because it is simple and correct. Then lock striping: many locks, and each key always uses the same one. Each lock guards only its own dicts. I never hold two locks at once, so there is no deadlock.

I will test with 8 threads and check that the totals match. In CPython I do not expect striping to be faster because of the GIL, and I would measure before I claim it."

## 17. Sources and notes

- Prompt: Rubrik interview doc, "System coding" section (opened, PDF text extracted).
- Concurrency ideas: OSTEP, [threads-locks-usage.pdf](https://pages.cs.wisc.edu/~remzi/OSTEP/threads-locks-usage.pdf) (opened; a hash table with a lock per bucket is the same idea as striping, and the tip that more concurrency is not necessarily faster), and [threads-bugs.pdf](https://pages.cs.wisc.edu/~remzi/OSTEP/threads-bugs.pdf) (opened; the four deadlock conditions and lock ordering).
- The Rubrik doc gives no difficulty and no follow-ups for this question. The follow-ups above are my own preparation, not reported ones.
- Review fix (RV-4a): clock read moved inside the lock, exact timestamp variant added with code, reader thread runs during the writers.
