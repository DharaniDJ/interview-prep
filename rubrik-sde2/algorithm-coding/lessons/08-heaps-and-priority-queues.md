# 08. Heaps and priority queues

Previous: [07](07-stacks-queues-deques-monotonic.md). Next: lesson 09 sorting (AL-2). [Index](00-index.md).

## 1. The idea in plain words

A priority queue gives you the smallest (or largest) item fast. A heap is the usual way to build one.

A binary min-heap is a complete binary tree stored in an array, where every parent is smaller than or equal to its children. So the smallest item is always at index 0.

| Operation | Cost |
|---|---|
| Peek the min | O(1) |
| Push | O(log n) |
| Pop the min | O(log n) |
| Build from n items (`heapify`) | O(n) |
| Find an arbitrary item | O(n) (a heap is not sorted) |
| Remove an arbitrary item | O(n) to find, so use lazy deletion |

Index rules (0-based): parent of `i` is `(i - 1) // 2`. Children are `2i + 1` and `2i + 2`.

Python's `heapq` is a min-heap on a list. For a max-heap, push the negative value (or `(-priority, item)`).

## 2. Real-life analogy

An emergency room. Patients are not served in arrival order. The most urgent one goes next. A new, very urgent patient jumps ahead. You do not keep the whole waiting room sorted. You only need to know who is next.

## 3. Diagram

Min-heap `[1, 3, 2, 7, 4, 5]` as a tree and as an array:

```text
          1
        /   \
       3     2
      / \   /
     7   4 5

index:  0  1  2  3  4  5
value: [1, 3, 2, 7, 4, 5]
parent of index 4 = (4-1)//2 = 1  (value 3 <= 4, OK)
```

Push 0: add at the end (index 6), then "sift up" while it is smaller than its parent. Pop: take index 0, move the last item to index 0, then "sift down" by swapping with the smaller child.

```mermaid
flowchart LR
    P[push x] --> A[append at the end] --> U[sift up while smaller than parent]
    Q[pop min] --> R[take root] --> S[move last item to root] --> D[sift down with the smaller child]
```

## 4. Signals in the problem

| You see | Think |
|---|---|
| "k-th largest / smallest", "top k" | Heap of size k |
| "merge k sorted lists / streams" | Heap with one head per list |
| "median of a stream" | Two heaps (a max-heap for the low half, a min-heap for the high half) |
| "always process the cheapest / earliest next" | Heap (Dijkstra, scheduling, see [19](19-shortest-paths-dijkstra-and-a-star.md)) |
| "keep the best k while data keeps arriving" | Min-heap of size k, drop the smallest |
| "schedule tasks with cooldown", "meeting rooms" | Heap of end times or of counts |
| Small n and one query | Just sort. A heap is for repeated "next best" queries |

Top-k trick: for the k largest, use a min-heap of size k. Why min? Its root is the weakest of the top k, so it is the one to kick out when a better item arrives. Time O(n log k), space O(k), better than sorting when k is small.

## 5. Brute force then better

Kth largest: brute force is sort, O(n log n). With a size-k min-heap it is O(n log k). With quickselect it is O(n) on average, O(n^2) worst (lesson 09). On a stream, the heap is the only way that does not need the whole input.

## 6. Code

```python
import heapq
import random


# ---------- 1. A heap written by hand (to explain sift up / sift down) ----------

class MinHeap:
    def __init__(self, items=()):
        self.a = list(items)
        # Heapify: sift down from the last parent to the root. O(n) in total.
        for i in range(len(self.a) // 2 - 1, -1, -1):
            self._down(i)

    def __len__(self):
        return len(self.a)

    def peek(self):
        return self.a[0]

    def push(self, x):
        self.a.append(x)
        self._up(len(self.a) - 1)

    def pop(self):
        top = self.a[0]
        last = self.a.pop()
        if self.a:
            # Put the last item at the root, then push it down.
            self.a[0] = last
            self._down(0)
        return top

    def _up(self, i):
        while i > 0:
            parent = (i - 1) // 2
            if self.a[i] >= self.a[parent]:
                break
            self.a[i], self.a[parent] = self.a[parent], self.a[i]
            i = parent

    def _down(self, i):
        n = len(self.a)
        while True:
            smallest = i
            for c in (2 * i + 1, 2 * i + 2):
                if c < n and self.a[c] < self.a[smallest]:
                    smallest = c
            if smallest == i:
                return
            self.a[i], self.a[smallest] = self.a[smallest], self.a[i]
            i = smallest


# ---------- 2. Kth largest in a stream (LeetCode 703 style) ----------

class KthLargest:
    # Assumes there are at least k numbers after the first add, as LeetCode 703 promises. Ask the interviewer.
    def __init__(self, k, nums):
        self.k = k
        # Min-heap that holds the k largest values seen so far.
        self.heap = []
        for x in nums:
            self.add(x)

    def add(self, x):
        if len(self.heap) < self.k:
            heapq.heappush(self.heap, x)
        elif x > self.heap[0]:
            # heapreplace pops the smallest and pushes x in one step.
            heapq.heapreplace(self.heap, x)
        return self.heap[0]


def kth_largest_sort(nums, k):
    return sorted(nums, reverse=True)[k - 1]


def kth_largest_heap(nums, k):
    heap = []
    for x in nums:
        if len(heap) < k:
            heapq.heappush(heap, x)
        elif x > heap[0]:
            heapq.heapreplace(heap, x)
    return heap[0]


# ---------- 3. Top k frequent (LeetCode 347) ----------

def top_k_frequent(nums, k):
    count = {}
    for x in nums:
        count[x] = count.get(x, 0) + 1
    # nlargest uses a heap of size k inside.
    return heapq.nlargest(k, count, key=count.get)


# ---------- 4. Merge k sorted lists (LeetCode 23, on Python lists) ----------

def merge_k_sorted(lists):
    heap = []
    for li, lst in enumerate(lists):
        if lst:
            # (value, list index, position). The list index breaks ties without comparing positions.
            heap.append((lst[0], li, 0))
    heapq.heapify(heap)
    out = []
    while heap:
        val, li, pos = heapq.heappop(heap)
        out.append(val)
        if pos + 1 < len(lists[li]):
            heapq.heappush(heap, (lists[li][pos + 1], li, pos + 1))
    return out


# ---------- 5. Median of a stream with two heaps (LeetCode 295) ----------

class MedianFinder:
    def __init__(self):
        # low is a max-heap (negated values). high is a min-heap.
        self.low = []
        self.high = []

    def add(self, x):
        # Push to low, then move low's largest to high. This keeps every low <= every high.
        heapq.heappush(self.low, -x)
        heapq.heappush(self.high, -heapq.heappop(self.low))
        # Keep low the same size as high, or one bigger.
        if len(self.high) > len(self.low):
            heapq.heappush(self.low, -heapq.heappop(self.high))

    def median(self):
        if len(self.low) > len(self.high):
            return float(-self.low[0])
        return (-self.low[0] + self.high[0]) / 2


# ---------- 6. Last stone weight (LeetCode 1046): a max-heap ----------

def last_stone_weight(stones):
    heap = [-s for s in stones]
    heapq.heapify(heap)
    while len(heap) > 1:
        a = -heapq.heappop(heap)
        b = -heapq.heappop(heap)
        if a != b:
            heapq.heappush(heap, -(a - b))
    return -heap[0] if heap else 0


# ---------- 7. Lazy deletion: remove an item from a heap without searching ----------

class HeapWithRemove:
    def __init__(self):
        self.heap = []
        self.removed = {}

    def push(self, x):
        heapq.heappush(self.heap, x)

    def remove(self, x):
        # Just remember it. We throw it away when it reaches the top.
        self.removed[x] = self.removed.get(x, 0) + 1

    def _clean(self):
        while self.heap and self.removed.get(self.heap[0], 0) > 0:
            self.removed[self.heap[0]] -= 1
            heapq.heappop(self.heap)

    def peek(self):
        self._clean()
        return self.heap[0] if self.heap else None

    def pop(self):
        self._clean()
        return heapq.heappop(self.heap) if self.heap else None


if __name__ == "__main__":
    h = MinHeap([5, 3, 8, 1, 9, 2])
    out = []
    while len(h):
        out.append(h.pop())
    assert out == [1, 2, 3, 5, 8, 9]
    h = MinHeap()
    for x in (4, 1, 3):
        h.push(x)
    assert h.peek() == 1

    kl = KthLargest(3, [4, 5, 8, 2])
    assert [kl.add(x) for x in (3, 5, 10, 9, 4)] == [4, 5, 5, 8, 8]

    assert kth_largest_heap([3, 2, 1, 5, 6, 4], 2) == 5
    assert kth_largest_heap([3, 2, 3, 1, 2, 4, 5, 5, 6], 4) == 4

    assert sorted(top_k_frequent([1, 1, 1, 2, 2, 3], 2)) == [1, 2]
    assert merge_k_sorted([[1, 4, 5], [1, 3, 4], [2, 6], []]) == [1, 1, 2, 3, 4, 4, 5, 6]
    assert merge_k_sorted([]) == []

    mf = MedianFinder()
    mf.add(1)
    mf.add(2)
    assert mf.median() == 1.5
    mf.add(3)
    assert mf.median() == 2.0

    assert last_stone_weight([2, 7, 4, 1, 8, 1]) == 1
    assert last_stone_weight([]) == 0

    hr = HeapWithRemove()
    for x in (5, 2, 8):
        hr.push(x)
    hr.remove(2)
    assert hr.peek() == 5 and hr.pop() == 5 and hr.pop() == 8 and hr.pop() is None

    random.seed(5)
    for _ in range(1500):
        nums = [random.randint(-9, 9) for _ in range(random.randint(1, 12))]
        k = random.randint(1, len(nums))
        assert kth_largest_heap(nums, k) == kth_largest_sort(nums, k), (nums, k)
        mh = MinHeap(nums)
        assert [mh.pop() for _ in range(len(nums))] == sorted(nums)
        lists = [sorted(random.randint(0, 9) for _ in range(random.randint(0, 4)))
                 for _ in range(random.randint(0, 4))]
        assert merge_k_sorted(lists) == sorted(x for l in lists for x in l)
        mf, seen = MedianFinder(), []
        for x in nums:
            mf.add(x)
            seen.append(x)
            s = sorted(seen)
            n = len(s)
            want = float(s[n // 2]) if n % 2 else (s[n // 2 - 1] + s[n // 2]) / 2
            assert mf.median() == want, (seen,)
    print("sorted by heap:", out)
    print("kth largest after add 3:", KthLargest(3, [4, 5, 8, 2]).add(3))
    print("top 2 frequent:", sorted(top_k_frequent([1, 1, 1, 2, 2, 3], 2)))
    print("merge k:", merge_k_sorted([[1, 4, 5], [1, 3, 4], [2, 6], []]))
    print("last stone:", last_stone_weight([2, 7, 4, 1, 8, 1]))
    print("all ok")
```
Test run (pass):

```text
sorted by heap: [1, 2, 3, 5, 8, 9]
kth largest after add 3: 4
top 2 frequent: [1, 2]
merge k: [1, 1, 2, 3, 4, 4, 5, 6]
last stone: 1
all ok
```


## Complexity

| Function | Time | Space |
|---|---|---|
| `MinHeap` build / push / pop | O(n) / O(log n) / O(log n) | O(n) |
| `kth_largest_heap` | O(n log k) | O(k) |
| `top_k_frequent` | O(n log k) | O(n) for the counts |
| `merge_k_sorted` (N total items, k lists) | O(N log k) | O(k) heap |
| `MedianFinder` add / median | O(log n) / O(1) | O(n) |
| `last_stone_weight` | O(n log n) | O(n) |

## 7. Worked example: median of a stream, adding 5, 15, 1

| add | low (max-heap) | high (min-heap) | median |
|---|---|---|---|
| 5 | {5} | {} | 5 |
| 15 | {5} | {15} | (5 + 15) / 2 = 10 |
| 1 | {5, 1} | {15} | 5 |

Why this works: `low` holds the smaller half and `high` holds the bigger half. The median sits at the top of one heap, or between the two tops.

## 8. Worked example: top 2 largest from `[3, 1, 5, 12, 2, 11]`

Min-heap of size 2:

| x | action | heap |
|---|---|---|
| 3 | push | [3] |
| 1 | push | [1, 3] |
| 5 | 5 > root 1, replace | [3, 5] |
| 12 | 12 > 3, replace | [5, 12] |
| 2 | 2 < 5, skip | [5, 12] |
| 11 | 11 > 5, replace | [11, 12] |

The 2nd largest is the root: 11.

## 9. Common mistakes

1. Expecting `heapq` to be a max-heap. It is a min-heap. Negate values.
2. Printing the heap list and expecting sorted output. Only index 0 is guaranteed to be the smallest.
3. Pushing tuples that tie on the first value and have items that cannot be compared (like objects). Add a counter or index as a tie-breaker.
4. Using a heap of size n for top-k. Use size k.
5. Using `sorted` in a loop for "next best". That is O(n log n) each time.
6. Trying to remove from the middle with `list.remove`. It breaks the heap order and costs O(n). Use lazy deletion.
7. Using a min-heap for "k largest" but peeking at the wrong end.
8. Forgetting that `heapify` is O(n) and calling `push` n times (O(n log n)) when `heapify` is enough.

## 10. How it shows up in the interview

| Question file | Connection |
|---|---|
| [T05 task scheduler](../example-questions/T05-task-scheduler.md) | Its file uses a max-heap of remaining counts plus a cooldown queue, and also gives a counting formula |
| [D04 leaderboard](../example-questions/D04-leaderboard.md) | Top-k scores. Map for the scores + heap or sorted order for the top |
| [B02 min abs difference in last k of a stream](../example-questions/B02-min-abs-difference-last-k-stream.md) | The pack's Tier 2 item. A window of recent values and a sorted view for neighbours (see also lesson 10) |
| [T01 maximum points after enemy battles](../example-questions/T01-maximum-points-after-enemy-battles.md) | Its file is greedy: attack the cheapest enemy first, then absorb the rest (see [21](21-greedy-intervals-and-line-sweep.md)). No heap is needed |
| [B16 interval merge and line sweep](../example-questions/B16-interval-merge-line-sweep.md) | The pack says it uses a multiset. Heap with lazy deletion is the Python way |
| [G05 quicksort and mergesort from scratch](../example-questions/G05-quicksort-mergesort-from-scratch.md) | Quickselect is the O(n) average alternative to a heap for the k-th largest (lesson [09](09-sorting.md)) |
| [D07 app install order with cycles](../example-questions/D07-app-install-order-cycles.md) | Kahn's algorithm with a min-heap for the ready apps (see [18](18-topological-sort-and-union-find.md)) |
| [A01 dependency job scheduler](../../system-coding/example-questions/A01-dependency-job-scheduler.md) | A ready queue by priority or time (see [18](18-topological-sort-and-union-find.md)) |
| [A02 dependency graph with retention](../../system-coding/example-questions/A02-dependency-graph-with-retention.md) | Same family |

## 11. Practice problems

Numbers checked in doocs/leetcode.

1. LeetCode 215 Kth Largest Element in an Array.
2. LeetCode 703 Kth Largest Element in a Stream.
3. LeetCode 347 Top K Frequent Elements.
4. LeetCode 23 Merge k Sorted Lists.
5. LeetCode 295 Find Median from Data Stream.
6. LeetCode 1046 Last Stone Weight.
7. LeetCode 621 Task Scheduler.
8. LeetCode 355 Design Twitter.

## 12. Follow-ups with spoken answers

| Question | Say it like this |
|---|---|
| Why a min-heap for the k largest? | "The root of a min-heap is the smallest of my current top k. That is the one to throw out when something bigger arrives. Each step is O(log k), so the total is O(n log k)." |
| Heap or sort for the k-th largest? | "For one query on fixed data, sort is simple, O(n log n). A heap is O(n log k) and works on a stream. Quickselect is O(n) on average (lesson 09), but it needs all the data in memory." |
| How do you remove an item from the middle of a heap? | "I do not search the heap. I mark the item as removed in a dict and skip it when it reaches the top. That is lazy deletion. Each item is pushed once and popped once, so the cost stays O(log n) amortized." |
| How do you get the median of a stream? | "Two heaps. A max-heap holds the lower half, a min-heap holds the upper half, and their sizes differ by at most one. The median is a top, or the average of two tops. Add is O(log n), read is O(1)." |
| What is the cost of building a heap from n items? | "`heapify` is O(n), not O(n log n), because most nodes are near the bottom and sift down only a little. Pushing n items one by one is O(n log n)." |

## 13. Say it like this

> "I need the k largest items from a stream, so I keep a min-heap of size k. The root is the smallest of my top k. When a new item is bigger than the root, I replace the root. Each step is O(log k), so the total is O(n log k) time and O(k) space, which beats sorting when k is small.
> Python's `heapq` is a min-heap, so for a max-heap I store negative values.
> For the median of a stream I keep two heaps: a max-heap for the lower half and a min-heap for the upper half, and I keep their sizes within one of each other. Adding is O(log n), and reading the median is O(1)."

## Sources

- Rubrik doc and SDE2 pack (Dharini's files), for the question links.
- Heap operations and costs: standard textbook knowledge (CLRS ch. 6). `heapq` is a min-heap with `heappush`, `heappop`, `heapify`, `heapreplace`, `nlargest` [from memory of the Python standard library, not re-opened here].
- LeetCode numbers checked in [doocs/leetcode](https://github.com/doocs/leetcode) folder names (0023, 0215, 0295, 0347, 0355, 0621, 0703, 1046).
