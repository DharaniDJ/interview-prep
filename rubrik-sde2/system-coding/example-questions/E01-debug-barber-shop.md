# E01 - Debug the barber shop (165 lines, 7 planted bugs)

This is the debugging round. You get a long concurrent program that is broken. You find the bugs, fix them, and leave the code **compiling and running**. Source for the shape of the round: the SDE2 research pack, section 7 (E1): a barber shop of about 170-180 lines with shared chairs and tools. One reported candidate found 3-4 bugs, at least one was left, and a deadlock on shutdown left 3 of 21 customers stuck. Section 9 of the pack lists "debugging round not left compiling and running" as a reported rejection reason.

The program below is **my own (invented) drill**, not the interviewer's code. It has the same shape: shared chairs, shared tools, 21 customers, a shutdown. The pack says the real program is about 170-180 lines; mine is 165 lines when buggy and 169 when fixed. Ask the interviewer which classes you may use. This drill uses only `threading.Thread`, `Lock`, `Condition`, `deque` and `time`.

A shorter drill with one bug: [E03-debug-deadlock-two-locks](E03-debug-deadlock-two-locks.md). Related: [A05-bounded-queue-and-thread-pool](A05-bounded-queue-and-thread-pool.md), [A08-submit-work-block-until-complete](A08-submit-work-block-until-complete.md), [E02-debug-buggy-concurrent-code](E02-debug-buggy-concurrent-code.md), [M01-os-and-threading-mcqs](M01-os-and-threading-mcqs.md), [00-index](00-index.md).
Lessons: [05-condition-variables](../lessons/2-concurrency/05-condition-variables.md), [07-concurrency-bugs-and-deadlock](../lessons/2-concurrency/07-concurrency-bugs-and-deadlock.md), [03-locks](../lessons/2-concurrency/03-locks.md), [12-thread-pools-and-shutdown](../lessons/2-concurrency/12-thread-pools-and-shutdown.md).

## 1. What the interviewer tests

| They watch | What good looks like |
|---|---|
| Can you read code you did not write | You run it first, then read it top to bottom once |
| Do you know the usual concurrency bugs | You name each bug by type: race, lost wakeup, deadlock, leak |
| Do you reason, not guess | You walk one bad interleaving (thread A does X, then thread B does Y) |
| Do you keep the code working | One small edit, then re-run. Never five edits at once |
| Do you finish | Every customer done, every thread joined, program exits |

The GIL does **not** make multi-step updates atomic. `n = self.served; self.served = n + 1` is two steps. A thread switch can happen between them. Say this out loud in the round. (In my runs of CPython 3.12.9 a plain `box.n += 1` never lost an update, but a read, a call and a write did: see script 3 in [M01-os-and-threading-mcqs](M01-os-and-threading-mcqs.md). The language does not promise either.)

## 2. How to hunt bugs in unfamiliar concurrent code (under time pressure)

Brute force first. This is what most people do: read every line and fix whatever looks odd. It is slow, and it finds style problems, not the bugs that stop the program.

Thought process. A concurrent bug is always one of a few kinds. So do not read for "anything wrong". Read for each kind, one at a time.

1. **Run it first, with a time limit.** `perl -e 'alarm shift; exec @ARGV' 60 python3 -u prog.py`. A hang is a symptom too. Note what it prints and how it ends.
2. **Write the goal in one line.** Here: every customer finishes, every thread joins, the program exits.
3. **Make a list of shared data and its lock.** For each variable touched by 2+ threads, write what lock guards it. A variable with no lock is a suspect.
4. **Scan for 7 smells**, in this order:
   - A shared counter or flag changed outside a lock (race).
   - `wait()` inside `if`, or `wait()` with no flag to check (lost wakeup, wrong wakeup).
   - `acquire()` with no matching `release()` in a `finally` (leak on exception).
   - `notify()` where `notify_all()` is needed, or notify missing on a state change (sleepers never wake).
   - `join()` or a blocking call while holding a lock (deadlock).
   - Two locks taken in different orders (deadlock). See [E03-debug-deadlock-two-locks](E03-debug-deadlock-two-locks.md).
   - A thread started and never stopped or joined (leak).
5. **Use the tools.** If it hangs, print every thread's stack: `python3 -u -c "import faulthandler,runpy; faulthandler.dump_traceback_later(8, exit=True); runpy.run_path('prog.py', run_name='__main__')"`. This is standard library. See the example in section 4.
6. **Fix one bug. Re-run. Fix the next.** Bugs hide each other (see the stage table in section 4). A hang from bug 5 can hide bug 2.
7. **Write the test that proves the goal** (all customers finish, all threads join) and keep it as the last thing you run.

Better approach: the 7-smell scan plus "one fix, one re-run". Time: scanning 165 lines takes 5-8 minutes. Space: nothing extra, you only keep a list.

Honest note about the drill: bugs 2, 3, 4 and the lock leak in 1 are timing bugs. In real code they show up rarely. I added short sleeps (`time.sleep(0.001)` in `finish`, `time.sleep(0.001)` in `customer`) and `notify_all` in `arrive` to widen the windows, so every bug shows up in my runs (counts in section 4). Real interviewer code will not give you that help, so you find these bugs by reading.

## 3. The buggy program

Try it yourself first: set a timer for 20 minutes and do not read section 4.

```python
"""Barber shop, BUGGY version.

3 barbers, 3 waiting chairs, 2 shared tools (scissors). 21 customers.
A customer who finds all chairs full leaves. A barber sleeps when nobody waits.
Goal: every customer finishes, every thread joins.
"""
import threading
import time
from collections import deque

NUM_CUSTOMERS = 21
# this customer asks for a style the shop cannot cut
BAD_CUSTOMER = 1


class Ticket:
    """One ticket per seated customer. The barber signals it when done."""

    def __init__(self, cid):
        self.cid = cid
        self.cond = threading.Condition()
        self.done = False
        self.ok = True


class Shop:
    def __init__(self, chairs, tool_count):
        self.chairs = chairs
        self.waiting = deque()
        self.lock = threading.Lock()
        self.not_empty = threading.Condition(self.lock)
        self.tools = [threading.Lock() for _ in range(tool_count)]
        self.closed = False
        self.served = 0
        self.failed = 0
        self.turned_away = 0
        self.barbers = []
        self.reporter = None

    def start(self, barber_count):
        """Start the barbers and the status reporter."""
        for i in range(barber_count):
            b = threading.Thread(target=self.barber_loop, args=(i,))
            self.barbers.append(b)
            b.start()
        self.reporter = threading.Thread(target=self.report_loop)
        self.reporter.start()

    def arrive(self, ticket):
        """A customer walks in. Return True if a chair was free."""
        with self.lock:
            if len(self.waiting) >= self.chairs:
                self.turned_away += 1
                return False
            self.waiting.append(ticket)
            self.not_empty.notify_all()
            return True

    def barber_loop(self, bid):
        """Each barber: take a waiting customer, cut, repeat."""
        while True:
            with self.lock:
                if not self.waiting and not self.closed:
                    self.not_empty.wait()
                if self.closed and not self.waiting:
                    return
                ticket = self.waiting.popleft()
            self.cut(ticket)
            self.finish(ticket, True)

    def cut(self, ticket):
        """Take one of the shared tools and cut the hair."""
        tool = self.tools[ticket.cid % len(self.tools)]
        tool.acquire()
        self.snip(ticket.cid)
        tool.release()

    def snip(self, cid):
        if cid == BAD_CUSTOMER:
            raise ValueError("unknown style")
        time.sleep(0.01)

    def finish(self, ticket, ok):
        """Count the customer and wake them up."""
        # a thread switch can land between the read and the write;
        # the sleep stands in for that switch
        if ok:
            n = self.served
            time.sleep(0.001)
            self.served = n + 1
        else:
            n = self.failed
            time.sleep(0.001)
            self.failed = n + 1
        with ticket.cond:
            ticket.done = True
            ticket.ok = ok
            ticket.cond.notify()

    def report_loop(self):
        """Print a status line whenever the numbers change."""
        last = None
        while True:
            time.sleep(0.05)
            with self.lock:
                now = (len(self.waiting), self.served, self.failed)
            if now != last:
                print("status: waiting, served, failed =", now)
                last = now

    def shutdown(self):
        """Close the shop and wait for the barbers to go home."""
        with self.lock:
            self.closed = True
            for b in self.barbers:
                b.join()


def customer(shop, cid, outcomes):
    ticket = Ticket(cid)
    if not shop.arrive(ticket):
        outcomes[cid] = "left"
        return
    # the customer hangs up the coat before sitting down
    time.sleep(0.001)
    with ticket.cond:
        ticket.cond.wait()
    outcomes[cid] = "served" if ticket.ok else "failed"


def run_day(limit_seconds):
    shop = Shop(chairs=3, tool_count=2)
    shop.start(barber_count=3)
    outcomes = [None] * NUM_CUSTOMERS
    threads = []
    for cid in range(NUM_CUSTOMERS):
        t = threading.Thread(target=customer, args=(shop, cid, outcomes))
        threads.append(t)
        t.start()
        # first 9 arrive together, the rest trickle in
        if cid >= 8:
            time.sleep(0.004)
    deadline = time.monotonic() + limit_seconds
    for t in threads:
        t.join(max(0.0, deadline - time.monotonic()))
    return shop, threads, outcomes


if __name__ == "__main__":
    shop, threads, outcomes = run_day(limit_seconds=5)
    stuck = [i for i, t in enumerate(threads) if t.is_alive()]
    print("stuck customers:", stuck)
    print("outcomes:", outcomes)
    print("counters: served", shop.served, "failed", shop.failed,
          "turned away", shop.turned_away)
    assert not stuck, "customers still waiting"
    assert None not in outcomes
    assert shop.served == outcomes.count("served"), "served counter wrong"
    assert shop.failed == outcomes.count("failed")
    assert shop.turned_away == outcomes.count("left")
    assert shop.served + shop.failed + shop.turned_away == NUM_CUSTOMERS
    shop.shutdown()
    # only the main thread may be left
    assert threading.active_count() == 1, threading.enumerate()
    print("OK")
```

### Test run (buggy)

Command: `perl -e 'alarm shift; exec @ARGV' 60 python3 -u buggy.py`. I ran it 10 times. 0 of 10 printed `OK`. 10 of 10 ended with `AssertionError: customers still waiting`. A `ValueError: unknown style` traceback from a barber thread showed in 10 of 10 runs, and an `IndexError` traceback from a barber thread in 6 of 10. The assertion error does not end the process: the barber threads are still running, so the alarm kills it (exit code 142 in the shell). One run (paths shortened):

```text
Exception in thread Thread-3 (barber_loop):
Traceback (most recent call last):
  File "threading.py", line 1075, in _bootstrap_inner
    self.run()
  File "threading.py", line 1012, in run
    self._target(*self._args, **self._kwargs)
  File "/Users/nvchinta/.kiro/crew/scratch/3a210f73/g1/buggy.py", line 68, in barber_loop
    self.cut(ticket)
  File "/Users/nvchinta/.kiro/crew/scratch/3a210f73/g1/buggy.py", line 75, in cut
    self.snip(ticket.cid)
  File "/Users/nvchinta/.kiro/crew/scratch/3a210f73/g1/buggy.py", line 80, in snip
    raise ValueError("unknown style")
ValueError: unknown style
stuck customers: [1, 3, 5, 11, 13, 16]
outcomes: ['served', None, 'served', None, 'served', None, 'left', 'left', 'left', 'left', 'left', None, 'left', None, 'left', 'left', None, 'left', 'left', 'left', 'left
counters: served 3 failed 0 turned away 12
Traceback (most recent call last):
  File "/Users/nvchinta/.kiro/crew/scratch/3a210f73/g1/buggy.py", line 156, in <module>
    assert not stuck, "customers still waiting"
           ^^^^^^^^^
AssertionError: customers still waiting
```

## 4. The bugs: symptom and fix

Line numbers are for the buggy block above. The "Fires" column comes from a one-bug program for each row: the buggy program with every other bug fixed, run 10 times (alarm 60 s).

| # | Where (line) | Bug | Symptom | Fires (10 runs) | Fix |
|---|---|---|---|---|---|
| 1 | 68, 74-76 | `tool.acquire()` / `release()` with no `finally`, and `cut` is not wrapped. `snip` raises `ValueError`. The tool lock is never released, and the barber thread dies | `ValueError` traceback from `barber_loop`; customer 1 never finishes | 10 of 10 (traceback and stuck customer) | `with tool:` and `try/except ValueError` around `cut`, then `finish(ticket, False)` |
| 2 | 63, 56 | `if` instead of `while` before `wait()`. `arrive` uses `notify_all()`, so several barbers wake for one customer. The slow ones call `popleft()` on an empty deque | `IndexError: pop from an empty deque` in a barber thread. The run can still end `OK`, because the other barbers carry on: 10 of 10 runs ended `OK` | 10 of 10 (traceback) | `while not self.waiting and not self.closed:`. With `while`, `notify_all` is safe, and the fixed program uses plain `notify()` |
| 3 | 127 | Lost wakeup. `finish` sets `ticket.done` and notifies, but the customer calls `wait()` and never checks the flag. If the barber is done before the customer waits (the failed haircut is instant), the signal is lost | `AssertionError: customers still waiting`, customer 1 stuck | 10 of 10 | `wait_for(lambda: ticket.done)` |
| 4 | 88-94 | Counter race on **both** `served` and `failed`. Read, sleep, write, with no lock. Two barbers can both read 11 and both write 12. (`failed` can only be shown to race with 2 or more failing customers; this program has one) | `AssertionError: served counter wrong` | 9 of 10 | `with self.lock:` and `+= 1` inside |
| 5 | 116 (in `shutdown`) | `shutdown` holds `self.lock` while it calls `b.join()`. A barber that wakes needs `self.lock` to leave `wait()`, so it can never finish | Counters print, then no `OK`. The alarm kills it | 10 of 10 (hang) | Set `closed` under the lock, release, then join |
| 6 | 111-116 | Barbers asleep in `wait()` are never woken when the shop closes | `join` waits forever, the alarm kills it | 10 of 10 (hang) | `self.not_empty.notify_all()` when closing |
| 7 | 46, 100 | The reporter thread loops forever, and nobody stops or joins it | `AssertionError: [<_MainThread ...>, <Thread ... (report_loop)>]` | 10 of 10 | A `closing` condition: the reporter waits with `wait_for(closed, timeout=0.05)`; `shutdown` notifies and joins it |

Bugs 5 and 6 look the same when you run them: both hang after the counters print. In bug 5 the barbers are woken but cannot take the lock. In bug 6 they are never woken. You need both fixes.

### Fix in small steps (re-run after each)

Each row applies one more fix on top of the previous ones and runs the program 10 times. The second column lists the first failing check of each run.

| Fixed so far | First failure in 10 runs |
|---|---|
| nothing (the buggy program) | 10 x customers still waiting |
| 1 | 8 x no assert: hang at shutdown, killed by the alarm; 1 x customers still waiting; 1 x served counter wrong |
| 1, 2 | 6 x served counter wrong; 4 x customers still waiting |
| 1, 2, 3 | 8 x served counter wrong; 2 x no assert: hang at shutdown, killed by the alarm |
| 1 to 4 | 10 x no assert: hang at shutdown, killed by the alarm |
| 1 to 5 | 10 x no assert: hang at shutdown, killed by the alarm |
| 1 to 6 | 9 x a thread is left over; 1 x no assert: hang at shutdown, killed by the alarm |
| 1 to 7 (the fixed program) | 10 x OK |

Notice: after fix 1, 8 of 10 runs end in a hang at shutdown, and bug 3 (stuck customer) shows in only 1 of 10 runs, although it fires 10 of 10 alone. The sleep in the buggy `finish` (bug 4) delays the signal, so the customer usually reaches `wait()` first. One bug can hide another. Run bug 3 alone (row 3 above) to see it.

### See where threads are stuck

At the "1 to 4" stage the program hangs after printing its counters. `faulthandler` shows why. The main thread is in `join` inside `shutdown`. The three barbers sleep in `wait` inside `barber_loop`. The reporter is waiting for the lock that the main thread holds. So the main thread holds the lock and waits for the barbers (bug 5), and the barbers sleep with nobody to wake them (bug 6).

Line numbers in this output belong to the stage file, not to the buggy block. Command: `python3 -u -c "import faulthandler,runpy; faulthandler.dump_traceback_later(8, exit=True); runpy.run_path('stage4.py', run_name='__main__')"`

```text
stuck customers: []
counters: served 13 failed 1 turned away 7
Timeout (0:00:08)!
Thread 0x<id> (most recent call first):
  File "stage4.py", line 103 in report_loop

Thread 0x<id> (most recent call first):
  File "stage4.py", line 64 in barber_loop

Thread 0x<id> (most recent call first):
  File "stage4.py", line 64 in barber_loop

Thread 0x<id> (most recent call first):
  File "stage4.py", line 64 in barber_loop

Thread 0x<id> (most recent call first):
  File "stage4.py", line 114 in shutdown
  File "stage4.py", line 160 in <module>
```

## 5. The fixed program

```python
"""Barber shop, FIXED version.

3 barbers, 3 waiting chairs, 2 shared tools (scissors). 21 customers.
A customer who finds all chairs full leaves. A barber sleeps when nobody waits.
Goal: every customer finishes, every thread joins.
"""
import threading
import time
from collections import deque

NUM_CUSTOMERS = 21
# this customer asks for a style the shop cannot cut
BAD_CUSTOMER = 1


class Ticket:
    """One ticket per seated customer. The barber signals it when done."""

    def __init__(self, cid):
        self.cid = cid
        self.cond = threading.Condition()
        self.done = False
        self.ok = True


class Shop:
    def __init__(self, chairs, tool_count):
        self.chairs = chairs
        self.waiting = deque()
        self.lock = threading.Lock()
        self.not_empty = threading.Condition(self.lock)
        self.closing = threading.Condition(self.lock)
        self.tools = [threading.Lock() for _ in range(tool_count)]
        self.closed = False
        self.served = 0
        self.failed = 0
        self.turned_away = 0
        self.barbers = []
        self.reporter = None

    def start(self, barber_count):
        """Start the barbers and the status reporter."""
        for i in range(barber_count):
            b = threading.Thread(target=self.barber_loop, args=(i,))
            self.barbers.append(b)
            b.start()
        self.reporter = threading.Thread(target=self.report_loop)
        self.reporter.start()

    def arrive(self, ticket):
        """A customer walks in. Return True if a chair was free."""
        with self.lock:
            if len(self.waiting) >= self.chairs:
                self.turned_away += 1
                return False
            self.waiting.append(ticket)
            self.not_empty.notify()
            return True

    def barber_loop(self, bid):
        """Each barber: take a waiting customer, cut, repeat."""
        while True:
            with self.lock:
                while not self.waiting and not self.closed:
                    self.not_empty.wait()
                if self.closed and not self.waiting:
                    return
                ticket = self.waiting.popleft()
            try:
                self.cut(ticket)
            except ValueError:
                self.finish(ticket, False)
            else:
                self.finish(ticket, True)

    def cut(self, ticket):
        """Take one of the shared tools and cut the hair."""
        tool = self.tools[ticket.cid % len(self.tools)]
        with tool:
            self.snip(ticket.cid)

    def snip(self, cid):
        if cid == BAD_CUSTOMER:
            raise ValueError("unknown style")
        time.sleep(0.01)

    def finish(self, ticket, ok):
        """Count the customer and wake them up."""
        with self.lock:
            if ok:
                self.served += 1
            else:
                self.failed += 1
        with ticket.cond:
            ticket.done = True
            ticket.ok = ok
            ticket.cond.notify()

    def report_loop(self):
        """Print a status line whenever the numbers change."""
        last = None
        while True:
            with self.lock:
                # wake up early when the shop closes
                if self.closing.wait_for(lambda: self.closed, timeout=0.05):
                    return
                now = (len(self.waiting), self.served, self.failed)
            if now != last:
                print("status: waiting, served, failed =", now)
                last = now

    def shutdown(self):
        """Close the shop and wait for the barbers to go home."""
        with self.lock:
            self.closed = True
            self.not_empty.notify_all()
            self.closing.notify_all()
        for b in self.barbers:
            b.join()
        self.reporter.join()


def customer(shop, cid, outcomes):
    ticket = Ticket(cid)
    if not shop.arrive(ticket):
        outcomes[cid] = "left"
        return
    # the customer hangs up the coat before sitting down
    time.sleep(0.001)
    with ticket.cond:
        ticket.cond.wait_for(lambda: ticket.done)
    outcomes[cid] = "served" if ticket.ok else "failed"


def run_day(limit_seconds):
    shop = Shop(chairs=3, tool_count=2)
    shop.start(barber_count=3)
    outcomes = [None] * NUM_CUSTOMERS
    threads = []
    for cid in range(NUM_CUSTOMERS):
        t = threading.Thread(target=customer, args=(shop, cid, outcomes))
        threads.append(t)
        t.start()
        # first 9 arrive together, the rest trickle in
        if cid >= 8:
            time.sleep(0.004)
    deadline = time.monotonic() + limit_seconds
    for t in threads:
        t.join(max(0.0, deadline - time.monotonic()))
    return shop, threads, outcomes


if __name__ == "__main__":
    shop, threads, outcomes = run_day(limit_seconds=5)
    stuck = [i for i, t in enumerate(threads) if t.is_alive()]
    print("stuck customers:", stuck)
    print("outcomes:", outcomes)
    print("counters: served", shop.served, "failed", shop.failed,
          "turned away", shop.turned_away)
    assert not stuck, "customers still waiting"
    assert None not in outcomes
    assert shop.served == outcomes.count("served"), "served counter wrong"
    assert shop.failed == outcomes.count("failed")
    assert shop.turned_away == outcomes.count("left")
    assert shop.served + shop.failed + shop.turned_away == NUM_CUSTOMERS
    shop.shutdown()
    # only the main thread may be left
    assert threading.active_count() == 1, threading.enumerate()
    print("OK")
```

### Test run (fixed)

The test is the `__main__` block. It checks four things: no customer is stuck, every customer has an outcome, the counters match the outcomes (served + failed + left = 21), and only the main thread is left at the end. I ran the fixed program 10 times: 10 of 10 printed `OK`. One run:

```text
stuck customers: []
outcomes: ['served', 'failed', 'served', 'served', 'served', 'served', 'served', 'left', 'left', 'left', 'served', 'served', 'left', 'served', 'served', 'served', 'left',
counters: served 15 failed 1 turned away 5
OK
```

How many customers "left" (chairs full) changes from run to run. The test only checks that the numbers add up to 21.

Complexity: each operation (`arrive`, take a customer, `finish`) is O(1). Space is O(chairs + customers). Shortcut: `outcomes[cid]` is written by one thread per index, so it needs no lock; if two threads wrote the same index you would need one.

## 6. Present your debugging in the round, minute by minute (50 minutes)

| Minute | Do | Say |
|---|---|---|
| 0-3 | Ask: which classes are allowed? What is the expected behavior? Can I run it? | "Before I touch it, I want to run it and see how it fails." |
| 3-6 | Run it with a time limit. Note the output and how it ends | "It does not exit, and some customers never finish. So there is a crash and a shutdown problem." |
| 6-14 | Read once. Write the shared-data list and the 7 smells you see | "I see a counter with no lock, a wait in an `if`, and an acquire with no finally." |
| 14-18 | Tell the interviewer your list and the order you will fix it | "I will fix the crash first, because it hides the others." |
| 18-40 | Fix one, run, fix the next. Say the bad interleaving for each | "Thread A reads 11, thread B reads 11, both write 12. One count is lost." |
| 40-46 | Run the test: all customers done, all threads joined | "Every customer has an outcome, and only the main thread is left." |
| 46-50 | Summarize what you fixed. Say what you would still check | "The failed counter has the same flaw, and I fixed it too." |

## 7. Common mistakes

- Fixing five things, then running once. If it breaks, you do not know which edit did it.
- Leaving a syntax error or a missing name. The pack reports a candidate who fixed the deadlock but the code no longer compiled, and time ran out. Run after every edit.
- Putting `time.sleep` in to "fix" a race. Sleep hides a race, it does not fix it.
- Using `notify()` where several kinds of waiter share one condition.
- Fixing the symptom ("add a try/except") and not the cause (the tool lock leak).
- Joining threads while holding the lock they need.
- Forgetting the shutdown path. The pack's example left 3 of 21 customers stuck on shutdown.
- Fixing `served` and forgetting `failed`.
- Changing the function names or the API when the interviewer did not ask.

## 8. Say it like this

"First I run the program with a time limit, so a hang does not stop me. It does not exit, and some customers never finish. So I have at least one crash and one shutdown problem.

If it hangs, I print every thread's stack with `faulthandler`: `python3 -u -c "import faulthandler,runpy; faulthandler.dump_traceback_later(8, exit=True); runpy.run_path('prog.py', run_name='__main__')"`. That shows who waits where.

Then I read it once and list the shared data and the lock for each. The `served` and `failed` counters have no lock. I see a `wait` inside an `if`. I see `acquire` with no `finally`, a `join` inside `with self.lock`, and a reporter thread that never stops.

I will fix the crash first, because it hides the others. The haircut raises, the tool lock is never released, and the barber thread dies. I use `with tool:` and catch the error, so the customer is marked failed and the barber keeps working. I run again.

Next, the customer waits without checking the `done` flag. If the barber finishes first, the wakeup is lost. I use `wait_for` on the flag. I run again.

Then the counters. The GIL does not make `read, then write` atomic. I put both under the lock.

Last, shutdown. I set `closed` under the lock, call `notify_all`, release the lock, and then join. I also stop and join the reporter.

At the end I run the test. Every customer has an outcome, the counters add up to 21, and only the main thread is left."
