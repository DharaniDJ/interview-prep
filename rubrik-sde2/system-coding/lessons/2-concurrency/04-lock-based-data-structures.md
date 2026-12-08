# 04. Lock-based data structures

**OSTEP chapter:** 29 [Lock-based Concurrent Data Structures](https://pages.cs.wisc.edu/~remzi/OSTEP/threads-locks-usage.pdf) (the book's code for this chapter is inside the PDF figures; the `ostep-code` repo has no folder for it, and the homework for it is in the chapter text).
**Prev:** [03-locks](03-locks.md) | **Next:** [05-condition-variables](05-condition-variables.md)

## 1. The idea in plain words

To make a data structure thread-safe, you add locks. There are two levels:

1. **Coarse**: one lock for the whole structure. Simple, correct, and slower when many threads wait for the same lock.
2. **Fine-grained**: several locks, each guarding a part (a node, a bucket, a CPU's local counter). Faster in theory, harder to get right, and the extra lock calls cost time too.

OSTEP's advice (Knuth's law, quoted in the chapter): **avoid premature optimization**. Start with one big lock. Make it finer only if you measure a problem. Also: **more concurrency is not necessarily faster**. If a scheme adds a lot of locking cost, it can lose to the simple one.

And a warning from the chapter: be wary of locks and control flow. An early `return` or an error path that skips `unlock` leaves the lock held. In Python that is why we use `with`.

## 2. Real-life analogy

A bank with **one teller window** (one lock) is easy to run but has a long line. Many windows (fine-grained locks) serve more people, but now you must stop two tellers from touching the same account, and you need rules about who may open which drawer.

## 3. Diagram

```text
Counter: precise vs sloppy (threshold S = 10)

 precise : T1 T2 T3 T4 --> [ one lock ] --> global      (every inc waits in line)

 sloppy  : T1 -> [lock] local1 \
           T2 -> [lock] local2  +--(when local >= S)--> [lock] global
           T3 -> [lock] local3 /
           T4 -> [lock] local4/
```

```text
Hand-over-hand list: hold the next lock before releasing the current one

 sentinel -> [3] -> [7] -> [9] -> None
   ^lock      ^lock now take [7]'s lock, then drop [3]'s
```

## 4. The OSTEP C idea in a few lines

```c
// precise counter: lock around every increment
void increment(counter_t *c) {
    pthread_mutex_lock(&c->lock);
    c->value++;
    pthread_mutex_unlock(&c->lock);
}
```

The **approximate (sloppy) counter**: every CPU keeps a local count with its own lock. When a local count reaches the threshold **S**, add it to the global count (one global lock) and reset the local one. A read of the global count can be **behind by up to (number of CPUs x S)**. A small S is more exact and slower. A large S is faster and less exact.

The **linked list** with one lock is easy. OSTEP also shows **hand-over-hand locking** (lock coupling) and says that, in practice, the cost of taking and releasing a lock for each node usually makes it slower than a single lock, unless the list is huge and the work per node is big. The **Michael and Scott queue** uses two locks (head and tail) and a dummy node so enqueue and dequeue run in parallel. The **hash table** uses one lock per bucket and scales much better than one lock for the table.

## 5. Worked numbers

OSTEP's counter experiment (the iMac with four 2.7 GHz i5 CPUs, each thread updates the counter 1 million times):

| Threads | Precise counter | Approximate counter (S = 1024) |
|---|---|---|
| 1 | about 0.03 s | about the same |
| 2 | **over 5 s** | still small |
| 4 | worse | the time to do 4 million updates on 4 CPUs is hardly more than 1 million on 1 CPU |

Read: with the one lock, doing twice the work with two threads took more than 100 times longer (0.03 s -> over 5 s), because the lock bounces between CPUs. The sloppy counter makes almost all updates touch only a local lock. (Numbers are from the chapter text, not from our Mac.)

Our toy: 4 slots, S = 10. Each slot flushes every 10 increments. At any moment each slot holds at most 9 unflushed, so `approx()` lags by at most 4 x 9 = 36. The script asserts this bound.

## 6. Python demos

Python's GIL means we will not see OSTEP's speed-up on pure Python. The point here is the **design** and the correct locking. State what each lock guards.

### Counters

File: `counters.py`

```python
import threading


# Precise counter: one lock, always correct, slow when many threads fight for it.
class PreciseCounter:
    def __init__(self):
        # _lock guards _v
        self._lock = threading.Lock()
        self._v = 0

    def inc(self, n=1):
        with self._lock:
            self._v += n

    def get(self):
        with self._lock:
            return self._v


# Sloppy (approximate) counter, OSTEP ch 29: each thread has a local count and a local lock.
# When the local count reaches threshold S, move it to the global counter.
# get() can be behind by at most (threads * S) - that is the price for speed.
class SloppyCounter:
    def __init__(self, slots, threshold):
        self._threshold = threshold
        # _glock guards _global
        self._glock = threading.Lock()
        self._global = 0
        # _llocks[i] guards _local[i]
        self._llocks = [threading.Lock() for _ in range(slots)]
        self._local = [0] * slots

    def inc(self, slot, n=1):
        with self._llocks[slot]:
            self._local[slot] += n
            if self._local[slot] >= self._threshold:
                # lock order is always local then global, so no deadlock
                with self._glock:
                    self._global += self._local[slot]
                self._local[slot] = 0

    # fast, possibly old
    def approx(self):
        with self._glock:
            return self._global

    # exact: flush every slot (takes all local locks one at a time)
    def exact(self):
        total = 0
        for i, l in enumerate(self._llocks):
            with l:
                total += self._local[i]
        return total + self.approx()


def run(counter_inc, threads=4, loops=1000):
    ts = [threading.Thread(target=lambda k=k: [counter_inc(k) for _ in range(loops)]) for k in range(threads)]
    for t in ts: t.start()
    for t in ts: t.join()


if __name__ == "__main__":
    p = PreciseCounter()
    run(lambda k: p.inc())
    assert p.get() == 4000
    s = SloppyCounter(slots=4, threshold=10)
    run(lambda k: s.inc(k))
    # every inc is counted once flushed + local leftovers
    assert s.exact() == 4000
    # lag is bounded: at most (threshold - 1) per slot not yet flushed
    assert 4000 - s.approx() <= 4 * 9
    print("approx", s.approx(), "exact", s.exact())
    print("ok")
```

Test run (`python3 counters.py`, Python 3.12.9, exit code 0):

```text
approx 4000 exact 4000
ok
```

Lock order in `SloppyCounter.inc` is always local, then global, so there is no deadlock.

### Linked list: coarse first, then hand-over-hand

File: `linked_list.py`

```python
import threading


class Node:
    __slots__ = ("key", "next", "lock")

    def __init__(self, key, nxt=None):
        self.key = key
        self.next = nxt
        self.lock = threading.Lock()


# Version 1: one lock for the whole list. Simple and correct. Start here in an interview.
class CoarseList:
    def __init__(self):
        # _lock guards head and every node's next
        self._lock = threading.Lock()
        self._head = None

    def insert(self, key):
        with self._lock:
            self._head = Node(key, self._head)

    def contains(self, key):
        with self._lock:
            n = self._head
            while n:
                if n.key == key:
                    return True
                n = n.next
            return False

    def delete(self, key):
        with self._lock:
            prev, n = None, self._head
            while n:
                if n.key == key:
                    if prev:
                        prev.next = n.next
                    else:
                        self._head = n.next
                    return True
                prev, n = n, n.next
            return False


# Version 2: hand-over-hand (lock coupling). Each node has its own lock.
# Hold the next node's lock before you let go of the current one.
# A sentinel head node never goes away, so the walk always starts from a locked node.
class HandOverHandList:
    def __init__(self):
        self._sentinel = Node(None)

    def insert_sorted(self, key):
        prev = self._sentinel
        prev.lock.acquire()
        cur = prev.next
        if cur:
            cur.lock.acquire()
        while cur and cur.key < key:
            prev.lock.release()
            prev, cur = cur, cur.next
            if cur:
                cur.lock.acquire()
        prev.next = Node(key, cur)
        if cur:
            cur.lock.release()
        prev.lock.release()

    def to_list(self):
        out = []
        prev = self._sentinel
        prev.lock.acquire()
        cur = prev.next
        while cur:
            cur.lock.acquire()
            prev.lock.release()
            out.append(cur.key)
            prev, cur = cur, cur.next
        prev.lock.release()
        return out


def fill(structure_insert, threads=4, per=100):
    ts = [threading.Thread(target=lambda k=k: [structure_insert(k * 1000 + i) for i in range(per)])
          for k in range(threads)]
    for t in ts: t.start()
    for t in ts: t.join()


if __name__ == "__main__":
    c = CoarseList()
    fill(c.insert)
    assert all(c.contains(k * 1000 + i) for k in range(4) for i in range(100))
    assert c.delete(0) and not c.contains(0) and not c.delete(0)

    h = HandOverHandList()
    fill(h.insert_sorted)
    out = h.to_list()
    # 400 keys, sorted, none lost, even with 4 threads inserting at once
    assert len(out) == 400 and out == sorted(out)
    print("ok")
```

Test run (`python3 linked_list.py`, Python 3.12.9, exit code 0):

```text
ok
```

A full question on this idea (a sorted list where searches run together and each node has its own lock) is [A21-concurrent-sorted-list-hand-over-hand](../../example-questions/A21-concurrent-sorted-list-hand-over-hand.md). Start with `CoarseList` in an interview. Mention hand-over-hand as an idea, and say OSTEP finds it rarely faster in practice. Note the sentinel node: without it, removing or inserting at the head needs a lock on the list head itself.

### Two-lock queue and bucket hash table

File: `queues_and_hash.py`

```python
import threading
from collections import deque


# Michael-Scott style two-lock queue (OSTEP ch 29, Figure 29.9).
# A dummy node means enqueue touches only the tail, dequeue touches only the head,
# so a producer and a consumer do not block each other.
class QNode:
    __slots__ = ("val", "next")

    def __init__(self, val=None):
        self.val = val
        self.next = None


class TwoLockQueue:
    def __init__(self):
        dummy = QNode()
        self._head = dummy
        self._tail = dummy
        # _head_lock guards _head; _tail_lock guards _tail and tail.next
        self._head_lock = threading.Lock()
        self._tail_lock = threading.Lock()

    def enqueue(self, v):
        n = QNode(v)
        with self._tail_lock:
            self._tail.next = n
            self._tail = n

    # returns (True, value) or (False, None) when empty. It does not wait: see lesson 05 for waiting.
    def try_dequeue(self):
        with self._head_lock:
            first = self._head.next
            if first is None:
                return False, None
            self._head = first
            return True, first.val


# Hash table with one lock per bucket (OSTEP: scales because buckets do not conflict).
class BucketHash:
    def __init__(self, buckets=16):
        # _locks[i] guards _buckets[i]
        self._locks = [threading.Lock() for _ in range(buckets)]
        self._buckets = [dict() for _ in range(buckets)]

    def _i(self, key):
        return hash(key) % len(self._buckets)

    def put(self, k, v):
        i = self._i(k)
        with self._locks[i]:
            self._buckets[i][k] = v

    def get(self, k, default=None):
        i = self._i(k)
        with self._locks[i]:
            return self._buckets[i].get(k, default)

    # a whole-table size needs every lock; take them in index order to avoid deadlock
    def size(self):
        for l in self._locks:
            l.acquire()
        try:
            return sum(len(b) for b in self._buckets)
        finally:
            for l in reversed(self._locks):
                l.release()


if __name__ == "__main__":
    q = TwoLockQueue()
    got = []
    done = {"p": False}

    def producer():
        for i in range(1000):
            q.enqueue(i)
        done["p"] = True

    def consumer():
        while True:
            ok, v = q.try_dequeue()
            if ok:
                got.append(v)
            elif done["p"]:
                # producer finished and queue looks empty: one last check
                ok, v = q.try_dequeue()
                if not ok:
                    return
                got.append(v)

    tp, tc = threading.Thread(target=producer), threading.Thread(target=consumer)
    tp.start(); tc.start(); tp.join(); tc.join()
    # FIFO and nothing lost or duplicated
    assert got == list(range(1000))

    h = BucketHash()
    ts = [threading.Thread(target=lambda k=k: [h.put((k, i), i) for i in range(200)]) for k in range(4)]
    for t in ts: t.start()
    for t in ts: t.join()
    assert h.size() == 800 and h.get((2, 5)) == 5 and h.get("none", -1) == -1
    print("ok")
```

Test run (`python3 queues_and_hash.py`, Python 3.12.9, exit code 0):

```text
ok
```

Two notes on this script. First, `try_dequeue` does not wait. A queue that blocks when empty needs a condition (lesson [05](05-condition-variables.md)). Second, the consumer in the test reads `done["p"]` without a lock. That is fine only because the producer sets it once, after its last `enqueue`, and the consumer does a final `try_dequeue` after seeing it. In your own code, guard flags with a lock.

`BucketHash.size()` takes every bucket lock **in index order** and releases in reverse. All code that takes more than one lock must use the same order (lesson [07](07-concurrency-bugs-and-deadlock.md)).

## 7. Common mistakes

| Mistake | Fix |
|---|---|
| Iterating a list or dict while another thread changes it | Hold the lock for the whole iteration, or copy under the lock. |
| `get()` with no lock "because it only reads" | Reads can see a half-done update. Lock them too. |
| Fine-grained locks with no order rule | Deadlock. Pick one global order. |
| Calling user callbacks while holding a lock | The callback may call back into you. Do it outside. |
| Returning a reference to internal state | The caller changes it without the lock. Return a copy. |
| Going fine-grained first | Start coarse. Prove the need. |

## 8. How it shows up in the interview

**Question files:** [A21-concurrent-sorted-list-hand-over-hand](../../example-questions/A21-concurrent-sorted-list-hand-over-hand.md), [A19-rate-limiter](../../example-questions/A19-rate-limiter.md) (a rate limiter: shared counters under a lock; the lock-per-key idea from the bucket hash), [S00-request-counter-by-ip-time-window](../../example-questions/S00-request-counter-by-ip-time-window.md), [A17-snapshot-map](../../example-questions/A17-snapshot-map.md), [A14-atomic-stack-cas](../../example-questions/A14-atomic-stack-cas.md), [A03-search-insert-delete-exclusion](../../example-questions/A03-search-insert-delete-exclusion.md), [D02-in-memory-file-system](../../example-questions/D02-in-memory-file-system.md).

### OA-style MCQs

**Q1.** What is the trade-off in the approximate counter's threshold S?
A) small S: fast but inexact  B) small S: exact but slower  C) S does not matter  D) large S: exact
**Answer: B.** Larger S means fewer global updates (faster) and a staler global value.

**Q2.** Hand-over-hand locking means:
A) lock the whole list  B) take the next node's lock before releasing the current one  C) release before taking  D) use only read locks
**Answer: B.**

**Q3.** Why does the Michael-Scott queue use a dummy node?
A) to save memory  B) so head and tail operations touch different locks and parts  C) for sorting  D) to avoid garbage collection
**Answer: B.**

**Q4.** A per-bucket hash table beats one global lock mainly because:
A) buckets are smaller  B) threads on different buckets do not wait for each other  C) it uses fewer instructions  D) it needs no locks
**Answer: B.**

**Q5.** In your counter, `inc` takes `local lock` then `global lock`; `exact` takes the global lock then a local lock. Risk?
A) none  B) deadlock from opposite lock order  C) lost wakeup  D) starvation only
**Answer: B.**

### Likely follow-ups

- "Why not just use more locks?" (cost, deadlock, complexity; measure first)
- "How would you make `size()` of the hash table cheap?" Keep a separate atomic-style counter under its own lock, or per-bucket counts. State the cost: the sum can be slightly old.
- "Convert your single-threaded stack/map to thread-safe." Put one lock around every public method. Do not change behaviour. This is the shape of the Rubrik prompts. See [A17-snapshot-map](../../example-questions/A17-snapshot-map.md).

## 9. Say it like this

> "I solve it single-threaded first, then add one lock that guards all the shared fields and take it in every public method. I check and update inside the same critical section. If the interviewer wants more concurrency, I split the lock by bucket or by node, and I fix one global lock order so there is no deadlock. OSTEP shows that more locks is not always faster, and that a sloppy counter trades exactness for speed: it can lag by threads times threshold."
