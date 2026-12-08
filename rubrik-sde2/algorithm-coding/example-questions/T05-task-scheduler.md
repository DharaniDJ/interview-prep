# T05. Task Scheduler

> Tier 3 breadth question. LeetCode 621, "Task Scheduler". Number and title checked against the doocs/leetcode GitHub folder `0621.Task Scheduler`.
> Related lessons: [heaps and priority queues](../lessons/08-heaps-and-priority-queues.md), [greedy](../lessons/21-greedy-intervals-and-line-sweep.md). Back to [index](00-index.md).

## 1. The prompt (my words)

You have a list of tasks, each one a letter. One task runs per time slot. You can also idle. Two runs of the **same** letter must have at least `n` slots between them. Return the fewest slots to finish all tasks.

Example: `AAABBB`, `n = 2` gives 8: `A B _ A B _ A B`.

## 2. What the interviewer tests

- Greedy thinking: the most frequent task is the bottleneck.
- A formula, or a heap simulation, and the ability to move between them.
- Careful with ties on the top count.

## 3. Clarifying questions

| Question | Default answer I assume |
|---|---|
| Must I output the schedule? | No, only the length. |
| `n = 0`? | Answer is `len(tasks)`. |
| Tasks other than capital letters? | Any hashable value works. |
| Empty list? | 0. |

## 4. Assumptions

- `n >= 0`.
- Idle slots are allowed and count as time.

## 5. Brute force

Simulate time slot by slot. Keep a max-heap of remaining counts and a queue of tasks that are cooling down. Each slot run the task with the most copies left.

```python
import heapq
from collections import Counter, deque


def least_interval_sim(tasks: list[str], n: int) -> int:
    # Max-heap of remaining counts (negated). Cooling queue holds (ready_time, -count).
    heap = [-c for c in Counter(tasks).values()]
    heapq.heapify(heap)
    cooling: deque[tuple[int, int]] = deque()
    t = 0
    while heap or cooling:
        t += 1
        # A task whose cooldown ended can run again.
        if cooling and cooling[0][0] == t:
            heapq.heappush(heap, cooling.popleft()[1])
        if heap:
            c = heapq.heappop(heap) + 1
            # Still has copies left: it must wait n more slots.
            if c:
                cooling.append((t + n + 1, c))
        # If the heap is empty this tick is idle.
    return t


if __name__ == "__main__":
    assert least_interval_sim(list("AAABBB"), 2) == 8
    assert least_interval_sim(list("AAABBB"), 0) == 6
    assert least_interval_sim(list("AAAAAABCDEFG"), 2) == 16
    assert least_interval_sim([], 3) == 0
    print("sim ok", least_interval_sim(list("AAABBB"), 2))
```

Test run:

```text
sim ok 8
```

Complexity: time `O(T log K)` where `T` is the answer length and `K` the number of distinct tasks. Space `O(K)`. This is a good answer already. It is "brute" only compared with the formula. The truly exhaustive checker is inside the tested script below (small inputs only).

## 6. Thought process

1. Let `top` be the highest count, for example 3 copies of `A`.
2. `A` needs a gap of `n` between copies. So build `top - 1` full frames of width `n + 1`: `A . . | A . . | A`. 
3. The last row has the tasks that tie for the top count. Say `tied` tasks. So the last row has `tied` slots.
4. Frames length: `(top - 1) * (n + 1) + tied`.
5. Other tasks fill the dots. If there are so many tasks that they overflow the dots, there are no idle slots and the answer is just `len(tasks)`.
6. Answer: `max(len(tasks), (top - 1) * (n + 1) + tied)`.

Picture for `AAABBB`, `n = 2`:

```text
frame 1: A B _
frame 2: A B _
last   : A B
total  : 3 + 3 + 2 = 8
```

## 7. Optimal code

```python
import heapq
import random
from collections import Counter, deque


def least_interval(tasks: list[str], n: int) -> int:
    if not tasks:
        return 0
    counts = Counter(tasks).values()
    top = max(counts)
    # How many task types share the top count.
    tied = sum(1 for c in counts if c == top)
    # Frames: (top-1) full frames of width n+1, then a last row with the tied tasks.
    frame_answer = (top - 1) * (n + 1) + tied
    # If there are plenty of different tasks there are no idle slots: answer is len(tasks).
    return max(len(tasks), frame_answer)


def sim(tasks, n):
    heap = [-c for c in Counter(tasks).values()]
    heapq.heapify(heap)
    cooling = deque()
    t = 0
    while heap or cooling:
        t += 1
        if cooling and cooling[0][0] == t:
            heapq.heappush(heap, cooling.popleft()[1])
        if heap:
            c = heapq.heappop(heap) + 1
            if c:
                cooling.append((t + n + 1, c))
    return t


def exhaustive(tasks, n):
    # Tiny exact search: state = (remaining counts, last-run times). Try every choice incl. idle.
    kinds = sorted(set(tasks))
    cnt = tuple(tasks.count(k) for k in kinds)
    best = [10**9]

    def go(cnt, last, t):
        if t >= best[0]:
            return
        if not any(cnt):
            best[0] = t
            return
        for i, c in enumerate(cnt):
            if c and (last[i] is None or t - last[i] > n):
                nc = cnt[:i] + (c - 1,) + cnt[i + 1:]
                nl = last[:i] + (t,) + last[i + 1:]
                go(nc, nl, t + 1)
        go(cnt, last, t + 1)

    go(cnt, tuple(None for _ in kinds), 0)
    return best[0]


if __name__ == "__main__":
    assert least_interval(list("AAABBB"), 2) == 8
    assert least_interval(list("AAABBB"), 0) == 6
    assert least_interval(list("AAAAAABCDEFG"), 2) == 16
    assert least_interval([], 3) == 0
    assert least_interval(list("A"), 100) == 1
    assert least_interval(list("AABB"), 5) == 8
    random.seed(5)
    for _ in range(150):
        ts = [random.choice("ABC") for _ in range(random.randint(1, 6))]
        n = random.randint(0, 3)
        assert least_interval(ts, n) == sim(ts, n) == exhaustive(ts, n), (ts, n)
    print("best ok", least_interval(list("AAABBB"), 2), "150 random cases: formula == simulation == exhaustive")
```

## 8. Dry run

`AAABBB`, `n = 2`.

| Item | Value |
|---|---|
| counts | A: 3, B: 3 |
| `top` | 3 |
| `tied` | 2 (A and B) |
| frames | `(3 - 1) * (2 + 1) + 2 = 8` |
| `len(tasks)` | 6 |
| answer | `max(6, 8) = 8` |

## 9. Tests

The script checks the examples, `n = 0`, an empty list, one task with a big `n`, and 150 random small cases. Each case is checked three ways: the formula, the heap simulation, and an exhaustive search over every choice (including idle).

Test run:

```text
best ok 8 150 random cases: formula == simulation == exhaustive
```

## 10. Complexity

| | Time | Space |
|---|---|---|
| Heap simulation | `O(T log K)` | `O(K)` |
| Formula | `O(N)` for counting, `O(K)` for the max and ties | `O(K)` |

`N` = number of tasks. If tasks are capital letters, `K <= 26`, so space is `O(1)`.

## 11. 45-minute plan

| Minute | What I do |
|---|---|
| 0-3 | Prompt, clarifying questions. |
| 3-10 | Draw the frames for `AAABBB`. Say heap simulation. |
| 10-18 | Derive the formula and the `max` with `len(tasks)`. |
| 18-26 | Code the formula. |
| 26-32 | Dry run. |
| 32-40 | Tests. Mention the heap version as a cross-check. |
| 40-45 | Follow-ups. |

## 12. Follow-ups

| Question | Spoken answer |
|---|---|
| Why `max` with `len(tasks)`? | The formula counts the frame slots. If other tasks overflow the idle slots, they just extend the schedule with no idle. Then the length is the number of tasks. |
| Output the schedule too? | Use the heap simulation and write the chosen task in each slot. |
| Same letters must be rearranged so none are adjacent? | That is a different problem (reorganize string). It uses the same heap idea with `n = 1`. [GUESS: I did not check the LeetCode number, so I do not print it.] |
| Different cooldown for each task? | The formula breaks. I would use the heap simulation with a per-task cooldown. |

## 13. Common mistakes

- Forgetting ties: using `+ 1` instead of `+ tied` for the last row.
- Forgetting the `max` with `len(tasks)`.
- Using `top * (n + 1)` and not removing the last gap.
- Simulating with a heap but not putting a task back after its cooldown.

## 14. Say it like this

"The task with the most copies decides the shape. If it has `top` copies, I need `top - 1` frames of width `n + 1`, and a last row for every task that ties for the top count. That is `(top - 1) * (n + 1) + tied`. Other tasks go in the empty spots. If there are so many that no idle slot is left, the answer is just the number of tasks. So I return the bigger of the two. It is `O(N)` time. I also wrote a heap simulation and an exhaustive search, and on 150 random small cases all three agreed."
