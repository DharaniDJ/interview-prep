# 07. Concurrency bugs and deadlock

**OSTEP chapter:** 32 [Common Concurrency Problems](https://pages.cs.wisc.edu/~remzi/OSTEP/threads-bugs.pdf) (code: [threads-bugs](https://github.com/remzi-arpacidusseau/ostep-code/tree/master/threads-bugs): `atomicity.c`, `atomicity_fixed.c`, `ordering.c`, `ordering_fixed.c`, `deadlock.c`; simulators: [threads-bugs homework](https://github.com/remzi-arpacidusseau/ostep-homework/tree/master/threads-bugs): `vector-deadlock.c`, `vector-global-order.c`, `vector-try-wait.c`, `vector-avoid-hold-and-wait.c`, `vector-nolock.c`).
**Prev:** [06-semaphores](06-semaphores.md) | **Next:** [08-event-based-concurrency](08-event-based-concurrency.md)

## 1. The idea in plain words

OSTEP (ch 32) studies real bugs from four big programs, using the paper by Lu et al. (the chapter's reference [L+08]):

| Application | Non-deadlock bugs | Deadlock bugs |
|---|---|---|
| MySQL | 14 | 9 |
| Apache | 13 | 4 |
| Mozilla | 41 | 16 |
| OpenOffice | 6 | 2 |
| **Total** | **74** | **31** |

That is **105** bugs. Most (74) are **not** deadlocks. The chapter says a large fraction (97%) of the non-deadlock bugs are either **atomicity violations** or **order violations**.

| Bug | Meaning | Fix |
|---|---|---|
| **Atomicity violation** | A group of steps that should be one unit is interrupted (check, then use). | Put the group in one critical section (a lock). |
| **Order violation** | B must run after A, but nothing enforces it. | Make the order explicit: a condition variable (or semaphore) and a state flag. |
| **Deadlock** | Threads wait for each other in a cycle; nobody moves. | Break one of the four conditions (below). |

Deadlock needs **all four** conditions (Coffman et al. 1971, cited in the chapter):

| Condition | Meaning | How to prevent |
|---|---|---|
| Mutual exclusion | Resource held by one thread at a time. | Lock-free structures (use atomic instructions, lesson [11](11-cas-lock-free-and-aba.md)). Hard in general. |
| Hold-and-wait | Holds a lock while waiting for another. | Take all locks at once under one global "prevention" lock. Costs concurrency. |
| No preemption | Locks cannot be taken away. | `trylock`: if you cannot get the second lock, release the first and retry. Beware **livelock**. |
| **Circular wait** | A cycle of waits. | **Lock ordering.** Always take locks in one global order. The cheapest and most used fix. |

Besides prevention, OSTEP also names **avoidance** (needs knowledge of all future lock needs; used in schedulers, rarely practical; the book's famous example is Dijkstra's **Banker's Algorithm**) and **detect and recover** (find the cycle, restart; used by some databases).

OSTEP's own tip on lock order: when a function takes two locks passed as arguments (like `transfer(a, b)`), order them by **lock address** (here: a unique id). Then `transfer(A,B)` and `transfer(B,A)` take the locks in the same order.

## 2. Real-life analogy

Two cars meet on a one-lane bridge from opposite ends. Each waits for the other to back up. That is deadlock. Fixes: a rule that says "north-bound gets the bridge first" (lock ordering), or "if blocked for 5 seconds, back up and try again" (trylock with backoff; if both back up at the same time and try again at the same time, that is livelock).

## 3. Diagram

```text
Deadlock (circular wait)           Fix: one global order

 T1 holds A, wants B                 T1: lock A, lock B
 T2 holds B, wants A                 T2: lock A, lock B   (smaller id first)
   T1 --wants--> B (T2)
   T2 --wants--> A (T1)              no cycle is possible
```

## 4. The OSTEP C idea in a few lines

Atomicity violation (MySQL):

```c
if (thd->proc_info) {                       // check
    fputs(thd->proc_info, ...);             // use  <- another thread sets proc_info = NULL in between
}
```

Order violation (Mozilla): thread 2 uses `mThread->State` before thread 1 has created `mThread`.

Deadlock: `T1: lock(L1); lock(L2)` and `T2: lock(L2); lock(L1)`.

## 5. Worked numbers

Dining philosophers with 5 forks, all take left first. The only schedule that deadlocks is the one where all 5 hold their left fork. There are many other schedules where it works. This is why deadlocks are rare in tests and common in production.

Wait-for graph: T1 -> T2, T2 -> T3, T3 -> T1 is a cycle of length 3, so those three are deadlocked. T1 -> T2, T2 -> T3 is not a cycle.

Money check: two accounts with 1,000 each; 100 transfers of 1 in each direction. After they all finish, the sum must still be 2,000 and each must be 1,000 again. The script asserts it.

## 6. Python demos

### Atomicity and order violations, scripted

File: `bugs.py`

```python
import threading


# --- Bug type 1: atomicity violation (OSTEP ch 32, MySQL example) -------------------------
# check-then-use on shared state, with no lock around BOTH steps.
class Proc:
    def __init__(self):
        self.info = {"text": "hello"}


class BuggyReader:
    def __init__(self, proc):
        self.proc = proc

    # thread 1: checks, then uses. Thread 2 can set info to None between the two lines.
    def length_buggy(self, between=lambda: None):
        if self.proc.info is not None:
            between()
            return len(self.proc.info["text"])
        return -1


class FixedReader:
    def __init__(self, proc):
        self.proc = proc
        # _lock guards proc.info for every reader and writer
        self.lock = threading.Lock()

    def length_fixed(self, between=lambda: None):
        with self.lock:
            if self.proc.info is not None:
                between()
                return len(self.proc.info["text"])
            return -1

    def clear(self):
        with self.lock:
            self.proc.info = None


# --- Bug type 2: order violation (OSTEP ch 32, Mozilla example) ---------------------------
# thread 2 uses a value that thread 1 has not set yet. Fix: make the order explicit with a condition.
class Ordered:
    def __init__(self):
        self._cond = threading.Condition()
        self._state = None

    def init(self):
        with self._cond:
            self._state = "ready"
            self._cond.notify_all()

    def use(self):
        with self._cond:
            while self._state is None:
                self._cond.wait()
            return self._state


def scripted_atomicity_bug():
    p = Proc()
    r = BuggyReader(p)

    # the "other thread" strikes exactly between check and use
    def strike():
        p.info = None

    try:
        r.length_buggy(between=strike)
    except TypeError:
        return True
    return False


if __name__ == "__main__":
    # the bad schedule, forced: check passes, then info becomes None, then use crashes
    assert scripted_atomicity_bug() is True
    # fixed version: the writer must wait for the lock, so the reader finishes first
    p = Proc(); fr = FixedReader(p)
    results = []

    def reader():
        results.append(fr.length_fixed(between=lambda: None))

    t = threading.Thread(target=reader); t.start(); t.join()
    fr.clear()
    assert results == [5] and fr.length_fixed() == -1

    # order violation fix: use() waits for init() whichever runs first
    o = Ordered()
    out = []
    t = threading.Thread(target=lambda: out.append(o.use()))
    t.start()
    o.init()
    t.join()
    assert out == ["ready"]
    print("ok")
```

Test run (`python3 bugs.py`, Python 3.12.9, exit code 0):

```text
ok
```

The `between` argument lets the test run the "other thread" at exactly the dangerous moment, so the bug shows every time.

### Deadlock: shown, prevented, detected

`deadlock_demo` uses two gates (conditions): first so both threads hold their first lock, then so neither lets go before both have tried. It uses a one-shot `acquire(blocking=False)`, so the script reports the deadlock and does not hang.

File: `deadlock.py`

```python
import random
import threading
import time


# Two accounts, two locks. transfer(a, b) takes a's lock then b's lock.
# If T1 does transfer(A,B) and T2 does transfer(B,A) at the same moment: circular wait.
class Acct:
    _ids = 0

    def __init__(self, bal):
        Acct._ids += 1
        self.id = Acct._ids
        # lock guards bal
        self.lock = threading.Lock()
        self.bal = bal


# Deadlock on purpose, made safe to run: a gate holds both threads until each has its first lock,
# and the second lock is a one-shot try so the script reports the deadlock and does not hang.
def deadlock_demo():
    a, b = Acct(100), Acct(100)
    gate = threading.Condition()
    st = {"have_first": 0, "tried": 0}
    result = {}

    def transfer(name, src, dst):
        with src.lock:
            with gate:
                st["have_first"] += 1
                gate.notify_all()
                while st["have_first"] < 2:
                    gate.wait()
            # try the second lock once, without waiting
            ok = dst.lock.acquire(blocking=False)
            result[name] = ok
            # second gate: nobody lets go of the first lock until both have tried
            with gate:
                st["tried"] += 1
                gate.notify_all()
                while st["tried"] < 2:
                    gate.wait()
            if ok:
                dst.lock.release()

    t1 = threading.Thread(target=transfer, args=("t1", a, b))
    t2 = threading.Thread(target=transfer, args=("t2", b, a))
    t1.start(); t2.start(); t1.join(); t2.join()
    return result


# Fix 1 (circular wait): one global order. Always lock the smaller id first.
def transfer_ordered(src, dst, amount):
    first, second = (src, dst) if src.id < dst.id else (dst, src)
    with first.lock:
        with second.lock:
            if src.bal < amount:
                return False
            src.bal -= amount
            dst.bal += amount
            return True


# Fix 2 (hold-and-wait / no preemption): try the second lock, and if you cannot get it, let go and retry.
# Watch out for livelock: both threads can back off and retry in step. A small random pause breaks the tie.
def transfer_trylock(src, dst, amount, max_tries=1000):
    for _ in range(max_tries):
        with src.lock:
            if dst.lock.acquire(blocking=False):
                try:
                    if src.bal < amount:
                        return False
                    src.bal -= amount
                    dst.bal += amount
                    return True
                finally:
                    dst.lock.release()
        # random pause so two threads do not retry in lock-step
        time.sleep(random.random() * 0.001)
    raise RuntimeError("gave up")


# A deadlock detector: find a cycle in the wait-for graph {thread: thread it waits for}.
def has_cycle(waits_for):
    for start in waits_for:
        seen = set()
        cur = start
        while cur in waits_for:
            if cur in seen:
                return True
            seen.add(cur)
            cur = waits_for[cur]
    return False


if __name__ == "__main__":
    r = deadlock_demo()
    print("deadlock demo:", r)
    assert r == {"t1": False, "t2": False}

    for fn in (transfer_ordered, transfer_trylock):
        a, b = Acct(1000), Acct(1000)
        ts = []
        for i in range(50):
            ts.append(threading.Thread(target=fn, args=(a, b, 1)))
            ts.append(threading.Thread(target=fn, args=(b, a, 1)))
        for t in ts: t.start()
        for t in ts: t.join()
        # money is conserved and nobody hung
        assert a.bal + b.bal == 2000 and a.bal == 1000
    assert has_cycle({"T1": "T2", "T2": "T1"}) is True
    assert has_cycle({"T1": "T2", "T2": "T3"}) is False
    print("ok")
```

Test run (`python3 deadlock.py`, Python 3.12.9, exit code 0):

```text
deadlock demo: {'t2': False, 't1': False}
ok
```

`transfer_trylock` releases the first lock when the second is busy. Two threads can keep doing this in step (**livelock**). The code now sleeps a random 0 to 1 ms after each failed round (`time.sleep(random.random() * 0.001)`) so two threads do not retry in step. The test passed here, but that is a probability, not a proof.

## 7. Common mistakes

| Mistake | Fix |
|---|---|
| Taking locks in different orders in different functions | Document one global order. Review every function that takes two locks. |
| Calling a callback or `join()` while holding a lock | The callee may want the same lock, or the joined thread may. Release first. |
| Holding a lock while waiting on a Condition for another lock | `wait` releases only its own lock, not the others. |
| Calling `lock.acquire()` twice on a non-reentrant lock | Self-deadlock. |
| Thinking "it never failed in testing" proves safety | Concurrency bugs depend on schedules. Reason about invariants. |
| Saying "deadlock" when the threads are just slow or starved | Starvation: someone could run but never gets the lock. Deadlock: nobody can ever run. |
| `sleep` to "fix" an order bug | It hides the bug. Use a condition. |

## 8. How it shows up in the interview

**Question files:** [E01-debug-barber-shop](../../example-questions/E01-debug-barber-shop.md), [E02-debug-buggy-concurrent-code](../../example-questions/E02-debug-buggy-concurrent-code.md), [A09-shared-playground-one-team](../../example-questions/A09-shared-playground-one-team.md), [A10-resource-allocation-facility](../../example-questions/A10-resource-allocation-facility.md), [M01-os-and-threading-mcqs](../../example-questions/M01-os-and-threading-mcqs.md).

The debugging round hands you buggy code and asks for a compiling, running fix in about 50 minutes. Use this routine: state the intended behaviour, name the invariant that is broken, walk one failing schedule, make the smallest fix, rerun the failing case and one normal case.

### OA-style MCQs

**Q1.** Which of the four deadlock conditions does "always lock in id order" remove?
A) mutual exclusion  B) hold-and-wait  C) no preemption  D) circular wait
**Answer: D.**

**Q2.** Check `if x is not None` then use `x.len()` with no lock. This is:
A) order violation  B) atomicity violation  C) deadlock  D) livelock
**Answer: B.**

**Q3.** Two threads both release a lock, back off for the same time, and retry together forever. This is:
A) deadlock  B) livelock  C) starvation only  D) a data race
**Answer: B.**

**Q4.** Per the Lu et al. study in OSTEP, which kind of concurrency bug is more common?
A) deadlock  B) non-deadlock  C) equal  D) order violations only
**Answer: B.** 74 non-deadlock against 31 deadlock.

**Q5.** A thread holds lock A and calls `t2.join()`. Thread t2 needs lock A. Result?
A) fine  B) deadlock  C) livelock  D) race
**Answer: B.**

### Likely follow-ups

- "Is this deadlock or starvation?" Say: deadlock means a cycle where nobody can proceed. Starvation means progress is possible but one thread never gets it.
- "How would you detect a deadlock at run time?" Build the wait-for graph, look for a cycle (`has_cycle` above). Or use timeouts on `acquire`.
- "Why is trylock-and-retry not a perfect fix?" It can livelock and can waste work.
- "Why not hold all locks all the time?" It kills concurrency.

## 9. Say it like this

> "I look for four things: check-then-use without a lock, an order that nothing enforces, locks taken in different orders, and a `wait` that is not in a `while` loop. For deadlock I name the four conditions and break the cheapest one, circular wait, by taking locks in one global order. For a bug I show one failing schedule, make the smallest fix, and rerun both the failing case and a normal case."
