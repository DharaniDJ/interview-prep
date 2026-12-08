# A08: submitWork and blockUntilComplete

Family: schedulers and workers. Source: pack System Coding bank, row A8. Difficulty in the pack: **Medium-hard**. Tier: not tiered (the pack's Tier 1 names the bounded queue + thread pool, the same building block, see [A05](A05-bounded-queue-and-thread-pool.md)).

Back to the [questions index](00-index.md). Related: [A05 bounded queue and thread pool](A05-bounded-queue-and-thread-pool.md), [A01 dependency job scheduler](A01-dependency-job-scheduler.md), [condition variables](../lessons/2-concurrency/05-condition-variables.md), [thread pools and shutdown](../lessons/2-concurrency/12-thread-pools-and-shutdown.md).

## 1. The prompt

> Worker interface: `submitWork()` returns immediately; `blockUntilComplete()` blocks until all tasks finish.
> (Pack, row A8.)

The pack gives only this line. It does not say how to handle exceptions, or work added while waiting. Those are the hidden parts of the question, and the task for you is to raise them. My reading of them is in the assumptions.

## 2. What the interviewer tests

| They look at | What a good answer shows |
|---|---|
| Interface thinking | "Returns immediately" means a queue and worker threads, not running inline |
| Counting | A counter of unfinished tasks. The tricky part is when to decrement |
| Waiting | `wait` in a loop on a predicate (`pending == 0`), notify on the transition to 0 |
| Failure | A task that raises must not kill a worker or hang `blockUntilComplete` |
| Dynamic work | A task that submits tasks, and a thread that submits while another waits |
| Shutdown | Threads are joined. Submit after close is refused |

## 3. Clarifying questions (with defaults)

| Question | Default |
|---|---|
| Is `submitWork` given a callable (no arguments)? | Yes: `submit_work(task)` where `task()` takes no arguments |
| How many worker threads? | A constructor parameter, default 4 |
| Does `blockUntilComplete` wait for work submitted **during** the wait? | Yes: it returns only when there is no queued or running work (all work, including late and nested) |
| Can a task call `submitWork`? | Yes |
| Can a task call `blockUntilComplete`? | No. That would wait for itself forever, so my code raises `RuntimeError` |
| What if a task raises? | Other tasks still run. `blockUntilComplete` re-raises all errors as one exception group (`BaseExceptionGroup`) and clears the list |
| Can I call `blockUntilComplete` again later and reuse the worker? | Yes |
| Can many threads call `blockUntilComplete`? | Yes. All wake when the work is done |
| What about results (futures)? | Not asked. A follow-up |
| Shutdown? | A `close()` that finishes queued work, stops threads, joins them |
| Order of execution | FIFO start order. No guarantee about finish order (parallel) |
| Are `queue` and `concurrent.futures` allowed? | No. **Ask the interviewer** |

## 4. Assumptions

1. Camel case in the prompt (`submitWork`) maps to Python names `submit_work` and `block_until_complete`. The code also defines the original names as aliases.
2. "All tasks" means all tasks submitted so far, including those added while waiting, until I observe nothing queued or running.
3. A new `submit_work` after `block_until_complete` returned starts a new round. That is allowed.
4. Python 3.12: `BaseExceptionGroup` and `ExceptionGroup` are built in (added in 3.11, [Python docs](https://docs.python.org/3/library/exceptions.html)). `BaseExceptionGroup(...)` returns an `ExceptionGroup` when every error is an `Exception`, and it can also wrap `SystemExit` and `KeyboardInterrupt`; `ExceptionGroup` itself cannot.

## 5. The API

```text
Worker(num_threads=4)
submit_work(task)            # returns at once; RuntimeError after close
block_until_complete()       # blocks until pending == 0; raises an exception group if any task failed
close()                      # finishes queued work, stops and joins all threads
```

## 6. Single-threaded versions

### 6.1 Brute force: run the task inside `submit_work`

Like a waiter who cooks the meal at your table. Easy, but you cannot order again until it is ready.

```python
# Brute force (single-threaded): run each task right inside submit_work. It does not return at once.
class WorkerBrute:
    def __init__(self):
        self.errors = []

    def submit_work(self, task):
        # Not what the prompt wants: the caller waits for the task here.
        try:
            task()
        except Exception as exc:
            self.errors.append(exc)

    def block_until_complete(self):
        # Nothing to wait for, all work is already done.
        errors, self.errors = self.errors, []
        if errors:
            raise ExceptionGroup("tasks failed", errors)


if __name__ == "__main__":
    w = WorkerBrute()
    out = []
    w.submit_work(lambda: out.append(1))
    w.submit_work(lambda: 1 / 0)
    try:
        w.block_until_complete()
        raise SystemExit("expected ExceptionGroup")
    except ExceptionGroup as eg:
        assert isinstance(eg.exceptions[0], ZeroDivisionError)
    assert out == [1]
    print("brute force OK")
```

Test run:

```text
$ python3 a08_brute.py
brute force OK
```
Result: PASS

This breaks the contract "returns immediately". `block_until_complete` has nothing to wait for.

### 6.2 Better: queue now, run later

`submit_work` only puts the task in a `deque`. `block_until_complete` runs tasks until the queue is empty. The loop handles tasks that add new tasks: it keeps going until the queue is truly empty.

```python
# Better, still single-threaded: submit only queues. block_until_complete runs the queue.
from collections import deque


class WorkerSingle:
    def __init__(self):
        self._queue = deque()
        self._errors = []

    def submit_work(self, task):
        # Returns at once: we only remember the task.
        self._queue.append(task)

    def block_until_complete(self):
        # Work can add more work while we run, so loop until the queue is empty.
        while self._queue:
            task = self._queue.popleft()
            try:
                task()
            except Exception as exc:
                self._errors.append(exc)
        errors, self._errors = self._errors, []
        if errors:
            raise ExceptionGroup("tasks failed", errors)


if __name__ == "__main__":
    w = WorkerSingle()
    out = []
    # A task that submits a child task: the child must run before block_until_complete returns.
    w.submit_work(lambda: (out.append("parent"), w.submit_work(lambda: out.append("child"))))
    w.submit_work(lambda: out.append("second"))
    assert out == []
    w.block_until_complete()
    assert out == ["parent", "second", "child"], out
    print("single-threaded OK", out)
```

Test run:

```text
$ python3 a08_single.py
single-threaded OK ['parent', 'second', 'child']
```
Result: PASS

Cost: submit O(1). Block O(total task time). It is still one thread, so nothing runs in parallel. It shows the shape we need: a queue plus a "nothing left" check.

## 7. Thought process: make it thread-safe

1. Shared: the task queue and a counter of unfinished tasks (`pending`). Many threads submit; many workers pop.
2. What does `block_until_complete` wait for? A **state**: `pending == 0`. That is a Condition, with the check in a `while` loop (use `wait_for`, which does the loop for you). Two kinds of thread sleep: idle workers (waiting for a task) and callers of `block_until_complete` (waiting for zero). Give each kind its **own Condition on the same lock**. With one shared Condition, `submit_work`'s `notify()` can wake a caller instead of an idle worker. The caller sees `pending != 0`, sleeps again, and the new task sits in the queue (a lost wake-up). I reproduced this with test 6 below.
3. When does `pending` change?
   - `+1` in `submit_work`, under the lock.
   - `-1` when a task **finishes** (not when it starts).
4. The key detail for nested work: a running task `P` submits child `C`. `submit_work` does `pending += 1` for `C` while `P` is still counted. Only then does `P` finish and do `pending -= 1`. So `pending` never touches 0 between them, and the waiter does not wake too early. If you decremented when the task **started**, the waiter could wake while `P` was still about to add children.
5. Notify when `pending` reaches 0. Also, `submit_work` notifies one worker.
6. A task can raise. The worker catches it, stores it, and still does `pending -= 1`. If you forget the decrement, `block_until_complete` hangs forever.
7. Run the task **outside** the lock.
8. GIL: `pending += 1` is read-modify-write. The GIL does not make multi-step updates atomic, so the lock is needed.
9. Catch `BaseException` around the task, not only `Exception`. A task that raises `SystemExit` would otherwise kill its worker before the decrement, and `block_until_complete` would hang.
10. Shutdown: `close` waits for pending 0, sets `closed`, `notify_all`, joins each thread. Workers exit only when the queue is empty and `closed` is true.

## 8. Thread-safe code

```python
# Thread-safe Worker: N worker threads, one Lock, two Conditions, a deque of tasks.
import threading
import time
from collections import deque


class Worker:
    def __init__(self, num_threads=4):
        # One lock guards: _tasks, _pending, _errors, _closed.
        self._lock = threading.Lock()
        # Idle workers sleep here. They wait for "a task is queued" or "closed".
        self._work = threading.Condition(self._lock)
        # block_until_complete callers sleep here. They wait for "pending == 0".
        self._idle = threading.Condition(self._lock)
        self._tasks = deque()
        # Tasks submitted and not yet finished = queued + running.
        self._pending = 0
        self._errors = []
        self._closed = False
        self._threads = [threading.Thread(target=self._loop, name=f"worker-{i}") for i in range(num_threads)]
        for t in self._threads:
            t.start()

    def submit_work(self, task):
        with self._lock:
            if self._closed:
                raise RuntimeError("worker is closed")
            self._tasks.append(task)
            # Count the task BEFORE a running parent finishes, so pending never hits 0 too early.
            self._pending += 1
            # Only idle workers sleep on _work, so waking one is always the right one.
            self._work.notify()

    submitWork = submit_work

    def block_until_complete(self):
        # A task that calls this would wait for itself forever, so refuse it.
        if threading.current_thread() in self._threads:
            raise RuntimeError("a task must not call block_until_complete")
        with self._lock:
            # wait_for re-checks the test in a loop.
            self._idle.wait_for(lambda: self._pending == 0)
            errors, self._errors = self._errors, []
        if errors:
            raise BaseExceptionGroup("tasks failed", errors)

    blockUntilComplete = block_until_complete

    def close(self):
        # Finish what is queued, stop the threads, join every one.
        # Errors, if any, stay in the list for the caller to collect with block_until_complete.
        with self._lock:
            self._idle.wait_for(lambda: self._pending == 0)
            self._closed = True
            self._work.notify_all()
        for t in self._threads:
            t.join()

    def _loop(self):
        while True:
            with self._lock:
                # Wait in a loop: sleep while there is nothing to do and we are not closing.
                while not self._tasks and not self._closed:
                    self._work.wait()
                if not self._tasks:
                    return
                task = self._tasks.popleft()
            # Run the task OUTSIDE the lock.
            error = None
            try:
                task()
            except BaseException as exc:
                # BaseException too, so SystemExit in a task cannot kill the worker or hang the waiter.
                error = exc
            with self._lock:
                if error is not None:
                    self._errors.append(error)
                self._pending -= 1
                if self._pending == 0:
                    # Only waiters sleep on _idle.
                    self._idle.notify_all()


if __name__ == "__main__":
    base = threading.active_count()

    # 1. submit returns at once; block waits for the work.
    w = Worker(4)
    done = []
    lock = threading.Lock()

    def slow(i):
        time.sleep(0.2)
        with lock:
            done.append(i)

    t0 = time.monotonic()
    for i in range(4):
        w.submit_work(lambda i=i: slow(i))
    submit_time = time.monotonic() - t0
    # submit must be much shorter than one task (0.2 s), and no task is finished yet.
    assert submit_time < 0.05, submit_time
    assert len(done) < 4
    w.block_until_complete()
    total = time.monotonic() - t0
    assert sorted(done) == [0, 1, 2, 3]
    # Parallel: 4 tasks of 0.2 s take clearly less than the 0.8 s of one after another.
    assert total < 0.75, total
    print(f"1 ok: submit took {submit_time * 1000:.1f} ms, whole batch {total:.2f} s")

    # 2. A task raises: other tasks still run, the error comes out of block_until_complete.
    out = []
    w.submit_work(lambda: out.append("ok"))
    w.submit_work(lambda: 1 / 0)
    w.submit_work(lambda: out.append("ok2"))
    try:
        w.block_until_complete()
        raise SystemExit("expected ExceptionGroup")
    except BaseExceptionGroup as eg:
        assert [type(e) for e in eg.exceptions] == [ZeroDivisionError]
    assert sorted(out) == ["ok", "ok2"]
    # Error list was cleared: the next wait is clean, and the pool still works.
    w.submit_work(lambda: out.append("after"))
    w.block_until_complete()
    assert "after" in out
    print("2 ok: exception reported, workers survived")

    # 3. Tasks that submit tasks (a tree 3 levels deep, 1 + 3 + 9 + 27 = 40 tasks).
    count = [0]

    def node(depth):
        with lock:
            count[0] += 1
        if depth < 3:
            for _ in range(3):
                w.submit_work(lambda d=depth + 1: node(d))

    w.submit_work(lambda: node(0))
    w.block_until_complete()
    assert count[0] == 40, count[0]
    print("3 ok: nested submits all finished before block returned")

    # 4. Other threads keep submitting while main is waiting.
    total_count = [0]

    def inc():
        with lock:
            total_count[0] += 1

    def producer():
        for _ in range(500):
            w.submit_work(inc)

    producers = [threading.Thread(target=producer) for _ in range(8)]
    for p in producers:
        p.start()
    # Wait for the producers first, so we know every task is submitted; then block.
    for p in producers:
        p.join()
    w.block_until_complete()
    assert total_count[0] == 4000, total_count[0]
    print("4 ok: 8 producers x 500 tasks = 4000 ran")

    # 5. Submit while another thread is already blocked in block_until_complete.
    results = []
    w.submit_work(lambda: (time.sleep(0.2), results.append("first")))
    waiter_done = []

    def waiter():
        w.block_until_complete()
        waiter_done.append(len(results))

    wt = threading.Thread(target=waiter)
    wt.start()
    time.sleep(0.05)
    # The waiter is blocked now. This late task must also finish before it returns.
    w.submit_work(lambda: (time.sleep(0.1), results.append("late")))
    wt.join()
    assert sorted(results) == ["first", "late"] and waiter_done == [2], (results, waiter_done)
    print("5 ok: work submitted during the wait was waited for")

    # 6. Lost wake-up probe (the bug a single Condition has): an idle worker must be woken
    # even when a waiter sleeps on the same lock. Worker 1 is stuck in task A until C runs.
    w.close()
    w2 = Worker(2)
    c_ran = []
    a_started = []
    a_finished = []

    def task_a():
        a_started.append(1)
        # A spins until C has run. If C never runs, A gives up after 3 s.
        deadline = time.monotonic() + 3
        while not c_ran and time.monotonic() < deadline:
            time.sleep(0.005)
        a_finished.append(bool(c_ran))

    w2.submit_work(task_a)
    # Task B keeps worker 2 busy for a moment.
    b_done = []
    w2.submit_work(lambda: (time.sleep(0.3), b_done.append(1)))
    while not a_started:
        time.sleep(0.005)
    time.sleep(0.05)
    # The waiter goes to sleep FIRST (while B still runs), so it is the oldest sleeper.
    wt2 = threading.Thread(target=lambda: w2.block_until_complete())
    wt2.start()
    # Worker 2 finishes B and goes idle AFTER the waiter. Now a lone notify() would pick the waiter.
    while not b_done:
        time.sleep(0.005)
    time.sleep(0.1)
    # Now submit C. The idle worker 2 must wake up and run it.
    w2.submit_work(lambda: c_ran.append(1))
    wt2.join()
    assert a_finished == [True], "idle worker was not woken: lost wake-up"
    w2.close()
    print("6 ok: idle worker woke up while a waiter was sleeping")

    # 7. A task that raises SystemExit must not hang block_until_complete.
    w3 = Worker(1)
    w3.submit_work(lambda: (_ for _ in ()).throw(SystemExit(3)))
    try:
        w3.block_until_complete()
        raise SystemExit("expected ExceptionGroup")
    except BaseExceptionGroup as eg:
        assert isinstance(eg.exceptions[0], SystemExit)
    # The worker is still alive and works.
    w3.submit_work(lambda: None)
    w3.block_until_complete()
    w3.close()
    print("7 ok: SystemExit in a task was reported, no hang")

    # 8. A task that calls block_until_complete gets an error, not a hang.
    w4 = Worker(1)
    w4.submit_work(lambda: w4.block_until_complete())
    try:
        w4.block_until_complete()
        raise SystemExit("expected ExceptionGroup")
    except BaseExceptionGroup as eg:
        assert isinstance(eg.exceptions[0], RuntimeError)
    w4.close()
    print("8 ok: self-wait refused")

    # 9. Submit after close is refused; no thread leaked.
    try:
        w4.submit_work(lambda: None)
        raise SystemExit("expected RuntimeError")
    except RuntimeError:
        pass
    assert threading.active_count() == base
    print("9 ok: closed, no leaked threads")
```

## 9. What each lock guards, and why no deadlock or starvation

| Lock | Guards | Held while |
|---|---|---|
| `self._lock` (one Lock; both Conditions `_work` and `_idle` use it) | `_tasks`, `_pending`, `_errors`, `_closed` | Push or pop a task, change the counter. Never while a task runs |

| Question | Answer |
|---|---|
| Deadlock? | One lock. Tasks run without it, so a task can call `submit_work` without blocking on a lock held by its own thread. A task that calls `block_until_complete` would wait for itself: not allowed (documented) |
| Lost wake-up? | Predicate checked under the lock inside `wait_for`; `pending` changes and the notify also happen under the lock. Idle workers sleep only on `_work`, waiters only on `_idle`, so `notify()` on `_work` always wakes a worker. Test 6 fails if you merge the two Conditions into one |
| Spurious or early wake? | `wait_for` re-checks the predicate. A waiter woken at 0, whose new submit arrived before it got the lock, keeps waiting. That is the "wait for quiet" behavior |
| Starvation? | Tasks start in FIFO order. If producers submit forever, a waiter may wait forever: that is the cost of "wait until quiet". The alternative is "wait for tasks submitted before this call" (a snapshot). I say this in the follow-ups |
| Thread leak? | `close` joins all workers. The test compares thread counts |
| Worker death | A task exception is caught, so workers never die from a task error |

## 10. Dry run

`Worker(2)`. Main submits `A` and `B`, then calls `block_until_complete`. `A` submits a child `C` while running.

| Step | State | What happens |
|---|---|---|
| 1 | `pending=1` | `submit_work(A)`; notify one idle worker. Returns at once |
| 2 | `pending=2` | `submit_work(B)`; notify. Returns at once |
| 3 | `pending=2` | Main calls `block_until_complete`: predicate `pending==0` is false, so it sleeps |
| 4 | tasks=[] | T1 takes A, T2 takes B, both run outside the lock |
| 5 | `pending=3` | A calls `submit_work(C)`: counter is up **before** A finishes |
| 6 | `pending=2` | A finishes: `pending -= 1`. Not 0, so no wake-up |
| 7 | `pending=1` | B finishes. T2 takes C from the queue |
| 8 | `pending=0` | C finishes. `pending==0`: `_idle.notify_all()`. Main wakes, predicate true, returns |
| 9 | | If C had raised: the error is stored, `pending` still decremented, and main gets an exception group |

## 11. Tests

| Kind | Check |
|---|---|
| Returns at once | 4 tasks of 0.2 s: submit time is under 0.1 s, and the batch takes about 0.2 s (parallel), not 0.8 s |
| Ordering and completeness | After block returns, all results are present |
| Exceptions | One task raises: the others still run, an exception group is raised, and the worker still works after. A task that raises `SystemExit` is reported too (test 7) |
| Lost wake-up | Test 6: a waiter sleeps first, worker 2 goes idle after it, then a task is submitted. It must run. I ran the same script with one shared Condition and it failed this test |
| Self-wait | A task that calls `block_until_complete` gets `RuntimeError` (test 8) |
| Work during the run | Tree of nested submits (40 tasks) all finish before block returns |
| Concurrency stress | 8 producer threads x 500 tasks: all 4,000 ran |
| Work submitted during the wait | A second thread is already blocked when a late task is submitted. It waits for the late task too |
| Shutdown | `close()` joins all threads. Submit after close raises. Thread count is back to the start |

Test run (real output):

```text
$ python3 a08_threadsafe.py
1 ok: submit took 0.0 ms, whole batch 0.21 s
2 ok: exception reported, workers survived
3 ok: nested submits all finished before block returned
4 ok: 8 producers x 500 tasks = 4000 ran
5 ok: work submitted during the wait was waited for
6 ok: idle worker woke up while a waiter was sleeping
7 ok: SystemExit in a task was reported, no hang
8 ok: self-wait refused
9 ok: closed, no leaked threads
```
Result: PASS

## 12. Complexity

| | Compute | Waiting |
|---|---|---|
| `submit_work` | O(1) | Lock only |
| `block_until_complete` | O(1) per wake-up | Until all work is done: the wait is the task time, not CPU of the waiter |
| Worker loop | O(1) per task | Idle workers sleep in `wait` (no CPU) |
| Space | O(queued tasks) | n/a |
| Throughput | Limited by the one lock (O(1) hold) and by task time. CPU-bound tasks do not speed up with threads in CPython (GIL); tasks that wait (I/O, sleep) do | |

## 13. How to present it in a 45-minute round

| Minute | Do |
|---|---|
| 0-5 | Read. Ask the questions: exceptions, work during the wait, which classes are allowed |
| 5-8 | Say "submit must return at once, so I need worker threads and a queue" |
| 8-14 | Single-threaded: queue + run loop. Show the nested-submit loop |
| 14-18 | Say the plan: counter `pending`, Condition, decrement after finish |
| 18-32 | Code the thread-safe `Worker` |
| 32-40 | Tests: timing, exception, nested, stress |
| 40-45 | `close`, snapshot vs quiet semantics, follow-ups |

## 14. Follow-ups, with spoken answers

**Q: A task raises. What do you do?**
"The worker catches it, stores it, and still decrements the counter. So `block_until_complete` does not hang. When it returns, I raise all stored errors together as one exception group and clear the list. Other tasks are not stopped. If you want fail-fast, I would set a flag so workers skip the rest, like in [A01](A01-dependency-job-scheduler.md)."

**Q: What about work submitted while someone waits?**
"My rule: wait until nothing is queued or running. A task that submits children raises the counter before it finishes, so the counter never drops to zero by mistake. For late work from another thread: if it arrives before the counter hits zero, the waiter waits for it. If it arrives after, it belongs to the next round."

**Q: What if producers never stop? The waiter waits forever.**
"That is the cost of 'wait until quiet'. The other rule is a snapshot: wait for the tasks submitted before this call. For that I give each task a number and count how many of the first N are done. I would ask the interviewer which one they want."

**Q: Scale: 1 million tasks?**
"Queue memory is one entry per task. I can cap the queue (a bounded queue, like [A05](A05-bounded-queue-and-thread-pool.md)) so `submit_work` blocks when full; then it does not return at once, so I ask if that is OK. For CPU-bound tasks in Python I would use processes, but processes are outside the rules here."

**Q: Memory limits?**
"The queue holds task references. A bounded queue with back-pressure is the fix. I keep the error list small: if many tasks fail, I keep the first 100 and a count."

**Q: Timeouts?**
"`block_until_complete(timeout)`: use `wait_for(pred, timeout)`, which returns False when the time is up. I return a flag or raise `TimeoutError`. The tasks keep running; Python cannot kill a thread."

**Q: Shutdown?**
"`close` waits for pending 0, sets `closed`, wakes all workers with `notify_all`, and joins them. Workers leave only when the queue is empty and `closed` is true. `submit_work` after close raises. For a hard stop, I would clear the queue under the lock and decrement `pending` by its size."

**Q: Fairness?**
"Tasks start in FIFO order. All workers are equal. If some tasks are urgent I use a heap with a sequence number."

**Q: Can the number of threads grow?**
"Not here. Fixed threads keep the memory known. A task that blocks forever uses one thread forever, and enough of them stop the pool, so I would add timeouts."

**Q: Why `notify` in submit and `notify_all` at zero? Why two Conditions?**
"One new task needs one worker, so `notify` on the workers' Condition is enough. At zero I wake every caller of `block_until_complete`, so I use `notify_all` on the callers' Condition. They are two Conditions on one lock. If I used one Condition, `notify()` could wake a caller instead of an idle worker. The caller would see pending is not zero and go back to sleep. The task would wait in the queue until a busy worker finished. The easy fix is to call `notify_all` in submit. The clean fix is two Conditions."

## 15. Common mistakes

| Mistake | Fix |
|---|---|
| Running the task inside `submit_work` | Queue it. Return at once |
| Decrementing `pending` when a task starts | Decrement after it ends. Else nested work races |
| Forgetting to decrement when the task raises | Catch the exception, then decrement. Otherwise `block` hangs |
| Running tasks while holding the lock | Run outside |
| `if pending == 0: wait()` | `wait_for` or a `while` loop |
| Busy-waiting (`while pending: time.sleep(0.01)`) | Condition. No polling |
| Worker thread dies on an exception | Catch `BaseException` inside the loop (a task can raise `SystemExit`) |
| One Condition for idle workers and for waiters | `notify()` can wake the wrong sleeper and a task waits. Two Conditions on one lock, or `notify_all` |
| Not joining the threads | `close()` joins. Check the thread count in tests |
| Task calls `block_until_complete` | Waits for itself. Refuse it with `RuntimeError` (check the current thread) |
| Saying "the GIL makes `+= 1` atomic" | The GIL does not make multi-step updates atomic |

## 16. Say it like this

"I will ask three things. What if a task raises? What about work submitted while someone is waiting? And can I use only Thread, Lock and Condition?

First idea: run the task inside submit_work. That breaks the rule that submit returns at once.

Better: submit_work puts the task in a queue and returns. Worker threads take tasks. To know when everything is done, I keep a counter, pending. It is the number of tasks that are queued or running. block_until_complete waits until pending is zero.

The detail is when to decrement. I add one in submit_work, and I subtract one only after a task finishes. So if a task submits a child, the counter goes up before the parent finishes, and it never reaches zero by mistake.

I use one lock with two Conditions. The lock guards the queue, the counter, the error list and the closed flag. Idle workers sleep on one Condition. Callers of block_until_complete sleep on the other. With one Condition, a notify could wake the wrong sleeper and the new task would wait. Workers wait in a while loop. They run the task outside the lock. If the task raises, even SystemExit, I store the error, and I still decrement. Otherwise block would wait forever. When pending reaches zero, I call notify_all on the callers' Condition. block_until_complete raises an exception group if there are errors.

close waits for zero, sets closed, wakes everyone and joins every thread. The GIL does not make plus-equals atomic, so I need the lock. There is one lock and tasks run without it, so there is no deadlock. A task that calls block_until_complete gets an error. The one rule: a task must not call block_until_complete, because it would wait for itself."

## 17. Sources and notes

- Prompt, difficulty: SDE2 research pack (opened), section 4 row A8. The pack says nothing else about this question.
- OSTEP [threads-cv.pdf](https://pages.cs.wisc.edu/~remzi/OSTEP/threads-cv.pdf) (opened): Mesa semantics and the rule to always use a `while` loop; the producer/consumer and broadcast discussion. I opened [threads-sema.pdf](https://pages.cs.wisc.edu/~remzi/OSTEP/threads-sema.pdf) too; I did not use semaphores here because the rules for this prep forbid them in solutions.
- `ExceptionGroup` and `BaseExceptionGroup`: [Python docs, Built-in Exceptions](https://docs.python.org/3/library/exceptions.html) (opened): added in 3.11; `BaseExceptionGroup` can wrap `SystemExit`, `ExceptionGroup` cannot. Code run on Python 3.12.9.
- Review fix (RV-4a): lost wake-up with one shared Condition, `SystemExit` hang, self-wait guard, looser timing asserts.
