# 05. Condition variables

**OSTEP chapter:** 30 [Condition Variables](https://pages.cs.wisc.edu/~remzi/OSTEP/threads-cv.pdf) (code: [threads-cv](https://github.com/remzi-arpacidusseau/ostep-code/tree/master/threads-cv): `join.c`, `join_no_lock.c`, `join_no_state_var.c`, `join_spin.c`, `pc.c`, `pc_single_cv.c`; simulators: [threads-cv homework](https://github.com/remzi-arpacidusseau/ostep-homework/tree/master/threads-cv): `main-two-cvs-while.c`, `main-two-cvs-if.c`, `main-one-cv-while.c`, `main-two-cvs-while-extra-unlock.c`).
**Prev:** [04-lock-based-data-structures](04-lock-based-data-structures.md) | **Next:** [06-semaphores](06-semaphores.md)

## 1. The idea in plain words

A lock answers "who may enter?". A **condition variable** answers "**wait until something is true**". Examples: wait until the queue is not empty; wait until the child thread is done.

Two operations:

- `wait()`: atomically **release the lock and go to sleep**. When woken, **re-acquire the lock before returning**.
- `notify()` / `notify_all()` (OSTEP: `signal` / `broadcast`): wake one / all sleepers.

You always use a condition variable together with:

1. a **lock** (the one that guards the shared state), and
2. a **state variable** (the thing that is true or false: `done`, `count`, `len(items)`).

OSTEP shows why each part is needed:

| Remove this | What breaks (OSTEP join example) |
|---|---|
| The state variable (`done`) | If the child runs and signals before the parent waits, the signal is lost. The parent sleeps forever. |
| The lock | Race between "check done" and "go to sleep". The signal can come in between. Lost wakeup. |
| Spinning instead (`while !done;`) | Works, but burns CPU. (`join_spin.c`) |

### Mutex vs condition variable vs binary semaphore

A common follow-up. Answer with this table.

| | Lock (mutex) | Condition variable | Binary semaphore |
|---|---|---|---|
| Job | Only one thread inside the critical section. | Wait **until a state is true**. | A flag-like count of 0 or 1. Can act as a lock or as a signal. |
| Has its own state? | Locked or unlocked. | **No.** The state lives in your variables. It is only a waiting room. | Yes: the count. It remembers a `release` that came early. |
| Used alone? | Yes. | **Never.** Always with a lock, and a `while` loop on the state. | Yes. |
| Lock while waiting | n/a | `wait()` releases the lock, sleeps, re-takes it before returning. | `acquire` does not hold any other lock for you. |
| A signal sent when nobody waits | n/a | **Lost.** That is why you keep a state variable. | **Kept** in the count. |
| Typical use | Protect a queue, a counter, a map. | Queue empty or full, job done, shutdown. | Ordering (start at 0), a lock (start at 1). See lesson [06](06-semaphores.md). |

Say it in one line: "The lock protects the data. The condition lets a thread sleep until the data is in the right state."

### The golden rule: `while`, not `if`

OSTEP calls this: use `while`, not `if`, for conditions. Reason (**Mesa semantics**): a wake-up is only a **hint** that the state *changed*. By the time the woken thread actually runs, another thread may have changed it again. So re-check.

The book says that virtually every system ever built uses Mesa semantics. (Hoare semantics gives a stronger guarantee, hands the lock directly to the woken thread, and is harder to build. See lesson [09](09-monitors-and-python-mapping.md).) Spurious wake-ups also exist on some systems, and `while` handles those as well.

## 2. Real-life analogy

A restaurant waiting room. You give your phone number and **leave** (release the lock, sleep). When a table frees up, the host calls (notify). But before you reach the door, a walk-in may have taken the table. So you **look again** (while loop) and if the table is gone, you go back to waiting.

## 3. Diagram

```text
Consumer                                Producer
--------                                --------
with cond:                              with cond:
  while not items:                        items.append(x)       <- change state under lock
      cond.wait()  ---- releases lock ->  cond.notify()         <- then wake someone
      (asleep)     <--- wakes, re-takes   (lock released at end of 'with')
  x = items.pop()      the lock before
                       returning
```

The 'stolen wake-up' (why `while`):

| Time | C1 | C2 | P | items |
|---|---|---|---|---|
| 1 | waits (empty) | | | [] |
| 2 | | | puts A, `notify` (C1 is now runnable) | [A] |
| 3 | | arrives, takes A (it got the lock first) | | [] |
| 4 | wakes, `if` version: pops from empty => **bug** | | | [] |
| 4 | `while` version: sees empty, waits again => **correct** | | | [] |

## 4. The OSTEP C idea in a few lines

```c
void thr_exit() {                         // child
    Pthread_mutex_lock(&m);
    done = 1;
    Pthread_cond_signal(&c);
    Pthread_mutex_unlock(&m);
}
void thr_join() {                         // parent
    Pthread_mutex_lock(&m);
    while (done == 0)
        Pthread_cond_wait(&c, &m);        // releases m while asleep
    Pthread_mutex_unlock(&m);
}
```

OSTEP's producer/consumer (bounded buffer) story, in order:

1. One CV, `if`: breaks with more than one consumer (the stolen wake-up above).
2. One CV, `while`: still broken. A consumer can wake **another consumer** instead of a producer, and then everybody sleeps. (With a single CV, the signal does not say who should wake. The book fixes it by using two CVs.)
3. **Two CVs** (`empty`, `fill`) with `while`: correct.
4. **Covering condition**: when waiters want different amounts (the memory allocator example), a `signal` may wake the wrong one. `broadcast` wakes all, and each re-checks. This costs wake-ups, never correctness.

The book's homework ([threads-cv](https://github.com/remzi-arpacidusseau/ostep-homework/tree/master/threads-cv)) lets you run four C variants of this producer-consumer with flags `-l` (items per producer), `-m` (buffer size), `-p` (producers), `-c` (consumers), `-P` and `-C` (sleep strings that force a bad schedule), `-v` and `-t`. In the README, `main-two-cvs-while.c` is the one correct version. `main-one-cv-while.c`, `main-two-cvs-if.c` and `main-two-cvs-while-extra-unlock.c` are the broken ones. The sleep-string idea is the same as our scripted schedules in lessons 01 and 07: force the bad interleaving, do not hope for it.

Another tip from the chapter: always hold the lock while signalling. It is not always required, but it is the simplest rule and avoids subtle bugs.

## 5. Worked numbers

Bounded buffer, capacity 3, 3 producers x 200 items = 600 items, 3 consumers.

- Invariant 1: `0 <= len(items) <= 3` always.
- Invariant 2: total items consumed = 600, each exactly once.
- Producers block when `len == 3`. Consumers block when `len == 0`.
- Why `close()`: after the producers finish, the consumers would wait forever on an empty queue. `close()` sets `_closed` and calls `notify_all` on both CVs, so waiting consumers wake, see "closed and empty", and return.

## 6. Python demos

Python's `threading.Condition` has `wait`, `wait_for(predicate, timeout)`, `notify(n=1)`, `notify_all()`. The docs say `wait()` releases the lock, then blocks until another thread awakens it, and re-acquires the lock before returning. They also say `notify` does not release the lock, so the woken thread returns from `wait()` only when the notifier lets go of the lock ([threading docs](https://docs.python.org/3.12/library/threading.html)).

### Single-threaded first, then blocking and thread-safe

File: `bounded_buffer.py`

```python
import threading
from collections import deque


# Step 1 (single thread first): a plain FIFO with a capacity.
class PlainBuffer:
    def __init__(self, cap):
        self.cap = cap
        self.items = deque()

    def put(self, x):
        if len(self.items) == self.cap:
            raise RuntimeError("full")
        self.items.append(x)

    def get(self):
        if not self.items:
            raise RuntimeError("empty")
        return self.items.popleft()


# Step 2: thread-safe, blocking. ONE lock, TWO conditions on that lock.
#   _lock guards _items and _closed.
#   _not_full : producers wait here.   _not_empty : consumers wait here.
class BoundedBuffer:
    def __init__(self, cap):
        if cap < 1:
            raise ValueError("cap must be >= 1")
        self._cap = cap
        self._lock = threading.Lock()
        self._not_full = threading.Condition(self._lock)
        self._not_empty = threading.Condition(self._lock)
        self._items = deque()
        self._closed = False

    def put(self, x):
        with self._lock:
            # while, not if: another producer may fill the slot before I run (Mesa semantics)
            while len(self._items) == self._cap and not self._closed:
                self._not_full.wait()
            if self._closed:
                raise RuntimeError("closed")
            self._items.append(x)
            # one new item can feed exactly one consumer
            self._not_empty.notify()

    # returns (True, item) or (False, None) when closed and drained
    def get(self):
        with self._lock:
            while not self._items and not self._closed:
                self._not_empty.wait()
            if not self._items:
                return False, None
            x = self._items.popleft()
            self._not_full.notify()
            return True, x

    # no more puts; wake everybody so waiting consumers can finish
    def close(self):
        with self._lock:
            self._closed = True
            self._not_empty.notify_all()
            self._not_full.notify_all()

    def size(self):
        with self._lock:
            return len(self._items)


if __name__ == "__main__":
    # single-threaded behaviour
    p = PlainBuffer(2); p.put(1); p.put(2); assert p.get() == 1

    buf = BoundedBuffer(cap=3)
    N_PROD, N_CONS, PER = 3, 3, 200
    consumed = []
    c_lock = threading.Lock()
    max_seen = {"m": 0}

    def producer(k):
        for i in range(PER):
            buf.put((k, i))

    def consumer():
        mine = []
        while True:
            ok, x = buf.get()
            if not ok:
                break
            mine.append(x)
            # size can never pass the cap
            assert buf.size() <= 3
        with c_lock:
            consumed.extend(mine)

    ps = [threading.Thread(target=producer, args=(k,)) for k in range(N_PROD)]
    cs = [threading.Thread(target=consumer) for _ in range(N_CONS)]
    for t in ps + cs: t.start()
    for t in ps: t.join()
    # producers are done; close so consumers drain and stop
    buf.close()
    for t in cs: t.join()
    # every item arrived exactly once
    assert len(consumed) == N_PROD * PER and len(set(consumed)) == N_PROD * PER
    print("ok", len(consumed))
```

Test run (`python3 bounded_buffer.py`, Python 3.12.9, exit code 0):

```text
ok 600
```

What each part guards: `_lock` guards `_items` and `_closed`. Both conditions share the **one** lock. That is required: a condition's lock must be the lock that guards the state it tests.

### Covering condition

File: `covering_allocator.py`

```python
import threading


# OSTEP ch 30 "covering condition": waiters want DIFFERENT amounts, so we cannot know whom to wake.
# Safe answer: notify_all and let each one re-check its own predicate. Costs wake-ups, never correctness.
class ByteBudget:
    def __init__(self, total):
        self._cond = threading.Condition()
        # _free is guarded by _cond's lock
        self._free = total

    def allocate(self, n):
        with self._cond:
            while self._free < n:
                self._cond.wait()
            self._free -= n

    def release(self, n):
        with self._cond:
            self._free += n
            # a waiter for 10 bytes and a waiter for 100 may both be waiting; wake all of them
            self._cond.notify_all()

    def free(self):
        with self._cond:
            return self._free


if __name__ == "__main__":
    b = ByteBudget(120)
    b.allocate(120)
    got = []

    def want(n):
        b.allocate(n)
        got.append(n)

    # the big waiter arrives first, the small ones after
    big = threading.Thread(target=want, args=(90,))
    big.start()
    smalls = [threading.Thread(target=want, args=(5,)) for _ in range(3)]
    for t in smalls: t.start()
    # give back 4 first (less than the smallest ask): nobody can proceed, nobody must be lost
    b.release(4)
    assert got == []
    b.release(116)
    big.join()
    for t in smalls: t.join()
    # all four got what they asked for: 90 + 15 = 105 of 120, so 15 are left
    assert sorted(got) == [5, 5, 5, 90] and b.free() == 15
    print("ok", sorted(got), "free", b.free())
```

Test run (`python3 covering_allocator.py`, Python 3.12.9, exit code 0):

```text
ok [5, 5, 5, 90] free 15
```

## 7. Common mistakes

| Mistake | What happens |
|---|---|
| `if` instead of `while` around `wait()` | Stolen wake-up. Pops from empty. |
| Calling `wait()` without holding the lock | `RuntimeError` in Python (and undefined behaviour in C). |
| Changing the state **without** the lock, then notifying | Waiter checks, then you change and notify, then it sleeps: lost wake-up. |
| Notify before changing the state | Waiter wakes, sees old state, sleeps again. Change first, notify second. |
| Notifying the wrong condition (`not_full` instead of `not_empty`) | The right waiters never wake. |
| `notify()` when waiters have different predicates | May wake the wrong waiter. Use `notify_all()` or separate conditions. |
| Holding the lock while sleeping or doing slow I/O | Nobody can make progress. |
| One CV for two roles with a plain `notify` | Consumer wakes consumer; all sleep. Use two CVs, or `notify_all`. |
| Forgetting `close()` or shutdown | Consumers wait forever. |

## 8. How it shows up in the interview

**Question files:** [A19-rate-limiter](../../example-questions/A19-rate-limiter.md) (a rate limiter: shared state plus `time.monotonic`; a timed `wait` is the follow-up), [A05-bounded-queue-and-thread-pool](../../example-questions/A05-bounded-queue-and-thread-pool.md), [A13-single-reader-many-writers-pipeline](../../example-questions/A13-single-reader-many-writers-pipeline.md), [A08-submit-work-block-until-complete](../../example-questions/A08-submit-work-block-until-complete.md), [E01-debug-barber-shop](../../example-questions/E01-debug-barber-shop.md), [E02-debug-buggy-concurrent-code](../../example-questions/E02-debug-buggy-concurrent-code.md).

### OA-style MCQs

**Q1.** Why wait in a `while` loop?
A) speed  B) the state may have changed again before the woken thread runs  C) Python requires it  D) to avoid the GIL
**Answer: B.**

**Q2.** `cond.wait()` does what with the lock?
A) keeps it  B) releases it while waiting and re-acquires it before returning  C) never touches it  D) releases it forever
**Answer: B.**

**Q3.** The producer puts an item, then calls `not_full.notify()`. Effect?
A) correct  B) consumers waiting on `not_empty` stay asleep  C) deadlock is impossible  D) wakes all consumers
**Answer: B.**

**Q4.** A thread calls `cond.notify()` while it does not hold the condition's lock. Python:
A) works  B) raises `RuntimeError`  C) wakes nobody silently  D) wakes all
**Answer: B.** (`wait`, `notify` and `notify_all` need the lock held.)

**Q5.** Waiters want 10, 100 and 1,000 bytes. `release(500)` happens. Safest wake call?
A) `notify()`  B) `notify_all()`  C) none  D) `wait()`
**Answer: B.** (Covering condition.)

### Likely follow-ups

- "Why two conditions?" Each wakes only the right role. One lock, two predicates.
- "Can you use one condition?" Yes with `notify_all`. It is correct but wakes more threads than needed.
- "What if three producers are waiting and one `get` happens?" One `notify` on `not_full` wakes one; it takes the slot. Others re-check and sleep.
- "What is a lost wake-up?" A signal sent when nobody is waiting yet, and the waiter later sleeps forever. Fix: the state variable plus the lock.
- "Is `size()` safe without the lock?" No: it can see a half-done state. Take the lock.
- "Compare with semaphores." Lesson [06](06-semaphores.md).

## 9. Say it like this

> "I use one lock and a condition per predicate. The consumer does `with lock: while not items: not_empty.wait()`. I use `while` because a wake-up is only a hint: another thread may take the item first. The producer changes the state first, then notifies, while holding the lock. I have two conditions on one lock, `not_full` and `not_empty`, so each notify wakes the right kind of thread. For shutdown I set a closed flag and `notify_all`, so no thread sleeps forever."
