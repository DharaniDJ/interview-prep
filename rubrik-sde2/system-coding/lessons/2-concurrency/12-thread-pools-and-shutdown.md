# 12. Thread pools, worker lifecycle and shutdown

**OSTEP chapters:** this lesson is the **application** of ch 26-27 (threads), 28 (locks), 30 (condition variables) and 31 (semaphores, the producer-consumer pattern), and of ch 32 (bugs: deadlock and order violations during shutdown). Sources: [threads-intro](https://pages.cs.wisc.edu/~remzi/OSTEP/threads-intro.pdf), [threads-cv](https://pages.cs.wisc.edu/~remzi/OSTEP/threads-cv.pdf), [threads-sema](https://pages.cs.wisc.edu/~remzi/OSTEP/threads-sema.pdf), [threads-bugs](https://pages.cs.wisc.edu/~remzi/OSTEP/threads-bugs.pdf). OSTEP has no chapter on thread pools; the design below is built from its pieces, and from the Rubrik pack's prompt "bounded queue, thread pool and shutdown, with exception, timeout and thread-reclaim follow-ups".
**Prev:** [11-cas-lock-free-and-aba](11-cas-lock-free-and-aba.md) | **Next:** [00-index](00-index.md)

## 1. The idea in plain words

A **thread pool** keeps a set of worker threads alive. Callers `submit(fn, ...)` a task and get a **Future** back. The tasks wait in a FIFO queue. Idle workers take tasks from it.

Why a pool and not "one thread per task"? Starting a thread costs time and memory, and 10,000 threads at once is a bad idea. A pool puts a **cap** on threads and **reuses** them.

The hard parts in the interview:

| Topic | Question the interviewer asks |
|---|---|
| Submit vs shutdown race | "What if `submit` runs while `shutdown` runs?" |
| Graceful vs immediate shutdown | "What happens to tasks still in the queue?" |
| Exceptions | "What if a task raises?" |
| Timeouts | "How does `result()` time out? How does `shutdown` time out?" |
| Reclaim idle threads | "How do threads go away when load drops?" |
| Joining | "Do you join all threads? Any leaked thread?" |

## 2. Real-life analogy

A **restaurant kitchen**. Order slips (tasks) hang on a rail (queue). Cooks (workers) take the oldest slip. On a rush day the manager calls in extra cooks, up to a limit. When it is quiet, extra cooks go home after waiting 20 minutes without an order (keep-alive); the head cooks stay. At closing time: **graceful** = "finish every slip on the rail, then close"; **immediate** = "throw away slips that nobody started, finish only what is on the stove".

## 3. Diagram

```text
 submit(fn) ----> [ lock: closed? ] ----> tasks (deque) ----> idle worker wakes (cond)
    |                                         |
    +--> returns Future                       +--> worker pops task, RELEASES lock, runs fn()
                                                    result/exception -> Future.set_*()

 Worker lifecycle
   start -> wait for task (idle) -> run task -> wait again ...
                  |                                   
                  +-- closed and queue empty --> exit
                  +-- idle longer than keep_alive and live > core --> exit (reclaimed)
```

## 4. Design, step by step

**Single-threaded first.** A "pool" with no threads is a loop: `for task in tasks: task()`. Behaviour to keep: FIFO, each task once, result or exception stored per task.

**Make it thread-safe:**

| Part | Decision | Why |
|---|---|---|
| State | `_tasks` (deque), `_closed`, `_live`, `_idle`, `_threads` | All guarded by **one lock**. |
| Waiting workers | One `Condition` on that lock | Workers wait in `while not tasks and not closed`. |
| `submit` | Under the lock: check `_closed`, append, maybe start a worker, else notify | The closed check and the append are **one** critical section, so no task is accepted after shutdown starts. |
| Task execution | **Outside** the lock | A slow or blocking task must not freeze the pool. A task that submits to the same pool must not deadlock on the pool's lock. |
| Exceptions | `try/except BaseException` around the task, store in the Future | The worker survives. The caller sees the error at `result()`. |
| Shutdown | Set `_closed`, `notify_all`, optionally drain queue, then join every thread | Graceful: workers exit when the queue is empty. |
| Idle reclaim | Workers above `core` use a **timed wait** with `time.monotonic()`; when it expires with no task, they exit | Pool shrinks back to `core`. |

**Race table: `submit` vs `shutdown`** (both orders are safe because both take the same lock):

| Order | Result |
|---|---|
| `submit` takes the lock first | Task is queued. Shutdown runs after. Workers finish it before exiting (graceful). |
| `shutdown` takes the lock first | `_closed = True`. `submit` then raises `PoolClosed`. The caller knows it was **not** accepted. |

The bug to avoid: checking `_closed` **outside** the lock, then appending under the lock. A task can slip in after the workers have decided to exit, and it is never run (debug drill D4 in the handoff).

**Graceful vs immediate:**

| | `shutdown()` (graceful) | `shutdown(cancel_pending=True)` (immediate) |
|---|---|---|
| New submits | Rejected | Rejected |
| Queued tasks | All run | Dropped; their Futures get `PoolClosed` |
| Running tasks | Finish | Finish (Python cannot kill a thread) |
| `wait=True` | Joins all threads | Joins all threads |
| Delayed scheduler (section 7) | Pending tasks run **now**, even if not yet due | Pending tasks are dropped (`cancel_pending=True`) |

`shutdown(wait=False)` returns at once and does **not** cancel accepted work. [This is a design choice; state it as your contract.] The scheduler row is also a choice: pick one, say it, and ask the interviewer.

**Shutdown from inside a task.** If a task calls `shutdown(wait=True)`, a plain `join` would make that worker wait for itself and Python raises `RuntimeError`. The code skips `threading.current_thread()` when it joins, and the test covers it. Related questions: *submit during shutdown* is rejected with `PoolClosed` (one lock, section 4 race table). *Daemon vs non-daemon workers at exit*: non-daemon workers keep the program alive until they finish, daemon workers are cut off, so use non-daemon workers and join them.

**Limits, say them aloud:** a task that blocks forever blocks shutdown. A task that waits for another task in the **same** pool can deadlock a full pool (all workers wait; nobody runs the awaited task). `_threads` keeps every thread ever started; a long-running service would prune it [shortcut: fine for an interview, prune finished threads in production].

## 5. Worked numbers

`ThreadPool(core_workers=1, max_workers=4, keep_alive=0.2)`; four tasks arrive and all block on a gate.

| Step | What happens |
|---|---|
| each `submit` | Task is queued. If queued tasks > idle workers and `live < max`, a new worker starts. Else one idle worker is woken. (Exact `live` after each single submit depends on how fast a worker takes its task, so I do not give a per-step count.) |
| all 4 tasks block on the gate | Four workers are needed, so `live` reaches 4 (the cap). |
| gate opens | All tasks finish. All 4 workers go idle. |
| about 0.2 s later | Workers above the core size (3 of them) time out and exit: `live` goes 4 -> 1. The core worker waits with no timeout. |

The test asserts `live == 4` under load and `live == 1` after the keep-alive (polled with a deadline, not a fixed sleep).

Complexity: `submit` O(1). Each task O(task). Space O(queued tasks + workers).

## 6. Python code

File: `thread_pool.py`

```python
import threading
import time
from collections import deque


class PoolClosed(Exception):
    pass


class FutureTimeout(TimeoutError):
    pass


# Future: result box (same as lesson 10). _cond's lock guards _done, _result, _error.
class Future:
    def __init__(self):
        self._cond = threading.Condition()
        self._done = False
        self._result = None
        self._error = None

    def _finish(self, result, error):
        with self._cond:
            if self._done:
                return False
            self._result, self._error, self._done = result, error, True
            self._cond.notify_all()
            return True

    def set_result(self, v):
        return self._finish(v, None)

    def set_exception(self, e):
        return self._finish(None, e)

    def done(self):
        with self._cond:
            return self._done

    def result(self, timeout=None):
        with self._cond:
            if not self._cond.wait_for(lambda: self._done, timeout):
                raise FutureTimeout()
            if self._error is not None:
                raise self._error
            return self._result


# Thread pool.
#   _lock guards: _tasks, _closed, _live, _idle, _threads.
#   _cond (on _lock) is where idle workers sleep. Task code ALWAYS runs outside _lock.
# core workers live as long as the pool. Extra workers (up to max_workers) are created when
# work is waiting and nobody is idle, and they retire after keep_alive seconds without work.
class ThreadPool:
    def __init__(self, core_workers, max_workers=None, keep_alive=None):
        if core_workers < 1:
            raise ValueError("core_workers must be >= 1")
        self._core = core_workers
        self._max = max_workers or core_workers
        self._keep_alive = keep_alive
        self._lock = threading.Lock()
        self._cond = threading.Condition(self._lock)
        # items are (fn, args, kwargs, future)
        self._tasks = deque()
        self._closed = False
        self._live = 0
        self._idle = 0
        # every thread ever started, so shutdown can join them all
        self._threads = []

    def submit(self, fn, *args, **kwargs):
        fut = Future()
        with self._lock:
            # the closed check and the append are ONE critical section: no task slips in after shutdown
            if self._closed:
                raise PoolClosed()
            self._tasks.append((fn, args, kwargs, fut))
            if len(self._tasks) > self._idle and self._live < self._max:
                self._start_worker_locked()
            else:
                self._cond.notify()
        return fut

    # caller holds _lock
    def _start_worker_locked(self):
        t = threading.Thread(target=self._worker)
        self._live += 1
        self._threads.append(t)
        t.start()

    def _worker(self):
        while True:
            with self._lock:
                deadline = None
                while not self._tasks and not self._closed:
                    can_retire = self._keep_alive is not None and self._live > self._core
                    if can_retire:
                        if deadline is None:
                            deadline = time.monotonic() + self._keep_alive
                        left = deadline - time.monotonic()
                        if left <= 0:
                            self._live -= 1
                            return
                    else:
                        left = None
                        deadline = None
                    self._idle += 1
                    try:
                        self._cond.wait(left)
                    finally:
                        self._idle -= 1
                if not self._tasks:
                    # closed and nothing left: leave
                    self._live -= 1
                    return
                fn, args, kwargs, fut = self._tasks.popleft()
            # run user code with NO lock held; capture any error in the future
            try:
                fut.set_result(fn(*args, **kwargs))
            except BaseException as e:
                fut.set_exception(e)

    # Graceful: finish everything already accepted. cancel_pending=True is "immediate": drop queued tasks.
    # Running tasks cannot be killed in Python; we can only wait for them (shortcut: no interruption).
    # Returns True if all threads finished within timeout.
    def shutdown(self, wait=True, cancel_pending=False, timeout=None):
        with self._lock:
            self._closed = True
            if cancel_pending:
                while self._tasks:
                    self._tasks.popleft()[3].set_exception(PoolClosed())
            self._cond.notify_all()
            # never join myself: a worker that calls shutdown() would wait for its own end
            me = threading.current_thread()
            threads = [t for t in self._threads if t is not me]
        if not wait:
            return False
        deadline = None if timeout is None else time.monotonic() + timeout
        for t in threads:
            t.join(None if deadline is None else max(0.0, deadline - time.monotonic()))
        return not any(t.is_alive() for t in threads)

    def live_workers(self):
        with self._lock:
            return self._live


def wait_until(pred, limit=5.0):
    end = time.monotonic() + limit
    while not pred():
        if time.monotonic() > end:
            raise AssertionError("timeout")
        time.sleep(0.005)


if __name__ == "__main__":
    # 1) basic: results come back, in any order, every task runs once
    pool = ThreadPool(3)
    futs = [pool.submit(lambda x: x * x, i) for i in range(20)]
    assert [f.result(5) for f in futs] == [i * i for i in range(20)]
    assert pool.shutdown() is True and pool.live_workers() == 0
    try:
        pool.submit(lambda: 1)
        raise AssertionError("expected PoolClosed")
    except PoolClosed:
        pass

    # 2) exception captured, pool keeps working
    pool = ThreadPool(1)
    bad = pool.submit(lambda: 1 // 0)
    good = pool.submit(lambda: "fine")
    try:
        bad.result(5)
        raise AssertionError("expected ZeroDivisionError")
    except ZeroDivisionError:
        pass
    assert good.result(5) == "fine"
    pool.shutdown()

    # 3) graceful shutdown finishes accepted work; immediate drops queued work
    gate = Future()
    pool = ThreadPool(1)
    started = Future()

    def hold():
        started.set_result(True)
        return gate.result(5)

    # occupies the only worker
    running = pool.submit(hold)
    # make sure it is really running before we cancel the queue
    assert started.result(5) is True
    queued = [pool.submit(lambda: "q") for _ in range(3)]
    pool.shutdown(wait=False, cancel_pending=True)
    gate.set_result("released")
    assert running.result(5) == "released"
    for q in queued:
        try:
            q.result(5)
            raise AssertionError("expected PoolClosed")
        except PoolClosed:
            pass
    assert pool.shutdown(timeout=5) is True

    pool = ThreadPool(2)
    done = []
    gl = threading.Lock()

    def job(i):
        time.sleep(0.01)
        with gl:
            done.append(i)

    for i in range(10):
        pool.submit(job, i)
    # graceful: all 10 must have run
    pool.shutdown()
    assert sorted(done) == list(range(10))

    # 4) timeout on result and on shutdown
    gate2 = Future()
    pool = ThreadPool(1)
    slow = pool.submit(lambda: gate2.result(5))
    t0 = time.monotonic()
    try:
        slow.result(timeout=0.1)
        raise AssertionError("expected FutureTimeout")
    except FutureTimeout:
        assert time.monotonic() - t0 >= 0.09
    # worker is still busy
    assert pool.shutdown(timeout=0.1) is False
    gate2.set_result(1)
    assert pool.shutdown(timeout=5) is True

    # 4b) shutdown called from INSIDE a task: must not join itself (that would raise RuntimeError)
    pool = ThreadPool(2)
    inner = pool.submit(lambda: pool.shutdown(timeout=5))
    # the task's own thread is skipped, so the call returns and the task finishes
    assert inner.result(5) in (True, False)
    assert pool.shutdown(timeout=5) is True

    # 5) reclaim idle threads: grows to 4 under load, shrinks back to core=1 after keep_alive
    gate3 = Future()
    pool = ThreadPool(1, max_workers=4, keep_alive=0.2)
    fs = [pool.submit(lambda: gate3.result(5)) for _ in range(4)]
    wait_until(lambda: pool.live_workers() == 4)
    gate3.set_result(1)
    for f in fs:
        f.result(5)
    wait_until(lambda: pool.live_workers() == 1)
    assert pool.shutdown(timeout=5) is True and pool.live_workers() == 0
    print("ok")
```

Test run (`python3 thread_pool.py`, Python 3.12.9, exit code 0):

```text
ok
```

Things to point at when you present it:

1. `submit`: one critical section for check + append.
2. `_worker`: `while not tasks and not closed` is the Mesa loop. `finally` restores `_idle` even if `wait` is interrupted.
3. The task runs after the `with self._lock:` block ends.
4. `shutdown` copies `_threads` under the lock, then joins **outside** it (joining while holding the lock would block workers that need it to exit).
5. `join(timeout)` with a deadline built from `time.monotonic()`. After a timed join, call `is_alive()`: a timeout alone is not success.

## 7. Delayed tasks: a timed wait on the earliest deadline

A common follow-up (the handoff's "delayed scheduler"): run `fn` after `delay` seconds. Use a min-heap of `(deadline, seq, fn)` and one worker. The worker waits **until the earliest deadline** with a timed `wait`. When a new task with an **earlier** deadline arrives, `schedule` calls `notify`, so the worker wakes up and re-plans. `seq` breaks ties so functions are never compared.

File: `delayed_scheduler.py`

```python
import heapq
import threading
import time


# Run a function after a delay, on one worker thread.
# _cond's lock guards _heap, _seq, _closed and _errors.
# The worker sleeps with a TIMED wait until the earliest deadline. A new earlier task wakes it up.
class DelayedScheduler:
    def __init__(self):
        self._cond = threading.Condition()
        # heap of (deadline, seq, fn). seq breaks ties so fn is never compared.
        self._heap = []
        self._seq = 0
        self._closed = False
        # exceptions raised by tasks (never swallowed)
        self._errors = []
        self._thread = threading.Thread(target=self._run)
        self._thread.start()

    def schedule(self, delay, fn):
        with self._cond:
            if self._closed:
                raise RuntimeError("closed")
            self._seq += 1
            heapq.heappush(self._heap, (time.monotonic() + delay, self._seq, fn))
            # the new task may be due before the one the worker is sleeping for
            self._cond.notify()

    def _run(self):
        while True:
            with self._cond:
                while True:
                    if self._closed and not self._heap:
                        return
                    if not self._heap:
                        self._cond.wait()
                        continue
                    left = self._heap[0][0] - time.monotonic()
                    # on shutdown we stop waiting and run what is left right away
                    if left <= 0 or self._closed:
                        fn = heapq.heappop(self._heap)[2]
                        break
                    self._cond.wait(left)
            # run outside the lock; keep the error so the caller can see it
            try:
                fn()
            except Exception as e:
                with self._cond:
                    self._errors.append(e)

    def errors(self):
        with self._cond:
            return list(self._errors)

    # graceful (default): queued tasks still run, right now, even if not yet due.
    # cancel_pending=True: queued tasks are dropped. Say which one you pick. Joins the worker.
    def shutdown(self, cancel_pending=False):
        with self._cond:
            self._closed = True
            if cancel_pending:
                self._heap.clear()
            self._cond.notify_all()
        self._thread.join()


if __name__ == "__main__":
    s = DelayedScheduler()
    order = []
    g = threading.Lock()

    def note(name):
        with g:
            order.append(name)

    # a task due in 30 seconds: the worker goes to sleep for 30 seconds
    s.schedule(30, lambda: note("slow"))
    # let the worker reach its timed wait (a guess is fine here: if it is late, the test still passes)
    time.sleep(0.05)
    s.schedule(0.05, lambda: note("fast"))
    s.schedule(0.05, lambda: note("fast2"))
    # behaviour check: the worker must wake early and run both fast tasks long before 30 s
    end = time.monotonic() + 10
    while time.monotonic() < end:
        with g:
            if len(order) >= 2:
                break
        time.sleep(0.005)
    with g:
        assert order == ["fast", "fast2"], order
    # graceful shutdown runs the not-yet-due task now
    s.shutdown()
    assert order == ["fast", "fast2", "slow"]

    # errors are kept, not swallowed
    s2 = DelayedScheduler()
    s2.schedule(0, lambda: 1 // 0)
    s2.schedule(0, lambda: note("after error"))
    s2.shutdown()
    assert len(s2.errors()) == 1 and isinstance(s2.errors()[0], ZeroDivisionError)
    assert order[-1] == "after error"

    # immediate shutdown drops tasks that are not due
    s3 = DelayedScheduler()
    s3.schedule(30, lambda: note("dropped"))
    s3.shutdown(cancel_pending=True)
    assert "dropped" not in order
    print("order:", order)
    print("ok")
```

Test run (`python3 delayed_scheduler.py`, Python 3.12.9, exit code 0):

```text
order: ['fast', 'fast2', 'slow', 'after error']
ok
```

The scheduler keeps task errors in a list (`errors()`) and does not swallow them. The test no longer asserts a wall-clock bound: it schedules a task 30 seconds away, then adds two near tasks, and asserts that the near ones ran (long before 30 s) and the far one did not. Why not one long `time.sleep(10)`? A sleeping thread cannot be woken early, so a task due in 1 second would run late. Use `Condition.wait(timeout)`. Use `time.monotonic()`: it does not jump when someone changes the wall clock.

For the dependency scheduler (DAG of jobs on your own pool, fail-fast), see [A01-dependency-job-scheduler](../../example-questions/A01-dependency-job-scheduler.md) and [A02-dependency-graph-with-retention](../../example-questions/A02-dependency-graph-with-retention.md).

## 7b. Testing concurrent code without false confidence

| Do | Do not |
|---|---|
| Assert **final state**: 2 producers x 100 items = 200 items, each once. | Assert one particular interleaving. |
| Use **handshakes** (a started Future, a polled state method with a `time.monotonic` deadline). | `sleep(0.05)` and hope a thread is waiting. |
| `join(timeout)` then check `is_alive()`. A timeout alone is not a pass. | Join with no timeout in a test (a deadlock hangs the run). In this pack every script runs under `perl -e 'alarm shift; exec @ARGV' 60 ...`. |
| Capture worker errors in Futures or a list, and assert the list is empty. | Trust that a crashed thread fails the test. It does not. |
| Think of a bad schedule and **force** it (as lessons 01 and 07 do). | Treat one green run as proof. |

## 8. Common mistakes

| Mistake | Effect |
|---|---|
| Running the task while holding the pool lock | Pool serialised; a task that calls `submit` deadlocks. |
| Checking `_closed` outside the lock | Task accepted after shutdown; never runs. |
| `if` instead of `while` in the worker wait | Worker pops from an empty queue. |
| Not catching exceptions in the worker | Worker thread dies silently; pool shrinks. |
| `shutdown` forgets `notify_all` | Idle workers sleep forever; `join` hangs. |
| Joining threads while holding the lock | Deadlock: exiting workers need the lock. |
| `daemon=True` and no join | Tasks can be cut off at exit. |
| A task that waits for another task in the same pool | Possible deadlock. State it as a limit. |
| Using `time.time()` for timeouts | Breaks when the clock changes. Use `monotonic`. |
| Asserting `elapsed < 0.4` in a test | Fails on a busy machine. Assert behaviour (order, state), not seconds. |
| Testing with `sleep` to "let the worker start" | Flaky. Use a started-Future handshake, as the test does. |

## 9. How it shows up in the interview

**Question files:** [A20-delayed-and-periodic-task-scheduler](../../example-questions/A20-delayed-and-periodic-task-scheduler.md) (the delayed-task idea of section 7, and periodic tasks), [A19-rate-limiter](../../example-questions/A19-rate-limiter.md), [A05-bounded-queue-and-thread-pool](../../example-questions/A05-bounded-queue-and-thread-pool.md) (the most named prompt), [A08-submit-work-block-until-complete](../../example-questions/A08-submit-work-block-until-complete.md), [A01-dependency-job-scheduler](../../example-questions/A01-dependency-job-scheduler.md), [A02-dependency-graph-with-retention](../../example-questions/A02-dependency-graph-with-retention.md), [A07-web-crawler-multithreaded](../../example-questions/A07-web-crawler-multithreaded.md), [A13-single-reader-many-writers-pipeline](../../example-questions/A13-single-reader-many-writers-pipeline.md). Behavioral: [22-your-multithreading-experience](../../../behavioral/22-your-multithreading-experience.md).

### OA-style MCQs

**Q1.** Why run user tasks outside the pool lock?
A) speed only  B) a blocking task would freeze the pool, and a task that submits would deadlock  C) Python requires it  D) to avoid notify
**Answer: B.**

**Q2.** `submit` checks `_closed` without the lock, then appends under the lock. Failure?
A) none  B) a task can be accepted after shutdown and never run  C) deadlock  D) duplicate task
**Answer: B.**

**Q3.** After `shutdown(wait=False)` the main thread exits at once. Accepted tasks:
A) are cancelled always  B) continue unless the contract says to cancel (non-daemon workers finish them)  C) run twice  D) raise
**Answer: B.** State your contract clearly.

**Q4.** A pool of 2 workers. Task A submits task B to the same pool and waits for `B.result()`. Two copies of A run at once. Result?
A) fine  B) possible deadlock: both workers wait, nobody runs B  C) B runs first  D) exception
**Answer: B.**

**Q5.** Which waits are correct for a 5-second timeout on `result()`?
A) `time.sleep(5)` then check  B) `cond.wait_for(pred, timeout=5)` or a loop with `time.monotonic()`  C) `while not done: pass`  D) `time.time()` deadline
**Answer: B.**

### Likely follow-ups

- "What if a task throws?" Caught in the worker, stored in the Future, re-raised at `result()`. The worker lives on.
- "What does shutdown do with running tasks?" Waits for them. Python cannot kill a thread. Offer cooperative cancellation: tasks check a flag.
- "How do threads get reclaimed?" Timed wait plus `live > core`.
- "How do you test for no leaked thread?" `shutdown(timeout=...)` returns whether all threads ended; assert `is_alive()` is False for each.
- "Add a bounded queue (backpressure)." Make `submit` wait on a `not_full` condition when `len(tasks) == cap`. See [A05-bounded-queue-and-thread-pool](../../example-questions/A05-bounded-queue-and-thread-pool.md).
- "Priority tasks?" Replace the deque with a heap of `(priority, seq, task)`.

## 10. Say it like this

> "I keep one lock that guards the task queue, the closed flag and the worker counts. `submit` checks the closed flag and appends in the same critical section, so a task is either accepted and will run, or rejected with an error. Workers wait on a condition in a while loop. They take a task, release the lock, run it, and store the result or the exception in a Future. Shutdown sets the flag, wakes everyone, and joins every thread with a deadline. Graceful shutdown runs all accepted tasks. Immediate shutdown drops queued tasks and fails their Futures. For extra threads I use a timed wait with `time.monotonic`, so they leave after the keep-alive and the pool shrinks back to its core size. I will ask which classes are allowed first."
