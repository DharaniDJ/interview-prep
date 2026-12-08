# A16. Two queues in one fixed-size array (with the circular buffer follow-up, D3)

Source: System Coding bank item A16, and LLD bank item D3 ("two queues in one fixed array; circular buffer with overwrite-on-full") in the SDE2 research pack. T10 (design circular queue) links here: [T10](../../algorithm-coding/example-questions/T10-design-circular-queue.md). Related: [A05](A05-bounded-queue-and-thread-pool.md), [index](00-index.md).

## 1. The prompt

"You have one array of size N. Build two FIFO queues in it. When an item leaves a queue, its space must be reusable by either queue. Then make it thread-safe."

## 2. What the interviewer tests

- You see that "two halves" wastes space.
- You build a **free list** inside the array.
- Blocking `enqueue`/`dequeue` with `Condition`, timeouts, shutdown.
- You wake the right waiters. A freed slot helps producers. A new item helps consumers of that queue.

## 3. Clarifying questions (with default answers)

| Question | Default |
|---|---|
| Full: block, fail, or overwrite? | Block with optional timeout (and `False` on timeout). Overwrite is the follow-up. |
| Empty dequeue: block or error? | Block with optional timeout; timeout raises `TimeoutError`. |
| Is one queue allowed to use all N slots? | Yes. That is the point. |
| Item type? | Any object. |
| Can I use `queue.Queue`? | No. Ask the interviewer which classes are allowed. |

## 4. Assumptions

Capacity N fixed at creation. Two queues, ids 0 and 1. No resizing.

## 5. API

```
TwoQueues(cap)
enqueue(q, x, timeout=None) -> bool
dequeue(q, timeout=None) -> item
close(), counts() -> (size0, size1, free)
RingBuffer(cap): put(x), get(), try_put(x), try_get(), close()      # D3 base ring
RingOverwrite(cap): push(x), pop_oldest(), snapshot()                # D3 overwrite ring
```

## 6. Single-threaded version

**Brute force:** cut the array in two halves, a circular queue in each (`HalvesQueues`). Easy. Bad: queue 0 can be full while queue 1 has room.

**Better:** every slot has a `nxt` index. Free slots form a linked list (`free` = first free slot). Each queue is a linked list (`head`, `tail`). Enqueue takes a slot from the free list and links it at the tail. Dequeue unlinks the head and puts the slot back on the free list. All O(1). No shifting.

```
index: 0   1   2   3   4
data : A   .   B   C   .
nxt  : 2   4   3  -1  -1      queue0: 0->2->3   queue1: (empty)   free: 1->4
```

Real-life picture: a parking lot with two lines of cars waiting. Any free space can hold the next car of either line. A list of free spaces is kept at the gate.

## 7. Thought process to make it thread-safe

1. Shared state: `free`, `nxt`, `data`, `head`, `tail`, `size`. Each operation changes several of them. The GIL does not make that atomic. So one lock guards all of it.
2. Waiting: use `Condition` objects on **that same lock**. Three conditions: `space` (a slot was freed), `nonempty[0]`, `nonempty[1]`.
3. Why not one condition? A freed slot should wake a producer, not a consumer. Separate conditions avoid pointless wake-ups.
4. Wait in a `while` loop: when you wake, someone else may have taken the slot.
5. Shutdown: `close()` sets a flag and `notify_all` on all three, so blocked threads leave.

## 8. Code (thread-safe Python)

```python
import threading
import time


class HalvesQueues:
    # Brute force: split the array in two halves, one circular queue per half.
    # Simple, but queue 0 can be full while queue 1 is empty. Wasted space.
    def __init__(self, cap):
        self.half = cap // 2
        self.data = [None] * cap
        self.head = [0, 0]
        self.size = [0, 0]

    def enqueue(self, q, x):
        if self.size[q] == self.half:
            return False
        i = q * self.half + (self.head[q] + self.size[q]) % self.half
        self.data[i] = x
        self.size[q] += 1
        return True


class TwoQueues:
    # One array. Each slot has a `nxt` link. Free slots form a linked free list.
    # Each queue is a linked list head -> tail. Any queue can take any free slot.
    def __init__(self, cap):
        if cap < 1:
            raise ValueError("capacity must be at least 1")
        self.data = [None] * cap
        self.free_count = cap
        self.nxt = list(range(1, cap)) + [-1]
        self.free = 0 if cap else -1
        self.head = [-1, -1]
        self.tail = [-1, -1]
        self.size = [0, 0]
        self.closed = False
        # One Lock guards ALL fields above (data, nxt, free, head, tail, size, closed).
        # Three Conditions share it: space (a slot was freed), nonempty[0], nonempty[1].
        self.lock = threading.Lock()
        self.space = threading.Condition(self.lock)
        self.nonempty = [threading.Condition(self.lock), threading.Condition(self.lock)]

    # ---- single-threaded core (caller must hold the lock) ----
    def _push(self, q, x):
        s = self.free
        self.free = self.nxt[s]
        self.free_count -= 1
        self.data[s], self.nxt[s] = x, -1
        if self.tail[q] == -1:
            self.head[q] = s
        else:
            self.nxt[self.tail[q]] = s
        self.tail[q] = s
        self.size[q] += 1

    def _pop(self, q):
        s = self.head[q]
        x = self.data[s]
        self.head[q] = self.nxt[s]
        if self.head[q] == -1:
            self.tail[q] = -1
        # Return the slot to the free list (front).
        self.data[s], self.nxt[s] = None, self.free
        self.free = s
        self.free_count += 1
        self.size[q] -= 1
        return x

    # ---- thread-safe API ----
    def enqueue(self, q, x, timeout=None):
        if q not in (0, 1):
            raise ValueError("queue id must be 0 or 1")
        end = None if timeout is None else time.monotonic() + timeout
        with self.lock:
            # Wait in a loop: when woken, space may be gone again.
            while self.free == -1 and not self.closed:
                if end is None:
                    self.space.wait()
                else:
                    left = end - time.monotonic()
                    if left <= 0:
                        return False
                    self.space.wait(left)
            if self.closed:
                raise RuntimeError("closed")
            self._push(q, x)
            self.nonempty[q].notify()
            return True

    def dequeue(self, q, timeout=None):
        if q not in (0, 1):
            raise ValueError("queue id must be 0 or 1")
        end = None if timeout is None else time.monotonic() + timeout
        with self.lock:
            while self.size[q] == 0 and not self.closed:
                if end is None:
                    self.nonempty[q].wait()
                else:
                    left = end - time.monotonic()
                    if left <= 0:
                        raise TimeoutError("empty")
                    self.nonempty[q].wait(left)
            if self.size[q] == 0:
                raise RuntimeError("closed and empty")
            x = self._pop(q)
            # One slot freed: one producer (of either queue) can use it.
            self.space.notify()
            return x

    def close(self):
        with self.lock:
            self.closed = True
            self.space.notify_all()
            self.nonempty[0].notify_all()
            self.nonempty[1].notify_all()

    def counts(self):
        with self.lock:
            return self.size[0], self.size[1], self.free_count


class RingBuffer:
    # D3 base: one FIFO ring in a fixed array. Blocking put (when full) and get (when empty).
    # `count` tells full from empty. Without it, head == tail means both. (Or keep one slot spare.)
    # One Lock guards buf, head, count, closed. Two Conditions share it: not_full, not_empty.
    def __init__(self, cap):
        if cap < 1:
            raise ValueError("capacity must be at least 1")
        self.buf = [None] * cap
        self.head = 0
        self.count = 0
        self.closed = False
        self.lock = threading.Lock()
        self.not_full = threading.Condition(self.lock)
        self.not_empty = threading.Condition(self.lock)

    # ---- single-threaded core (caller holds the lock) ----
    def _put(self, x):
        self.buf[(self.head + self.count) % len(self.buf)] = x
        self.count += 1

    def _get(self):
        x = self.buf[self.head]
        self.buf[self.head] = None
        self.head = (self.head + 1) % len(self.buf)
        self.count -= 1
        return x

    # ---- thread-safe API ----
    def try_put(self, x):
        with self.lock:
            if self.closed:
                raise RuntimeError("closed")
            if self.count == len(self.buf):
                return False
            self._put(x)
            self.not_empty.notify()
            return True

    def try_get(self):
        # Returns (True, item) or (False, None). A tuple, so None can be stored as an item.
        with self.lock:
            if self.count == 0:
                return False, None
            x = self._get()
            self.not_full.notify()
            return True, x

    def put(self, x):
        with self.lock:
            # Wait in a loop: when woken, the space may be gone again.
            while self.count == len(self.buf) and not self.closed:
                self.not_full.wait()
            if self.closed:
                raise RuntimeError("closed")
            self._put(x)
            self.not_empty.notify()

    def get(self):
        with self.lock:
            while self.count == 0 and not self.closed:
                self.not_empty.wait()
            if self.count == 0:
                raise RuntimeError("closed and empty")
            x = self._get()
            self.not_full.notify()
            return x

    def close(self):
        with self.lock:
            self.closed = True
            self.not_full.notify_all()
            self.not_empty.notify_all()


class RingOverwrite:
    # Follow-up (D3): circular buffer that overwrites the OLDEST item when full.
    # Guards: all fields, by one Lock. push never blocks.
    def __init__(self, cap):
        self.buf = [None] * cap
        # Index of the oldest item.
        self.head = 0
        self.count = 0
        self.lock = threading.Lock()

    def push(self, x):
        with self.lock:
            cap = len(self.buf)
            if self.count == cap:
                self.buf[self.head] = x
                self.head = (self.head + 1) % cap
            else:
                self.buf[(self.head + self.count) % cap] = x
                self.count += 1

    def pop_oldest(self):
        with self.lock:
            if self.count == 0:
                return None
            x = self.buf[self.head]
            self.buf[self.head] = None
            self.head = (self.head + 1) % len(self.buf)
            self.count -= 1
            return x

    def snapshot(self):
        with self.lock:
            cap = len(self.buf)
            return [self.buf[(self.head + i) % cap] for i in range(self.count)]


if __name__ == "__main__":
    # Brute force shows the waste: 8 slots, queue 0 full at 4.
    h = HalvesQueues(8)
    assert all(h.enqueue(0, i) for i in range(4)) and not h.enqueue(0, 99)
    # Ordering: FIFO per queue, interleaved use, slot reuse.
    t = TwoQueues(4)
    for i in range(4):
        assert t.enqueue(0, i, timeout=0)
    # Full: all 4 slots are used by queue 0.
    assert t.enqueue(1, 9, timeout=0.01) is False
    # Two dequeues free two slots.
    assert t.dequeue(0) == 0 and t.dequeue(0) == 1
    # Queue 1 reuses the freed slots.
    assert t.enqueue(1, "a") and t.enqueue(1, "b")
    assert t.counts() == (2, 2, 0)
    assert [t.dequeue(0), t.dequeue(0), t.dequeue(1), t.dequeue(1)] == [2, 3, "a", "b"]
    assert t.counts() == (0, 0, 4)
    try:
        t.dequeue(1, timeout=0.01)
        raise SystemExit("expected timeout")
    except TimeoutError:
        pass
    # Bad input.
    for bad in (lambda: t.enqueue(2, 1), lambda: t.dequeue(-1), lambda: TwoQueues(0)):
        try:
            bad()
            raise SystemExit("expected ValueError")
        except ValueError:
            pass
    print("single-thread ordering, reuse, bad input: ok")
    # Stress: per queue, 3 producers send 666 items each and 2 consumers take 999 each.
    # Array has only 5 slots, so producers and consumers block a lot.
    q = TwoQueues(5)
    got = [[], []]
    # got_lock guards: got
    got_lock = threading.Lock()

    def prod(qi, p):
        for i in range(666):
            q.enqueue(qi, (p, i))

    def cons(qi):
        local = [q.dequeue(qi) for _ in range(999)]
        with got_lock:
            got[qi].extend(local)

    ts = []
    for qi in (0, 1):
        ts += [threading.Thread(target=prod, args=(qi, p)) for p in range(3)]
        ts += [threading.Thread(target=cons, args=(qi,)) for _ in range(2)]
    [x.start() for x in ts]
    [x.join() for x in ts]
    for qi in (0, 1):
        assert sorted(got[qi]) == sorted((p, i) for p in range(3) for i in range(666))
    assert q.counts() == (0, 0, 5)
    print("stress: 12 threads, 5 slots, no loss, no duplicate, all slots free again")
    # Per-producer FIFO: 3 producers, 1 consumer per queue. Each producer's items must arrive in order.
    q = TwoQueues(4)
    seen = [[], []]

    def prod2(qi, p):
        for i in range(500):
            q.enqueue(qi, (p, i))

    def cons2(qi):
        for _ in range(1500):
            seen[qi].append(q.dequeue(qi))

    ts = [threading.Thread(target=prod2, args=(qi, p)) for qi in (0, 1) for p in range(3)]
    ts += [threading.Thread(target=cons2, args=(qi,)) for qi in (0, 1)]
    [x.start() for x in ts]
    [x.join() for x in ts]
    for qi in (0, 1):
        for p in range(3):
            mine = [i for (pp, i) in seen[qi] if pp == p]
            assert mine == list(range(500)), (qi, p)
    print("per-producer FIFO kept on both queues: ok")
    # Shutdown: blocked consumer wakes on close.
    q2 = TwoQueues(2)
    res = []

    def blocked():
        try:
            q2.dequeue(0)
        except RuntimeError as e:
            res.append(str(e))

    th = threading.Thread(target=blocked)
    th.start()
    time.sleep(0.05)
    q2.close()
    th.join()
    assert res == ["closed and empty"]
    print("shutdown wakes blocked consumer:", res[0])
    # Plain ring: wrap-around, full vs empty, try_ calls.
    r = RingBuffer(3)
    assert r.try_get() == (False, None)
    assert all(r.try_put(i) for i in (1, 2, 3)) and r.try_put(4) is False
    assert r.try_get() == (True, 1) and r.try_put(4)
    # head is now 1 and the data wraps: slots hold [4, 2, 3].
    assert r.buf == [4, 2, 3] and r.head == 1
    assert [r.get(), r.get(), r.get()] == [2, 3, 4]
    assert r.count == 0 and r.try_get() == (False, None)
    assert r.try_put(None) and r.try_get() == (True, None)
    print("ring buffer wrap-around, full vs empty: ok")
    # Ring stress: 2 producers and 2 consumers on 3 slots. Per-producer order seen by each consumer.
    r = RingBuffer(3)
    out = [[], []]

    def rp(p):
        for i in range(1000):
            r.put((p, i))

    def rc(c):
        for _ in range(1000):
            out[c].append(r.get())

    ts = [threading.Thread(target=rp, args=(p,)) for p in range(2)]
    ts += [threading.Thread(target=rc, args=(c,)) for c in range(2)]
    [x.start() for x in ts]
    [x.join() for x in ts]
    allitems = out[0] + out[1]
    assert sorted(allitems) == sorted((p, i) for p in range(2) for i in range(1000))
    for c in range(2):
        for p in range(2):
            mine = [i for (pp, i) in out[c] if pp == p]
            assert mine == sorted(mine)
    assert r.count == 0
    print("ring stress 2 producers x 2 consumers, 3 slots: no loss, order kept")
    # Ring close wakes a blocked getter.
    r = RingBuffer(1)
    res = []

    def g():
        try:
            r.get()
        except RuntimeError as e:
            res.append(str(e))

    th = threading.Thread(target=g)
    th.start()
    time.sleep(0.05)
    r.close()
    th.join()
    assert res == ["closed and empty"]
    # Overwrite ring.
    r = RingOverwrite(3)
    for i in range(5):
        r.push(i)
    assert r.snapshot() == [2, 3, 4]
    assert r.pop_oldest() == 2 and r.snapshot() == [3, 4]
    assert RingOverwrite(2).pop_oldest() is None
    rs = RingOverwrite(10)
    ts = [threading.Thread(target=lambda b=b: [rs.push(b * 1000 + i) for i in range(500)]) for b in range(4)]
    [x.start() for x in ts]
    [x.join() for x in ts]
    s = rs.snapshot()
    assert len(s) == 10
    for b in range(4):
        mine = [v for v in s if v // 1000 == b]
        # Per-thread order is kept.
        assert mine == sorted(mine)
    print("ring overwrite: ok", r.snapshot())
```

## 9. What each lock guards, and why no deadlock or starvation

| Lock | Guards |
|---|---|
| `lock` (one `Lock`, shared by 3 Conditions) | `data`, `nxt`, `free`, `free_count`, `head`, `tail`, `size`, `closed` |
| `RingBuffer.lock` (shared by 2 Conditions) | `buf`, `head`, `count`, `closed` |
| `RingOverwrite.lock` | `buf`, `head`, `count` |

- Only one lock exists per object. No two locks, so **no lock-order cycle**. Waiting on a Condition releases the lock, so a waiter never blocks the one who can wake it.
- `enqueue` waits only for `space`. `dequeue` waits only for its own `nonempty`. A producer never waits for a consumer that is itself waiting for that producer: a consumer only needs an item, a producer only needs a free slot. Total slots are N, so when all are used, consumers are runnable.
- **Starvation:** In CPython 3.12, `Condition._waiters` is a `deque` and `notify` wakes the waiter at the front, so wake-up order is the wait order. I read `threading.py` (`Condition.notify`) in the 3.12.9 install on this Mac. But a woken thread must still win the lock again, so a new caller can overtake it. Do not promise fairness. If asked: use a ticket number per waiter. I did not test wake order: **untested**.
- Edge: if all N slots belong to queue 0 and nobody consumes queue 0, producers of queue 1 block. That is by design (shared space). Mention it.

## 10. Dry run

N=3. `free: 0->1->2`.

```
enq(0,'a'): take slot 0  q0: 0         free: 1->2
enq(1,'x'): take slot 1  q1: 1         free: 2
enq(0,'b'): take slot 2  q0: 0->2      free: -
enq(1,'y'): free = -1 -> wait on `space`
deq(0)    : pop slot 0 -> 'a', free: 0   notify(space)
producer wakes, takes slot 0: q1: 1->0
```

## 11. Tests

- Ordering: FIFO per queue; queue 1 reuses slots freed by queue 0; counts add up to N; timeout on full returns `False`; timeout on empty raises.
- Stress: per queue 3 producers (666 items each) and 2 consumers (999 each) on only **5 slots**. Check: no loss, no duplicate, all 5 slots free at the end.
- Per-producer FIFO: 3 producers and 1 consumer per queue on 4 slots. Each producer's items must arrive in order 0..499.
- Bad input: queue id 2 or -1 raises `ValueError`; `TwoQueues(0)` raises `ValueError` (it would block every enqueue forever).
- Shutdown: a blocked consumer wakes on `close()`.
- Plain ring (`RingBuffer`): empty `try_get` fails; 3 `try_put` fit and the 4th fails; after one `get` and one more `put` the data wraps (`buf == [4, 2, 3]`, `head == 1`); a stored `None` is not confused with empty. Stress: 2 producers and 2 consumers on 3 slots, 1000 items each: no loss, and each consumer sees each producer's items in order. `close()` wakes a blocked `get`.
- Overwrite ring: after 5 pushes into capacity 3, content is `[2, 3, 4]`; `pop_oldest` returns 2. 4 threads push 500 each into capacity 10: length 10, and each thread's own items stay in order.

### Test run

```
single-thread ordering, reuse, bad input: ok
stress: 12 threads, 5 slots, no loss, no duplicate, all slots free again
per-producer FIFO kept on both queues: ok
shutdown wakes blocked consumer: closed and empty
ring buffer wrap-around, full vs empty: ok
ring stress 2 producers x 2 consumers, 3 slots: no loss, order kept
ring overwrite: ok [3, 4]
```

## 12. Time and space complexity

- Compute: enqueue, dequeue, put, get: O(1). `counts()` reads the `free_count` field: O(1).
- Waiting: a thread waits when full or empty. That is waiting for others, not CPU work.
- Space: O(N) for `data` and `nxt`. No extra per item.

## 13. 45-minute plan

| Minutes | Do |
|---|---|
| 0-5 | Clarify full/empty behaviour. |
| 5-10 | Halves version, say the waste. |
| 10-25 | Free list version, single thread. Dry run. |
| 25-37 | Add lock + 3 Conditions, timeouts, close. |
| 37-42 | Tests. |
| 42-45 | D3: ring buffer that overwrites. |

## D3 base ring: the plain circular buffer

This is the system-coding version that [T10](../../algorithm-coding/example-questions/T10-design-circular-queue.md) points to.

**Empty versus full.** With `head` and `tail` only, `head == tail` means both empty and full. Two fixes: keep a `count` (used here), or keep one slot always spare (capacity N holds N-1). `count` is simpler to explain and to test.

**Wrap-around.** Write index is `(head + count) % cap`. Read index is `head`, then `head = (head + 1) % cap`.

Dry run, cap 3:

```
put 1,2,3   buf [1,2,3] head 0 count 3   put 4 -> full (try_put gives False)
get -> 1    buf [None,2,3] head 1 count 2
put 4       slot (1+2)%3 = 0 -> buf [4,2,3] head 1 count 3   (wrapped)
get,get,get -> 2,3,4     count 0
```

`put` waits on `not_full`. `get` waits on `not_empty`. Both wait in a `while` loop. `try_put` and `try_get` never wait. `close()` wakes everyone. `try_get` returns `(True, item)` or `(False, None)` so a stored `None` is not mistaken for empty.

The code for `RingBuffer` is in the script in section 8.

## D3 follow-up: circular buffer that overwrites when full

Keep `head` (oldest) and `count`. Push when full: write at `head`, then move `head` forward. The oldest item is lost. `push` never blocks, so no `Condition` is needed, only a lock. `pop_oldest` takes the oldest item and returns `None` when empty. Use case: "last N log lines". Drawback: a slow consumer loses data silently. Say that, and offer a counter of dropped items.

## 14. Follow-ups with spoken answers

- **Scale?** "One lock is a hot spot. If it is, use one lock per queue and a lock-free or separate free list. That is harder: the free list is shared. I would measure first."
- **Memory limits?** "Fixed array, so memory is fixed. That is the point of this design."
- **Exceptions?** "`with self.lock` always releases. If `enqueue` raises after `closed`, no state changed."
- **Timeouts?** "Compute a deadline with `time.monotonic()`; wait the remaining time in a loop."
- **Shutdown?** "`close()` wakes everyone. Consumers may still drain items, and get an error when empty. Join all threads."
- **Fairness?** "Ticket number per waiter. Or one FIFO of waiters."
- **Why not `notify_all` always?** "Wakes everyone for one slot. Wasteful. Here `notify` is safe because each waiter on a Condition is waiting for the same thing."
- **What if one queue could starve the other?** "Cap each queue to N minus one, or reserve one slot per queue. [GUESS: product choice, ask.]"

## 15. Common mistakes

- Two halves (wastes space).
- Moving items to close a gap (O(n)).
- Forgetting to push the freed slot on the free list, or freeing it twice.
- `if` instead of `while` before `wait`.
- Using `notify` on the wrong Condition.
- Not resetting `tail` when the queue becomes empty.
- Ring: off-by-one in `count == cap`.
- Ring: using `head == tail` for both empty and full.
- Not checking the queue id or a capacity of 0 (an enqueue would block forever).

## 16. Say it like this

"The easy answer is two halves, but then one queue can be full while the other is empty. So I make one array where each slot has a next index. Free slots form a free list. Each queue is a linked list with head and tail. Enqueue takes a slot from the free list. Dequeue gives it back. Both are O(1). For threads, one lock guards the whole structure, because each operation changes several fields. I use three Conditions on that lock: one for free space, and one for each queue having items. Every wait is in a while loop, and `close` wakes everyone so we can join. I tested with twelve threads on five slots and nothing was lost. For the plain ring, I keep a head and a count. The count tells full from empty, because head equal to tail means both. Put waits when full, get waits when empty. For the overwrite version, when it is full, I write over the oldest item and move the head."

## Sources

- SDE2 research pack, sections 4 and 6 (items A16, D3): `/Users/nvchinta/.kiro/crew/uploads/4143434bf88644b7b11d2e7ddfc29444_SDE2_Interview_Prep_Resources.pdf`.
- OSTEP `threads-locks-usage.pdf`, opened (lock-based data structures, hand-over-hand locking): https://pages.cs.wisc.edu/~remzi/OSTEP/threads-locks-usage.pdf
