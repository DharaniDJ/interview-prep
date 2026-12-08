# 10. Building primitives from scratch (Lock + Condition only)

**OSTEP chapters:** 30 [Condition Variables](https://pages.cs.wisc.edu/~remzi/OSTEP/threads-cv.pdf), 31 [Semaphores](https://pages.cs.wisc.edu/~remzi/OSTEP/threads-sema.pdf) (the Zemaphore, reader-writer lock, barrier and rendezvous homework in [threads-sema homework](https://github.com/remzi-arpacidusseau/ostep-homework/tree/master/threads-sema)), and the Monitors appendix [threads-monitors](https://pages.cs.wisc.edu/~remzi/OSTEP/threads-monitors.pdf).
**Prev:** [09-monitors-and-python-mapping](09-monitors-and-python-mapping.md) | **Next:** [11-cas-lock-free-and-aba](11-cas-lock-free-and-aba.md)

## 1. The idea in plain words

The Rubrik prompts say: use the basic thread construct, no libraries. The SDE2 research pack says to build primitives from scratch: lock-guarded queue, thread pool, condition variable, semaphore, reader-writer lock, and to expect concurrent collections to be banned. **Ask the interviewer which classes are allowed.** Then assume you have only `threading.Thread`, `threading.Lock`, `threading.Condition`, `collections.deque`, `heapq` and `time.monotonic`.

Every primitive below follows **one recipe**:

1. Write down the **state** (a few variables).
2. Write down the **invariant** (what must always be true) and which **lock guards** the state.
3. For every method, ask: "Can this call proceed now?" If not, `while not can_proceed: cond.wait()`.
4. After every change that may let someone proceed, `notify` or `notify_all`.
5. Solve **single-threaded first** (just the state changes), then add the lock and waits.

| Primitive | State | Waits when | Notifies when |
|---|---|---|---|
| Semaphore | `permits` | `permits < n` | `release` |
| Event | `flag` | `not flag` | `set` |
| CountDownLatch | `count` | `count > 0` | count hits 0 |
| Barrier | `waiting`, `generation` | round not full | last thread arrives |
| Reader-writer lock | `readers`, `writer`, `waiting_writers` | writer active, or reader/writer active | a lock is released |
| Bounded queue | `items`, `closed` | full (put) / empty (get) | after put / get / close |
| Future | `done`, `result`, `error` | `not done` | `set_result`, `set_exception` |

## 2. Real-life analogy

A **toolbox** you build yourself: a hammer (lock), a bell (condition), and from them a door-counter (semaphore), a starting gun (event), a countdown (latch), a "wait for all runners at the line" (barrier), a library desk with many readers or one editor (reader-writer lock), a conveyor belt (bounded queue), and a claim ticket for an order still being cooked (future).

## 3. Diagram: the Mesa recipe

```text
with cond:                        # one lock for the state
    while not can_proceed():      # a wake-up is only a hint
        cond.wait()               # releases the lock while asleep
    change_state()                # still under the lock
    cond.notify_all()             # tell others the state changed
```

Reader-writer states:

```text
 idle --acquire_read--> readers=n>0 --last release_read--> idle
 idle --acquire_write-> writer=True --release_write------> idle
 waiting_writers>0 blocks NEW readers (writer preference)
```

## 4. The OSTEP C idea in a few lines

OSTEP's **Zemaphore** (ch 31) is exactly our Semaphore: a lock, a condition and a value.

```c
void Zem_wait(Zem_t *s) {
    Mutex_lock(&s->lock);
    while (s->value <= 0)
        Cond_wait(&s->cond, &s->lock);
    s->value--;
    Mutex_unlock(&s->lock);
}
void Zem_post(Zem_t *s) {
    Mutex_lock(&s->lock);
    s->value++;
    Cond_signal(&s->cond);
    Mutex_unlock(&s->lock);
}
```

(Shape as in the book; I wrote this from the chapter's description, not copied.) OSTEP also gives the **reader-writer lock** with two semaphores and says it can starve writers, and a **barrier** and **rendezvous** as homework.

## 5. Build 1: Semaphore (with timeout)

Invariant: `_permits >= 0`. `_cond`'s lock guards `_permits`. Timeout uses `time.monotonic()` so a clock change cannot break it.

File: `semaphore.py`

```python
import threading
import time


# Semaphore from Lock + Condition. _cond's lock guards _permits.
# Invariant: _permits >= 0. A thread that gets a permit "owns" one unit until it calls release().
class Semaphore:
    def __init__(self, permits=0):
        if permits < 0:
            raise ValueError("permits must be >= 0")
        self._cond = threading.Condition()
        self._permits = permits

    # timeout=None waits forever. Returns True if a permit was taken, False on timeout.
    def acquire(self, n=1, timeout=None):
        if n <= 0:
            raise ValueError("n must be > 0")
        deadline = None if timeout is None else time.monotonic() + timeout
        with self._cond:
            while self._permits < n:
                if deadline is None:
                    self._cond.wait()
                else:
                    left = deadline - time.monotonic()
                    if left <= 0:
                        return False
                    self._cond.wait(left)
            self._permits -= n
            return True

    def try_acquire(self, n=1):
        if n <= 0:
            raise ValueError("n must be > 0")
        with self._cond:
            if self._permits < n:
                return False
            self._permits -= n
            return True

    def release(self, n=1):
        with self._cond:
            self._permits += n
            # waiters may want different n, so wake all and let each re-check
            self._cond.notify_all()

    def available(self):
        with self._cond:
            return self._permits


if __name__ == "__main__":
    s = Semaphore(2)
    assert s.try_acquire() and s.try_acquire() and not s.try_acquire()
    t0 = time.monotonic()
    assert s.acquire(timeout=0.1) is False
    assert time.monotonic() - t0 >= 0.09
    s.release(3)
    assert s.available() == 3 and s.acquire(2) and s.available() == 1
    try:
        s.acquire(0)
        raise AssertionError("expected ValueError")
    except ValueError:
        pass

    # at most 3 threads inside at once
    sem = Semaphore(3)
    g = threading.Lock()
    st = {"in": 0, "peak": 0}

    def work():
        sem.acquire()
        with g:
            st["in"] += 1
            st["peak"] = max(st["peak"], st["in"])
        time.sleep(0.01)
        with g:
            st["in"] -= 1
        sem.release()

    ts = [threading.Thread(target=work) for _ in range(12)]
    for t in ts: t.start()
    for t in ts: t.join()
    assert st["peak"] <= 3 and sem.available() == 3
    print("ok")
```

Test run (`python3 semaphore.py`, Python 3.12.9, exit code 0):

```text
ok
```

Notes: `n <= 0` is rejected. There is **no fairness**: a request for a big `n` can wait forever behind a stream of small requests, and `acquire(n)` for an `n` bigger than any permit count that will ever exist hangs (use a timeout). Say so, then offer the FIFO version below. `release(n)` uses `notify_all` because waiters may ask for different `n`. The timeout loop recomputes `left` after every wake-up. Complexity: O(1) per call (plus waiting).

### Build 1b: fair (FIFO) semaphore

Each request takes a ticket and goes into a queue. A request proceeds only when it is **first in line and** enough permits exist. So a big request cannot be overtaken forever. The price: while the big request waits, small requests wait too, even if permits are free (strict FIFO). The test starts `big(5)`, `small1`, `small2` one at a time, releases 2 permits (nobody may move), then releases more (big first).

File: `fair_semaphore.py`

```python
import threading
import time
from collections import deque


# Fair (FIFO) semaphore: requests are served strictly in arrival order, so a big request
# cannot wait forever behind a stream of small ones.
# _cond's lock guards _permits, _queue and _next. Invariant: _permits >= 0.
class FairSemaphore:
    def __init__(self, permits=0):
        if permits < 0:
            raise ValueError("permits must be >= 0")
        self._cond = threading.Condition()
        self._permits = permits
        # ticket numbers of waiting requests, oldest first
        self._queue = deque()
        self._next = 0

    def acquire(self, n=1):
        if n <= 0:
            raise ValueError("n must be > 0")
        with self._cond:
            me = self._next
            self._next += 1
            self._queue.append(me)
            # I go only when I am first in line AND enough permits exist
            while self._queue[0] != me or self._permits < n:
                self._cond.wait()
            self._queue.popleft()
            self._permits -= n
            # the next in line may be able to go now
            self._cond.notify_all()

    def release(self, n=1):
        with self._cond:
            self._permits += n
            self._cond.notify_all()

    # for tests only
    def waiting(self):
        with self._cond:
            return len(self._queue)


def wait_until(pred, limit=5.0):
    end = time.monotonic() + limit
    while not pred():
        if time.monotonic() > end:
            raise AssertionError("timeout")
        time.sleep(0.001)


if __name__ == "__main__":
    s = FairSemaphore(0)
    order = []
    g = threading.Lock()

    def want(name, n):
        s.acquire(n)
        with g:
            order.append(name)

    # a big request arrives first, two small ones after it
    ts = []
    for i, (name, n) in enumerate([("big", 5), ("small1", 1), ("small2", 1)]):
        t = threading.Thread(target=want, args=(name, n))
        t.start()
        ts.append(t)
        wait_until(lambda i=i: s.waiting() == i + 1)
    # 2 permits: enough for a small one, but the big one is first, so nobody moves (strict FIFO)
    s.release(2)
    wait_until(lambda: s.waiting() == 3)
    with g:
        assert order == []
    # 3 more permits: the big one goes, then the smalls
    s.release(3 + 2)
    for t in ts:
        t.join()
    assert order[0] == "big" and sorted(order) == ["big", "small1", "small2"]
    print("order:", order)
    print("ok")
```

Test run (`python3 fair_semaphore.py`, Python 3.12.9, exit code 0):

```text
order: ['big', 'small1', 'small2']
ok
```

The "nobody moved" check right after `release(2)` is **weak**: it can pass because the threads have not woken up yet. The strong check is the final order, where `big` comes first and the smalls come after it.

## 6. Build 2 and 3: Event and CountDownLatch

An **Event** is a flag that stays set (many waiters, all released). A **CountDownLatch** is a one-shot gate: wait until N things have finished. `Condition.wait_for(pred, timeout)` does the while loop and the timeout maths for us. If the interviewer wants a hand-written loop, use the pattern from the Semaphore.

File: `event_latch.py`

```python
import threading


# Event: a flag that stays set. Many threads can wait for it. _cond's lock guards _flag.
class Event:
    def __init__(self):
        self._cond = threading.Condition()
        self._flag = False

    def set(self):
        with self._cond:
            self._flag = True
            self._cond.notify_all()

    def clear(self):
        with self._cond:
            self._flag = False

    def is_set(self):
        with self._cond:
            return self._flag

    def wait(self, timeout=None):
        with self._cond:
            # wait_for does the while-loop and the monotonic timeout maths for us
            return self._cond.wait_for(lambda: self._flag, timeout)


# CountDownLatch: starts at N. count_down() lowers it. wait() returns when it reaches 0. One shot.
class CountDownLatch:
    def __init__(self, count):
        if count < 0:
            raise ValueError("count must be >= 0")
        self._cond = threading.Condition()
        self._count = count

    def count_down(self):
        with self._cond:
            if self._count > 0:
                self._count -= 1
                if self._count == 0:
                    self._cond.notify_all()

    def wait(self, timeout=None):
        with self._cond:
            return self._cond.wait_for(lambda: self._count == 0, timeout)

    def count(self):
        with self._cond:
            return self._count


if __name__ == "__main__":
    e = Event()
    assert e.wait(timeout=0.05) is False
    woke = []
    ts = [threading.Thread(target=lambda: woke.append(e.wait(timeout=5))) for _ in range(5)]
    for t in ts: t.start()
    e.set()
    for t in ts: t.join()
    # every waiter, early or late, sees the flag
    assert woke == [True] * 5 and e.wait(0) is True
    e.clear()
    assert e.is_set() is False

    latch = CountDownLatch(3)
    done = []

    def worker(i):
        done.append(i)
        latch.count_down()

    ws = [threading.Thread(target=worker, args=(i,)) for i in range(3)]
    for t in ws: t.start()
    assert latch.wait(timeout=5) is True
    for t in ws: t.join()
    assert sorted(done) == [0, 1, 2] and latch.count() == 0
    # extra count_down calls do nothing
    latch.count_down()
    assert latch.count() == 0
    print("ok")
```

Test run (`python3 event_latch.py`, Python 3.12.9, exit code 0):

```text
ok
```

Worked numbers: `CountDownLatch(3)`. Workers call `count_down` three times: 3 -> 2 -> 1 -> 0, and on the last call `notify_all` wakes the waiter. A fourth call does nothing.

## 7. Build 4: reusable Barrier

N threads must all arrive before any can continue. A simple counter fails on reuse: a fast thread can come back for round 2 while a slow thread has not yet left round 1. The fix is a **generation number**: waiters wait for the generation to change, not for "count == N".

File: `barrier.py`

```python
import threading


class BrokenBarrier(Exception):
    pass


# Reusable barrier: N threads must arrive before any can go. Uses a "generation" number so that
# a fast thread that loops around and arrives again does not mix with the previous round.
# _cond's lock guards _waiting, _generation, _broken.
class Barrier:
    def __init__(self, parties):
        if parties < 1:
            raise ValueError("parties must be >= 1")
        self._parties = parties
        self._cond = threading.Condition()
        self._waiting = 0
        self._generation = 0
        self._broken = False

    # returns the arrival index 0..parties-1; the last one to arrive gets parties-1
    def wait(self):
        with self._cond:
            if self._broken:
                raise BrokenBarrier()
            gen = self._generation
            index = self._waiting
            self._waiting += 1
            if self._waiting == self._parties:
                # last one in: open the gate and start a new round
                self._waiting = 0
                self._generation += 1
                self._cond.notify_all()
                return index
            while gen == self._generation and not self._broken:
                self._cond.wait()
            if self._broken:
                raise BrokenBarrier()
            return index

    def abort(self):
        with self._cond:
            self._broken = True
            self._cond.notify_all()


if __name__ == "__main__":
    N, ROUNDS = 4, 5
    b = Barrier(N)
    g = threading.Lock()
    # rounds[r] = how many threads finished phase r. Nobody may start phase r+1 before all N finished r.
    rounds = [0] * ROUNDS
    bad = []

    def worker():
        for r in range(ROUNDS):
            with g:
                rounds[r] += 1
            b.wait()
            with g:
                if rounds[r] != N:
                    bad.append(r)

    ts = [threading.Thread(target=worker) for _ in range(N)]
    for t in ts: t.start()
    for t in ts: t.join()
    assert bad == [] and rounds == [N] * ROUNDS

    # abort wakes waiters with an error instead of leaving them stuck
    b2 = Barrier(3)
    errs = []

    def waiter():
        try:
            b2.wait()
        except BrokenBarrier:
            errs.append(1)

    w = threading.Thread(target=waiter); w.start()
    b2.abort(); w.join()
    assert errs == [1]
    print("ok")
```

Test run (`python3 barrier.py`, Python 3.12.9, exit code 0):

```text
ok
```

Python's own barrier has `timeout`, `reset` and `abort`. This one has `abort` but no `timeout` and no `reset`. If asked, add `timeout` first (a timed wait that breaks the barrier). Worked numbers: `Barrier(4)`, thread arrivals get index 0, 1, 2, then 3. The 4th (last) one resets `waiting = 0`, bumps `generation`, and `notify_all`. The first three see `gen != generation` and leave. The test runs 4 threads for 5 rounds and checks no thread starts phase r+1 before all 4 finished phase r.

## 8. Build 5: reader-writer lock

Rules: many readers **or** one writer. This is a top Rubrik prompt ([A04-reader-writer-lock](../../example-questions/A04-reader-writer-lock.md)) and is also the primitive inside [A03-search-insert-delete-exclusion](../../example-questions/A03-search-insert-delete-exclusion.md).

Policy choices, say them aloud:

| Policy | New reader when a writer is waiting | Risk |
|---|---|---|
| Reader preference | Enters | Writers can starve. |
| **Writer preference** (this build) | Waits | Readers can wait longer; no writer starvation from a steady stream of readers. |
| Fair (FIFO) | Waits in line | More code. |

Invariant: `writer` implies `readers == 0`; at most one writer. `_cond`'s lock guards all three fields.

File: `rwlock.py`

```python
import threading
import time


# Reader-writer lock with WRITER PREFERENCE: new readers wait if a writer is active OR waiting.
# _cond's lock guards _readers, _writer, _waiting_writers, _waiting_readers.
# Invariant: (_writer is True) implies _readers == 0. Never two writers.
class RWLock:
    def __init__(self):
        self._cond = threading.Condition()
        self._readers = 0
        self._writer = False
        self._waiting_writers = 0
        self._waiting_readers = 0

    def acquire_read(self):
        with self._cond:
            # a waiting writer blocks new readers, so writers cannot starve
            self._waiting_readers += 1
            try:
                while self._writer or self._waiting_writers > 0:
                    self._cond.wait()
            finally:
                self._waiting_readers -= 1
            self._readers += 1

    # non-blocking read: False if a writer is active or waiting
    def try_acquire_read(self):
        with self._cond:
            if self._writer or self._waiting_writers > 0:
                return False
            self._readers += 1
            return True

    def release_read(self):
        with self._cond:
            if self._readers == 0:
                raise RuntimeError("release_read without acquire_read")
            self._readers -= 1
            if self._readers == 0:
                # only a writer can be waiting on "no readers"
                self._cond.notify_all()

    def acquire_write(self):
        with self._cond:
            self._waiting_writers += 1
            try:
                while self._writer or self._readers > 0:
                    self._cond.wait()
            finally:
                self._waiting_writers -= 1
            self._writer = True

    def release_write(self):
        with self._cond:
            if not self._writer:
                raise RuntimeError("release_write without acquire_write")
            self._writer = False
            # readers and writers may both be waiting: wake all, they re-check
            self._cond.notify_all()

    # for tests only: how many writers are queued right now
    def waiting_writers(self):
        with self._cond:
            return self._waiting_writers

    # for tests only: how many readers are blocked right now
    def waiting_readers(self):
        with self._cond:
            return self._waiting_readers


def wait_until(pred, limit=5.0):
    # poll with a deadline (time.monotonic), never a guessed sleep
    end = time.monotonic() + limit
    while not pred():
        if time.monotonic() > end:
            raise AssertionError("timeout")
        time.sleep(0.001)


if __name__ == "__main__":
    # scenario: R1 active, W1 arrives and waits, R2 arrives. R2 must wait for W1 (writer preference).
    rw = RWLock()
    log = []
    log_lock = threading.Lock()

    def note(x):
        with log_lock:
            log.append(x)

    # R1 is in
    rw.acquire_read()

    def w1():
        rw.acquire_write(); note("W1 in"); rw.release_write(); note("W1 out")

    def r2():
        rw.acquire_read(); note("R2 in"); rw.release_read()

    tw = threading.Thread(target=w1); tw.start()
    # W1 is really queued
    wait_until(lambda: rw.waiting_writers() == 1)
    tr = threading.Thread(target=r2); tr.start()
    # handshake: R2 is registered as BLOCKED inside acquire_read (no guessed sleep)
    wait_until(lambda: rw.waiting_readers() == 1)
    # R1 holds, W1 waits, R2 is blocked: nobody has entered yet
    with log_lock:
        assert log == []
    # a nested read by R1 itself would block here too, because W1 is queued
    assert rw.try_acquire_read() is False
    # R1 leaves: W1 goes first
    rw.release_read()
    tw.join(); tr.join()
    assert log == ["W1 in", "W1 out", "R2 in"]

    # stress: readers see a consistent pair, writers keep a == b
    state = {"a": 0, "b": 0}
    errors = []

    def writer():
        for _ in range(200):
            rw.acquire_write()
            state["a"] += 1
            time.sleep(0)
            state["b"] += 1
            rw.release_write()

    def reader():
        for _ in range(200):
            rw.acquire_read()
            if state["a"] != state["b"]:
                errors.append((state["a"], state["b"]))
            rw.release_read()

    ts = [threading.Thread(target=writer) for _ in range(3)] + [threading.Thread(target=reader) for _ in range(5)]
    for t in ts: t.start()
    for t in ts: t.join()
    assert errors == [] and state["a"] == state["b"] == 600
    print("ok")
```

Test run (`python3 rwlock.py`, Python 3.12.9, exit code 0):

```text
ok
```

The test `R1 active, W1 waiting, R2 arrives` checks that R2 enters **after** W1, with no guessed sleep. It waits until W1 is registered in `waiting_writers()`, then starts R2 and waits until R2 is registered in `waiting_readers()` (blocked inside `acquire_read`). At that moment R1 holds, W1 waits and R2 is blocked, and the log is still empty. This proves both claims in the table: a waiting writer blocks new readers (readers can wait longer), and the writer goes before the reader that came later. The final order and the stress run (3 writers, 5 readers, `a == b` always) are the other checks. `try_acquire_read()` returns `False` in that state, which is the nested-read trap in the follow-ups below. Both waits use a `time.monotonic` deadline.

Complexity: all operations O(1). `notify_all` on release is simple and correct; a more exact design keeps separate conditions for readers and writers.

## 9. Build 6: bounded blocking queue with `close` and timeouts

Same as lesson [05](05-condition-variables.md), plus timeouts and a `Closed` error. This is the base of [A05-bounded-queue-and-thread-pool](../../example-questions/A05-bounded-queue-and-thread-pool.md).

File: `bounded_queue.py`

```python
import threading
import time
from collections import deque


class Closed(Exception):
    pass


# Bounded blocking queue with timeouts and close().
# _lock guards _items and _closed. Two conditions share that one lock.
class BoundedQueue:
    def __init__(self, capacity):
        if capacity < 1:
            raise ValueError("capacity must be >= 1")
        self._cap = capacity
        self._lock = threading.Lock()
        self._not_full = threading.Condition(self._lock)
        self._not_empty = threading.Condition(self._lock)
        self._items = deque()
        self._closed = False

    # returns True if added, False on timeout; raises Closed if the queue is closed
    def put(self, x, timeout=None):
        with self._lock:
            ok = self._not_full.wait_for(lambda: len(self._items) < self._cap or self._closed, timeout)
            if self._closed:
                raise Closed()
            if not ok:
                return False
            self._items.append(x)
            self._not_empty.notify()
            return True

    # returns (True, item), (False, None) on timeout; raises Closed when closed AND empty
    def get(self, timeout=None):
        with self._lock:
            ok = self._not_empty.wait_for(lambda: self._items or self._closed, timeout)
            if self._items:
                x = self._items.popleft()
                self._not_full.notify()
                return True, x
            if self._closed:
                raise Closed()
            return False, None

    def close(self):
        with self._lock:
            self._closed = True
            self._not_empty.notify_all()
            self._not_full.notify_all()

    def size(self):
        with self._lock:
            return len(self._items)


if __name__ == "__main__":
    q = BoundedQueue(2)
    assert q.put(1) and q.put(2)
    t0 = time.monotonic()
    # full: times out
    assert q.put(3, timeout=0.1) is False
    assert time.monotonic() - t0 >= 0.09
    assert q.get() == (True, 1)
    q2 = BoundedQueue(1)
    # empty: times out
    assert q2.get(timeout=0.05) == (False, None)

    # many producers and consumers; close() lets consumers drain then stop
    q = BoundedQueue(4)
    got, g = [], threading.Lock()

    def prod(k):
        for i in range(100):
            q.put((k, i))

    def cons():
        mine = []
        while True:
            try:
                ok, x = q.get()
            except Closed:
                break
            mine.append(x)
        with g:
            got.extend(mine)

    ps = [threading.Thread(target=prod, args=(k,)) for k in range(3)]
    cs = [threading.Thread(target=cons) for _ in range(3)]
    for t in ps + cs: t.start()
    for t in ps: t.join()
    q.close()
    for t in cs: t.join()
    assert len(got) == 300 and len(set(got)) == 300
    try:
        q.put(1)
        raise AssertionError("expected Closed")
    except Closed:
        pass
    print("ok")
```

Test run (`python3 bounded_queue.py`, Python 3.12.9, exit code 0):

```text
ok
```

## 10. Build 7: Future

A Future is a box that is empty now and filled later. Rule: **store the value, set `done` and notify, all in one critical section** (`with cond:`). Then a waiter cannot see `done` without the value, because it must re-take the lock before it re-checks the predicate. The task runs **outside** the Future's lock. If you set `done` in one `with` block and store the value in a second one, the lock is free in between and a waiter can read an empty box. Keep the habit anyway: value first. The script below proves this with a forced schedule:

File: `future_bug.py`

```python
import threading


# BROKEN on purpose. set_result uses TWO critical sections: done first, value second.
# Between them the lock is free, so a waiter can wake, see done=True and read an empty box.
class BrokenFuture:
    def __init__(self):
        self._cond = threading.Condition()
        self._done = False
        self._result = None

    # `between` runs in the gap, to force the bad schedule every time
    def set_result(self, value, between=lambda: None):
        with self._cond:
            self._done = True
            self._cond.notify_all()
        between()
        with self._cond:
            self._result = value

    def result(self):
        with self._cond:
            self._cond.wait_for(lambda: self._done)
            return self._result


# GOOD: value, done and notify all happen in ONE critical section. A waiter must re-take the lock
# before it re-checks the predicate, so it can never see "done" without the value.
class GoodFuture:
    def __init__(self):
        self._cond = threading.Condition()
        self._done = False
        self._result = None

    def set_result(self, value):
        with self._cond:
            self._result = value
            self._done = True
            self._cond.notify_all()

    def result(self):
        with self._cond:
            self._cond.wait_for(lambda: self._done)
            return self._result


if __name__ == "__main__":
    f = BrokenFuture()
    seen = []
    t = threading.Thread(target=lambda: seen.append(f.result()))
    t.start()
    # in the gap, let the waiter finish before the value is stored
    f.set_result(42, between=lambda: t.join(timeout=5))
    # the waiter saw done=True and an empty box
    assert seen == [None]

    g = GoodFuture()
    seen2 = []
    t2 = threading.Thread(target=lambda: seen2.append(g.result()))
    t2.start()
    g.set_result(42)
    t2.join(timeout=5)
    assert seen2 == [42]
    print("broken saw:", seen, "| good saw:", seen2)
    print("ok")
```

Test run (`python3 future_bug.py`, Python 3.12.9, exit code 0):

```text
broken saw: [None] | good saw: [42]
ok
```

The timeout error is `FutureTimeout`, a subclass of the built-in `TimeoutError` (lesson [12](12-thread-pools-and-shutdown.md) uses the same name).

File: `future.py`

```python
import threading


class FutureTimeout(TimeoutError):
    pass


# Future: a box that is empty now and filled later by another thread.
# _cond's lock guards _done, _result, _error. Order matters: store the value, THEN set _done, THEN notify.
class Future:
    def __init__(self):
        self._cond = threading.Condition()
        self._done = False
        self._result = None
        self._error = None

    def set_result(self, value):
        with self._cond:
            if self._done:
                raise RuntimeError("already completed")
            self._result = value
            self._done = True
            # many threads may call result(), so wake all
            self._cond.notify_all()

    def set_exception(self, err):
        with self._cond:
            if self._done:
                raise RuntimeError("already completed")
            self._error = err
            self._done = True
            self._cond.notify_all()

    def done(self):
        with self._cond:
            return self._done

    def result(self, timeout=None):
        with self._cond:
            if not self._cond.wait_for(lambda: self._done, timeout):
                raise FutureTimeout("not done in time")
            if self._error is not None:
                raise self._error
            return self._result


def run_in_thread(fn, *args):
    f = Future()

    def body():
        # the task runs OUTSIDE the future's lock
        try:
            f.set_result(fn(*args))
        except BaseException as e:
            f.set_exception(e)

    t = threading.Thread(target=body)
    t.start()
    return f, t


if __name__ == "__main__":
    f, t = run_in_thread(lambda a, b: a + b, 2, 3)
    assert f.result(timeout=5) == 5 and f.done()
    # asking again after completion returns at once
    assert f.result() == 5
    t.join()

    # exception is stored and re-raised in the caller
    def boom():
        raise KeyError("x")

    f2, t2 = run_in_thread(boom)
    try:
        f2.result(timeout=5)
        raise AssertionError("expected KeyError")
    except KeyError:
        pass
    t2.join()

    # timeout on a Future nobody completes
    f3 = Future()
    try:
        f3.result(timeout=0.05)
        raise AssertionError("expected timeout")
    except FutureTimeout:
        pass

    # three threads wait on the same future; one set_result wakes all
    f4 = Future()
    seen, g = [], threading.Lock()

    def waiter():
        v = f4.result(timeout=5)
        with g:
            seen.append(v)

    ws = [threading.Thread(target=waiter) for _ in range(3)]
    for w in ws: w.start()
    f4.set_result("hi")
    for w in ws: w.join()
    assert seen == ["hi"] * 3
    try:
        f4.set_result("again")
        raise AssertionError("expected RuntimeError")
    except RuntimeError:
        pass
    print("ok")
```

Test run (`python3 future.py`, Python 3.12.9, exit code 0):

```text
ok
```

The Future is used again in the thread pool (lesson [12](12-thread-pools-and-shutdown.md)) and in [A08-submit-work-block-until-complete](../../example-questions/A08-submit-work-block-until-complete.md).

## 11. Common mistakes

| Mistake | Fix |
|---|---|
| `if` instead of `while` | `while` or `wait_for`. |
| Forgetting `notify` after a state change | Every change that may enable a waiter must notify. |
| `notify()` where waiters differ | `notify_all()`. |
| Barrier with only a counter | Add a generation. |
| Reader-writer where `acquire_write` forgets `waiting_writers -= 1` when interrupted | Use `try/finally` around the wait. |
| `release_read` called without a matching acquire | Check and raise. |
| Timeout maths with `time.time()` | Use `time.monotonic()`. |
| Running the task under the Future's or pool's lock | The task may block, and everything stalls. |
| Testing with `sleep(0.05)` to "make sure" a thread is waiting | Poll a state method with a deadline, or use a handshake. |

## 12. How it shows up in the interview

**Question files:** [A04-reader-writer-lock](../../example-questions/A04-reader-writer-lock.md), [A03-search-insert-delete-exclusion](../../example-questions/A03-search-insert-delete-exclusion.md), [A05-bounded-queue-and-thread-pool](../../example-questions/A05-bounded-queue-and-thread-pool.md), [A08-submit-work-block-until-complete](../../example-questions/A08-submit-work-block-until-complete.md), [A13-single-reader-many-writers-pipeline](../../example-questions/A13-single-reader-many-writers-pipeline.md), [A09-shared-playground-one-team](../../example-questions/A09-shared-playground-one-team.md).

### OA-style MCQs

**Q1.** A barrier is reused for round 2 while a slow thread is still leaving round 1. A counter-only barrier:
A) works  B) can let a fast thread pass round 2 early or hang the slow one  C) deadlocks always  D) is faster
**Answer: B.** Use a generation number.

**Q2.** Reader-writer lock, writer preference. R1 holds read, W1 waits, R2 arrives. Who goes next?
A) R2 enters now  B) R2 waits until W1 is done  C) R2 and W1 enter together  D) R1 is cancelled
**Answer: B.**

**Q3.** `set_result` does `with cond: _done = True; notify_all()`, then in a **second** `with cond:` block stores the value. Bug?
A) none  B) a waiter can wake and read an unset value  C) deadlock  D) starvation
**Answer: B.** The lock is free between the two blocks. (With all three steps in one block there is no bug; value first is still the habit.)

**Q4.** Why does `Semaphore.release(n)` call `notify_all`?
A) it is faster  B) waiters may need different amounts  C) Python requires it  D) to release the lock
**Answer: B.**

**Q5.** `CountDownLatch(3)`, but only 2 threads ever call `count_down`. `wait()` with no timeout:
A) returns  B) blocks forever  C) raises  D) returns False
**Answer: B.** That is why you pass a timeout in real code.

### Likely follow-ups

- "Why `notify_all` in the reader-writer lock?" Readers and writers wait for different predicates.
- "Can writers starve? Can readers?" Under writer preference, readers can wait while writers keep arriving. Say it, then offer a fair FIFO queue of tickets if asked.
- "Can a writer upgrade, or a reader acquire write while holding read?" Not in this lock. It would deadlock (a reader waiting for readers to leave, including itself). Say so.
- "Why can a reader that asks for read again deadlock under writer preference?" Thread A holds read. Writer W queues. A asks for read again and waits behind W. W waits for A to leave. Nobody moves. The test shows `try_acquire_read()` returns `False` in that state. Fix: remember which threads hold read (by thread id) and let them in, or use reader preference.
- "Make the lock re-entrant." Track the owner thread id and a hold count; ask first if the interviewer wants it.
- "Test it." Final-state asserts (counts, order), handshakes through conditions, `join(timeout)` and an `is_alive()` check. A single green run does not prove thread safety.

## 13. Say it like this

> "I will build each primitive from one lock and one condition. First I write the state and the invariant, and say what the lock guards. Each method waits in a while loop for its condition, changes the state, and notifies. For the reader-writer lock I pick writer preference: a reader waits if a writer is active or waiting. For a reusable barrier I use a generation number. For a Future I store the result, set done, then notify all. I measure time with `time.monotonic`. I will test with final counts and joins that have a timeout, not with sleep."
