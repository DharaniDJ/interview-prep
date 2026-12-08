# 06 Multi-CPU scheduling (and the CPU virtualization wrap-up)

**OSTEP chapters covered:** Ch 10 (Multiprocessor Scheduling, an "advanced" chapter), Ch 11 (Summary Dialogue on CPU Virtualization).
Sources opened: [cpu-sched-multi.pdf](https://pages.cs.wisc.edu/~remzi/OSTEP/cpu-sched-multi.pdf), [cpu-dialogue.pdf](https://pages.cs.wisc.edu/~remzi/OSTEP/cpu-dialogue.pdf). Simulator read and run: `multi.py` (ostep-homework, `cpu-sched-multi`).

Previous: [05-mlfq-lottery-stride](05-mlfq-lottery-stride.md). Next: [07-time-keeping-and-clocks](07-time-keeping-and-clocks.md).

---

## 1. The idea in plain words

Up to now we had one CPU. Modern machines have many CPUs (cores). New problems appear:

1. **Caches.** Each CPU has a small, fast cache. It keeps copies of memory. If CPU 1 changes a value, CPU 2's copy is old. **Cache coherence** is the hardware answer: for example **bus snooping**, where each cache watches memory updates and invalidates or updates its own copy.
2. **Synchronization.** Even with coherent caches, a shared data structure (like a linked list that two CPUs delete from) needs a **lock**. Without it you can double-free or lose items.
3. **Cache affinity.** A process that ran on CPU 0 has built up state in CPU 0's cache. It runs faster there next time. A good scheduler tries to keep a process on the same CPU.

Two designs:

| Design | What it is | Good | Bad |
|---|---|---|---|
| **SQMS** (single-queue multiprocessor scheduling) | One shared queue; every CPU takes the next job | Simple, easy to balance | **Lock contention** on the one queue, so it does not scale. **Poor affinity**: jobs bounce between CPUs. You can add an affinity rule (keep most jobs where they were and move just one), which gets complex |
| **MQMS** (multi-queue) | One queue per CPU. Each new job goes to one queue | Scales (locks are per queue). Good affinity | **Load imbalance**: if one queue empties, that CPU idles or one job gets double CPU |

Fixing imbalance: **migration**. When a job finishes, move a job. If the imbalance is "1 job vs 2 jobs", one move is not enough; you need **continuous migration** (keep swapping). **Work stealing**: a queue that is low on work peeks at another queue and steals one or more jobs if that queue looks fuller. The catch: if you peek too often, you burn time and hurt scalability; if you peek rarely, you get imbalance.

**Real Linux schedulers** (Ch 10): the **O(1) scheduler** (priority-based, like MLFQ, with a focus on interactivity), **CFS** (deterministic proportional share, like stride), and **BFS** (a single-queue, proportional-share approach based on Earliest Eligible Virtual Deadline First, EEVDF). The book says both O(1) and CFS use multiple queues and BFS uses a single queue. That shows the debate between the two designs is still open.

## 2. Real-life analogy

A supermarket with 4 checkouts.

- **SQMS** = one long snake queue. Whoever is first goes to any free till. It is fair, but everyone fights at the head of the queue (lock contention). Also each customer uses a different till each time (no affinity).
- **MQMS** = a separate line at each till. No fighting at the head. But if till 1's line empties while till 2 has ten people, till 1 sits idle. A cashier from till 1 coming to "steal" customers from till 2 is work stealing.

## 3. Diagram

```mermaid
flowchart LR
    subgraph SQMS
        QQ[Shared queue: A B C D E] --> C0[CPU 0]
        QQ --> C1[CPU 1]
        QQ --> C2[CPU 2]
        QQ --> C3[CPU 3]
    end
```

```mermaid
flowchart LR
    subgraph MQMS
        Q0[Queue 0: A C] --> P0[CPU 0]
        Q1[Queue 1: B D] --> P1[CPU 1]
    end
    Q1 -. work stealing .-> Q0
```

Schedule with 5 jobs on 4 CPUs under SQMS (each row is one CPU, columns are ticks; from my simulator):

```text
CPU 0  A E D C B
CPU 1  B A E D C
CPU 2  C B A E D
CPU 3  D C B A E
```

Every job moves to a different CPU each tick: no affinity.

## 4. The OSTEP idea, in a few lines

```c
// list delete without a lock: two CPUs can both free the same node
int List_Pop() {
    node_t *tmp = head;     // CPU 1 and CPU 2 both read head
    int value = head->value;
    head = head->next;      // both move head
    free(tmp);              // double free
    return value;
}
// fix: lock(&m) at the start, unlock(&m) at the end
```

Cache coherence (book summary): when CPU 1 writes, others must not keep stale copies. Caches **snoop** the bus and either invalidate or update their copy. Details and performance traps (false sharing) are in [16-cpu-caches-locality-false-sharing](16-cpu-caches-locality-false-sharing.md).

## 5. Worked numbers

### SQMS affinity (my simulator)

5 jobs on 4 CPUs, 5 ticks: 20 job-runs in total. Each job's first run has no earlier CPU, so 15 runs can be compared with an earlier run. All **15** ran on a different CPU than the job's previous run. Result: no affinity at all.

### MQMS without imbalance

4 jobs on 2 CPUs: queue 0 = A, C; queue 1 = B, D. Schedule over 12 ticks: CPU 0 runs `ACACACACACAC`, CPU 1 runs `BDBDBDBDBDBD`. Moves = 0. Each job always uses the same CPU: perfect affinity. Each gets 50 percent of one CPU = 6 of 12 ticks.

### Load imbalance (the book's example, simulated)

Same setup, but C is short (2 ticks). After C finishes, queue 0 holds only A. 60 ticks:

| Policy | A ticks | B ticks | D ticks | Migrations |
|---|---|---|---|---|
| MQMS, no stealing | 58 | 30 | 30 | 0 |
| MQMS, work stealing | 39 | 40 | 39 | 55 |

Without stealing, A gets **about twice** the CPU of B and D (58 vs 30). That matches the book's text. With stealing, the three jobs get about 2/3 of a CPU each (40 of 60), but it costs **55 migrations in 60 ticks**, which is the "continuous migration" cost: cache state is lost each time.

Ideal share: 3 jobs on 2 CPUs = 2 / 3 = 66.7 percent each = 40 ticks of 60.

### The OSTEP simulator

I ran `python3 multi.py -n 2 -j 3 -c`. It printed per-CPU utilization of 100 percent for CPU 0 and 65 percent for CPU 1, with warm-cache time of 0 and 5 respectively, for the default seed and settings. In that tool, a job runs faster when the cache is warm. I only quote the shape (one CPU idle part of the time), not the exact numbers, because they come from random jobs.

## 6. Runnable demo: SQMS vs MQMS vs work stealing

Brute force: run each policy by hand on paper, tick by tick. Thought process: model each policy as "where is the queue, and who picks next." Count two things: **CPU ticks per job** (fairness) and **moves** (jobs on a different CPU than last time, i.e. affinity loss). Better approach: one function per design, with a `steal` flag. Complexity: O(T x C) time for T ticks and C CPUs, O(n) space. Single-threaded simulation: no locks are needed here, because the lock cost is the thing we only describe, not run.

```python
"""Multi-CPU scheduling (OSTEP ch 10): a single shared queue (SQMS) vs one queue per CPU (MQMS),
plus work stealing. Round robin, quantum = 1 tick. Jobs are long, so nobody finishes unless noted."""
from collections import deque


def sqms(jobs, cpus, ticks):
    """One global queue. Each tick every CPU takes the head job and runs it for one tick."""
    left = dict(jobs)
    q = deque(n for n, _ in jobs)
    where = {c: [] for c in range(cpus)}
    last_cpu, moves = {}, 0
    for _ in range(ticks):
        running = []
        for c in range(cpus):
            if not q:
                where[c].append(".")
                continue
            n = q.popleft()
            where[c].append(n)
            if n in last_cpu and last_cpu[n] != c:
                moves += 1             # job ran on a different CPU than last time: cache goes cold
            last_cpu[n] = c
            left[n] -= 1
            running.append(n)
        for n in running:
            if left[n] > 0:
                q.append(n)
    return {c: "".join(v) for c, v in where.items()}, moves


def mqms(jobs, assign, ticks, steal=False):
    """One queue per CPU. `assign` maps job -> CPU. With steal=True an under-loaded CPU takes a job."""
    cpus = max(assign.values()) + 1
    qs = [deque() for _ in range(cpus)]
    left = dict(jobs)
    for n, _ in jobs:
        qs[assign[n]].append(n)
    where = {c: [] for c in range(cpus)}
    last_cpu, moves = {}, 0
    for _ in range(ticks):
        if steal:
            # a CPU with fewer jobs peeks at the busiest queue and steals one job if that queue is longer
            for c in range(cpus):
                busiest = max(range(cpus), key=lambda k: len(qs[k]))
                if busiest != c and len(qs[busiest]) > len(qs[c]):
                    qs[c].append(qs[busiest].pop())
                    # one steal per tick, or two CPUs would steal the same job back and forth
                    break
        ran = []
        for c in range(cpus):
            if not qs[c]:
                where[c].append(".")
                continue
            n = qs[c].popleft()
            where[c].append(n)
            if n in last_cpu and last_cpu[n] != c:
                moves += 1
            last_cpu[n] = c
            left[n] -= 1
            ran.append((c, n))
        for c, n in ran:
            if left[n] > 0:
                qs[c].append(n)
    return {c: "".join(v) for c, v in where.items()}, moves


if __name__ == "__main__":
    jobs = [("A", 10_000), ("B", 10_000), ("C", 10_000), ("D", 10_000), ("E", 10_000)]
    sched, moves = sqms(jobs, 4, 5)
    print("SQMS, 5 jobs on 4 CPUs (each row is one CPU):")
    for c, row in sched.items():
        print(" CPU", c, row)
    print(" jobs that changed CPU:", moves)
    # with one shared queue, jobs keep hopping between CPUs: no cache affinity
    assert moves > 0

    four = [("A", 10_000), ("B", 10_000), ("C", 10_000), ("D", 10_000)]
    assign = {"A": 0, "C": 0, "B": 1, "D": 1}
    sched, moves = mqms(four, assign, 12)
    print("MQMS, 4 jobs on 2 CPUs:", sched, "moves:", moves)
    # each job stays on its own CPU: affinity is perfect
    assert moves == 0
    assert sched[0] == "AC" * 6 and sched[1] == "BD" * 6

    # Load imbalance: C finishes after 2 ticks of its own. Then A is alone on CPU 0.
    jobs2 = [("A", 10_000), ("B", 10_000), ("C", 2), ("D", 10_000)]
    sched, _ = mqms(jobs2, assign, 60)
    shares = {n: sum(row.count(n) for row in sched.values()) for n in "ABD"}
    print("no stealing, CPU ticks in 60:", shares)
    # A gets a whole CPU (58 of 60: it shared CPU 0 with C for 2 ticks); B and D split CPU 1
    assert shares["A"] == 58 and shares["B"] == 30 and shares["D"] == 30

    sched, moves = mqms(jobs2, assign, 60, steal=True)
    shares2 = {n: sum(row.count(n) for row in sched.values()) for n in "ABD"}
    print("with stealing, CPU ticks in 60:", shares2, "| moves:", moves)
    # stealing evens the shares (3 jobs on 2 CPUs: about 40 ticks each) but costs migrations
    assert max(shares2.values()) - min(shares2.values()) < max(shares.values()) - min(shares.values())
    assert moves > 0
    print("OK")
```

Test run:

```text
SQMS, 5 jobs on 4 CPUs (each row is one CPU):
 CPU 0 AEDCB
 CPU 1 BAEDC
 CPU 2 CBAED
 CPU 3 DCBAE
 jobs that changed CPU: 15
MQMS, 4 jobs on 2 CPUs: {0: 'ACACACACACAC', 1: 'BDBDBDBDBDBD'} moves: 0
no stealing, CPU ticks in 60: {'A': 58, 'B': 30, 'D': 30}
with stealing, CPU ticks in 60: {'A': 39, 'B': 40, 'D': 39} | moves: 55
OK
```

### NUMA in five lines

1. On a big server there are several CPU sockets. Each socket has memory wired close to it.
2. **NUMA** means non-uniform memory access: a CPU reads its own socket's memory faster than the memory on another socket.
3. So affinity has two parts: stay on the same CPU (warm cache) **and** stay near your memory.
4. A scheduler that moves a thread to another socket may leave its data behind, and every read gets slower.
5. NUMA is an extra reason to prefer per-CPU queues (MQMS) and to limit migration.

[GUESS: all five lines are general knowledge. The OSTEP chapter I read (Ch 10) does not use the word NUMA; I searched its text for it and found nothing. Treat the lines as my summary, not a quote.]

### Demo 2: CPU affinity from Python

You can ask the OS to keep a process on chosen CPUs. On Linux the system call is `sched_setaffinity(2)`, "set and get a thread's CPU affinity mask" ([man7 page](https://man7.org/linux/man-pages/man2/sched_setaffinity.2.html), opened for this lesson). Python wraps it as `os.sched_setaffinity(pid, mask)`: "Restrict the process with PID pid (or the current process if zero) to a set of CPUs" ([Python 3.12 os docs](https://docs.python.org/3.12/library/os.html), opened). `os.sched_getaffinity(pid)` reads the current set.

**On this Mac the function does not exist** (`hasattr(os, "sched_setaffinity")` is `False`), so the demo checks first and prints that. On a Linux machine it pins the process to its first allowed CPU, reads the set back, and restores it. [GUESS: macOS has no public call that pins a thread to a CPU; I did not look.] Do not rely on affinity in an interview answer unless you say that it is Linux only. Complexity: O(1).

```python
"""CPU affinity from Python: os.sched_setaffinity pins a process to chosen CPUs.
It exists on Linux only. On macOS the function is missing, so the demo checks that first."""
import os
import sys


def pin_to_first_cpu():
    """Return (before, after) CPU sets, or None where the call does not exist."""
    if not hasattr(os, "sched_getaffinity"):
        return None
    before = os.sched_getaffinity(0)       # 0 = the calling process
    first = min(before)
    os.sched_setaffinity(0, {first})
    after = os.sched_getaffinity(0)
    # put it back so the rest of the program is not stuck on one CPU
    os.sched_setaffinity(0, before)
    return before, after


if __name__ == "__main__":
    print("platform:", sys.platform, "| os.cpu_count():", os.cpu_count())
    assert os.cpu_count() >= 1
    result = pin_to_first_cpu()
    if result is None:
        print("os.sched_setaffinity is not available here (it is Linux only)")
        # the call is a Linux thing; any non-Linux platform must take this branch
        assert sys.platform != "linux"
    else:
        before, after = result
        print("allowed CPUs before:", sorted(before), "| after pinning:", sorted(after))
        assert len(after) == 1 and after <= before
    print("OK")
```

Test run:

```text
platform: darwin | os.cpu_count(): 10
os.sched_setaffinity is not available here (it is Linux only)
OK
```

## 7. Common mistakes

- Saying "more CPUs always means faster". Locks, cache misses and imbalance can make it slower.
- Forgetting that SQMS has **lock contention** and **no affinity**.
- Forgetting that MQMS can leave a CPU idle (load imbalance).
- Work stealing with no limit: constant migration destroys cache affinity.
- Mixing up cache coherence (hardware keeps copies consistent) and locks (software keeps multi-step updates safe). You need both.
- Believing Python threads run Python code on many CPUs. In CPython the GIL lets one thread run Python bytecode at a time. For CPU-bound work you use processes (see [../2-concurrency/01-processes-vs-threads](../2-concurrency/01-processes-vs-threads.md)); this is the common answer, not a claim from OSTEP.

## 8. How it shows up in the interview

Typical: "SQMS vs MQMS?", "What is cache affinity?", "How do you balance load between worker threads?" This last one connects to system coding: a **thread pool** with one shared queue is SQMS (simple, one lock). A pool with **per-worker queues and stealing** is MQMS with work stealing. See [A05-bounded-queue-and-thread-pool](../../example-questions/A05-bounded-queue-and-thread-pool.md), [A08-submit-work-block-until-complete](../../example-questions/A08-submit-work-block-until-complete.md), and [../2-concurrency/12-thread-pools-and-shutdown](../2-concurrency/12-thread-pools-and-shutdown.md).

### Practice MCQs

**Q1.** What is the main scaling problem of a single shared run queue (SQMS)?
A) Too many queues. B) Lock contention on the one queue. C) No fairness. D) Memory use.
**Answer: B.**

**Q2.** What is cache affinity?
A) A process runs faster on the CPU whose cache already holds its data. B) Caches share one bus. C) A lock type. D) A process pinned to memory.
**Answer: A.**

**Q3.** Two CPUs. Queue 0 has 1 long job. Queue 1 has 3 long jobs. Each queue uses round robin. How much CPU does the lone job get compared with each job in queue 1?
A) The same. B) 3 times as much. C) 2 times as much. D) Half as much.
**Answer: B.** The lone job gets a full CPU (1.0). Each of the 3 others gets 1/3 of a CPU.

**Q4.** Work stealing means:
A) A CPU takes jobs from another CPU's queue when its own is short. B) A thread steals a lock. C) The OS kills idle jobs. D) Jobs steal cache lines.
**Answer: A.**

**Q5.** Which is a downside of aggressive work stealing?
A) Idle CPUs. B) More migrations, so colder caches and more queue locking. C) Starvation of the boost. D) Higher tickets.
**Answer: B.**

### Likely follow-ups

- "Which Linux schedulers does the book mention?" (O(1), CFS, BFS.)
- "How would you balance a thread pool?" (one queue = simple; per-worker queues + stealing = scale; mention the lock contention vs affinity trade-off.)
- "What is NUMA and why does it matter for scheduling?" (memory near one socket is faster for that socket's CPUs; keep a thread and its data together. See the five lines above.)
- "How do you pin a thread to a CPU?" (Linux: `sched_setaffinity`, in Python `os.sched_setaffinity`. Not available on macOS. Pinning can hurt: the scheduler can no longer balance load.)
- "Why does a cache line bounce between CPUs when two threads write nearby variables?" (false sharing; go to [16-cpu-caches-locality-false-sharing](16-cpu-caches-locality-false-sharing.md).)

## 9. The wrap-up: Ch 11 summary dialogue

The summary dialogue in the book says (in my words):

- **Mechanisms:** traps and trap handlers, timer interrupts, and careful save and restore of state when switching. The OS is "paranoid": it wants programs to run efficiently, but it must stay in charge.
- **Policies:** short jobs first is a good idea; MLFQ tries to be like SJF and RR at once; real schedulers are hard, and the Linux CFS, BFS and O(1) debate is still alive. Metrics conflict: good turnaround means bad response, and the reverse. The goal may be to **avoid disaster**, not to find the perfect answer.
- **Gaming the scheduler** is a real security topic.

### CPU virtualization cheat sheet

| Topic | One line |
|---|---|
| Process | A running program: address space, registers, open files |
| fork / exec / wait | Make a copy, replace the program, collect the exit code |
| Trap | Enter the kernel through a table the OS set up at boot |
| Timer interrupt | Gets the CPU back from a process that will not give it up |
| Context switch | Save one process's state, load another's |
| FIFO / SJF / STCF / RR | Simple policies; the trade-off is turnaround vs response |
| MLFQ | Learn from history; rules 1-5; boost stops starvation |
| Lottery / stride / CFS | Proportional share |
| Multi-CPU | Caches, affinity, SQMS vs MQMS, migration, work stealing |

## 10. Say it like this

> With many CPUs there are new problems. Each CPU has a cache, so a process runs faster if it stays on the same CPU. That is cache affinity. Caches stay consistent by hardware coherence, but shared data structures still need locks. The simple design is one shared queue. It is easy to balance, but all CPUs fight for one lock, and jobs bounce around. The scalable design is one queue per CPU. That gives good affinity, but it can leave one CPU idle. In my simulation, with three jobs on two CPUs, the lone job got twice the CPU of the others. Work stealing balances the load, but it moves jobs, so caches go cold. A thread pool has the same trade-off: one shared queue is simple, per-worker queues scale.
