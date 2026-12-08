# 05 MLFQ, lottery, stride and CFS

**OSTEP chapters covered:** Ch 8 (Scheduling: The Multi-Level Feedback Queue), Ch 9 (Scheduling: Proportional Share, including stride scheduling and the Linux Completely Fair Scheduler).
Sources opened: [cpu-sched-mlfq.pdf](https://pages.cs.wisc.edu/~remzi/OSTEP/cpu-sched-mlfq.pdf), [cpu-sched-lottery.pdf](https://pages.cs.wisc.edu/~remzi/OSTEP/cpu-sched-lottery.pdf). Code and simulators read and run: `mlfq.py`, `lottery.py` (ostep-homework). The `cpu-sched-lottery` folder in ostep-code was linked on the OSTEP page; I did not open its files.

Previous: [04-cpu-scheduling-basics](04-cpu-scheduling-basics.md). Next: [06-multi-cpu-scheduling](06-multi-cpu-scheduling.md).

---

## 1. The idea in plain words

**The problem MLFQ solves.** We want good turnaround (run short jobs first) **and** good response time (interactive jobs feel fast). But the OS does not know how long a job will run. MLFQ **learns from the past** to guess the future.

**MLFQ = several queues, each with a priority.** A job's priority changes by how it behaves:

| Rule | Text (from OSTEP Ch 8) in my words |
|---|---|
| 1 | If Priority(A) > Priority(B), A runs and B does not. |
| 2 | If Priority(A) = Priority(B), A and B run in round robin. |
| 3 | A new job starts in the **top** queue. |
| 4 | When a job uses up its **time allotment** at a level (no matter how many times it gave up the CPU), it moves **down** one queue. (This is the final version. It replaces the first attempt, rules 4a and 4b, which could be gamed.) |
| 5 | After some period S, move **all** jobs to the top queue (**priority boost**). |

Why they exist:

- Rule 3 + Rule 4: a short job finishes while still near the top, so it acts like SJF. A long job sinks, so it does not block short ones.
- Rules 4a/4b first attempt: if a job does I/O before its slice ends, keep it at the same level (it is "interactive"). **Flaw:** a clever program issues a tiny I/O just before the slice ends and stays on top forever. This is **gaming the scheduler**. The chapter says scheduling must be secure from attack. Fix: count the **total** time used at a level, not per burst (new Rule 4).
- Rule 5: without a boost, long jobs **starve** under a stream of short jobs. Also a job that changes from CPU-bound to interactive stays at the bottom. The boost fixes both.
- Tuning: the boost period S is a "voo-doo constant" (Ousterhout's law in the chapter). Lower queues often get **longer** slices. Many real systems let an admin set a table of rules.

**Proportional share** is a different idea: instead of optimizing turnaround, make sure each job gets a **share** of the CPU.

| Scheduler | Idea | Strength | Weakness |
|---|---|---|---|
| Lottery | Each job holds tickets. Every slice, pick a random winning ticket | Simple, no global state, easy for new jobs | Exact shares only over a long time (random) |
| Stride | Each job has stride = BIG / tickets and a **pass** value. Run the lowest pass, then pass += stride | Exact shares each cycle | New job: what should its pass be? If 0, it hogs the CPU (the chapter raises this problem and gives no fix) |
| CFS (Linux) | Each job has a **vruntime**. Run the lowest vruntime. Nice values map to weights | Fast (red-black tree) and fair | Tuning parameters |

Lottery ticket tricks from Ch 9: **ticket currency** (a user gives out tickets in their own currency, which the OS converts to a global one), **ticket transfer** (a client hands tickets to a server while it waits), and **ticket inflation** (a trusted process raises its own tickets; in a competitive setting this would let one process take over the machine). The **ticket-assignment problem** (how many tickets should each job get?) is left open by the book.

## 2. Real-life analogy

- **MLFQ** is an airport check-in with a fast lane. New passengers (new jobs) start in the fast lane. If you take too long at the desk, you are sent to a slower lane. Every hour, the manager moves everyone back to the fast lane, so nobody waits forever (priority boost). A passenger who always asks a tiny question at the last second to stay at the front is the gaming problem.
- **Lottery** is a raffle at every time slice: more raffle tickets, more chances to win the next slice.
- **Stride** is a queue where each person's "next turn time" moves forward by a fixed step. Rich ticket holders have small steps and come back often.
- **CFS** is a teacher who always helps the student who has had the least help so far, counting a "weighted" help time.

## 3. Diagram

```mermaid
flowchart TB
    subgraph MLFQ
        Q0[Queue 0: highest priority, short slice]
        Q1[Queue 1: medium]
        Q2[Queue 2: lowest, long slice]
    end
    NEW[new job] --> Q0
    Q0 -- used allotment --> Q1
    Q1 -- used allotment --> Q2
    Q2 -- every S ticks: boost --> Q0
    Q1 -- every S ticks: boost --> Q0
```

Stride, strides 100 / 200 / 40 (A / B / C with 100 / 50 / 250 tickets):

```text
pass:  A=0   B=0   C=0     run A -> A=100
       A=100 B=0   C=0     run B -> B=200
       A=100 B=200 C=0     run C -> C=40, then C=80, C=120
       A=100 B=200 C=120   run A -> A=200
       A=200 B=200 C=120   run C -> C=160, C=200
       A=200 B=200 C=200   cycle done: A ran 2, B ran 1, C ran 5
```

## 4. The OSTEP C idea, in a few lines

Lottery in a few lines (the book's code idea):

```c
// pick a winner; walk the list, add tickets until the sum passes the winner
int counter = 0;
int winner = getrandom(0, totaltickets);
node_t *current = head;
while (current) {
    counter = counter + current->tickets;
    if (counter > winner) break;       // found the winner
    current = current->next;
}
// current is the winner: schedule it
```

Tip from the book: keep the list sorted by tickets, high to low. That stops the loop early on average. It does not change correctness.

Stride in pseudocode (Waldspurger, quoted in the book):

```c
curr = remove_min(queue);     // pick the client with the lowest pass
schedule(curr);               // run it for a quantum
curr->pass += curr->stride;   // update its pass
insert(queue, curr);          // put it back
```

## 5. Worked numbers

### MLFQ trace

Setup (my simulator): 3 queues, quantum 4 at every level, allotment = one quantum (to keep it simple). Jobs: **L** arrives at 0 and needs 20 ticks, CPU only. **S** arrives at 5 and needs 3 ticks.

| Time | Who runs | Level | Why |
|---|---|---|---|
| 0-3 | L | 0 | New job, top queue (Rule 3) |
| 4 | L | 1 | L used its allotment of 4 at level 0, so it moved down (Rule 4) |
| 5-7 | S | 0 | S arrives in the top queue and has higher priority (Rule 1). It preempts L |
| 8-10 | L | 1 | S is done (it finished at 8), L resumes at level 1 and has 3 more ticks to use there |
| 11-22 | L | 2 | L used 4 at level 1 (1 + 3), moved down, and runs the last 12 ticks |

Result: S response = 0, S turnaround = 3. L finishes at 23 (20 + 3 ticks used by S). The level string printed by my script is `00001111222222222222`: 4 + 4 + 12 = 20.

**Compare with the real simulator.** I ran OSTEP's `mlfq.py -n 3 -q 4 -a 2 -l 0,20,0:5,3,0 -c`. There the allotment is **2 quanta** per level, so L stays in the top queue for 8 ticks. S arrives at 5 but runs at 8 (it joins the same queue and waits for L's quantum to end). It reports S: response 3, turnaround 6; L: turnaround 23. The numbers differ from mine because the settings differ (allotment 2 quanta vs 1), not because either is wrong. Always state allotment and quantum.

### Gaming and the boost (from the script's output)

- A job G does an I/O after every 3 ticks (quantum 4). With the old rule it never drops. Honest job H got **75** CPU ticks in the window 100-399 with the old rule and **200** with the new rule.
- Three equal CPU hogs for 600 ticks (earlier I saw 254 for one of them and did not know why; now I do). The simulator gives each hog 200 ticks with no boost, and 200 each with a boost every 48 ticks. With a boost every **50** ticks the split is **254, 200 and 146**.
  - **Why 254?** 50 is not a multiple of the quantum (4), so the boost lands in the **middle** of someone's quantum. My simulator then gives that running job a fresh quantum and puts it at the front of the top queue, so it gets a few extra ticks each time, and the job at the back of the line loses them. 12 boosts in 600 ticks add up. When the boost period is a multiple of the quantum (48, 60, 100, 200 all gave 200 each), the split is exactly equal.
  - It is a choice in my simulator, not a law. A real scheduler can place the running job at the back instead. The lesson: the boost period should be tuned together with the quantum, and a boost can shift shares a little. The script asserts the equal split for 0 and 48, and for 50 only that the total is 600 and nobody starves.

### Lottery math

3 jobs: A 100, B 50, C 250 tickets. Total 400.

| Job | Tickets | Probability to win a slice | Ticket range |
|---|---|---|---|
| A | 100 | 100 / 400 = 25.0% | 0-99 |
| B | 50 | 50 / 400 = 12.5% | 100-149 |
| C | 250 | 250 / 400 = 62.5% | 150-399 |

Winning ticket 300: counter after A = 100 (not above 300), after B = 150 (not above 300), after C = 400 (above 300), so **C wins** (this is the book's walk-through).

Simulated shares (seeded): 20 quanta gave A 25%, B 10%, C 65%. 20,000 quanta gave A 25.0%, B 12.6%, C 62.4%. Short runs wobble; long runs settle.

Ticket currency example (Ch 9): users A and B each hold 100 tickets. A runs jobs A1 and A2, giving each 500 tickets in A's own currency (1000 total). B runs one job B1 with 10 tickets (out of 10). The system converts: A1 = 50, A2 = 50, B1 = 100 in the global currency, so the lottery runs over 200 total.

### Stride math

Strides with BIG = 10,000: A = 10,000 / 100 = 100, B = 10,000 / 50 = 200, C = 10,000 / 250 = 40. Order from my script: `ABCCCACC`: A twice, B once, C five times, exactly 2 : 1 : 5 = 100 : 50 : 250. The script also asserts the exact counts for 1, 5 and 50 cycles.

**The new-job problem:** existing passes are about 1000 and a new job starts at pass 0 with stride 100. It runs **10 times in a row** before others get a turn. The chapter raises exactly this problem ("what should its pass value be? Should it be set to 0? If so, it will monopolize the CPU") and says lottery avoids it because lottery keeps no per-job state. The chapter gives no fix. [GUESS: a common fix is to start the new job at the current minimum pass; this is my recollection of how stride schedulers are described elsewhere, and I did not open a source for it.]

### CFS math (Ch 9.7)

- time slice = weight_k / sum(weights) x sched_latency. sched_latency is typically 48 ms.
- 4 equal jobs: 48 / 4 = **12 ms** each.
- 10 equal jobs: 48 / 10 = 4.8 ms, below min_granularity (about 6 ms), so the slice is **6 ms**.
- Nice -5 has weight 3121, nice 0 has 1024 (table in the chapter). Slice of A = 3121 / 4145 x 48 = **36.1 ms**; B = 1024 / 4145 x 48 = **11.9 ms**. A's vruntime grows at about 1/3 the rate of B's (1024 / 3121 = 0.33).
- The table keeps ratios when the nice difference is the same: nice 5 vs 10 gives the same split as -5 vs 0.
- Red-black tree: only runnable processes are in it. Pick-min and insert are O(log n). A sleeping process is removed and re-inserted when it wakes.
- The chapter quotes a Google datacenter study (Kanev et al.) that scheduling uses about 5 percent of overall datacenter CPU time, which is why scheduler efficiency matters.

## 6. Runnable demos

### Demo 1: an MLFQ simulator

Brute force: simulate every tick by scanning all jobs and re-sorting by priority. This works, but it is hard to read. Thought process: keep one deque per level. Each tick: boost if due, admit arrivals, wake finished I/O, preempt if a higher queue has a job, then run one tick and apply the rules. Better approach: a queue per level makes Rule 1 and Rule 2 a plain "first non-empty queue, pop left." Complexity: O(T x L) time for T ticks and L levels, O(n) space. Single-threaded.

```python
"""MLFQ simulator (OSTEP ch 8 rules). One tick = one time unit.
Rule 1/2: highest queue runs, equal queues share by round robin.
Rule 3: new jobs start in the top queue.
Rule 4: when a job uses its allotment at a level, it moves down one level.
Rule 5: every `boost` ticks all jobs go back to the top queue.
Here the allotment at each level equals one quantum, to keep the numbers easy."""
from collections import deque


class Job:
    def __init__(self, name, start, run, io_freq=0, io_time=5):
        self.name, self.start, self.run = name, start, run
        self.io_freq, self.io_time = io_freq, io_time
        self.left = run
        self.level = None
        self.used = 0            # ticks used at the current level (the allotment meter)
        self.since_io = 0
        self.wake = 0            # time when its I/O ends
        self.first = None
        self.end = None


def simulate(jobs, levels=3, quantum=(4, 4, 4), boost=0, anti_gaming=True, horizon=100_000):
    queues = [deque() for _ in range(levels)]
    trace = []                   # (time, job name, level)
    t = 0
    blocked = []
    pending = sorted(jobs, key=lambda j: j.start)
    cur = None
    cur_ticks = 0
    while (pending or blocked or any(queues) or cur) and t < horizon:
        # Rule 5: periodic boost
        if boost and t and t % boost == 0:
            everyone = [j for q in queues for j in q] + ([cur] if cur else [])
            for q in queues:
                q.clear()
            for j in everyone:
                j.level, j.used = 0, 0
                queues[0].append(j)
            if cur:
                cur_ticks = 0
                queues[0].remove(cur)
                queues[0].appendleft(cur)
        # new arrivals go to the top queue (Rule 3)
        while pending and pending[0].start <= t:
            j = pending.pop(0)
            j.level = 0
            queues[0].append(j)
        # jobs whose I/O finished return to their queue
        for j in [b for b in blocked if b.wake <= t]:
            blocked.remove(j)
            queues[j.level].append(j)
        # preempt the running job if a higher queue has work (Rule 1)
        if cur is not None:
            if any(queues[l] for l in range(cur.level)):
                queues[cur.level].appendleft(cur)
                cur, cur_ticks = None, 0
        if cur is None:
            for lvl in range(levels):
                if queues[lvl]:
                    cur = queues[lvl].popleft()
                    cur_ticks = 0
                    break
        if cur is None:
            t += 1
            continue
        if cur.first is None:
            cur.first = t
        trace.append((t, cur.name, cur.level))
        cur.left -= 1
        cur.used += 1
        cur.since_io += 1
        cur_ticks += 1
        t += 1
        if cur.left == 0:
            cur.end = t
            cur, cur_ticks = None, 0
            continue
        if cur.io_freq and cur.since_io >= cur.io_freq:
            # the job gives up the CPU for I/O before using its whole quantum
            cur.since_io = 0
            cur.wake = t + cur.io_time
            if not anti_gaming:
                # old Rule 4b: an I/O resets the allotment, the job keeps its level
                cur.used = 0
            blocked.append(cur)
            if anti_gaming and cur.used >= quantum[cur.level]:
                cur.level = min(cur.level + 1, levels - 1)
                cur.used = 0
            cur, cur_ticks = None, 0
            continue
        if cur.used >= quantum[cur.level]:
            # allotment used up: move down one level (Rule 4)
            cur.level = min(cur.level + 1, levels - 1)
            cur.used = 0
            queues[cur.level].append(cur)
            cur, cur_ticks = None, 0
        elif cur_ticks >= quantum[cur.level]:
            queues[cur.level].append(cur)
            cur, cur_ticks = None, 0
    return trace


def share(trace, name, lo, hi):
    return sum(1 for t, n, _ in trace if n == name and lo <= t < hi)


if __name__ == "__main__":
    # Same input as the OSTEP simulator: -n 3 -q 4 -a 2 -l 0,20,0:5,3,0
    # (here allotment = one quantum, so we compare only the totals the book style gives)
    long_job = Job("L", 0, 20)
    short_job = Job("S", 5, 3)
    trace = simulate([long_job, short_job])
    print("L levels over time:", "".join(str(l) for _, n, l in trace if n == "L"))
    print("S runs at ticks:", [t for t, n, _ in trace if n == "S"], "S response:", short_job.first - 5,
          "S turnaround:", short_job.end - 5)
    # the short job arrives at the top queue and preempts L at once: low response time
    assert short_job.first == 5 and short_job.end == 8
    # L is demoted after each 4-tick slice: levels 0 x4, 1 x4, 2 for the rest
    assert "".join(str(l) for _, n, l in trace if n == "L").startswith("0000" + "1111" + "2222")
    assert long_job.end == 23   # 20 + 3 ticks of S

    # Gaming: G does I/O after 3 of every 4 ticks. Rule 4b keeps G on top; Rule 4 does not.
    def gaming_share(anti):
        g = Job("G", 0, 10_000, io_freq=3, io_time=1)
        hog = Job("H", 0, 10_000)
        tr = simulate([g, hog], anti_gaming=anti, horizon=400)
        return share(tr, "H", 100, 400)

    h_old, h_new = gaming_share(False), gaming_share(True)
    print("CPU ticks the honest job H got in ticks 100-399: old rule", h_old, "| new rule", h_new)
    # with the old rule G steals the CPU, so H gets less
    assert h_new > h_old

    # Boost: three CPU hogs, 600 ticks. Without a boost every hog sinks to the bottom queue and
    # they share round robin. With a boost, nobody starves either.
    def hog_shares(boost):
        hogs = [Job(n, 0, 10_000) for n in ("H0", "H1", "H2")]
        tr = simulate(hogs, boost=boost, horizon=600)
        return [share(tr, n, 0, 600) for n in ("H0", "H1", "H2")]

    for b in (0, 48, 50):
        print(f"boost every {b:>2}: ticks for H0, H1, H2 =", hog_shares(b))
    # equal hogs and no boost: an equal split
    assert hog_shares(0) == [200, 200, 200]
    # boost aligned with the quantum (48 = 12 quanta of 4): still equal
    assert hog_shares(48) == [200, 200, 200]
    # boost at 50 hits the middle of a quantum. The running job gets a fresh quantum and the front
    # of the top queue, so the split moves. Every hog still runs (no starvation) and the total is 600.
    odd = hog_shares(50)
    assert sum(odd) == 600 and min(odd) > 0
    print("OK")
```

Test run:

```text
L levels over time: 00001111222222222222
S runs at ticks: [5, 6, 7] S response: 0 S turnaround: 3
CPU ticks the honest job H got in ticks 100-399: old rule 75 | new rule 200
boost every  0: ticks for H0, H1, H2 = [200, 200, 200]
boost every 48: ticks for H0, H1, H2 = [200, 200, 200]
boost every 50: ticks for H0, H1, H2 = [254, 200, 146]
OK
```

### Demo 2: lottery and stride

Brute force for lottery: build a list with one entry per ticket and `random.choice` it. This costs O(total tickets) memory. Thought process: walk the list and add up ticket counts (O(n) per draw). For stride: a min-heap of (pass, name) gives O(log n) per pick. Complexity: lottery O(n) per draw, stride O(log n) per pick, both O(n) space.

```python
"""Lottery scheduling (random) and stride scheduling (deterministic) with the OSTEP ch 9 numbers."""
import heapq
import random


def pick_winner(jobs, winning_ticket):
    """Walk the list, add up tickets, stop when the counter passes the winning ticket (book code)."""
    counter = 0
    for name, tickets in jobs:
        counter += tickets
        if counter > winning_ticket:
            return name
    raise ValueError("ticket out of range")


def lottery_run(jobs, quanta, seed):
    rng = random.Random(seed)
    total = sum(t for _, t in jobs)
    wins = {n: 0 for n, _ in jobs}
    for _ in range(quanta):
        # a winning ticket is a number from 0 to total - 1
        wins[pick_winner(jobs, rng.randrange(total))] += 1
    return wins


def stride_run(jobs, quanta, big=10_000):
    """Each job: stride = big / tickets. Always run the lowest pass; then pass += stride."""
    heap = [(0, name, big // tickets) for name, tickets in jobs]
    heapq.heapify(heap)
    order = []
    for _ in range(quanta):
        pass_value, name, stride = heapq.heappop(heap)
        order.append(name)
        heapq.heappush(heap, (pass_value + stride, name, stride))
    return order


if __name__ == "__main__":
    jobs = [("A", 100), ("B", 50), ("C", 250)]
    # book example: 400 tickets, winning ticket 300 -> A holds 0-99, B 100-149, C 150-399
    assert pick_winner(jobs, 300) == "C"
    assert pick_winner(jobs, 0) == "A" and pick_winner(jobs, 99) == "A"
    assert pick_winner(jobs, 100) == "B" and pick_winner(jobs, 149) == "B"
    assert pick_winner(jobs, 150) == "C" and pick_winner(jobs, 399) == "C"

    # Expected share is tickets / total: 25%, 12.5%, 62.5%. Short runs wobble, long runs settle.
    for n in (20, 20_000):
        wins = lottery_run(jobs, n, seed=1)
        print(f"{n:>6} quanta:", {k: round(v / n, 3) for k, v in wins.items()})
    wins = lottery_run(jobs, 20_000, seed=1)
    assert abs(wins["A"] / 20_000 - 0.25) < 0.02
    assert abs(wins["C"] / 20_000 - 0.625) < 0.02

    # Stride: strides are 100, 200, 40. After every 8 quanta each job has run exactly 2, 1, 5 times.
    order = stride_run(jobs, 8)
    print("stride order:", "".join(order))
    for k in (1, 5, 50):
        o = stride_run(jobs, 8 * k)
        assert (o.count("A"), o.count("B"), o.count("C")) == (2 * k, 1 * k, 5 * k)

    # Weakness of stride: a new job with pass 0 would run alone for a long time.
    # Fix: start the new job at the current minimum pass (not shown in the book text we read; this is the usual rule).
    heap = [(1000, "A", 100), (1200, "B", 200), (1040, "C", 40)]
    heap.append((0, "NEW", 100))           # wrong start: pass 0
    heapq.heapify(heap)
    runs = 0
    while heap[0][1] == "NEW":
        p, n, s = heapq.heappop(heap)
        heapq.heappush(heap, (p + s, n, s))
        runs += 1
    print("NEW with pass 0 ran", runs, "quanta in a row")
    assert runs == 10
    print("OK")
```

Test run:

```text
    20 quanta: {'A': 0.25, 'B': 0.1, 'C': 0.65}
 20000 quanta: {'A': 0.25, 'B': 0.126, 'C': 0.624}
stride order: ABCCCACC
NEW with pass 0 ran 10 quanta in a row
OK
```

### Demo 3: CFS in 40 lines

A heap stands in for the red-black tree. The real kernel uses a red-black tree; my claim is only that both give O(log n).

```python
"""CFS idea (OSTEP ch 9.7): always run the process with the lowest virtual runtime (vruntime).
A heap stands in for the red-black tree that Linux uses (both give O(log n) insert and pick-min)."""
import heapq

SCHED_LATENCY = 48.0      # ms, the "typical" value in the chapter
MIN_GRANULARITY = 6.0     # ms
BASE_WEIGHT = 1024        # weight of nice 0


def time_slice(weight, weights):
    """slice = weight / sum(weights) * sched_latency, but never below min_granularity."""
    raw = weight / sum(weights) * SCHED_LATENCY
    return max(raw, MIN_GRANULARITY)


def run_cfs(procs, total_ms):
    """procs: {name: weight}. Return {name: cpu ms}. Each pick runs one slice, then vruntime grows
    by runtime * BASE_WEIGHT / weight, so heavy processes age slowly and run more."""
    weights = list(procs.values())
    heap = [(0.0, name) for name in sorted(procs)]
    heapq.heapify(heap)
    cpu = {n: 0.0 for n in procs}
    clock = 0.0
    while clock < total_ms:
        vr, name = heapq.heappop(heap)
        run = min(time_slice(procs[name], weights), total_ms - clock)
        cpu[name] += run
        clock += run
        heapq.heappush(heap, (vr + run * BASE_WEIGHT / procs[name], name))
    return cpu


if __name__ == "__main__":
    # four equal jobs: 48 / 4 = 12 ms each (the chapter's example)
    assert time_slice(1024, [1024] * 4) == 12.0
    # ten equal jobs: 48 / 10 = 4.8 would be too small, so min_granularity gives 6 ms
    assert time_slice(1024, [1024] * 10) == 6.0
    # nice -5 has weight 3121, nice 0 has 1024 (values from the chapter's table)
    a = time_slice(3121, [3121, 1024])
    b = time_slice(1024, [3121, 1024])
    print(f"A slice {a:.1f} ms, B slice {b:.1f} ms")
    assert round(a) == 36 and round(b) == 12
    # over a long run the CPU split follows the weights: about 3121 : 1024
    cpu = run_cfs({"A": 3121, "B": 1024}, 48_000)
    ratio = cpu["A"] / cpu["B"]
    print("cpu ms:", {k: round(v) for k, v in cpu.items()}, "ratio", round(ratio, 2),
          "(weights ratio", round(3121 / 1024, 2), ")")
    assert abs(ratio - 3121 / 1024) < 0.25
    # equal weights: equal share
    cpu = run_cfs({"A": 1024, "B": 1024, "C": 1024}, 36_000)
    assert max(cpu.values()) - min(cpu.values()) <= 12.0
    print("OK")
```

Test run:

```text
A slice 36.1 ms, B slice 11.9 ms
cpu ms: {'A': 36142, 'B': 11858} ratio 3.05 (weights ratio 3.05 )
OK
```

### Demo 4: priority inversion in five lines

1. A **low** priority task L takes a lock.
2. A **high** priority task H wakes up and needs the same lock, so H waits for L.
3. A **medium** priority task M has no need for the lock, and it beats L, so L cannot run to release the lock.
4. Result: H (high) waits behind M (medium). The priorities are upside down. That is **priority inversion**.
5. Fixes: **priority inheritance** (L temporarily runs at H's priority until it releases the lock), or give all the threads the same priority. OSTEP's chapter on locks (Ch 28, the aside "More reason to avoid spinning: priority inversion", [threads-locks.pdf](https://pages.cs.wisc.edu/~remzi/OSTEP/threads-locks.pdf), opened for this fix) says it occurred on Earth and on Mars (the Pathfinder case is cited in the chapter's references).

The tiny simulator below uses one CPU and three tasks. Without inheritance H finishes at tick 9, after M. With inheritance H finishes at tick 5. Locks in depth: [../2-concurrency/03-locks](../2-concurrency/03-locks.md) (follow-up on priority inversion) and [../2-concurrency/07-concurrency-bugs-and-deadlock](../2-concurrency/07-concurrency-bugs-and-deadlock.md).

```python
"""Priority inversion, then priority inheritance, on a tiny one-CPU simulator (OSTEP ch 28 aside).
Three tasks: L (low) holds a lock, H (high) wants it, M (medium) does not need it.
Higher number = higher priority. One tick = one step. Single-threaded, deterministic."""


def simulate(inherit):
    # each task: priority, work still to do, and when it arrives
    tasks = {
        "L": {"prio": 1, "work": 5, "arrive": 0},
        "H": {"prio": 3, "work": 2, "arrive": 1},
        "M": {"prio": 2, "work": 4, "arrive": 2},
    }
    lock_owner = None
    timeline = []
    finished = {}
    t = 0
    # L takes the lock when it first runs and keeps it for its first 3 ticks of work
    l_critical_left = 3
    while len(finished) < 3:
        ready = [n for n, k in tasks.items() if k["arrive"] <= t and k["work"] > 0]
        # L grabs the lock when it first runs
        if lock_owner is None and "L" in ready and tasks["L"]["work"] == 5:
            lock_owner = "L"
        def eff_prio(n):
            p = tasks[n]["prio"]
            # inheritance: the lock owner runs at the priority of the best task waiting for the lock
            if inherit and n == lock_owner and "H" in ready and tasks["H"]["arrive"] <= t:
                p = max(p, tasks["H"]["prio"])
            return p
        # H cannot run while L owns the lock (H needs that lock)
        runnable = [n for n in ready if not (n == "H" and lock_owner == "L")]
        pick = max(runnable, key=eff_prio)
        timeline.append(pick)
        tasks[pick]["work"] -= 1
        if pick == "L" and lock_owner == "L":
            l_critical_left -= 1
            if l_critical_left == 0:
                lock_owner = None          # L releases the lock
        if tasks[pick]["work"] == 0:
            finished[pick] = t + 1
        t += 1
    return "".join(timeline), finished


if __name__ == "__main__":
    line, done = simulate(inherit=False)
    print("no inheritance:", line, "| H finished at", done["H"])
    # M (medium) runs while H (high) waits for L: the inversion
    assert line.index("M") < line.index("H")
    line2, done2 = simulate(inherit=True)
    print("inheritance   :", line2, "| H finished at", done2["H"])
    # L runs at H's priority until it releases the lock, so H is done before M starts
    assert line2.index("H") < line2.index("M")
    assert done2["H"] < done["H"]
    print("OK")
```

Test run:

```text
no inheritance: LLMMMMLHHLL | H finished at 9
inheritance   : LLLHHMMMMLL | H finished at 5
OK
```

## 7. Common mistakes

- Using MLFQ Rule 4a/4b and forgetting the gaming problem.
- Forgetting the priority boost (starvation).
- Mixing up the **allotment** (total time at a level) and the **quantum** (one time slice).
- Saying lottery gives exact shares. It gives them in expectation.
- Starting a new stride job at pass 0.
- Setting the boost period without looking at the quantum. A boost in the middle of a quantum can tilt the shares (see the 254 / 200 / 146 split above).
- Treating priority inversion as a deadlock. Nothing is circular: H is waiting for L, and M keeps L from running.
- In CFS, thinking the time slice is fixed. It depends on sched_latency, the number of jobs, weights and min_granularity.
- Asserting a random result exactly in a test. Seed the generator and use a tolerance, or test the deterministic part (`pick_winner(jobs, 300) == "C"`).

## 8. How it shows up in the interview

Typical: "Explain MLFQ and its five rules", "How does MLFQ stop starvation?", "How can a program game MLFQ?", "Lottery vs stride?", "How does Linux schedule fairly?" A system-coding task can also ask for a **weighted fair queue** or **priority scheduler**; a delay queue for timed jobs is in [07-time-keeping-and-clocks](07-time-keeping-and-clocks.md). An algorithm cousin of lottery is weighted random pick: [T03-random-pick-with-weight](../../../algorithm-coding/example-questions/T03-random-pick-with-weight.md).

Question files: [M01-os-and-threading-mcqs](../../example-questions/M01-os-and-threading-mcqs.md), [A10-resource-allocation-facility](../../example-questions/A10-resource-allocation-facility.md) (fair sharing of a resource).

### Practice MCQs

**Q1.** Which MLFQ rule prevents starvation of long jobs?
A) Rule 1. B) Rule 3. C) Rule 4. D) Rule 5 (priority boost).
**Answer: D.**

**Q2.** With the first-attempt rules 4a/4b, how does a program game MLFQ?
A) By running longer. B) By issuing a tiny I/O just before its time slice ends, so it keeps its priority. C) By forking. D) By lowering its nice value.
**Answer: B.** Fix: count total time used at a level (new Rule 4).

**Q3.** Lottery: A has 30 tickets, B has 70. The expected share of A over many slices?
A) 30%. B) 50%. C) 70%. D) Exactly 30% in every 10 slices.
**Answer: A.** D is wrong because lottery is random.

**Q4.** Stride scheduling: A has 200 tickets, B has 100. BIG = 10,000. Strides?
A) A 50, B 100. B) A 100, B 50. C) A 200, B 100. D) A 20, B 10.
**Answer: A.** 10,000 / 200 = 50 and 10,000 / 100 = 100. In 3 quanta A runs 2, B runs 1.

**Q5.** CFS has 8 equal jobs, sched_latency 48 ms, min_granularity 6 ms. Each job's slice?
A) 4.8 ms. B) 6 ms. C) 8 ms. D) 12 ms.
**Answer: B.** 48 / 8 = 6, which equals min_granularity. (With 10 jobs it would be 4.8, then clamped to 6.)

### Likely follow-ups

- "Why not always run the shortest job?" (job length is unknown.)
- "What is the downside of a large boost period S?" (starvation lasts longer; too small and interactive jobs lose their edge. The book calls such constants voo-doo.)
- "What is the ticket-assignment problem?" (the book calls it open.)
- "What is priority inversion and how do you fix it?" (See Demo 4: inheritance, or equal priorities. Use the L / M / H story.)
- "Which one would you pick for a cloud VM host?" (the book mentions the idea of proportional share in VM hypervisor memory management, citing Waldspurger; a safe answer is "CFS-like fair share with weights", and say it is your judgment.)

## 9. Say it like this

> MLFQ guesses job length from behavior. There are several queues. The top queue has the highest priority. A new job starts at the top. If it uses up its allotment at a level, it moves down. So short and interactive jobs stay high, and long CPU jobs sink. To stop gaming, I count the total time at a level, not per burst. To stop starvation, every so often I boost all jobs to the top. Proportional share is different. In lottery, each job holds tickets, and I draw a winner each slice. It is simple, but only fair over time. Stride is the same idea with no randomness: each job has a stride, I run the lowest pass, then add the stride. The problem with stride is where to start a new job. Linux CFS does it with virtual runtime: always run the job with the lowest vruntime, kept in a red-black tree, and the nice value sets the weight.
