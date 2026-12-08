# 03. Locks

**OSTEP chapter:** 28 [Locks](https://pages.cs.wisc.edu/~remzi/OSTEP/threads-locks.pdf) (code: [threads-locks](https://github.com/remzi-arpacidusseau/ostep-code/tree/master/threads-locks), simulators: [threads-locks homework](https://github.com/remzi-arpacidusseau/ostep-homework/tree/master/threads-locks): `x86.py` with `flag.s`, `peterson.s`, `test-and-set.s`, `ticket.s`, `yield.s` and more).
**Prev:** [02-threads-and-the-thread-api](02-threads-and-the-thread-api.md) | **Next:** [04-lock-based-data-structures](04-lock-based-data-structures.md)

## 1. The idea in plain words

A **lock** (mutex) lets only one thread run a critical section at a time. A thread calls `lock()` before and `unlock()` after. If the lock is taken, `lock()` waits.

How is a lock built? Not by plain variables alone. OSTEP ch 28 walks through the history:

| Attempt | Idea | Problem |
|---|---|---|
| Turn off interrupts | No switch can happen | Only works on one CPU; a user program can hog the CPU; not for user code. |
| Plain `flag` variable | `while flag == 1: spin; flag = 1` | Two threads can both see 0 and both set 1. No mutual exclusion. Also spins. |
| Peterson's algorithm | Software only, uses `flag[2]` and `turn` | Works on paper; breaks on modern CPUs that reorder memory; too slow. |
| **Test-and-set** (atomic exchange) | Set to 1 and return the old value, as one step | Works. Spin lock. Wastes CPU. Not fair. |
| **Compare-and-swap** | If value == expected, set new value; return old value | Same power for a spin lock. More general (lesson [11](11-cas-lock-free-and-aba.md)). |
| Load-linked / store-conditional | Store only if nobody wrote since the load | ARM, MIPS, RISC-V style. |
| **Fetch-and-add** | Atomic add, return old | Builds the **ticket lock**: fair, FIFO. |
| Spin + `yield` | Give up the CPU when the lock is taken | Better; still wastes switches with many threads. |
| **Queue + park/unpark** | Sleep in a queue; wake one on unlock | No spinning. Linux uses futexes. |

OSTEP judges a lock on three things:

1. **Correctness**: does it give mutual exclusion?
2. **Fairness**: can a waiting thread starve?
3. **Performance**: the cost with no contention, with many threads on one CPU, and with many CPUs.

## 2. Real-life analogy

A lock is the **key to a single-person bathroom**.

- Spin lock: you stand at the door and keep trying the handle, every millisecond. Fast reaction, wasted effort.
- Sleeping lock: you leave your phone number at the desk and take a nap. The desk calls you when it is free.
- Ticket lock: the deli counter. You take number 41, the screen says "serving 38". First come, first served.

## 3. Diagram

```text
Ticket lock (OSTEP, built on fetch-and-add)
 lock():    my = FetchAndAdd(&ticket)    // take a number
            while turn != my: spin       // wait until called
 unlock():  turn = turn + 1              // call the next number

 ticket=5  turn=2   -> threads holding numbers 2,3,4 : 2 is inside, 3 and 4 wait in order
```

## 4. The OSTEP C idea in a few lines

```c
// test-and-set spin lock
typedef struct { int flag; } lock_t;
void lock(lock_t *l) {
    while (TestAndSet(&l->flag, 1) == 1)
        ;  // spin
}
void unlock(lock_t *l) { l->flag = 0; }
```

`TestAndSet` returns the old value and sets the new one in one atomic step. If the old value was 0, you got the lock. If it was 1, someone else has it, so keep trying.

## 5. Worked numbers

OSTEP's spinning example: 100 threads on **one** CPU. Thread 1 takes the lock and is preempted. The other 99 each spin for a whole time slice and find the lock still taken: that wastes 99 time slices. With `yield`, each of the 99 gives up the CPU at once, so the waste is only the cost of 99 context switches (the book says this is better than spinning, but still costly and it does not fix starvation).

Ticket lock numbers: `ticket=0, turn=0`. A, B, C arrive. A gets 0, B gets 1, C gets 2 (ticket becomes 3). A is served (turn 0). When A unlocks, turn becomes 1 and B goes. Order A, B, C every time. No starvation.

## 6. Python: what you really use

You almost never build a lock in Python: `threading.Lock` is provided. In the interview, use it, and say what it guards.

Python has no `test_and_set` or `fetch_and_add`. The script below **fakes the one atomic instruction** with a tiny `Lock` inside `AtomicInt` (the `_g` lock plays the role of the CPU). The spin lock and the ticket lock logic on top is the real OSTEP idea. It is for learning, not for production: it would be silly to build a spin lock on top of a lock.

File: `spin_and_ticket.py`

```python
import threading
import time


# Python has no user-level test-and-set. We fake the ONE atomic instruction with a tiny Lock.
# Everything else (the spin lock and ticket lock logic) is the real OSTEP idea.
class AtomicInt:
    def __init__(self, v=0):
        # _g guards _v: it plays the role of the CPU's atomic instruction
        self._g = threading.Lock()
        self._v = v

    def test_and_set(self, new):
        with self._g:
            old = self._v
            self._v = new
            return old

    def fetch_and_add(self, n):
        with self._g:
            old = self._v
            self._v += n
            return old

    def get(self):
        with self._g:
            return self._v

    def set(self, v):
        with self._g:
            self._v = v


# OSTEP ch 28 spin lock: keep trying test-and-set until the old value was 0.
class SpinLock:
    def __init__(self):
        self._flag = AtomicInt(0)

    def acquire(self):
        while self._flag.test_and_set(1) == 1:
            # yield the CPU while spinning (OSTEP "just yield"); a pure spin wastes the time slice
            time.sleep(0)

    def release(self):
        self._flag.set(0)


# OSTEP ch 28 ticket lock: take a ticket, wait until your number is served. FIFO, so fair.
class TicketLock:
    def __init__(self):
        self._ticket = AtomicInt(0)
        self._turn = AtomicInt(0)

    def acquire(self):
        my = self._ticket.fetch_and_add(1)
        while self._turn.get() != my:
            time.sleep(0)

    def release(self):
        self._turn.fetch_and_add(1)


def count_with(lock, threads=4, loops=300):
    box = {"n": 0}

    def work():
        for _ in range(loops):
            lock.acquire()
            try:
                tmp = box["n"]
                time.sleep(0)
                box["n"] = tmp + 1
            finally:
                lock.release()

    ts = [threading.Thread(target=work) for _ in range(threads)]
    for t in ts: t.start()
    for t in ts: t.join()
    return box["n"]


# poll a condition with a monotonic deadline (no guessed sleeps)
def wait_until(pred, limit=5.0):
    end = time.monotonic() + limit
    while not pred():
        if time.monotonic() > end:
            raise AssertionError("timeout")
        time.sleep(0.001)


# Prove FIFO: main holds the lock, then threads 1..4 arrive ONE AT A TIME (each is forced to
# take its ticket before the next starts). After main releases, they must enter in arrival order.
def ticket_order(n=4):
    lock = TicketLock()
    entered = []
    g = threading.Lock()
    lock.acquire()
    ts = []

    def work(k):
        lock.acquire()
        with g:
            entered.append(k)
        lock.release()

    for k in range(1, n + 1):
        t = threading.Thread(target=work, args=(k,))
        t.start()
        ts.append(t)
        # ticket k+1 has been handed out once thread k called fetch_and_add
        wait_until(lambda k=k: lock._ticket.get() == k + 1)
    lock.release()
    for t in ts:
        t.join()
    return entered


if __name__ == "__main__":
    assert count_with(SpinLock()) == 1200
    assert count_with(TicketLock()) == 1200
    # ticket numbers are handed out in order
    tl = TicketLock()
    assert [tl._ticket.fetch_and_add(1) for _ in range(3)] == [0, 1, 2]
    # FIFO is tested, not assumed: arrival order equals entry order (5 rounds)
    for _ in range(5):
        assert ticket_order() == [1, 2, 3, 4]
    # SpinLock gives NO such promise, so we do not test its order
    print("ok")
```

Test run (`python3 spin_and_ticket.py`, Python 3.12.9, exit code 0):

```text
ok
```

`time.sleep(0)` in the spin loop is Python's `yield`: it offers the CPU to other threads.

Next, the sleeping version. We build it from `Condition`, so the OS does the sleeping (the same job as park/unpark in OSTEP). It also makes wake-up order FIFO with tickets. The test does not assume this: it makes threads 1 to 4 queue up one at a time (it waits until `waiting() == k` before it starts thread k+1), lets go of the lock, and asserts they enter in the order 1, 2, 3, 4, five times in a row. The ticket lock gets the same test (it waits until the ticket counter shows thread k has taken its number). The spin lock has **no** such test, because it gives no order promise:

File: `sleeping_lock.py`

```python
import time
import threading
from collections import deque


# OSTEP ch 28 "park / unpark": instead of spinning, a waiter goes to sleep in a queue.
# We build it from Condition, so the OS does the sleeping. _cond's lock guards _held and _waiters.
class SleepingLock:
    def __init__(self):
        self._cond = threading.Condition()
        self._held = False
        # tickets of waiting threads, so wake-up order is FIFO (fair)
        self._waiters = deque()
        self._next = 0

    def acquire(self):
        with self._cond:
            me = self._next
            self._next += 1
            self._waiters.append(me)
            # wait until the lock is free AND I am first in line
            while self._held or self._waiters[0] != me:
                self._cond.wait()
            self._waiters.popleft()
            self._held = True

    # for tests: how many threads are queued right now
    def waiting(self):
        with self._cond:
            return len(self._waiters)

    def release(self):
        with self._cond:
            if not self._held:
                raise RuntimeError("release of unlocked lock")
            self._held = False
            # waiters check "am I first?", so wake all; only the first proceeds
            self._cond.notify_all()


def wait_until(pred, limit=5.0):
    end = time.monotonic() + limit
    while not pred():
        if time.monotonic() > end:
            raise AssertionError("timeout")
        time.sleep(0.001)


# Prove FIFO: main holds the lock, threads 1..4 queue up one at a time, then main lets go.
def arrival_order(n=4):
    lock = SleepingLock()
    entered = []
    g = threading.Lock()
    lock.acquire()
    ts = []

    def work(k):
        lock.acquire()
        with g:
            entered.append(k)
        lock.release()

    for k in range(1, n + 1):
        t = threading.Thread(target=work, args=(k,))
        t.start()
        ts.append(t)
        # thread k is in the queue before thread k+1 starts
        wait_until(lambda k=k: lock.waiting() == k)
    lock.release()
    for t in ts:
        t.join()
    return entered


if __name__ == "__main__":
    lock = SleepingLock()
    box = {"n": 0}

    def work():
        for _ in range(200):
            lock.acquire()
            try:
                box["n"] += 1
            finally:
                lock.release()

    ts = [threading.Thread(target=work) for _ in range(4)]
    for t in ts: t.start()
    for t in ts: t.join()
    assert box["n"] == 800
    # FIFO order, tested 5 times
    for _ in range(5):
        assert arrival_order() == [1, 2, 3, 4]
    try:
        lock.release()
        raise AssertionError("expected error")
    except RuntimeError:
        pass
    print("ok")
```

Test run (`python3 sleeping_lock.py`, Python 3.12.9, exit code 0):

```text
ok
```

How to use the real `Lock` well:

File: `account_lock.py`

```python
import threading


# Python's own Lock: how to use it correctly.
# 1) always release: use "with" (or try/finally)  2) say what the lock guards
class Account:
    def __init__(self, balance):
        # _lock guards _balance
        self._lock = threading.Lock()
        self._balance = balance

    def deposit(self, n):
        with self._lock:
            self._balance += n

    def withdraw(self, n):
        # check and update in ONE critical section; a check outside the lock would be a race
        with self._lock:
            if self._balance < n:
                return False
            self._balance -= n
            return True

    def balance(self):
        with self._lock:
            return self._balance


if __name__ == "__main__":
    a = Account(100)
    results = []

    def try_take():
        results.append(a.withdraw(60))

    ts = [threading.Thread(target=try_take) for _ in range(5)]
    for t in ts: t.start()
    for t in ts: t.join()
    # 100 allows exactly one withdrawal of 60, never two
    assert results.count(True) == 1 and a.balance() == 40
    # Lock is not re-entrant: a second acquire from the same thread would hang. Use a timeout to prove it.
    l = threading.Lock()
    l.acquire()
    assert l.acquire(timeout=0.1) is False
    l.release()
    # acquire(blocking=False) is "try lock"
    assert l.acquire(blocking=False) is True
    l.release()
    print("ok")
```

Test run (`python3 account_lock.py`, Python 3.12.9, exit code 0):

```text
ok
```

Things the last script proves: check and update live in **one** critical section; `Lock` is **not re-entrant** (the same thread acquiring twice would hang, so we used a timeout to show it); `acquire(blocking=False)` is a try-lock.

## 7. Common mistakes

| Mistake | What happens | Fix |
|---|---|---|
| Check outside the lock, update inside | Two threads both pass the check | Check and update under one lock. |
| `lock.acquire()` with no `finally` | An exception leaves the lock held forever | `with lock:` |
| One lock for everything, held during I/O | Everything is slow | Hold the lock only for the shared-state step. Do slow work outside. |
| Locking only the writers | Readers see half-done updates | Readers lock too (or use a reader-writer lock, lesson [10](10-building-primitives-from-scratch.md)). |
| Calling a method that locks while holding the same `Lock` | Self-deadlock | Restructure, or use `RLock` deliberately (lesson [09](09-monitors-and-python-mapping.md)). |
| "My lock is fair" (it is not) | Starvation under contention | Say what you guarantee. A plain lock gives none. The [Python docs](https://docs.python.org/3.12/library/threading.html) say that when several threads wait on a `Lock`, which one proceeds is not defined and may vary across implementations. |
| Not saying what the lock guards | Reviewer cannot check your invariant | Comment: `_lock guards _items`. |

## 8. How it shows up in the interview

**Question files:** [A04-reader-writer-lock](../../example-questions/A04-reader-writer-lock.md), [A10-resource-allocation-facility](../../example-questions/A10-resource-allocation-facility.md), [A15-ticket-booking](../../example-questions/A15-ticket-booking.md), [M01-os-and-threading-mcqs](../../example-questions/M01-os-and-threading-mcqs.md).

### OA-style MCQs

**Q1.** A spin lock on a **single** CPU with no preemption:
A) is the best choice  B) can spin forever if the holder cannot run  C) is always fair  D) needs no atomic instruction
**Answer: B.** The spinner holds the CPU, so the holder never runs to release.

**Q2.** Which lock is FIFO-fair?
A) test-and-set spin lock  B) ticket lock  C) `flag` variable  D) turning off interrupts
**Answer: B.**

**Q3.** `if balance >= 50: with lock: balance -= 50`. The bug is:
A) the lock is too small  B) the check is outside the lock, so two threads can both pass it  C) `with` is slow  D) there is no bug
**Answer: B.**

**Q4.** Same thread calls `lock.acquire()` twice on a `threading.Lock`:
A) second call returns immediately  B) raises  C) blocks forever (unless a timeout is given)  D) releases the first
**Answer: C.**

**Q5.** Which is NOT one of OSTEP's three lock evaluation axes?
A) correctness  B) fairness  C) performance  D) portability
**Answer: D.**

### Likely follow-ups

- "Spin lock or sleeping lock? When?" Spin if the critical section is very short and there are several CPUs. Sleep otherwise. Linux-style two-phase locks spin briefly, then sleep (OSTEP describes this).
- "What is priority inversion?" A low-priority thread holds a lock; a high-priority thread waits for it; a medium-priority thread keeps the low one from running. OSTEP mentions Mars Pathfinder as a real case.
- "How does an atomic instruction fit in?" Hardware makes read-modify-write one step. Locks are built on top.
- "What does `with lock:` guarantee?" Release on exit, also on exception.

## 9. Say it like this

> "A lock gives mutual exclusion on a critical section. I use `with lock:` so it always releases. I say out loud what the lock guards, like `_lock guards _items`. I keep the check and the update inside the same critical section. Under the hood a lock is built on an atomic instruction such as test-and-set or compare-and-swap. A spin lock wastes CPU; a ticket lock is fair; a real lock sleeps the waiter in a queue. Python's `Lock` is not re-entrant. I would use it unless the interviewer asks me to build one, and then I build it from `Condition`."
