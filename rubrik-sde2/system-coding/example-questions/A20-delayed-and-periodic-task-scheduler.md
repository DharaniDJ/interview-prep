# A20: Delayed and periodic task scheduler (one timer thread, a heap, no `Timer`)

Family: schedulers. Source: the review file `_review/review-rv-4a.md` (section 7) names two public candidate reports about a Rubrik task scheduler. The reviewer read them only through search snippets (the pages gave HTTP 403), and I did not open them either. The pack has no row for this. So the **prompt wording below is `[GUESS]`**. Level: not rated. Tier: not tiered.

Back to the [questions index](00-index.md). Related: [A05 bounded queue and thread pool](A05-bounded-queue-and-thread-pool.md) (the worker pool pattern), [A08 submit work, block until complete](A08-submit-work-block-until-complete.md), [A01 dependency job scheduler](A01-dependency-job-scheduler.md), lessons [condition variables](../lessons/2-concurrency/05-condition-variables.md), [thread pools and shutdown](../lessons/2-concurrency/12-thread-pools-and-shutdown.md) (it also has a short delayed-run example), [time-keeping and clocks](../lessons/1-virtualization/07-time-keeping-and-clocks.md).

## 1. The prompt

> `[GUESS]` Build a task scheduler. `schedule(task, delay)` runs `task` once after `delay` seconds. `schedule_at_fixed_rate(task, period)` runs `task` every `period` seconds. `cancel(id)` stops a task. It must be thread-safe. Do not use `threading.Timer` or a library scheduler.

If the interviewer allows only basic thread constructs, I build everything from `threading.Thread`, `Lock`, `Condition`, a list with `heapq`, and `deque`. Ask which classes are allowed. I do not use `queue`, `concurrent.futures`, `Timer`, `Event` or `Semaphore`.

## 2. What the interviewer tests

| They look at | What a good answer shows |
|---|---|
| Data structure | A min-heap on the due time. Not a thread per task. Not a scan of all tasks |
| Waiting | The timer thread sleeps with `Condition.wait(timeout)`. It does not poll in a loop |
| The classic bug | A new task that is due earlier than the one the timer sleeps for. The timer must wake up |
| Cancel | Lazy delete from the heap, and what cancel means for a task that is running |
| Periodic | Fixed rate (on a grid) versus fixed delay. What happens to missed periods |
| Separation | Timing thread does not run user code. Slow tasks must not delay the clock |
| Shutdown | Every thread is joined. You say what happens to waiting tasks |
| Testing | An injected clock, so tests do not sleep |

## 3. Clarifying questions to ask (with default answers)

| Question | Default answer I assume |
|---|---|
| Fixed rate (every 10 s on the grid) or fixed delay (10 s after the last run ends)? | Fixed rate, as named in the prompt. I mention fixed delay as a follow-up |
| What if the task takes longer than the period? | The same periodic task never runs twice at the same time. Next run starts when the first ends |
| Missed periods (the system was busy): run them all, or skip? | Default: catch up (run them back to back). A flag `skip_missed` jumps to the next grid point |
| What does `cancel` return? | True if no new run will start. False if unknown, finished, or a one-shot that already runs |
| Can `cancel` stop a task that is running? | No. It only stops future runs |
| What if a task raises? | Record the error, keep the worker alive. A periodic task keeps its schedule |
| How many tasks run at the same time? | A small fixed pool of workers, set at the start |
| What happens to waiting tasks at shutdown? | Tasks not yet due are dropped. Tasks already handed to a worker finish |
| Which clock? | Injected, default `time.monotonic` |
| Are `Timer`, `queue`, `concurrent.futures` allowed? | No |

## 4. Assumptions (say them out loud)

- The delay is in seconds, as a number. `0` means "as soon as possible".
- Task ids are unique integers.
- Tasks are plain no-argument callables.
- Order is by due time. Equal due times run in the order they were scheduled.
- A task can call `schedule` and `cancel` on the same scheduler, so user code never runs while the lock is held.
- One process.

## 5. The API

```python
class Scheduler:
    def __init__(self, workers=2, clock=time.monotonic): ...
    def schedule(self, task, delay) -> int
    def schedule_at_fixed_rate(self, task, period, initial_delay=0.0, skip_missed=False) -> int
    def cancel(self, task_id) -> bool
    def shutdown(self) -> None          # joins every thread
    # test helper: wake the timer after you move a fake clock
    def poke(self) -> None
```

## 6. The single-threaded version

**Brute force.** Keep a list of tasks. On each tick, scan all tasks and run those that are due. That is O(n) per tick, and the loop needs a tick (sleep 10 ms and look again) which wastes CPU or adds delay.

**Better.** A min-heap of `(due, seq, task_id)`. The next task to run is always `heap[0]`. `heappush` and `heappop` are O(log n). The `seq` number breaks ties, so equal due times keep their order, and Python never has to compare two callables. `cancel` removes the id from a dict, and the heap item is skipped when it comes to the top (lazy delete). This version has no threads and no sleeping: you tell it what time it is.

```python
import heapq
import itertools


# Single-threaded scheduler. There is no sleeping and no thread.
# The caller says what "now" is, and run_due(now) runs everything that is due.
# Brute force would scan all tasks on every tick: O(n) per tick.
# Better: a min-heap on the due time, so the next task is always at heap[0].
class SimpleScheduler:
    def __init__(self):
        # Heap items are (due, seq, task_id). seq breaks ties in the order of scheduling
        # and stops Python from ever comparing two task ids or two callables.
        self.heap = []
        self.tasks = {}
        self.seq = itertools.count()
        self.ids = itertools.count(1)

    def schedule(self, task, due):
        tid = next(self.ids)
        self.tasks[tid] = [task, None]
        heapq.heappush(self.heap, (due, next(self.seq), tid))
        return tid

    def schedule_at_fixed_rate(self, task, period, first_due):
        tid = next(self.ids)
        self.tasks[tid] = [task, period]
        heapq.heappush(self.heap, (first_due, next(self.seq), tid))
        return tid

    def cancel(self, tid):
        # Lazy delete: remove from the dict only. The heap item is skipped later.
        return self.tasks.pop(tid, None) is not None

    def run_due(self, now):
        ran = 0
        while self.heap and self.heap[0][0] <= now:
            due, _, tid = heapq.heappop(self.heap)
            entry = self.tasks.get(tid)
            if entry is None:
                continue
            task, period = entry
            if period is None:
                del self.tasks[tid]
            else:
                # Fixed rate: the next run is due + period, not now + period.
                heapq.heappush(self.heap, (due + period, next(self.seq), tid))
            task()
            ran += 1
        return ran


if __name__ == "__main__":
    out = []
    s = SimpleScheduler()
    s.schedule(lambda: out.append("a"), 5)
    s.schedule(lambda: out.append("b"), 1)
    s.schedule(lambda: out.append("c"), 3)
    s.schedule(lambda: out.append("same-time-1"), 3)
    s.schedule(lambda: out.append("same-time-2"), 3)
    assert s.run_due(0) == 0
    s.run_due(10)
    print("order:", out)
    assert out == ["b", "c", "same-time-1", "same-time-2", "a"]

    out.clear()
    s = SimpleScheduler()
    tid = s.schedule_at_fixed_rate(lambda: out.append("tick"), 10, 10)
    gone = s.schedule(lambda: out.append("never"), 15)
    assert s.cancel(gone) and not s.cancel(gone)
    # Missed periods here run back to back (catch up).
    assert s.run_due(35) == 3
    assert s.cancel(tid)
    assert s.run_due(100) == 0
    print("periodic ran:", out)
    assert out == ["tick", "tick", "tick"]
    print("single-threaded asserts passed")
```

Test run (real output, Python 3.12.9):

```text
order: ['b', 'c', 'same-time-1', 'same-time-2', 'a']
periodic ran: ['tick', 'tick', 'tick']
single-threaded asserts passed
```

## 7. The thought process to make it thread-safe

1. Name the pieces. A **timer thread** that sleeps until the earliest due time. **Workers** that run the tasks. A **heap** (waiting) and a **work queue** (due, waiting for a worker).
2. Why a separate worker pool? If the timer thread ran tasks itself, one slow task would delay every other task. The timer only moves due entries to the work queue. I build the small pool in this file. The same pattern, with futures and more features, is in [A05](A05-bounded-queue-and-thread-pool.md).
3. One lock for everything that is shared: the heap, the live-task dict, the work queue, the closed flag, and each entry's state. Two Conditions share that one lock: one for the timer, one for idle workers.
4. The timer loop, in words: lock. If the heap is empty, wait. Look at `heap[0]`. If it was cancelled, pop it. If its due time is in the future, `wait(due - now)` and look again. If it is due, pop it, move it to the work queue, and notify one worker.
5. **The earlier-task bug.** The timer sleeps until 10:00:30. A new task arrives for 10:00:05. If `schedule` does not wake the timer, the new task runs at 10:00:30. So `schedule` checks: "is my entry now `heap[0]`?" If yes, `notify` the timer. It wakes, looks at the new top, and sleeps for a shorter time.
6. **No lost wake-up.** The timer holds the lock from reading the clock until `wait` starts, and `wait` releases the lock in the same step. So `schedule` cannot slip in between. Every wait is in a loop, so a spurious wake-up only means "look again".
7. **Periodic tasks.** When a worker finishes a periodic run, it computes the next due time as `old_due + period` (on the grid, not `now + period`) and pushes the entry back into the heap. While a run is in progress, the entry is not in the heap. So one periodic task can never overlap itself, with no extra flag. If the next due time is already in the past, the timer fires it at once: that is "catch up". With `skip_missed`, the worker jumps to the next grid point that is not in the past.
8. **Cancel.** Set the entry's state to cancelled and remove it from the dict. The heap item stays until it reaches the top. If most of the heap is garbage, rebuild it, or memory grows with every cancel.
9. **Shutdown.** Set `closed`, drop waiting entries, `notify_all` on both Conditions, then join the timer and every worker outside the lock. Workers first drain the work queue, then exit.
10. Say it: the GIL does not make "check heap, then pop" atomic. Threads can switch between any two bytecode steps.

States of one entry:

```mermaid
stateDiagram-v2
    [*] --> PENDING: schedule (in the heap)
    PENDING --> QUEUED: timer pops it, due
    QUEUED --> RUNNING: a worker takes it
    RUNNING --> DONE: one-shot finished
    RUNNING --> PENDING: periodic, next due pushed
    PENDING --> CANCELLED: cancel or shutdown
    QUEUED --> CANCELLED: cancel
    RUNNING --> CANCELLED: cancel a periodic task
```

## 8. The thread-safe code

```python
import heapq
import math
import random
import threading
import time
from collections import deque

PENDING, QUEUED, RUNNING, DONE, CANCELLED = "pending", "queued", "running", "done", "cancelled"


class SchedulerClosed(Exception):
    pass


class _Entry:
    __slots__ = ("id", "task", "period", "due", "state", "skip_missed")

    def __init__(self, tid, task, period, skip_missed):
        self.id = tid
        self.task = task
        self.period = period
        self.due = None
        self.state = None
        self.skip_missed = skip_missed


# One timer thread + a small worker pool. One Lock guards EVERYTHING below:
#   _heap   : (due, seq, entry) items, the entries waiting for their time
#   _live   : id -> entry for every entry that can still run
#   _work   : entries that are due and wait for a free worker
#   _closed, _seq, _next_id, errors, and each entry's `state`, `due`
# Two Conditions share that one Lock: _timer_cv (the timer sleeps on it) and
# _work_cv (idle workers sleep on it). User tasks run OUTSIDE the lock.
class Scheduler:
    def __init__(self, workers=2, clock=time.monotonic):
        self._clock = clock
        self._lock = threading.Lock()
        self._timer_cv = threading.Condition(self._lock)
        self._work_cv = threading.Condition(self._lock)
        self._heap = []
        self._live = {}
        self._work = deque()
        self._seq = 0
        self._next_id = 1
        self._closed = False
        self.errors = []
        self._timer = threading.Thread(target=self._timer_loop, name="sched-timer")
        self._workers = [
            threading.Thread(target=self._worker_loop, name="sched-worker-%d" % i)
            for i in range(workers)
        ]
        self._timer.start()
        for w in self._workers:
            w.start()

    # ---- public API ----

    def schedule(self, task, delay):
        with self._lock:
            return self._add(task, None, delay, False)

    def schedule_at_fixed_rate(self, task, period, initial_delay=0.0, skip_missed=False):
        if period <= 0:
            raise ValueError("period must be > 0")
        with self._lock:
            return self._add(task, period, initial_delay, skip_missed)

    def cancel(self, tid):
        # True means: no new run of this task will start.
        # False means: unknown id, already finished, already cancelled, or a one-shot that is running now.
        with self._lock:
            e = self._live.get(tid)
            if e is None:
                return False
            if e.period is None and e.state == RUNNING:
                return False
            e.state = CANCELLED
            del self._live[tid]
            # Cancelled items stay in the heap until popped (lazy delete).
            # Rebuild the heap when most of it is garbage, so memory does not grow.
            if len(self._heap) > 2 * len(self._live) + 16:
                self._heap = [h for h in self._heap if h[2].state == PENDING]
                heapq.heapify(self._heap)
            return True

    def shutdown(self):
        # Pending (not yet due) tasks are dropped. Tasks already handed to the work queue still run.
        # A running task is never interrupted. Every thread is joined.
        with self._lock:
            self._closed = True
            for e in list(self._live.values()):
                if e.state == PENDING:
                    e.state = CANCELLED
                    del self._live[e.id]
            self._heap = []
            self._timer_cv.notify_all()
            self._work_cv.notify_all()
        me = threading.current_thread()
        # Join outside the lock. A task that calls shutdown() must not join itself.
        for t in [self._timer] + self._workers:
            if t is not me:
                t.join()

    def poke(self):
        # Test hook. With a fake clock, call this after you move the clock, so the timer re-reads it.
        with self._lock:
            self._timer_cv.notify_all()

    # ---- inside the lock ----

    def _add(self, task, period, delay, skip_missed):
        if self._closed:
            raise SchedulerClosed()
        e = _Entry(self._next_id, task, period, skip_missed)
        self._next_id += 1
        self._live[e.id] = e
        self._push(e, self._clock() + delay)
        return e.id

    def _push(self, e, due):
        e.due = due
        e.state = PENDING
        self._seq += 1
        heapq.heappush(self._heap, (due, self._seq, e))
        # The sleeping timer must wake up if this entry is now the earliest one.
        if self._heap[0][2] is e:
            self._timer_cv.notify()

    def _finish(self, e):
        # Called with the lock held, after a run.
        if e.state != RUNNING:
            return
        if e.period is None:
            e.state = DONE
            del self._live[e.id]
        elif self._closed:
            e.state = CANCELLED
            del self._live[e.id]
        else:
            # Fixed rate: next run is on the grid due + period, not "now + period".
            nxt = e.due + e.period
            now = self._clock()
            if e.skip_missed and nxt < now:
                # Jump forward to the first grid point that is not in the past.
                nxt += math.ceil((now - nxt) / e.period) * e.period
            self._push(e, nxt)

    # ---- threads ----

    def _timer_loop(self):
        with self._lock:
            while True:
                if self._closed:
                    return
                if not self._heap:
                    self._timer_cv.wait()
                    continue
                due, _, e = self._heap[0]
                if e.state != PENDING:
                    heapq.heappop(self._heap)
                    continue
                now = self._clock()
                if due > now:
                    # Sleep until the earliest task is due. A new earlier task, a cancel
                    # compaction or shutdown will wake us up, and we look again.
                    self._timer_cv.wait(due - now)
                    continue
                heapq.heappop(self._heap)
                e.state = QUEUED
                self._work.append(e)
                self._work_cv.notify()

    def _worker_loop(self):
        while True:
            with self._lock:
                while not self._work and not self._closed:
                    self._work_cv.wait()
                if not self._work:
                    return
                e = self._work.popleft()
                if e.state != QUEUED:
                    continue
                e.state = RUNNING
            try:
                e.task()
            except Exception as ex:
                with self._lock:
                    self.errors.append(ex)
            with self._lock:
                self._finish(e)


# ---------------- tests ----------------

class FakeClock:
    def __init__(self, t=0):
        self.t = t


def make_fake(workers=1):
    clock = FakeClock()
    s = Scheduler(workers=workers, clock=lambda: clock.t)

    def advance_to(t):
        clock.t = t
        s.poke()

    return s, clock, advance_to


def wait_until(pred, timeout=5.0):
    end = time.monotonic() + timeout
    while time.monotonic() < end:
        if pred():
            return True
        time.sleep(0.003)
    return pred()


def settle():
    # Used only to check that NOTHING more happens. It can only hide a bug, never invent one.
    time.sleep(0.1)


class Log:
    def __init__(self):
        self.lock = threading.Lock()
        self.items = []

    def add(self, x):
        with self.lock:
            self.items.append(x)

    def get(self):
        with self.lock:
            return list(self.items)

    def __len__(self):
        with self.lock:
            return len(self.items)


def test_order():
    s, clock, advance_to = make_fake(workers=1)
    out = Log()
    s.schedule(lambda: out.add("a"), 5)
    s.schedule(lambda: out.add("b"), 1)
    s.schedule(lambda: out.add("c"), 3)
    settle()
    assert out.get() == []
    advance_to(10)
    assert wait_until(lambda: len(out) == 3)
    assert out.get() == ["b", "c", "a"]
    s.shutdown()
    print("order ok:", out.get())


def test_earlier_task_while_sleeping():
    s = Scheduler(workers=1)
    out = Log()
    t0 = time.monotonic()
    s.schedule(lambda: out.add("late"), 0.6)
    # Let the timer go to sleep on the 0.6 s task first.
    time.sleep(0.1)
    s.schedule(lambda: out.add("early"), 0.05)
    assert wait_until(lambda: len(out) >= 1)
    elapsed = time.monotonic() - t0
    assert out.get() == ["early"]
    assert elapsed < 0.4, elapsed
    assert wait_until(lambda: len(out) == 2)
    assert out.get() == ["early", "late"]
    s.shutdown()
    print("earlier task woke the timer: ran after %.2f s, not 0.6 s" % elapsed)


def test_cancel():
    s, clock, advance_to = make_fake(workers=1)
    out = Log()
    a = s.schedule(lambda: out.add("a"), 5)
    assert s.cancel(a)
    assert not s.cancel(a)
    assert not s.cancel(9999)
    p = s.schedule_at_fixed_rate(lambda: out.add("p"), 10, initial_delay=10)
    advance_to(10)
    assert wait_until(lambda: len(out) == 1)
    advance_to(20)
    assert wait_until(lambda: len(out) == 2)
    assert s.cancel(p)
    advance_to(100)
    settle()
    assert out.get() == ["p", "p"]
    # A finished one-shot cannot be cancelled.
    done = s.schedule(lambda: out.add("d"), 0)
    assert wait_until(lambda: len(out) == 3)
    settle()
    assert not s.cancel(done)
    s.shutdown()
    print("cancel ok")


def test_cancel_running_one_shot():
    s, clock, advance_to = make_fake(workers=1)
    started = Log()
    gate = threading.Lock()
    gate.acquire()

    def task():
        started.add(1)
        with gate:
            pass

    tid = s.schedule(task, 0)
    assert wait_until(lambda: len(started) == 1)
    assert not s.cancel(tid)
    gate.release()
    s.shutdown()
    print("running one-shot cannot be cancelled ok")


def test_missed_periods():
    for skip, expected, label in [(False, 10, "catch up"), (True, 2, "skip")]:
        s, clock, advance_to = make_fake(workers=1)
        out = Log()
        s.schedule_at_fixed_rate(lambda: out.add(clock.t), 10, initial_delay=10, skip_missed=skip)
        # The clock jumps from 0 to 100 at once: 10 periods were missed.
        advance_to(100)
        assert wait_until(lambda: len(out) == expected)
        settle()
        assert len(out) == expected, len(out)
        # The next run is on the grid: 110.
        advance_to(109)
        settle()
        assert len(out) == expected
        advance_to(110)
        assert wait_until(lambda: len(out) == expected + 1)
        s.shutdown()
        print("missed periods (%s): %d runs at once, then 1 more at t=110" % (label, expected))


def test_no_overlap_of_same_periodic_task():
    s, clock, advance_to = make_fake(workers=3)
    lock = threading.Lock()
    state = {"now": 0, "max": 0, "started": 0}
    gate = threading.Lock()
    gate.acquire()

    def task():
        with lock:
            state["started"] += 1
            state["now"] += 1
            state["max"] = max(state["max"], state["now"])
        with gate:
            pass
        with lock:
            state["now"] -= 1

    s.schedule_at_fixed_rate(task, 10, initial_delay=10)
    advance_to(50)
    assert wait_until(lambda: state["started"] == 1)
    settle()
    # Four more periods are due, but the first run has not finished, so none started.
    assert state["started"] == 1
    gate.release()
    assert wait_until(lambda: state["started"] == 5)
    s.shutdown()
    assert state["max"] == 1
    print("same periodic task never overlaps: max in flight =", state["max"])


def test_task_can_use_scheduler():
    s, clock, advance_to = make_fake(workers=1)
    out = Log()
    holder = {}

    def first():
        out.add("first")
        # Tasks run outside the lock, so calling schedule() and cancel() from a task is safe.
        holder["second"] = s.schedule(lambda: out.add("second"), 5)

    s.schedule(first, 0)
    assert wait_until(lambda: len(out) == 1)
    advance_to(5)
    assert wait_until(lambda: len(out) == 2)
    assert out.get() == ["first", "second"]
    s.shutdown()
    print("task scheduled another task ok")


def test_exceptions():
    s, clock, advance_to = make_fake(workers=1)
    out = Log()
    n = {"c": 0}

    def bad():
        n["c"] += 1
        raise ValueError("boom %d" % n["c"])

    s.schedule(bad, 0)
    s.schedule(lambda: out.add("good"), 0)
    assert wait_until(lambda: len(out) == 1)
    assert len(s.errors) == 1
    s.schedule_at_fixed_rate(bad, 10, initial_delay=10)
    for t in (10, 20, 30):
        advance_to(t)
        assert wait_until(lambda: n["c"] == 1 + t // 10)
    s.shutdown()
    assert len(s.errors) == 4
    print("a failing task does not kill workers or stop the periodic task; errors =", len(s.errors))


def test_stress():
    s = Scheduler(workers=4)
    lock = threading.Lock()
    ran = {}
    cancelled_ok = []
    total = 8 * 50

    def make_task(tid_box):
        def task():
            with lock:
                ran[tid_box[0]] = ran.get(tid_box[0], 0) + 1
        return task

    def producer(i):
        rng = random.Random(i)
        for j in range(50):
            box = [None]
            tid = s.schedule(make_task(box), rng.uniform(0, 0.05))
            box[0] = tid
            if j % 3 == 0 and s.cancel(tid):
                with lock:
                    cancelled_ok.append(tid)

    threads = [threading.Thread(target=producer, args=(i,)) for i in range(8)]
    for t in threads:
        t.start()
    for t in threads:
        t.join()

    def finished():
        with lock:
            return len(ran) + len(cancelled_ok) == total

    assert wait_until(finished, 10)
    settle()
    with lock:
        assert all(c == 1 for c in ran.values())
        assert not set(ran) & set(cancelled_ok)
        n_ran, n_cancel = len(ran), len(cancelled_ok)
    assert n_ran + n_cancel == total
    s.shutdown()
    print("stress ok: %d ran exactly once, %d cancelled before they ran, total %d" % (n_ran, n_cancel, total))


def test_heap_compaction():
    s, clock, advance_to = make_fake(workers=1)
    ids = [s.schedule(lambda: None, 1000 + i) for i in range(1000)]
    for tid in ids:
        assert s.cancel(tid)
    with s._lock:
        size = len(s._heap)
    assert size < 40, size
    s.shutdown()
    print("heap after 1000 cancels:", size, "items")


def test_real_periodic():
    s = Scheduler(workers=1)
    out = Log()
    tid = s.schedule_at_fixed_rate(lambda: out.add(1), 0.05)
    time.sleep(0.3)
    assert s.cancel(tid)
    n = len(out)
    assert 3 <= n <= 8, n
    s.shutdown()
    print("real clock, period 0.05 s for 0.3 s: %d runs" % n)


def test_shutdown():
    s = Scheduler(workers=3)
    out = Log()
    started = Log()

    def slow():
        started.add(1)
        time.sleep(0.2)
        out.add("slow finished")

    s.schedule(slow, 0)
    s.schedule(lambda: out.add("far"), 100)
    assert wait_until(lambda: len(started) == 1)
    s.shutdown()
    assert out.get() == ["slow finished"]
    names = [t.name for t in threading.enumerate()]
    assert not [n for n in names if n.startswith("sched-")], names
    try:
        s.schedule(lambda: None, 0)
        assert False
    except SchedulerClosed:
        pass
    s.shutdown()
    print("shutdown ok: running task finished, far task dropped, all threads joined")


def test_no_leaks():
    names = [t.name for t in threading.enumerate() if t.name.startswith("sched-")]
    assert names == [], names
    print("no leaked scheduler threads")


if __name__ == "__main__":
    test_order()
    test_earlier_task_while_sleeping()
    test_cancel()
    test_cancel_running_one_shot()
    test_missed_periods()
    test_no_overlap_of_same_periodic_task()
    test_task_can_use_scheduler()
    test_exceptions()
    test_stress()
    test_heap_compaction()
    test_real_periodic()
    test_shutdown()
    test_no_leaks()
    print("A20 all asserts passed")
```

## 9. What each lock guards, and why no deadlock or starvation

| Thing | Guarded by | Why |
|---|---|---|
| `_heap`, `_live`, `_work`, `_seq`, `_next_id`, `_closed`, `errors`, each entry's `state` and `due` | `_lock` (one Lock) | They change together. For example "pop from heap, set QUEUED, append to work" must be one step |
| Sleeping timer | `_timer_cv` (a Condition on `_lock`) | `schedule`, compaction and `shutdown` wake it |
| Sleeping workers | `_work_cv` (a Condition on `_lock`) | The timer and a finished periodic run wake them |
| User task code | Nothing: it runs outside `_lock` | A slow task cannot block `schedule` or `cancel`. A task may call them safely |

**No deadlock.** There is one lock. User code never runs while it is held. `shutdown` joins threads only after it has released the lock, and it skips joining the current thread, so a task that calls `shutdown()` does not wait for itself.

**No starvation.** The heap order is strict. Tasks leave the work queue in FIFO order. With `workers=1`, due tasks run in due order (the test shows this). A long task takes one worker. With more tasks than workers, the later tasks wait, which is the pool size trade-off, not starvation.

**Why `while` and not `if`.** Workers wait in `while not work and not closed`. The timer loops back after every wait. A woken thread may find that another thread took the item first.

## 10. Dry run

Fake clock, `workers=1`. Start at t=0.

| Step | Event | State |
|---|---|---|
| 1 | `schedule(A, 5)`, `schedule(B, 1)`, `schedule(C, 3)` | heap top is B (due 1). Timer wakes (the top changed) and sleeps 1 |
| 2 | Test sets clock to 10 and calls `poke()` | Timer wakes, `now=10`, B is due |
| 3 | Timer pops B, then C, then A (each loop) | `_work = [B, C, A]`, each marked QUEUED |
| 4 | The worker takes B, runs it, then C, then A | Output order: B, C, A |
| 5 | Periodic P (period 10, first due 10), clock jumps to 100 | Run at due 10. Worker pushes next due 20 (in the past). Timer fires it at once. This repeats up to due 100 |
| 6 | Result | 10 runs (catch up). With `skip_missed`, 2 runs: due 10, then due 100 |
| 7 | Next | Due 110 in both cases |

## 11. Tests

What the tests do (a fake clock where possible, so the tests do not sleep for scheduling):
- **Ordering:** three tasks scheduled in the order A, B, C run in due-time order.
- **Earlier task while the timer sleeps** (real clock): a task due in 0.6 s is scheduled, the timer sleeps, then a task due in 0.05 s arrives. It must run at about 0.15 s, not at 0.6 s.
- **Cancel:** before due, twice, unknown id, a periodic task after 2 runs, a finished one-shot, a running one-shot (returns False).
- **Missed periods:** the clock jumps 0 to 100 with period 10. Catch up gives 10 runs. Skip gives 2. Next run is at 110 in both.
- **No overlap:** a periodic task that blocks. Four more periods become due, but no second run starts until the first ends. The maximum number running at the same time is 1.
- **A task uses the scheduler:** a task schedules another task.
- **Exceptions:** a failing one-shot does not stop the workers. A failing periodic task keeps running.
- **Stress (real clock):** 8 threads schedule 50 one-shots each (400) with random delays, and every third one is cancelled right away. Each task must run at most once. A task for which `cancel` returned True must never run. Ran + cancelled must equal 400.
- **Heap compaction:** 1000 far-away tasks are cancelled. The heap must shrink.
- **Real periodic:** period 0.05 s for 0.3 s gives 3 to 8 runs.
- **Shutdown:** a running task finishes, a far task is dropped, no `sched-*` thread is left, `schedule` after shutdown raises, and a second `shutdown()` is safe.

Where a test checks that "nothing more happens", it waits 0.1 s. That can hide a bug (a late wrong run), but it cannot invent one.

Test run (real output, Python 3.12.9, run with a 90 second limit; I ran it 10 times, all 10 passed):

```text
order ok: ['b', 'c', 'a']
earlier task woke the timer: ran after 0.16 s, not 0.6 s
cancel ok
running one-shot cannot be cancelled ok
missed periods (catch up): 10 runs at once, then 1 more at t=110
missed periods (skip): 2 runs at once, then 1 more at t=110
same periodic task never overlaps: max in flight = 1
task scheduled another task ok
a failing task does not kill workers or stop the periodic task; errors = 4
stress ok: 264 ran exactly once, 136 cancelled before they ran, total 400
heap after 1000 cancels: 14 items
real clock, period 0.05 s for 0.3 s: 7 runs
shutdown ok: running task finished, far task dropped, all threads joined
no leaked scheduler threads
A20 all asserts passed
```

Numbers like "0.15 s", "264 ran" and "136 cancelled" change between runs. The asserts do not.

## 12. Time and space complexity

| Part | Compute | Waiting |
|---|---|---|
| `schedule` | O(log n) heap push | Lock wait only |
| `cancel` | O(1), plus an O(n) rebuild when more than half the heap is garbage (amortized O(1) per cancel) | Lock wait only |
| Timer, one task | O(log n) pop | Sleeps until the earliest due time. This waiting is not CPU time |
| Worker, one task | Whatever the task costs | Idle on `_work_cv` when there is no work |
| Space | O(n) for the heap, the dict and the work queue, plus one thread for the timer and `workers` threads | |

With `k` workers and tasks that each take `T` seconds, the highest sustained rate is `k / T` tasks per second. Beyond that the work queue grows.

## 13. How to present it in a 45-minute round

| Minute | What to do |
|---|---|
| 0-5 | Read the prompt back. Ask the clarifying questions (fixed rate or delay, missed periods, cancel, shutdown). Ask which classes are allowed |
| 5-10 | Say brute force (scan every tick) and why it is bad. Say the heap. Write the single-threaded version |
| 10-15 | Say the plan: timer thread + workers, one lock, two Conditions. Draw the entry states |
| 15-30 | Write the timer loop first, then `schedule` with the "notify if I am the new top" line, then the worker, then periodic and cancel |
| 30-35 | Dry run the early-task case and the missed-period case |
| 35-42 | Tests with a fake clock: order, cancel, missed periods, then a stress test and shutdown |
| 42-45 | State complexity. Offer fixed delay, a time wheel, and persistence as follow-ups |

If time is short, drop workers: run the task on the timer thread and say out loud that one slow task delays all others. Then add the pool if time remains.

## 14. Follow-ups, with spoken answers

**Q: A task arrives that is earlier than the one you sleep for.**
"`schedule` pushes the entry, and if it is now the top of the heap it calls notify on the timer's Condition. The timer wakes, reads the new top, and sleeps for a shorter time. Without that notify, the early task is late. I have a test for this."

**Q: Missed periods?**
"The default is to catch up, so the number of runs over time stays right. If the system was stopped for an hour, that makes a burst. So I have a flag to skip to the next grid point. Java's `scheduleAtFixedRate` catches up, from what I remember, I did not check its docs for this file `[GUESS]`."

**Q: Fixed rate or fixed delay?**
"Fixed rate keeps a grid: due plus period. Fixed delay waits the period after the run ends: `end + period`. The only change is one line in the code that computes the next due time."

**Q: A task is slow or hangs.**
"It holds one worker. Other tasks use other workers. If all workers hang, the work queue grows. I would add a timeout in the caller, a metric for queue size, and a cap on the work queue. Python cannot kill a thread, so a task must check a flag itself."

**Q: Exceptions?**
"The worker catches `Exception`, saves it in a list, and goes on. A periodic task keeps its schedule. If you want Java's behaviour (an error stops later runs), call `cancel` for that id in the handler."

**Q: Scale and memory limits?**
"The heap holds one entry per waiting task. For millions of tasks I would use a time wheel: buckets by time, O(1) insert. Cancelled entries are removed in bulk when the heap is mostly garbage. I would also cap the number of tasks and make `schedule` raise when full."

**Q: Timeouts on `cancel` or `shutdown`?**
"`shutdown(timeout)` would use `join(timeout)` and report which threads are still alive. I do not hide a stuck worker."

**Q: Shutdown?**
"Set `closed`, drop waiting entries, notify both Conditions, then join the timer and all workers. Workers finish what is already in the work queue. A running task is not interrupted. Calling `shutdown` from a task is safe because it never joins its own thread."

**Q: Fairness?**
"Due order is strict and the work queue is FIFO. With equal due times the sequence number keeps the scheduling order. Periodic tasks go back into the heap, so they compete fairly with new tasks."

**Q: Wall clock changes?**
"I use `time.monotonic`, so changes of the system time do not matter. If the product needs 'run at 9:00 local time', that needs the wall clock, and a daylight-saving rule. That is a different feature."

## 15. Common mistakes

| Mistake | What goes wrong |
|---|---|
| `schedule` does not wake the timer | A new earlier task runs late |
| Polling with `sleep(0.01)` | Wastes CPU and adds up to 10 ms delay |
| Running tasks on the timer thread | One slow task delays all |
| Holding the lock while running a task | `schedule` and `cancel` from a task deadlock |
| `if` instead of `while` around `wait` | A woken thread works with a stale view |
| Comparing callables in the heap | `TypeError` on equal due times. Use a sequence number |
| Periodic next due = `now + period` | The schedule drifts later with every run |
| Allowing a periodic task to overlap itself | Two runs touch the same data |
| Never compacting the heap after cancels | Memory grows |
| Not joining threads | Test processes hang or leak threads |
| Using `threading.Timer` when it is banned | The question is about building it |
| Saying "the GIL makes it safe" | The heap pop and the state change are separate steps |

## 16. "Say it like this"

"First, a few questions. Fixed rate or fixed delay? What should happen to missed periods? What does cancel return for a task that is running? What happens to waiting tasks at shutdown? And which classes may I use? I will assume fixed rate, catch up, and I will use only Thread, Lock and Condition.

The simple idea is a min-heap on the due time. The next task is always at the top. I add a sequence number, so equal times keep their order. Cancel removes the id from a dictionary, and the heap item is dropped when it reaches the top.

For threads I use one timer thread and a small pool of workers. The timer never runs user code, so one slow task cannot delay the clock. One lock guards the heap, the live tasks, the work queue and the closed flag. Two Conditions share this lock: the timer waits on one, idle workers wait on the other.

The timer loop is: look at the top. If it is due, move it to the work queue. If not, wait with a timeout until it is due, and then look again. The important case is a new task that is earlier than the top. So schedule checks if the new entry is now the top, and if yes it notifies the timer. Without that, the new task is late.

For a periodic task, the worker puts the entry back into the heap after the run, at the old due time plus the period. So the task never overlaps itself, and it keeps a grid without drift. If the time is already past, it runs again at once. That is catch up, and I keep a flag to skip instead.

Shutdown sets the closed flag, drops waiting tasks, wakes everybody, and joins the timer and all workers. Running tasks finish.

The GIL does not make this safe. Popping from the heap and changing the state are separate steps. I test with a fake clock, so no test sleeps to wait for the schedule. Let me write the timer loop first."

---

Sources used: the research pack (no row for this question); `_review/review-rv-4a.md` section 7 (names two public reports read only through search snippets: the wording is `[GUESS]`); lesson [12-thread-pools-and-shutdown](../lessons/2-concurrency/12-thread-pools-and-shutdown.md) for the pool pattern. The Java comparison in section 14 is from memory, not checked `[GUESS]`.
