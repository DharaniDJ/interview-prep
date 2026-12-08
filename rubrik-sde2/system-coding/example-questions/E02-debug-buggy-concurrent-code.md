# E02 - Debug buggy concurrent code in 50 minutes (worker pool)

The pack (section 7, E2) says: buggy concurrency code, 50 minutes, **fully compiling, running code required**. One reported candidate fixed the deadlock, but the code then failed to compile and time ran out. Section 9 of the pack lists "deadlock fixed, compile failure and remaining bugs, time out" as a rejection reason. This drill trains that exact point: **every fix must leave the program runnable**.

The program is my own (invented) drill: a producer-consumer worker pool with a `Future` and a `drain()`. It is 226 lines when buggy and 234 when fixed. Ask the interviewer which classes are allowed. Here I use only `threading.Thread`, `Lock`, `Condition`, `deque` and `time`.

Same format as [E01-debug-barber-shop](E01-debug-barber-shop.md). A 15-minute drill with one bug: [E03-debug-deadlock-two-locks](E03-debug-deadlock-two-locks.md). Related: [A05-bounded-queue-and-thread-pool](A05-bounded-queue-and-thread-pool.md), [A08-submit-work-block-until-complete](A08-submit-work-block-until-complete.md), [M01-os-and-threading-mcqs](M01-os-and-threading-mcqs.md), [00-index](00-index.md).
Lessons: [05-condition-variables](../lessons/2-concurrency/05-condition-variables.md), [07-concurrency-bugs-and-deadlock](../lessons/2-concurrency/07-concurrency-bugs-and-deadlock.md), [12-thread-pools-and-shutdown](../lessons/2-concurrency/12-thread-pools-and-shutdown.md), [10-building-primitives-from-scratch](../lessons/2-concurrency/10-building-primitives-from-scratch.md).

## 1. What the interviewer tests

| They watch | What good looks like |
|---|---|
| Reading unfamiliar code fast | A clear map: what each lock guards, who waits on what |
| Naming the bug type | "Lock-order inversion", "lost wakeup", "worker dies on exception" |
| Safe change discipline | One small edit, compile check, run, then the next edit |
| A working end state | Test passes, threads joined, program exits |
| Calm under time | You say the plan and keep a list of what is left |

The GIL does **not** make multi-step updates atomic, and it does not prevent deadlock.

## 2. How to fix in small safe steps

Brute force: change many things, run once at the end. If it fails, you do not know which edit broke it, and the clock is gone.

Thought process: each edit must be small, and you must be able to say what it fixes.

Better approach, the loop for every fix:

1. **Edit** one thing (one bug, a few lines).
2. **Compile check:** `python3 -m py_compile prog.py`. This catches syntax errors only.
3. **Run with a time limit:** `perl -e 'alarm shift; exec @ARGV' 60 python3 -u prog.py`. This catches names that do not exist and wrong logic. A hang stops at the alarm and does not eat your round.
4. **Say what changed** in the output. If nothing changed, say that too.
5. Go to the next bug. Fix the bug that the **latest failure** points to. In section 4 each fix shows the next failure.

Why step 2 is not enough: `py_compile` does not know if a name exists. In the demo below, a one-word typo (`err` instead of `exc`) passes `py_compile` and only fails when that line runs, on the error path. So run the path that you changed (here: the bad task `13`).

Recorded demo (real output, made from the fixed program). A missing colon:

```text
  File "broken_syntax.py", line 89
    except Exception as exc
                           ^
SyntaxError: expected ':'
py_compile exit: 1
```

A typo that `py_compile` accepts:

```text
py_compile exit: 0
```

but the run shows (the worker thread dies on its first error):

```text
NameError: name 'err' is not defined
```

Time and space: this loop costs about 1 minute per fix. Do 6 fixes in about 8 minutes of run time, and keep the other 40 minutes for reading and talking.

## 3. The buggy program

Set a 25-minute timer and try it yourself before reading section 4.

```python
"""Worker pool, BUGGY version.

A small pool: producers call submit(fn, arg) and get a Future back.
Workers take tasks from a bounded queue, run them and fill the Future.
drain() blocks until the queue is empty.
Goal: every Future finishes, shutdown keeps queued work, all threads join.
"""
import threading
import time
from collections import deque

# this input makes the task function raise
BAD_ARG = 13


class Future:
    """Holds the result of one task. Many threads may wait on it."""

    def __init__(self):
        self.cond = threading.Condition()
        self.done = False
        self.value = None
        self.error = None

    def set_result(self, value, error=None):
        with self.cond:
            self.value = value
            self.error = error
            self.done = True
            self.cond.notify()

    def result(self, timeout=None):
        with self.cond:
            if not self.done:
                self.cond.wait(timeout)
            if not self.done:
                raise TimeoutError("future not finished")
            if self.error is not None:
                raise self.error
            return self.value



class Pool:
    def __init__(self, workers, capacity):
        self.capacity = capacity
        self.tasks = deque()
        self.lock = threading.Lock()
        self.cv = threading.Condition(self.lock)
        self.stats_lock = threading.Lock()
        self.submitted = 0
        self.finished = 0
        self.peak_backlog = 0
        self.closed = False
        self.threads = []
        for i in range(workers):
            t = threading.Thread(target=self.worker_loop)
            self.threads.append(t)
            t.start()

    def submit(self, fn, arg):
        """Queue a task. Block while the queue is full."""
        fut = Future()
        with self.lock:
            while len(self.tasks) >= self.capacity:
                self.cv.wait()
            self.tasks.append((fn, arg, fut))
            self.cv.notify()
            # a slow step between the two locks (real code is preempted here)
            time.sleep(0.001)
            with self.stats_lock:
                self.submitted += 1
        return fut

    def worker_loop(self):
        """Take one task at a time until the pool is closed."""
        while True:
            with self.lock:
                while not self.tasks and not self.closed:
                    self.cv.wait()
                if self.closed:
                    return
                fn, arg, fut = self.tasks.popleft()
                self.cv.notify()
            value = fn(arg)
            fut.set_result(value)
            self.note_finished()

    def note_finished(self):
        """Update the counters after a task."""
        with self.stats_lock:
            self.finished += 1
            # a slow step between the two locks (real code is preempted here)
            time.sleep(0.001)
            with self.lock:
                self.peak_backlog = max(self.peak_backlog, len(self.tasks))

    def backlog(self):
        """How many tasks wait in the queue."""
        with self.lock:
            return len(self.tasks)

    def drain(self):
        """Block until the queue is empty."""
        with self.lock:
            while self.tasks:
                self.cv.wait()

    def shutdown(self):
        """Stop the pool."""
        with self.lock:
            self.closed = True
            self.cv.notify_all()


def square(n):
    if n == BAD_ARG:
        raise ValueError("unlucky number")
    time.sleep(0.001)
    return n * n


def slow_square(n):
    time.sleep(0.2)
    return n * n


def medium_square(n):
    time.sleep(0.02)
    return n * n


def producer(pool, start, count, futures):
    for n in range(start, start + count):
        futures.append((n, pool.submit(square, n)))


def waiter(fut, sink, t0):
    value = fut.result(timeout=2)
    sink.append((value, time.monotonic() - t0))


def check_drain():
    """A drainer and a producer wait together; neither may block the other."""
    pool = Pool(workers=1, capacity=1)
    pool.submit(slow_square, 1)
    # wait until the worker has taken the slow task
    while pool.backlog() != 0:
        time.sleep(0.001)
    pool.submit(square, 2)
    drainer = threading.Thread(target=pool.drain)
    drainer.start()
    # give the drainer time to start waiting before the producer
    time.sleep(0.05)
    box = []
    blocked = threading.Thread(target=lambda: box.append(pool.submit(square, 3)))
    blocked.start()
    blocked.join(3)
    assert not blocked.is_alive(), "producer stuck behind a drainer"
    drainer.join(3)
    assert not drainer.is_alive(), "drainer never woke"
    assert box[0].result(timeout=2) == 9
    pool.shutdown()
    for t in pool.threads:
        t.join(3)


if __name__ == "__main__":
    pool = Pool(workers=3, capacity=2)
    # two threads wait on the same Future while it is still running
    slow = pool.submit(slow_square, 7)
    sink = []
    t0 = time.monotonic()
    twins = [threading.Thread(target=waiter, args=(slow, sink, t0))
             for _ in range(2)]
    for t in twins:
        t.start()
    per_producer = [[] for _ in range(4)]
    producers = [
        threading.Thread(target=producer, args=(pool, i * 10, 10, per_producer[i]))
        for i in range(4)
    ]
    for p in producers:
        p.start()
    deadline = time.monotonic() + 8
    for p in producers:
        p.join(max(0.0, deadline - time.monotonic()))
    assert not any(p.is_alive() for p in producers), "producers stuck in submit"
    for t in twins:
        t.join(5)
    assert [v for v, _ in sink] == [49, 49], "a waiter got no result"
    assert max(dt for _, dt in sink) < 1.0, "second waiter was not woken"
    futures = [pair for lst in per_producer for pair in lst]
    good = 0
    for n, fut in futures:
        if n == BAD_ARG:
            try:
                fut.result(timeout=2)
                raise AssertionError("expected an error for 13")
            except ValueError:
                pass
            except TimeoutError:
                raise AssertionError("future 13 never finished")
        else:
            assert fut.result(timeout=2) == n * n
            good += 1
    assert good == 39 and pool.finished == 41
    # shutdown right after submitting: queued work must still finish
    late = [(100 + i, pool.submit(medium_square, 100 + i)) for i in range(5)]
    pool.shutdown()
    # shutdown must not return while workers still run
    assert not any(t.is_alive() for t in pool.threads), "workers still alive"
    for n, fut in late:
        try:
            value = fut.result(timeout=2)
        except TimeoutError:
            raise AssertionError("queued task dropped")
        assert value == n * n
    try:
        pool.submit(square, 1)
        raise AssertionError("submit after shutdown must fail")
    except RuntimeError:
        pass
    check_drain()
    assert threading.active_count() == 1, threading.enumerate()
    print("OK")
```

### Test run (buggy)

Command: `perl -e 'alarm shift; exec @ARGV' 60 python3 -u buggy.py`. The pool threads are not daemon threads, so the process stays alive after the failure. The alarm ends it (exit code 142 in the shell). I ran it 10 times: 0 of 10 printed `OK`. The first failure was: 10 x producers stuck in submit. One run (last lines):

```text
Traceback (most recent call last):
  File "/Users/nvchinta/.kiro/crew/scratch/3a210f73/g1/buggy.py", line 188, in <module>
    assert not any(p.is_alive() for p in producers), "producers stuck in submit"
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
AssertionError: producers stuck in submit
```

## 4. The bugs: symptom and fix

Line numbers are for the buggy block above. To make the timing bugs show up in every run, I put `time.sleep(0.001)` between the two locks in `submit` (line 70) and in `note_finished` (line 94). Real code does not have those sleeps; the same bug would fire rarely there. The "Fires" column comes from a one-bug program for each row: the buggy program with every other bug fixed, run 10 times (alarm 60 s).

| # | Where (line) | Bug | Symptom | Fires (10 runs) | Fix |
|---|---|---|---|---|---|
| 1 | 85 | `value = fn(arg)` has no `try/except`. A task that raises kills the worker thread. The Future is never filled | `ValueError: unlucky number` traceback in `worker_loop`. Later `future 13 never finished` | 10 of 10 | `try/except Exception as exc`, then `fut.set_result(None, exc)` |
| 2 | 30, 34-35 | `set_result` uses `notify()`, so only one of the waiting threads wakes. `result` uses `if not self.done: wait(timeout)` | `second waiter was not woken` (the 2nd waiter slept to its 2 s timeout) | 10 of 10 | `notify_all()`, and `wait_for(lambda: self.done, timeout)` |
| 3 | 71, 91 | Lock-order inversion. `submit` takes `lock` then `stats_lock`. `note_finished` takes `stats_lock` then `lock`. Each can hold one and wait for the other | `producers stuck in submit`, the alarm kills the process | 10 of 10 | Do not nest. Read the backlog under `lock`, release, then update stats under `stats_lock` |
| 4 | 49, 103 | One condition `cv` serves three kinds of waiter: producers (queue full), workers (queue empty) and `drain()` (queue not yet empty). A worker's `notify()` after taking a task can wake the drainer instead of a producer. The drainer sees an empty queue and leaves. The producer is never woken, although the queue has room | `producer stuck behind a drainer` (test `check_drain`) | 10 of 10 | Three conditions on the same lock: `not_full`, `not_empty`, `drained` |
| 5 | 81, `submit` | The worker returns when `closed` is set, even if tasks are still queued. `submit` also accepts work after close | `queued task dropped` | 10 of 10 | Worker leaves only when `not self.tasks` (and closed). `submit` raises `RuntimeError` if closed |
| 6 | 109-113 | `shutdown` never joins the workers. Callers cannot know when the pool is finished | `workers still alive` right after `shutdown()` returns | 10 of 10 | `for t in self.threads: t.join()` after releasing the lock |

About bug 4: in my first version of this drill, bug 4 was "two kinds of waiter on one condition" with only producers and workers. A reviewer pointed out that it could never fire there: producers wait only when the queue is full, workers only when it is empty, and those two states cannot be true together. So I added `drain()`, a third kind of waiter. Now the lost wakeup is real, and `check_drain` makes it fire in 10 of 10 runs. It needs the drainer to start waiting **before** the producer: the test does that with a short sleep.

### Fix in small steps (re-run after each)

I fixed the bugs in the order the failures appear. Each row applies one more fix and runs the program 10 times. The second column lists the first failing check of each run.

| Fixed so far | First failure in 10 runs |
|---|---|
| nothing (the buggy program) | 10 x producers stuck in submit |
| 3 | 10 x second waiter was not woken |
| 3, 2 | 10 x future 13 never finished |
| 3, 2, 1 | 10 x workers still alive |
| 3, 2, 1, 6 | 10 x queued task dropped |
| 3, 2, 1, 6, 5 | 10 x producer stuck behind a drainer |
| 3, 2, 1, 6, 5, 4 (the fixed program) | 10 x OK |

Between rows run both `py_compile` and the program. In this drill every row compiled and ran. Bug 2 and bug 1 could not be seen before bug 3 was fixed: the hang came first.

## 5. The fixed program

```python
"""Worker pool, FIXED version.

A small pool: producers call submit(fn, arg) and get a Future back.
Workers take tasks from a bounded queue, run them and fill the Future.
drain() blocks until the queue is empty.
Goal: every Future finishes, shutdown keeps queued work, all threads join.
"""
import threading
import time
from collections import deque

# this input makes the task function raise
BAD_ARG = 13


class Future:
    """Holds the result of one task. Many threads may wait on it."""

    def __init__(self):
        self.cond = threading.Condition()
        self.done = False
        self.value = None
        self.error = None

    def set_result(self, value, error=None):
        with self.cond:
            self.value = value
            self.error = error
            self.done = True
            self.cond.notify_all()

    def result(self, timeout=None):
        with self.cond:
            if not self.cond.wait_for(lambda: self.done, timeout):
                raise TimeoutError("future not finished")
            if self.error is not None:
                raise self.error
            return self.value



class Pool:
    def __init__(self, workers, capacity):
        self.capacity = capacity
        self.tasks = deque()
        self.lock = threading.Lock()
        self.not_full = threading.Condition(self.lock)
        self.not_empty = threading.Condition(self.lock)
        self.drained = threading.Condition(self.lock)
        self.stats_lock = threading.Lock()
        self.submitted = 0
        self.finished = 0
        self.peak_backlog = 0
        self.closed = False
        self.threads = []
        for i in range(workers):
            t = threading.Thread(target=self.worker_loop)
            self.threads.append(t)
            t.start()

    def submit(self, fn, arg):
        """Queue a task. Block while the queue is full."""
        fut = Future()
        with self.lock:
            while len(self.tasks) >= self.capacity and not self.closed:
                self.not_full.wait()
            if self.closed:
                raise RuntimeError("pool is closed")
            self.tasks.append((fn, arg, fut))
            self.not_empty.notify()
        with self.stats_lock:
            self.submitted += 1
        return fut

    def worker_loop(self):
        """Take one task at a time until the pool is closed."""
        while True:
            with self.lock:
                while not self.tasks and not self.closed:
                    self.not_empty.wait()
                if not self.tasks:
                    return
                fn, arg, fut = self.tasks.popleft()
                self.not_full.notify()
                if not self.tasks:
                    self.drained.notify_all()
            try:
                value = fn(arg)
            except Exception as exc:
                fut.set_result(None, exc)
            else:
                fut.set_result(value)
            self.note_finished()

    def note_finished(self):
        """Update the counters after a task."""
        with self.lock:
            backlog = len(self.tasks)
        with self.stats_lock:
            self.finished += 1
            self.peak_backlog = max(self.peak_backlog, backlog)

    def backlog(self):
        """How many tasks wait in the queue."""
        with self.lock:
            return len(self.tasks)

    def drain(self):
        """Block until the queue is empty."""
        with self.lock:
            while self.tasks:
                self.drained.wait()

    def shutdown(self):
        """Stop the pool."""
        with self.lock:
            self.closed = True
            self.not_empty.notify_all()
            self.not_full.notify_all()
        for t in self.threads:
            t.join()


def square(n):
    if n == BAD_ARG:
        raise ValueError("unlucky number")
    time.sleep(0.001)
    return n * n


def slow_square(n):
    time.sleep(0.2)
    return n * n


def medium_square(n):
    time.sleep(0.02)
    return n * n


def producer(pool, start, count, futures):
    for n in range(start, start + count):
        futures.append((n, pool.submit(square, n)))


def waiter(fut, sink, t0):
    value = fut.result(timeout=2)
    sink.append((value, time.monotonic() - t0))


def check_drain():
    """A drainer and a producer wait together; neither may block the other."""
    pool = Pool(workers=1, capacity=1)
    pool.submit(slow_square, 1)
    # wait until the worker has taken the slow task
    while pool.backlog() != 0:
        time.sleep(0.001)
    pool.submit(square, 2)
    drainer = threading.Thread(target=pool.drain)
    drainer.start()
    # give the drainer time to start waiting before the producer
    time.sleep(0.05)
    box = []
    blocked = threading.Thread(target=lambda: box.append(pool.submit(square, 3)))
    blocked.start()
    blocked.join(3)
    assert not blocked.is_alive(), "producer stuck behind a drainer"
    drainer.join(3)
    assert not drainer.is_alive(), "drainer never woke"
    assert box[0].result(timeout=2) == 9
    pool.shutdown()
    for t in pool.threads:
        t.join(3)


if __name__ == "__main__":
    pool = Pool(workers=3, capacity=2)
    # two threads wait on the same Future while it is still running
    slow = pool.submit(slow_square, 7)
    sink = []
    t0 = time.monotonic()
    twins = [threading.Thread(target=waiter, args=(slow, sink, t0))
             for _ in range(2)]
    for t in twins:
        t.start()
    per_producer = [[] for _ in range(4)]
    producers = [
        threading.Thread(target=producer, args=(pool, i * 10, 10, per_producer[i]))
        for i in range(4)
    ]
    for p in producers:
        p.start()
    deadline = time.monotonic() + 8
    for p in producers:
        p.join(max(0.0, deadline - time.monotonic()))
    assert not any(p.is_alive() for p in producers), "producers stuck in submit"
    for t in twins:
        t.join(5)
    assert [v for v, _ in sink] == [49, 49], "a waiter got no result"
    assert max(dt for _, dt in sink) < 1.0, "second waiter was not woken"
    futures = [pair for lst in per_producer for pair in lst]
    good = 0
    for n, fut in futures:
        if n == BAD_ARG:
            try:
                fut.result(timeout=2)
                raise AssertionError("expected an error for 13")
            except ValueError:
                pass
            except TimeoutError:
                raise AssertionError("future 13 never finished")
        else:
            assert fut.result(timeout=2) == n * n
            good += 1
    assert good == 39 and pool.finished == 41
    # shutdown right after submitting: queued work must still finish
    late = [(100 + i, pool.submit(medium_square, 100 + i)) for i in range(5)]
    pool.shutdown()
    # shutdown must not return while workers still run
    assert not any(t.is_alive() for t in pool.threads), "workers still alive"
    for n, fut in late:
        try:
            value = fut.result(timeout=2)
        except TimeoutError:
            raise AssertionError("queued task dropped")
        assert value == n * n
    try:
        pool.submit(square, 1)
        raise AssertionError("submit after shutdown must fail")
    except RuntimeError:
        pass
    check_drain()
    assert threading.active_count() == 1, threading.enumerate()
    print("OK")
```

### Test run (fixed)

The `__main__` block checks: two threads wake together on one Future (under 1 s), 4 producers finish with a small queue (capacity 2), the bad task raises `ValueError` through `result`, the 39 other results are right, 5 queued tasks finish even though `shutdown` is called right after, `shutdown` returns only after all workers have ended, `submit` after shutdown raises `RuntimeError`, and `check_drain` (a drainer and a producer wait together) passes. I ran it 10 times: 10 of 10 printed `OK`.

```text
OK
```

Complexity: `submit` and a worker step are O(1) under the lock. Space is O(capacity) for the queue plus one `Future` per task. Shortcut: results are kept in the `Future`s only; a real pool would drop references to finished futures.

## 6. Present your debugging in the round, minute by minute (50 minutes)

| Minute | Do | Say |
|---|---|---|
| 0-3 | Ask: allowed classes? Expected behavior? Can I run it? | "I will run it first and keep a safe loop: edit, compile, run." |
| 3-6 | Run with a time limit. Copy the first failure | "It hangs. Producers are stuck in submit, so I look at the locks first." |
| 6-15 | Read once. Draw the map: which lock guards what, who waits on what | "`lock` guards the queue. `stats_lock` guards counters. One `cv` is used for three jobs." |
| 15-18 | List the bugs by type and pick an order | "Hang first, then wakeups, then the worker crash, then shutdown." |
| 18-42 | One fix at a time. After each: `py_compile`, run, say the result | "Compiled. Run now fails on the next check. That is the next bug, as expected." |
| 42-47 | Run the full test 3-5 times | "It passes 5 of 5. Timing bugs need repeats." |
| 47-50 | Summarize. Say what is still a risk | "I tested the drain case with a short sleep, so I would like a hook instead." |

## 7. Common mistakes

- Fixing the deadlock and leaving the file not runnable. This is the failure the pack reports for E2.
- Fixing many bugs in one edit.
- Trusting `py_compile`. It only checks syntax. Run the changed path.
- Running once. A timing bug may pass once. Run 3-5 times before you say "fixed".
- Removing a lock to remove a deadlock. You get a race instead.
- Adding `sleep` to "fix" order.
- Forgetting that the new `closed` check must also wake sleepers (`notify_all` on both conditions).
- Changing public names (`submit`, `result`) that the interviewer's tests may call.

## 8. Say it like this

"I will work in small safe steps. After each edit I compile and run the program under a time limit. I will never leave the file broken.

First I run it. It hangs. Producers are stuck in `submit`. So the alarm helps.

I read the code and make a map. `lock` guards the queue. `stats_lock` guards the counters. The same condition is used for 'queue not full', 'queue not empty' and 'drained'. The worker has no try block, so one bad task kills it.

Fix 3 first, because it is the hang. `submit` takes `lock` then `stats_lock`. `note_finished` takes them in the other order. That is a lock-order deadlock. I stop nesting: I read the backlog under `lock`, release it, then update the stats under `stats_lock`. I compile and run.

The next failure is that a second waiter on the Future is not woken. The Future uses `notify`, so only one waiter wakes. I change it to `notify_all` and wait with `wait_for`.

Then the worker. It has no try block, so a bad task kills the thread and its Future never finishes. I catch the exception and store it in the Future.

Then shutdown. It must join the workers. After that, queued tasks must finish: the worker leaves only when the pool is closed **and** the queue is empty, and `submit` refuses work after close.

Last, I split the one condition into three, `not_full`, `not_empty` and `drained`, so a notify cannot wake the wrong kind of waiter.

I run the test five times. All pass."
