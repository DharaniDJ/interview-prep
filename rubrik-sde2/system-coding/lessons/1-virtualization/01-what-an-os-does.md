# 01 What an OS does

**OSTEP chapters covered:** Preface, Ch 1 (A Dialogue on the Book), Ch 2 (Introduction to Operating Systems), Ch 3 (A Dialogue on Virtualization).
Sources opened: [preface.pdf](https://pages.cs.wisc.edu/~remzi/OSTEP/preface.pdf), [dialogue-threeeasy.pdf](https://pages.cs.wisc.edu/~remzi/OSTEP/dialogue-threeeasy.pdf), [intro.pdf](https://pages.cs.wisc.edu/~remzi/OSTEP/intro.pdf), [dialogue-virtualization.pdf](https://pages.cs.wisc.edu/~remzi/OSTEP/dialogue-virtualization.pdf).

Next lesson: [02-processes-and-process-api](02-processes-and-process-api.md). Index: [00-index](00-index.md).

---

## 1. The idea in plain words

An operating system (OS) is the program that sits between your programs and the hardware.

It does three jobs. OSTEP calls them the three easy pieces:

| Piece | Question it answers | Where in this folder |
|---|---|---|
| Virtualization | How can many programs share one CPU and one memory, and each feel alone? | lessons 01-17 in this folder (CPU: 01-07, memory: 08-17) |
| Concurrency | How do many things run at once and not break shared data? | [../2-concurrency/00-index](../2-concurrency/00-index.md) |
| Persistence | How does data stay on disk after a crash or power loss? | [../3-persistence/00-index](../3-persistence/00-index.md) |

**Virtualization** means: take one physical resource (CPU, memory, disk) and make many virtual copies. Each program sees its own copy.

The OS is also called a **resource manager**: it decides who gets the CPU, memory and disk, and for how long. The OS gives you **system calls** (OSTEP Ch 2 says a few hundred are available to applications) so you can ask it to do things. Because of that, the book says the OS is sometimes seen as a standard library.

## 2. Real-life analogy: the one peach

OSTEP Ch 3 uses a peach. There is one physical peach and many eaters. Most of the time an eater is napping. So you take the peach away, give it to someone else for a while, and every eater feels they have their own peach.

| Peach story | Computer |
|---|---|
| The one physical peach | One physical CPU (or one physical memory) |
| Each eater's own "virtual peach" | Each process's virtual CPU / virtual address space |
| An eater napping | A process waiting for disk or network |
| You, passing the peach around | The OS scheduler |

## 3. Diagram

```mermaid
flowchart TB
    subgraph U[User mode: your programs]
        P1[Process A]
        P2[Process B]
        P3[Process C]
    end
    subgraph K[Kernel mode: the OS]
        S[System call interface]
        V1[Virtualize CPU: scheduler]
        V2[Virtualize memory: address spaces]
        V3[Persistence: file system]
    end
    H[Hardware: CPU, RAM, disk, network]
    P1 --> S
    P2 --> S
    P3 --> S
    S --> V1
    S --> V2
    S --> V3
    V1 --> H
    V2 --> H
    V3 --> H
```

## 4. The OSTEP C ideas, in a few lines

OSTEP Ch 2 shows three small C programs. Here is what each one proves.

```c
// cpu.c idea: print a string, spin for one second, repeat forever
while (1) { Spin(1); printf("%s\n", str); }
```
Run `./cpu A & ./cpu B & ./cpu C &` on one CPU. All three print. The OS switches between them fast. That is **virtualizing the CPU**.

```c
// mem.c idea: malloc an int, print its address, then add 1 to it in a loop
int *p = malloc(sizeof(int));
printf("(%d) address pointed to by p: %p\n", getpid(), p);
```
Two copies print the **same address**, but each changes its own value. That is possible because each process has a private **virtual address space**. The book notes this only shows the same address if address-space randomization is turned off (footnote in Ch 2).

```c
// threads.c idea: two threads each do counter++ "loops" times
for (i = 0; i < loops; i++) counter++;
```
With loops = 1000 the answer is 2000. With loops = 100000 the book shows 143012 on one run and 137298 on the next, not 200000. This is the **concurrency** problem. The python demo below shows the same bug.

The OS also has design goals (Ch 2): **abstraction** (hide hard details), **high performance** (low overhead in time and space), **protection and isolation** (one bad program must not hurt others or the OS), **reliability** (the OS must run non-stop), and others the book lists: energy-efficiency, security, mobility.

## 5. Worked numbers

**A. Cost of crossing into the kernel.** A system call is more expensive than a normal function call, because the CPU changes mode. On this Mac (Python 3.12.9), the demo below measured about 27 ns for a plain Python call and about 155 ns for `os.getppid()` (a real system call) in the run pasted below. The ratio is roughly 5.7 times. An earlier run gave 26 and 147. These numbers change on every machine. OSTEP Ch 6 says old numbers were about 4 microseconds for a system call and 6 microseconds for a context switch in 1996 on a 200 MHz CPU, and modern systems are "sub-microsecond" on 2-3 GHz CPUs.

**B. The lost-update race.** Two threads each add 1, 2000 times. Correct total = 2 x 2000 = 4000.

| Run | Result | Why |
|---|---|---|
| No lock | 2000 in the run pasted below (2007 in an earlier run) | Both threads read the same old value and write back the same new value, so one add is lost |
| With a lock | 4000 | Only one thread does read-modify-write at a time |

The unsafe number changes from run to run. Only "less than or equal to 4000" is guaranteed. It is **usually** lower, not always: a lucky run can lose nothing and still print 4000, which is why the script asserts only the upper bound.

**C. CPU share.** One CPU, three CPU-bound processes, equal turns: each gets 1/3 = 33.3 percent of CPU time.

## 6. Runnable demos

All three scripts are Python 3.12 and self-contained. I ran each one with a 60 second time limit.

### Demo 1: private memory after fork (the "virtual peach")

Brute force idea: "if two programs share a variable, one change shows in both." Thought process: after `fork`, the child gets a copy of the address space, so a change in the child is not seen by the parent. Better approach: use a pipe to carry the child's value back, then compare.

Complexity: O(1) time and space for the demo itself.

```python
"""Each process gets its own 'virtual peach': memory is private after fork."""
import os


def run_child_that_changes(value):
    # pipe: child writes its final view of the number, parent reads it
    r, w = os.pipe()
    pid = os.fork()
    if pid == 0:
        # child: change my copy of the number, report it, leave at once
        os.close(r)
        value[0] += 100
        os.write(w, str(value[0]).encode())
        os._exit(0)
    # parent: close the unused write end, read the child's answer, reap it
    os.close(w)
    child_view = int(os.read(r, 64).decode())
    os.close(r)
    os.waitpid(pid, 0)
    return child_view


if __name__ == "__main__":
    # one shared-looking list, but fork gives each process its own copy
    x = [1]
    child_view = run_child_that_changes(x)
    print("child saw", child_view, "| parent still sees", x[0])
    # the child changed its copy only
    assert child_view == 101
    assert x[0] == 1
    print("OK: private memory per process")
```

Test run:

```text
child saw 101 | parent still sees 1
OK: private memory per process
```

### Demo 2: the Chapter 2 counter bug

Brute force: two threads do `counter += 1` with no lock. Thought process: `counter += 1` is **three** steps (read, add, write). The GIL (Global Interpreter Lock) in CPython protects the interpreter's own data, but it does **not** make a multi-step update atomic. Another thread can run between the steps. Better approach: put the whole read-modify-write inside one lock. The lock guards `box[0]`.

I used `time.sleep(0)` between the read and the write to give the other thread a chance to run, so the bug **usually** shows. It is not guaranteed: a run can get lucky, and that is why the assert checks only `unsafe <= 2 * LOOPS`. Complexity: O(n) time for n increments, O(1) space.

**Interviewer note:** ask which thread classes are allowed. This demo uses only `threading.Thread` and `threading.Lock`.

```python
"""The Chapter 2 counter, in Python: a multi-step update is not atomic, even with the GIL."""
import threading
import time

LOOPS = 2000


def bump_unsafe(box):
    # read, pause, write: another thread can slip in between the steps
    for _ in range(LOOPS):
        tmp = box[0]
        time.sleep(0)
        box[0] = tmp + 1


def bump_safe(box, lock):
    # the lock guards box[0]: the whole read-modify-write is one critical section
    for _ in range(LOOPS):
        with lock:
            tmp = box[0]
            time.sleep(0)
            box[0] = tmp + 1


def run(worker, *extra):
    box = [0]
    ts = [threading.Thread(target=worker, args=(box, *extra)) for _ in range(2)]
    for t in ts:
        t.start()
    for t in ts:
        t.join()
    return box[0]


if __name__ == "__main__":
    unsafe = run(bump_unsafe)
    safe = run(bump_safe, threading.Lock())
    print("expected", 2 * LOOPS, "| unsafe", unsafe, "| safe", safe)
    # lost updates can only lower the count, never raise it
    assert unsafe <= 2 * LOOPS
    # with the lock every update survives
    assert safe == 2 * LOOPS
    print("OK")
```

Test run:

```text
expected 4000 | unsafe 2016 | safe 4000
OK
```

### Demo 3: what a system call costs

```python
"""A system call crosses into the kernel; a plain function call does not. Measure both."""
import os
import time

N = 200_000


def plain():
    return 1


def per_call_ns(fn):
    # perf_counter has the best resolution for timing short work
    t0 = time.perf_counter()
    for _ in range(N):
        fn()
    return (time.perf_counter() - t0) / N * 1e9


if __name__ == "__main__":
    f = per_call_ns(plain)
    s = per_call_ns(os.getppid)
    print(f"plain call  ~{f:.0f} ns")
    print(f"getppid()   ~{s:.0f} ns")
    # numbers vary by machine, so only check they are real measurements
    assert f > 0 and s > 0
    print("OK (compare the two numbers by eye; do not assert the ratio)")
```

Test run:

```text
plain call  ~27 ns
getppid()   ~153 ns
OK (compare the two numbers by eye; do not assert the ratio)
```

## 7. Common mistakes

- Saying "the OS is just a library." It is a protected program that runs in kernel mode and manages shared resources.
- Saying "the GIL makes my Python code thread-safe." It does not. `x += 1` can lose updates.
- Timing with `time.time()` for short code. Use `time.perf_counter()` (see [07-time-keeping-and-clocks](07-time-keeping-and-clocks.md)).
- Asserting a speed ratio in a test. It changes across machines, so the test becomes flaky. The demo above only prints it.
- Forgetting that virtual means "an illusion built from a shared real thing", not "fake".

## 8. How it shows up in the interview

Rubrik's interview document lists "Systems & Operating Systems Concepts" and "Processes vs Threads, Concurrency & Synchronization, Memory Management, Scheduling, Time-Keeping" as focus areas for system coding, and says to read OSTEP. So expect short concept questions before or after the coding task.

Related question files: [M01-os-and-threading-mcqs](../../example-questions/M01-os-and-threading-mcqs.md), [E02-debug-buggy-concurrent-code](../../example-questions/E02-debug-buggy-concurrent-code.md).

### Practice MCQs

**Q1.** What does "virtualizing the CPU" mean?
A) Running the OS inside a VM. B) Making one CPU look like many virtual CPUs by time sharing. C) Adding more cores. D) Compiling code to bytecode.
**Answer: B.** The OS switches between processes fast, so each feels it has its own CPU.

**Q2.** Two processes print the same pointer value for a malloc'd variable, but add to it independently. Why does this work?
A) Both share one physical page. B) Each process has its own virtual address space mapped to different physical memory. C) The compiler renames variables. D) It is a bug.
**Answer: B.**

**Q3.** In CPython, two threads run `counter += 1` 1,000,000 times each with no lock. The final value is:
A) Always 2,000,000 because of the GIL. B) Always less than 2,000,000. C) At most 2,000,000 and may be less. D) Undefined behavior that crashes Python.
**Answer: C.** Lost updates only lower the number. Do not claim "always less": a given run may be exact by luck.

**Q4.** Which of these is NOT one of the three pieces in OSTEP?
A) Virtualization. B) Concurrency. C) Persistence. D) Compilation.
**Answer: D.**

**Q5.** Why is a system call slower than a function call?
A) It always touches the disk. B) The CPU must switch to kernel mode and back, and the kernel checks the request. C) Python is slow. D) It copies the whole program.
**Answer: B.**

### Likely follow-ups

- "Name three OS design goals." (abstraction, performance, protection/isolation, reliability.)
- "What is the difference between a process and a program?" (go to [02-processes-and-process-api](02-processes-and-process-api.md).)
- "Why can't user code just talk to the disk?" (protection; go to [03-limited-direct-execution-and-context-switch](03-limited-direct-execution-and-context-switch.md).)

## 9. Say it like this

> An operating system is a manager. It takes one CPU, one memory and one disk, and shares them between many programs. It does this by virtualization: each program gets a private view, like its own CPU and its own memory. The OS also has to keep programs safe from each other. That is protection. The second piece is concurrency: when threads share data, a step like `counter += 1` is really three steps, so we need a lock. Python's GIL does not fix that. The third piece is persistence: keeping data safe on disk.
