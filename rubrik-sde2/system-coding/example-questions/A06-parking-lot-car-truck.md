# A06: Thread-safe 1-D parking lot: car and truck

Family: resource allocation. Source: pack System Coding bank, row A6 (and D1). Difficulty in the pack: **Hard**. Tier: **1** (item 5).

Back to the [questions index](00-index.md). Related: [A18 thread-safe memory allocator](A18-thread-safe-memory-allocator.md), [A16 two queues in one array](A16-two-queues-one-array.md), [lesson: free-space management](../lessons/1-virtualization/10-free-space-management.md), [lesson: locks](../lessons/2-concurrency/03-locks.md).

The pack's problem D1 ("Thread-safe 1-D parking lot, also A6") is the same problem. It lives only in this file.

Source: pack bank A6: "car 1 spot, truck 2 consecutive; concurrent park/remove; best-fit variant." It is Tier 1 item 5. Your handoff file also lists a car/truck allocator (Q9, follow-ups: fragmentation, failed allocation, double allocation, scan complexity, ownership validation). The handoff's claims are leads. I used them only for the topic list.

## 1. The prompt

"A parking lot is a row of N spots. A car takes 1 spot. A truck takes 2 spots next to each other. Many threads park and remove vehicles at the same time. Never park two vehicles in one spot. Then: choose the best-fitting place."

## 2. What the interviewer tests

| They watch for | Why |
|---|---|
| Check-then-act is one atomic step | Two threads must not both see the same free spots. |
| "Two spots next to each other" | It is a search for a free run, not a count. |
| Fragmentation | 2 free spots in total do not mean a truck fits. |
| Remove validates the owner | A wrong id must not free someone else's spot. |
| Best fit vs first fit | Trade-off talk. |
| What to do when full | Fail fast, or wait. You must pick. |

## 3. Clarifying questions (with defaults)

| Question | Default |
|---|---|
| When the lot is full, block or fail? | Return `None` (fail fast). Offer `wait=True` with a timeout as an extra. |
| Is the vehicle id unique? | Yes. A second park of the same id is an error. |
| Can a truck be split across a gap? | No. Two spots must touch. |
| Do I return the spot number? | Yes, the start index. |
| What does `remove` do for an unknown id? | Return `False`. |
| Which placement rule? | First fit by default. Best fit as an option. |
| Do I need to move parked cars to make room? | No. |
| Two threads wait with the same id? | One parks. The other gets `ValueError` when it wakes. |
| Should a waiting truck be served before later cars? | Default no (simple). `fair=True` gives arrival order. |

## 4. Assumptions

- N is fixed at creation. Spots are numbered 0 to N-1.
- A vehicle never moves after it is parked.
- The GIL does not make "find a run, then mark it" atomic. Two threads can both find the same run. So we lock.
- Ask the interviewer which classes are allowed. Here: Lock and Condition only.

## 5. The API

```text
ParkingLot(n_spots, strategy="first" | "best", fair=False)
park(vid, kind, wait=False, timeout=None) -> start index or None
            ValueError for a duplicate id, even while waiting
            fair=True: waiting parkers are served in arrival order
remove(vid) -> True if it was parked
snapshot() -> list of owners per spot
free_count()
```

## 6. The single-threaded version

### Brute force

For each start `i`, check that spots `i .. i+size-1` are all free. Park at the first `i` that works. This is O(N x size) per park. Size is 1 or 2, so it is O(N).

### Better

One pass that finds free runs `(start, length)`:

- First fit: first run with `length >= size`.
- Best fit: the run with the smallest `length >= size`. This keeps big runs for trucks, so it fragments less. Ties go to the lowest index.

Still O(N) per park. To go faster, keep a sorted structure of free runs (see follow-ups). Say that out loud, but do not build it unless asked.

Example of best fit with `.` free and `T` taken:

```text
index:   0 1 2 3 4 5 6 7 8 9 10 11 12
spots:   T T T T T T T T . . T  T  .
a car:   first fit -> index 8      (the first run, length 2)
         best fit  -> index 12     (the run of length 1, an exact fit)
```

## 7. Thought process: make it thread-safe

1. Shared state: `_spots` (the array) and `_where` (id -> start, size).
2. The danger is *check then act*: "find free run" and "mark it" must not be split. If thread A finds spots 3,4 and thread B also finds 3,4 before A marks them, both park there.
3. One lock for both structures. Every public method takes the lock for its whole body. The array and the dict must agree, so they share one lock.
4. Why not one lock per spot? A truck needs two. Locking spot i and i+1 means lock ordering and more risk. One lock is simpler. State this trade-off.
5. Blocking variant: a `Condition` on the same lock. `remove` calls `notify_all`. A waiting `park` re-runs the search in a `while` loop.
6. The duplicate-id check sits **inside** the wait loop. If it were only before the loop, two threads waiting with the same id would both park when a spot frees. The second would overwrite `_where`, and one spot would show the same id twice.
7. Fairness (built, `fair=True`): a waiter takes a ticket and may look for a place only when it is first in line. Same idea as the producer line in [A05](A05-bounded-queue-and-thread-pool.md). The ticket is removed in a `finally`, so a timeout or error never blocks the line.
8. Invariant to say out loud: *every spot is empty or owned by exactly one vehicle, and each vehicle owns exactly `size` touching spots.*

## 8. The thread-safe code

```python
import threading
import time
from collections import deque

CAR, TRUCK = "car", "truck"
SIZE = {CAR: 1, TRUCK: 2}


# One lock guards _spots and _where. Every public method is one atomic step.
# _spots[i] is a vehicle id or None. _where maps vehicle id -> (start, size).
class ParkingLot:
    # strategy: "first" (first fit) or "best" (smallest free run that fits).
    # fair=True: waiting parkers are served in arrival order (no overtaking).
    def __init__(self, n_spots, strategy="first", fair=False):
        if n_spots <= 0 or strategy not in ("first", "best"):
            raise ValueError("bad arguments")
        self._fair = fair
        # Tickets of waiting parkers, oldest first. Guarded by _cond.
        self._line = deque()
        self._next_ticket = 0
        self._spots = [None] * n_spots
        self._where = {}
        self._strategy = strategy
        # A Condition lets park(wait=True) sleep until a spot frees.
        self._cond = threading.Condition(threading.Lock())

    # Free runs as (start, length). Call with the lock held.
    def _free_runs(self):
        runs, i, n = [], 0, len(self._spots)
        while i < n:
            if self._spots[i] is None:
                j = i
                while j < n and self._spots[j] is None:
                    j += 1
                runs.append((i, j - i))
                i = j
            else:
                i += 1
        return runs

    # Pick a start index for `size` spots, or None. Lock held.
    def _find(self, size):
        fits = [r for r in self._free_runs() if r[1] >= size]
        if not fits:
            return None
        if self._strategy == "first":
            return fits[0][0]
        # Best fit: smallest run; ties go to the lowest index.
        return min(fits, key=lambda r: (r[1], r[0]))[0]

    # Returns the start index, or None if it does not fit (or timed out).
    # Raises ValueError for a duplicate id or an unknown kind.
    def park(self, vid, kind, wait=False, timeout=None):
        if kind not in SIZE:
            raise ValueError("unknown vehicle kind")
        size = SIZE[kind]
        deadline = None if timeout is None else time.monotonic() + timeout
        with self._cond:
            ticket = None
            try:
                while True:
                    # Checked inside the loop: another thread may park this id while we wait.
                    if vid in self._where:
                        raise ValueError("vehicle already parked")
                    # Fair mode: only the oldest waiter (or anyone, if nobody waits) may try.
                    my_turn = (not self._fair or not self._line
                               or self._line[0] == ticket)
                    start = self._find(size) if my_turn else None
                    if start is not None:
                        for k in range(start, start + size):
                            self._spots[k] = vid
                        self._where[vid] = (start, size)
                        return start
                    if not wait:
                        return None
                    if self._fair and ticket is None:
                        ticket = self._next_ticket
                        self._next_ticket += 1
                        self._line.append(ticket)
                    if deadline is None:
                        self._cond.wait()
                    else:
                        remaining = deadline - time.monotonic()
                        if remaining <= 0:
                            return None
                        self._cond.wait(remaining)
            finally:
                # Leave the line on success, error or timeout, and let the next one look.
                if ticket is not None:
                    self._line.remove(ticket)
                    self._cond.notify_all()

    # Frees the spots. Returns False if the id is not parked.
    def remove(self, vid):
        with self._cond:
            if vid not in self._where:
                return False
            start, size = self._where.pop(vid)
            for k in range(start, start + size):
                self._spots[k] = None
            # Free space changed: let waiting parkers re-check.
            self._cond.notify_all()
            return True

    def snapshot(self):
        with self._cond:
            return list(self._spots)

    def free_count(self):
        with self._cond:
            return sum(1 for s in self._spots if s is None)


# Check the invariant: every parked vehicle owns exactly its own spots.
def check_invariant(lot):
    spots = lot.snapshot()
    with lot._cond:
        where = dict(lot._where)
    owned = 0
    for vid, (start, size) in where.items():
        for k in range(start, start + size):
            assert spots[k] == vid, (vid, k, spots)
        owned += size
    assert owned == sum(1 for s in spots if s is not None)


if __name__ == "__main__":
    # Single-threaded behaviour.
    lot = ParkingLot(5)
    assert lot.park("c1", CAR) == 0
    assert lot.park("t1", TRUCK) == 1
    assert lot.park("c2", CAR) == 3
    assert lot.park("t2", TRUCK) is None
    assert lot.remove("c1") and not lot.remove("c1")
    assert lot.park("t2", TRUCK) is None, "holes 0 and 4 are not next to each other"
    assert lot.park("c3", CAR) == 0
    check_invariant(lot)

    # First fit vs best fit: [x . . x . x . . . ] -> a car goes where?
    for strategy in ("first", "best"):
        lot = ParkingLot(9, strategy)
        # Takes spots 0,1.
        lot.park("a", TRUCK)
        # Takes spots 2,3.
        lot.park("b", TRUCK)
        # Takes spots 4,5.
        lot.park("c", TRUCK)
        # Takes spots 6,7.
        lot.park("d", TRUCK)
        # Takes spot 8.
        lot.park("e", CAR)
        # A hole of 2 spots at 2..3.
        lot.remove("b")
        # A hole of 1 spot at 8.
        lot.remove("e")
        assert lot.park("x", CAR) == (2 if strategy == "first" else 8)
    # duplicate id and bad kind.
    lot = ParkingLot(3)
    lot.park("a", CAR)
    for bad in (lambda: lot.park("a", CAR), lambda: lot.park("z", "bus")):
        try:
            bad()
            assert False
        except ValueError:
            pass

    # Blocking park: wakes when a vehicle leaves.
    lot = ParkingLot(2)
    lot.park("t", TRUCK)
    got = []
    th = threading.Thread(target=lambda: got.append(lot.park("c", CAR, wait=True, timeout=3)))
    th.start()
    time.sleep(0.2)
    assert not got
    lot.remove("t")
    th.join(3)
    assert got == [0]
    assert lot.park("late", TRUCK, wait=True, timeout=0.1) is None

    # Two threads wait with the SAME id on a full lot: one parks, one gets ValueError.
    lot = ParkingLot(1)
    lot.park("old", CAR)
    results = []

    def same_id():
        try:
            results.append(("ok", lot.park("x", CAR, wait=True, timeout=3)))
        except ValueError:
            results.append(("dup", None))

    ths = [threading.Thread(target=same_id) for _ in range(2)]
    for th in ths:
        th.start()
    time.sleep(0.2)
    lot.remove("old")
    for th in ths:
        th.join(5)
    assert sorted(r[0] for r in results) == ["dup", "ok"], results
    check_invariant(lot)
    assert lot.snapshot() == ["x"]

    # Starvation: a truck waits while cars keep taking single spots.
    # Not fair: the waiting car takes spot 0, so the truck never gets 2 touching spots.
    def starve_run(fair):
        lot = ParkingLot(4, fair=fair)
        for i in range(4):
            lot.park(f"c{i}", CAR)
        out = {}
        truck = threading.Thread(
            target=lambda: out.__setitem__("truck", lot.park("T", TRUCK, wait=True, timeout=1.0)))
        truck.start()
        time.sleep(0.15)
        car = threading.Thread(
            target=lambda: out.__setitem__("car", lot.park("C", CAR, wait=True, timeout=1.0)))
        car.start()
        time.sleep(0.15)
        lot.remove("c0")
        time.sleep(0.15)
        lot.remove("c1")
        truck.join(5)
        car.join(5)
        return out

    unfair = starve_run(False)
    assert unfair["truck"] is None and unfair["car"] == 0, unfair
    fair_out = starve_run(True)
    assert fair_out["truck"] == 0 and fair_out["car"] is None, fair_out
    print("starvation: unfair", unfair, "fair", fair_out)

    # Concurrent stress: 8 threads, random park and remove, checked at the end
    # and at the sampled moments in between.
    import random

    for strategy in ("first", "best"):
        lot = ParkingLot(40, strategy)
        stop_errors = []

        def worker(seed):
            try:
                run_worker(seed)
            except BaseException as e:
                stop_errors.append(e)

        def run_worker(seed):
            rnd = random.Random(seed)
            mine = []
            for n in range(400):
                if mine and rnd.random() < 0.5:
                    assert lot.remove(mine.pop())
                else:
                    vid = f"{seed}-{n}"
                    kind = TRUCK if rnd.random() < 0.4 else CAR
                    if lot.park(vid, kind) is not None:
                        mine.append(vid)
                if n % 50 == 0:
                    try:
                        check_invariant(lot)
                    except AssertionError as e:
                        stop_errors.append(e)
            for vid in mine:
                assert lot.remove(vid)

        ts = [threading.Thread(target=worker, args=(s,)) for s in range(8)]
        for t in ts:
            t.start()
        for t in ts:
            t.join(30)
        assert not any(t.is_alive() for t in ts), "a worker is stuck"
        assert not stop_errors, stop_errors
        assert lot.free_count() == 40, lot.snapshot()
        check_invariant(lot)
    print("A06 all tests passed")
```

## 9. What each lock guards, and why no deadlock or starvation

| Lock | Guards |
|---|---|
| `ParkingLot._cond` (a Lock inside a Condition) | `_spots`, `_where`, `_strategy` reads |

**No deadlock.** There is one lock, and no method calls another public method while holding it. `_find` and `_free_runs` are private helpers that assume the lock is held. A private helper that tried to lock again would deadlock a plain Lock. That is why they never lock. (If you want re-entry, use `RLock`, but it is not needed here.)

**Starvation.** With `wait=True` and the default `fair=False`, a truck can wait forever: waiting cars take the single spots as they free, so two touching spots never appear. The test shows it: 4 cars park, a truck waits, a car waits behind it, two cars leave. Unfair: the car gets spot 0 and the truck gets `None` (it timed out). Fair: the truck gets spot 0 and the car waits. The price of `fair=True`: a car can wait even when a spot is free, because the truck is first in line. With fail-fast `park` nobody waits, so there is no starvation.

## 10. Dry run

N=5, first fit.

| Call | Spots after (`.` free) | Result |
|---|---|---|
| park c1 car | `c1 . . . .` | 0 |
| park t1 truck | `c1 t1 t1 . .` | 1 |
| park c2 car | `c1 t1 t1 c2 .` | 3 |
| park t2 truck | same | `None`, only spot 4 is free |
| remove c1 | `. t1 t1 c2 .` | True |
| park t2 truck | same | `None`: free spots are 0 and 4, they do not touch |
| park c3 car | `c3 t1 t1 c2 .` | 0 |

The `t2` line is the fragmentation case. Two free spots in total, no room for a truck.

## 11. Tests (real output)

The script checks: the dry run above; two threads waiting with the same id (one parks, one gets `ValueError`); the starvation test above, unfair and fair; first fit vs best fit give different spots (2 vs 8); duplicate id and unknown kind raise `ValueError`; a blocking `park` wakes when a truck leaves; a blocking `park` times out and returns `None`; and a stress test with 8 threads x 400 random park or remove calls, for both strategies. Errors inside worker threads are collected and checked, and the test also asserts that no worker is still alive after `join`. The stress test checks the invariant (each vehicle owns exactly its own spots) every 50 operations, and at the end checks all spots are free.

Test run:

```text
starvation: unfair {'car': 0, 'truck': None} fair {'truck': 0, 'car': None}
A06 all tests passed
```

## 12. Complexity

| Operation | Compute | Waiting |
|---|---|---|
| `park` | O(N) scan for runs | one lock wait; with `wait=True` it waits for a `remove` |
| `remove` | O(size) = O(1) | one lock wait |
| Space | O(N) array + O(V) dict for V vehicles | |

Keep apart: the O(N) scan runs while holding the lock. With a big N, long scans block other threads. That is why the faster structure below matters.

## 13. How to present in a 45-minute round

| Minutes | What you do |
|---|---|
| 0-5 | Clarify: full lot behaviour, id rules, adjacent spots. |
| 5-10 | API and the invariant. |
| 10-20 | Single-threaded: array scan for a run, `_where` dict. Dry run on N=5 with fragmentation. |
| 20-30 | Add one lock. Say what it guards. Show the check-then-act race. |
| 30-37 | Best fit. Blocking variant with Condition. |
| 37-43 | Tests: sequence, fragmentation, stress with invariant check. |
| 43-45 | Follow-ups: faster search, fairness, per-region locks. |

## 14. Follow-ups with spoken answers

**Faster than O(N)?** "Keep free runs in a balanced tree or two heaps keyed by length, plus a map from start and end index to run, so I can merge neighbours when a vehicle leaves. Park and remove become O(log N). The lock still guards all of it."

**Memory limits.** "The array is N entries. For millions of spots use a bitmap, one bit per spot, and find runs with bit tricks. Owner ids go in the dict only for parked vehicles."

**Fragmentation.** "Best fit keeps big runs for trucks. It does not remove fragmentation. Defragmenting means moving cars, which real lots cannot do. I would report 'no space' and give the free count."

**Fairness.** "Waiters join a FIFO line. Only the head tries. That stops a truck from waiting forever. I built it as `fair=True` and tested it. The cost is that a car behind a truck can wait even if a spot is free."

**Exceptions.** "Validate the kind before taking the lock. If something raises inside the `with`, the lock is released, and I only mark spots after I know the run exists, so a failure cannot leave half a truck."

**Timeouts.** "`park(wait=True, timeout=t)` computes a deadline with `time.monotonic()` and waits for the remaining time each loop."

**Scale with many threads.** "One lock is the limit. Split the lot into zones, each with its own lock. A truck must not cross a zone border, or lock two zones in index order. Lock ordering stops deadlock."

**Shutdown.** "Add a `close()` that sets a flag and wakes waiters. Waiting parkers then return `None`. Join the threads."

**Ownership.** "`remove` only frees spots that `_where` says belong to that id. A made-up id returns False."

## 15. Common mistakes

- Checking free spots outside the lock, then marking inside it.
- Counting free spots instead of finding touching ones.
- Marking the first spot of a truck and failing on the second, leaving half a truck.
- Letting `remove` free by index instead of by owner.
- Locking again inside a helper (deadlock on a plain Lock).
- `if` instead of `while` around `wait`.
- Saying the GIL protects the check-then-act.
- Checking for a duplicate id only before the wait loop.

## 16. Say it like this

"I ask what happens when the lot is full. I choose to return None, and I can add a wait with a timeout.

A car needs one spot. A truck needs two touching spots. So I search for a free run, not a count.

First I write it for one thread. I scan the array for free runs. First fit takes the first run that fits. Best fit takes the smallest run that fits, so big gaps stay for trucks.

Now threads. The danger is check then act. Two threads can find the same run. So one lock guards the array and the owner map. Every method takes it for its whole body.

There is one lock, so no deadlock. If I wait for space, I use a Condition and a while loop. Remove wakes the waiters.

I test the fragmentation case: two free spots that do not touch, and a truck is refused. Then a stress test with eight threads, and I check that each vehicle owns exactly its own spots."

## 17. Sources and notes

- Pack: tier list, bank A6, D1 note. Handoff: Q9 follow-up list (used as a topic lead only).
- Run on Python 3.12.9. The ASCII example under "Better" is a sketch for reading, not program output.
