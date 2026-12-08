# 15. LCA and binary lifting

The pack's DSA bank lists B13, "Lowest common ancestor with binary lifting", and its hard-trees list says "hard trees including binary lifting". This is a short, well-defined topic worth knowing cold.

Previous: [14](14-trees-and-bst.md). Next: [16](16-tries.md). [Index](00-index.md).

## 1. The idea in plain words

The **lowest common ancestor (LCA)** of nodes u and v is the deepest node that has both u and v in its subtree. A node counts as its own ancestor.

**Naive way.** Move the deeper node up until both have the same depth. Then move both up together until they meet. O(depth) per query. On a chain of 100,000 nodes this is slow if you ask many queries.

**Binary lifting.** Store for every node its 1st, 2nd, 4th, 8th ... ancestor: `up[k][v]` is the 2^k-th ancestor of v. Any jump of d steps is a sum of powers of two (the bits of d). So you jump in O(log n).

Recipe:
1. Build `up[0]` = parent. `up[k][v] = up[k-1][ up[k-1][v] ]`.
2. Lift the deeper node by the depth difference (use the bits of the difference).
3. If they are equal, that is the LCA.
4. For k from high to low: if `up[k][u] != up[k][v]`, jump both. Now u and v are children of the LCA. Answer `up[0][u]`.

## 2. Real-life analogy

A family tree. To find the common grandparent of two cousins, you could walk up one generation at a time. With binary lifting you have a book of shortcuts: "my great-grandparent (2^1 = 2 up)", "my 4th ancestor", "my 8th ancestor". You jump big steps first, then small ones, like making change with coins worth 1, 2, 4, 8.

## 3. Diagram

```text
        0
      /   \
     1     2
    / \     \
   3   4     5
  /
 6

depth: 0:0  1:1  2:1  3:2  4:2  5:2  6:3
up[0] (parent):   [0, 0, 0, 1, 1, 2, 3]
up[1] (2 up):     [0, 0, 0, 0, 0, 0, 1]
up[2] (4 up):     [0, 0, 0, 0, 0, 0, 0]   (root points to itself)
```

```mermaid
flowchart LR
    A["u=6 depth 3"] -->|"lift by 1"| B["3 depth 2"]
    C["v=4 depth 2"]
    B -->|"jump while up[k] differ"| D["children of LCA: 3 and 4"]
    C --> D
    D -->|"parent"| E["LCA = 1"]
```

## 4. Signals in a problem

- "Lowest common ancestor" with many queries (thousands to millions) on a big tree.
- "k-th ancestor of a node".
- "Distance between two nodes in a tree" = `depth[u] + depth[v] - 2 * depth[lca]`.
- The tree is given as a parent array, not as pointers.
- Constraint like n up to 1e5 and q up to 1e5. Naive is 1e10 steps worst case. Binary lifting is about 1e5 * 17.
- For a BST, you do not need lifting: walk down from the root until the two values split.

## 5. Template code

Contents: naive LCA, `BinaryLifting` class (build, `kth`, `lca`, depth), tests against the naive method on random trees, and a chain of 100,000 nodes (no recursion is used, so no Python limit problem).

```python
import random


# Brute force LCA: climb the deeper node, then climb both. O(depth) per query.
def lca_naive(parent, depth, u, v):
    while depth[u] > depth[v]:
        u = parent[u]
    while depth[v] > depth[u]:
        v = parent[v]
    while u != v:
        u, v = parent[u], parent[v]
    return u


class BinaryLifting:
    # n nodes 0..n-1; parent[root] must be root. Build O(n log n), query O(log n).
    def __init__(self, parent):
        n = len(parent)
        self.LOG = max(1, (n - 1).bit_length())
        # up[k][v] = the 2^k-th ancestor of v
        self.up = [list(parent)]
        for k in range(1, self.LOG):
            prev = self.up[k - 1]
            self.up.append([prev[prev[v]] for v in range(n)])
        # depth by walking up; compute with memo, iterative
        self.depth = [-1] * n
        for v in range(n):
            path = []
            x = v
            while self.depth[x] == -1 and parent[x] != x:
                path.append(x)
                x = parent[x]
            if parent[x] == x:
                self.depth[x] = 0
            d = self.depth[x]
            for y in reversed(path):
                d += 1
                self.depth[y] = d

    # k-th ancestor: use the bits of k.
    # If k is past the top of the tree we stop at the root (the root points to itself).
    # Clamping also keeps k below 2^LOG, so no bit of k is ignored.
    def kth(self, v, k):
        k = min(k, self.depth[v])
        for i in range(self.LOG):
            if k >> i & 1:
                v = self.up[i][v]
        return v

    def lca(self, u, v):
        if self.depth[u] < self.depth[v]:
            u, v = v, u
        # lift u to the same depth
        u = self.kth(u, self.depth[u] - self.depth[v])
        if u == v:
            return u
        # lift both while their ancestors differ; stop just below the LCA
        for i in range(self.LOG - 1, -1, -1):
            if self.up[i][u] != self.up[i][v]:
                u, v = self.up[i][u], self.up[i][v]
        return self.up[0][u]


if __name__ == "__main__":
    #        0
    #      1   2
    #     3 4   5
    #    6
    parent = [0, 0, 0, 1, 1, 2, 3]
    bl = BinaryLifting(parent)
    assert bl.depth == [0, 1, 1, 2, 2, 2, 3]
    assert bl.lca(6, 4) == 1
    assert bl.lca(6, 5) == 0
    assert bl.lca(6, 3) == 3
    assert bl.lca(2, 2) == 2
    assert bl.kth(6, 2) == 1 and bl.kth(6, 3) == 0
    # random trees: compare with the naive method
    random.seed(5)
    for _ in range(200):
        n = random.randint(1, 60)
        par = [0] + [random.randint(0, i - 1) for i in range(1, n)]
        b = BinaryLifting(par)
        for _ in range(30):
            u, v = random.randrange(n), random.randrange(n)
            assert b.lca(u, v) == lca_naive(par, b.depth, u, v)
    # a long chain (depth 100000): binary lifting still answers in log steps
    n = 100000
    chain = [0] + list(range(n - 1))
    b = BinaryLifting(chain)
    assert b.lca(n - 1, n - 2) == n - 2
    assert b.kth(n - 1, 99999) == 0
    # k-th ancestor past the top: chain of 16 nodes, 15 is the deepest
    c16 = BinaryLifting([0] + list(range(15)))
    assert c16.kth(15, 15) == 0 and c16.kth(15, 16) == 0 and c16.kth(15, 10**9) == 0
    assert c16.kth(15, 0) == 15 and c16.kth(15, 4) == 11
    # random check: kth vs climbing one parent at a time, k from 0 to 2 * n
    for _ in range(100):
        n = random.randint(1, 40)
        par = [0] + [random.randint(0, i - 1) for i in range(1, n)]
        b = BinaryLifting(par)
        for _ in range(30):
            v, k = random.randrange(n), random.randint(0, 2 * n)
            want = v
            for _ in range(k):
                want = par[want]
            assert b.kth(v, k) == want
    # distance between two nodes: depth[u] + depth[v] - 2 * depth[lca]
    dist = bl.depth[6] + bl.depth[5] - 2 * bl.depth[bl.lca(6, 5)]
    assert dist == 5
    print("lca(6,4):", bl.lca(6, 4), "| lca(6,5):", bl.lca(6, 5), "| kth(15,16) on a 16-chain:", c16.kth(15, 16), "| dist(6,5):", dist)
    print("all LCA checks passed")
```

Test run:

```text
lca(6,4): 1 | lca(6,5): 0 | kth(15,16) on a 16-chain: 0 | dist(6,5): 5
all LCA checks passed
```

## 6. Thought process

1. **Brute force.** Climb the parent links. O(depth) per query. Fine for one query.
2. **Many queries.** Pay once for a table. Table size O(n log n). Query O(log n).
3. **Other ways (name them).** Euler tour plus a sparse table gives O(1) per query after an O(n log n) build. Offline Tarjan with union-find is another [GUESS: standard alternatives from general knowledge; no source opened]. Say binary lifting is the easiest to code in an interview.

Complexity:

| Part | Time | Space |
|---|---|---|
| Build | O(n log n) | O(n log n) |
| k-th ancestor | O(log n) | |
| LCA | O(log n) | |
| Naive LCA | O(depth) | O(1) |

Rule for the root: set `parent[root] = root`. Then jumping too far lands on the root and nothing breaks.

LOG: use `(n - 1).bit_length()` (at least 1). It covers any jump below n.

**k-th ancestor past the top.** `kth(v, k)` clamps k to `depth[v]`, so asking for more than the depth returns the root. Without the clamp, the bits of k at or above LOG were ignored. On a chain of 16 nodes, `kth(15, 16)` returned 15 (wrong) before the fix. Now it returns 0, and the test compares `kth` with climbing one parent at a time for k up to 2n. Say to the interviewer what you return: root, or -1 for "no such ancestor".

## 7. Worked examples with dry runs

Tree in the diagram. `lca(6, 4)`.

1. depth[6] = 3, depth[4] = 2. 6 is deeper. Lift 6 by 1: it becomes 3.
2. 3 != 4. LOG = 3 for n = 7.
3. k=2: `up[2][3] = 0`, `up[2][4] = 0`. Equal. No jump (the jump would land on or above the LCA).
4. k=1: `up[1][3] = 0`, `up[1][4] = 0`. Equal. No jump.
5. k=0: `up[0][3] = 1`, `up[0][4] = 1`. Equal. No jump.
6. Answer `up[0][3] = 1`. Correct.

`lca(6, 5)`.
1. Lift 6 by 1 to 3. 3 != 5.
2. k=2: both 0, equal, skip. k=1: both 0, skip. k=0: `up[0][3] = 1`, `up[0][5] = 2`. Differ, jump: u=1, v=2.
3. Answer `up[0][1] = 0`.

**Why jump only when the ancestors differ.** If `up[k][u] == up[k][v]`, the jump lands on a common ancestor, which may be above the LCA. We want to stay just below the LCA, so we only jump while they differ.

**Distance(6, 5).** depth 3 + 2 - 2 * 0 = 5 edges.

## 8. Common mistakes

- Not setting the root's parent to itself (index -1 or None).
- LOG too small: nodes deeper than 2^LOG cannot be lifted.
- Looping k from low to high in the second phase. It must go high to low.
- Forgetting to check `u == v` after equalising depth.
- Computing depth with recursion on a deep tree. Use a loop (the class does).
- Building `up` with the wrong order: `up[k]` needs `up[k-1]` complete.
- Confusing LCA in a BST (simple walk) with LCA in a general tree.
- Mixing 0-based and 1-based node ids.

## 9. How it shows up in the interview

- B13 LCA with binary lifting: [B13-lca-binary-lifting](../example-questions/B13-lca-binary-lifting.md). The question file has the full problem, input format and timing. This lesson is the toolbox.
- Hard-tree sets and OA tree questions: [F02-oa-trees-and-partition-dp-patterns](../example-questions/F02-oa-trees-and-partition-dp-patterns.md).
- Basics before this lesson: [14](14-trees-and-bst.md). Graph form of trees: [17](17-graphs-bfs-dfs.md).
- Follow-up answers are in section 12.

## 10. Practice problems

1. Naive LCA with parent pointers (two linked lists meeting).
2. LCA of a BST (walk down).
3. LCA of a general binary tree by recursion.
4. K-th ancestor of a node.
5. Distance between two nodes in a tree.
6. Number of nodes on the path between u and v.
7. Build binary lifting and answer 1e5 queries. Time it.
8. The B13 problem: [B13](../example-questions/B13-lca-binary-lifting.md).

## 11. Say it like this

> The naive way climbs from both nodes, so a query is O(depth). With many queries on a big tree I use binary lifting.
>
> I store the 2^k-th ancestor of each node in a table. Building it is O(n log n). To answer a query I first lift the deeper node to the same depth, using the bits of the difference. If they are the same node I am done. Otherwise, from the biggest k down to 0, I jump both nodes whenever their 2^k-th ancestors differ. They stop just under the LCA, so the answer is their parent. Each query is O(log n).

## 12. Follow-ups

**Q1. Find the k-th ancestor of a node.**

> I use the bits of k. For each bit i that is set in k, I jump to `up[i][v]`. That is O(log n). If k is bigger than the depth of v, there is no such ancestor, so I return the root or -1, whichever the problem asks for.

**Q2. Distance between two nodes.**

> The distance is `depth[u] + depth[v] - 2 * depth[lca(u, v)]`, in edges. The test run shows 5 for nodes 6 and 5 in the sample tree. One LCA query, so O(log n).

**Q3. The tree changes: nodes are added or cut.**

> Adding a leaf is easy: I fill its column of the table from its parent in O(log n). Cutting a subtree or moving it is hard. Then I would name link-cut trees or Euler tour trees, and say they are beyond a normal interview. [GUESS: standard knowledge, no source opened]

**Q4. Memory for n = 1e6?**

> The table has about 20 rows of 1e6 ints, so 20 million ints. In Python a list slot is 8 bytes, so about 160 MB for the references alone. I would use `array('i')` or numpy rows (4 bytes each), or an Euler tour with a sparse table, or an offline method. (My byte numbers are an estimate, not measured.)
