# 06. Semaphores

**OSTEP chapter:** 31 [Semaphores](https://pages.cs.wisc.edu/~remzi/OSTEP/threads-sema.pdf) (code: [threads-sema](https://github.com/remzi-arpacidusseau/ostep-code/tree/master/threads-sema): `binary.c`, `join.c`, `producer_consumer_works.c`, `rwlock.c`, `throttle.c`, `zemaphore.c`, `dining_philosophers_deadlock.c`, `dining_philosophers_no_deadlock.c`; simulators: [threads-sema homework](https://github.com/remzi-arpacidusseau/ostep-homework/tree/master/threads-sema): `fork-join.c`, `rendezvous.c`, `barrier.c`, `reader-writer.c`, `reader-writer-nostarve.c`, `mutex-nostarve.c`).
**Prev:** [05-condition-variables](05-condition-variables.md) | **Next:** [07-concurrency-bugs-and-deadlock](07-concurrency-bugs-and-deadlock.md)

## 1. The idea in plain words

A **semaphore** is a counter with two operations:

- `acquire` (OSTEP: `sem_wait`, Dijkstra's P): wait until the counter is above 0, then subtract 1.
- `release` (OSTEP: `sem_post`, Dijkstra's V): add 1 and wake a waiter if there is one.

The starting value decides what the semaphore means. OSTEP's tip: think about **what you want to be true at the start**.

| Start value | Meaning | Use |
|---|---|---|
| 1 | one permit | **binary semaphore** = a lock |
| 0 | nothing yet | **ordering**: "wait until the other thread did X" (join, rendezvous) |
| N | N permits | **throttle**: at most N inside; or a count of free slots |

OSTEP says a semaphore can be used as both a lock and a condition variable. It also says that building a condition variable from semaphores is tricky; "be careful with generalization" (a trick that works for one use may not work for another).

## 2. Real-life analogy

A parking garage with N spaces and a sign "FREE: 3". A car entering waits if the sign says 0, then makes it 2. A car leaving makes it 3. The sign is the semaphore. A garage with 1 space is a lock. A garage with 0 spaces at the start, where the first car to arrive is "the boss telling the others to start", is an ordering tool.

## 3. Diagram

```text
Bounded buffer with three semaphores (OSTEP)

 empty = Sem(cap)   # free slots     producer: acquire(empty)  -> take mutex -> add -> release(mutex) -> release(full)
 full  = Sem(0)     # filled slots   consumer: acquire(full)   -> take mutex -> pop -> release(mutex) -> release(empty)
 mutex = Sem(1)     # guards the deque
```

Order matters: take `empty` (or `full`) **before** `mutex`. If a producer takes `mutex` first and then waits on `empty`, the consumer cannot get `mutex` to free a slot: **deadlock**. OSTEP shows this exact bug.

## 4. The OSTEP C idea in a few lines

```c
sem_t s;
sem_init(&s, 0, 1);   // 1 = initial value (a lock)
sem_wait(&s);         // acquire
/* critical section */
sem_post(&s);         // release
```

OSTEP also builds a semaphore from a lock and a condition variable (the "Zemaphore"). It does not keep the value negative; that differs from Dijkstra's original, where a negative value counts the waiters.

**Dining philosophers** (Dijkstra): 5 philosophers, 5 forks, each needs two. If all pick up the left fork first, all hold one and wait for the other: deadlock. The fix OSTEP shows: let **one philosopher** pick up in a different order (the last one takes the right fork first). That breaks the circular wait.

**Reader-writer lock from semaphores** (OSTEP): a `lock` semaphore for the reader count and a `writelock`. The first reader locks out writers; the last reader lets them in. It is simple, but readers can **starve** writers. The `reader-writer-nostarve.c` homework asks you to fix that. A real build with Condition is in lesson [10](10-building-primitives-from-scratch.md).

## 5. Worked numbers

Semaphore `s = 2` (two permits). Threads A, B, C call `acquire`:

| Event | value | Who is inside | Who waits |
|---|---|---|---|
| start | 2 | | |
| A acquires | 1 | A | |
| B acquires | 0 | A, B | |
| C acquires | 0 | A, B | C |
| A releases | 0 (C takes it at once) | B, C | |
| B releases | 1 | C | |

Bounded buffer, `cap = 2`: `empty=2, full=0`. Producer puts 2 items: `empty=0, full=2`. A third `put` blocks on `empty`. A `get` makes `full=1, empty=1` and the producer proceeds.

## 6. Python demos

Python's standard library has `threading.Semaphore`, but **in this pack we build our own** (the prompt says libraries for synchronization may not be allowed, and the Rubrik doc says to use the basic thread construct). The `Sem` below is the OSTEP Zemaphore. The full version with timeouts and `try_acquire` is in lesson [10](10-building-primitives-from-scratch.md).

### Four uses of one semaphore class

File: `sem_uses.py`

```python
import threading
import time
from collections import deque


# OSTEP ch 31 "Zemaphore": a semaphore built from a lock and a condition.
# _cond's lock guards _value. Rule: _value >= 0 and _value = permits that are free.
class Sem:
    def __init__(self, value=0):
        if value < 0:
            raise ValueError("value must be >= 0")
        self._cond = threading.Condition()
        self._value = value

    # P / wait / down
    def acquire(self):
        with self._cond:
            while self._value == 0:
                self._cond.wait()
            self._value -= 1

    # V / post / up
    def release(self):
        with self._cond:
            self._value += 1
            self._cond.notify()


# Use 1: binary semaphore (starts at 1) works like a lock.
def use_as_lock():
    s = Sem(1)
    box = {"n": 0}

    def work():
        for _ in range(500):
            s.acquire()
            box["n"] += 1
            s.release()

    ts = [threading.Thread(target=work) for _ in range(4)]
    for t in ts: t.start()
    for t in ts: t.join()
    return box["n"]


# Use 2: ordering (starts at 0). The parent waits for the child, like join.
def use_for_ordering():
    s = Sem(0)
    log = []

    def child():
        log.append("child")
        s.release()

    t = threading.Thread(target=child)
    t.start()
    s.acquire()
    log.append("parent")
    t.join()
    return log


# Use 3: producer-consumer, OSTEP's three semaphores.
#   empty = free slots (starts at cap), full = filled slots (starts at 0), mutex = guards the deque.
class SemBuffer:
    def __init__(self, cap):
        self._empty = Sem(cap)
        self._full = Sem(0)
        self._mutex = Sem(1)
        self._items = deque()

    def put(self, x):
        # take a free slot FIRST, then the mutex. Reverse order can deadlock (see mistakes).
        self._empty.acquire()
        self._mutex.acquire()
        self._items.append(x)
        self._mutex.release()
        self._full.release()

    def get(self):
        self._full.acquire()
        self._mutex.acquire()
        x = self._items.popleft()
        self._mutex.release()
        self._empty.release()
        return x


# Use 4: throttle. At most N threads inside the section at once.
def use_as_throttle(n_permits=3, threads=10):
    s = Sem(n_permits)
    # _g guards inside and peak
    g = threading.Lock()
    st = {"inside": 0, "peak": 0}

    def work():
        s.acquire()
        with g:
            st["inside"] += 1
            st["peak"] = max(st["peak"], st["inside"])
        time.sleep(0.02)
        with g:
            st["inside"] -= 1
        s.release()

    ts = [threading.Thread(target=work) for _ in range(threads)]
    for t in ts: t.start()
    for t in ts: t.join()
    return st["peak"]


if __name__ == "__main__":
    assert use_as_lock() == 2000
    assert use_for_ordering() == ["child", "parent"]
    peak = use_as_throttle()
    print("throttle peak", peak)
    assert 1 <= peak <= 3

    b = SemBuffer(2)
    out = []

    def prod():
        for i in range(100):
            b.put(i)

    def cons():
        for _ in range(100):
            out.append(b.get())

    tp, tc = threading.Thread(target=prod), threading.Thread(target=cons)
    tp.start(); tc.start(); tp.join(); tc.join()
    assert out == list(range(100))
    print("ok")
```

Test run (`python3 sem_uses.py`, Python 3.12.9, exit code 0):

```text
throttle peak 3
ok
```

The `time.sleep(0.02)` in the throttle test only keeps threads inside long enough to overlap. The assertion (`peak <= 3`) is about the limit, not about timing, so it holds on a slow machine too. `peak >= 1` is the only lower bound we assert.

### Dining philosophers, with the deadlock shown and fixed

To make the deadlock **happen every time** (and not hang the script), a gate holds every philosopher until all of them hold their first fork. Then each tries the second fork once, without waiting. Nobody can win, so all report `False`.

File: `philosophers.py`

```python
import threading


# Five philosophers, five forks. Each needs two forks. OSTEP ch 31.
# We use plain Locks as forks and a non-blocking try or a timeout, so a deadlock shows up as a failure, not a hang.
N = 5


def dine(order_fn, hold_until_all_have_first):
    forks = [threading.Lock() for _ in range(N)]
    cond = threading.Condition()
    # _holding guarded by cond: how many philosophers already hold their FIRST fork
    st = {"holding": 0, "tried": 0}
    results = [None] * N

    def phil(p):
        first, second = order_fn(p)
        forks[first].acquire()
        if hold_until_all_have_first:
            # force the bad schedule: nobody goes on until everybody holds one fork
            with cond:
                st["holding"] += 1
                cond.notify_all()
                while st["holding"] < N:
                    cond.wait()
        # forced schedule: try once without waiting. With everyone holding one fork, nobody can win.
        # normal schedule: wait up to 5 seconds (a hang would show up as False)
        got = forks[second].acquire(blocking=False) if hold_until_all_have_first else forks[second].acquire(timeout=5)
        results[p] = got
        if hold_until_all_have_first:
            # second gate: nobody puts a fork down until everybody has tried
            with cond:
                st["tried"] += 1
                cond.notify_all()
                while st["tried"] < N:
                    cond.wait()
        if got:
            forks[second].release()
        forks[first].release()

    ts = [threading.Thread(target=phil, args=(p,)) for p in range(N)]
    for t in ts: t.start()
    for t in ts: t.join()
    return results


# everybody takes left then right: circular wait
def left_then_right(p):
    return p, (p + 1) % N


# the last philosopher takes right first: breaks the circle (OSTEP's fix)
def last_is_different(p):
    if p == N - 1:
        return (p + 1) % N, p
    return p, (p + 1) % N


if __name__ == "__main__":
    bad = dine(left_then_right, hold_until_all_have_first=True)
    print("same order  :", bad)
    # deadlock: nobody could get the second fork
    assert bad == [False] * N
    # with the different order, every philosopher finishes
    # (we cannot force the same gate: the last philosopher's first fork is held by philosopher 0)
    good = dine(last_is_different, hold_until_all_have_first=False)
    print("fixed order :", good)
    assert all(good)
    print("ok")
```

Test run (`python3 philosophers.py`, Python 3.12.9, exit code 0):

```text
same order  : [False, False, False, False, False]
fixed order : [True, True, True, True, True]
ok
```

## 7. Common mistakes

| Mistake | Effect |
|---|---|
| Wrong initial value (0 for a lock, 1 for ordering) | Deadlock, or no waiting at all. |
| `mutex` taken before `empty` / `full` | Deadlock (above). |
| `release` without a matching `acquire` | The count grows past capacity; the limit breaks. |
| Forgetting `release` on an error path | Permit leaked forever. Use try/finally. |
| Using a semaphore where a condition on a **predicate** is needed | A semaphore counts. It cannot say "wait until `x > 5 and y empty`". |
| Thinking "binary semaphore = mutex" in every way | A mutex has an owner and only the owner unlocks. A semaphore can be released by anyone. |
| Throttle with `Semaphore(N)` but `N` threads all `release` twice | Permits inflate. |

## 8. How it shows up in the interview

**Question files:** [A05-bounded-queue-and-thread-pool](../../example-questions/A05-bounded-queue-and-thread-pool.md), [A09-shared-playground-one-team](../../example-questions/A09-shared-playground-one-team.md), [A10-resource-allocation-facility](../../example-questions/A10-resource-allocation-facility.md), [A15-ticket-booking](../../example-questions/A15-ticket-booking.md), [E01-debug-barber-shop](../../example-questions/E01-debug-barber-shop.md), [M01-os-and-threading-mcqs](../../example-questions/M01-os-and-threading-mcqs.md).

### OA-style MCQs

**Q1.** A semaphore starts at 0. Thread A calls `acquire`, thread B later calls `release`. A:
A) never wakes  B) wakes after B's release  C) raises  D) wakes at once
**Answer: B.** (Ordering use.)

**Q2.** A bounded buffer uses `empty=Sem(N)`, `full=Sem(0)`, `mutex=Sem(1)`. Producer does `mutex.acquire(); empty.acquire(); ...`. Problem?
A) none  B) deadlock when the buffer is full  C) data loss  D) starvation of consumers only
**Answer: B.** The producer holds `mutex` while waiting for a slot. The consumer cannot take `mutex` to free one.

**Q3.** `Semaphore(3)` guards a pool of 3 DB connections. Ten threads call `acquire`. How many run inside at once?
A) 1  B) 3  C) 10  D) 7
**Answer: B.**

**Q4.** Which breaks the circular wait in dining philosophers?
A) more forks  B) one philosopher picks up in the opposite order  C) bigger time slice  D) `notify_all`
**Answer: B.**

**Q5.** Difference between a binary semaphore and a mutex?
A) none  B) a mutex has an owner; any thread can release a semaphore  C) a semaphore is faster  D) a mutex counts
**Answer: B.**

### Likely follow-ups

- "Build a semaphore with `Lock` and `Condition`." Lesson [10](10-building-primitives-from-scratch.md). Say `_cond` guards `_permits`, wait in a `while`, `notify` on release.
- "Semaphore or condition variable for a bounded queue?" Both work. The semaphore version needs three semaphores and careful order. The condition version needs one lock and two conditions, and also supports `close()` and timeouts more easily.
- "How would you stop writers starving in the semaphore reader-writer?" The book's homework (`reader-writer-nostarve.c`) leaves this to you. A common idea is a turnstile: a waiting writer holds it, so no new reader can enter. [GUESS: this is a standard technique, not copied from the book; I read only the file names `reader-writer-nostarve.c` and `mutex-nostarve.c` in the homework folder, not their code.] The same homework folder also has `mutex-nostarve.c`, which asks for a mutex where every thread that tries eventually gets it (compare the ticket lock in lesson [03](03-locks.md)). In lesson [10](10-building-primitives-from-scratch.md) we do the same with a waiting-writer count.

## 9. Say it like this

> "A semaphore is a counter. `acquire` waits until it is above zero and subtracts one. `release` adds one and wakes a waiter. I pick the start value for what I need: 1 for a lock, 0 for ordering, N for a pool or a throttle. In a bounded buffer I use `empty`, `full` and `mutex`, and I always take `empty` or `full` before `mutex`. If I may not use the built-in, I build it from a Condition: the lock guards the count, I wait in a while loop while the count is zero, and release does a notify."
