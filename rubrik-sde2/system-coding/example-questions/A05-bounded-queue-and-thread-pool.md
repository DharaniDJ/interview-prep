# A05: Bounded blocking queue, then a thread pool

Family: queues and pools. Source: pack System Coding bank, row A5, and practice spec 1. Difficulty in the pack: **Hard** ("most-named prompt; sometimes no built-in libraries at all"). Tier: **1** (item 4).

Back to the [questions index](00-index.md). Related: [A08 submit work, block until complete](A08-submit-work-block-until-complete.md), [A01 dependency job scheduler](A01-dependency-job-scheduler.md), [lesson: condition variables](../lessons/2-concurrency/05-condition-variables.md), [lesson: thread pools and shutdown](../lessons/2-concurrency/12-thread-pools-and-shutdown.md).

Source: the research pack lists this as Tier 1 item 4 and bank item A5: bounded thread-safe queue plus thread-pool executor, with exception, timeout and thread-reclaim follow-ups. It is called "the most-named prompt", and some reports say no built-in libraries at all. Practice spec 1 in the pack gives the tests. All of that is from your pack, section "System Coding bank" and "Practice spec 1".

## 1. The prompt

"Build a bounded blocking queue. Then build a thread pool on top of it. `submit` gives back a future. Handle exceptions, timeouts, and shutdown."

You may not use `queue.Queue` or `concurrent.futures`. Ask the interviewer which classes are allowed. In this file we use only `threading.Thread`, `threading.Lock`, `threading.Condition`, `collections.deque`, and `time.monotonic`.

## 2. What the interviewer tests

| They watch for | Why |
|---|---|
| `while` around every `wait` | A thread can wake up and the state is still wrong. |
| One lock for the queue state | Two locks make deadlock and missed wake-ups easy. |
| `close()` wakes everyone | Else consumers sleep forever at shutdown. |
| Exceptions travel to the caller | A silent dead worker is the classic bug. |
| Clean shutdown, joined threads | "No leaked threads" is in the spec. |
| You say what each lock guards | It shows you think in invariants. |

## 3. Clarifying questions (with the default I would use)

| Question | Default answer |
|---|---|
| Can I use `queue.Queue` / `concurrent.futures`? | No. Build from Lock and Condition. |
| What does `put` do when full? | Block. Also offer a timeout. |
| What does `get` do when empty? | Block. Return `None` only when closed and drained. |
| Can items be `None`? | No. `None` is our "closed" signal. |
| What happens to queued work on shutdown? | Default: finish it (drain). Option `wait=False`: cancel it. |
| What if `submit` is called after shutdown? | Raise an error. |
| Do waiting producers need to be fair? | Nice to have. FIFO by ticket. |
| One process, many threads? | Yes. |

## 4. Assumptions

- Python 3.12. CPython has a GIL, but the GIL does not make multi-step updates atomic. `if len(items) < cap: items.append(x)` can still interleave between two threads. So we lock.
- Tasks are short or I/O bound. CPU-bound Python work would not run in parallel.
- Task functions may raise any exception.
- The pack's practice spec 1 uses "45 min + 15 review". The real round length is not in the pack, so I plan for 45 minutes `[GUESS]`.

## 5. The API

```text
BoundedBlockingQueue(capacity)
  put(item, timeout=None)   blocks while full; raises QueueClosed / Timeout
  get(timeout=None)         blocks while empty; None only when closed AND drained
  close()                   no more puts; wakes everyone
  drain()                   take out everything still queued (for shutdown(wait=False))

Future
  result(timeout=None)      waits; re-raises the task's exception; Timeout if late
  done()

ThreadPool(workers, queue_size)
  ThreadPool(workers, queue_size, min_workers=None, idle_timeout=None)
  submit(fn, *args, timeout=None) -> Future     blocks if the queue is full
  shutdown(wait=True)       wait=True drains queued work, then joins workers
                            wait=False cancels queued work and returns at once (no join)
                            safe to call twice, and from inside a worker
  live_workers()            how many worker threads are still alive
```

## 6. The single-threaded version

### Brute force

A `deque` and a size check. `put` returns `False` when full. `get` returns `None` when empty. There is no waiting, because nobody else can change the queue.

```python
from collections import deque


# Single-threaded bounded queue: a deque plus a capacity check.
class BoundedQueue:
    def __init__(self, capacity):
        if capacity <= 0:
            raise ValueError("capacity must be > 0")
        self._cap = capacity
        self._items = deque()

    # Returns False instead of blocking when full.
    def put(self, item):
        if len(self._items) >= self._cap:
            return False
        self._items.append(item)
        return True

    # Returns None when empty.
    def get(self):
        return self._items.popleft() if self._items else None


if __name__ == "__main__":
    q = BoundedQueue(2)
    assert q.put(1) and q.put(2)
    assert q.put(3) is False
    assert q.get() == 1 and q.get() == 2 and q.get() is None
    print("single-threaded OK")
```

Test run:

```text
single-threaded OK
```

### Better, still single-threaded

The better version does not return `False`. It must *wait*. In one thread, waiting forever means a hang. So blocking only makes sense with more than one thread. This is the signal to add a lock and a condition.

## 7. Thought process: make it thread-safe

1. What is shared? `_items`, `_closed`. So one lock must guard both.
2. What does a thread wait for? "Not full" (producers) and "not empty or closed" (consumers). Both depend on the same state, so I use one `Condition` on one lock.
3. Why `while`, not `if`? After `wait` returns, another thread may have taken the slot. Check again. OSTEP says the same: use a `while` loop with condition variables ([OSTEP threads-cv](https://pages.cs.wisc.edu/~remzi/OSTEP/threads-cv.pdf), I opened it).
4. Who wakes whom? `put` wakes consumers. `get` wakes producers. I use `notify_all` for safety. It costs some extra wake-ups. It is simple and correct. Two conditions (`not_full`, `not_empty`) on the same lock is the cheaper upgrade.
5. Close: set `_closed`, `notify_all`. A consumer that wakes sees `_closed` and no items, so it returns `None`.
6. Pool: workers loop on `get()`. `None` means "go home".
7. Future: its own lock and condition. The worker stores the result or the exception. The caller waits on it.
8. Exceptions: the worker catches everything, stores it in the future, and keeps living. `result()` re-raises it.
9. Fairness (stretch): a producer takes a ticket number. It may only insert when its ticket is first in line.

## 8. The thread-safe code

```python
import threading
import time
from collections import deque


class QueueClosed(Exception):
    pass


class Timeout(Exception):
    pass


# Bounded blocking queue. One Lock inside one Condition guards _items,
# _closed and the ticket line. All waits are in while loops.
class BoundedBlockingQueue:
    def __init__(self, capacity):
        if capacity <= 0:
            raise ValueError("capacity must be > 0")
        self._cap = capacity
        self._items = deque()
        self._closed = False
        self._cond = threading.Condition(threading.Lock())
        # Fair put: producers take a ticket and go in ticket order.
        self._next_ticket = 0
        self._put_line = deque()

    # Block while full. Raise QueueClosed if closed. Raise Timeout if late.
    def put(self, item, timeout=None):
        deadline = None if timeout is None else time.monotonic() + timeout
        with self._cond:
            ticket = self._next_ticket
            self._next_ticket += 1
            self._put_line.append(ticket)
            try:
                while True:
                    if self._closed:
                        raise QueueClosed("queue closed")
                    if self._put_line[0] == ticket and len(self._items) < self._cap:
                        break
                    if not self._wait(deadline):
                        raise Timeout("put timed out")
                self._items.append(item)
            finally:
                # Leave the line on success, close or timeout.
                self._put_line.remove(ticket)
                # Wake the next producer and any consumer.
                self._cond.notify_all()

    # Block while empty. Return None only when closed AND drained.
    def get(self, timeout=None):
        deadline = None if timeout is None else time.monotonic() + timeout
        with self._cond:
            while not self._items:
                if self._closed:
                    return None
                if not self._wait(deadline):
                    raise Timeout("get timed out")
            item = self._items.popleft()
            self._cond.notify_all()
            return item

    # Stop new puts. Wake every waiter. Queued items can still be taken.
    def close(self):
        with self._cond:
            self._closed = True
            self._cond.notify_all()

    # Remove and return everything still queued (used by shutdown(wait=False)).
    def drain(self):
        with self._cond:
            items = list(self._items)
            self._items.clear()
            self._cond.notify_all()
            return items

    def __len__(self):
        with self._cond:
            return len(self._items)

    # Call with the lock held. False means the deadline passed.
    def _wait(self, deadline):
        if deadline is None:
            self._cond.wait()
            return True
        remaining = deadline - time.monotonic()
        if remaining <= 0:
            return False
        self._cond.wait(remaining)
        return True


# Our own Future. Lock + Condition guard _done, _result, _exc.
class Future:
    def __init__(self):
        self._cond = threading.Condition(threading.Lock())
        self._done = False
        self._result = None
        self._exc = None

    def _set(self, result=None, exc=None):
        with self._cond:
            self._result, self._exc, self._done = result, exc, True
            self._cond.notify_all()

    def done(self):
        with self._cond:
            return self._done

    # Wait for the task. Re-raise the task's exception in the caller.
    def result(self, timeout=None):
        deadline = None if timeout is None else time.monotonic() + timeout
        with self._cond:
            while not self._done:
                if deadline is None:
                    self._cond.wait()
                else:
                    remaining = deadline - time.monotonic()
                    if remaining <= 0:
                        raise Timeout("result timed out")
                    self._cond.wait(remaining)
            if self._exc is not None:
                raise self._exc
            return self._result


class PoolShutdown(Exception):
    pass


class ThreadPool:
    # workers = most threads. min_workers = how few we shrink to when idle.
    # idle_timeout = seconds a worker waits for work before it may exit.
    def __init__(self, workers, queue_size=100, min_workers=None, idle_timeout=None):
        self._q = BoundedBlockingQueue(queue_size)
        # _lock guards _accepting and _alive.
        self._lock = threading.Lock()
        self._accepting = True
        self._min = workers if min_workers is None else min_workers
        self._idle_timeout = idle_timeout
        self._alive = workers
        self._threads = [
            threading.Thread(target=self._run, name=f"pool-{i}")
            for i in range(workers)
        ]
        for t in self._threads:
            t.start()

    # Worker loop: get() returns None only when closed and drained.
    def _run(self):
        while True:
            try:
                job = self._q.get(timeout=self._idle_timeout)
            except Timeout:
                # Idle too long: leave if we are above the minimum.
                with self._lock:
                    if self._alive > self._min:
                        self._alive -= 1
                        return
                continue
            if job is None:
                return
            fn, args, fut = job
            # A bad task must not kill the worker.
            try:
                fut._set(result=fn(*args))
            except BaseException as e:
                fut._set(exc=e)

    def live_workers(self):
        return sum(1 for t in self._threads if t.is_alive())

    # Blocks if the queue is full. Rejects after shutdown.
    # The _accepting check gives a fast, clear error. The queue's own
    # QueueClosed covers the race where shutdown happens right after this check.
    def submit(self, fn, *args, timeout=None):
        with self._lock:
            if not self._accepting:
                raise PoolShutdown("pool is shut down")
        fut = Future()
        try:
            self._q.put((fn, args, fut), timeout=timeout)
        except QueueClosed:
            raise PoolShutdown("pool is shut down")
        return fut

    # wait=True: drain queued work, then join all workers.
    # wait=False: cancel queued work and return at once; running tasks finish alone.
    # Safe to call twice, and safe to call from inside a worker.
    def shutdown(self, wait=True):
        with self._lock:
            self._accepting = False
        if not wait:
            for _, _, fut in self._q.drain():
                fut._set(exc=PoolShutdown("cancelled"))
        self._q.close()
        if wait:
            me = threading.current_thread()
            # Join outside any lock. A thread cannot join itself.
            for t in self._threads:
                if t is not me:
                    t.join()


def pool_threads():
    return [t for t in threading.enumerate() if t.name.startswith("pool-")]


if __name__ == "__main__":
    # 1. FIFO order.
    q = BoundedBlockingQueue(3)
    for i in range(3):
        q.put(i)
    assert [q.get(), q.get(), q.get()] == [0, 1, 2]

    # 2. put blocks when full.
    q = BoundedBlockingQueue(1)
    q.put("a")
    started, finished = [], []

    def producer():
        started.append(1)
        q.put("b")
        finished.append(1)

    t = threading.Thread(target=producer)
    t.start()
    time.sleep(0.2)
    assert started and not finished, "put should still be blocked"
    assert q.get() == "a"
    t.join(2)
    assert finished and q.get() == "b"

    # 3. get blocks when empty.
    q = BoundedBlockingQueue(1)
    got = []
    t = threading.Thread(target=lambda: got.append(q.get()))
    t.start()
    time.sleep(0.2)
    assert not got
    q.put("x")
    t.join(2)
    assert got == ["x"]

    # 4. close wakes all waiters; get returns None only when drained.
    q = BoundedBlockingQueue(2)
    q.put(1)
    q.close()
    assert q.get() == 1 and q.get() is None
    q = BoundedBlockingQueue(2)
    res = []
    ts = [threading.Thread(target=lambda: res.append(q.get())) for _ in range(5)]
    for x in ts:
        x.start()
    time.sleep(0.2)
    q.close()
    for x in ts:
        x.join(2)
    assert res == [None] * 5
    try:
        q.put(1)
        assert False
    except QueueClosed:
        pass

    # 5. timeouts.
    q = BoundedBlockingQueue(1)
    try:
        q.get(timeout=0.1)
        assert False
    except Timeout:
        pass
    q.put(1)
    try:
        q.put(2, timeout=0.1)
        assert False
    except Timeout:
        pass

    # 6. pool results, exception propagation, worker survives.
    pool = ThreadPool(3, queue_size=4)
    futs = [pool.submit(lambda x: x * x, i) for i in range(10)]
    assert [f.result(5) for f in futs] == [i * i for i in range(10)]

    def boom():
        raise ValueError("bad task")

    f = pool.submit(boom)
    try:
        f.result(5)
        assert False
    except ValueError as e:
        assert str(e) == "bad task"
    assert pool.submit(lambda: "still alive").result(5) == "still alive"

    # 7. result timeout.
    slow = pool.submit(time.sleep, 0.5)
    try:
        slow.result(timeout=0.05)
        assert False
    except Timeout:
        pass

    # 8. shutdown drains queued work, rejects new, joins workers.
    done = []
    for i in range(6):
        pool.submit(lambda i=i: (time.sleep(0.02), done.append(i)))
    pool.shutdown()
    assert sorted(done) == list(range(6)), done
    try:
        pool.submit(lambda: 1)
        assert False
    except PoolShutdown:
        pass
    assert pool_threads() == [], pool_threads()

    # 9. shutdown(wait=False) cancels queued work and returns at once.
    pool = ThreadPool(1, queue_size=10)
    started = []
    first = pool.submit(lambda: (started.append(1), time.sleep(0.5)))
    queued = [pool.submit(lambda: 1) for _ in range(3)]
    while not started:
        time.sleep(0.01)
    t0 = time.monotonic()
    pool.shutdown(wait=False)
    assert time.monotonic() - t0 < 0.2, "wait=False must not join"
    first.result(5)
    cancelled = 0
    for fu in queued:
        try:
            fu.result(5)
        except PoolShutdown:
            cancelled += 1
    assert cancelled == 3
    # A later shutdown() joins the worker, so no thread leaks.
    pool.shutdown()
    assert pool_threads() == []

    # 10. blocking submit: queue_size 1, one slow worker, submit waits.
    pool = ThreadPool(1, queue_size=1)
    pool.submit(time.sleep, 0.3)
    pool.submit(time.sleep, 0.0)
    t0 = time.monotonic()
    pool.submit(lambda: 1).result(5)
    assert time.monotonic() - t0 > 0.05
    pool.shutdown()

    # 12. Fairness: producers on a full queue go in the order they arrived.
    q = BoundedBlockingQueue(1)
    q.put("x")
    ps = []
    for k in range(5):
        p = threading.Thread(target=q.put, args=(k,))
        p.start()
        ps.append(p)
        time.sleep(0.05)
    order = [q.get() for _ in range(6)]
    for p in ps:
        p.join(2)
    assert order == ["x", 0, 1, 2, 3, 4], order

    # 13. A producer that times out leaves the line. Those behind it still finish.
    q = BoundedBlockingQueue(1)
    q.put("x")
    outcome = {}

    def timed_put(k, timeout):
        try:
            q.put(k, timeout=timeout)
            outcome[k] = "ok"
        except Timeout:
            outcome[k] = "timeout"

    ps = []
    for k in range(5):
        p = threading.Thread(target=timed_put, args=(k, 0.1 if k == 2 else None))
        p.start()
        ps.append(p)
        time.sleep(0.03)
    time.sleep(0.2)
    got = [q.get() for _ in range(5)]
    for p in ps:
        p.join(2)
    assert outcome[2] == "timeout" and got == ["x", 0, 1, 3, 4], (outcome, got)

    # 14. A task waits for a child task in a 1-thread pool: it can never finish.
    pool = ThreadPool(1)

    def parent():
        return pool.submit(lambda: 1).result(timeout=0.3)

    try:
        pool.submit(parent).result(5)
        assert False
    except Timeout:
        pass
    pool.shutdown()

    # 15. shutdown() called from inside a worker does not raise.
    pool = ThreadPool(2)
    pool.submit(pool.shutdown).result(5)
    pool.shutdown()
    assert pool_threads() == []

    # 16. Reclaim: 4 idle workers shrink to 1. Work still runs after that.
    pool = ThreadPool(4, min_workers=1, idle_timeout=0.1)
    assert pool.live_workers() == 4
    time.sleep(0.5)
    assert pool.live_workers() == 1, pool.live_workers()
    assert pool.submit(lambda: "still works").result(5) == "still works"
    pool.shutdown()
    assert pool_threads() == []

    # 17. stress: 4 producers x 4 consumers, 2000 items, none lost or duplicated.
    q = BoundedBlockingQueue(8)
    out, out_lock = [], threading.Lock()

    def prod(base):
        for i in range(500):
            q.put(base + i)

    def cons():
        while True:
            v = q.get()
            if v is None:
                return
            with out_lock:
                out.append(v)

    ps = [threading.Thread(target=prod, args=(k * 1000,)) for k in range(4)]
    cs = [threading.Thread(target=cons) for _ in range(4)]
    for x in ps + cs:
        x.start()
    for x in ps:
        x.join()
    q.close()
    for x in cs:
        x.join()
    expected = sorted(k * 1000 + i for k in range(4) for i in range(500))
    assert sorted(out) == expected
    print("A05 all tests passed; leaked pool threads:", len(pool_threads()))
```

## 9. What each lock guards, and why no deadlock or starvation

| Lock | Guards | Held while |
|---|---|---|
| `BoundedBlockingQueue._cond` | `_items`, `_closed`, `_next_ticket`, `_put_line` | the short check and update; released inside `wait` |
| `Future._cond` | `_done`, `_result`, `_exc` | setting or reading the result |
| `ThreadPool._lock` | `_accepting` | one flag check |

**No deadlock.** No code holds two locks at once. (Waiting on a child task in the same small pool is a different, logical deadlock. See follow-ups.) A worker runs `fn` with no lock held. `shutdown` joins workers with no lock held. Deadlock needs a cycle of waits. There is no cycle.

**No lost wake-up.** Every state change happens under the lock, and is followed by `notify_all`. Waiters re-check in a `while`.

**Starvation.** Producers go in ticket order (FIFO), so a producer cannot be overtaken forever. Consumers are not ordered. `[GUESS]` In practice the OS wakes them roughly in turn. If the interviewer asks, add a ticket line for consumers the same way.

**Why `submit` checks twice.** `_accepting` gives a fast, clear error. `QueueClosed` covers the small gap where `shutdown` runs right after that check. Both are needed for the race, so I keep both.

**Worker count.** `_alive` is guarded by `ThreadPool._lock`. Only the reclaim code reads and writes it.

**One trap I fixed (and tested, see tests 12 and 13).** A producer that times out or sees `close` must leave the ticket line, or the producers behind it wait forever. The `finally` block does it.

## 10. Dry run

Capacity 1, one producer P, one consumer C.

| Step | State | What happens |
|---|---|---|
| 1 | items=[] | P `put("a")`: ticket 0 is first, there is room. items=["a"]. notify_all. |
| 2 | items=["a"] | P `put("b")`: ticket 1 is first but queue is full. P waits. |
| 3 | items=["a"] | C `get()`: takes "a". items=[]. notify_all. |
| 4 | items=[] | P wakes, `while` re-checks: first and room. P appends "b". |
| 5 | closed | C `get()` gets "b". Then `close()`. Next `get()` sees empty and closed, returns `None`. |

## 11. Tests (real output)

What the script checks, in order:

| # | Test | Spec 1 item |
|---|---|---|
| 1 | items come out in the order they went in | FIFO |
| 2 | second `put` stays blocked until a `get` | put blocks when full |
| 3 | `get` stays blocked until a `put` | get blocks when empty |
| 4 | `close` wakes 5 sleeping consumers; they get `None`; `put` raises | close wakes all waiters; None only when closed and drained |
| 5 | `get` / `put` timeouts | timeouts |
| 6 | 10 results, exception re-raised, the worker still works after a failed task | pool results, exception propagation |
| 7 | `result(timeout)` raises `Timeout` | timeouts |
| 8 | `shutdown()` finishes 6 queued tasks, rejects new work, no `pool-*` threads left | shutdown drains and rejects; no leaked threads |
| 9 | `shutdown(wait=False)` cancels 3 queued tasks and returns in under 0.2 s while a task still runs; a later `shutdown()` joins the worker | stretch goal |
| 10 | `submit` blocks when the queue is full | stretch: blocking submit |
| 12 | 5 producers on a full queue, 50 ms apart: items come out in arrival order | fairness (stretch) |
| 13 | a producer that times out leaves the line; the ones behind it still finish | fairness trap |
| 14 | a task that waits for its own child in a 1-thread pool times out (it can never finish) | nested submit |
| 15 | `shutdown()` called from inside a worker does not raise | self-shutdown |
| 16 | 4 idle workers shrink to 1 after the idle timeout; work still runs | thread reclaim |
| 17 | 4 producers, 4 consumers, 2000 items, none lost or doubled | concurrent stress |

Test run:

```text
A05 all tests passed; leaked pool threads: 0
```

Stretch goals covered: `shutdown(wait=False)`, blocking `submit` (with a timeout), fairness (ticket line for producers, tests 12 and 13). Extra follow-ups with code: thread reclaim (test 16), nested submit (test 14), shutdown from a worker (test 15).

## 12. Complexity

| Operation | Compute | Waiting |
|---|---|---|
| `put`, `get` | O(1) amortized for the deque work. `put` also does `_put_line.remove(ticket)`, which is O(P) for P waiting producers, since the ticket is usually at the front it is close to O(1). | Unbounded: waits until space or items exist. |
| `close` | O(1) | none |
| `submit` | O(1) | blocks when the queue is full |
| `shutdown` | O(W) joins for W workers | waits for running tasks |
| Space | O(capacity) items, O(W) threads | |

Keep these two apart: a method can do O(1) work and still wait a long time for a lock or a slot.

## 13. How to present in a 45-minute round

| Minutes | What you do |
|---|---|
| 0-5 | Read the prompt. Ask the clarifying questions above. Ask which classes are allowed. |
| 5-10 | Write the API on the board. Say the invariants: `0 <= len <= capacity`; after close, no new items. |
| 10-15 | Single-threaded deque version. Say why blocking needs threads. |
| 15-27 | Add Lock + Condition. `put`, `get`, `close` with `while` loops. Say what the lock guards. |
| 27-38 | Future and ThreadPool. Worker loop. Exceptions. `shutdown` with join. |
| 38-43 | Run the tests: FIFO, blocking, close, exception, shutdown. Trace one interleaving. |
| 43-45 | Follow-ups: timeouts, `wait=False`, fairness, a bigger pool. |

If time is short: skip the ticket fairness and the timeouts. Say you would add them and how.

## 14. Follow-ups with spoken answers

**Exceptions in tasks.** "The worker catches `BaseException`, stores it in the future, and goes on. `result()` raises it again in the caller's thread. The worker does not die, so the pool does not shrink."

**Timeouts.** "I compute a deadline with `time.monotonic()`. Each wait uses the time that is left. I use monotonic time because wall-clock time can jump."

**Thread reclaim.** The pack and the handoff say "reclaiming threads" and give no more. I read it two ways `[GUESS]`: (1) after shutdown, every thread is joined, none leaks; (2) an idle pool shrinks. Ask the interviewer. Both are in the code. For (1): `shutdown` closes the queue, workers see `None` and return, and I `join` each one with no lock held. For (2): a worker calls `get(timeout=idle_timeout)`. If it times out and more than `min_workers` are alive, it lowers `_alive` under `_lock` and returns. Test 16 shows 4 workers become 1. Python cannot kill a stuck thread, so a runaway task is a real limit. Then use `join(timeout)` and report which thread is stuck.

**`shutdown(wait=False)`.** "It cancels queued tasks, closes the queue, and returns at once. It does not join. Running tasks finish alone. Their futures still get a result. To be sure no thread is left, call `shutdown()` later. It is safe to call twice."

**A task that waits for a child task in the same pool.** "With one worker, the parent holds the only worker and waits for a child that sits in the queue. Nobody can run it. That is a deadlock. Test 14 shows it as a timeout. Fix: do not wait on a child inside the same pool. Or run the child inline in the parent, or use a second pool."

**`shutdown()` called from inside a worker.** "A thread cannot join itself, so `join` would raise `RuntimeError`. I skip the current thread in the join loop. Test 15 checks it."

**A full queue and a task that submits.** "If every worker is blocked in `submit` on a full queue, nobody takes work out, so it blocks forever. Use `submit(timeout=...)` for nested submits, or a bigger queue for them."

**Scale.** "One lock is a bottleneck with many cores. I would shard into several queues, or use one queue per worker with work stealing. In CPython, CPU-bound work needs processes anyway."

**Memory limits.** "The bound on the queue is the memory limit. Without it, a fast producer fills memory. Blocking `put` is back-pressure. For a hard limit on bytes, count item size, not item count."

**Fairness.** "Producers use a ticket line, so it is FIFO. For consumers, same idea. The cost is a bit more waking, because everyone re-checks."

**Shutdown with running tasks.** "`wait=True` drains. `wait=False` cancels queued tasks: their futures get an error. Running tasks finish, because we cannot stop a thread."

**Why not `notify` instead of `notify_all`?** "With one condition for two kinds of waiters, `notify` can wake the wrong kind and the right one sleeps on. That is a lost wake-up. `notify_all` is safe. Two conditions allow `notify`."

**Is `queue.Queue` fine in real work?** "Yes. In production I would use it. In this round we build it, to show we understand it."

## 15. Common mistakes

- `if` instead of `while` around `wait`.
- `notify` before the state change, or without holding the lock.
- `close` that does not wake waiters, so shutdown hangs.
- Worker dies on an exception and the pool silently shrinks.
- `join` while holding the pool lock (deadlock if a task needs the lock).
- Returning `None` while items are still queued after close.
- Using `time.time()` for timeouts.
- Forgetting to leave the ticket line on timeout.
- `shutdown(wait=False)` that still joins every worker (it then blocks until running tasks end).
- Waiting for a child task inside the same small pool.
- Calling `shutdown()` from a worker and joining that same worker.
- Saying "the GIL makes it safe". It does not make multi-step updates atomic.

## 16. Say it like this

"First I ask which classes I can use. I will use only Lock, Condition and a deque.

The queue has two shared things: the items and a closed flag. One lock guards both. Producers wait while the queue is full. Consumers wait while it is empty. I always wait in a while loop, because the state may change before I run again.

Close sets the flag and wakes everyone. A consumer returns None only when the queue is closed and empty. So no work is lost.

The pool is workers that loop on get. A task runs outside any lock. If it fails, the worker stores the exception in the future and keeps going. result() raises it again for the caller.

Shutdown stops new submits, closes the queue, and joins every worker. That drains the queued work. With wait equals false, I cancel the queued work and return at once, without joining.

There is no deadlock, because no code holds two locks. For tests I check order, blocking, close, exceptions, shutdown, and a stress run with four producers and four consumers."

## 17. Sources and notes

- Pack: tiers, bank A5, practice spec 1 (from your SDE2 research pack, which I opened). All seven tests of spec 1 and its three stretch goals are in the script.
- [OSTEP threads-cv](https://pages.cs.wisc.edu/~remzi/OSTEP/threads-cv.pdf): `while` with condition variables; hold the lock when signaling. Opened.
- The code was run on Python 3.12.9. Timing numbers may differ on your machine.
