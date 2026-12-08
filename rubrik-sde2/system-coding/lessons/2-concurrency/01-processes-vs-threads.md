# 01. Processes vs threads (and the Python GIL)

**OSTEP chapters:** 25 [A Dialogue on Concurrency](https://pages.cs.wisc.edu/~remzi/OSTEP/dialogue-concurrency.pdf), 26 [Concurrency and Threads](https://pages.cs.wisc.edu/~remzi/OSTEP/threads-intro.pdf) (code: [threads-intro](https://github.com/remzi-arpacidusseau/ostep-code/tree/master/threads-intro), simulator: [threads-intro homework](https://github.com/remzi-arpacidusseau/ostep-homework/tree/master/threads-intro)).
**Prev:** [00-index](00-index.md) | **Next:** [02-threads-and-the-thread-api](02-threads-and-the-thread-api.md)

## 1. The idea in plain words

A **process** is a running program with its own private memory. A **thread** is one line of execution *inside* a process. Threads of the same process share the same memory (heap, globals) but each has its own stack and its own registers.

Why use threads? OSTEP gives two reasons:

1. **Parallelism**: split work across CPUs.
2. **Do not block on slow I/O**: while one thread waits for the disk or network, another thread keeps working.

The price: shared memory means threads can step on each other. That is the whole subject of this part of the pack.

## 2. Real-life analogy

A process is a **house**. A thread is a **person living in the house**.

- People in one house share the kitchen (shared memory). Two people can reach for the last egg at the same time (race condition).
- Each person has their own bedroom and phone (own stack and registers).
- Two houses (two processes) have walls. To pass a note you must use the mailbox (pipe, socket). Slow, but one house burning down does not burn the other.

## 3. Diagram

```text
 PROCESS A                         PROCESS B
+------------------------------+  +------------------------------+
| code | globals | heap        |  | code | globals | heap        |
|   (shared by A's threads)    |  |   (private to B)             |
| stack T1 | stack T2 | stack T3|  | stack T1                     |
| regs  T1 | regs  T2 | regs  T3|  | regs  T1                     |
+------------------------------+  +------------------------------+
        ^  threads talk by plain variables      ^
        +------- processes talk by pipe / socket / shared-memory ---+
```

## 4. Comparison table

| Question | Thread | Process |
|---|---|---|
| Memory | Shared heap and globals. Own stack. | Own address space (a copy after `fork`). |
| Cost to create | Small. No new address space. | Bigger. OS builds a new address space. |
| Context switch | Cheaper: same address space, so no address-space switch. [GUESS] exact numbers differ by OS and CPU; measure, do not quote. | More work: address space changes. |
| Isolation | None. One bad thread can corrupt all data or crash the whole process. | Strong. A crash stays inside the process. |
| Communication | Read and write shared variables. Needs locks. | Pipe, socket, shared memory, files. Needs copying or setup. |
| Bugs you get | Races, deadlocks. | Fewer shared-state bugs. More I/O-format bugs. |
| Use when | Tasks share lots of data; many I/O waits; low latency hand-off. | Need isolation or security; CPU-bound Python; run untrusted code. |

## 5. The OSTEP C idea in a few lines

OSTEP ch 26 starts two threads that each add 1 to a shared counter 10 million times. The right answer is 20,000,000. The real answer is smaller and different on every run.

The reason is that `counter = counter + 1` is three machine steps (the book shows x86 `mov`, `add`, `mov`):

```c
mov 0x8049a1c, %eax   // load counter into a register
add $0x1, %eax        // add 1
mov %eax, 0x8049a1c   // store it back
```

If the OS switches threads between the load and the store, one add is lost. This is a **race condition**. The three steps form a **critical section**. We need **mutual exclusion**: only one thread inside at a time. The book also calls the result **indeterminate**: it changes from run to run.

## 6. Worked numbers

Two threads, `counter = 50`. Each wants to add 1.

| Step | Thread 1 | Thread 2 | counter in memory |
|---|---|---|---|
| 1 | load (eax=50) | | 50 |
| 2 | add (eax=51) | | 50 |
| 3 | *switch* | load (eax=50) | 50 |
| 4 | | add (eax=51) | 50 |
| 5 | | store | 51 |
| 6 | store | | 51 |

Two increments, final value 51 instead of 52. One update is lost.

Scale: OSTEP's run adds 10,000,000 twice, so the target is 20,000,000. A run that ends at, say, 14,000,000 lost 6,000,000 updates (the exact number changes each run).

## 7. Python: threads, processes and the GIL

CPython (the normal Python) has a **Global Interpreter Lock (GIL)**. The Python docs say that in CPython, due to the GIL, only one thread can execute Python code at once ([threading docs](https://docs.python.org/3.12/library/threading.html)). The glossary says the GIL assures that only one thread executes Python bytecode at a time, which makes built-in types like `dict` safe against concurrent access ([glossary](https://docs.python.org/3.12/glossary.html)).

What that means for you:

| Work type | Threads in CPython | Why |
|---|---|---|
| CPU-bound pure Python | No speed-up. | One thread runs bytecode at a time. |
| I/O-bound (sleep, sockets, files) | Big speed-up. | A waiting thread releases the GIL. |
| Correctness | **Still need locks.** | The GIL can switch threads *between* bytecodes. `x += 1` is several bytecodes. |

The GIL does **not** make multi-step updates atomic. Lesson [09](09-monitors-and-python-mapping.md) shows the bytecode.

For CPU-bound work Python offers processes (`multiprocessing`). **In this prep pack and in the interview, build with `threading` only.** Ask the interviewer which classes are allowed. The Rubrik doc says libraries are not allowed and you use the basic thread construct.

### Demo A: the race, scripted and stressed

File: `race.py`

```python
import threading
import time


# A shared counter with NO lock. "value += 1" is read, add, write: three steps.
class UnsafeCounter:
    def __init__(self):
        self.value = 0

    def increment(self):
        # step 1: read
        tmp = self.value
        # time.sleep(0) hands the CPU to another thread, like a context switch
        time.sleep(0)
        # step 3: write back a value that may already be old
        self.value = tmp + 1


# Same counter, but the lock guards value. One thread at a time does read-add-write.
class SafeCounter:
    def __init__(self):
        # _lock guards _value
        self._lock = threading.Lock()
        self._value = 0

    def increment(self):
        with self._lock:
            tmp = self._value
            time.sleep(0)
            self._value = tmp + 1

    def get(self):
        with self._lock:
            return self._value


def hammer(counter, threads, loops):
    ts = [threading.Thread(target=lambda: [counter.increment() for _ in range(loops)])
          for _ in range(threads)]
    for t in ts:
        t.start()
    for t in ts:
        t.join()


# A scripted lost update: the "bad luck" schedule happens every time, not by chance.
def scripted_lost_update():
    c = UnsafeCounter()
    cond = threading.Condition()
    state = {"a_has_read": False, "b_done": False}
    seen = {}

    def thread_a():
        with cond:
            # A reads 0
            seen["a_read"] = c.value
            state["a_has_read"] = True
            cond.notify_all()
            # A is "descheduled" until B finishes
            while not state["b_done"]:
                cond.wait()
            c.value = seen["a_read"] + 1    # A writes 1, wiping B's update

    def thread_b():
        with cond:
            while not state["a_has_read"]:
                cond.wait()
            # B reads 0, writes 1
            c.value = c.value + 1
            state["b_done"] = True
            cond.notify_all()

    ta, tb = threading.Thread(target=thread_a), threading.Thread(target=thread_b)
    ta.start(); tb.start(); ta.join(); tb.join()
    return c.value


if __name__ == "__main__":
    # scripted schedule: two increments, final value is 1, not 2
    assert scripted_lost_update() == 1
    print("scripted: 2 increments gave 1")

    unsafe = UnsafeCounter()
    hammer(unsafe, 4, 500)
    print("unsafe  : expected 2000, got", unsafe.value)
    # It can only be at most the right answer. It is almost always less.
    assert unsafe.value <= 2000

    safe = SafeCounter()
    hammer(safe, 4, 500)
    print("safe    : expected 2000, got", safe.get())
    assert safe.get() == 2000
    print("ok")
```

Test run (`python3 race.py`, Python 3.12.9, exit code 0):

```text
scripted: 2 increments gave 1
unsafe  : expected 2000, got 585
safe    : expected 2000, got 2000
ok
```

Read the output: the *scripted* schedule loses an update every time. The stress run shows the same bug by chance (the number printed is from this run; yours will differ).

### Demo B: processes do not share memory

`os.fork` is only here to show isolation. Do not use it in the interview.

File: `fork_isolation.py`

```python
import os
import threading

# Process: the child gets its own copy of memory. A change in the child is invisible to the parent.
# Thread: both threads see the same variable.
# (os.fork is for teaching here. In the interview you will use threads.)

shared = {"n": 0}


def thread_demo():
    def work():
        shared["n"] = 42
    t = threading.Thread(target=work)
    t.start()
    t.join()
    return shared["n"]


def process_demo():
    shared["n"] = 0
    # a pipe is the way the child talks back: communication needs a channel
    r, w = os.pipe()
    pid = os.fork()
    if pid == 0:
        # child process: change its own copy, then send the value through the pipe
        shared["n"] = 42
        os.write(w, str(shared["n"]).encode())
        os._exit(0)
    os.waitpid(pid, 0)
    os.close(w)
    from_child = int(os.read(r, 16).decode())
    os.close(r)
    return shared["n"], from_child


if __name__ == "__main__":
    # thread changed the shared variable
    assert thread_demo() == 42
    parent_view, child_view = process_demo()
    print("thread  : parent sees", 42)
    print("process : parent sees", parent_view, "| child said", child_view)
    # process did NOT change the parent's memory; only the pipe carried the value
    assert parent_view == 0 and child_view == 42
    print("ok")
```

Test run (`python3 fork_isolation.py`, Python 3.12.9, exit code 0):

```text
thread  : parent sees 42
process : parent sees 0 | child said 42
ok
```

### Demo C: the GIL, measured

File: `gil_demo.py`

```python
import threading
import time


# CPU work: pure Python loop. The GIL lets one thread run Python bytecode at a time.
def burn(n):
    total = 0
    for i in range(n):
        total += i
    return total


# I/O-like work: sleeping releases the GIL, so sleepers overlap.
def nap(seconds):
    time.sleep(seconds)


def run_threads(fn, args_list):
    ts = [threading.Thread(target=fn, args=a) for a in args_list]
    start = time.monotonic()
    for t in ts:
        t.start()
    for t in ts:
        t.join()
    return time.monotonic() - start


if __name__ == "__main__":
    N = 2_000_000
    # CPU-bound: one after another
    s = time.monotonic()
    for _ in range(4):
        burn(N)
    seq = time.monotonic() - s
    # CPU-bound: 4 threads. Expect about the same, not 4x faster.
    par = run_threads(burn, [(N,)] * 4)
    print(f"cpu  : sequential {seq:.2f}s, 4 threads {par:.2f}s (no big speed-up expected)")

    # I/O-bound: 8 sleeps of 0.2s. Sequential would be 1.6s.
    io = run_threads(nap, [(0.2,)] * 8)
    print(f"sleep: 8 x 0.2s in threads took {io:.2f}s (sequential would be 1.6s)")
    # sleeping threads overlap, so this must be far below 1.6s
    assert io < 1.0
    # no assert on the CPU timing: it changes with machine load and with free-threaded builds
    print("ok")
```

Test run (`python3 gil_demo.py`, Python 3.12.9, exit code 0):

```text
cpu  : sequential 0.22s, 4 threads 0.20s (no big speed-up expected)
sleep: 8 x 0.2s in threads took 0.21s (sequential would be 1.6s)
ok
```

The timings depend on the machine and on its load, so the script only asserts the one safe thing: sleeping threads overlap (8 sleeps of 0.2 s finish in far less than 1.6 s). It prints the CPU timings and does **not** assert them. An earlier version asserted that 4 CPU threads are not 2x faster; it failed when the machine was busy (and it would fail on a free-threaded Python build). Rule for all your tests: **do not assert on timing numbers; assert on state and behaviour.** The timings in the printout are from this one run.

## 8. Common mistakes

| Mistake | Why it is wrong |
|---|---|
| "The GIL makes my code thread-safe." | It protects the interpreter's own data. Your read-check-write steps can still interleave. |
| "Use more threads for CPU-bound Python." | No gain under the GIL. |
| Sharing a list between threads and "just appending". | A single `append` is fine in CPython, but `if x not in l: l.append(x)` is two steps. |
| Starting threads and not joining them. | Program may exit early, results may be missing, errors are hidden. |
| Saying "processes are always slower". | They cost more to start and talk, but give isolation and true parallel CPU work. |

## 9. How it shows up in the interview

**Question files:** [M01-os-and-threading-mcqs](../../example-questions/M01-os-and-threading-mcqs.md), [E02-debug-buggy-concurrent-code](../../example-questions/E02-debug-buggy-concurrent-code.md), [S00-request-counter-by-ip-time-window](../../example-questions/S00-request-counter-by-ip-time-window.md). Resume side: [22-your-multithreading-experience](../../../behavioral/22-your-multithreading-experience.md).

### OA-style MCQs

**Q1.** Two threads of one process each do `n += 1` on a shared global 1,000 times, no lock. The final `n` is:
A) always 2000  B) at most 2000, can be less  C) at least 2000  D) always 1000
**Answer: B.** Lost updates only lower the count. (In CPython the same holds: the GIL does not make `+=` atomic.)

**Q2.** Which is shared between threads of the same process?
A) stack  B) registers  C) heap  D) program counter
**Answer: C.** Each thread has its own stack, registers and program counter.

**Q3.** A Python program resizes 100 images (pure Python loops). Which gives the best speed-up in CPython?
A) 8 threads  B) 8 processes  C) 1 thread with a bigger lock  D) 8 threads with `notify_all`
**Answer: B.** CPU-bound pure Python is limited by the GIL. Processes have separate GILs.

**Q4.** A crawler waits on the network 95% of the time. Threads help because:
A) the GIL is released while waiting for I/O  B) threads are free  C) Python removes the GIL  D) the OS runs them on separate cores always
**Answer: A.**

**Q5.** A critical section is:
A) code that crashes  B) code that touches shared state and must not run in two threads at once  C) code in the kernel  D) code with a loop
**Answer: B.**

### Likely follow-ups

- "Why is a context switch between threads cheaper than between processes?" (same address space; no change of address translation, see [VM lessons](../1-virtualization/08-address-spaces-and-memory-api.md))
- "Give me a case for processes over threads." (isolation, security, crash containment, CPU-bound Python)
- "If the GIL exists, why do we still need a lock?" (answer with the 6-step table above)
- "What is the difference between a race condition and a data race?" Say: a race condition is a wrong result that depends on timing. A data race is two threads touching the same memory without ordering, at least one writing. A program can have one without the other. Books use these two words in slightly different ways, so say which meaning you use.

## 10. Say it like this

> "A process has its own memory. Threads inside a process share memory, but each has its own stack. Shared memory is fast and easy, but it means races. For example `counter += 1` is load, add, store. If a switch happens between load and store, I lose an update. So I put the whole read-modify-write in one critical section with a lock. In CPython the GIL lets only one thread run Python bytecode at a time, so threads do not speed up CPU-bound code. But the GIL can still switch between bytecodes, so I still need locks. Before I start, I will ask which classes I may use. I will assume `threading.Thread`, `Lock` and `Condition`."
