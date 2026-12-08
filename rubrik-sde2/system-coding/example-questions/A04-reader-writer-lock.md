# A04: Reader-writer lock

Family: exclusion and reader-writer. Language: Python 3.12. This is practice spec 2 in the pack (section 11): "Many readers or one writer, never both, with writer preference so a steady stream of readers cannot starve a waiting writer. Context managers for both modes, released even on exception; releasing a lock you do not hold raises an error. Stretch: timed try-acquire, a fair FIFO lock, re-entrant reads for the same thread." The pack's bank (section 4) lists A4 as "Reader-writer lock: implement it and handle the various cases."

Related files: [A03](A03-search-insert-delete-exclusion.md) (three modes), [A09](A09-shared-playground-one-team.md), [A10](A10-resource-allocation-facility.md), [A05 bounded queue](A05-bounded-queue-and-thread-pool.md). Lessons: [03-locks](../lessons/2-concurrency/03-locks.md), [05-condition-variables](../lessons/2-concurrency/05-condition-variables.md), [06-semaphores](../lessons/2-concurrency/06-semaphores.md), [10-building-primitives-from-scratch](../lessons/2-concurrency/10-building-primitives-from-scratch.md).

## 1. The prompt

> Build a reader-writer lock. Many readers may hold it together. A writer holds it alone. A reader and a writer never hold it together. Give `with lock.read():` and `with lock.write():`. If a thread releases a lock it does not hold, raise an error. Handle the cases: what if a writer is waiting and a new reader arrives?

## 2. What the interviewer tests

| They watch for | Why |
|---|---|
| State: reader count, writer flag, waiting-writer count | Can you model it? |
| `Condition` and `while` loops | Basic correctness. |
| You pick a policy and say why | Reader preference starves writers. Writer preference can starve readers. |
| `notify_all` after the last reader and after a writer | Missed wakeups are the classic bug. |
| Release in `finally` (context manager) | Exceptions must not leave the lock held. |
| Tests with real threads | They ask "how do you know it works?" |
| Timeouts clean up their waiting state | The hard follow-up. |

## 3. Clarifying questions to ask (with default answers)

| Question | Default |
|---|---|
| Which classes are allowed? | Only `Thread`, `Lock`, `Condition` (I ask first). |
| Which policy? | Start with reader preference (simplest), then switch to writer preference, then offer fair FIFO. |
| Re-entrant? | No at first. A thread that takes the same lock twice gets an error. |
| Upgrade (read to write)? | No. It deadlocks, so I raise an error. |
| Can another thread release my lock? | No. Release must come from the thread that acquired. |
| Timeouts? | Optional follow-up. |

## 4. Assumptions

- A thread is identified by `threading.get_ident()`.
- A lock object is shared by all threads that guard one resource.
- The GIL does not make multi-step updates atomic. I still guard every counter with one lock.

## 5. The API

```python
lock.acquire_read(timeout=None)  -> bool   # True when acquired
lock.release_read()
lock.acquire_write(timeout=None) -> bool
lock.release_write()
lock.downgrade()      # write -> read in one step
with lock.read(): ...     # acquire_read + release_read in finally
with lock.write(): ...
```

## 6. The single-threaded version

**Brute force.** One plain `Lock` for everything. It is safe, but readers wait for each other. That wastes the read-sharing the question asks for.

**Better.** Think of the state as three values: `readers` (how many readers are inside), `writer` (is a writer inside), and `waiting_writers`. In one thread, the rules are only these checks:

```text
can_read  = not writer                       # reader preference
can_write = not writer and readers == 0
```

OSTEP section 31.5 builds the simple version with two semaphores: the first reader takes the write lock and the last reader gives it back. It says readers can starve writers, and hints that you must stop new readers when a writer waits. That hint is writer preference.

```mermaid
flowchart LR
    R1[Reader 1 in] --> R2[Reader 2 in]
    R2 --> W[Writer waits]
    W --> R3{Reader 3 arrives}
    R3 -- reader preference --> In3[R3 enters, writer waits longer]
    R3 -- writer preference --> Wait3[R3 waits, writer goes first]
    R3 -- fair FIFO --> Order[R3 waits, order of arrival]
```

## 7. The thought process to make it thread-safe

1. Put `readers`, `writer`, and the waiting queue under one `Condition`.
2. Each acquire is: lock, add yourself to the queue, `while not allowed: wait()`, update state, leave the queue, unlock.
3. Each release is: lock, check you hold it (else `RuntimeError`), update state, `notify_all()`, unlock.
4. A policy is just two small functions: `_can_read` and `_can_write`. I write the engine once and each policy overrides those two. That keeps code short in a 45-minute round.
5. Three policies:

| Policy | `_can_read` | `_can_write` | Problem |
|---|---|---|---|
| Reader preference | no active writer | no writer, no readers | Writers can starve. |
| Writer preference | no active writer **and** no waiting writer | no writer, no readers | Readers can starve if writers keep coming. |
| Fair FIFO | no active writer and no writer ahead in the queue | nobody active and I am first in the queue | Slightly less parallel. |

6. Timeouts. If a waiter times out, it must leave the queue and decrement the waiting-writer count. Then `notify_all`, because readers may have been waiting only because of that writer.
7. Context manager: `__enter__` acquires, `__exit__` releases and returns `False` (so the error still comes out).

## 8. The thread-safe code

```python
import threading
import time
from collections import deque


class _Guard:
    # Context manager: calls acquire on enter and release on exit (even on error).
    def __init__(self, acquire, release):
        self._acquire = acquire
        self._release = release

    def __enter__(self):
        self._acquire()
        return self

    def __exit__(self, exc_type, exc, tb):
        self._release()
        return False


class RWLock:
    """Many readers OR one writer. Policy is chosen by the subclass.

    One Condition lock guards: _writer, _readers, _queue.
    Not re-entrant. A thread may not release a lock it does not hold.
    """

    def __init__(self):
        self._cond = threading.Condition(threading.Lock())
        # Thread id of the active writer, or None.
        self._writer = None
        # Active readers: thread id -> how many times it holds the read lock.
        self._readers = {}
        # Waiting requests in arrival order: [kind, thread id]. kind is "R" or "W".
        self._queue = deque()
        # Number of "W" entries in _queue (waiting writers).
        self._waiting_writers = 0

    # ---- policy hooks (called with the lock held) ----
    def _can_read(self, me, entry):
        raise NotImplementedError

    def _can_write(self, me, entry):
        raise NotImplementedError

    # ---- shared engine ----
    def _acquire(self, kind, timeout):
        me = threading.get_ident()
        deadline = None if timeout is None else time.monotonic() + timeout
        with self._cond:
            self._check_reentry(kind, me)
            entry = [kind, me]
            self._queue.append(entry)
            if kind == "W":
                self._waiting_writers += 1
            granted = False
            try:
                check = self._can_read if kind == "R" else self._can_write
                while not check(me, entry):
                    if deadline is None:
                        self._cond.wait()
                    else:
                        left = deadline - time.monotonic()
                        if left <= 0:
                            return False
                        self._cond.wait(left)
                if kind == "R":
                    self._readers[me] = self._readers.get(me, 0) + 1
                else:
                    self._writer = me
                granted = True
                return True
            finally:
                # Leave the queue on success, timeout or error.
                # Safe with ==: one thread has one entry at a time (A09 uses ticket objects).
                self._queue.remove(entry)
                if kind == "W":
                    self._waiting_writers -= 1
                # A request that gave up may have been blocking others.
                if not granted:
                    self._cond.notify_all()

    def _check_reentry(self, kind, me):
        if self._writer == me:
            raise RuntimeError("thread already holds the write lock")
        if kind == "W" and me in self._readers:
            raise RuntimeError("cannot upgrade read lock to write lock")
        if kind == "R" and me in self._readers and not self._allow_reentrant_read:
            raise RuntimeError("thread already holds the read lock")

    _allow_reentrant_read = False

    def acquire_read(self, timeout=None):
        return self._acquire("R", timeout)

    def acquire_write(self, timeout=None):
        return self._acquire("W", timeout)

    def release_read(self):
        me = threading.get_ident()
        with self._cond:
            if me not in self._readers:
                raise RuntimeError("release_read by a thread that does not hold it")
            self._readers[me] -= 1
            if self._readers[me] == 0:
                del self._readers[me]
                if not self._readers:
                    self._cond.notify_all()

    def release_write(self):
        me = threading.get_ident()
        with self._cond:
            if self._writer != me:
                raise RuntimeError("release_write by a thread that does not hold it")
            self._writer = None
            self._cond.notify_all()

    # Turn the write lock into a read lock in ONE step. No writer can slip in between.
    def downgrade(self):
        me = threading.get_ident()
        with self._cond:
            if self._writer != me:
                raise RuntimeError("downgrade by a thread that does not hold the write lock")
            self._writer = None
            self._readers[me] = self._readers.get(me, 0) + 1
            # Waiting readers may join now. Waiting writers still wait for readers to leave.
            self._cond.notify_all()

    # Context managers: `with lock.read(): ...` and `with lock.write(): ...`
    def read(self):
        return _Guard(self.acquire_read, self.release_read)

    def write(self):
        return _Guard(self.acquire_write, self.release_write)

    # ---- test helpers ----
    def state(self):
        with self._cond:
            return (len(self._readers), self._writer is not None, self._waiting_writers,
                    len(self._queue))


class ReaderPreferenceRWLock(RWLock):
    # Readers only wait for an ACTIVE writer. Writers can starve.
    def _can_read(self, me, entry):
        return self._writer is None

    def _can_write(self, me, entry):
        return self._writer is None and not self._readers


class WriterPreferenceRWLock(RWLock):
    # New readers wait if a writer is active OR waiting. Readers can starve.
    def _can_read(self, me, entry):
        return self._writer is None and self._waiting_writers == 0

    def _can_write(self, me, entry):
        return self._writer is None and not self._readers


class FairRWLock(RWLock):
    # Strict arrival order. A reader waits if any writer is ahead of it.
    def _can_read(self, me, entry):
        if self._writer is not None:
            return False
        for e in self._queue:
            if e is entry:
                return True
            if e[0] == "W":
                return False
        return False

    def _can_write(self, me, entry):
        return (self._writer is None and not self._readers
                and self._queue[0] is entry)


class ReentrantReadRWLock(WriterPreferenceRWLock):
    # A thread that already reads may read again, even if a writer waits.
    _allow_reentrant_read = True

    def _can_read(self, me, entry):
        if me in self._readers:
            return self._writer is None
        return super()._can_read(me, entry)


# ---------------- tests ----------------
def wait_until(pred, timeout=5.0):
    end = time.monotonic() + timeout
    while not pred():
        assert time.monotonic() < end, "timed out waiting for state"
        time.sleep(0.001)


def run(fn):
    t = threading.Thread(target=fn)
    t.start()
    return t


def test_context_and_errors(cls):
    lock = cls()
    with lock.read():
        with_read = lock.state()
    assert with_read[:2] == (1, False)
    with lock.write():
        assert lock.state()[:2] == (0, True)
    assert lock.state()[:2] == (0, False)
    # Exception inside `with` still releases.
    try:
        with lock.write():
            raise ValueError("boom")
    except ValueError:
        pass
    assert lock.state()[:2] == (0, False)
    # Release without holding raises.
    for fn in (lock.release_read, lock.release_write):
        try:
            fn()
            raise AssertionError("expected RuntimeError")
        except RuntimeError:
            pass
    # A different thread cannot release my lock.
    lock.acquire_write()
    errs = []

    def other():
        try:
            lock.release_write()
        except RuntimeError as e:
            errs.append(e)
    t = run(other); t.join(5)
    assert len(errs) == 1
    lock.release_write()
    # Upgrade and double-acquire are errors, not silent deadlocks.
    lock.acquire_read()
    for fn in (lock.acquire_write, lock.acquire_read):
        try:
            fn()
            raise AssertionError("expected RuntimeError")
        except RuntimeError:
            pass
    lock.release_read()


def test_readers_share_and_writer_excludes(cls):
    lock = cls()
    # Readers share.
    inside = []
    hold = [True]

    def reader():
        with lock.read():
            inside.append(1)
            while hold[0]:
                time.sleep(0.001)
    ts = [run(reader) for _ in range(3)]
    wait_until(lambda: lock.state()[0] == 3)
    # A writer must wait while 3 readers are in.
    got = []

    def writer():
        with lock.write():
            got.append(1)
    w = run(writer)
    wait_until(lambda: lock.state()[2] == 1)
    assert got == []
    hold[0] = False
    for t in ts + [w]:
        t.join(5)
        assert not t.is_alive()
    assert got == [1]


def test_policy_difference():
    # Setup: R1 holds read, W1 waits, then R2 arrives. Who gets in?
    result = {}
    for cls in (ReaderPreferenceRWLock, WriterPreferenceRWLock, FairRWLock):
        lock = cls()
        order = []
        lock.acquire_read()                       # R1 (main thread)
        w = run(lambda: (lock.acquire_write(), order.append("W1"), lock.release_write()))
        wait_until(lambda: lock.state()[2] == 1)  # W1 is registered as waiting
        r2_in = []

        def r2():
            lock.acquire_read()
            r2_in.append(1)
            order.append("R2")
            lock.release_read()
        t2 = run(r2)
        if cls is ReaderPreferenceRWLock:
            wait_until(lambda: r2_in)             # R2 slips in at once
            assert order == ["R2"]
        else:
            wait_until(lambda: lock.state()[3] == 2)   # R2 is queued behind W1
            assert order == []
        lock.release_read()
        w.join(5); t2.join(5)
        assert not w.is_alive() and not t2.is_alive()
        result[cls.__name__] = list(order)
    assert result["WriterPreferenceRWLock"][0] == "W1"
    assert result["FairRWLock"] == ["W1", "R2"]
    print("order of entry after R1,W1,R2:", result)


def test_fair_fifo_batches_readers():
    # Queue: W1 (active), R1, R2, W2, R3. Expect R1,R2 together, then W2, then R3.
    lock = FairRWLock()
    log = []
    lock.acquire_write()                          # W1 active (main)

    def reader(name):
        with lock.read():
            log.append(name)
            time.sleep(0.01)

    def writer(name):
        with lock.write():
            log.append(name)
    ts = []
    for kind, name in (("r", "R1"), ("r", "R2"), ("w", "W2"), ("r", "R3")):
        n = lock.state()[3]
        f = (lambda nm=name: reader(nm)) if kind == "r" else (lambda nm=name: writer(nm))
        ts.append(run(f))
        wait_until(lambda: lock.state()[3] == n + 1)   # next one starts after this is queued
    lock.release_write()
    for t in ts:
        t.join(5)
        assert not t.is_alive()
    assert set(log[:2]) == {"R1", "R2"} and log[2:] == ["W2", "R3"], log
    print("fair order:", log)


def test_timeout_and_cleanup():
    lock = WriterPreferenceRWLock()
    # A helper thread holds a read lock until we tell it to let go.
    hold = [True]
    holder = run(lambda: (lock.acquire_read(), _spin(hold), lock.release_read()))
    wait_until(lambda: lock.state()[0] == 1)
    t0 = time.monotonic()
    assert lock.acquire_write(timeout=0.05) is False
    assert time.monotonic() - t0 >= 0.04
    # The timed-out writer left the queue, so it does not block new readers.
    assert lock.state()[2:] == (0, 0)
    assert lock.acquire_read(timeout=1) is True
    lock.release_read()
    hold[0] = False
    holder.join(5)
    assert lock.acquire_write(timeout=0.05) is True
    # Writer active: a timed read from another thread gives up.
    out = []
    run(lambda: out.append(lock.acquire_read(timeout=0.01))).join(5)
    assert out == [False]
    lock.release_write()
    assert lock.state() == (0, False, 0, 0)


def _spin(flag):
    while flag[0]:
        time.sleep(0.001)


def test_timeout_unblocks_readers_behind():
    lock = WriterPreferenceRWLock()
    hold = [True]
    holder = run(lambda: (lock.acquire_read(), _spin(hold), lock.release_read()))
    wait_until(lambda: lock.state()[0] == 1)
    res = []

    def w():
        res.append(("W", lock.acquire_write(timeout=0.2)))

    def r2():
        ok = lock.acquire_read(timeout=3)
        res.append(("R2", ok))
        if ok:
            lock.release_read()
    tw = run(w)
    wait_until(lambda: lock.state()[2] == 1)
    tr = run(r2)
    tw.join(5); tr.join(5)
    # R2 was queued behind W. When W gave up, R2 got in (holder still reads).
    assert ("W", False) in res and ("R2", True) in res, res
    hold[0] = False
    holder.join(5)
    assert lock.state() == (0, False, 0, 0)


def test_reentrant_read():
    lock = ReentrantReadRWLock()
    lock.acquire_read()
    w = run(lambda: (lock.acquire_write(), lock.release_write()))
    wait_until(lambda: lock.state()[2] == 1)
    # Same thread reads again while a writer waits: must not deadlock.
    assert lock.acquire_read(timeout=1) is True
    lock.release_read(); lock.release_read()
    w.join(5)
    assert not w.is_alive()
    # Plain writer-preference lock refuses the second read.
    plain = WriterPreferenceRWLock()
    plain.acquire_read()
    try:
        plain.acquire_read()
        raise AssertionError("expected RuntimeError")
    except RuntimeError:
        pass
    plain.release_read()


def test_downgrade(cls):
    lock = cls()
    data = {"v": 0}
    seen = []
    lock.acquire_write()
    data["v"] = 1
    # A second writer is waiting for the lock.
    w2_done = []

    def w2():
        with lock.write():
            data["v"] = 2
            w2_done.append(1)
    t = run(w2)
    wait_until(lambda: lock.state()[2] == 1)
    lock.downgrade()
    # We still hold a READ lock. The other writer must not have run.
    assert lock.state()[:2] == (1, False)
    seen.append(data["v"])
    assert w2_done == [] and seen == [1], (w2_done, seen)
    # Downgrade without holding the write lock raises.
    try:
        lock.downgrade()
        raise AssertionError("expected RuntimeError")
    except RuntimeError:
        pass
    lock.release_read()
    t.join(5)
    assert not t.is_alive() and w2_done == [1] and data["v"] == 2
    assert lock.state() == (0, False, 0, 0)


def test_stress(cls, readers=6, writers=3, rounds=60):
    lock = cls()
    chk = threading.Lock()
    st = {"r": 0, "w": 0, "bad": 0, "max_r": 0}
    data = {"a": 0, "b": 0}      # writers keep a == b; readers must never see a != b
    errors = []

    def rd():
        for _ in range(rounds):
            with lock.read():
                with chk:
                    st["r"] += 1
                    st["max_r"] = max(st["max_r"], st["r"])
                    if st["w"]:
                        st["bad"] += 1
                if data["a"] != data["b"]:
                    errors.append("torn read")
                time.sleep(0.0003)
                with chk:
                    st["r"] -= 1

    def wr():
        for _ in range(rounds):
            with lock.write():
                with chk:
                    st["w"] += 1
                    if st["w"] > 1 or st["r"]:
                        st["bad"] += 1
                data["a"] += 1
                time.sleep(0.0003)
                data["b"] += 1
                with chk:
                    st["w"] -= 1

    ts = [run(rd) for _ in range(readers)] + [run(wr) for _ in range(writers)]
    for t in ts:
        t.join(60)
    assert all(not t.is_alive() for t in ts), "deadlock"
    assert st["bad"] == 0 and not errors, (st, errors)
    assert data["a"] == data["b"] == writers * rounds
    assert st["max_r"] >= 2
    print("stress %-24s ok: writes=%d max parallel readers=%d bad=%d"
          % (cls.__name__, data["a"], st["max_r"], st["bad"]))


def test_writer_not_starved_by_reader_stream():
    # With writer preference, a writer gets in while readers keep arriving.
    lock = WriterPreferenceRWLock()
    stop = []
    done = []

    def stream():
        while not stop:
            with lock.read():
                time.sleep(0.001)
    rs = [run(stream) for _ in range(5)]
    time.sleep(0.05)
    w = run(lambda: (lock.acquire_write(), done.append(1), lock.release_write()))
    w.join(5)
    stop.append(1)
    for t in rs:
        t.join(5)
    assert done == [1] and not w.is_alive()
    print("writer got in while 5 readers kept coming")


if __name__ == "__main__":
    for cls in (ReaderPreferenceRWLock, WriterPreferenceRWLock, FairRWLock):
        test_context_and_errors(cls)
        test_readers_share_and_writer_excludes(cls)
    print("context managers, errors, sharing: ok for 3 policies")
    test_policy_difference()
    test_fair_fifo_batches_readers()
    for cls in (ReaderPreferenceRWLock, WriterPreferenceRWLock, FairRWLock):
        test_downgrade(cls)
    print("downgrade ok for 3 policies: no writer slipped in")
    test_timeout_and_cleanup()
    test_timeout_unblocks_readers_behind()
    test_reentrant_read()
    for cls in (ReaderPreferenceRWLock, WriterPreferenceRWLock, FairRWLock):
        test_stress(cls)
    test_writer_not_starved_by_reader_stream()
    print("all asserts passed")
```

## 9. What each lock guards, and why no deadlock or starvation

| Thing | Guarded by | Why |
|---|---|---|
| `_writer`, `_readers`, `_queue`, `_waiting_writers` | `_cond` | They change together. |
| The protected resource (the user's data) | The rwlock itself | That is the point of the lock. |

**No deadlock inside the lock.** One internal lock, held for a few lines, and `wait()` releases it while sleeping. Waiters wait only for holders, and holders release in `finally`.

**Deadlocks the user can cause, and how the code stops them.**
- Read then write by the same thread (upgrade): the writer waits for readers, and the reader is itself. The code raises `RuntimeError`.
- Taking the read lock twice under writer preference: the second read waits for a waiting writer, who waits for the first read. The base class raises. `ReentrantReadRWLock` lets a thread that already reads read again.
- Taking the write lock twice: raises.

**Starvation table.**

| Policy | Who can starve | Why |
|---|---|---|
| Reader preference | Writers | New readers keep the reader count above 0. |
| Writer preference | Readers (only if writers never stop) | A waiting writer blocks all new readers. |
| Fair FIFO | Nobody | Order of arrival decides. |

Why `notify_all` and not `notify`: after a release, the right waiter may be a writer or many readers. `notify` wakes one thread that may not be allowed to go. That would leave an allowed thread asleep.

## 10. Dry run

Case: R1 holds read. W1 arrives. R2 arrives.

| Step | Reader preference | Writer preference | Fair FIFO |
|---|---|---|---|
| R1 acquires | readers={R1} | readers={R1} | readers={R1} |
| W1 arrives | waits (readers>0) | waits, waiting_writers=1 | waits, queue=[W1] |
| R2 arrives | **enters** (no active writer) | waits (writer waiting) | waits, queue=[W1,R2] |
| R1 releases | readers={R2}; W1 still waits | readers=0, W1 enters | readers=0, W1 enters |
| End order | R2 then W1 | W1 then R2 | W1 then R2 |

The test `test_policy_difference` checks this table with real threads. It prints the real order below.

## 11. Tests

Mapped to practice spec 2:

| Spec says | Test |
|---|---|
| Many readers together | `test_readers_share_and_writer_excludes`: 3 readers inside at once. |
| Never reader and writer together | Same test, and the stress test counts bad overlaps. |
| Writer preference, no starvation | `test_policy_difference` and `test_writer_not_starved_by_reader_stream` (5 threads read in a loop; a writer still gets in). |
| Context managers, release on exception | `test_context_and_errors` raises `ValueError` inside `with lock.write()`, then checks the lock is free. |
| Release without holding raises | Same test, including a release from another thread. |
| Timed try-acquire | `test_timeout_and_cleanup` and `test_timeout_unblocks_readers_behind`. |
| Fair FIFO | `test_fair_fifo_batches_readers`: order R1,R2 together, then W2, then R3. |
| "Various cases": write to read downgrade | `test_downgrade` for all 3 policies: a writer waits, the holder downgrades, no writer runs until the read is released. |
| Re-entrant reads | `test_reentrant_read`. |
| Concurrent stress with N threads | `test_stress`: 6 readers, 3 writers, 60 rounds. Writers keep two numbers `a == b`, readers must never see `a != b` (no torn read). A checker counts overlaps. |

I never use `sleep` to hope that a writer is waiting. I poll `lock.state()` until `waiting_writers == 1`. Then I start the next thread. That makes the test deterministic. (The handoff file's drill D6 warns about this exact trap.)

Test run (real output, Python 3.12.9, 60 second limit, 10 of 10 runs passed):

```text
context managers, errors, sharing: ok for 3 policies
order of entry after R1,W1,R2: {'ReaderPreferenceRWLock': ['R2', 'W1'], 'WriterPreferenceRWLock': ['W1', 'R2'], 'FairRWLock': ['W1', 'R2']}
fair order: ['R1', 'R2', 'W2', 'R3']
downgrade ok for 3 policies: no writer slipped in
stress ReaderPreferenceRWLock   ok: writes=180 max parallel readers=6 bad=0
stress WriterPreferenceRWLock   ok: writes=180 max parallel readers=6 bad=0
stress FairRWLock               ok: writes=180 max parallel readers=6 bad=0
writer got in while 5 readers kept coming
all asserts passed
```

Edge cases covered: upgrade raises, double read raises (non re-entrant), release from the wrong thread raises, a timed-out writer does not block later readers, lock state back to `(0, False, 0, 0)` at the end.

## 12. Time and space complexity

| Part | Compute | Waiting |
|---|---|---|
| Acquire and release | O(1) for reader/writer preference. O(w) for `FairRWLock` (it scans the queue, w = waiting threads). | Unbounded: waits for holders. |
| Wakeups | `notify_all` wakes every waiter, so each release costs O(w) wakeups. | |
| Space | O(w + r): the queue and the reader dict. | |

Keep compute and waiting apart: the lock code is O(1) or O(w); how long a thread waits depends on how long the holders keep it.

`shortcut:` the fair lock scans its queue. With thousands of waiters I would keep a pointer to the first waiting writer to make `_can_read` O(1).

## 13. How to present it in a 45-minute round

| Minute | What to do |
|---|---|
| 0-5 | Clarify: classes allowed, policy, re-entrant, errors. Say the invariant: never a writer with anything else. |
| 5-10 | Brute force (one Lock) and why it is not enough. Draw R1, W1, R2. |
| 10-25 | Write the engine and reader preference. Say what the condition guards. |
| 25-30 | Switch to writer preference (one line in `_can_read`). Explain the starvation change. |
| 30-37 | Context managers, release checks. Write 3 tests: sharing, writer excludes, policy order. |
| 37-43 | Stress test with N threads. Run. Show output. |
| 43-45 | Offer: timeouts, fair FIFO, re-entrant read. Give complexity. |

The pack says the daily bar is: runnable code, locks released in `finally` or with context managers, waiting in a `while` loop, no leaked threads.

## 14. Follow-ups, with spoken answers

**Q: R1 is active, W1 waits, R2 arrives. Who waits?**
"It depends on the policy. Reader preference lets R2 in. Writer preference makes R2 wait, so W1 goes next. Fair FIFO makes R2 wait too, because W1 arrived first."

**Q: Can readers starve?**
"Yes, with writer preference, if writers keep arriving. Fair FIFO fixes both sides."

**Q: Why `notify_all`?**
"The next thread to run could be one writer or many readers. I cannot know which one to wake, so I wake all. They re-check their rules in a `while` loop."

**Q: What if the last reader releases?**
"It wakes the waiting writer. Every release that can change a rule calls `notify_all`."

**Q: Add a timeout.**
"I compute a deadline with `time.monotonic()`. In the loop I call `wait(remaining)`. When time is up I return `False`. In `finally`, the thread removes itself from the queue and decrements the waiting-writer count. I call `notify_all` if it failed. Without that, readers stay blocked behind a writer that is gone."

**Q: Re-entrant reads?**
"A thread that already holds a read lock may read again even if a writer waits. Otherwise: first read, writer waits, second read waits for the writer, the writer waits for the first read. Deadlock. I keep a count per thread. The count must reach zero before the thread truly leaves."

**Q: Downgrade from write to read, without letting a writer in?**
"Two calls (`release_write` then `acquire_read`) leave a gap. A waiting writer can take the lock in the gap, and my data may change under me. So I add one method, `downgrade`. Under one lock hold it sets the writer to none and adds me as a reader. Then `notify_all`. Waiting readers can join me. Waiting writers still wait, because a reader is inside." The code is `downgrade` in section 8. `test_downgrade` runs for all three policies: a second writer waits, the holder downgrades, and the test checks that this writer did not run and the data is still the value the holder wrote.

Break test: I replaced `downgrade` with release then acquire. `test_downgrade` failed with `([1], [2])`: the other writer ran in the gap and the holder saw 2.

**Q: Upgrade from read to write?**
"I do not allow it. Two readers that both want to upgrade would wait for each other. I raise an error."

**Q: Memory?**
"State is a few integers, a dict of readers and a queue of waiting threads."

**Q: A thread dies while holding the lock?**
"With `with`, the lock is released even on an exception. If the thread is killed hard, nothing can release it. In Python I would not try to repair that. I would use timeouts and report it. One more trap: I identify holders with `threading.get_ident()`, and Python may reuse an id after a thread ends. A dead thread that never released could look like a new thread that holds the lock. The `with` statement avoids this, because the release always runs."

**Q: Shutdown?**
"Add a closed flag. Acquire raises when closed. `close()` calls `notify_all`. The owner joins its threads."

**Q: Does this speed things up?**
"Only for read-heavy loads with real work inside the read section. OSTEP warns that sophisticated reader-writer locks add overhead and may not speed things up (section 31.5)."

## 15. Common mistakes

| Mistake | What goes wrong |
|---|---|
| Reader preference only, no mention of starvation | Interviewer asks and you have no answer. |
| `if` instead of `while` | Spurious or stale wakeups break the rule. |
| `notify` on release | Wrong thread wakes, allowed thread sleeps. |
| Not decrementing waiting writers on timeout | Readers wait forever. |
| `queue.remove(entry)` with equal entries | Removes the wrong waiter. In my first A09 draft this caused a real hang. Here each entry includes the thread id, and one thread has one entry at a time, so it is unique. There is a comment in the code. A09 uses ticket objects. |
| Counting readers without thread ids | You cannot detect release by a non-holder. |
| Using `sleep` in tests to "make sure" a writer waits | Flaky test. Poll the state. |
| Releasing the lock outside `finally` | One exception freezes everything. |

## 16. "Say it like this"

"I will build a reader-writer lock with one Condition. I ask first which classes I may use. I use only Lock and Condition.

The state is: how many readers are inside, is a writer inside, and how many writers wait. The rule: a writer needs nobody inside. A reader needs no writer inside.

If I stop there, readers can starve writers. So I add one more condition: a new reader waits if a writer is waiting. That is writer preference. The cost is that readers could starve if writers never stop, so I also show a fair version that uses arrival order.

Each acquire waits in a while loop. Each release updates the state and calls notify_all. I use a context manager, so the lock is released even when the code inside raises.

If a thread releases a lock it does not hold, I raise RuntimeError. I also raise on upgrade and double read, because those would deadlock.

For timeouts, a thread that gives up must remove itself and wake the others.

I will test it with real threads. I will not use sleep to guess that a writer is waiting. I will poll the state."

---

Sources used: the pack (section 4 row A4; section 11 practice spec 2; section 12 daily bar); the Python handoff file (Lesson 5 and drill D6, used as leads and cross-checked by running the code); OSTEP chapter 31 section 31.5 (threads-sema.pdf: the two-semaphore reader-writer lock and its starvation warning); OSTEP chapter 30 (threads-cv.pdf: Mesa semantics and `while` loops).
