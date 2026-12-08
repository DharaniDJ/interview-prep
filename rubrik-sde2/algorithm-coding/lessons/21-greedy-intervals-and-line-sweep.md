# Lesson 21: Greedy, Intervals and Line Sweep

Previous: [20](20-dynamic-programming.md). Next: [22](22-segment-tree-and-fenwick-tree.md). [Index](00-index.md).

The pack's DSA bank has "overlapping intervals plus memory-management discussion" (B7) and "interval merge + line sweep + multiset" (B16). This lesson is the base for both.

## 1. The idea in plain words

**Greedy:** at each step take the choice that looks best now, and never undo it. It is right only when you can prove that the local best choice does not hurt the final answer.

**Intervals:** each item is a pair `[start, end]`. Most tasks begin with **sorting**: by start to merge, by end to pick the most non-overlapping ones.

**Line sweep:** turn each interval into two events (a start and an end). Sort all events. Walk the line from left to right and keep a running count.

### Real-life analogy

One meeting room, many requests. To fit the most meetings, always pick the meeting that **ends first**. It leaves the most room for the rest. For line sweep: stand at the door and count people. Someone enters: +1. Someone leaves: -1. The biggest count you saw is the number of rooms you need.

## 2. Diagram

```
Meetings: [0,30] [5,10] [15,20]

time:   0    5    10   15   20   30
        |-------------------------| A
             |----|                 B
                       |----|       C

events: (0,+1) (5,+1) (10,-1) (15,+1) (20,-1) (30,-1)
count :   1      2       1       2       1       0     -> max 2 rooms
```

```
Merge: sort by start
[1,3] [2,6] [8,10] [15,18]
 |---|
   |-----|            2 <= 3 : overlap, extend end to 6
              |--|    8 > 6  : new block
```

## 3. Signals in a problem

| You read | Pattern |
|---|---|
| "merge overlapping", "insert interval" | sort by start, extend last block |
| "maximum number of non-overlapping" | sort by end, greedy |
| "minimum number to remove so none overlap" | total minus max non-overlapping |
| "how many rooms", "maximum overlap", "busiest time" | line sweep, or min-heap of end times |
| "booking calendar", "double booking" | sweep, or sorted structure |
| "jump", "reach the end", "gas station" | greedy with a running best |
| "minimum number of arrows or points to cover all" | sort by end |
| "can a simple rule always be best?" | try to break it with a small example |

## 4. How to check a greedy rule

1. Write the rule in one sentence.
2. Try to break it with a tiny example (3 or 4 items).
3. Give the exchange argument: "if the best answer does not take my choice, I can swap it in and not get worse."
4. If you cannot, think DP (lesson 20).

Example: "sort by start, pick when free" fails. Intervals [0,100], [1,2], [3,4]: it takes [0,100] and gets 1. Sorting by end gets 2.

## 5. Template code

The script has: max non-overlapping, merge, min rooms (sweep and heap), jump game, max overlap, and `max_active_at_events`. The last one is the "multiset" part of B16: the max value among the active intervals at each event time. It uses a heap with lazy deletion. It ends with asserts and a random check against brute force.

```python
import heapq
import random
from itertools import combinations


# Greedy: most non-overlapping intervals. Sort by END, take if start >= last end
def max_non_overlapping(intervals):
    count, last_end = 0, float("-inf")
    for s, e in sorted(intervals, key=lambda x: x[1]):
        if s >= last_end:
            count += 1
            last_end = e
    return count


# Merge overlapping intervals. Sort by start, extend the last block
def merge(intervals):
    out = []
    for s, e in sorted(intervals):
        if out and s <= out[-1][1]:
            out[-1][1] = max(out[-1][1], e)
        else:
            out.append([s, e])
    return out


# Line sweep: minimum rooms. +1 at start, -1 at end; at a tie, end comes first
def min_rooms(intervals):
    events = []
    for s, e in intervals:
        events.append((s, 1))
        events.append((e, -1))
    # (-1) sorts before (+1), so a meeting ending at t frees the room for one starting at t
    events.sort()
    cur = best = 0
    for _, d in events:
        cur += d
        best = max(best, cur)
    return best


# Same answer with a min-heap of end times (shows the greedy idea)
def min_rooms_heap(intervals):
    heap = []
    for s, e in sorted(intervals):
        if heap and heap[0] <= s:
            heapq.heapreplace(heap, e)
        else:
            heapq.heappush(heap, e)
    return len(heap)


# Greedy: jump game. Track the farthest reachable index
def can_jump(nums):
    far = 0
    for i, x in enumerate(nums):
        if i > far:
            return False
        far = max(far, i + x)
    return True


# Line sweep on a number line: max overlap point for [start, end) booking
def max_overlap(intervals):
    diff = {}
    for s, e in intervals:
        diff[s] = diff.get(s, 0) + 1
        diff[e] = diff.get(e, 0) - 1
    cur = best = 0
    for t in sorted(diff):
        cur += diff[t]
        best = max(best, cur)
    return best


# "Multiset" with a heap and lazy deletion: max value among active [s, e) items
# at each event time. Python has no multiset, so dead items stay in the heap
# and are thrown away only when they reach the top.
def max_active_at_events(items):
    # items: (start, end, value). Returns {time: max active value or None}
    events = sorted({t for s, e, v in items for t in (s, e)})
    by_start = sorted(items)
    heap, i, out = [], 0, {}
    for t in events:
        while i < len(by_start) and by_start[i][0] <= t:
            s, e, v = by_start[i]
            # negate the value: heapq is a min-heap
            heapq.heappush(heap, (-v, e))
            i += 1
        # lazy delete: drop the top while it already ended
        while heap and heap[0][1] <= t:
            heapq.heappop(heap)
        out[t] = -heap[0][0] if heap else None
    return out


def brute_max_active(items):
    events = sorted({t for s, e, v in items for t in (s, e)})
    res = {}
    for t in events:
        vals = [v for s, e, v in items if s <= t < e]
        res[t] = max(vals) if vals else None
    return res


def brute_non_overlapping(intervals):
    for r in range(len(intervals), 0, -1):
        for combo in combinations(intervals, r):
            ordered = sorted(combo, key=lambda x: x[1])
            if all(ordered[i][1] <= ordered[i + 1][0] for i in range(len(ordered) - 1)):
                return r
    return 0


def brute_rooms(intervals):
    times = {t for s, e in intervals for t in (s, e)}
    return max((sum(1 for s, e in intervals if s <= t < e) for t in times), default=0)


def brute_jump(nums):
    reach = {0}
    for i in range(len(nums)):
        if i in reach:
            reach |= set(range(i, min(len(nums), i + nums[i] + 1)))
    return len(nums) - 1 in reach


if __name__ == "__main__":
    iv = [[1, 3], [2, 4], [3, 5], [6, 8]]
    assert max_non_overlapping(iv) == 3
    assert merge([[1, 3], [2, 6], [8, 10], [15, 18]]) == [[1, 6], [8, 10], [15, 18]]
    assert merge([[1, 4], [4, 5]]) == [[1, 5]]
    meet = [[0, 30], [5, 10], [15, 20]]
    assert min_rooms(meet) == min_rooms_heap(meet) == 2
    assert min_rooms([[1, 2], [2, 3]]) == 1
    assert can_jump([2, 3, 1, 1, 4]) is True
    assert can_jump([3, 2, 1, 0, 4]) is False
    assert max_overlap([(1, 5), (2, 6), (4, 8)]) == 3
    assert merge([[1, 2], [3, 4]]) == [[1, 2], [3, 4]]
    assert max_active_at_events([(0, 5, 3), (1, 3, 7), (2, 8, 4)]) == {0: 3, 1: 7, 2: 7, 3: 4, 5: 4, 8: None}
    # random check against brute force
    random.seed(21)
    for _ in range(300):
        raw = []
        for _ in range(random.randint(1, 6)):
            a = random.randint(0, 8)
            raw.append((a, a + random.randint(1, 5)))
        lst = [list(x) for x in raw]
        assert max_non_overlapping(lst) == brute_non_overlapping(lst)
        assert min_rooms(lst) == min_rooms_heap(lst) == max_overlap(lst) == brute_rooms(lst)
        merged = merge([x[:] for x in lst])
        assert all(merged[i][1] < merged[i + 1][0] for i in range(len(merged) - 1))
        covered = lambda blocks: {t for s0, e0 in blocks for t in range(s0, e0)}
        assert covered(merged) == covered(lst)
        items = [(a, b, random.randint(1, 9)) for a, b in raw]
        assert max_active_at_events(items) == brute_max_active(items)
        nums = [random.randint(0, 3) for _ in range(random.randint(1, 7))]
        assert can_jump(nums) == brute_jump(nums)
    print("max non-overlapping:", max_non_overlapping(iv), "| rooms:", min_rooms(meet), "| merged:", merge([[1, 3], [2, 6], [8, 10], [15, 18]]))
    print("active max by time:", max_active_at_events([(0, 5, 3), (1, 3, 7), (2, 8, 4)]))
    print("greedy + sweep: all asserts passed")
```

### Test run

```text
max non-overlapping: 3 | rooms: 2 | merged: [[1, 6], [8, 10], [15, 18]]
active max by time: {0: 3, 1: 7, 2: 7, 3: 4, 5: 4, 8: None}
greedy + sweep: all asserts passed
```

Exit code: 0

## 6. Brute force, then thought process, then better approach

**Brute force for "how many rooms":** for every time point, count the meetings that cover it. With times up to 10^9, impossible. With n meetings, check each of the 2n boundary times against n meetings: O(n^2).

**Thought process:** the count only changes at a start or an end. So I only need those times. Sort them and keep a running total.

**Better approach:** sort 2n events: O(n log n). One pass: O(n).

**Tie rule.** If a meeting ends at 10 and another starts at 10, they do not overlap for half-open `[s, e)` meetings. Sorting `(time, delta)` puts `-1` before `+1`, so the end is counted first. Ask the interviewer if `[1,2]` and `[2,3]` overlap.

## 7. Complexity

| Task | Time | Space |
|---|---|---|
| Merge intervals | O(n log n) | O(n) |
| Max non-overlapping | O(n log n) | O(1) extra |
| Min rooms (sweep or heap) | O(n log n) | O(n) |
| Jump game | O(n) | O(1) |

The sort is the slowest step in each.

## 8. Worked examples with dry runs

**Example 1: max non-overlapping.** [[1,3],[2,4],[3,5],[6,8]]. Sort by end: [1,3],[2,4],[3,5],[6,8].

| Interval | last_end before | Take? | last_end after | count |
|---|---|---|---|---|
| [1,3] | -inf | yes | 3 | 1 |
| [2,4] | 3 | no (2 < 3) | 3 | 1 |
| [3,5] | 3 | yes (3 >= 3) | 5 | 2 |
| [6,8] | 5 | yes | 8 | 3 |

**Example 2: merge.** [[1,4],[4,5]]: start 4 <= end 4, so they merge into [1,5]. If the problem says touching ends do not overlap, change `<=` to `<`.

**Example 3: heap version of rooms.** Meetings sorted by start: [0,30], [5,10], [15,20]. Heap holds end times.
- [0,30]: heap empty, push 30. heap = [30].
- [5,10]: smallest end 30 > 5, need a new room. push 10. heap = [10,30].
- [15,20]: smallest end 10 <= 15, reuse that room. replace 10 with 20. heap = [20,30].
Size 2. Answer 2.

**Example 4: jump game [3,2,1,0,4].** far = 3 after index 0. At index 4, `4 > far` (3). Return False.

## 9. Common mistakes

- Sorting by the wrong key (start instead of end for the "max count" problem).
- `<` vs `<=` on touching intervals. Ask first.
- Merging: using the new end instead of `max(old_end, new_end)`. [1,10] then [2,3] would shrink the block.
- In a sweep, sorting `(time, +1)` before `(time, -1)` on a tie. You overcount.
- Mutating the input list when you did not need to. `sorted()` returns a copy.
- Claiming greedy is right with no argument. Give a short exchange argument.

## 10. How it shows up in the interview

- [B07-overlapping-intervals-memory](../example-questions/B07-overlapping-intervals-memory.md): overlapping intervals plus a memory-management discussion (the pack's wording).
- [B16-interval-merge-line-sweep](../example-questions/B16-interval-merge-line-sweep.md): the pack says "interval merge + line sweep + multiset". The multiset part: when you must also know the max of an active set, a sorted container or a heap with lazy deletion helps. Python has no built-in multiset. Say so, and use a heap with lazy deletion: push `(-value, end)`, and pop the top only while it already ended. The script shows it. A `dict` of counts plus a heap also works.
- [T05-task-scheduler](../example-questions/T05-task-scheduler.md): a greedy counting problem.
- [T01-maximum-points-after-enemy-battles](../example-questions/T01-maximum-points-after-enemy-battles.md): a greedy game. I opened the file: one cheap enemy is a points machine, and the answer is a short formula (the file says LC 3207).

The pack lists "interval merge and line sweep" in the contest-style set. Expect one.

## 11. Practice problems

1. Merge intervals.
2. Insert interval into a sorted list.
3. Non-overlapping intervals: the minimum number to remove.
4. Meeting rooms II (min rooms).
5. Minimum number of arrows to burst balloons.
6. Car pooling (sweep with capacity).
7. My calendar: reject a booking that overlaps.
8. Jump game I and II.

## 12. Say it like this

> "This is an interval problem. I will sort first. To fit the most meetings I sort by end time, because the meeting that ends first leaves the most room. If one meeting is not in the best answer, I can swap in the earliest-ending one and not lose anything. That is my exchange argument. The cost is the sort, O(n log n).
> For the number of rooms, I turn every meeting into a start event and an end event, sort them, and keep a running count. On a tie I process the end first, so touching meetings can share a room. I will confirm that rule with you."

## 13. Follow-ups

**Q: Meeting rooms: heap or sweep, which is faster?**
A: Both are O(n log n) because of the sort. The sweep sorts 2n events and then does one pass. The heap sorts n meetings and does n heap steps, each O(log n). They are the same order. I pick the sweep for a short answer, and the heap when I also need to know which room is free.

**Q: Why sort by end time, not start time?**
A: The meeting that ends first leaves the most free time. If the best answer does not use it, I can swap it in and lose nothing. Sorting by start fails on [0,100],[1,2],[3,4]: it takes the long one and gets 1, not 2.

**Q: Python has no multiset. What do you do?**
A: I use a heap with lazy deletion. Dead items stay in the heap until they reach the top, and then I pop them. Each item is pushed and popped once, so the total is O(n log n).

**Q: Do touching intervals overlap?**
A: I ask. For `[1,4]` and `[4,5]` the merge code treats them as one block (`<=`). For rooms I process the end first on a tie, so they can share a room.

## 14. Sources

- Pack DSA bank: B7 (overlapping intervals and memory management), B16 (interval merge, line sweep and multiset), T01 (opened: greedy). The pack's tiers list "interval merge and line sweep".
- Standard algorithms knowledge. Each script was run (see "Test run").
