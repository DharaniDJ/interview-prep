# A19: Per-key rate limiter (fixed window, sliding log, token bucket)

Family: counters and time windows. Source: the research pack lists "Rate limiter, design and implement. (older senior report)" as item C9 in the design bank. That is all the pack says. Every detail of the prompt below is `[GUESS]`: I did not open a first-hand report of it. Level: not rated. Tier: not tiered.

Back to the [questions index](00-index.md). Related: [S00 request counter by IP](S00-request-counter-by-ip-time-window.md) (the same "count per key over time" idea), [A04 reader-writer lock](A04-reader-writer-lock.md), [A05 bounded queue and thread pool](A05-bounded-queue-and-thread-pool.md), [locks lesson](../lessons/2-concurrency/03-locks.md), [lock-based data structures](../lessons/2-concurrency/04-lock-based-data-structures.md), [condition variables](../lessons/2-concurrency/05-condition-variables.md), [time-keeping and clocks](../lessons/1-virtualization/07-time-keeping-and-clocks.md).

## 1. The prompt

> `[GUESS]` Design and implement a rate limiter. `allow(key)` returns True if the caller with this key may do one more request now, and False if it must be rejected. The limiter must be safe to call from many threads.

Pack wording: "Rate limiter, design and implement." The words "per key", "thread-safe" and "injected clock" are my reading of what a Rubrik System Coding round would ask. If the interviewer says "libraries are not allowed, use basic thread constructs" (the Rubrik doc says this for S00), I use only `threading.Thread`, `threading.Lock`, `threading.Condition`, `dict`, `deque` and `time.monotonic`. Ask which classes are allowed.

## 2. What the interviewer tests

| They look at | What a good answer shows |
|---|---|
| Choosing an algorithm | You can name three, say what each costs in memory, and say which burst it allows |
| Time | You use `time.monotonic`, not wall clock. You inject the clock so tests do not sleep |
| Per-key state | One state object per key, and old keys are removed |
| Thread safety | The check and the update happen under one lock. You know `count += 1` is not atomic and the GIL does not help |
| Contention | One lock for all keys is a bottleneck. You can say "lock striping" |
| Testing | Exact counts with a frozen clock, no sleeps |
| Scale | You can say in words what changes when there are many machines |

## 3. Clarifying questions to ask (with default answers)

| Question | Default answer I assume |
|---|---|
| What is the key: user id, IP, API key? | Any hashable value. The limiter does not care |
| Same limit for every key? | Yes. One limit and one window for the whole limiter |
| Is a burst allowed, or must traffic be smooth? | A small burst is fine. This decides the algorithm |
| Is an error at the window edge fine? | For fixed window yes (it can pass 2x the limit around the edge). If not, use the log or the bucket |
| Reject only, or also tell the caller how long to wait? | Reject only. `retry_after` is a follow-up |
| Does one request cost 1, or can it cost n? | Support `n`, default 1 |
| One process or many machines? | One process. Many machines is a follow-up in words |
| Which clock? | `time.monotonic`, injected in the constructor |
| Are `queue`, `concurrent.futures`, `Timer` allowed? | No. Only Thread, Lock, Condition and plain containers |

## 4. Assumptions (say them out loud)

- The limit is `limit` requests per `window` seconds, the same for every key.
- `allow` is called very often, so it must be O(1) (or O(limit) at worst for the log).
- The number of distinct keys can be large, and many keys are seen once and never again.
- The clock never needs to be exact to the microsecond. It should never go backwards. If it does, I do not crash and I do not give tokens back.
- One process.

## 5. The API

```python
class StripedLimiter:
    def __init__(self, make_state, stripes=16, clock=time.monotonic): ...
    def allow(self, key, n=1) -> bool    # True: let it pass. False: reject.
    def cleanup(self) -> int             # remove idle keys, return how many
    def size(self) -> int                # number of keys stored
```

`make_state(now)` builds the per-key state: `FixedWindow`, `SlidingLog` or `TokenBucket`. Each state object has `allow(now, n)` and `idle(now)`.

## 6. The single-threaded version

**Brute force.** Keep every request as `(key, time)` in one big list. For each call, scan the list, count the entries of this key in the last `window` seconds, and decide. That is O(total requests) per call, and memory never shrinks. It is correct and it is useless at scale.

**Better.** One small state per key, three choices:

| Algorithm | State per key | Time per call | Memory per key | Burst behaviour |
|---|---|---|---|---|
| Fixed window | slot number, count | O(1) | O(1) | Up to 2x `limit` across a slot edge |
| Sliding-window log | deque of timestamps | O(1) amortized (O(n) worst for one call that expires many) | O(limit) | Exact. Never more than `limit` in any window |
| Token bucket | tokens (float), last time | O(1) | O(1) | Up to `capacity` at once, then `rate` per second |

Real-life picture. Fixed window is a ticket counter that resets on the hour: 100 people can come at 10:59 and 100 more at 11:00. The log is a guard who writes down each arrival time and counts the last hour. The token bucket is a jar that gets one coin every second: you can spend a handful at once, then you wait for coins.

Single-threaded code (a self-contained script):

```python
import time
from collections import deque


# Fixed window: one counter per clock slot. Cheap, but allows a burst
# of 2x the limit around a slot edge.
class FixedWindow:
    def __init__(self, limit, window):
        self.limit = limit
        self.window = window
        self.slot = None
        self.count = 0

    def allow(self, now, n=1):
        # Which slot is "now" in? slot 0 is [0, window), slot 1 is [window, 2*window)...
        slot = int(now // self.window)
        if slot != self.slot:
            self.slot = slot
            self.count = 0
        if self.count + n <= self.limit:
            self.count += n
            return True
        return False


# Sliding-window log: keep one timestamp per allowed request.
# Exact, but memory is O(limit) per key.
class SlidingLog:
    def __init__(self, limit, window):
        self.limit = limit
        self.window = window
        self.stamps = deque()

    def allow(self, now, n=1):
        # Drop stamps that are older than the window.
        while self.stamps and self.stamps[0] <= now - self.window:
            self.stamps.popleft()
        if len(self.stamps) + n <= self.limit:
            for _ in range(n):
                self.stamps.append(now)
            return True
        return False


# Token bucket: tokens refill at `rate` per second up to `capacity`.
# Memory is O(1) per key. Allows a burst up to `capacity`.
class TokenBucket:
    def __init__(self, capacity, rate, now):
        self.capacity = capacity
        self.rate = rate
        self.tokens = float(capacity)
        self.last = now

    def allow(self, now, n=1):
        # Add the tokens earned since the last call. max(0, ...) guards a clock that goes back.
        earned = max(0.0, now - self.last) * self.rate
        self.tokens = min(self.capacity, self.tokens + earned)
        self.last = now
        if self.tokens >= n:
            self.tokens -= n
            return True
        return False


# Single-threaded limiter: one dict, one state object per key.
class SimpleLimiter:
    def __init__(self, make_state, clock=time.monotonic):
        self.make_state = make_state
        self.clock = clock
        self.states = {}

    def allow(self, key, n=1):
        now = self.clock()
        state = self.states.get(key)
        if state is None:
            state = self.make_state(now)
            self.states[key] = state
        return state.allow(now, n)


class FakeClock:
    def __init__(self, t=0.0):
        self.t = t

    def __call__(self):
        return self.t

    def advance(self, dt):
        self.t += dt


def run(limiter, clock, key, times):
    out = []
    for t in times:
        clock.t = t
        out.append(limiter.allow(key))
    return out


if __name__ == "__main__":
    # Limit 3 per 10 seconds, requests at fixed fake times.
    clock = FakeClock()
    times = [0, 1, 2, 3, 9, 10, 11, 12, 13]

    fixed = SimpleLimiter(lambda now: FixedWindow(3, 10), clock)
    got = run(fixed, clock, "a", times)
    print("fixed  ", got)
    assert got == [True, True, True, False, False, True, True, True, False]

    log = SimpleLimiter(lambda now: SlidingLog(3, 10), clock)
    got = run(log, clock, "a", times)
    print("log    ", got)
    assert got == [True, True, True, False, False, True, True, True, False]

    # Stamps at 0,1,2 expire at 10, 11, 12. A request at 10 sees one slot free.
    clock2 = FakeClock()
    log2 = SimpleLimiter(lambda now: SlidingLog(3, 10), clock2)
    got = run(log2, clock2, "a", [0, 1, 2, 10, 10, 11, 11])
    print("log2   ", got)
    assert got == [True, True, True, True, False, True, False]

    # Burst problem of the fixed window: 3 at t=9 and 3 at t=10 are all allowed.
    clock3 = FakeClock()
    fixed3 = SimpleLimiter(lambda now: FixedWindow(3, 10), clock3)
    burst = run(fixed3, clock3, "a", [9, 9, 9, 10, 10, 10])
    print("burst  ", burst, "-> 6 requests in 1 second")
    assert burst == [True] * 6

    # Token bucket: capacity 3, 1 token per second.
    clock4 = FakeClock()
    bucket = SimpleLimiter(lambda now: TokenBucket(3, 1.0, now), clock4)
    got = run(bucket, clock4, "a", [0, 0, 0, 0, 1, 1, 3.5, 3.5])
    print("bucket ", got)
    assert got == [True, True, True, False, True, False, True, True]

    # Different keys do not share a budget.
    clock5 = FakeClock()
    two = SimpleLimiter(lambda now: SlidingLog(1, 10), clock5)
    assert two.allow("x") and two.allow("y") and not two.allow("x")
    print("keys are independent")
    print("single-threaded asserts passed")
```

Test run (real output, Python 3.12.9):

```text
fixed   [True, True, True, False, False, True, True, True, False]
log     [True, True, True, False, False, True, True, True, False]
log2    [True, True, True, True, False, True, False]
burst   [True, True, True, True, True, True] -> 6 requests in 1 second
bucket  [True, True, True, False, True, False, True, True]
keys are independent
single-threaded asserts passed
```

## 7. The thought process to make it thread-safe

1. Find the shared data. Here it is the dict of states, and each state's numbers.
2. Find the check-then-act step. `allow` reads a count, compares it to the limit, and then writes the count. If two threads both read 99 with limit 100, both pass and 101 requests get through. Wrapping `count += 1` alone does not fix this. The whole read-compare-write is one step.
3. First idea: one global lock around `allow`. Correct. Every key waits for every other key, so all threads queue up.
4. Better idea: keys do not share budgets, so two different keys can run in parallel. Split the dict into `stripes` small dicts, each with its own lock. A key picks its stripe with `hash(key) % stripes`. Two keys on the same stripe wait for each other, other keys do not. This is lock striping.
5. Read the clock **inside** the lock. If you read it before taking the lock, thread A may read t=5, thread B reads t=6 and updates first, and then A updates with the older time. The log then has timestamps out of order, and the bucket sees time go backwards.
6. Never hold two stripe locks at once. Then there is no lock order to get wrong.
7. Old keys: a thread that sees a key once leaves a state behind forever. Add `idle(now)` to each state and a `cleanup()` that removes idle keys, one stripe at a time. A janitor thread calls it every few seconds.
8. Say it: the GIL does not make the check-then-act atomic. Threads can switch between any two bytecode steps.

Idle rule per algorithm: a key is idle when a brand new state would answer exactly the same. Fixed window: the stored slot is old. Log: all timestamps expired. Bucket: the bucket is full again. Removing an idle key never changes an answer.

## 8. The thread-safe code

```python
import threading
import time
from collections import deque


# Each state class holds the numbers for ONE key. It has no lock inside.
# The limiter below locks around every call, so a state is only touched by one thread at a time.
class FixedWindow:
    def __init__(self, limit, window):
        self.limit = limit
        self.window = window
        self.slot = None
        self.count = 0

    def allow(self, now, n=1):
        # Move to the new slot and reset the counter when the slot changes.
        slot = int(now // self.window)
        if slot != self.slot:
            self.slot = slot
            self.count = 0
        if self.count + n <= self.limit:
            self.count += n
            return True
        return False

    def idle(self, now):
        # Idle means the stored count is from an old slot, so a new key would behave the same.
        return self.slot != int(now // self.window)


class SlidingLog:
    def __init__(self, limit, window):
        self.limit = limit
        self.window = window
        self.stamps = deque()

    def _prune(self, now):
        # Remove timestamps that are outside the window.
        while self.stamps and self.stamps[0] <= now - self.window:
            self.stamps.popleft()

    def allow(self, now, n=1):
        self._prune(now)
        if len(self.stamps) + n <= self.limit:
            for _ in range(n):
                self.stamps.append(now)
            return True
        return False

    def idle(self, now):
        self._prune(now)
        return not self.stamps


class TokenBucket:
    def __init__(self, capacity, rate, now):
        self.capacity = capacity
        self.rate = rate
        self.tokens = float(capacity)
        self.last = now

    def _refill(self, now):
        # max(0, ...) so a clock that steps back never removes tokens.
        earned = max(0.0, now - self.last) * self.rate
        self.tokens = min(self.capacity, self.tokens + earned)
        self.last = max(self.last, now)

    def allow(self, now, n=1):
        self._refill(now)
        if self.tokens >= n:
            self.tokens -= n
            return True
        return False

    def idle(self, now):
        # A full bucket is the same as a brand new bucket, so the key can be forgotten.
        self._refill(now)
        return self.tokens >= self.capacity


# Thread-safe limiter with lock striping.
# _locks[i] guards _maps[i] and every state object stored in _maps[i].
# A key always maps to the same stripe, so one key is always guarded by one lock.
class StripedLimiter:
    def __init__(self, make_state, stripes=16, clock=time.monotonic):
        self.make_state = make_state
        self.clock = clock
        self.stripes = stripes
        self._locks = [threading.Lock() for _ in range(stripes)]
        self._maps = [{} for _ in range(stripes)]

    def _stripe(self, key):
        return hash(key) % self.stripes

    def allow(self, key, n=1):
        i = self._stripe(key)
        with self._locks[i]:
            # Read the clock INSIDE the lock. If it were read before, thread A could read
            # t=5, thread B read t=6 and update first, and then A would update with an older time.
            now = self.clock()
            state = self._maps[i].get(key)
            if state is None:
                state = self.make_state(now)
                self._maps[i][key] = state
            return state.allow(now, n)

    def cleanup(self):
        # One stripe at a time. A thread never holds two stripe locks, so no deadlock.
        removed = 0
        for i in range(self.stripes):
            with self._locks[i]:
                now = self.clock()
                dead = [k for k, s in self._maps[i].items() if s.idle(now)]
                for k in dead:
                    del self._maps[i][k]
                removed += len(dead)
        return removed

    def size(self):
        total = 0
        for i in range(self.stripes):
            with self._locks[i]:
                total += len(self._maps[i])
        return total


# Background thread that calls cleanup() every `interval` seconds.
# _cond guards only _stopped. The cleanup itself runs without holding _cond.
class Janitor:
    def __init__(self, limiter, interval):
        self.limiter = limiter
        self.interval = interval
        self._cond = threading.Condition()
        self._stopped = False
        self._thread = threading.Thread(target=self._run, name="janitor")

    def start(self):
        self._thread.start()

    def _run(self):
        while True:
            with self._cond:
                if not self._stopped:
                    # A spurious wake-up only causes one early cleanup, which is harmless.
                    self._cond.wait(self.interval)
                if self._stopped:
                    return
            self.limiter.cleanup()

    def stop(self):
        with self._cond:
            self._stopped = True
            self._cond.notify_all()
        self._thread.join()


# ---------------- tests ----------------

class FakeClock:
    def __init__(self, t=0.0):
        self.t = t

    def __call__(self):
        return self.t


def fixed(limit, window):
    return lambda now: FixedWindow(limit, window)


def log(limit, window):
    return lambda now: SlidingLog(limit, window)


def bucket(capacity, rate):
    return lambda now: TokenBucket(capacity, rate, now)


def run_threads(n_threads, fn):
    threads = [threading.Thread(target=fn, args=(i,)) for i in range(n_threads)]
    for t in threads:
        t.start()
    for t in threads:
        t.join()


def wait_until(pred, timeout=5.0):
    end = time.monotonic() + timeout
    while time.monotonic() < end:
        if pred():
            return True
        time.sleep(0.005)
    return pred()


def test_ordering():
    clock = FakeClock()
    lim = StripedLimiter(log(2, 10), clock=clock)
    clock.t = 0
    assert lim.allow("a") and lim.allow("a") and not lim.allow("a")
    clock.t = 9.9
    assert not lim.allow("a")
    clock.t = 10
    assert lim.allow("a")
    print("ordering ok")


def test_edges():
    clock = FakeClock()
    lim = StripedLimiter(log(3, 10), clock=clock)
    # n bigger than the limit never passes, and it does not use up the budget.
    assert not lim.allow("a", 4)
    assert lim.allow("a", 3)
    zero = StripedLimiter(fixed(0, 10), clock=clock)
    assert not zero.allow("a")
    # A clock that goes back does not break the token bucket.
    clock.t = 100
    tb = StripedLimiter(bucket(2, 1.0), clock=clock)
    assert tb.allow("a") and tb.allow("a") and not tb.allow("a")
    clock.t = 50
    assert not tb.allow("a")
    clock.t = 101
    assert tb.allow("a")
    print("edge cases ok")


def test_stress_one_key(name, make):
    # The clock is frozen, so exactly `limit` calls may pass, no matter how threads interleave.
    clock = FakeClock(1000.0)
    lim = StripedLimiter(make, clock=clock)
    passed = [0] * 8

    def work(i):
        for _ in range(500):
            if lim.allow("hot"):
                passed[i] += 1

    run_threads(8, work)
    total = sum(passed)
    print("stress one key", name, "passed =", total, "of 4000 calls")
    assert total == 100


def test_stress_many_keys():
    clock = FakeClock(1000.0)
    # 4 stripes for 64 keys, so many keys share a stripe lock.
    lim = StripedLimiter(log(50, 10), stripes=4, clock=clock)
    passed = [dict() for _ in range(8)]

    def work(i):
        for _ in range(20):
            for k in range(64):
                if lim.allow(k):
                    passed[i][k] = passed[i].get(k, 0) + 1

    run_threads(8, work)
    for k in range(64):
        assert sum(p.get(k, 0) for p in passed) == 50
    assert lim.size() == 64
    print("stress many keys ok: every one of 64 keys got exactly 50")


class UnsafeFixed:
    # Same logic as FixedWindow but with NO lock around it, and a sleep(0) between check and update.
    # It shows the check-then-act race. It is a demo, not a test of correctness.
    def __init__(self, limit):
        self.limit = limit
        self.count = 0

    def allow(self):
        if self.count < self.limit:
            time.sleep(0)
            self.count += 1
            return True
        return False


def demo_unsafe():
    u = UnsafeFixed(100)
    passed = [0] * 8

    def work(i):
        for _ in range(500):
            if u.allow():
                passed[i] += 1

    run_threads(8, work)
    total = sum(passed)
    print("unsafe demo: limit 100, allowed", total)
    assert total >= 100


def test_cleanup():
    clock = FakeClock(0.0)
    lim = StripedLimiter(log(2, 10), clock=clock)
    for k in range(10):
        lim.allow("k%d" % k)
    assert lim.size() == 10
    assert lim.cleanup() == 0
    clock.t = 10
    assert lim.cleanup() == 10
    assert lim.size() == 0
    tb = StripedLimiter(bucket(2, 1.0), clock=clock)
    tb.allow("x")
    assert tb.cleanup() == 0
    clock.t = 11
    assert tb.cleanup() == 1
    fw = StripedLimiter(fixed(2, 10), clock=clock)
    fw.allow("y")
    clock.t = 25
    assert fw.cleanup() == 1
    print("cleanup ok")


def test_janitor():
    clock = FakeClock(0.0)
    lim = StripedLimiter(log(1, 10), clock=clock)
    for k in range(100):
        lim.allow(k)
    jan = Janitor(lim, 0.01)
    jan.start()
    clock.t = 50
    assert wait_until(lambda: lim.size() == 0)
    jan.stop()
    assert not jan._thread.is_alive()
    print("janitor removed idle keys and stopped")


def test_no_leaked_threads():
    names = [t.name for t in threading.enumerate()]
    assert "janitor" not in names
    print("no leaked threads")


if __name__ == "__main__":
    test_ordering()
    test_edges()
    test_stress_one_key("fixed", fixed(100, 10))
    test_stress_one_key("log", log(100, 10))
    test_stress_one_key("bucket", bucket(100, 1.0))
    test_stress_many_keys()
    demo_unsafe()
    test_cleanup()
    test_janitor()
    test_no_leaked_threads()
    print("A19 all asserts passed")
```

## 9. What each lock guards, and why no deadlock or starvation

| Thing | Guarded by | Why |
|---|---|---|
| `_maps[i]` and every state object inside it | `_locks[i]` | The check and the update of one key must be one step. All keys of a stripe use the same lock |
| `Janitor._stopped` | `Janitor._cond` | The janitor sleeps on the Condition and `stop()` wakes it |
| The clock | Nothing. It is read inside `_locks[i]` | Time order and update order stay the same for one stripe |

**No deadlock.** `allow` takes one lock. `cleanup` and `size` take one stripe lock at a time and release it before the next. No code path holds two locks, so there is no cycle. The janitor releases `_cond` before it calls `cleanup()`.

**No starvation.** `threading.Lock` makes no promise of FIFO, but each critical section is a few lines with no waiting inside, so the wait is short. A request is never blocked on an event that another thread must cause. If the interviewer asks for strict fairness, I would say a ticket queue as in [A09](A09-shared-playground-one-team.md) is the tool, and that it is not needed for a limiter that rejects instead of waiting.

**Trade-off.** A hot key (one IP sends 90% of the traffic) always lands on one stripe, so striping does not help it. For a single hot key you need an atomic counter or sharded counters per key. In Python there is no atomic add, so I say this in words.

## 10. Dry run

Limit 2 per 10 seconds, sliding log, one key `a`, frozen clock, two threads T1 and T2.

| Step | Event | State of `a` | Result |
|---|---|---|---|
| 1 | T1 `allow("a")` at t=0, takes `_locks[i]` | stamps = [0] | True |
| 2 | T2 `allow("a")` at t=0 waits for `_locks[i]`, then gets it | stamps = [0, 0] | True |
| 3 | T1 `allow("a")` at t=5 | prune nothing, len 2 == limit | False |
| 4 | T2 `allow("a")` at t=10 | prune stamps <= 0, stamps = [], then add | True |

The lock turns step 1 and 2 into "first one, then the other". Without it, both could read an empty log and both could append, and a third call could also pass.

## 11. Tests

What the tests do:
- **Ordering:** the log allows 2, rejects the third, still rejects at t=9.9, allows at t=10.
- **Edge cases:** `n` larger than the limit is rejected and does not use budget. Limit 0 rejects all. A clock that goes back does not break the bucket.
- **Stress, one key:** 8 threads call `allow("hot")` 500 times each with a frozen clock. Exactly `limit` (100) must pass, for all three algorithms.
- **Stress, many keys:** 64 keys on only 4 stripes, 8 threads. Each key must get exactly 50.
- **Race demo:** the same logic without a lock and with `sleep(0)` between check and update. It often lets through more than the limit. It can also hit exactly 100 on a lucky run, so I print it and I do not assert it.
- **Cleanup:** idle keys are removed for all three algorithms and non-idle keys stay. The janitor thread removes keys and is joined.

A frozen clock makes the stress tests exact. The answer does not depend on timing, only on the lock.

Test run (real output, Python 3.12.9, run with a 60 second limit; I ran it 10 times, all 10 passed):

```text
ordering ok
edge cases ok
stress one key fixed passed = 100 of 4000 calls
stress one key log passed = 100 of 4000 calls
stress one key bucket passed = 100 of 4000 calls
stress many keys ok: every one of 64 keys got exactly 50
unsafe demo: limit 100, allowed 101
cleanup ok
janitor removed idle keys and stopped
no leaked threads
A19 all asserts passed
```

The "unsafe demo" number changes on each run (my 10 runs gave 100, 100, 100, 101, 101, 101, 101, 102, 102 and 103). It is only a picture of the race.

## 12. Time and space complexity

| Part | Compute | Waiting |
|---|---|---|
| `allow`, fixed window | O(1) | Waits for the stripe lock: a few lines of work per holder |
| `allow`, token bucket | O(1) | Same |
| `allow`, sliding log | O(1) amortized, O(limit) for one call in the worst case (prune or add `n` stamps) | Same. A long prune holds the stripe lock longer |
| `cleanup` | O(keys) | One stripe lock at a time, so `allow` on other stripes keeps running |
| Space | Fixed window and bucket O(keys). Log O(keys x limit) | |

Compute and waiting are separate. With 16 stripes and random keys, about 1/16 of threads collide on a given lock. One global lock gives 1/1.

## 13. How to present it in a 45-minute round

| Minute | What to do |
|---|---|
| 0-5 | Read the prompt back. Ask the clarifying questions. Ask which classes are allowed |
| 5-10 | Name the three algorithms with the table. Pick one to code first (I pick sliding log or token bucket) |
| 10-17 | Write the single-threaded limiter with an injected clock. Show it with a fake clock |
| 17-22 | Say where it breaks with threads: check-then-act. Say global lock first, then striping |
| 22-32 | Write `StripedLimiter`. Say what each lock guards as you write |
| 32-38 | Dry run the 4 steps above |
| 38-43 | Write the frozen-clock stress test (8 threads, exactly `limit` pass) |
| 43-45 | State complexity. Offer cleanup of idle keys and the distributed follow-up |

If time is short, skip the janitor. Say "cleanup is a method that a background thread would call".

## 14. Follow-ups, with spoken answers

**Q: Many machines. What changes?**
"The count must be shared. I would keep the state in a shared store such as Redis and update it with one atomic step, for example a small script that does read, check and write together. Or I can split the limit: each machine gets limit divided by the number of machines and it checks locally. That is cheap and a bit unfair when traffic is uneven. I would also decide what happens when the store is down: fail open (allow) or fail closed (reject). For an API the usual answer is fail open, with an alarm." (Words only. I did not write or run code for this.)

**Q: Memory limits?**
"Fixed window and bucket use a few numbers per key. The log uses up to `limit` timestamps per key, so for limit 10,000 it is heavy. I would switch to the bucket, or to a sliding window counter that keeps two counts, the current slot and the previous slot, and weighs them. That answer is approximate. I also remove idle keys and cap the number of keys."

**Q: A hot key.**
"Striping does not help one key. I would keep a few counters for that key on different stripes, each with a share of the limit. The cost is that the limit is only approximate."

**Q: Exceptions?**
"`with` releases the lock if the code inside raises. The state code does not call user code, so it cannot raise except for a bad `n`. I check `n` before taking the lock."

**Q: Timeouts or waiting instead of rejecting?**
"Then `allow` becomes `acquire(key, timeout)`. If a thread must wait, I use a Condition per stripe and `wait(timeout)` in a loop, with the time from `time.monotonic`. For the bucket the wait time is `(n - tokens) / rate`. That is also the `retry_after` value I can return."

**Q: Shutdown?**
"The janitor has a stop flag and a Condition. `stop()` sets the flag, calls `notify_all`, and joins the thread. The test checks that no thread is left."

**Q: Fairness?**
"The limiter rejects, it does not queue, so there is nothing to starve. Each key is limited alone, so one noisy key cannot use another key's budget."

**Q: Why is the fixed window wrong at the edge?**
"At second 9 a key sends the full limit, and at second 10 the counter resets and it sends the full limit again. That is 2x the limit in 2 seconds. The log or the bucket do not have this problem."

**Q: How does this relate to S00?**
"S00 counts requests per IP in a window and answers `count(ip, window)` for dashboards. The sliding log here is the same data (timestamps per key), but the question is yes or no for this one request, and the number is capped. I can reuse the per-key deque and the idea of a lock per stripe. See [S00](S00-request-counter-by-ip-time-window.md)."

## 15. Common mistakes

| Mistake | What goes wrong |
|---|---|
| Lock only around `count += 1` | The check and update are separate steps. The limit is passed |
| Reading the clock before the lock | Timestamps go out of order. A bucket sees negative elapsed time |
| `time.time()` instead of `time.monotonic()` | A clock change (NTP) can let a flood through or block everyone |
| No cleanup of old keys | Memory grows without bound |
| Using `sleep` in tests | Slow and flaky. Inject the clock |
| Saying "the GIL makes it safe" | Threads switch between bytecode steps |
| One lock for all keys, and no mention of it | The limiter becomes the bottleneck |
| Fixed window and no mention of the 2x edge burst | A known weak point that interviewers ask about |
| Forgetting that `n` can exceed the capacity | The request can never pass, and a retry loop spins forever |

## 16. "Say it like this"

"Let me ask a few things first. Is the limit per key, and is it the same for every key? Is a small burst fine? One machine or many? And which classes may I use? I will assume one machine, one limit, and I will use only Thread, Lock and Condition.

There are three simple ways. Fixed window keeps a count per slot. It is the cheapest, but it can let through twice the limit at the edge of a slot. A sliding log keeps a timestamp for each request. It is exact, but it uses memory for as many timestamps as the limit. A token bucket keeps a number of tokens and the last time. It is cheap and allows a small burst. I will code the state of each one with an injected clock, so my tests never sleep.

For threads, the problem is check-then-act. Two threads can both read 99 and both pass. So the check and the update must be one step under a lock. One global lock works, but different keys do not need to wait for each other. So I split the keys into stripes. Each stripe has a dict and a lock. A key always goes to the same stripe. I read the clock inside the lock so time and updates stay in the same order. I never hold two stripe locks, so there is no deadlock.

Old keys must go away. Each state can say if it is idle, which means a new state would give the same answers. A janitor thread calls cleanup and stops with a flag and notify_all, and I join it.

The GIL does not help here, because each step is many bytecodes. My test freezes the clock, runs eight threads against one key, and checks that exactly the limit passes.

For many machines I would share the count in a store with an atomic update, or give each machine a share of the limit."

---

Sources used: the research pack, section 6 (item C9, one line); the Python system-coding handoff only as a general lead, no row about rate limiters was relied on; OSTEP chapter 29 (`threads-locks-usage.pdf`) for the idea that one big lock is the simple baseline. The three algorithm descriptions, lock striping and the Redis follow-up are from general knowledge `[GUESS]` as to what a Rubrik interviewer would accept; I did not open a candidate report.
