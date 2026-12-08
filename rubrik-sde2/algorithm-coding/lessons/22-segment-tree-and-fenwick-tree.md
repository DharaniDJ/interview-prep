# Lesson 22: Segment Tree (with Lazy Propagation) and Fenwick Tree

Previous: [21](21-greedy-intervals-and-line-sweep.md). Next: [23](23-design-data-structures-lru-and-snapshots.md). [Index](00-index.md).

The pack's DSA bank has B3: "Range modification / range updates, LC 715 Range Module style; segment tree." This lesson is the base for it. The full problem lives in [B03-range-module-segment-tree](../example-questions/B03-range-module-segment-tree.md).

## 1. The idea in plain words

You have an array. You get many questions of two kinds: "change a range" and "ask about a range" (sum, min, max). A plain loop is O(n) per question. A segment tree makes both O(log n).

**Segment tree:** a tree where each node stores the answer for a range. The root covers everything. Each child covers half.

**Lazy propagation:** when a whole range gets "+5", do not touch every leaf. Put a note on the node: "everything below owes +5". Pass the note down only when you need to go below.

**Fenwick tree (binary indexed tree):** a short array that answers prefix sums and point updates in O(log n). Smaller and faster code than a segment tree, but it does fewer things.

### Real-life analogy

A company with managers. The CEO knows the total salary of the company. Each VP knows the total of their department. To ask "total for floors 3 to 7", you only talk to the few managers whose groups fit inside. For lazy: the CEO announces "everyone gets +100". The manager writes it on a sticky note and tells the team only when someone asks about a person.

## 2. Diagram

```
arr = [1,2,3,4,5]            segment tree (sum)

                [0..4]=15
               /         \
         [0..2]=6        [3..4]=9
         /     \          /    \
    [0..1]=3  [2]=3    [3]=4  [4]=5
     /   \
  [0]=1 [1]=2

Fenwick (1-indexed) each slot i covers the range (i - lowbit(i), i]
 index: 1   2   3   4   5
 covers:[1] [1-2] [3] [1-4] [5]
 prefix(5) = t[5] + t[4]        (5 -> 4 -> 0: drop lowest set bit)
```

## 3. Signals in a problem

| You read | Think |
|---|---|
| "range sum or min or max" plus "update", both many times | segment tree or Fenwick |
| "add X to all in [l, r]" and later "sum of [l, r]" | segment tree with lazy |
| only point update and prefix or range sum | Fenwick |
| "count of smaller elements to the right" | Fenwick over values |
| "track ranges added and removed" (Range Module) | segment tree, or sorted interval list |
| no updates at all | prefix sums (lesson 04) are enough |
| offline, static, min or max | sparse table [GUESS: not in the pack] |

Pick the smallest tool. If there are no updates, use prefix sums. If there are only point updates and sums, use Fenwick.

## 4. Template code

The script has `SegTree` (range add, range sum, lazy), `Fenwick`, `count_inversions` (Fenwick with coordinate compression), and `SegTreeAssign` (range assign, range sum). Random tests check each against a plain list or a brute-force loop.

**Assign tag vs add tag.** Two "add" tags combine by adding them: +3 then +4 is +7. Two "assign" tags do not add. The newer assign replaces the older one: set to 2, then set to 7, is just set to 7. So when I push an assign tag, I overwrite the child's sum and tag. The Range Module in [B03-range-module-segment-tree](../example-questions/B03-range-module-segment-tree.md) uses this "assign" idea with a dynamic tree; the file also has the simpler sorted interval list.

**Counting inversions.** For each number, count how many larger numbers came before it. Compress the values to ranks 1..m, and ask the Fenwick for how many seen values have a rank at most this one. O(n log n), against O(n^2) for the double loop.

```python
import random


# Segment tree: range add, range sum, with lazy propagation. 0-indexed, inclusive ranges
class SegTree:
    def __init__(self, arr):
        self.n = len(arr)
        self.sum = [0] * (4 * self.n)
        # lazy[node] = pending add for every element under node
        self.lazy = [0] * (4 * self.n)
        self._build(1, 0, self.n - 1, arr)

    def _build(self, node, lo, hi, arr):
        if lo == hi:
            self.sum[node] = arr[lo]
            return
        mid = (lo + hi) // 2
        self._build(2 * node, lo, mid, arr)
        self._build(2 * node + 1, mid + 1, hi, arr)
        self.sum[node] = self.sum[2 * node] + self.sum[2 * node + 1]

    # apply a pending add to a node, and remember it for the children
    def _apply(self, node, lo, hi, val):
        self.sum[node] += val * (hi - lo + 1)
        self.lazy[node] += val

    # push my pending add down to both children
    def _push(self, node, lo, hi):
        if self.lazy[node]:
            mid = (lo + hi) // 2
            self._apply(2 * node, lo, mid, self.lazy[node])
            self._apply(2 * node + 1, mid + 1, hi, self.lazy[node])
            self.lazy[node] = 0

    def add(self, l, r, val, node=1, lo=0, hi=None):
        if hi is None:
            hi = self.n - 1
        if r < lo or hi < l:
            return
        if l <= lo and hi <= r:
            self._apply(node, lo, hi, val)
            return
        self._push(node, lo, hi)
        mid = (lo + hi) // 2
        self.add(l, r, val, 2 * node, lo, mid)
        self.add(l, r, val, 2 * node + 1, mid + 1, hi)
        self.sum[node] = self.sum[2 * node] + self.sum[2 * node + 1]

    def query(self, l, r, node=1, lo=0, hi=None):
        if hi is None:
            hi = self.n - 1
        if r < lo or hi < l:
            return 0
        if l <= lo and hi <= r:
            return self.sum[node]
        self._push(node, lo, hi)
        mid = (lo + hi) // 2
        return (self.query(l, r, 2 * node, lo, mid)
                + self.query(l, r, 2 * node + 1, mid + 1, hi))


# Fenwick tree (BIT): point add, prefix sum. 1-indexed inside
class Fenwick:
    def __init__(self, n):
        self.n = n
        self.t = [0] * (n + 1)

    # add val at position i (0-indexed)
    def add(self, i, val):
        i += 1
        while i <= self.n:
            self.t[i] += val
            # jump to the next block that covers i
            i += i & -i

    # sum of positions 0..i
    def prefix(self, i):
        i += 1
        s = 0
        while i > 0:
            s += self.t[i]
            # drop the lowest set bit
            i -= i & -i
        return s

    def range_sum(self, l, r):
        return self.prefix(r) - (self.prefix(l - 1) if l else 0)


# Inversions: pairs i < j with a[i] > a[j]. Fenwick counts how many bigger values came before
def count_inversions(a):
    # coordinate compression: rank each value from 1
    ranks = {v: r for r, v in enumerate(sorted(set(a)), 1)}
    fw = Fenwick(len(ranks) + 1)
    total = 0
    for i, x in enumerate(a):
        r = ranks[x]
        # items seen so far = i; those with rank <= r are not bigger
        total += i - fw.prefix(r - 1)
        fw.add(r - 1, 1)
    return total


# Segment tree with range ASSIGN and range sum. The lazy tag is "set all to v" (None = no tag)
class SegTreeAssign:
    def __init__(self, n):
        self.n = n
        self.sum = [0] * (4 * n)
        self.tag = [None] * (4 * n)

    def _apply(self, node, lo, hi, v):
        self.sum[node] = v * (hi - lo + 1)
        self.tag[node] = v

    def _push(self, node, lo, hi):
        if self.tag[node] is not None:
            mid = (lo + hi) // 2
            # a newer assign replaces an older tag, it does not add to it
            self._apply(2 * node, lo, mid, self.tag[node])
            self._apply(2 * node + 1, mid + 1, hi, self.tag[node])
            self.tag[node] = None

    def assign(self, l, r, v, node=1, lo=0, hi=None):
        hi = self.n - 1 if hi is None else hi
        if r < lo or hi < l:
            return
        if l <= lo and hi <= r:
            self._apply(node, lo, hi, v)
            return
        self._push(node, lo, hi)
        mid = (lo + hi) // 2
        self.assign(l, r, v, 2 * node, lo, mid)
        self.assign(l, r, v, 2 * node + 1, mid + 1, hi)
        self.sum[node] = self.sum[2 * node] + self.sum[2 * node + 1]

    def query(self, l, r, node=1, lo=0, hi=None):
        hi = self.n - 1 if hi is None else hi
        if r < lo or hi < l:
            return 0
        if l <= lo and hi <= r:
            return self.sum[node]
        self._push(node, lo, hi)
        mid = (lo + hi) // 2
        return self.query(l, r, 2 * node, lo, mid) + self.query(l, r, 2 * node + 1, mid + 1, hi)


if __name__ == "__main__":
    st = SegTree([1, 2, 3, 4, 5])
    assert st.query(0, 4) == 15
    st.add(1, 3, 10)
    assert st.query(0, 4) == 45 and st.query(2, 2) == 13
    fw = Fenwick(5)
    for i, x in enumerate([1, 2, 3, 4, 5]):
        fw.add(i, x)
    assert fw.range_sum(1, 3) == 9
    fw.add(2, 7)
    assert fw.range_sum(2, 2) == 10
    # random check against a plain list
    random.seed(7)
    arr = [random.randint(0, 9) for _ in range(30)]
    st, ref = SegTree(arr), arr[:]
    for _ in range(500):
        l = random.randint(0, 29)
        r = random.randint(l, 29)
        if random.random() < 0.5:
            v = random.randint(-5, 5)
            st.add(l, r, v)
            for i in range(l, r + 1):
                ref[i] += v
        else:
            assert st.query(l, r) == sum(ref[l:r + 1])
    assert count_inversions([2, 4, 1, 3, 5]) == 3
    assert count_inversions([5, 4, 3, 2, 1]) == 10 and count_inversions([]) == 0
    sa = SegTreeAssign(5)
    sa.assign(0, 4, 2)
    sa.assign(1, 2, 7)
    assert sa.query(0, 4) == 2 + 7 + 7 + 2 + 2 and sa.query(1, 1) == 7
    for _ in range(200):
        arr = [random.randint(0, 5) for _ in range(random.randint(0, 9))]
        assert count_inversions(arr) == sum(1 for i in range(len(arr)) for j in range(i + 1, len(arr)) if arr[i] > arr[j])
    sa, ref = SegTreeAssign(20), [0] * 20
    for _ in range(500):
        l = random.randint(0, 19)
        r = random.randint(l, 19)
        if random.random() < 0.5:
            v = random.randint(0, 9)
            sa.assign(l, r, v)
            ref[l:r + 1] = [v] * (r - l + 1)
        else:
            assert sa.query(l, r) == sum(ref[l:r + 1])
    demo = SegTree([1, 2, 3, 4, 5])
    demo.add(1, 3, 10)
    demo_fw = Fenwick(5)
    for i, x in enumerate([1, 2, 3, 4, 5]):
        demo_fw.add(i, x)
    print("lazy add: sum 0..4 =", demo.query(0, 4), "| point 2 =", demo.query(2, 2), "| Fenwick sum 1..3 =", demo_fw.range_sum(1, 3))
    print("inversions of [2,4,1,3,5]:", count_inversions([2, 4, 1, 3, 5]), "| assign test sum:", sa.query(0, 19))
    print("segment tree + fenwick: all asserts passed")
```

### Test run

```text
lazy add: sum 0..4 = 45 | point 2 = 13 | Fenwick sum 1..3 = 9
inversions of [2,4,1,3,5]: 3 | assign test sum: 84
segment tree + fenwick: all asserts passed
```

Exit code: 0

## 5. Brute force, then thought process, then better approach

**Brute force:** a list. Update loops over `l..r`. Query loops over `l..r`. With q questions on n items, that is O(q * n).

**Thought process:** with many updates and many queries, one of them must be cheap. If I keep the sum of each half, I can answer "whole half" parts in O(1). Only the two edges of a range need a deeper look.

**Better approach:** segment tree, O(log n) each. With range updates, add lazy notes so an update does not walk to the leaves.

## 6. Complexity

| Structure | Build | Update | Query | Space |
|---|---|---|---|---|
| Plain list | O(1) | O(n) range | O(n) | O(n) |
| Prefix sums | O(n) | O(n) rebuild | O(1) | O(n) |
| Fenwick | O(n log n) | O(log n) point | O(log n) | O(n) |
| Segment tree, lazy | O(n) | O(log n) range | O(log n) | O(4n) |

## 7. Worked examples with dry runs

**Example 1: query without updates.** `SegTree([1,2,3,4,5])`, `query(0,4)`. The root range fits fully in [0,4], so return `sum[1] = 15`.

**Example 2: lazy range add.** `add(1,3,10)` on `[1,2,3,4,5]`.
1. Root [0..4] is not inside [1..3]. Push (nothing owed). Go to both halves.
2. Left [0..2] is partial. Go down: [0..1] partial, [0] outside, [1] inside: `sum += 10`, lazy[leaf] += 10.
3. [2] inside: `sum += 10`.
4. Right [3..4] partial: [3] inside: `sum += 10`. [4] outside.
5. Sums go back up. Root = 15 + 30 = 45. Then `query(2,2) = 13`. Both match the asserts.

The lazy note matters when a **whole inner node** is inside the range, say `add(0,2,5)`. Node [0..2] gets `sum += 5 * 3` and `lazy = 5`. Its leaves are not touched. A later query that goes below [0..2] first calls `_push`, which moves the note to the children.

**Example 3: Fenwick.** Values [1,2,3,4,5]. `range_sum(1,3) = prefix(3) - prefix(0)`. Here prefix(3) = 1+2+3+4 = 10 and prefix(0) = 1. Result 9. Matches the assert. After `add(2, 7)`, position 2 holds 10.

**Fenwick index walk.** For 1-indexed i = 6 (binary 110): add goes 6 -> 8 (add lowbit 2). Prefix goes 6 -> 4 (drop lowbit 2) -> 0 (drop lowbit 4).

## 8. Common mistakes

- Array size `2n` for the tree. Use `4n` for the recursive version.
- Forgetting `_push` before going into the children. The answers are then wrong only after several updates. Test with random operations, like the script does.
- Forgetting to recompute `sum[node]` after the recursive calls in `add`.
- Fenwick is 1-indexed inside. Index 0 makes `i & -i` equal 0 and loops forever.
- Using Fenwick for range add plus range sum. That needs two Fenwick trees (a known trick). Say segment tree if unsure.
- Python recursion: depth is only log n, so it is fine.
- Not saying out loud that lazy values are "owed to the children, not to the node itself".

## 9. How it shows up in the interview

- [B03-range-module-segment-tree](../example-questions/B03-range-module-segment-tree.md): the pack calls it "Range modification / range updates, LC 715 Range Module style; segment tree". The module needs add, remove and query of ranges. This lesson gives the tool.
- [B16-interval-merge-line-sweep](../example-questions/B16-interval-merge-line-sweep.md): an alternative when the numbers are small or you can compress them.
- [F03-distribute-elements-two-arrays-ii](../example-questions/F03-distribute-elements-two-arrays-ii.md): the pack calls it "ordered counting". A Fenwick tree over compressed values answers "how many earlier items are greater". I opened F03: its notes use a Fenwick tree over compressed ranks.
- [B07-overlapping-intervals-memory](../example-questions/B07-overlapping-intervals-memory.md): a simpler view of the same ranges idea.

Before coding, ask: "How big is the coordinate range? If it is up to 10^9, do I compress coordinates or use a dynamic tree?" A sorted list of disjoint intervals can also solve a range module. Name that option and its trade-off.

## 10. Practice problems

1. Range sum query, mutable (Fenwick).
2. Count of smaller numbers after self (Fenwick over compressed values).
3. Range add, range sum (this lesson's lazy tree).
   (Count inversions and range assign are in the script.)
4. Range minimum with point updates (change the merge from `+` to `min`).
5. Range module: add, remove, query a range (B03).
6. Count inversions in an array.
7. Implement a segment tree for "range assign" (lazy with an "assign" tag; think about how two tags combine).

## 11. Say it like this

> "I have many range updates and many range queries, so a loop per query is too slow. I use a segment tree. Each node holds the sum of its range. A query only visits the nodes that fit inside the range, which is O(log n). For range updates I add lazy propagation. I put a note on a node instead of changing all its leaves. I push the note down only when a later call needs to go below that node. If there were only point updates and prefix sums, I would use a Fenwick tree, because it is shorter."

## 12. Follow-ups

**Q: Why must the lazy tag be pushed before going down?**
A: The tag on a node says "my children still owe this change". If I go below the node and skip the push, I read or change children that are out of date. So before I visit a child, I move the tag down to both children and clear it on the node.

**Q: Fenwick or segment tree: when do I pick each?**
A: Fenwick is shorter and faster when I only need point updates and prefix sums (or range sums by subtracting two prefixes). I pick a segment tree when I need range updates with lazy tags, or an operation like min, max or assign that cannot be undone by subtracting.

**Q: How do I do range add and range sum with a Fenwick tree?**
A: Use two Fenwick trees on the difference array. This is a known trick. I would say it exists, and that I would use the lazy segment tree in the interview because it is easier to explain [GUESS: I did not code the two-tree version here].

**Q: The range is up to 10^9. What now?**
A: I compress the coordinates if I know all queries in advance. If not, I use a dynamic segment tree that creates nodes only when needed, or a sorted list of disjoint intervals. B03 shows both.

## 13. Sources

- Pack DSA bank: B3 (range updates, LC 715 style, segment tree), F3 (ordered counting). The Rubrik doc does not list segment trees; the pack's tiers do.
- Standard algorithms knowledge. Each script was run (see "Test run").
