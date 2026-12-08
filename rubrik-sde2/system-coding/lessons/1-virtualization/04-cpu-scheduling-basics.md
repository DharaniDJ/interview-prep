# 04 CPU scheduling basics

**OSTEP chapter covered:** Ch 7 (Scheduling: Introduction).
Source opened: [cpu-sched.pdf](https://pages.cs.wisc.edu/~remzi/OSTEP/cpu-sched.pdf). Simulator read and run: `scheduler.py` (ostep-homework, `cpu-sched`).

Previous: [03-limited-direct-execution-and-context-switch](03-limited-direct-execution-and-context-switch.md). Next: [05-mlfq-lottery-stride](05-mlfq-lottery-stride.md).

---

## 1. The idea in plain words

The **mechanism** (lesson 03) lets the OS switch processes. The **policy** decides **which** process to run next. A scheduler is a policy.

OSTEP separates policy from mechanism on purpose, so you can change one without the other.

To compare policies you need **metrics**. Two matter here:

| Metric | Formula | Meaning |
|---|---|---|
| Turnaround time | T_completion - T_arrival | How long until my job is done |
| Response time | T_firstrun - T_arrival | How long until my job first gets the CPU |

Turnaround is about **performance**. Response is about **interactivity**. The book also names **fairness**, and says that performance and fairness often conflict. A policy good at turnaround is usually bad at response time, and the reverse (stated in the Ch 11 summary dialogue).

The policies in this chapter:

| Policy | Rule | Preemptive? | Good at | Weak at |
|---|---|---|---|---|
| FIFO (FCFS) | First come, first served | No | Simple | **Convoy effect**: a long job in front delays short ones |
| SJF | Shortest job first | No | Turnaround, if all jobs arrive together | A late-arriving short job waits behind a long running one |
| STCF (also called PSJF) | Run the job with the **shortest time to completion**; preempt when a shorter one arrives | Yes | Turnaround | Response time; needs to know job length |
| RR | Round robin: run each job for a **time slice**, then rotate | Yes | Response time | Turnaround (jobs are stretched out) |

The book starts with unrealistic assumptions (every job has the same length, all arrive together, run to completion, use only the CPU, run time known) and drops them one by one. The last one to drop, "run time is known", is what leads to MLFQ in [05-mlfq-lottery-stride](05-mlfq-lottery-stride.md).

**I/O.** When a job does I/O it is blocked. A good scheduler runs another job meanwhile, treating each CPU burst as a separate small job. That is **overlap** and it raises utilization.

## 2. Real-life analogy

A supermarket checkout. One person with a full trolley is in front. Behind are two people with one item each. FIFO makes them wait for the full trolley (convoy effect). The "express lane" (SJF) lets the one-item people go first. The Student in the Ch 11 dialogue tells the same story with a customer whose credit card does not work.

Round robin is a teacher giving every student 30 seconds of attention in turn. Everyone gets a quick first reply (low response time), but everyone's total help takes longer.

## 3. Diagram

Timelines for three jobs A, B, C that all arrive at time 0 (A = 100, B = 10, C = 10):

```text
FIFO:  |AAAAAAAAAAAAAAAAAAAA...A(100)|BBBBBBBBBB|CCCCCCCCCC|
        0                          100        110        120
SJF:   |BBBBBBBBBB|CCCCCCCCCC|AAAAAAAAAA...A(100)|
        0         10         20                  120
```

```mermaid
gantt
    title STCF: B and C arrive at 10, A runs first
    dateFormat X
    axisFormat %s
    section CPU
    A (first 10) :a1, 0, 10
    B :b1, 10, 20
    C :c1, 20, 30
    A (last 90) :a2, 30, 120
```

## 4. The OSTEP ideas, in a few lines

Turnaround for one job: `T_turnaround = T_completion - T_arrival`. Response: `T_response = T_firstrun - T_arrival`.

RR needs a **time slice** (also called quantum) that is a multiple of the timer-interrupt period. Too short: the switch cost dominates. Too long: response time grows. The book calls this **amortization**: pay the fixed cost of switching less often, so it matters less.

## 5. Worked numbers

All numbers below were computed by hand and then checked by my simulator (`l04_a_scheduler.py`) and by OSTEP's `scheduler.py` for the first and third set.

### Set 1: A = 100, B = 10, C = 10, all arrive at 0

| Policy | Completion A, B, C | Turnaround A, B, C | Avg turnaround | Response A, B, C | Avg response |
|---|---|---|---|---|---|
| FIFO | 100, 110, 120 | 100, 110, 120 | **110** | 0, 100, 110 | **70** |
| SJF | 120, 10, 20 | 120, 10, 20 | **50** | 20, 0, 10 | **10** |

FIFO check: (100 + 110 + 120) / 3 = 110. SJF check: (120 + 10 + 20) / 3 = 50. Real `scheduler.py -p FIFO -l 100,10,10 -c` printed average response 70.00 and turnaround 110.00. Same.

### Set 2: A = 100 arrives at 0; B = 10 and C = 10 arrive at 10

| Policy | Turnaround A, B, C | Average |
|---|---|---|
| SJF | 100, (110 - 10) = 100, (120 - 10) = 110 | **103.33** |
| STCF | 120, (20 - 10) = 10, (30 - 10) = 20 | **50** |

SJF cannot stop A once it started. STCF stops A at time 10, runs B and C, then lets A finish. Average goes from 103.33 to 50.

### Set 3: A = B = C = 5, all arrive at 0

| Policy | Turnaround | Avg turnaround | Response | Avg response |
|---|---|---|---|---|
| SJF | 5, 10, 15 | **10** | 0, 5, 10 | **5** |
| RR, slice 1 | 13, 14, 15 | **14** | 0, 1, 2 | **1** |

RR makes response 5 times better (1 vs 5) and turnaround 40 percent worse (14 vs 10). Real `scheduler.py -p RR -q 1 -l 5,5,5 -c` printed response 1.00 and turnaround 14.00. Same.

**Tie rule in my simulator.** If a new job arrives on the same tick a slice ends, my RR puts the **new job in the queue first** and the job that was just preempted behind it. Another simulator, or OSTEP's `scheduler.py` on a late-arrival input, may choose the opposite. The three sets above have no such tie, so the numbers do not depend on it. In an interview, say the rule out loud or ask which one the interviewer wants.

### Switch cost and the time slice

If a switch costs 1 and a slice is q, wasted time = 1 / (q + 1): slice 1 wastes 50.0%, slice 10 wastes 9.1%, slice 100 wastes 1.0%.

### Why RR is "the worst" for turnaround

Every job is stretched to the end. With n equal jobs of length L under RR with a tiny slice, all jobs finish near time n x L, so the average turnaround is about n x L, versus about (n + 1) x L / 2 for SJF. For n = 3, L = 5: 15 vs 10 (RR slice 1 gives 14 because A finishes at 13).

## 6. Runnable demo: a small scheduler simulator

Brute force: for each policy write a separate loop with its own bookkeeping. This is long and easy to get wrong. Thought process: all four policies are the same loop. Every tick: admit arrivals, then ask "which ready job runs this tick?" The policy is just that one decision. FIFO and SJF keep the job until it finishes (non-preemptive). STCF re-decides every tick. RR rotates a queue after a slice. Better approach: one `simulate(jobs, policy, quantum)` function.

Complexity: O(T x n) time for T ticks and n jobs (a heap would give O(T log n), not needed for tiny inputs). O(n) space. This is a single-threaded simulation, no locks needed.

```python
"""Tiny scheduler simulator: FIFO, SJF, STCF, RR. One tick = one time unit.
Jobs are (name, arrival, length). No I/O. Matches the OSTEP chapter 7 numbers."""
from collections import deque


def simulate(jobs, policy, quantum=1):
    """Return {name: (first_run, completion)} and the timeline string (one letter per tick)."""
    arrival = {n: a for n, a, _ in jobs}
    left = {n: l for n, _, l in jobs}
    first, done = {}, {}
    timeline = []
    t = 0
    running = None           # for the non-preemptive policies
    rr = deque()             # round-robin ready queue
    admitted = set()
    slice_used = 0
    while len(done) < len(jobs):
        # admit jobs that have arrived; they join the RR queue at the back
        for n, a, _ in jobs:
            if a <= t and n not in admitted:
                admitted.add(n)
                rr.append(n)
        ready = [n for n in left if arrival[n] <= t and left[n] > 0]
        if not ready:
            timeline.append(".")
            t += 1
            continue
        if policy == "FIFO":
            if running is None:
                running = min(ready, key=lambda n: (arrival[n], n))
            pick = running
        elif policy == "SJF":
            if running is None:
                running = min(ready, key=lambda n: (left[n], arrival[n], n))
            pick = running
        elif policy == "STCF":
            pick = min(ready, key=lambda n: (left[n], arrival[n], n))
        elif policy == "RR":
            if running is None or slice_used >= quantum:
                if running is not None and left[running] > 0:
                    rr.append(running)
                running = rr.popleft()
                slice_used = 0
            pick = running
        else:
            raise ValueError(policy)
        first.setdefault(pick, t)
        left[pick] -= 1
        slice_used += 1
        timeline.append(pick)
        t += 1
        if left[pick] == 0:
            done[pick] = t
            running = None
            slice_used = 0
    stats = {n: (first[n] - arrival[n], done[n] - arrival[n]) for n in arrival}
    return stats, "".join(timeline)


def averages(stats):
    k = len(stats)
    resp = sum(r for r, _ in stats.values()) / k
    turn = sum(t for _, t in stats.values()) / k
    return resp, turn


if __name__ == "__main__":
    # Set 1: all arrive at 0. A is long (100), B and C are short (10). This is the convoy effect.
    set1 = [("A", 0, 100), ("B", 0, 10), ("C", 0, 10)]
    r, t = averages(simulate(set1, "FIFO")[0])
    print("FIFO set1: avg response", r, "avg turnaround", t)
    assert (r, t) == (70.0, 110.0)
    r, t = averages(simulate(set1, "SJF")[0])
    print("SJF  set1: avg response", r, "avg turnaround", t)
    assert (r, t) == (10.0, 50.0)

    # Set 2: B and C arrive at time 10, while A is running.
    set2 = [("A", 0, 100), ("B", 10, 10), ("C", 10, 10)]
    r, t = averages(simulate(set2, "SJF")[0])
    print("SJF  set2: avg turnaround", round(t, 2))
    assert round(t, 2) == 103.33
    stats, line = simulate(set2, "STCF")
    r, t = averages(stats)
    print("STCF set2: avg turnaround", t, "| timeline starts", line[:30])
    assert t == 50.0
    # STCF paused A at time 10, ran B then C, then let A finish
    assert line[:10] == "A" * 10 and line[10:30] == "B" * 10 + "C" * 10

    # Set 3: three jobs of length 5. RR with quantum 1 is great for response, bad for turnaround.
    set3 = [("A", 0, 5), ("B", 0, 5), ("C", 0, 5)]
    sj = averages(simulate(set3, "SJF")[0])
    rr = averages(simulate(set3, "RR", 1)[0])
    print("set3 SJF (resp, turn):", sj, "| RR q=1 (resp, turn):", rr)
    assert sj == (5.0, 10.0)
    assert rr == (1.0, 14.0)
    assert simulate(set3, "RR", 1)[1] == "ABC" * 5

    # Cost of switching: if a switch costs s and the quantum is q, the waste is s / (q + s).
    s = 1
    for q in (1, 10, 100):
        print(f"quantum {q:>3}, switch cost {s}: {100 * s / (q + s):.1f}% of time lost")
    assert round(100 * 1 / (10 + 1), 1) == 9.1
    print("OK")
```

Test run:

```text
FIFO set1: avg response 70.0 avg turnaround 110.0
SJF  set1: avg response 10.0 avg turnaround 50.0
SJF  set2: avg turnaround 103.33
STCF set2: avg turnaround 50.0 | timeline starts AAAAAAAAAABBBBBBBBBBCCCCCCCCCC
set3 SJF (resp, turn): (5.0, 10.0) | RR q=1 (resp, turn): (1.0, 14.0)
quantum   1, switch cost 1: 50.0% of time lost
quantum  10, switch cost 1: 9.1% of time lost
quantum 100, switch cost 1: 1.0% of time lost
OK
```

## 7. Common mistakes

- Mixing up response time and turnaround. Response ends at the **first** run. Turnaround ends at **completion**.
- Forgetting arrival time. Turnaround = completion minus **arrival**, not completion.
- Saying SJF is always optimal. It is optimal for average turnaround only when all jobs arrive at once and lengths are known. With late arrivals, use STCF.
- Saying RR is "fair, so it is best". It is fair for response, but bad for turnaround.
- Forgetting the switch cost when choosing the slice.
- Ignoring that real systems do not know job length in advance. That is why MLFQ guesses from past behavior.
- Starvation: SJF and STCF can starve long jobs if short jobs keep arriving.

## 8. How it shows up in the interview

Typical: "Given these jobs, compute average turnaround for FIFO / SJF / RR." Also: "Which policy would you use for an interactive system?" Also system coding that builds a **scheduler of tasks**: a task scheduler picks the next job with a heap (shortest, earliest deadline, highest priority). See [A01-dependency-job-scheduler](../../example-questions/A01-dependency-job-scheduler.md) and [A02-dependency-graph-with-retention](../../example-questions/A02-dependency-graph-with-retention.md) (those are dependency schedulers, a different problem from CPU scheduling; they share the "pick the next ready job" step). A related algorithm problem: [T05-task-scheduler](../../../algorithm-coding/example-questions/T05-task-scheduler.md).

### Practice MCQs

**Q1.** Jobs A = 6, B = 2, C = 4 arrive together at time 0. Average turnaround under FIFO in the order A, B, C?
A) 6. B) 8. C) 8.67. D) 12.
**Answer: C.** Completions are 6, 8, 12. (6 + 8 + 12) / 3 = 26 / 3 = 8.67.

**Q2.** Same jobs under SJF. Average turnaround?
A) 6. B) 6.67. C) 8.67. D) 12.
**Answer: B.** Order B, C, A: completions 2, 6, 12. (2 + 6 + 12) / 3 = 6.67.

**Q3.** Same jobs under RR with slice 2. Average response time?
A) 0. B) 2. C) 1. D) 4.
**Answer: B.** Order A, B, C: first runs at 0, 2, 4, so (0 + 2 + 4) / 3 = 2.

**Q4.** Which policy is best for **response** time with equal jobs arriving together?
A) FIFO. B) SJF. C) RR with a short slice. D) STCF.
**Answer: C.**

**Q5.** A job arrives while a longer job is running. Which policy would preempt the longer job?
A) FIFO. B) SJF. C) STCF. D) None.
**Answer: C.**

### Likely follow-ups

- "How can the OS know the job length?" It cannot. MLFQ learns from behavior ([05-mlfq-lottery-stride](05-mlfq-lottery-stride.md)).
- "What is the convoy effect?" (short jobs stuck behind a long one.)
- "How do you pick the RR slice?" (long enough to amortize the switch, short enough for response.)
- "What changes with I/O?" (treat each CPU burst as a job; overlap hides I/O waits.)
- "A job arrives exactly when a slice ends. Who goes first in RR?" (There is no single right answer. State your rule, for example new arrival first, and keep it the same in every test. Ask the interviewer.)

## 9. Say it like this

> A scheduler picks which process runs next. I compare policies with two numbers. Turnaround time is completion minus arrival. Response time is first run minus arrival. FIFO is simple, but a long job in front hurts everyone: that is the convoy effect. With A = 100 and B = C = 10, FIFO gives average turnaround 110. Shortest job first gives 50. If jobs arrive later, I need preemption, so STCF runs the job with the least time left. Round robin gives the best response time, but it stretches turnaround: with three jobs of five, response drops to 1 but turnaround rises to 14. The slice must be much longer than the switch cost. No scheduler knows job length in advance, so real ones, like MLFQ, learn from history.
