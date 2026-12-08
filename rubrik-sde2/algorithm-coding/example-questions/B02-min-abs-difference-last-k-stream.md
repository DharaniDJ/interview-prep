# B02: Minimum absolute difference among the last K items of a stream

Source: pack question bank B2: "Minimum absolute difference in a stream: for each item, min difference among the last K elements." The pack lists it in Tier 2 ("very likely"). Pack difficulty: Medium-hard, two reports (matched by counting: the pack prints 17 ratings for B2 to B18, so the order is reliable).
Back to the [questions index](00-index.md). Related: [09-sorting](../lessons/09-sorting.md), [10-binary-search](../lessons/10-binary-search.md), [08-heaps-and-priority-queues](../lessons/08-heaps-and-priority-queues.md).

## 1. The prompt in my own words

Numbers arrive one by one. After each number, tell me the smallest `|a - b|` over any two numbers in the last K numbers. Before there are two numbers, there is no answer.

## 2. What the interviewer tests

- Do you see that only **neighbours in sorted order** can give the smallest gap?
- Can you keep a sorted window with `bisect`, and say the real cost of `list.insert`?
- Can you keep the minimum gap when items leave the window? (This is the hard part.)
- Do you know the "balanced tree" idea, even if Python has none in the standard library?

## 3. Clarifying questions, with default answers

| Question | Default answer |
|---|---|
| Does the window include the current item? | Yes: the last K items, including the new one. |
| Two items needed? What to return with fewer? | Return `None`. |
| Are values integers? Duplicates? | Integers. Duplicates allowed, gap 0. |
| How big are K and the stream? | K up to about 1e3-1e5, stream up to 1e5-1e6 [GUESS]. Ask. |
| Do I return one answer per item, or only the latest? | One per item. |
| Is it a different question: "new item vs the previous K"? | I ask. I also solve it as a variant. |

## 4. Assumptions

- The default is "the last K items, including the new one".
- Values fit in Python ints.
- Standard library only. No `sortedcontainers`.

## 5. Brute force, with code and cost

For each item, slice the last K items, sort, scan neighbours. Cost: O(n · K log K) time, O(K) space. With K = 1e5 and n = 1e6 that is far too slow. It is `brute` in the code, used only for checking.

## 6. Thought process to the better approach

**Step 1.** The smallest gap among a set of numbers is always between two numbers that are neighbours when sorted. So keep the window sorted. A new number only creates two new gaps: with its lower neighbour and with its upper neighbour. It also breaks one old gap (the pair that was adjacent and is now split by it).

**Step 2.** Items also leave. When the oldest item leaves, two gaps disappear and one new gap (between its two neighbours) appears.

**Step 3.** We need "the minimum of a set of gaps, with adds and removes". A plain min-heap can add but cannot remove from the middle. Use **lazy deletion**: keep a dict `gap -> count`, and a min-heap of gap values. To remove a gap, just lower its count. When reading the minimum, pop heap tops whose count is 0.

Think of a class photo line sorted by height. If one student sits down, the neighbours of that student now stand next to each other. Only two small things change, not the whole line.

**Step 4. The tree idea.** The sorted Python list has O(log K) search, but `list.insert` and `del` shift items, so O(K) per step. It is very fast in practice (it is one `memmove`), as the timing below shows. A balanced tree (AVL, red-black, or a skip list) gives O(log K) per insert and delete, and gives predecessor and successor in O(log K). Python has no such type in the standard library. In an interview I say: "I use a sorted list with bisect. If K is huge, I would switch to a balanced tree or a blocked sorted list." I do not build a tree unless asked.

Cost per item: O(log K) search + O(K) shift (very small constant) + O(log K) for the heap. Total O(n · K) worst case in theory, but about 0.4 s for 200,000 items with K = 1000.

## 7. Optimal Python code

```python
import heapq
import random
from collections import deque
from bisect import bisect_left, insort


# Brute force: for every item, sort the last K items and look at neighbours. O(n * K log K).
def brute(stream, k):
    out = []
    for i in range(len(stream)):
        window = sorted(stream[max(0, i - k + 1): i + 1])
        if len(window) < 2:
            out.append(None)
        else:
            out.append(min(b - a for a, b in zip(window, window[1:])))
    return out


class WindowMinGap:
    # Keeps the last k items. Answers: smallest difference between any two items in the window.
    def __init__(self, k):
        self.k = k
        # arrival order, so we know which item leaves
        self.order = deque()
        # the window, sorted
        self.sorted = []
        # gap value -> how many adjacent pairs have this gap
        self.gap_count = {}
        # min-heap of gap values; entries with count 0 are stale and skipped (lazy delete)
        self.gap_heap = []

    # Add one adjacent-pair gap.
    def _add_gap(self, g):
        self.gap_count[g] = self.gap_count.get(g, 0) + 1
        heapq.heappush(self.gap_heap, g)

    # Remove one adjacent-pair gap (heap entry stays until it reaches the top).
    def _del_gap(self, g):
        self.gap_count[g] -= 1

    # Put x into the sorted window and fix the gaps around it. O(K) for the list shift, O(log K) for search.
    def _insert(self, x):
        s = self.sorted
        i = bisect_left(s, x)
        has_lo = i > 0
        has_hi = i < len(s)
        if has_lo and has_hi:
            # the pair (lo, hi) is no longer adjacent
            self._del_gap(s[i] - s[i - 1])
        if has_lo:
            self._add_gap(x - s[i - 1])
        if has_hi:
            self._add_gap(s[i] - x)
        s.insert(i, x)

    # Take one copy of x out of the sorted window and fix the gaps around it.
    def _remove(self, x):
        s = self.sorted
        i = bisect_left(s, x)
        has_lo = i > 0
        has_hi = i + 1 < len(s)
        if has_lo:
            self._del_gap(x - s[i - 1])
        if has_hi:
            self._del_gap(s[i + 1] - x)
        if has_lo and has_hi:
            # the two neighbours become adjacent
            self._add_gap(s[i + 1] - s[i - 1])
        del s[i]

    # Feed one item. Returns the min difference in the last k items, or None if fewer than 2.
    def add(self, x):
        self.order.append(x)
        self._insert(x)
        if len(self.order) > self.k:
            self._remove(self.order.popleft())
        # drop stale tops
        while self.gap_heap and self.gap_count[self.gap_heap[0]] == 0:
            heapq.heappop(self.gap_heap)
        return self.gap_heap[0] if len(self.sorted) >= 2 else None


# Variant: smallest |x - y| between the NEW item and the previous k items. Only two neighbours matter.
def new_vs_window(stream, k):
    out = []
    s = []
    for i, x in enumerate(stream):
        if s:
            j = bisect_left(s, x)
            best = None
            if j < len(s):
                best = s[j] - x
            if j > 0:
                d = x - s[j - 1]
                best = d if best is None else min(best, d)
            out.append(best)
        else:
            out.append(None)
        insort(s, x)
        if i >= k:
            # the item that is now k+1 steps old leaves the window
            old = stream[i - k]
            del s[bisect_left(s, old)]
    return out


if __name__ == "__main__":
    # small example, k = 3
    w = WindowMinGap(3)
    got = [w.add(x) for x in [10, 4, 7, 20, 21, 5]]
    assert got == brute([10, 4, 7, 20, 21, 5], 3) == [None, 6, 3, 3, 1, 1]
    # k = 1 never has two items
    w = WindowMinGap(1)
    assert [w.add(x) for x in [1, 2, 3]] == [None, None, None]
    # duplicates give gap 0
    w = WindowMinGap(3)
    assert [w.add(x) for x in [5, 5, 9]] == [None, 0, 0]
    # K larger than the stream: nothing leaves, answer is the smallest gap so far
    w = WindowMinGap(100)
    data = [9, 1, 5, 4]
    assert [w.add(x) for x in data] == brute(data, 100) == [None, 8, 4, 1]
    # random tests against brute force
    rnd = random.Random(7)
    for _ in range(300):
        k = rnd.randint(1, 8)
        data = [rnd.randint(-20, 20) for _ in range(rnd.randint(1, 40))]
        w = WindowMinGap(k)
        assert [w.add(x) for x in data] == brute(data, k), (k, data)
    # variant: new item against previous k items
    assert new_vs_window([10, 4, 7, 20], 2) == [None, 6, 3, 13]
    # 200000 items finish quickly
    import time
    data = [rnd.randint(0, 10**9) for _ in range(200000)]
    w = WindowMinGap(1000)
    t = time.monotonic()
    for x in data:
        w.add(x)
    print("200000 items, k=1000: %.2fs" % (time.monotonic() - t))
    print("example output:", got)
    print("all asserts passed")
```

## 8. Dry run on a small input

Stream `[10, 4, 7, 20, 21, 5]`, K = 3.

| Arrive | Window (sorted) | Gaps in the window | Answer |
|---|---|---|---|
| 10 | [10] | none | None |
| 4 | [4, 10] | 6 | 6 |
| 7 | [4, 7, 10] | 3, 3 | 3 |
| 20 | last 3 are 4, 7, 20 (10 left) → [4, 7, 20] | 3, 13 | 3 |
| 21 | last 3: 7, 20, 21 → [7, 20, 21] | 13, 1 | 1 |
| 5 | last 3: 20, 21, 5 → [5, 20, 21] | 15, 1 | 1 |

(The row for 20: the oldest item, 10, leaves. Gaps 3 and 3 become a single gap 4→7 = 3 and 7→20 = 13.)

## 9. Tests and edge cases

Small example, K = 1, duplicates, K larger than the stream, 300 random streams against brute force, the variant "new item vs previous K", and a 200,000-item timing.

### Test run

```text
$ python3 b02.py
200000 items, k=1000: 0.44s
example output: [None, 6, 3, 3, 1, 1]
all asserts passed
(exit code 0)
```

## 10. Complexity

| | Time per item | Space |
|---|---|---|
| Brute force | O(K log K) | O(K) |
| Sorted list + heap with lazy delete | O(log K) search + O(K) memmove + O(log K) heap | O(K) |
| With a balanced tree | O(log K) | O(K) |

The lazy heap can keep stale entries. Stale entries are removed when they reach the top, so the heap holds O(n) entries in the worst case. [Note: if memory matters, rebuild the heap when it is much bigger than K.]

## 11. How to present it in a 45-minute round

| Minutes | What I do |
|---|---|
| 0-5 | Restate. Ask the questions. Fix "window includes current item". |
| 5-9 | Brute force and its cost. |
| 9-15 | Say "only sorted neighbours matter". Draw the insert and the remove cases. |
| 15-20 | Say lazy deletion and why a plain heap fails. |
| 20-35 | Write the class. Say what each helper does. |
| 35-42 | Dry run on the 6-number example. Test K = 1 and duplicates. |
| 42-45 | Say the balanced-tree upgrade and the variant. |

## 12. Follow-ups, with spoken answers

**Q: `list.insert` is O(K). Is that OK?**
"In theory it is O(K). In practice it is one fast memory move, so for K up to maybe 1e5 it is fine. For a bigger K, I would use a balanced tree or a list of small sorted blocks."

**Q: What if the question is only about the new item and the K items before it?**
"Then I only need its predecessor and successor in the window. That is two bisect lookups. `new_vs_window` in the code does that. No heap is needed."

**Q: Why not a heap only?**
"A heap cannot remove an item from the middle. I would use lazy deletion. That is what I did for the gaps."

**Q: What if there are duplicates?**
"Two equal values give a gap of 0. The new gap 0 goes into `gap_count[0]`, so the heap top is 0 until one of the two equal values leaves the window. The code handles this, and the test with `[5, 5, 9]` checks it."

**Q: What if K is larger than the stream?**
"Nothing leaves the window, so the answer is the smallest gap among all items so far. The code never removes anything in that case. Test: `WindowMinGap(100)` on a short stream must match the brute force."

**Q: Is `list.insert` the best you can do?**
"A sorted Python list costs O(K) per insert and delete, and bisect finds the place in O(log K). A balanced tree would give O(log K) for all of it, but Python has no such type in the standard library."

**Q: What if values are floats?**
"The same code works. I would be careful that equal-looking gaps are equal as floats, since the gap dict uses them as keys."

**Q: Make it thread-safe.**
"One lock around `add`. The GIL does not make this multi-step update atomic. I would ask if reads of the answer need to be consistent with the window."

## 13. Common mistakes

- Comparing the new item with all K items. That is O(K) per item.
- Forgetting to add the gap between the two neighbours when an item leaves.
- Forgetting that adding an item splits an old gap.
- Deleting from the sorted list by value with `remove`: this removes the first equal item, which is fine for equal numbers, but it is O(K) with no bisect. Use `bisect_left`.
- Not handling duplicates: gap 0 appears several times, so a set of gaps loses counts. Use a count dict.
- Returning 0 or -1 for "fewer than two items" without asking.

## 14. Say it like this

"I read the question as: after each number, give the smallest difference in the last K numbers, including the new one.

The key fact: the smallest difference in a group is always between two neighbours in sorted order. So I keep the window sorted. I find the place with bisect.

When a number comes in, it makes two new gaps, with its lower and upper neighbours. It also splits one old gap. When the oldest number leaves, two gaps go away, and one new gap appears between its neighbours.

I need the smallest gap. I keep a count of each gap value, and a min-heap of gap values. To remove a gap, I only lower its count. When I read the minimum, I pop tops that have count zero. This is lazy deletion.

Inserting into a Python list is O(K), but it is a fast memory move. If K is very large, I would use a balanced tree. Let me code it, and compare with brute force on random input."
