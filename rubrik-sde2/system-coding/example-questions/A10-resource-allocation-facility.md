# A10: Resource allocation: one facility, 3 people, one group at a time

Family: exclusion and reader-writer. Language: Python 3.12. The pack lists this as A10: "Resource allocation: single facility, max 3 people, one group at a time, queue; explain allocation policies, implement FIFO." (section 4).

Related files: [A09](A09-shared-playground-one-team.md) (same shape, one-person requests), [A04](A04-reader-writer-lock.md) (fair FIFO lock), [A15 ticket booking](A15-ticket-booking.md). Lessons: [03-locks](../lessons/2-concurrency/03-locks.md), [05-condition-variables](../lessons/2-concurrency/05-condition-variables.md), [04-cpu-scheduling-basics](../lessons/1-virtualization/04-cpu-scheduling-basics.md) (FIFO, SJF and starvation are the same ideas).

## 1. The prompt

> One facility (for example a lab room) can hold at most 3 people. Only people from one group may be inside at a time. Requests arrive over time and wait in a queue. Explain the allocation policies you could use. Then implement FIFO.

The words are short and the meaning is open. I read it like this (and I would say this out loud and ask): a *request* is "group G needs n people to enter". It enters as a whole, or waits. Several requests of the same group may share the room if the total is at most 3. [GUESS] The pack gives only the one line above, so this reading is mine.

## 2. What the interviewer tests

| They watch for | Why |
|---|---|
| Can you list policies and the trade-off of each? | The "explain" half of the prompt. |
| Do you know what starves under each policy? | Depth. |
| Strict FIFO with a condition variable | The "implement" half. |
| Head-of-line blocking: you name it and explain the price | Shows you see the cost of FIFO. |
| Tests for order, capacity and group rule | Proof. |

## 3. Clarifying questions to ask (with default answers)

| Question | Default |
|---|---|
| Which classes may I use? | `Thread`, `Lock`, `Condition` only. |
| Does a request ask for 1 person or n? | n, from 1 to 3. More than 3 raises `ValueError`. |
| Can two requests of the same group be inside together? | Yes, if the total is at most 3. |
| What is "FIFO" exactly? | Strict: the oldest waiting request goes first, nobody skips it. |
| Is a group split across requests? | No. A request enters whole. |
| Do requests have a time limit? | No. They release by themselves. |
| Cancel or timeout? | Follow-up. |

## 4. Assumptions

- One facility, one lock, one queue.
- A caller always releases exactly what it was given (I use `with`).
- The GIL does not make multi-step updates atomic.

## 5. The API

```python
f = Facility(capacity=3)
f.allocate(group, people)      # blocks in FIFO order
f.release(group, people)       # raises RuntimeError if it does not match
with f.visit(group, people): ...
```

## 6. The single-threaded version

**Brute force.** One lock around the whole visit. One person (or one group) at a time. Simple, but it ignores "up to 3 people".

**Better.** First do the thinking with a simulator, with no threads. Time moves in whole ticks. At each tick we free people whose time is over, add new arrivals to the queue, and start requests by policy. Two policies are in the code:

- `fifo`: only the head of the queue may start.
- `backfill`: any waiting request that fits may start, in queue order.

### The allocation policies, explained

| Policy | Idea | Good | Bad (who starves) |
|---|---|---|---|
| **FIFO (strict)** | Oldest request first. Nobody skips. | Fair, simple, predictable. | Head-of-line blocking: a big request at the head blocks small ones that would fit. Room stays unused. |
| **FIFO with backfill** | Oldest first, but a later request that fits may start. | Better use of the room. | The head request can starve if small requests keep filling the room. |
| **Same-group batching** | While group G is inside, let more G requests in. | Fewer switches between groups. | Other groups starve. |
| **Shortest request first** | Smallest duration or size first. | Lowest average wait. | Big or long requests starve. Needs a known duration. |
| **Priority** | Higher priority first. | Important work goes first. | Low priority starves. Fix: aging (priority rises with waiting time). |
| **Round-robin over groups** | Give each group a turn in rotation. | Fair between groups. | More code; idle time between turns. |

These are the same ideas as CPU scheduling (FIFO, shortest job first, priority). See the scheduling lesson linked above.

The simulator runs four of them: `fifo`, `backfill`, `shortest` and `priority` (with optional aging). Batching and round-robin over groups are explained only, not simulated.

Shortest first: `busy` (3 people, 2 ticks) runs. `big` (5 ticks) arrives at 1. `tiny` (1 tick) arrives at 2. FIFO starts big at 2 and tiny at 7. Shortest starts tiny at 2 and big at 3. The short one jumps ahead.

Priority and aging: eight high-priority A requests arrive two ticks apart, and one low-priority B request arrives at 1. Without aging, low starts at 16, after all of them. With aging of 1 point per tick waited, it starts at 6. That is why priority needs aging.

Example from the simulator. Group A has a person inside until tick 5. Group B asks at tick 1 for 2 ticks. Group A sends two more people at ticks 2 and 3.

| Request | FIFO starts | Backfill starts |
|---|---|---|
| r1 (A, arrives 0) | 0 | 0 |
| r2 (B, arrives 1) | 5 | **8** |
| r3 (A, arrives 2) | 7 | 2 |
| r4 (A, arrives 3) | 7 | 3 |

Backfill uses the room more, but B waits 3 ticks longer than under FIFO (starts at 8, not 5). With a stream of A requests, B would wait forever. That is why FIFO is the safe choice to implement first.

```python
CAPACITY = 3


# Single-threaded: a tiny time simulator to compare policies.
def simulate(requests, policy, capacity=CAPACITY, prio=None, aging=0):
    """requests: list of (id, arrive, group, people, duration). Returns {id: start_time}.
    policy "fifo": only the head of the queue may start (strict order).
    policy "backfill": any waiting request that fits may start (can starve others).
    policy "shortest": among waiting requests that fit, the shortest duration starts.
    policy "priority": only the request with the best priority may start.
        prio: {id: number}, bigger is better (default 0).
        aging: every `aging` ticks of waiting adds 1 to a request's priority (0 = off).
    """
    prio = prio or {}
    pending = sorted(requests, key=lambda r: (r[1], r[0]))
    queue, running, start = [], [], {}
    t = 0
    while pending or queue or running:
        # Free people whose time is over.
        running = [r for r in running if r[1] > t]
        # Move arrivals into the queue.
        while pending and pending[0][1] <= t:
            queue.append(pending.pop(0))

        def fits(req):
            used = sum(r[2] for r in running)
            groups = {r[3] for r in running}
            if not running:
                return req[3] <= capacity
            return groups == {req[2]} and used + req[3] <= capacity

        # Effective priority: base priority plus one point per `aging` ticks waited.
        def score(req):
            return prio.get(req[0], 0) + ((t - req[1]) // aging if aging else 0)

        def candidates():
            if policy == "fifo":
                return queue[:1]
            if policy == "backfill":
                return list(queue)
            if policy == "shortest":
                return sorted(queue, key=lambda r: r[4])
            if policy == "priority":
                # Best score first; the older request wins a tie.
                return [max(queue, key=lambda r: (score(r), -r[1]))]
            raise ValueError(policy)

        started = True
        while started and queue:
            started = False
            for req in candidates():
                if fits(req):
                    queue.remove(req)
                    # running item: (id, end, people, group)
                    running.append((req[0], t + req[4], req[3], req[2]))
                    start[req[0]] = t
                    started = True
                    break
        t += 1
    return start


if __name__ == "__main__":
    reqs = [("r1", 0, "A", 1, 5), ("r2", 1, "B", 1, 2),
            ("r3", 2, "A", 1, 5), ("r4", 3, "A", 1, 5)]
    fifo = simulate(reqs, "fifo")
    back = simulate(reqs, "backfill")
    assert fifo == {"r1": 0, "r2": 5, "r3": 7, "r4": 7}, fifo
    assert back == {"r1": 0, "r3": 2, "r4": 3, "r2": 8}, back
    # Capacity: 3 people of group A at once, the 4th waits for the first to leave.
    cap = simulate([("a", 0, "A", 1, 4), ("b", 0, "A", 1, 4), ("c", 0, "A", 1, 4),
                    ("d", 0, "A", 1, 4)], "fifo")
    assert cap == {"a": 0, "b": 0, "c": 0, "d": 4}, cap
    # Shortest first: a late short request jumps ahead of an older long one.
    lreqs = [("busy", 0, "A", 3, 2), ("big", 1, "A", 3, 5), ("tiny", 2, "A", 3, 1)]
    assert simulate(lreqs, "fifo") == {"busy": 0, "big": 2, "tiny": 7}
    sh = simulate(lreqs, "shortest")
    assert sh == {"busy": 0, "tiny": 2, "big": 3}, sh
    # Priority: a low-priority group-B request vs a stream of high-priority A requests.
    stream = [("a%d" % i, i, "A", 3, 2) for i in range(0, 16, 2)]
    reqs_p = stream + [("low", 1, "B", 1, 1)]
    prio = {r[0]: 5 for r in stream}
    no_aging = simulate(reqs_p, "priority", prio=prio)
    with_aging = simulate(reqs_p, "priority", prio=prio, aging=1)
    # Without aging, low waits until every A request is done.
    assert no_aging["low"] > max(no_aging["a%d" % i] for i in range(0, 16, 2)), no_aging
    # With aging, its score grows, so it starts before the last A request.
    assert with_aging["low"] < max(with_aging["a%d" % i] for i in range(0, 16, 2)), with_aging
    print("priority, no aging  : low starts at", no_aging["low"],
          "after every A request (last A at", max(no_aging["a%d" % i] for i in range(0, 16, 2)), ")")
    print("priority, aging=1   : low starts at", with_aging["low"],
          "(last A at", max(with_aging["a%d" % i] for i in range(0, 16, 2)), ")")
    print("shortest first      :", sh, "(tiny jumps ahead of big)")
    print("start times fifo    :", fifo)
    print("start times backfill:", back, "(B waits longer)")
    print("capacity check      :", cap)
```

Test run:

```text
priority, no aging  : low starts at 16 after every A request (last A at 14 )
priority, aging=1   : low starts at 6 (last A at 15 )
shortest first      : {'busy': 0, 'tiny': 2, 'big': 3} (tiny jumps ahead of big)
start times fifo    : {'r1': 0, 'r2': 5, 'r3': 7, 'r4': 7}
start times backfill: {'r1': 0, 'r3': 2, 'r4': 3, 'r2': 8} (B waits longer)
capacity check      : {'a': 0, 'b': 0, 'c': 0, 'd': 4}
```

## 7. The thought process to make it thread-safe

1. State: `group`, `used`, and a queue of tickets. One Condition guards all three.
2. `allocate`: make a ticket, append it, `while not can_go: wait()`, update state, remove the ticket, `notify_all`.
3. `can_go` for strict FIFO: I am at the head of the queue, **and** (the room is empty, or my group is inside and `used + people <= 3`).
4. `release`: check it matches what is inside, subtract, clear the group at zero, `notify_all`.
5. After a grant, the next request becomes the head, so I `notify_all` at the end of `allocate` too. Without that, a second request of the same group would sleep even though it fits.
6. A ticket is a small object (not a tuple): `deque.remove` uses `==`, and two equal tuples would remove the wrong one. See [A09](A09-shared-playground-one-team.md) section 15 for the real hang this caused.

## 8. The thread-safe code

```python
import threading
import time
from collections import deque

CAPACITY = 3


# ---------- Single-threaded: a tiny time simulator to compare policies ----------
def simulate(requests, policy, capacity=CAPACITY):
    """requests: list of (id, arrive, group, people, duration). Returns {id: start_time}.
    policy "fifo": only the head of the queue may start (strict order).
    policy "backfill": any waiting request that fits may start (can starve others).
    """
    pending = sorted(requests, key=lambda r: (r[1], r[0]))
    queue, running, start = [], [], {}
    t = 0
    while pending or queue or running:
        # Free people whose time is over.
        running = [r for r in running if r[1] > t]
        # Move arrivals into the queue.
        while pending and pending[0][1] <= t:
            queue.append(pending.pop(0))

        def fits(req):
            used = sum(r[2] for r in running)
            groups = {r[3] for r in running}
            if not running:
                return req[3] <= capacity
            return groups == {req[2]} and used + req[3] <= capacity

        started = True
        while started and queue:
            started = False
            for req in (queue[:1] if policy == "fifo" else list(queue)):
                if fits(req):
                    queue.remove(req)
                    # running item: (id, end, people, group)
                    running.append((req[0], t + req[4], req[3], req[2]))
                    start[req[0]] = t
                    started = True
                    break
        t += 1
    return start


# ---------- Thread-safe, strict FIFO ----------
class _Ticket:
    # Unique object per waiting request (never "equal" to another one).
    def __init__(self, group, people):
        self.group, self.people = group, people


class Facility:
    """One group at a time, at most `capacity` people, strict FIFO.

    One Condition lock guards: _group, _used, _queue.
    """

    def __init__(self, capacity=CAPACITY):
        self._cond = threading.Condition(threading.Lock())
        self._capacity = capacity
        # Group inside now (None when empty) and how many people are inside.
        self._group = None
        self._used = 0
        # Waiting requests, oldest first.
        self._queue = deque()
        # Allocations that are inside now, as (group, people). release must match one.
        self._held = []

    # Only the head of the queue may go, and only if it fits.
    def _can_go(self, t):
        if self._queue[0] is not t:
            return False
        if self._used == 0:
            return True
        return self._group == t.group and self._used + t.people <= self._capacity

    def allocate(self, group, people):
        if not 1 <= people <= self._capacity:
            raise ValueError("people must be 1..%d" % self._capacity)
        with self._cond:
            t = _Ticket(group, people)
            self._queue.append(t)
            try:
                while not self._can_go(t):
                    self._cond.wait()
                self._group = group
                self._used += people
                self._held.append((group, people))
            finally:
                self._queue.remove(t)
                # A new head may fit now.
                self._cond.notify_all()

    def release(self, group, people):
        with self._cond:
            # Release must match one allocation exactly (not part of it).
            if (group, people) not in self._held:
                raise RuntimeError("release does not match an allocation")
            self._held.remove((group, people))
            self._used -= people
            if self._used == 0:
                self._group = None
            self._cond.notify_all()

    def visit(self, group, people):
        return _Visit(self, group, people)

    def snapshot(self):
        with self._cond:
            return (self._group, self._used, len(self._queue))


class _Visit:
    def __init__(self, f, group, people):
        self._f, self._g, self._n = f, group, people

    def __enter__(self):
        self._f.allocate(self._g, self._n)
        return self

    def __exit__(self, *a):
        self._f.release(self._g, self._n)
        return False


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


def test_policies():
    reqs = [("r1", 0, "A", 1, 5), ("r2", 1, "B", 1, 2),
            ("r3", 2, "A", 1, 5), ("r4", 3, "A", 1, 5)]
    fifo = simulate(reqs, "fifo")
    back = simulate(reqs, "backfill")
    assert fifo == {"r1": 0, "r2": 5, "r3": 7, "r4": 7}, fifo
    assert back == {"r1": 0, "r3": 2, "r4": 3, "r2": 8}, back
    print("start times fifo    :", fifo)
    print("start times backfill:", back, "(B waits longer)")


def test_fifo_order_and_head_blocking():
    f = Facility()
    f.allocate("A", 1)                                 # A has 1 inside
    log = []

    def req(name, group, n, hold=0.0):
        def go():
            with f.visit(group, n):
                log.append(name)
                time.sleep(hold)
        return go
    ts = []
    # Queue: A needs 3 (does not fit while 1 is inside), then A needs 1 (would fit).
    for name, g, n in (("A3", "A", 3), ("A1", "A", 1), ("B1", "B", 1)):
        c = f.snapshot()[2]
        ts.append(run(req(name, g, n)))
        wait_until(lambda: f.snapshot()[2] == c + 1)
    time.sleep(0.05)
    # A1 would fit, but strict FIFO keeps it behind A3.
    assert log == [], log
    f.release("A", 1)
    for t in ts:
        t.join(5)
        assert not t.is_alive()
    assert log == ["A3", "A1", "B1"], log
    assert f.snapshot() == (None, 0, 0)
    print("fifo grant order:", log)


def test_errors():
    f = Facility()
    for args in ((("A", 0)), (("A", 4))):
        try:
            f.allocate(*args)
            raise AssertionError("expected ValueError")
        except ValueError:
            pass
    try:
        f.release("A", 1)
        raise AssertionError("expected RuntimeError")
    except RuntimeError:
        pass
    f.allocate("A", 2)
    try:
        f.release("B", 2)
        raise AssertionError("expected RuntimeError")
    except RuntimeError:
        pass
    # Releasing 1 of an allocation of 2 is refused.
    try:
        f.release("A", 1)
        raise AssertionError("expected RuntimeError")
    except RuntimeError:
        pass
    f.release("A", 2)
    assert f.snapshot() == (None, 0, 0)


def test_stress():
    f = Facility()
    chk = threading.Lock()
    st = {"people": 0, "groups": {}, "max": 0, "bad": 0}

    def worker(group, n, rounds):
        for _ in range(rounds):
            with f.visit(group, n):
                with chk:
                    st["people"] += n
                    st["groups"][group] = st["groups"].get(group, 0) + 1
                    st["max"] = max(st["max"], st["people"])
                    if st["people"] > CAPACITY or len(st["groups"]) > 1:
                        st["bad"] += 1
                time.sleep(0.0005)
                with chk:
                    st["people"] -= n
                    st["groups"][group] -= 1
                    if st["groups"][group] == 0:
                        del st["groups"][group]
    ts = [run(lambda i=i: worker("G%d" % (i % 3), 1 + i % 2, 15)) for i in range(18)]
    for t in ts:
        t.join(60)
    assert all(not t.is_alive() for t in ts), "deadlock"
    assert st["bad"] == 0, st
    assert f.snapshot() == (None, 0, 0)
    print("stress ok: 18 threads, 3 groups, max people inside=%d, bad=%d" % (st["max"], st["bad"]))


if __name__ == "__main__":
    test_policies()
    test_errors()
    test_fifo_order_and_head_blocking()
    test_stress()
    print("all asserts passed")
```

## 9. What each lock guards, and why no deadlock or starvation

| Thing | Guarded by | Why |
|---|---|---|
| `_group`, `_used`, `_queue` | `_cond` | One decision uses all three. |

**No deadlock.** One lock, no nesting. A waiting request waits only for people inside, and they release in `finally`.

**No starvation.** Only the head can go. Each release moves the queue forward, so every request becomes the head after a finite number of grants, as long as people inside eventually leave. Under strict FIFO nobody skips.

**The cost: head-of-line blocking.** In `test_fifo_order_and_head_blocking`, one person of A is inside. The head wants 3 people (does not fit). The next request wants 1 person of A (would fit). Strict FIFO keeps it waiting. The test asserts this. The log shows the grant order A3, A1, B1.

## 10. Dry run

Capacity 3. Test: A holds 1 person. Queue (oldest first): A3 (3 people), A1 (1 person), B1 (1 person).

| Step | Event | Inside | Queue |
|---|---|---|---|
| 1 | Main allocates 1 for A | A: 1 | [] |
| 2 | A3 arrives: head, but 1+3 > 3 | A: 1 | [A3] |
| 3 | A1 arrives: fits, but not head | A: 1 | [A3, A1] |
| 4 | B1 arrives: other group, not head | A: 1 | [A3, A1, B1] |
| 5 | Main releases 1 | empty | [A3, A1, B1] |
| 6 | A3 is head, room empty: enters | A: 3 | [A1, B1] |
| 7 | A3 leaves | empty | [A1, B1] |
| 8 | A1 enters, then leaves | empty | [B1] |
| 9 | B1 enters, then leaves | empty | [] |

## 11. Tests

- **Policies (simulator):** FIFO and backfill start times match the table. Shortest and priority (with and without aging) are asserted too. A fourth request waits for a free place.
- **Errors:** 0 or 4 people raise `ValueError`. Release of something not inside raises `RuntimeError`. Release with the wrong group raises. Releasing 1 of an allocation of 2 raises (release must match an allocation).
- **FIFO order and head blocking:** the dry run above, using real threads. I start the next thread only after polling that the previous ticket is in the queue.
- **Stress with N threads:** 18 threads, 3 groups, requests of 1 or 2 people, 15 rounds each. A checker (its own lock) counts people inside and groups inside and flags more than 3 people or more than 1 group. At the end the facility is empty and all threads joined.

Break tests: (1) I made the simulator ignore aging. The asserts failed: low started at 16, the same as with no aging. (2) I made `release` accept part of an allocation. `test_errors` failed with "expected RuntimeError".

Test run (real output, Python 3.12.9, 60 second limit, 10 of 10 runs passed):

```text
start times fifo    : {'r1': 0, 'r2': 5, 'r3': 7, 'r4': 7}
start times backfill: {'r1': 0, 'r3': 2, 'r4': 3, 'r2': 8} (B waits longer)
fifo grant order: ['A3', 'A1', 'B1']
stress ok: 18 threads, 3 groups, max people inside=2, bad=0
all asserts passed
```

The "max people inside" number changes run to run. Under strict FIFO with three groups mixed, groups alternate often, so the room rarely fills.

## 12. Time and space complexity

| Part | Compute | Waiting |
|---|---|---|
| `allocate` check | O(1) (head test) | Waits for earlier requests and for room. |
| `release` | O(1) plus `notify_all` waking w threads | none |
| Simulator | O(T x q) for T ticks and q queued requests | not applicable |
| Space | O(w) tickets | |

`shortcut:` `notify_all` wakes every waiter although only the head can go. For many waiters, give each ticket its own Condition on the shared lock and wake only the new head.

## 13. How to present it in a 45-minute round

| Minute | What to do |
|---|---|
| 0-6 | Read the prompt. Say your reading (request = group + people). Ask the clarifying questions and which classes are allowed. |
| 6-14 | Explain the policies in a table: FIFO, backfill, batching, shortest, priority. Say what starves in each. Pick FIFO and say why. |
| 14-20 | Single-threaded logic: `fits(request)`. |
| 20-32 | Write `Facility` with Condition, ticket, head test. |
| 32-36 | Dry run with the head-blocking example. |
| 36-43 | Tests: order, errors, stress. Run. |
| 43-45 | Complexity, follow-ups (backfill with aging). |

## 14. Follow-ups, with spoken answers

**Q: FIFO wastes space. Can you do better?**
"Backfill lets a later request that fits start. It uses the room better, but the head can starve. I fix that with a limit: a request may be skipped at most K times, or I reserve the room for the head after it has waited too long."

**Q: How do you stop starvation with priorities?**
"Aging. The longer a request waits, the higher its priority grows."

**Q: How do you scale?**
"One lock per facility. With many facilities, each has its own lock and queue, so they do not block each other."

**Q: Memory limits?**
"A ticket per waiting request. I put a cap on the queue length and reject new requests when it is full."

**Q: Exceptions?**
"`with f.visit(...)` calls `release` in `finally`. If a thread fails while waiting, `finally` removes its ticket and calls `notify_all`, so it does not block the head."

**Q: Timeouts or cancel?**
"I add a deadline using `time.monotonic()` and `wait(remaining)`. On timeout I remove the ticket and `notify_all`. If the ticket was the head, the next one becomes the head."

**Q: Shutdown?**
"A `closed` flag. `allocate` raises when closed and `close()` calls `notify_all`. People inside release as normal. Then I join the threads."

**Q: Fairness between groups, not requests?**
"Use a turn for each group: when the room empties, serve the group whose oldest request has waited longest. I also bound batching: the same group may be served at most N requests in a row while another group waits. After N, the oldest waiting request of another group goes next. N is a hard number, so no group starves. I do not simulate this one; I explain it."

## 15. Common mistakes

| Mistake | What goes wrong |
|---|---|
| Letting any fitting request in and calling it FIFO | That is backfill. The head can starve. |
| Forgetting `notify_all` after a grant | The next head sleeps although it fits. |
| Tuples or lists as tickets | `deque.remove` can remove the wrong waiter (hang). |
| No check for `people > capacity` | That request waits forever. |
| Release without checking the group | Counts go wrong silently. |
| Letting `release` take part of an allocation | Releasing 1 of 2 passes silently and the counts drift. My code keeps a list of held `(group, people)` pairs and refuses anything that does not match. A handle returned by `allocate` would be the next step. |
| Holding the lock during the visit | One person at a time. |

## 16. "Say it like this"

"I read the prompt like this: a request is a group that wants some number of people inside. At most three people are inside, and only one group.

I ask which classes I may use. I will use a Lock and a Condition.

For policies: strict FIFO is fair but a big request at the front blocks small ones that would fit. Backfill uses the room better but the front request can starve. Shortest-first has the lowest average wait but long requests starve. Priority needs aging. Batching one group at a time switches less but starves other groups. I will implement strict FIFO because nobody starves.

The state is the group inside, the number of people inside, and a queue of tickets. A request may go only if it is at the head of the queue and it fits: the room is empty, or its group is inside and the total stays at three or less. I wait in a while loop. After a grant and after a release I call notify_all, because the next head may fit now.

One lock guards all the state, and I never take a second lock, so there is no deadlock. I will test the order, the capacity and the group rule with eighteen threads."

---

Sources used: the pack (section 4 row A10); OSTEP chapter 31 section 31.5 and chapter 30 (threads-sema.pdf, threads-cv.pdf) for the starvation and `while` loop points. The policy table is my own summary of standard scheduling ideas (I did not open the OSTEP scheduling chapters for this file; the pack and the scheduling lesson in this folder cover them).
