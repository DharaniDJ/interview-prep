# 07 Time-keeping and clocks

**OSTEP chapters covered:** no single chapter. This lesson uses the timer-interrupt material from Ch 6 ([cpu-mechanisms.pdf](https://pages.cs.wisc.edu/~remzi/OSTEP/cpu-mechanisms.pdf)), the time-slice and timer-period notes in Ch 7 and Ch 9 ([cpu-sched.pdf](https://pages.cs.wisc.edu/~remzi/OSTEP/cpu-sched.pdf), [cpu-sched-lottery.pdf](https://pages.cs.wisc.edu/~remzi/OSTEP/cpu-sched-lottery.pdf)), and the [Python 3.12 `time` module docs](https://docs.python.org/3.12/library/time.html). Rubrik's interview document lists "Time-Keeping" as a system-coding topic next to scheduling and concurrency.

Previous: [06-multi-cpu-scheduling](06-multi-cpu-scheduling.md). Index: [00-index](00-index.md).

Sources opened for this lesson: [RFC 5905 (NTPv4)](https://www.rfc-editor.org/rfc/rfc5905) for the NTP step and slew numbers, the Linux [clock_gettime(2) man page](https://man7.org/linux/man-pages/man2/clock_gettime.2.html) for `CLOCK_MONOTONIC`, and the Python 3.12 `time` docs. Tick rates and the logical-clock rules are not sourced here, and they carry **[GUESS]** where they matter.

---

## 1. The idea in plain words

A computer has **no single "time".** It has several clocks. They answer different questions.

| Question | Right clock | Python |
|---|---|---|
| What time is it on the calendar? (log lines, file dates, show a user) | **Wall clock** (also called real-time clock) | `time.time()` |
| How long has this taken? Has the deadline passed? Wait at most 5 seconds. | **Monotonic clock** | `time.monotonic()` |
| How long did this tiny piece of code take, as exactly as possible? | **High-resolution counter** | `time.perf_counter()` |

What the Python docs say (3.12):

- `time.time()` returns seconds since the epoch. It "can return a lower value than a previous call if the system clock has been set back between the two calls."
- `time.monotonic()` is "a clock that cannot go backwards" and "is not affected by system clock updates". Only the **difference** between two calls is meaningful (the start point is undefined).
- `time.perf_counter()` is the clock "with the highest available resolution to measure a short duration". It includes time elapsed during sleep. Again, only differences mean something.
- `time.sleep(secs)`: "The suspension time may be longer than requested by an arbitrary amount, because of the scheduling of other activity in the system."

**Timer interrupts and ticks** (the OS view). The OS gets control back from running programs with a **timer interrupt** (Ch 6). Time slices must be a multiple of the timer-interrupt period (Ch 7 gives 10 ms as an example, so slices of 10, 20 ms and so on). Ch 9 says CFS runs on a periodic timer interrupt that goes off often, for example every 1 ms. So the OS "sees" time in **ticks**. A timer set for 3 ms on a 10 ms tick can only fire at the next tick edge. The tick period depends on the OS **[GUESS: I did not check the tick rate of macOS or Linux]**.

**NTP step vs slew** (numbers from RFC 5905, which I opened):

- **Step**: the clock jumps to the right time. It can jump forward **or backward**. In the RFC, if the measured offset is bigger than the step threshold **STEPT = 125 ms** (and below the panic threshold **PANICT = 1000 s**), the clock is stepped. If the offset is over 1000 s the NTP program is told to quit and show an error. An admin can also set the clock by hand.
- **Slew**: the clock keeps running, a little faster or slower, until the error is gone. No jump. In the RFC, an offset below the step threshold is a valid update that is corrected by adjusting the clock (its reference code calls `adjust_time()` "slew system clock to given offset value"). The reference code limits the frequency change to **MAXFREQ = 500e-6, which it labels 500 ppm** (500 parts per million: 0.5 ms of error fixed per second at most).
- On Linux, the man page for `clock_gettime(2)` says `CLOCK_MONOTONIC` "is not affected by discontinuous jumps in the system time" but **is affected by frequency adjustments** (so a slew changes how fast it runs). It does not count time while the system is suspended. `CLOCK_MONOTONIC_RAW` is not subject to frequency adjustments, and `CLOCK_BOOTTIME` is like `CLOCK_MONOTONIC` but **includes** suspended time.
- The Python docs say only that `time.monotonic()` "is not affected by system clock updates". On this Mac, `time.get_clock_info("monotonic").implementation` is `mach_absolute_time()`. [GUESS: on Linux, CPython's monotonic uses `clock_gettime(CLOCK_MONOTONIC)`. I did not run it on Linux. What macOS does while the machine sleeps I did not check.]

**Why deadlines use monotonic time.** If you compute `deadline = time.time() + 30`, and the wall clock jumps back one hour, your wait becomes 30 s + 1 h. If it jumps forward one hour, the deadline fires at once. With `time.monotonic()` neither happens.

## 2. Real-life analogy

- **Wall clock** = the clock on the wall, which people can reset for daylight saving or when they find it wrong.
- **Monotonic clock** = a stopwatch started when the machine booted. It never goes back. You cannot ask "what time is it?" from it, but you can ask "how long since I pressed the button?"
- **Slew** = the wall clock is 2 minutes slow, so you secretly make it tick a bit fast until it catches up. **Step** = you just move the hands.
- **Timer tick** = a bus that leaves only every 10 minutes. If you ask "wake me in 3 minutes", you still leave on the next bus.

## 3. Diagram

```mermaid
flowchart LR
    subgraph Machine
        W[Wall clock: time.time]
        M[Monotonic: time.monotonic]
        P[perf_counter]
    end
    NTP[NTP or admin] -- step or slew --> W
    NTP -. never steps .-> M
    D[Deadline and timeout code] --> M
    L[Log lines and file dates] --> W
    B[Benchmark short code] --> P
```

```text
Real time:       0s ---- 5s ---------------- 30s ---- 35s
Wall clock:      T ----- T+5 ---(step -1h)---> T-3595 ...
deadline = wall+30 = T+30   -> not reached for another 3630 real seconds  (BAD)
deadline = mono+30  = 30    -> fires at real second 30                     (GOOD)
```

## 4. The OSTEP idea, in a few lines

```c
// OSTEP Ch 6 idea: the OS starts a timer at boot and gets control back every X ms
//   OS @ boot: initialize trap table; start interrupt timer; "interrupt CPU in X ms"
//   timer interrupt -> hardware saves regs -> kernel handler -> maybe switch()
```

Everything above a tick (sleep, timeouts, timers) is built on that timer plus a counter. User code asks the kernel "wake me at time T" and the kernel compares T against its monotonic counter.

## 5. Worked numbers

### A. Clock facts measured on this Mac (Python 3.12.9)

| Clock | adjustable | monotonic | resolution reported |
|---|---|---|---|
| `time` | True | False | 1e-06 s |
| `monotonic` | False | True | 4.17e-08 s |
| `perf_counter` | False | True | 4.17e-08 s |

(From `time.get_clock_info`. Values are for this machine only.) What each is: `time` is read through `clock_gettime(CLOCK_REALTIME)`, and `monotonic` and `perf_counter` are both read through `mach_absolute_time()` on this Mac. So here they are the same underlying clock. The docs describe them separately: `perf_counter` is the one with "the highest available resolution" and counts time during sleep; `monotonic` is the one that "cannot go backwards". [GUESS: on Linux they can map to different system clocks; I did not check.]

**Resolution is not accuracy.** 4.17e-08 s is 41.7 ns, the unit the clock counts in. The demo also prints the smallest gap it saw between two reads: about 41 ns for `monotonic_ns` and `perf_counter_ns`, and 1000 ns for `time.time_ns` (see the run below). A clock with 1 microsecond steps cannot time something that takes 200 ns. Use `_ns` functions (`time.monotonic_ns`, `time.perf_counter_ns`) when you want whole integer nanoseconds: a float has about 15 to 16 significant digits, so a large clock value loses its low digits.

### B. Sleep accuracy (measured, 40 sleeps each, the run pasted below; an earlier run gave medians of 1.26 ms and 12.14 ms)

| Asked | Median | p99 | Max |
|---|---|---|---|
| 1 ms | 1.51 ms | 1.86 ms | 1.86 ms |
| 10 ms | 12.77 ms | 15.04 ms | 15.04 ms |

With only 40 samples, p99 is the same as the max. Lesson: sleep is **at least** the requested time (within clock rounding) and often a bit more. Never assume an upper bound.

### C. Step vs slew in the fake machine

| Case | Result |
|---|---|
| Wall clock stepped **back** 1 hour at second 5, 30 s wall deadline | waited **3630 s** instead of 30 |
| Same step, monotonic deadline | waited **30 s** |
| Wall clock stepped **forward** 1 hour at second 5, wall deadline | fired after **5 s** instead of 30 |
| Wall clock runs 0.05% fast (slew), 1000 s wall deadline | waited **999.6 s** (1000 / 1.0005 = 999.5) |

### D. Tick rounding

Delay of 3 ms on a 10 ms tick: 1 tick. Delay of exactly 10 ms: 1 tick. Delay of 11 ms: 2 ticks (10 ms is the next edge after 3 ms, and 20 ms after 11 ms).

### E. Timer wheel vs heap

Heap: add O(log n), pop O(log n). Hashed timer wheel: add O(1), each tick touches one slot (cost proportional to the entries in it). The wheel is good when there are very many timers and a coarse resolution (a tick). The heap is good when there are few timers or you need exact deadlines. The wheel gives up resolution: a timer fires on a tick edge.

### F. Sliding window

Window 10 s. Events at t = 0 and t = 4 for one key. At t = 9.9: count 2. At t = 10.0: count 1 (the t = 0 event is exactly 10 s old, and the rule is "counts while age < window"). At t = 14: count 0. Fixed window problem: 5 events at 9.9 s and 5 events at 10.1 s are 10 events in 0.2 s. A fixed window [0,10) and [10,20) sees 5 in each, so it would allow a burst of 2x the limit. A sliding window sees all 10.

## 6. Runnable demos

All Python 3.12. No `queue`, `Event`, `Semaphore`, `Timer`, or pools are used. Only `threading.Thread`, `Lock`, `Condition`, `deque`, `heapq`, and `time.monotonic`. **Ask your interviewer which classes are allowed.** For thread code in these scripts: the GIL does **not** make a multi-step update atomic; every shared structure below has a lock that guards it, waiting happens in a `while` loop, and every thread is joined.

### Demo 1: the three clocks, their resolution, and tick rounding

Which function when: `time.time()` for a calendar timestamp; `time.monotonic()` for deadlines, timeouts and elapsed time between two events; `time.perf_counter()` for timing a short piece of code; the `_ns` versions for integer nanoseconds. The script asserts what the docs promise (monotonic flags, positive resolution below 1 ms, `_ns` returns an int) and **prints** the smallest step it sees. It does not assert the step, because it depends on the machine.

```python
"""Three Python clocks: time.time (wall), time.monotonic, time.perf_counter. What each promises."""
import time


def check_monotonic(n=100_000):
    # monotonic must never go backwards, however often we ask
    prev = time.monotonic()
    for _ in range(n):
        now = time.monotonic()
        if now < prev:
            return False
        prev = now
    return True


def smallest_step(clock_ns):
    """Smallest non-zero gap between two back-to-back reads: what the clock can really tell apart."""
    best = None
    for _ in range(2000):
        a = clock_ns()
        b = clock_ns()
        while b == a:
            b = clock_ns()
        d = b - a
        best = d if best is None else min(best, d)
    return best


def ticks_needed(delay_s, tick_s):
    """A timer driven by a tick can only fire on a tick edge: the delay rounds UP to whole ticks."""
    whole, rest = divmod(delay_s, tick_s)
    return int(whole) + (1 if rest > 1e-12 else 0)


if __name__ == "__main__":
    for name in ("time", "monotonic", "perf_counter"):
        info = time.get_clock_info(name)
        print(f"{name:13} adjustable={info.adjustable!s:5} monotonic={info.monotonic!s:5} "
              f"resolution={info.resolution}")
    assert time.get_clock_info("monotonic").monotonic is True
    assert time.get_clock_info("perf_counter").monotonic is True
    # the wall clock can be set by an admin or by NTP, so it carries no promise
    assert time.get_clock_info("time").adjustable is True
    assert check_monotonic()

    # time.time is "seconds since 1970-01-01 UTC": fine for log lines and file dates
    assert time.time() > 1_700_000_000
    # monotonic and perf_counter have an undefined start: only differences mean anything
    t0 = time.monotonic()
    time.sleep(0.02)
    waited = time.monotonic() - t0
    print(f"slept 20 ms, monotonic says {waited * 1000:.2f} ms")
    assert waited >= 0.019

    # the _ns versions return whole nanoseconds as an int, so a long uptime does not lose digits
    # (a float has about 15-16 digits)
    n0 = time.monotonic_ns()
    assert isinstance(n0, int) and isinstance(time.perf_counter_ns(), int)
    # monotonic and monotonic_ns agree to within a second
    assert abs(time.monotonic() - n0 / 1e9) < 1.0
    # every clock reports a positive resolution that is finer than 1 ms on a normal machine
    for name in ("time", "monotonic", "perf_counter"):
        assert 0 < time.get_clock_info(name).resolution < 1e-3
    # what the clock can really tell apart is printed, not asserted: it depends on the machine
    print("smallest step seen: monotonic_ns", smallest_step(time.monotonic_ns), "ns,",
          "perf_counter_ns", smallest_step(time.perf_counter_ns), "ns,",
          "time.time_ns", smallest_step(time.time_ns), "ns")

    # tick-driven timers: with a 10 ms tick, a 3 ms delay still takes one whole tick
    assert ticks_needed(0.003, 0.010) == 1
    assert ticks_needed(0.010, 0.010) == 1
    assert ticks_needed(0.011, 0.010) == 2
    print("OK")
```

Test run:

```text
time          adjustable=True  monotonic=False resolution=1.0000000000000002e-06
monotonic     adjustable=False monotonic=True  resolution=4.166666666666667e-08
perf_counter  adjustable=False monotonic=True  resolution=4.166666666666667e-08
slept 20 ms, monotonic says 22.56 ms
smallest step seen: monotonic_ns 41 ns, perf_counter_ns 41 ns, time.time_ns 1000 ns
OK
```

### Demo 2: why monotonic wins (step and slew on a fake machine)

Brute force: use `time.time()` for deadlines. Thought process: simulate a machine where the wall clock can be stepped or slewed and compare two deadline styles. Better approach: monotonic for deadlines. Note: in this fake machine monotonic equals real time; that is a simplification. Complexity: O(timeout / tick) steps.

```python
"""Why deadlines use a monotonic clock. A fake machine has a wall clock that NTP can STEP (jump)
or SLEW (run slightly fast or slow), and a monotonic clock that only counts real elapsed time."""


class FakeMachine:
    def __init__(self):
        self.real = 0.0            # true elapsed seconds
        self.wall_offset = 1_000_000.0
        self.slew = 1.0            # wall runs at this speed relative to real time
        self._wall_extra = 0.0

    def advance(self, seconds):
        self.real += seconds
        self._wall_extra += seconds * self.slew

    def wall(self):
        return self.wall_offset + self._wall_extra

    def monotonic(self):
        return self.real

    def step_wall(self, delta):
        # an admin or NTP "step": the wall clock jumps, real time does not
        self.wall_offset += delta


def wait_until_deadline(machine, timeout, clock, tick, step_event=None):
    """Poll in `tick` steps until the deadline set from `clock`. Return real seconds that passed."""
    deadline = clock() + timeout
    start_real = machine.real
    fired = False
    while clock() < deadline:
        machine.advance(tick)
        if step_event and not fired and machine.real >= step_event[0]:
            machine.step_wall(step_event[1])
            fired = True
        if machine.real - start_real > 10_000:
            break
    return machine.real - start_real


if __name__ == "__main__":
    # 1) Normal day: both clocks give a 30 s timeout of 30 s.
    m = FakeMachine()
    assert abs(wait_until_deadline(m, 30, m.wall, 1) - 30) < 1
    m = FakeMachine()
    assert abs(wait_until_deadline(m, 30, m.monotonic, 1) - 30) < 1

    # 2) The wall clock is STEPPED back 1 hour at second 5. A wall-clock deadline waits an extra hour.
    m = FakeMachine()
    took = wait_until_deadline(m, 30, m.wall, 1, step_event=(5, -3600))
    print("wall deadline, clock stepped back 1 h: waited", took, "s instead of 30")
    assert took > 3600
    m = FakeMachine()
    took = wait_until_deadline(m, 30, m.monotonic, 1, step_event=(5, -3600))
    print("monotonic deadline, same step: waited", took, "s")
    assert abs(took - 30) < 1

    # 3) The wall clock is stepped FORWARD 1 hour at second 5. A wall-clock deadline fires at once.
    m = FakeMachine()
    took = wait_until_deadline(m, 30, m.wall, 1, step_event=(5, 3600))
    print("wall deadline, clock stepped forward 1 h: fired after", took, "s")
    assert took < 10

    # 4) SLEW: the wall clock runs 0.05 percent fast. A 1000 s wall timeout ends about half a second early.
    # RFC 5905 (NTP) corrects small offsets by adjusting the clock rate and limits it to 500 ppm; 0.05 percent
    # is 500 ppm. On Linux, clock_gettime(2) says CLOCK_MONOTONIC IS affected by such frequency adjustments but
    # not by jumps, so a monotonic deadline can also change by up to that tiny rate. In this fake machine
    # monotonic = real time, which is a simplification.
    m = FakeMachine()
    m.slew = 1.0005
    took = wait_until_deadline(m, 1000, m.wall, 0.1)
    print("wall deadline with 0.05% fast slew: waited", round(took, 1), "s")
    assert 999.0 <= took <= 999.7   # 1000 / 1.0005 = 999.5
    print("OK")
```

Test run:

```text
wall deadline, clock stepped back 1 h: waited 3630.0 s instead of 30
monotonic deadline, same step: waited 30.0 s
wall deadline, clock stepped forward 1 h: fired after 5.0 s
wall deadline with 0.05% fast slew: waited 999.6 s
OK
```

### Demo 3: sleep accuracy and a timeout box

Brute force for a timeout: loop with `time.sleep(0.01)` and check the clock. This wastes wake-ups and adds up to 10 ms latency. Thought process: use `Condition.wait(timeout)` so the thread sleeps until notified or the deadline. Compute the deadline **once** and, after every wake-up, wait only for the **remaining** time. Wait in a `while` loop because a wake-up does not prove the condition is true. Better approach: `TimedBox.get`. The lock guards `_items`. Complexity: O(1) per put and get (the list pop(0) is O(n), fine for tiny queues; use `deque` for large ones).

```python
"""Sleep accuracy and timeouts. sleep() can wake LATE, never meaningfully early.
Then a blocking box with a timeout, built from Lock + Condition and a monotonic deadline."""
import threading
import time


def measure_sleep(seconds, n):
    # how long each sleep really took, measured with a monotonic clock
    out = []
    for _ in range(n):
        t0 = time.monotonic()
        time.sleep(seconds)
        out.append(time.monotonic() - t0)
    return sorted(out)


class TimedBox:
    """One slot. get(timeout) waits for a value or gives up at a deadline.
    The lock guards `_items`. Waiters sleep on `_cond` and always re-check in a loop."""

    def __init__(self):
        self._items = []
        self._lock = threading.Lock()
        self._cond = threading.Condition(self._lock)

    def put(self, x):
        with self._cond:
            self._items.append(x)
            self._cond.notify()

    def get(self, timeout):
        # compute the deadline ONCE; after each wake-up wait only for what is left
        deadline = time.monotonic() + timeout
        with self._cond:
            while not self._items:
                remaining = deadline - time.monotonic()
                if remaining <= 0:
                    raise TimeoutError
                self._cond.wait(remaining)
            return self._items.pop(0)


if __name__ == "__main__":
    for want in (0.001, 0.010):
        xs = measure_sleep(want, 40)
        p50, p99 = xs[len(xs) // 2], xs[int(len(xs) * 0.99)]
        print(f"sleep {want * 1000:.0f} ms: median {p50 * 1000:.2f} ms, p99 {p99 * 1000:.2f} ms, "
              f"max {xs[-1] * 1000:.2f} ms")
        # never meaningfully early (small tolerance for clock rounding); no upper bound is promised
        assert xs[0] >= want - 0.0005

    box = TimedBox()
    t0 = time.monotonic()
    try:
        box.get(0.2)
        raise AssertionError("expected timeout")
    except TimeoutError:
        pass
    took = time.monotonic() - t0
    print(f"empty box timed out after {took * 1000:.0f} ms (asked 200)")
    assert 0.19 <= took < 2.0

    # a producer thread puts a value after 50 ms; the waiter returns early, not at the deadline
    result = []

    def waiter():
        result.append(box.get(5.0))

    th = threading.Thread(target=waiter)
    t0 = time.monotonic()
    th.start()
    time.sleep(0.05)
    box.put("hello")
    th.join()
    assert result == ["hello"]
    assert time.monotonic() - t0 < 2.0
    print("OK")
```

Test run:

```text
sleep 1 ms: median 1.26 ms, p99 1.30 ms, max 1.30 ms
sleep 10 ms: median 12.29 ms, p99 12.55 ms, max 12.55 ms
empty box timed out after 202 ms (asked 200)
OK
```

### Demo 4: a delay queue (heap + Condition)

Brute force: a thread per timer that sleeps. Costs one thread per item. Thought process: keep a min-heap of `(due_time, seq, item)`; the `seq` breaks ties so two items are never compared. One consumer waits for the earliest due time. If a new earlier item arrives, wake the consumer so it re-computes its wait. Do the single-threaded version first with an injected clock (tests run with no sleeping), then the thread-safe one. The lock guards the heap, `_seq` and `_closed`. `close()` lets the consumer drain and exit, and the script joins it. Complexity: O(log n) per add and take, O(n) space.

```python
"""Delay queue: items come out only when their time has come. Min-heap + Condition + monotonic clock.
Step 1: single-threaded with an injected clock (easy to test). Step 2: thread-safe, blocking version."""
import heapq
import threading
import time


class DelayQueue:
    """Single-threaded. `clock` is a function, so tests can pass a fake one."""

    def __init__(self, clock=time.monotonic):
        self._clock = clock
        self._heap = []     # entries: (due_time, seq, item); seq breaks ties so items are never compared
        self._seq = 0

    def add(self, delay, item):
        self._seq += 1
        heapq.heappush(self._heap, (self._clock() + delay, self._seq, item))

    def poll(self):
        """Return one due item, or None. O(log n)."""
        if self._heap and self._heap[0][0] <= self._clock():
            return heapq.heappop(self._heap)[2]
        return None


class BlockingDelayQueue:
    """Thread-safe. The lock guards _heap, _seq and _closed. Consumers wait on _cond."""

    def __init__(self):
        self._heap = []
        self._seq = 0
        self._closed = False
        self._lock = threading.Lock()
        self._cond = threading.Condition(self._lock)

    def add(self, delay, item):
        with self._cond:
            self._seq += 1
            heapq.heappush(self._heap, (time.monotonic() + delay, self._seq, item))
            # a new earliest item means sleepers must re-compute how long to wait
            self._cond.notify_all()

    def close(self):
        with self._cond:
            self._closed = True
            self._cond.notify_all()

    def take(self):
        """Block until an item is due. Return None when closed and empty."""
        with self._cond:
            while True:
                if self._heap:
                    wait = self._heap[0][0] - time.monotonic()
                    if wait <= 0:
                        return heapq.heappop(self._heap)[2]
                    self._cond.wait(wait)
                elif self._closed:
                    return None
                else:
                    self._cond.wait()


if __name__ == "__main__":
    # Step 1: fake clock, no sleeping, fully deterministic
    now = [0.0]
    q = DelayQueue(clock=lambda: now[0])
    q.add(5, "late")
    q.add(1, "early")
    q.add(1, "early-2")            # same due time: FIFO by seq
    assert q.poll() is None
    now[0] = 1.0
    assert q.poll() == "early" and q.poll() == "early-2" and q.poll() is None
    now[0] = 5.0
    assert q.poll() == "late" and q.poll() is None

    # Step 2: threads. One consumer takes items in due order; the last add is the earliest.
    bq = BlockingDelayQueue()
    got = []

    def consumer():
        while True:
            x = bq.take()
            if x is None:
                return
            got.append(x)

    th = threading.Thread(target=consumer)
    th.start()
    t0 = time.monotonic()
    bq.add(0.30, "c")
    bq.add(0.15, "b")
    bq.add(0.02, "a")              # earlier than what the consumer is waiting for: it must wake
    time.sleep(0.5)
    bq.close()
    th.join()
    print("order:", got, "| total", round(time.monotonic() - t0, 2), "s")
    assert got == ["a", "b", "c"]
    print("OK")
```

Test run:

```text
order: ['a', 'b', 'c'] | total 0.5 s
OK
```

### Demo 5: a hashed timer wheel

```python
"""Hashed timer wheel: O(1) add, O(1) per tick. Slot = (now + delay) % size; `rounds` counts extra laps.
Compare with a heap: O(log n) add and O(log n) pop. Good when there are very many timeouts."""
import heapq


class TimerWheel:
    def __init__(self, size):
        self.size = size
        self.slots = [[] for _ in range(size)]   # each slot: list of [rounds_left, item]
        self.now = 0                             # current tick number

    def add(self, delay_ticks, item):
        # a delay of d ticks fires when `now` reaches now + d
        assert delay_ticks >= 1
        slot = (self.now + delay_ticks) % self.size
        rounds = (delay_ticks - 1) // self.size
        self.slots[slot].append([rounds, item])

    def tick(self):
        """Advance one tick and return the items that fire now."""
        self.now += 1
        slot = self.slots[self.now % self.size]
        fired, keep = [], []
        for entry in slot:
            if entry[0] == 0:
                fired.append(entry[1])
            else:
                entry[0] -= 1
                keep.append(entry)
        self.slots[self.now % self.size] = keep
        return fired


def heap_fire_times(delays):
    # reference answer: sort by due tick with a heap
    h = [(d, i, name) for i, (name, d) in enumerate(delays)]
    heapq.heapify(h)
    return [(d, name) for d, _, name in sorted(h)]


if __name__ == "__main__":
    delays = [("a", 1), ("b", 3), ("c", 8), ("d", 8), ("e", 20), ("f", 5)]
    w = TimerWheel(size=8)
    for name, d in delays:
        w.add(d, name)
    fired_at = {}
    for t in range(1, 25):
        for name in w.tick():
            fired_at[name] = t
    print("fired at:", fired_at)
    # every timer fires exactly at its delay, even those longer than one lap of the wheel
    assert fired_at == dict(delays)
    # same order as the heap gives
    assert [n for _, n in heap_fire_times(delays)][:3] == ["a", "b", "f"]
    # nothing is left behind
    assert all(not s for s in w.slots)
    print("OK")
```

Test run:

```text
fired at: {'a': 1, 'b': 3, 'f': 5, 'c': 8, 'd': 8, 'e': 20}
OK
```

### Demo 6: a sliding window counter

Brute force: keep every event, scan all of them for each count: O(total events) per call and memory grows forever. Thought process: only the last `window` seconds matter, and events arrive in time order, so keep a `deque` per key, append on the right and drop old ones from the left. Each event is added once and removed once: O(1) amortized. Drop a key when its deque is empty, or memory grows with every key you ever saw.

**The leak, and the purge.** `count` drops a quiet key only when somebody asks about it. An IP that sends one request and never returns would stay in the dictionary forever. The script shows it: 1000 one-time IPs, then silence past the window, then 100 new requests. Without a purge the dictionary holds 1100 keys. With a sweep every 100 records (`purge_every=100`), it holds the 100 new ones, and an explicit `purge()` (for example from a timer) takes it to 0. The sweep is O(keys) and runs once per `purge_every` records, so the cost per record is small. Pick `purge_every` from memory limits: a small number means more sweeps, a big number means more dead keys.

**Two attributes at once.** The interview version groups by IP, and also by other things such as the browser agent. `GroupedCounter` writes each event into three deques: one by IP, one by agent, one by the (IP, agent) pair. A read picks the deque from the attributes you give (`count(ip=...)`, `count(agent=...)`, or both) and costs O(1) amortized. A write costs three appends. One lock guards all three, so a reader never sees the IP count updated and the pair count not yet. The other design is one deque per event and a scan on read: smaller writes, slower reads. Say the trade-off out loud.

Make it thread-safe with one lock that guards the whole dictionary (simple and correct; per-key locks are a later optimization). The GIL does not make `deque.append` plus eviction a single step, so the lock stays. The complete interview problem, with grouping by other attributes, is [S00-request-counter-by-ip-time-window](../../example-questions/S00-request-counter-by-ip-time-window.md).

```python
"""Sliding time window counter. Count events per key in the last `window` seconds.
Step 1: brute force (scan all events). Step 2: deque per key, drop old ones. Step 3: thread-safe,
with a purge of idle keys. Step 4: group by two attributes (IP and browser agent) at once.
The full interview version is in system-coding/example-questions/S00-request-counter-by-ip-time-window."""
import threading
import time
from collections import deque


class BruteForce:
    def __init__(self, window, clock):
        self.window, self.clock = window, clock
        self.events = []                       # (key, time) for every event ever: memory grows forever

    def record(self, key):
        self.events.append((key, self.clock()))

    def count(self, key):
        now = self.clock()
        # O(total events) per call
        return sum(1 for k, t in self.events if k == key and t > now - self.window)


class SlidingWindowCounter:
    """The lock guards `_by_key` and `_since_purge`. Per key a deque of timestamps, oldest on the left.
    Window rule: an event counts while  now - t < window  (the oldest edge is exclusive).
    A key that is recorded once and never asked about would keep its deque for ever, so
    every `purge_every` records we sweep ALL keys and drop the ones that have gone quiet."""

    def __init__(self, window, clock=time.monotonic, purge_every=1000):
        self.window, self.clock = window, clock
        self.purge_every = purge_every
        self._by_key = {}
        self._since_purge = 0
        self._lock = threading.Lock()

    def _evict(self, dq, now):
        # each event is added once and removed once, so cost is O(1) amortized
        while dq and dq[0] <= now - self.window:
            dq.popleft()

    def _purge_locked(self, now):
        # caller holds the lock. Cost O(keys), paid once per `purge_every` records
        for key in list(self._by_key):
            dq = self._by_key[key]
            self._evict(dq, now)
            if not dq:
                del self._by_key[key]
        self._since_purge = 0

    def purge(self):
        with self._lock:
            self._purge_locked(self.clock())

    def record(self, key):
        with self._lock:
            now = self.clock()
            dq = self._by_key.setdefault(key, deque())
            dq.append(now)
            self._evict(dq, now)
            self._since_purge += 1
            if self._since_purge >= self.purge_every:
                self._purge_locked(now)

    def count(self, key):
        with self._lock:
            now = self.clock()
            dq = self._by_key.get(key)
            if dq is None:
                return 0
            self._evict(dq, now)
            if not dq:
                # forget keys with no events, or memory grows with every key ever seen
                del self._by_key[key]
                return 0
            return len(dq)

    def key_count(self):
        with self._lock:
            return len(self._by_key)


class GroupedCounter:
    """Counts by IP, by browser agent, and by the pair, all in the same window.
    One event is written into three deques (one per grouping), so a read is O(1) amortized
    and a write costs 3 appends. The lock guards `_data` and `_since_purge`; one lock for all
    three groupings, so a reader never sees the IP count updated but the pair count not yet."""

    GROUPS = (("ip",), ("agent",), ("ip", "agent"))

    def __init__(self, window, clock=time.monotonic, purge_every=1000):
        self.window, self.clock, self.purge_every = window, clock, purge_every
        self._data = {g: {} for g in self.GROUPS}
        self._since_purge = 0
        self._lock = threading.Lock()

    def _evict(self, dq, now):
        while dq and dq[0] <= now - self.window:
            dq.popleft()

    def record(self, ip, agent):
        values = {"ip": ip, "agent": agent}
        with self._lock:
            now = self.clock()
            for g in self.GROUPS:
                key = tuple(values[a] for a in g)
                dq = self._data[g].setdefault(key, deque())
                dq.append(now)
                self._evict(dq, now)
            self._since_purge += 1
            if self._since_purge >= self.purge_every:
                self._purge_locked(now)

    def _purge_locked(self, now):
        for g in self.GROUPS:
            table = self._data[g]
            for key in list(table):
                self._evict(table[key], now)
                if not table[key]:
                    del table[key]
        self._since_purge = 0

    def count(self, ip=None, agent=None):
        # pick the grouping from the attributes that were given; None = "any"
        g = tuple(a for a, v in (("ip", ip), ("agent", agent)) if v is not None)
        if not g:
            raise ValueError("give at least one attribute")
        key = tuple(v for v in (ip, agent) if v is not None)
        with self._lock:
            now = self.clock()
            dq = self._data[g].get(key)
            if dq is None:
                return 0
            self._evict(dq, now)
            return len(dq)

    def purge(self):
        with self._lock:
            self._purge_locked(self.clock())

    def key_count(self):
        with self._lock:
            return sum(len(t) for t in self._data.values())


if __name__ == "__main__":
    now = [0.0]
    clock = lambda: now[0]
    for cls in (BruteForce, SlidingWindowCounter):
        c = cls(10, clock)
        now[0] = 0.0
        c.record("1.1.1.1")
        now[0] = 4.0
        c.record("1.1.1.1")
        c.record("2.2.2.2")
        now[0] = 9.9
        assert c.count("1.1.1.1") == 2
        # at t=10 the event from t=0 is exactly `window` old: it no longer counts
        now[0] = 10.0
        assert c.count("1.1.1.1") == 1
        now[0] = 14.0
        assert c.count("1.1.1.1") == 0 and c.count("2.2.2.2") == 0
        assert c.count("never-seen") == 0

    # fixed window problem: 5 events at t=9.9 and 5 at t=10.1 are 10 events in 0.2 s,
    # but a fixed window [0,10), [10,20) sees only 5 in each. The sliding window sees all 10.
    now[0] = 0.0
    sw = SlidingWindowCounter(10, clock)
    now[0] = 9.9
    for _ in range(5):
        sw.record("k")
    now[0] = 10.1
    for _ in range(5):
        sw.record("k")
    assert sw.count("k") == 10

    # THE LEAK: 1000 IPs each send one request and are never asked about again.
    now[0] = 0.0
    leaky = SlidingWindowCounter(10, clock, purge_every=10**9)    # purge off
    tidy = SlidingWindowCounter(10, clock, purge_every=100)       # sweep every 100 records
    for i in range(1000):
        leaky.record(f"ip{i}")
        tidy.record(f"ip{i}")
    now[0] = 50.0                              # long after the window
    # purging runs on activity: 100 more requests from new IPs trigger a sweep of ALL keys
    for i in range(100):
        leaky.record(f"new{i}")
        tidy.record(f"new{i}")
    print("keys held after the window: no purge", leaky.key_count(), "| purge_every=100", tidy.key_count())
    assert leaky.key_count() == 1100           # every old key is still held
    assert tidy.key_count() == 100             # the 1000 old keys are gone; only the new 100 remain
    now[0] = 100.0
    tidy.purge()                               # an explicit sweep, for example from a timer
    assert tidy.key_count() == 0

    # two attributes: IP and browser agent, one window, one lock
    now[0] = 0.0
    g = GroupedCounter(10, clock)
    g.record("1.1.1.1", "chrome")
    now[0] = 3.0
    g.record("1.1.1.1", "firefox")
    g.record("2.2.2.2", "chrome")
    assert g.count(ip="1.1.1.1") == 2
    assert g.count(agent="chrome") == 2
    assert g.count(ip="1.1.1.1", agent="chrome") == 1
    assert g.count(ip="9.9.9.9") == 0
    now[0] = 10.5                               # the t=0 event is out; the t=3 events remain
    assert g.count(ip="1.1.1.1") == 1 and g.count(agent="chrome") == 1
    now[0] = 20.0
    g.purge()
    assert g.key_count() == 0
    try:
        g.count()
        raise AssertionError("expected ValueError")
    except ValueError:
        pass

    # threads: 4 threads x 500 records on the real clock; the lock keeps every one
    real = SlidingWindowCounter(60)
    grp = GroupedCounter(60)

    def worker():
        for _ in range(500):
            real.record("ip")
            grp.record("ip", "agent")

    ts = [threading.Thread(target=worker) for _ in range(4)]
    for t in ts:
        t.start()
    for t in ts:
        t.join()
    assert real.count("ip") == 2000
    assert grp.count(ip="ip") == 2000 and grp.count(agent="agent") == 2000
    assert grp.count(ip="ip", agent="agent") == 2000
    print("OK")
```

Test run:

```text
keys held after the window: no purge 1100 | purge_every=100 100
OK
```

## 7. Logical clocks: ordering events across machines

**Why this is here.** "Monotonic or wall?" is often followed by "and across two machines?" The answer: each machine has its own clock, and they never agree exactly. If machine A stamps an event 10:00:05 and machine B stamps its reply 10:00:03, that does not mean the reply came first. A clock that is a few seconds fast can flip the order. So when order matters across machines, use a **logical clock**: a counter that tracks cause and effect, not the time of day.

**Sources.** I opened no source for this section. The rules below are the standard textbook rules written from memory, and the demo runs them. [GUESS: check the wording against Lamport's 1978 paper or a distributed systems text before you quote it.] The lesson [../3-persistence/10-distributed-systems-basics](../3-persistence/10-distributed-systems-basics.md) covers retries and ack on an unreliable network; it does not cover logical clocks.

### The idea

One event **happened before** another (written a -> b) when:

1. both are in the same process and a came first, or
2. a is the **send** of a message and b is its **receive**, or
3. a -> c and c -> b (it chains).

Two events with no such chain are **concurrent**: neither could have caused the other.

| Clock | State | Rule | What you can say |
|---|---|---|---|
| **Lamport** | one integer per process | tick before each event or send. On receive: `time = max(mine, message) + 1` | If a -> b then stamp(a) < stamp(b). **The reverse is false**: a smaller stamp does not prove cause |
| **Vector** | a list of n integers (n = number of processes) | tick your own slot on each event. On receive: element-wise max with the message, then tick your own slot | a -> b exactly when every slot of a is <= b's and the two vectors differ. If neither is <= the other, the events are **concurrent** |
| **Hybrid logical clock** | wall time plus a small counter | Keep stamps close to real time and still ordered by cause | [GUESS: this is my memory of the idea (used by some databases); I did not open a source. Name it as an idea only.] |

Cost: a Lamport stamp is one integer on every message. A vector stamp grows with the number of processes (O(n) per message), which is why big systems prefer other schemes. [GUESS: that last remark is general knowledge.]

### Real-life analogy

A group chat where every phone has a different clock. The time shown next to a message is unreliable. But the **"replying to this message"** link is always right: a reply comes after what it replies to. A Lamport clock is a numbering of messages that respects those reply links. A vector clock also tells you when two messages were sent without either person having seen the other.

### Diagram

```text
time flows left to right (real time is NOT used; only the messages link the lines)

P0:  a(1) --- send(2) ------------------------.
                                               \
P1:  c(1) ---------------------------------- recv(3) --- d(4)

P2:  e(1) ------------------------------------------------   (never talks to P0 or P1)

send(2) -> recv(3): 2 < 3, as the rule requires.
e(1) and recv(3): the stamps look ordered, but e never talked to anyone.
Stamp order does not prove cause. Vector clocks say e and recv are concurrent.
```

### Worked numbers (from the demo)

| Step | Lamport | Vector (P0, P1, P2) |
|---|---|---|
| P0 local event, then send | P0 = 2, message carries 2 | P0 sends (1, 0, 0) |
| P1 receives (was 0) | max(0, 2) + 1 = **3** | P1 = (1, 1, 0) |
| P2 acts alone | stamp 1 | P2 = (0, 0, 1) |
| Compare P1's receive with P2's event | 3 vs 1: looks ordered (wrong to conclude) | (1,1,0) vs (0,0,1): **concurrent** |
| P1 sends (1, 2, 0) and P2 receives | - | P2 = max((0,0,1),(1,2,0)) = (1,2,1), then tick: **(1, 2, 2)** |

Wall-clock trap in the demo: A's clock is 5 s ahead, so A's event at real time 10 is stamped 15, and B's reply at real time 11 is stamped 11. Comparing wall stamps says the reply came first. The Lamport rule gives the send a smaller stamp than the receive, which is right.

### Demo 7: Lamport and vector clocks

Brute force: sort all events by wall-clock time. This breaks when clocks differ (the trap above). Thought process: we do not need the time, only the order of cause and effect, and a message already carries that link. Put a counter on each message. Single-threaded: processes are objects and a send returns the stamp the message carries, so there is nothing to lock. In a real system, each process would hold a lock around its own clock. Complexity: O(1) per event for Lamport, O(n) for vector.

```python
"""Logical clocks: ordering events across machines without trusting their wall clocks.
Lamport clock (one integer per process) and vector clock (one integer per process, in a list).
Single-threaded: processes are plain objects and "sending a message" is a function call that
returns the timestamp the message carries."""


class LamportClock:
    """Rules: tick before each local event or send; on receive, jump to max(mine, message) + 1."""

    def __init__(self):
        self.time = 0

    def local_event(self):
        self.time += 1
        return self.time

    def send(self):
        # a send is an event; the message carries the new time
        self.time += 1
        return self.time

    def receive(self, msg_time):
        self.time = max(self.time, msg_time) + 1
        return self.time


class VectorClock:
    """Process i keeps a list v of length n. Tick v[i] on each event. On receive, take the
    element-wise max with the message's vector, then tick v[i]."""

    def __init__(self, n, i):
        self.i = i
        self.v = [0] * n

    def local_event(self):
        self.v[self.i] += 1
        return list(self.v)

    def send(self):
        self.v[self.i] += 1
        return list(self.v)

    def receive(self, msg_v):
        self.v = [max(a, b) for a, b in zip(self.v, msg_v)]
        self.v[self.i] += 1
        return list(self.v)


def compare(a, b):
    """'before' if a happened-before b, 'after' if b before a, 'equal', else 'concurrent'."""
    le = all(x <= y for x, y in zip(a, b))
    ge = all(x >= y for x, y in zip(a, b))
    if le and ge:
        return "equal"
    if le:
        return "before"
    if ge:
        return "after"
    return "concurrent"


if __name__ == "__main__":
    # --- Lamport: A does 2 events, sends to B; B was at 0 ---
    a, b = LamportClock(), LamportClock()
    a.local_event()                     # A = 1
    m = a.send()                        # A = 2, message carries 2
    got = b.receive(m)                  # B = max(0, 2) + 1 = 3
    print("Lamport: send stamped", m, "| receive stamped", got)
    assert (m, got) == (2, 3)
    # if event X happened-before Y, then stamp(X) < stamp(Y)
    assert m < got
    # BUT the reverse is false: a smaller stamp does not prove "happened before".
    c = LamportClock()
    e1 = c.local_event()                # C does one event, stamp 1; it never talks to anyone
    e2 = a.local_event()                # A's next event, stamp 3 (A was at 2)
    print("Lamport: unrelated events stamped", e1, "and", e2, "(look ordered, are concurrent)")
    assert e1 < e2

    # --- Vector clocks fix that: they can say "concurrent" ---
    p = [VectorClock(3, i) for i in range(3)]
    s1 = p[0].send()                    # P0 sends (1,0,0)
    r1 = p[1].receive(s1)               # P1 receives -> (1,1,0)
    x = p[2].local_event()              # P2 acts alone -> (0,0,1)
    print("vectors: send", s1, "| receive", r1, "| P2 alone", x)
    assert s1 == [1, 0, 0] and r1 == [1, 1, 0] and x == [0, 0, 1]
    assert compare(s1, r1) == "before"            # the send happened before the receive
    assert compare(r1, x) == "concurrent"         # no message links them
    assert compare(x, x) == "equal"
    assert compare(r1, s1) == "after"
    # P2 hears from P1: now P2's next event is after the receive
    s2 = p[1].send()                    # (1,2,0)
    r2 = p[2].receive(s2)               # max((0,0,1),(1,2,0)) = (1,2,1), then P2 ticks: (1,2,2)
    assert r2 == [1, 2, 2]
    assert compare(r1, r2) == "before"

    # --- Two wall clocks that disagree give a wrong order; the Lamport rule does not care ---
    # machine A's wall clock is 5 s ahead. A's event (real time 10) is stamped 15; B's reply (real 11) is 11.
    wall_a, wall_b = 10 + 5, 11
    assert wall_a > wall_b                        # the wall clocks say the REPLY came first (wrong)
    la, lb = LamportClock(), LamportClock()
    req = la.send()
    rep_in = lb.receive(req)
    assert req < rep_in                           # the logical order is right
    print("OK")
```

Test run:

```text
Lamport: send stamped 2 | receive stamped 3
Lamport: unrelated events stamped 1 and 3 (look ordered, are concurrent)
vectors: send [1, 0, 0] | receive [1, 1, 0] | P2 alone [0, 0, 1]
OK
```

### Practice MCQs for logical clocks

**Q1.** Process A has Lamport time 4 and sends a message stamped 4 to B, whose clock is 7. What is B's time after the receive?
A) 5. B) 7. C) 8. D) 11.
**Answer: C.** max(7, 4) + 1 = 8.

**Q2.** B's clock is 2. It receives a message stamped 9. B's time after the receive?
A) 9. B) 10. C) 11. D) 3.
**Answer: B.** max(2, 9) + 1 = 10.

**Q3.** Vector clocks (2, 1, 0) and (1, 2, 0). What is the relation?
A) The first is before the second. B) The second is before the first. C) They are concurrent. D) They are equal.
**Answer: C.** The first is bigger in slot 0 and smaller in slot 1.

**Q4.** Two events on different machines have Lamport stamps 3 and 5. What can you say about the event stamped 5 (call it b) and the one stamped 3 (call it a)?
A) a definitely caused b. B) b did **not** happen before a. They are ordered a -> b or concurrent. C) They are concurrent. D) Nothing at all.
**Answer: B.** If b -> a, then stamp(b) < stamp(a), which is false here. But a smaller stamp does not prove cause.

**Q5.** Vector (1, 2, 1) and (1, 2, 2). What is the relation?
A) The first happened before the second. B) The second happened before the first. C) Concurrent. D) Equal.
**Answer: A.** Every slot of the first is <= the second, and they differ.

### Follow-ups for this section

- "Can I use wall clocks to order events across machines?" (Only within an error bound. Clocks drift, and NTP can step them. For cause and effect, use a logical clock.)
- "Lamport vs vector clocks?" (Lamport: one integer, cheap, but it cannot detect concurrency. Vector: detects concurrency, costs O(n) per message.)
- "Where would this show up?" (ordering writes between replicas, and detecting conflicting writes. [GUESS: general knowledge; I opened no source for the uses.])

## 8. Common mistakes

- Using `time.time()` for timeouts, deadlines, rate-limit windows or elapsed time. A clock step breaks all of them.
- Using `time.monotonic()` for a calendar time to show a user. Its start point is undefined.
- Comparing values from different clocks, or saving a monotonic value to disk. After a reboot, it means nothing.
- Computing a new deadline after every wake-up in a wait loop, so the timeout can stretch forever. Compute the deadline once.
- `if` instead of `while` around `wait`. A wake-up may be spurious or another thread may have taken the item.
- Assuming `sleep(0.01)` takes 10 ms. It is a lower bound.
- Tests that sleep and then assert tight timing. They flake on a busy machine. Inject a fake clock instead.
- Comparing `<` vs `<=` at the window edge without stating it. Say it out loud.
- Letting an expired key stay in a dictionary. This is a memory leak. Dropping it only inside `count` is not enough: keys that are never asked about need a periodic purge (demo 6).
- Comparing timestamps from two machines to decide which event came first. Their wall clocks can differ (section 7 below).
- Forgetting to wake sleepers when an earlier item is added to a delay queue.

## 9. How it shows up in the interview

Rubrik's sample system-coding question is a thread-safe counter of requests grouped by IP over a time window, with other groupings such as browser agent. Expect to be asked: "Which clock?", "What happens at the window edge?", "How do you free old data?", "How do you test it without sleeping?", "What if two requests arrive together?". The full problem is [S00-request-counter-by-ip-time-window](../../example-questions/S00-request-counter-by-ip-time-window.md). Timed waits show up in [A05-bounded-queue-and-thread-pool](../../example-questions/A05-bounded-queue-and-thread-pool.md), [A08-submit-work-block-until-complete](../../example-questions/A08-submit-work-block-until-complete.md) and [A15-ticket-booking](../../example-questions/A15-ticket-booking.md). Dependency expiry with retention is in [A02-dependency-graph-with-retention](../../example-questions/A02-dependency-graph-with-retention.md). Condition variables in depth: [../2-concurrency/05-condition-variables](../2-concurrency/05-condition-variables.md).

### Practice MCQs

**Q1.** You implement a 5-second timeout. Which clock?
A) `time.time()`. B) `time.monotonic()`. C) `datetime.now()`. D) `time.localtime()`.
**Answer: B.** The others are wall-clock based and can jump.

**Q2.** NTP steps the wall clock back by 2 seconds while your code waits on `deadline = time.time() + 10`. What happens?
A) Nothing. B) The wait ends about 2 seconds late (about 12 real seconds). C) It ends 2 seconds early. D) It raises an error.
**Answer: B.**

**Q3.** `time.sleep(0.05)` returned after 0.052 s. Is this a bug?
A) Yes. B) No: sleep can take longer than asked, by an arbitrary amount. C) Yes, Python rounds up. D) Only on Windows.
**Answer: B.** The Python docs say the time may be longer.

**Q4.** Window = 10 s. An event at t = 0. At t = 10.0 your counter says 1, but the spec says "events in the last 10 seconds". What is the missing piece?
A) A bug in the lock. B) The edge rule. Decide whether an event exactly 10 s old counts, write it down, and ask the interviewer. C) The clock is wrong. D) Use `float`.
**Answer: B.**

**Q5.** A delay queue has a consumer waiting for an item due in 60 s. A new item due in 1 s is added. What must `add` do?
A) Nothing. B) Notify the waiting consumer so it recomputes its wait time. C) Restart the thread. D) Sort the heap.
**Answer: B.**

### Likely follow-ups

- "How do you unit test code that uses time?" (inject a `clock` function; use a fake clock that you advance by hand.)
- "Heap vs timer wheel?" (see 5E.)
- "Fixed window vs sliding window vs token bucket?" (fixed: O(1) memory but 2x burst at the edge; sliding log: exact, memory per event; token bucket: smooth rate and burst control. Token bucket is covered in the system-coding question files, not in this lesson.)
- "Why not one thread per timer?" (cost of threads; a heap or wheel with one worker scales.)
- "What if the process is suspended (laptop sleep)?" On Linux, the `clock_gettime(2)` man page says `CLOCK_MONOTONIC` does not count suspended time and `CLOCK_BOOTTIME` does. [GUESS: whether Python's `time.monotonic` counts it on macOS or Windows; I did not check.]
- "How do you stop the counter leaking memory?" (purge idle keys every N records and on a timer; show the 1100 vs 100 keys from demo 6.)
- "Group by IP and by browser agent?" (one deque per grouping and one lock, or one event list and a scan on read; state the trade-off.)
- "Which clock do two machines share?" (none; use a logical clock to order events, or accept a wall-clock error bound. Section 7.)

## 10. Say it like this

> A computer has more than one clock. The wall clock tells the date. It can be set by an admin or by NTP, and it can jump backward. So I never use it for timeouts or deadlines. For those I use the monotonic clock, which cannot go backward. For timing small pieces of code I use perf_counter. A sleep waits at least the asked time, but it can wake late, because the OS only checks on timer ticks and other work may be running. For a timeout wait, I compute the deadline once. Then I wait on a condition with the remaining time, in a loop. For a delay queue I keep a min-heap of due times, and when a new earlier item arrives I wake the waiting thread. For a sliding window, I keep a deque of timestamps per key and drop the old ones from the left. That is O(1) amortized. I also purge keys that went quiet, or the dictionary grows forever. I test it with a fake clock so the tests do not sleep. Across two machines I do not trust wall clocks for order. I use a logical clock: a Lamport counter that jumps to one more than the largest value it has seen, or a vector clock if I need to know that two events were concurrent.
