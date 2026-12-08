# 09. Monitors and the Python mapping

**OSTEP chapters:** Appendix D "Monitors (Deprecated)" with its [A Dialogue on Monitors](https://pages.cs.wisc.edu/~remzi/OSTEP/dialogue-monitors.pdf) and [Monitors](https://pages.cs.wisc.edu/~remzi/OSTEP/threads-monitors.pdf), plus ch 34 [Summary Dialogue on Concurrency](https://pages.cs.wisc.edu/~remzi/OSTEP/threads-dialogue.pdf). This lesson also ties ch 28 (locks) and ch 30 (condition variables) to Python and to Java and C.
**Prev:** [08-event-based-concurrency](08-event-based-concurrency.md) | **Next:** [10-building-primitives-from-scratch](10-building-primitives-from-scratch.md)

## 1. The idea in plain words

A **monitor** is an object where:

1. only **one thread at a time** can be inside any of its methods (an automatic lock), and
2. threads can **wait** inside it on **condition variables** and be signalled.

The appendix says monitors came from Per Brinch Hansen and were refined by Tony Hoare. Most of OSTEP is C with POSIX threads, which has no monitors, so the book puts them in an appendix. Java does support them, with `synchronized` methods. The appendix's own point: a monitor is mostly **automatic locking**. In C you write the same thing by hand: lock at the start of each method, unlock at the end.

Where the appendix sections are taught here: the Hoare-style bounded buffer and why it breaks under Mesa (D.3 to D.4) are in the Hoare vs Mesa table and the worked timeline below; the queues inside a Mesa monitor (D.5, the ready queue, the monitor lock queue and one queue per condition) are in the diagram below; building a semaphore from a monitor-style lock and condition (D.7) is Build 1 in lesson [10](10-building-primitives-from-scratch.md). [Section letters and numbers follow my reading of the appendix text; check them against the PDF before you quote one.]

### Hoare vs Mesa (this is the part to remember)

| | Hoare semantics | Mesa semantics |
|---|---|---|
| What `signal` does | Hands control **at once** to the woken thread. The signaller stops. | Only marks the waiter as **ready** (a hint). The signaller keeps running. |
| After waking, is the condition true? | Yes, guaranteed. | **Not guaranteed.** Someone else may have run first. |
| Waiting code | `if` is enough | **`while`** loop |
| Who uses it | Textbooks, the original monitor papers | Virtually every real system (the appendix says so), including Python's `Condition`, Java and pthreads |

The appendix walks through a timeline where consumer 2 sneaks in and takes the item before the woken consumer 1 runs. Consumer 1 must re-check the state. Remember the book's advice: always use `while`, even if you somehow run on a Hoare system.

## 2. Real-life analogy

A **fitting room** (the monitor). One person inside at a time (the lock). If the room you want has no free hanger you step out and stand in the queue by the door marked "waiting for a hanger" (the condition). When a hanger is returned, the clerk shouts "hanger free!" (Mesa signal: a hint). By the time you get back in, someone else may have taken it, so you check again.

## 3. Diagram

```text
Mesa monitor: three kinds of queue (Lampson and Redell, as shown in the appendix)

   ready queue   <-- runnable threads
   monitor queue <-- threads waiting to ENTER the monitor (the lock)
   condition queue(s) <-- threads that called wait() (one queue per condition)

 signal(): move one thread from the condition queue to the ready/monitor queue.
           The signaller keeps the monitor. The woken thread re-checks when it gets in.
```

## 4. The Python mapping (the core of this lesson)

| Idea | C (pthreads) | Java | Python 3.12 `threading` |
|---|---|---|---|
| Mutex | `pthread_mutex_t`; `lock` / `unlock` | `synchronized` block or method; `ReentrantLock`* | `Lock()`; `with lock:` |
| Re-entrant mutex | `PTHREAD_MUTEX_RECURSIVE` attribute* | `synchronized` is re-entrant* | `RLock()` |
| Condition variable | `pthread_cond_t` | `wait()` / `notify()` / `notifyAll()` on the object (the appendix says the original Java gave **one** CV per synchronized object); `Condition` from `ReentrantLock`* | `Condition(lock=None)` (own `RLock` if none given) |
| Wait | `pthread_cond_wait(&c, &m)` | `wait()` | `cond.wait(timeout=None)`; `cond.wait_for(pred, timeout)` |
| Wake one | `pthread_cond_signal` | `notify()` | `cond.notify(n=1)` |
| Wake all | `pthread_cond_broadcast` | `notifyAll()` | `cond.notify_all()` |
| Must hold the lock to wait or notify? | Yes (wait); rule of thumb for signal | Yes (`IllegalMonitorStateException` otherwise)* | Yes (`RuntimeError`) |
| Semantics | Mesa | Mesa | Mesa |
| Semaphore | `sem_t` | `Semaphore`* | `Semaphore` (not used in this pack: we build it) |
| Spurious wake-ups | Allowed | Allowed* | Treat as possible; always loop |

\* Items marked with a star are my general knowledge of Java and POSIX. They are **not** from the OSTEP pages I read. Check the Java or POSIX docs before quoting them. The Python rows come from the [threading docs](https://docs.python.org/3.12/library/threading.html): `wait()` releases the lock, then blocks, then re-acquires it before returning; `notify` does not release the lock; `wait_for` evaluates a predicate and eases timeout maths.

### `notify()` vs `notify_all()`

| Use | When |
|---|---|
| `notify()` | One state change helps **one** waiter and **all waiters wait for the same predicate** (one item added, many identical consumers). |
| `notify_all()` | Waiters have **different** predicates (the covering condition), or the state change may let several proceed (a writer leaves: many readers may enter), or on `close()`. |

Danger of `notify()` with mixed waiters: in my runs on CPython 3.12.9 it woke the waiter that had waited longest (an implementation detail; do not rely on it: the [docs](https://docs.python.org/3.12/library/threading.html) only say `notify` wakes up one of the waiting threads). If that one cannot proceed, it goes back to sleep and the right waiter never wakes. The script below makes this happen on purpose. [The "longest waiter first" order is what I observed on CPython 3.12.9 in the run below; I did not find it promised in the docs, so do not rely on it. The docs only say `notify` wakes up one of the waiting threads.]

File: `notify_vs_notify_all.py`

```python
import threading
import time


# Two waiters wait on the SAME condition for DIFFERENT things.
# notify() wakes one waiter. In our runs on CPython 3.12 it was the one that waited longest (an implementation detail; do not rely on it).
# If it is the wrong one, the right one sleeps on.
class Board:
    def __init__(self):
        self.cond = threading.Condition()
        # value, waiting guarded by cond's lock
        self.value = 0
        self.waiting = 0

    def wait_for(self, target, timeout):
        with self.cond:
            self.waiting += 1
            # wait() returns True if it was woken by notify, False if it timed out.
            # (wait_for would hide the difference: it re-checks the predicate after a timeout.)
            ok = False
            # one deadline for the whole wait, so repeated wake-ups do not restart the timeout
            deadline = time.monotonic() + timeout
            while self.value != target:
                left = deadline - time.monotonic()
                if left <= 0:
                    break
                woken = self.cond.wait(left)
                if not woken:
                    break
                ok = self.value == target
            self.waiting -= 1
            return ok


def run(use_notify_all):
    b = Board()
    out = {}
    t1 = threading.Thread(target=lambda: out.__setitem__("wants1", b.wait_for(1, 0.5)))
    t2 = threading.Thread(target=lambda: out.__setitem__("wants2", b.wait_for(2, 0.5)))
    t1.start()
    # wait until t1 is really waiting, so t1 is the OLDEST waiter
    while True:
        with b.cond:
            if b.waiting == 1:
                break
    t2.start()
    while True:
        with b.cond:
            if b.waiting == 2:
                break
    with b.cond:
        b.value = 2
        if use_notify_all:
            b.cond.notify_all()
        else:
            # wakes t1 (oldest), whose test is false. t2 is not woken.
            b.cond.notify()
    t1.join(); t2.join()
    return out


if __name__ == "__main__":
    wrong = run(use_notify_all=False)
    right = run(use_notify_all=True)
    print("notify()     :", wrong)
    print("notify_all() :", right)
    # with notify(), the waiter for 2 missed its signal and only timed out
    assert wrong["wants2"] is False
    assert right["wants2"] is True and right["wants1"] is False
    print("ok")
```

Test run (`python3 notify_vs_notify_all.py`, Python 3.12.9, exit code 0):

```text
notify()     : {'wants1': False, 'wants2': False}
notify_all() : {'wants2': True, 'wants1': False}
ok
```

### What the GIL does and does not protect

The glossary says the GIL makes built-in types such as `dict` safe against concurrent access, in the sense that the interpreter's own data does not get corrupted. It does **not** make **your** read-modify-write atomic. `self.n += 1` compiles to separate bytecodes (load the attribute, add, store the attribute), and the interpreter may switch threads between them. `sys.getswitchinterval()` is the time slice for that switch; here it prints 0.005 seconds.

| Operation | Safe without a lock? |
|---|---|
| One `list.append(x)` | The call itself does not corrupt the list. Treat it as safe in CPython, but do not build logic on more than that. |
| `if x not in lst: lst.append(x)` | **No.** Two steps. |
| `d[k] += 1` | **No.** Read, add, write. |
| `self.count += 1` | **No.** |
| Reading `len(q)` and acting on it | **No.** The value is old when you act. |

Rule for the interview: **do not rely on the GIL for correctness.** Say so out loud. Python 3.13 added an optional free-threaded build with the GIL disabled ([free-threading HOWTO](https://docs.python.org/3/howto/free-threading-python.html)). The HOWTO says built-in types such as `dict`, `list` and `set` use internal locks there, and it advises using `threading` primitives instead of relying on those internal locks. Your own read-modify-write steps are still not atomic, with or without the GIL.

File: `gil_not_atomic.py`

```python
import dis
import io
import sys
import threading


class C:
    def __init__(self):
        self.n = 0

    def inc(self):
        self.n += 1


# The GIL means one thread runs bytecode at a time. It can still switch BETWEEN bytecodes.
# "self.n += 1" is several bytecodes: load, add, store. A switch between them loses an update.
def bytecode_of_inc():
    buf = io.StringIO()
    dis.dis(C.inc, file=buf)
    return buf.getvalue()


if __name__ == "__main__":
    text = bytecode_of_inc()
    print(text)
    # load attribute, binary add, store attribute: three separate steps
    assert "LOAD_ATTR" in text and "BINARY_OP" in text and "STORE_ATTR" in text
    print("switch interval (seconds):", sys.getswitchinterval())
    assert sys.getswitchinterval() > 0

    # the fix is a lock around the whole read-modify-write
    c, lock = C(), threading.Lock()

    def work():
        for _ in range(5000):
            with lock:
                c.inc()

    ts = [threading.Thread(target=work) for _ in range(4)]
    for t in ts: t.start()
    for t in ts: t.join()
    assert c.n == 20000
    print("ok")
```

Test run (`python3 gil_not_atomic.py`, Python 3.12.9, exit code 0):

```text
 11           0 RESUME                   0

 12           2 LOAD_FAST                0 (self)
              4 COPY                     1
              6 LOAD_ATTR                0 (n)
             26 LOAD_CONST               1 (1)
             28 BINARY_OP               13 (+=)
             32 SWAP                     2
             34 STORE_ATTR               0 (n)
             44 RETURN_CONST             0 (None)

switch interval (seconds): 0.005
ok
```

### `Lock` vs `RLock`

A plain `Lock` hangs if the same thread takes it twice. An `RLock` allows the same thread to take it again, and it must release it as many times. It is the right tool when **re-entry is the point**: a public method that holds the lock and calls another public method that also locks. It is not a cure for unclear lock design. In Python, `Condition()` without an argument creates an `RLock` for you. `wait()` on a condition built on an `RLock` gives up **all** the levels and gets them back.

File: `rlock_reentry.py`

```python
import threading


# Lock: the same thread acquiring twice blocks forever (we prove it with a timeout).
# RLock: the same thread may acquire again; it must release the same number of times.
class Inventory:
    def __init__(self):
        # _lock guards _stock. RLock because add_many() calls add() while holding it.
        self._lock = threading.RLock()
        self._stock = 0

    def add(self, n):
        with self._lock:
            self._stock += n

    def add_many(self, ns):
        # the whole batch is one atomic step, and it reuses add()
        with self._lock:
            for n in ns:
                self.add(n)

    def stock(self):
        with self._lock:
            return self._stock


# A Condition built on an RLock: wait() gives up ALL levels of the lock, then takes them back.
def wait_releases_all_levels():
    rl = threading.RLock()
    cond = threading.Condition(rl)
    state = {"ready": False, "waiting": False, "got": None}

    def waiter():
        with rl:
            # depth 2
            with rl:
                state["waiting"] = True
                while not state["ready"]:
                    cond.wait()
                state["got"] = "woke"

    t = threading.Thread(target=waiter)
    t.start()
    # we can only get the lock if wait() released both levels
    while True:
        with cond:
            if state["waiting"]:
                state["ready"] = True
                cond.notify()
                break
    t.join()
    return state["got"]


if __name__ == "__main__":
    plain = threading.Lock()
    plain.acquire()
    # same thread, second acquire on a Lock: would hang forever, so we only try with a timeout
    assert plain.acquire(timeout=0.1) is False
    plain.release()

    inv = Inventory()
    inv.add_many([1, 2, 3])
    assert inv.stock() == 6
    assert wait_releases_all_levels() == "woke"
    print("ok")
```

Test run (`python3 rlock_reentry.py`, Python 3.12.9, exit code 0):

```text
ok
```

### A monitor in Python

Python has no `synchronized` keyword. A small decorator gives the same shape: the object has one lock, every public method takes it, conditions share that lock.

File: `monitor.py`

```python
import functools
import threading


# OSTEP Appendix "Monitors": an object whose methods run one at a time, plus condition variables.
# Java does this with the "synchronized" keyword. Python has no such keyword, so we write a decorator.
def synchronized(method):
    @functools.wraps(method)
    def wrapper(self, *a, **kw):
        # every public method takes the object's one lock (re-entrant, so methods can call each other)
        with self._lock:
            return method(self, *a, **kw)
    return wrapper


class Monitor:
    def __init__(self):
        # _lock guards ALL fields of the object
        self._lock = threading.RLock()

    def _new_condition(self):
        return threading.Condition(self._lock)


class BoundedCounter(Monitor):
    """Stock between 0 and cap. take() waits when empty, give() waits when full."""

    def __init__(self, cap):
        super().__init__()
        self._cap = cap
        self._n = 0
        self._nonzero = self._new_condition()
        self._not_cap = self._new_condition()

    @synchronized
    def give(self, k=1):
        while self._n + k > self._cap:
            self._not_cap.wait()
        self._n += k
        self._nonzero.notify_all()

    @synchronized
    def take(self, k=1):
        while self._n < k:
            self._nonzero.wait()
        self._n -= k
        self._not_cap.notify_all()

    @synchronized
    def level(self):
        return self._n


if __name__ == "__main__":
    c = BoundedCounter(5)
    total = {"taken": 0}
    tl = threading.Lock()

    def giver():
        for _ in range(100):
            c.give(1)

    def taker():
        for _ in range(100):
            c.take(1)
            with tl:
                total["taken"] += 1

    ts = [threading.Thread(target=giver) for _ in range(3)] + [threading.Thread(target=taker) for _ in range(3)]
    for t in ts: t.start()
    for t in ts: t.join()
    assert c.level() == 0 and total["taken"] == 300
    print("ok")
```

Test run (`python3 monitor.py`, Python 3.12.9, exit code 0):

```text
ok
```

### Linearizability in one paragraph

An operation is **linearizable** if it looks as if it took effect at **one instant** between its call and its return, and all threads agree on the order of those instants. A method that does check, update and return under one lock is linearizable. A method that checks under one lock and updates under another is not. Linearizable does **not** mean fast: the work inside may be O(1), but the time to **get** a busy lock is not bounded. Do not claim "O(1) latency". (From the Python handoff's pattern list; it is a standard idea, and the handoff is a lead, not a source I verified.)

## 5. Worked numbers

Mesa timeline (from the appendix idea, with a Python bounded counter):

| t | Event | `items` |
|---|---|---|
| 1 | C1 calls `get`, sees 0, waits | 0 |
| 2 | P `put` -> 1, `notify` (C1 ready, not running) | 1 |
| 3 | C2 calls `get`, takes the lock first, takes the item | 0 |
| 4 | C1 runs: `while items == 0` is **true again**, so it waits again | 0 |

With an `if`, C1 would pop from an empty list at t = 4.

## 6. Common mistakes

| Mistake | Fix |
|---|---|
| Assuming Hoare semantics ("after wake-up the state is true") | Always `while` or `wait_for`. |
| `notify()` when waiters differ | `notify_all()` or one condition per role. |
| Using `RLock` everywhere "to be safe" | Hides lock-order mistakes. Use `Lock`; use `RLock` only for deliberate re-entry. |
| Relying on the GIL | Lock around every read-modify-write. |
| Two different locks for one invariant | One lock per invariant. |
| Condition created on lock A, state guarded by lock B | The wait can miss changes. A condition and its state share one lock. |
| Notify outside the lock "for speed" | OSTEP's advice is to hold the lock while signalling. Python allows `notify` only when the lock is held. |

## 7. How it shows up in the interview

**Question files:** [M01-os-and-threading-mcqs](../../example-questions/M01-os-and-threading-mcqs.md), [E02-debug-buggy-concurrent-code](../../example-questions/E02-debug-buggy-concurrent-code.md), [A05-bounded-queue-and-thread-pool](../../example-questions/A05-bounded-queue-and-thread-pool.md), [A04-reader-writer-lock](../../example-questions/A04-reader-writer-lock.md).

The interviewer may ask: "Would this be different in Java or C?" Use the table above. The code shape is the same: lock, `while` check, wait, notify. Syntax and names differ. **At the start, ask which classes are allowed** (Rubrik's doc says libraries are not allowed; use the basic thread construct).

### OA-style MCQs

**Q1.** Which semantics does Python's `Condition` use?
A) Hoare  B) Mesa  C) neither  D) it depends on the GIL
**Answer: B.** A woken thread must re-check its predicate.

**Q2.** `with cond: cond.wait()` is called by a thread holding an `RLock` twice (via a nested `with`). While it waits:
A) other threads cannot take the lock  B) the lock is fully released  C) only one level is released  D) it raises
**Answer: B.** `wait` releases all levels and restores them.

**Q3.** `counter += 1` on a shared int in CPython is:
A) atomic because of the GIL  B) not atomic: several bytecodes  C) atomic only for ints  D) atomic with `notify`
**Answer: B.**

**Q4.** Producer notifies after each `put`. Eight identical consumers wait. Best call?
A) `notify()`  B) `notify_all()` always  C) `wait()`  D) none
**Answer: A.** One item feeds one consumer, all consumers have the same predicate. (`notify_all` is also correct, just more wake-ups.)

**Q5.** Which is a monitor in the OSTEP appendix sense?
A) any lock  B) an object with automatic mutual exclusion on its methods plus condition variables  C) a profiler  D) a semaphore
**Answer: B.**

### Likely follow-ups

- "What does `wait()` do with the lock?" Releases it, sleeps, re-takes it before returning.
- "Can `notify()` wake nobody?" Yes, if nobody waits. The signal is not remembered. That is why we keep a state variable.
- "Why `notify_all` on close or shutdown?" Every waiter must see the new state.
- "Java's `synchronized` vs Python's `with lock`?" Same mutual exclusion. Java ties the lock to the object and releases at block end. Python makes the lock a separate object. (Java side is general knowledge, see star note.)
- "Is `Lock` fair?" No promise. Lesson [03](03-locks.md) shows a FIFO ticket version.

## 8. Say it like this

> "In Python I use `Lock` for mutual exclusion and `Condition` to wait for a predicate. Python conditions use Mesa semantics, so after I wake up I check the predicate again, in a `while` loop. I use `notify` when one waiter can proceed and everyone waits for the same thing. I use `notify_all` when predicates differ, on close, or when one change may release several threads. The GIL does not make my read-modify-write atomic: `count += 1` is load, add, store. So I put it under a lock. In Java this is `synchronized` plus `wait` and `notifyAll`; in C it is `pthread_mutex` and `pthread_cond`. The shape is the same."
