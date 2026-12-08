# B03: Range Module (LC 715 style) with an interval list and a segment tree

Source: pack question bank B3: "Range modification / range updates, LC 715 Range Module style; segment tree." Tier 2 in the pack ("segment-tree range updates (LC 715 style)"). The pack also says LC 715 was corroborated by a candidate report. Pack difficulty: Hard (matched by counting: the pack prints 17 ratings for B2 to B18, so the order is reliable).
I did not open LeetCode. The method names and the half-open `[left, right)` rule below are from my memory of the public problem. Check them against the real statement before you rely on them. [GUESS]
Back to the [questions index](00-index.md). Related: [22-segment-tree-and-fenwick-tree](../lessons/22-segment-tree-and-fenwick-tree.md), [21-greedy-intervals-and-line-sweep](../lessons/21-greedy-intervals-and-line-sweep.md), [B16-interval-merge-line-sweep](B16-interval-merge-line-sweep.md).

## 1. The prompt in my own words

Build a class that tracks which numbers are "covered".

- `add_range(left, right)`: cover every number in `[left, right)`.
- `remove_range(left, right)`: uncover every number in `[left, right)`.
- `query_range(left, right)`: is every number in `[left, right)` covered?

Think of a long street with lamps. Add range turns lamps on. Remove range turns them off. Query asks "is the whole block lit?".

## 2. What the interviewer tests

- Half-open ranges, and touching ranges (`[1,3)` and `[3,5)`).
- A simple correct answer first (sorted interval list + `bisect`).
- The segment tree with lazy "assign", and a **dynamic** tree (nodes made on demand) because the range is huge.
- Can you say when each one is better?

## 3. Clarifying questions, with default answers

| Question | Default answer |
|---|---|
| Is the range `[left, right)` (right excluded)? | Yes. |
| Numbers range? | `0 <= left < right <= 1e9` [GUESS, from the public problem]. |
| How many calls? | Up to about 1e4 to 1e5 [GUESS]. |
| Do touching ranges merge? | Yes, in the list version. |
| Is the query true for a range covered by two touching adds? | Yes. |
| Empty range (`left == right`)? | I would return true for a query and do nothing for add/remove. I ask first. |

## 4. Assumptions

- Half-open ranges. Integer points.
- The tree covers `[0, 1e9)`.
- No thread safety needed (it is a follow-up).

## 5. Brute force, with code and cost

Keep a Python `set` of covered integers. Add and remove loop over every number. Cost: O(right - left) per call. With a range up to 1e9, that is impossible. It is `Model` in the code and I use it only to check the two real versions on `[0, 60)`.

## 6. Thought process to the better approach

**Approach A: sorted interval list.**
Keep the covered parts as sorted, disjoint intervals in two lists: `starts` and `ends`. Both are sorted, so `bisect` works.

- `query(l, r)`: find the last interval with `start <= l`. It must also have `end >= r`. Because touching intervals are merged, one interval has to hold the whole range. O(log n).
- `add(l, r)`: find the first interval whose `end >= l` and the first whose `start > r`. All intervals between them touch the new range. Replace them with one interval: min of starts, max of ends.
- `remove(l, r)`: find the intervals that overlap. Keep the left piece of the first one and the right piece of the last one. Drop the rest.
- The `starts[i:j] = [...]` slice change shifts the list: O(n) worst case. For up to about 1e5 intervals this is fast enough in practice.

**Approach B: dynamic segment tree with lazy assign.**
Think of the street cut in halves, then quarters, and so on, about 30 times. Each node knows its state: `0` nothing covered, `1` all covered, `2` mixed.

- Add range: set nodes that sit fully inside the range to `1`. Split a node only when the range cuts it.
- Remove range: the same, with `0`.
- Query: stop early at a node with state `1` (answer true) or `0` (answer false). Mixed nodes ask both children.
- Lazy idea: a node that is all `1` or all `0` does not make children until we need them. When we cut it, we copy its state to two new children (`_push`).
- After an update, if both children are the same uniform value, the parent takes that value and **releases both children** (their ids go on a free list and are reused). A node that is fully set to 0 or 1 releases its children too. So the tree stays small.

Cost: O(log 1e9) = about 30 steps per call, in time, and at most about 2 × 30 new nodes per call. Nodes are released when a part of the tree becomes uniform again, so the number of live nodes follows the number of distinct range ends, not the number of calls.

| | Interval list | Dynamic segment tree |
|---|---|---|
| Code size | short | longer |
| Query | O(log n) | O(log R) |
| Add / remove | O(n) worst (list splice) | O(log R) |
| Memory | O(n) | O(range ends × log R) |
| Easy to get wrong | edge indexes with bisect | push-down, merge up |

Pick: the list when the number of intervals is moderate. The tree when updates are many and need a worst-case log bound. I code the list first (about 10 minutes) and the tree if time remains or the interviewer asks.

## 7. Optimal Python code

Both classes are in one script, with a point-set model for random testing.

```python
import random
from bisect import bisect_left, bisect_right

# Both classes use half-open ranges [left, right), the way the public Range Module problem does.
# [ASSUMPTION] 0 <= left < right <= 10**9.
LIMIT = 10**9


# Approach A: sorted list of disjoint covered intervals, in two parallel lists.
class RangeModuleList:
    def __init__(self):
        self.starts = []
        self.ends = []

    # Cover [left, right): merge with every interval it touches. O(n) worst case (list splice), O(log n) search.
    def add_range(self, left, right):
        # first interval whose end >= left (touching counts, so [1,3) + [3,5) becomes [1,5))
        i = bisect_left(self.ends, left)
        # first interval whose start > right
        j = bisect_right(self.starts, right)
        if i < j:
            left = min(left, self.starts[i])
            right = max(right, self.ends[j - 1])
        self.starts[i:j] = [left]
        self.ends[i:j] = [right]

    # True when the whole [left, right) is covered. One interval must hold it all. O(log n).
    def query_range(self, left, right):
        # last interval whose start <= left
        i = bisect_right(self.starts, left) - 1
        return i >= 0 and self.ends[i] >= right

    # Uncover [left, right): cut or drop every interval it overlaps. O(n) worst case.
    def remove_range(self, left, right):
        # first interval whose end > left, and first interval whose start >= right
        i = bisect_right(self.ends, left)
        j = bisect_left(self.starts, right)
        if i >= j:
            return
        new_s, new_e = [], []
        # keep the left piece of the first overlapped interval
        if self.starts[i] < left:
            new_s.append(self.starts[i])
            new_e.append(left)
        # keep the right piece of the last overlapped interval
        if self.ends[j - 1] > right:
            new_s.append(right)
            new_e.append(self.ends[j - 1])
        self.starts[i:j] = new_s
        self.ends[i:j] = new_e


# Approach B: dynamic segment tree over [0, LIMIT) with lazy "assign" flags. O(log LIMIT) per call.
class RangeModuleTree:
    # state of a node: 0 = nothing covered, 1 = everything covered, 2 = mixed (look at children)
    # A uniform node (0 or 1) has no children. Freed node ids are reused, so memory follows the live shape.
    def __init__(self):
        self.state = [0]
        self.lc = [-1]
        self.rc = [-1]
        # ids of nodes that were released and can be reused
        self.free = []

    # Number of nodes in use right now.
    def live_nodes(self):
        return len(self.state) - len(self.free)

    # Make a node with the given state (reusing a freed id when there is one) and return its id.
    def _new(self, st):
        if self.free:
            i = self.free.pop()
            self.state[i] = st
            self.lc[i] = -1
            self.rc[i] = -1
            return i
        self.state.append(st)
        self.lc.append(-1)
        self.rc.append(-1)
        return len(self.state) - 1

    # Drop the whole subtree under node. The node itself stays. Uses a stack, so no deep recursion.
    def _release(self, node):
        stack = [self.lc[node], self.rc[node]]
        self.lc[node] = self.rc[node] = -1
        while stack:
            i = stack.pop()
            if i == -1:
                continue
            stack.append(self.lc[i])
            stack.append(self.rc[i])
            self.free.append(i)

    # A uniform node hands its value down to two new children before we cut it.
    def _push(self, node):
        if self.lc[node] == -1:
            st = self.state[node]
            self.lc[node] = self._new(st)
            self.rc[node] = self._new(st)

    # Set [ql, qr) to value v inside node covering [lo, hi).
    def _update(self, node, lo, hi, ql, qr, v):
        if ql <= lo and hi <= qr:
            self.state[node] = v
            # the whole node is uniform now, so its old children are not needed
            self._release(node)
            return
        self._push(node)
        mid = (lo + hi) // 2
        if ql < mid:
            self._update(self.lc[node], lo, mid, ql, qr, v)
        if qr > mid:
            self._update(self.rc[node], mid, hi, ql, qr, v)
        a, b = self.state[self.lc[node]], self.state[self.rc[node]]
        if a == b and a != 2:
            # both children are the same and uniform: this node is uniform too, and the children go away
            self.state[node] = a
            self._release(node)
        else:
            self.state[node] = 2

    # True when every point of [ql, qr) inside node [lo, hi) is covered.
    def _query(self, node, lo, hi, ql, qr):
        st = self.state[node]
        if st != 2:
            return st == 1
        mid = (lo + hi) // 2
        if ql < mid and not self._query(self.lc[node], lo, mid, ql, qr):
            return False
        if qr > mid and not self._query(self.rc[node], mid, hi, ql, qr):
            return False
        return True

    def add_range(self, left, right):
        self._update(0, 0, LIMIT, left, right, 1)

    def remove_range(self, left, right):
        self._update(0, 0, LIMIT, left, right, 0)

    def query_range(self, left, right):
        return self._query(0, 0, LIMIT, left, right)


# Reference model: a plain set of integer points, only for small ranges.
class Model:
    def __init__(self):
        self.pts = set()

    def add_range(self, l, r):
        self.pts |= set(range(l, r))

    def remove_range(self, l, r):
        self.pts -= set(range(l, r))

    def query_range(self, l, r):
        return all(p in self.pts for p in range(l, r))


if __name__ == "__main__":
    for cls in (RangeModuleList, RangeModuleTree):
        m = cls()
        m.add_range(10, 20)
        m.remove_range(14, 16)
        # the three queries of the public example
        assert m.query_range(10, 14) is True
        assert m.query_range(13, 15) is False
        assert m.query_range(16, 17) is True
        # touching ranges merge
        m2 = cls()
        m2.add_range(1, 3)
        m2.add_range(3, 5)
        assert m2.query_range(1, 5) is True
        # empty module
        assert cls().query_range(0, 1) is False
        # huge range
        m3 = cls()
        m3.add_range(0, LIMIT)
        m3.remove_range(500, 501)
        assert m3.query_range(0, 500) and not m3.query_range(499, 502)
        assert m3.query_range(501, LIMIT)
    # random operations against the point-set model, on [0, 60)
    rnd = random.Random(5)
    for _ in range(200):
        a, b, c = RangeModuleList(), RangeModuleTree(), Model()
        for _ in range(40):
            l = rnd.randint(0, 58)
            r = rnd.randint(l + 1, 60)
            op = rnd.choice("arq")
            if op == "q":
                assert a.query_range(l, r) == b.query_range(l, r) == c.query_range(l, r), (l, r)
            elif op == "a":
                a.add_range(l, r); b.add_range(l, r); c.add_range(l, r)
            else:
                a.remove_range(l, r); b.remove_range(l, r); c.remove_range(l, r)
    # node growth: 100000 add/remove calls on [0, 1e9). Live nodes follow the number of distinct range ends, not the number of calls.
    same = RangeModuleTree()
    for i in range(100000):
        if i % 2:
            same.remove_range(1000, 5000000)
        else:
            same.add_range(1000, 5000000)
    print("100000 calls, same range: nodes in use =", same.live_nodes())
    assert same.live_nodes() < 200
    rnd2 = random.Random(8)
    grow = RangeModuleTree()
    for i in range(100000):
        l = rnd2.randint(0, LIMIT - 2)
        r = rnd2.randint(l + 1, LIMIT)
        if i % 2:
            grow.remove_range(l, r)
        else:
            grow.add_range(l, r)
    print("100000 calls, random ranges: nodes in use =", grow.live_nodes(), "of", len(grow.state), "ids made")
    # list keeps itself disjoint and sorted
    m = RangeModuleList()
    for l, r in [(5, 8), (1, 2), (2, 4), (7, 12)]:
        m.add_range(l, r)
    print("list state after adds:", list(zip(m.starts, m.ends)))
    assert list(zip(m.starts, m.ends)) == [(1, 4), (5, 12)]
    print("all asserts passed")
```

## 8. Dry run on a small input

The public-style example. `add(10, 20)`, `remove(14, 16)`, then queries.

List version:

| Call | starts | ends | Note |
|---|---|---|---|
| add(10, 20) | [10] | [20] | one interval |
| remove(14, 16) | [10, 16] | [14, 20] | the interval is cut in two: left piece [10,14), right piece [16,20) |
| query(10, 14) | | | last start <= 10 is 10, end 14 >= 14 → True |
| query(13, 15) | | | last start <= 13 is 10, end 14 < 15 → False |
| query(16, 17) | | | last start <= 16 is 16, end 20 >= 17 → True |

Tree version: `add(10, 20)` marks a few nodes `1`. `remove(14, 16)` splits the nodes on the way down and sets the nodes inside [14, 16) to `0`. The parents become `2` (mixed). A query for [13, 15) reaches the `0` node and returns False.

## 9. Tests and edge cases

Public-style example on both classes, touching ranges, an empty module, a huge range with a one-point hole, a node-count test (100,000 add and remove calls on `[0, 1e9)`: the same range over and over ends with 1 live node, and random ranges end with the live count printed in the run below), then 200 random runs of 40 mixed operations on `[0, 60)` where the list, the tree and the point-set model must always agree.

### Test run

```text
$ python3 b03.py
100000 calls, same range: nodes in use = 1
100000 calls, random ranges: nodes in use = 787 of 1397 ids made
list state after adds: [(1, 4), (5, 12)]
all asserts passed
(exit code 0)
```

## 10. Complexity

| | add | remove | query | Space |
|---|---|---|---|---|
| List | O(n) worst | O(n) worst | O(log n) | O(n) |
| Segment tree | O(log R) | O(log R) | O(log R) | O(range ends × log R) |

`n` = number of disjoint intervals. `R` = size of the number range (1e9, so about 30).

## 11. How to present it in a 45-minute round

| Minutes | What I do |
|---|---|
| 0-5 | Restate. Ask about half-open, range of numbers, number of calls. |
| 5-8 | Say the set solution and why it fails at 1e9. |
| 8-25 | Code and test the interval list. |
| 25-28 | Say the cost of the list. Ask "do you want a worst-case log bound?" |
| 28-40 | Explain the three node states. Code the dynamic tree. |
| 40-45 | Random test against the model. Say the trade-off table. |

## 12. Follow-ups, with spoken answers

**Q: Can the tree be built with arrays and no recursion?**
"Yes, with an explicit stack. For depth 30, recursion is fine in Python."

**Q: Memory for the tree?**
"Each update makes at most about 60 new nodes. When a node becomes all covered or all uncovered, I release its children to a free list and reuse them later. So live nodes follow the number of distinct range ends. My test does 100,000 add and remove calls. Repeating one range ends with 1 live node. Random ranges end with the number printed in the run above. Before I added the free list, the same random test made about 4.5 million nodes."

**Q: How would you count how many numbers are covered?**
"Keep a `count` in each node. A node with state 1 has `hi - lo`. A mixed node sums its children."

**Q: Thread-safe?**
"One lock around each call. The GIL does not make the multi-step update atomic. Or a reader-writer lock: queries share, updates are exclusive. See [A04-reader-writer-lock](../../system-coding/example-questions/A04-reader-writer-lock.md)."

## 13. Common mistakes

- Treating `[l, r]` as closed when the problem is half-open.
- Not merging touching ranges, so a query on `[1, 5)` fails after adding `[1,3)` and `[3,5)`.
- `remove` that forgets the right piece of the last overlapped interval.
- A tree that stores state 1 on a parent but does not push it down before splitting.
- Not merging up after the update, so the tree never shrinks and queries slow down.
- Recursion on a segment tree over `[0, 1e9)` creating nodes for the whole range at the start.

## 14. Say it like this

"I treat ranges as half-open, so the right end is not included. The range is up to a billion, so I cannot keep every point.

My first answer keeps the covered parts as sorted, separate intervals in two lists, starts and ends. With bisect I find the intervals that touch the new range. For add, I replace all of them with one big interval. For remove, I keep the left piece of the first one and the right piece of the last one. For query, I find the last interval that starts at or before the left end. It must reach the right end. This is log n for the search, and a list splice for the change.

If the interviewer wants a worst-case log bound, I use a dynamic segment tree. Each node is all covered, none covered, or mixed. I only create children when a range cuts a node. After the update, if two children are the same, the parent takes that value. Each call is about 30 steps.

I will test both with a simple point set on a small range."
