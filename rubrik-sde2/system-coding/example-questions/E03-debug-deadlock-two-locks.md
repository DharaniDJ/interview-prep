# E03 - Debug a deadlock between two locks (80 lines, 15 minutes)

A short debugging drill. One bug only: two threads take the same two locks in opposite order. It is the deadlock that the pack's E2 story is about: one candidate fixed the deadlock, but then the code no longer compiled and time ran out (pack, section 7, E2, and the rejection table in section 9). So this drill trains two things: read a deadlock from a `faulthandler` dump, and fix it in one small step that still compiles and runs.

The program is my own (invented) drill, not the interviewer's code. It uses only `threading.Thread` and `threading.Lock`. Ask the interviewer which classes are allowed.

Same sections as the longer drills: [E01-debug-barber-shop](E01-debug-barber-shop.md) (7 bugs, 50 minutes) and [E02-debug-buggy-concurrent-code](E02-debug-buggy-concurrent-code.md) (6 bugs, 50 minutes). Quiz questions on the same ideas: [M01-os-and-threading-mcqs](M01-os-and-threading-mcqs.md) (Q24 to Q27b). Related: [00-index](00-index.md).
Lessons: [07-concurrency-bugs-and-deadlock](../lessons/2-concurrency/07-concurrency-bugs-and-deadlock.md), [03-locks](../lessons/2-concurrency/03-locks.md).

## 1. What the interviewer tests

| They watch | What good looks like |
|---|---|
| Can you see a deadlock, not guess | You get every thread's stack and read where each one waits |
| Do you know why it happens | You name the four conditions and say which one you break |
| Is your fix small and safe | One change, then compile, run, and run again |
| Do you see the traps | A plain `Lock` is not re-entrant, so `transfer(a, a)` would hang |

The GIL does **not** prevent deadlock. It only makes one thread run Python code at a time. Two threads can still wait for each other forever.

## 2. How to hunt a deadlock (5 steps)

Brute force: stare at the code until you see it. It works for 80 lines, and fails for 800.

Thought process: a deadlock means every stuck thread waits for something that another stuck thread holds. So find the waiting points first.

1. **Run it with a time limit.** `perl -e 'alarm shift; exec @ARGV' 60 python3 buggy.py`. A hang is the symptom.
2. **Get every thread's stack.** Python's standard `faulthandler` does this. The program calls `faulthandler.dump_traceback_later(3, exit=True)`: after 3 seconds it prints all stacks and exits. No extra install.
3. **Read where each thread waits.** Here two threads wait on the same source line, `with dst.lock`. The main thread waits in `join`. The main thread is only waiting for them.
4. **Draw the wait-for picture.** Thread X holds lock A and wants lock B. Thread Y holds B and wants A. That is a circle.
5. **Break the circle with a rule, not a sleep.** Always take locks in one fixed order.

Better approach: steps 2 to 5, about 10 minutes. Time: reading is O(lines). Space: nothing extra.

The four conditions for a deadlock (OSTEP, threads-bugs chapter, which I opened): mutual exclusion, hold-and-wait, no preemption, circular wait. If one is missing, no deadlock. Lock ordering removes circular wait. See also [M01-os-and-threading-mcqs](M01-os-and-threading-mcqs.md) Q24 and Q25.

## 3. The buggy program

Set a 10 minute timer and try it yourself before reading section 4.

```python
"""Bank transfers, BUGGY version.

Two accounts, each with its own lock. Two threads move money in opposite
directions. Goal: both threads finish, the total money never changes.
"""
import faulthandler
import threading
import time


class Account:
    def __init__(self, acc_id, balance):
        self.acc_id = acc_id
        self.balance = balance
        # guards balance of this one account
        self.lock = threading.Lock()


class History:
    """Keeps a list of finished transfers."""

    def __init__(self):
        self.entries = []
        # guards the entries list only
        self.lock = threading.Lock()

    def record(self, src, dst, amount):
        with self.lock:
            self.entries.append((src.acc_id, dst.acc_id, amount))


# one shared history for the whole bank
HISTORY = History()


def transfer(src, dst, amount):
    """Move amount from src to dst. Return False if src is too poor."""
    with src.lock:
        # some work between the two locks (a log write, a check); the sleep stands in for it
        time.sleep(0.001)
        with dst.lock:
            if src.balance < amount:
                return False
            src.balance -= amount
            dst.balance += amount
            # the history lock is always taken last, after the account locks
            HISTORY.record(src, dst, amount)
            return True


def mover(src, dst, times, results):
    ok = 0
    for _ in range(times):
        if transfer(src, dst, 1):
            ok += 1
    results.append(ok)


if __name__ == "__main__":
    # if the program is stuck for 3 s, print every thread's stack and exit
    faulthandler.dump_traceback_later(3, exit=True)
    a = Account(0, 1000)
    b = Account(1, 1000)
    results = []
    threads = [
        threading.Thread(target=mover, args=(a, b, 200, results), name="a-to-b"),
        threading.Thread(target=mover, args=(b, a, 200, results), name="b-to-a"),
    ]
    for t in threads:
        t.start()
    for t in threads:
        t.join()
    faulthandler.cancel_dump_traceback_later()
    # each side moved 200 units, so both balances are back at 1000
    assert results == [200, 200], results
    assert a.balance + b.balance == 2000
    assert a.balance == 1000 and b.balance == 1000
    assert len(HISTORY.entries) == 400
    assert threading.active_count() == 1
    print("OK")
```

### Test run (buggy)

Command: `perl -e 'alarm shift; exec @ARGV' 60 python3 buggy.py`. I ran it 10 times. 10 of 10 printed the dump below after 3 s and exited with code 1. None of the 10 printed `OK`. (The dump below is from one run; paths are shortened.)

```text
Timeout (0:00:03)!
Thread 0x<id> (most recent call first):
  File "/Users/nvchinta/.kiro/crew/scratch/3a210f73/g1/buggy.py", line 41 in transfer
  File "/Users/nvchinta/.kiro/crew/scratch/3a210f73/g1/buggy.py", line 54 in mover
  File "threading.py", line 1012 in run
  File "threading.py", line 1075 in _bootstrap_inner
  File "threading.py", line 1032 in _bootstrap

Thread 0x<id> (most recent call first):
  File "/Users/nvchinta/.kiro/crew/scratch/3a210f73/g1/buggy.py", line 41 in transfer
  File "/Users/nvchinta/.kiro/crew/scratch/3a210f73/g1/buggy.py", line 54 in mover
  File "threading.py", line 1012 in run
  File "threading.py", line 1075 in _bootstrap_inner
  File "threading.py", line 1032 in _bootstrap

Thread 0x<id> (most recent call first):
  File "threading.py", line 1169 in _wait_for_tstate_lock
  File "threading.py", line 1149 in join
  File "/Users/nvchinta/.kiro/crew/scratch/3a210f73/g1/buggy.py", line 72 in <module>
```

How to read it:

| Dump line | Meaning |
|---|---|
| Two threads at `buggy.py", line 41 in transfer` | both are waiting for `dst.lock` (line 41) |
| Each of them is inside `with src.lock` (line 38) | so each one already holds its own `src` lock |
| The third thread in `join` (main) | main just waits for the two movers |

The dump does not print thread names or lock owners. You get the picture by reading lines 38 and 41: one thread has A and wants B, the other has B and wants A.

```text
a-to-b thread:  holds A  --wants-->  B
b-to-a thread:  holds B  --wants-->  A      (a circle: nobody can move)
```

## 4. The bug: symptom and fix

| # | Where (line) | Bug | Symptom | Fires | Fix |
|---|---|---|---|---|---|
| 1 | 38, 41 | `transfer` takes `src.lock`, then `dst.lock`. A transfer from A to B and one from B to A take them in opposite order. The sleep at line 40 stands in for real work between the two locks and makes the bad timing likely | Program never finishes. `faulthandler` prints two threads waiting at line 41 | 10 of 10 runs | Take the lock of the account with the lower `acc_id` first, in both directions |

### Tempting wrong fix: remove the sleep

The sleep is not the bug. I removed it and ran the program 10 times: it printed `OK` 10 of 10 times. That does **not** show the bug is gone. The two locks are still taken in opposite order, and the window is only smaller. A real program has real work between the locks (a log write, a slow call). [GUESS: with other timing or load, the no-sleep version can still hang; I did not find a failing run in 10.]

```python
"""Bank transfers, NO-SLEEP TEST version.

Two accounts, each with its own lock. Two threads move money in opposite
directions. Goal: both threads finish, the total money never changes.
"""
import faulthandler
import threading
import time


class Account:
    def __init__(self, acc_id, balance):
        self.acc_id = acc_id
        self.balance = balance
        # guards balance of this one account
        self.lock = threading.Lock()


class History:
    """Keeps a list of finished transfers."""

    def __init__(self):
        self.entries = []
        # guards the entries list only
        self.lock = threading.Lock()

    def record(self, src, dst, amount):
        with self.lock:
            self.entries.append((src.acc_id, dst.acc_id, amount))


# one shared history for the whole bank
HISTORY = History()


def transfer(src, dst, amount):
    """Move amount from src to dst. Return False if src is too poor."""
    with src.lock:
        with dst.lock:
            if src.balance < amount:
                return False
            src.balance -= amount
            dst.balance += amount
            # the history lock is always taken last, after the account locks
            HISTORY.record(src, dst, amount)
            return True


def mover(src, dst, times, results):
    ok = 0
    for _ in range(times):
        if transfer(src, dst, 1):
            ok += 1
    results.append(ok)


if __name__ == "__main__":
    # if the program is stuck for 3 s, print every thread's stack and exit
    faulthandler.dump_traceback_later(3, exit=True)
    a = Account(0, 1000)
    b = Account(1, 1000)
    results = []
    threads = [
        threading.Thread(target=mover, args=(a, b, 200, results), name="a-to-b"),
        threading.Thread(target=mover, args=(b, a, 200, results), name="b-to-a"),
    ]
    for t in threads:
        t.start()
    for t in threads:
        t.join()
    faulthandler.cancel_dump_traceback_later()
    # each side moved 200 units, so both balances are back at 1000
    assert results == [200, 200], results
    assert a.balance + b.balance == 2000
    assert a.balance == 1000 and b.balance == 1000
    assert len(HISTORY.entries) == 400
    assert threading.active_count() == 1
    print("OK")
```

#### Test run (no sleep)

10 of 10 runs printed `OK`. Treat that as luck, not as a fix.

### Fix in small steps (compile and run after each)

| Step | Change | Check |
|---|---|---|
| 1 | Add the order rule: `first, second = (src, dst) if src.acc_id < dst.acc_id else (dst, src)` | `python3 -m py_compile fixed.py` |
| 2 | Take `first.lock`, then `second.lock`, and keep the balance checks on `src` and `dst` as before | run it: `OK` |
| 3 | Guard `src is dst`: a plain `Lock` is not re-entrant, so locking the same account twice would block forever (a second `acquire` of one plain Lock timed out in my check) | run it again, 3 times |

Other fixes, and why I did not pick them:

| Option | Good | Bad |
|---|---|---|
| One global lock for all transfers | Very simple, no deadlock | Only one transfer at a time |
| `acquire(blocking=False)` on the second lock, release the first and retry | No fixed order needed | OSTEP warns this can livelock; add a short random delay |
| Lock ordering by id (chosen) | No deadlock, still parallel for different pairs | Everyone must follow the rule |

## 5. The fixed program

```python
"""Bank transfers, FIXED version.

Two accounts, each with its own lock. Two threads move money in opposite
directions. Goal: both threads finish, the total money never changes.
"""
import faulthandler
import threading
import time


class Account:
    def __init__(self, acc_id, balance):
        self.acc_id = acc_id
        self.balance = balance
        # guards balance of this one account
        self.lock = threading.Lock()


class History:
    """Keeps a list of finished transfers."""

    def __init__(self):
        self.entries = []
        # guards the entries list only
        self.lock = threading.Lock()

    def record(self, src, dst, amount):
        with self.lock:
            self.entries.append((src.acc_id, dst.acc_id, amount))


# one shared history for the whole bank
HISTORY = History()


def transfer(src, dst, amount):
    """Move amount from src to dst. Return False if src is too poor."""
    if src is dst:
        # a plain Lock is not re-entrant: taking it twice would block forever
        raise ValueError("cannot transfer to the same account")
    # always take the lock of the lower id first, whatever the direction
    first, second = (src, dst) if src.acc_id < dst.acc_id else (dst, src)
    with first.lock:
        with second.lock:
            if src.balance < amount:
                return False
            src.balance -= amount
            dst.balance += amount
            # the history lock is always taken last, after the account locks
            HISTORY.record(src, dst, amount)
            return True


def mover(src, dst, times, results):
    ok = 0
    for _ in range(times):
        if transfer(src, dst, 1):
            ok += 1
    results.append(ok)


if __name__ == "__main__":
    # if the program is stuck for 3 s, print every thread's stack and exit
    faulthandler.dump_traceback_later(3, exit=True)
    a = Account(0, 1000)
    b = Account(1, 1000)
    results = []
    threads = [
        threading.Thread(target=mover, args=(a, b, 200, results), name="a-to-b"),
        threading.Thread(target=mover, args=(b, a, 200, results), name="b-to-a"),
    ]
    for t in threads:
        t.start()
    for t in threads:
        t.join()
    faulthandler.cancel_dump_traceback_later()
    # each side moved 200 units, so both balances are back at 1000
    assert results == [200, 200], results
    assert a.balance + b.balance == 2000
    assert a.balance == 1000 and b.balance == 1000
    assert len(HISTORY.entries) == 400
    assert threading.active_count() == 1
    print("OK")
```

### Test run (fixed)

The `__main__` block checks: both movers finish, each moved 200 units, the total is still 2000, both balances are back at 1000, 400 history entries exist, and only the main thread is left. I ran it 10 times: 10 of 10 printed `OK`.

```text
OK
```

Complexity: a transfer is O(1). Space is O(number of transfers) for the history. The history lock is always taken last, after the account locks, so it can never be part of a circle.

## 6. Present your debugging in the round, minute by minute (15 minutes)

| Minute | Do | Say |
|---|---|---|
| 0-1 | Ask: allowed classes? Can I run it? | "I will run it first, with a time limit." |
| 1-3 | Run. It hangs. Add the 3 second stack dump if the code does not have it | "It hangs, so I want to see where each thread waits." |
| 3-6 | Read the dump and the two lines it points at | "Two threads wait at the same line. Each holds its own source lock." |
| 6-8 | Say the cause and the rule | "Opposite lock order. I will always lock the lower id first." |
| 8-11 | Make the change. Compile. Run. | "One change. Compile passes. It prints OK." |
| 11-14 | Run 3 more times. Check `src is dst` | "A plain Lock is not re-entrant, so I guard the same-account case." |
| 14-15 | Summarize | "Same two locks, opposite order. Fixed by one global order." |

## 7. Common mistakes

- Removing or shortening the sleep and calling it fixed.
- Adding a timeout to `acquire` and ignoring the failure. The transfer is then lost.
- Using one global lock without saying that it removes the parallelism.
- Forgetting `src is dst`.
- Changing the function name or the arguments of `transfer`.
- Leaving the file not runnable after the edit. The pack reports exactly this failure.

## 8. Say it like this

"I run the program with a time limit. It hangs. I need to see where each thread waits, so I use `faulthandler` to print all stacks after 3 seconds.

Two threads wait at the same line, `with dst.lock`. Each one is already inside `with src.lock`. So one thread holds A and wants B, and the other holds B and wants A. That is a circular wait.

The sleep is not the cause. It only makes the bad timing likely. If I removed it, the locks would still be taken in opposite order.

I will break the circle with one rule. Always take the lock of the lower account id first, in both directions. I make that one change, compile, and run it. Then I run it three more times. I also guard the case where source and destination are the same account, because a plain Lock is not re-entrant.

Other options are one global lock, which is simple but slow, and a trylock with back-off, which can livelock. I choose lock ordering."
