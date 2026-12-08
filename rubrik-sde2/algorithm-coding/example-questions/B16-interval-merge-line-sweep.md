# B16. Interval merge, line sweep and a multiset

> Pack ID: B16, "Interval merge + line sweep + multiset". The pack does not give the exact problem. I teach two parts: plain merge, then a sweep with a multiset (the skyline-style problem). The second part is **[GUESS]** about what the interview asked.
> Related: [greedy, intervals and line sweep lesson](../lessons/21-greedy-intervals-and-line-sweep.md), [B07](B07-overlapping-intervals-memory.md) (overlapping intervals). Back to [index](00-index.md).

## 1. The prompt (my words)

Part A. Given intervals `[start, end]`, merge all that overlap or touch.

Part B [GUESS]. Each interval has a value and is active on `[start, end)`. At every coordinate, the "score" is the **largest** value among the active intervals (0 if none). Return the points where the score changes, as `(x, new_score)`.

Example: `(1,5,3), (2,4,5), (6,8,2)` gives `[(1,3), (2,5), (4,3), (5,0), (6,2), (8,0)]`.

## 2. What the interviewer tests

- Sort first, then scan.
- Events: an "add" at `start` and a "remove" at `end`.
- A multiset, because the same value can be active twice, and you must remove one copy.
- Handling many events at the same x before reading the answer.

## 3. Clarifying questions

| Question | Default answer I assume |
|---|---|
| Are ends included? | For merge: touching intervals merge. For the sweep: end is excluded. |
| Are inputs sorted? | No. |
| Duplicates values? | Yes. Use a multiset. |
| Size? | Up to 1e5 intervals. [GUESS] |
| Negative or zero values? | Values are positive. Zero means "no interval". |

## 4. Assumptions

- `start < end` for each interval.
- Python has no built-in multiset. I use a sorted list with `bisect`.

## 5. Brute force

Part A brute force: compare every pair repeatedly until nothing merges (O(n^2) or worse). I skip its code and show the sorted scan below.

Part B brute force: for every distinct coordinate, loop over all intervals.

```python
def skyline_brute(intervals):
    # intervals: (start, end, value), active on [start, end). Return change points (x, max_value).
    xs = sorted({x for s, e, v in intervals for x in (s, e)})
    res = []
    prev = 0
    for x in xs:
        # Check every interval at every coordinate: O(n) per point.
        cur = max([v for s, e, v in intervals if s <= x < e], default=0)
        if cur != prev:
            res.append((x, cur))
            prev = cur
    return res


if __name__ == "__main__":
    assert skyline_brute([(1, 5, 3), (2, 4, 5), (6, 8, 2)]) == [(1, 3), (2, 5), (4, 3), (5, 0), (6, 2), (8, 0)]
    assert skyline_brute([]) == []
    print("brute ok", skyline_brute([(1, 5, 3), (2, 4, 5), (6, 8, 2)]))
```

Test run:

```text
brute ok [(1, 3), (2, 5), (4, 3), (5, 0), (6, 2), (8, 0)]
```

Complexity: O(n^2) time, O(n) space.

## 6. Thought process

Part A. Sort by start. Keep the last merged interval. If the next start is at most the last end, extend the end. Else start a new one.

```python
def merge_intervals(intervals):
    # Sort by start so overlapping intervals sit next to each other.
    out = []
    for s, e in sorted(intervals):
        if out and s <= out[-1][1]:
            # Overlap or touch: extend the last interval.
            out[-1][1] = max(out[-1][1], e)
        else:
            out.append([s, e])
    return out


if __name__ == "__main__":
    assert merge_intervals([[1, 3], [2, 6], [8, 10], [15, 18]]) == [[1, 6], [8, 10], [15, 18]]
    assert merge_intervals([[1, 4], [4, 5]]) == [[1, 5]]
    assert merge_intervals([]) == []
    assert merge_intervals([[1, 10], [2, 3]]) == [[1, 10]]
    print("merge ok", merge_intervals([[1, 3], [2, 6], [8, 10], [15, 18]]))
```

Test run:

```text
merge ok [[1, 6], [8, 10], [15, 18]]
```

Part B. Turn each interval into two events: add at `start`, remove at `end`. Sort events by x. Walk through them. Keep the active values in a multiset. After all events at the same x, read the maximum. If it changed, record `(x, max)`.

Real-life picture: people walk into and out of a room. At each moment you want the tallest person inside. When two people of the same height are inside and one leaves, the other still counts. That is why a plain set fails and a multiset is needed.

| Multiset choice | Add | Remove | Max |
|---|---|---|---|
| Sorted list + `bisect` | O(n) shift, fast in practice | O(n) | O(1) |
| Heap + lazy delete | O(log n) | O(log n) later | O(log n) |
| Balanced tree (not in Python stdlib) | O(log n) | O(log n) | O(log n) |

I use the sorted list because the task asked for it. It is simple and the shift is a fast memory move.

## 7. Optimal code

```python
from bisect import bisect_left, insort


def skyline(intervals):
    # intervals: (start, end, value), active on [start, end). Return change points (x, max_value).
    events = []
    for s, e, v in intervals:
        # Kind 0 = add, 1 = remove. Both are handled together per x below.
        events.append((s, 0, v))
        events.append((e, 1, v))
    events.sort()
    # Multiset of active values: a sorted list. Max is the last item.
    active = []
    res = []
    prev = 0
    i = 0
    while i < len(events):
        x = events[i][0]
        # Apply every event at this x before reading the max.
        while i < len(events) and events[i][0] == x:
            _, kind, v = events[i]
            if kind == 0:
                insort(active, v)
            else:
                # Remove one copy of v.
                active.pop(bisect_left(active, v))
            i += 1
        cur = active[-1] if active else 0
        if cur != prev:
            res.append((x, cur))
            prev = cur
    return res


if __name__ == "__main__":
    assert skyline([(1, 5, 3), (2, 4, 5), (6, 8, 2)]) == [(1, 3), (2, 5), (4, 3), (5, 0), (6, 2), (8, 0)]
    assert skyline([]) == []
    # Touching intervals: removal and add at the same x leave no gap.
    assert skyline([(1, 3, 4), (3, 5, 4)]) == [(1, 4), (5, 0)]
    # Same value twice: multiset keeps both copies.
    assert skyline([(1, 4, 7), (2, 3, 7)]) == [(1, 7), (4, 0)]
    import random
    random.seed(4)

    def brute(iv):
        xs = sorted({x for s, e, v in iv for x in (s, e)})
        out, prev = [], 0
        for x in xs:
            cur = max([v for s, e, v in iv if s <= x < e], default=0)
            if cur != prev:
                out.append((x, cur))
                prev = cur
        return out

    for _ in range(500):
        iv = []
        for _ in range(random.randint(0, 6)):
            s = random.randint(0, 10)
            iv.append((s, s + random.randint(1, 5), random.randint(1, 5)))
        assert skyline(iv) == brute(iv), iv
    print("opt ok", skyline([(1, 5, 3), (2, 4, 5), (6, 8, 2)]))
```

## 7B. Strict O(n log n): heap with lazy delete

A heap cannot remove a value from the middle. So when a value leaves, I only note it in a `removed` count. When that value reaches the top of the heap, I pop it then. The heap holds negative values, because Python's `heapq` is a min-heap.

The script checks it against the sorted-list version on 500 random inputs.

```python
import heapq
from bisect import bisect_left, insort


def skyline_heap(intervals):
    # intervals: (start, end, value), active on [start, end). Return change points (x, max_value).
    events = []
    for s, e, v in intervals:
        events.append((s, 0, v))
        events.append((e, 1, v))
    events.sort()
    # Max-heap by storing negative values.
    heap = []
    # removed[v] = how many copies of v left but are still inside the heap.
    removed = {}
    res = []
    prev = 0
    i = 0
    while i < len(events):
        x = events[i][0]
        # Apply every event at this x before reading the max.
        while i < len(events) and events[i][0] == x:
            _, kind, v = events[i]
            if kind == 0:
                heapq.heappush(heap, -v)
            else:
                # Lazy delete: just note it. Pop it later when it reaches the top.
                removed[v] = removed.get(v, 0) + 1
            i += 1
        # Clean the top while it is a value that already left.
        while heap and removed.get(-heap[0], 0) > 0:
            removed[-heap[0]] -= 1
            heapq.heappop(heap)
        cur = -heap[0] if heap else 0
        if cur != prev:
            res.append((x, cur))
            prev = cur
    return res


def skyline_sorted_list(intervals):
    events = []
    for s, e, v in intervals:
        events.append((s, 0, v))
        events.append((e, 1, v))
    events.sort()
    active, res, prev, i = [], [], 0, 0
    while i < len(events):
        x = events[i][0]
        while i < len(events) and events[i][0] == x:
            _, kind, v = events[i]
            if kind == 0:
                insort(active, v)
            else:
                active.pop(bisect_left(active, v))
            i += 1
        cur = active[-1] if active else 0
        if cur != prev:
            res.append((x, cur))
            prev = cur
    return res


if __name__ == "__main__":
    import random

    assert skyline_heap([(1, 5, 3), (2, 4, 5), (6, 8, 2)]) == [(1, 3), (2, 5), (4, 3), (5, 0), (6, 2), (8, 0)]
    assert skyline_heap([]) == []
    assert skyline_heap([(1, 3, 4), (3, 5, 4)]) == [(1, 4), (5, 0)]
    assert skyline_heap([(1, 4, 7), (2, 3, 7)]) == [(1, 7), (4, 0)]
    random.seed(6)
    for _ in range(500):
        iv = []
        for _ in range(random.randint(0, 8)):
            s = random.randint(0, 10)
            iv.append((s, s + random.randint(1, 5), random.randint(1, 5)))
        assert skyline_heap(iv) == skyline_sorted_list(iv), iv
    print("heap ok", skyline_heap([(1, 5, 3), (2, 4, 5), (6, 8, 2)]))
```

Test run:

```text
heap ok [(1, 3), (2, 5), (4, 3), (5, 0), (6, 2), (8, 0)]
```

Complexity: time O(n log n), space O(n). Every value is pushed once and popped once.

## 8. Dry run: `(1,5,3), (2,4,5), (6,8,2)`

| x | Events | Active (sorted) | Max | Output |
|---|---|---|---|---|
| 1 | add 3 | [3] | 3 | (1,3) |
| 2 | add 5 | [3,5] | 5 | (2,5) |
| 4 | remove 5 | [3] | 3 | (4,3) |
| 5 | remove 3 | [] | 0 | (5,0) |
| 6 | add 2 | [2] | 2 | (6,2) |
| 8 | remove 2 | [] | 0 | (8,0) |

## 9. Tests and real output

Test run:

```text
opt ok [(1, 3), (2, 5), (4, 3), (5, 0), (6, 2), (8, 0)]
```

Edge cases covered: empty input, touching intervals `(1,3)` and `(3,5)` with equal value (no change point in the middle), duplicate values (one copy removed), 500 random cases against the brute force.

## 10. Complexity

| | Time | Space |
|---|---|---|
| Merge | O(n log n) | O(n) |
| Sweep, brute force | O(n^2) | O(n) |
| Sweep, sorted list | O(n log n) to sort + O(n^2) worst for list shifts | O(n) |
| Sweep, heap with lazy delete (section 7B) | O(n log n) | O(n) |

Honest note: `insort` and `pop(index)` shift items, so the worst case is O(n^2). For 1e5 items this is still fast in practice. The heap version in section 7B is the strict O(n log n) one.

## 11. 45-minute plan

| Minutes | Do |
|---|---|
| 0-4 | Prompt. Clarify end edges. |
| 4-9 | Merge: sort and scan. Write it (short). |
| 9-14 | Part B: brute force and its cost. |
| 14-22 | Events, same-x batching, multiset. |
| 22-35 | Code. |
| 35-42 | Dry run. Touching intervals. |
| 42-45 | Follow-ups. |

## 12. Follow-ups (spoken)

- **Heap instead of sorted list?** Yes. It is coded in section 7B. Push values. Keep a `removed` count dict. When reading the max, pop while the top has a pending removal. This is lazy delete. It gives strict O(n log n).
- **Why process all events at one x together?** Otherwise I output fake change points in the middle of a batch, for example when one interval ends exactly where another starts.
- **Count the max overlap (meeting rooms)?** Same sweep with +1 and -1, no multiset.
- **Memory when intervals do not fit?** Process in sorted order from disk, streaming. Compare with [B07](B07-overlapping-intervals-memory.md).

## 13. Common mistakes

- Reading the max after each event, not after each x.
- Using a set instead of a multiset.
- Merge: using `<` instead of `<=` when touching intervals should merge. Ask which one.
- Removing a value that is not in the list. `pop(bisect_left(...))` would remove a wrong item silently. Add an assert if unsure.

## 14. Say it like this

"For merging, I sort by start and extend the last interval when the next one overlaps. For the max-value problem, I make two events per interval: add at the start and remove at the end. I sort the events and go through them. I keep active values in a sorted list, which works as a multiset, so the max is the last item. I apply every event at the same x first, then read the max. If it changed, I record the point. Sorting is O of n log n. List insert and remove shift items, so worst case is O of n squared, and the heap with lazy delete fixes that."
