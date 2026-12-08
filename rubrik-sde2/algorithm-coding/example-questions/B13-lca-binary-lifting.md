# B13. Lowest common ancestor with binary lifting

> Pack ID: B13, "Lowest common ancestor with binary lifting". Pack section 3 also lists "hard trees including binary lifting" for the timed OA. I did not open LeetCode for this one; the problem is a standard one.
> Related lessons: [LCA and binary lifting](../lessons/15-lca-and-binary-lifting.md), [trees](../lessons/14-trees-and-bst.md). Back to [index](00-index.md).

## 1. The prompt (my words)

You get a rooted tree with `n` nodes. Then you get many queries `(u, v)`. For each query return the **lowest common ancestor**: the deepest node that is an ancestor of both `u` and `v`. A node is an ancestor of itself.

Also support: the k-th ancestor of a node, and the distance between two nodes.

## 2. What the interviewer tests

- Do you know the walk-up brute force and its worst case (a long chain)?
- Can you build the jump table `up[j][v]`?
- Can you do the two steps (equal depth, then jump together)?
- Do you avoid recursion for a deep tree?

## 3. Clarifying questions

| Question | Default answer I assume |
|---|---|
| Is the tree rooted? Which root? | Yes, root is given (node 0). |
| Parent array or edge list? | Edge list (undirected). I build parents with BFS. |
| How many nodes and queries? | n and q up to 1e5. [GUESS] |
| Can `u == v`? | Yes. The answer is `u`. |
| Is the tree static? | Yes. No edge changes. |

## 4. Assumptions

- Nodes are `0..n-1`. The graph is a tree (connected, no cycles).
- Many queries, so building once is worth it.

## 5. Brute force

Lift the deeper node until depths are equal. Then lift both until they meet.

```python
def lca_brute(parent, depth, u, v):
    # Lift the deeper node one step at a time, then lift both until they meet. O(depth) per query.
    while depth[u] > depth[v]:
        u = parent[u]
    while depth[v] > depth[u]:
        v = parent[v]
    while u != v:
        u, v = parent[u], parent[v]
    return u


if __name__ == "__main__":
    #        0
    #      / | \
    #     1  2  3
    #    / \     \
    #   4   5     6
    parent = [0, 0, 0, 0, 1, 1, 3]
    depth = [0, 1, 1, 1, 2, 2, 2]
    assert lca_brute(parent, depth, 4, 5) == 1
    assert lca_brute(parent, depth, 4, 6) == 0
    assert lca_brute(parent, depth, 4, 1) == 1
    assert lca_brute(parent, depth, 6, 6) == 6
    print("brute ok", lca_brute(parent, depth, 4, 6))
```

Test run:

```text
brute ok 0
```

Complexity: O(depth) per query. On a chain of 1e5 nodes, 1e5 queries cost about 1e10 steps. Too slow.

## 6. Thought process

Idea: instead of one step up, store **jumps of size 2^j**.

- `up[0][v]` = parent of `v`.
- `up[j][v] = up[j-1][ up[j-1][v] ]`. Two half jumps make one big jump.
- Any distance `k` is a sum of powers of two (its binary digits). So jumping `k` steps takes at most `log n` jumps.

Real-life picture: stairs with express lifts. A lift goes 1, 2, 4, 8 floors. To go up 13 floors, take lifts of 8, 4 and 1.

Query steps:

1. Make `u` the deeper one. Lift `u` by the depth difference. If `u == v`, done.
2. For `j` from high to low: if `up[j][u] != up[j][v]`, jump both. They stay different.
3. Now they are children of the answer. Return `up[0][u]`.

Why high to low? Same as binary search: take the biggest safe step first.

The root's parent is itself, so jumps past the root stay at the root. Both nodes then have the same ancestor and we do not jump (the `!=` check stops).

```mermaid
graph TD
  0 --> 1
  0 --> 2
  0 --> 3
  1 --> 4
  1 --> 5
  3 --> 6
```

## 7. Optimal code

```python
from collections import deque


class BinaryLifting:
    def __init__(self, n, root, adj):
        # LOG levels: 2^LOG must be at least n.
        self.LOG = max(1, (n - 1).bit_length())
        self.depth = [0] * n
        # up[j][v] = the 2^j-th ancestor of v. The root points to itself.
        self.up = [[root] * n for _ in range(self.LOG)]
        seen = [False] * n
        seen[root] = True
        q = deque([root])
        # BFS (no recursion, so a long chain cannot overflow the stack).
        while q:
            u = q.popleft()
            for w in adj[u]:
                if not seen[w]:
                    seen[w] = True
                    self.depth[w] = self.depth[u] + 1
                    self.up[0][w] = u
                    q.append(w)
        # Fill the table: the 2^j ancestor is the 2^(j-1) ancestor of the 2^(j-1) ancestor.
        for j in range(1, self.LOG):
            prev, cur = self.up[j - 1], self.up[j]
            for v in range(n):
                cur[v] = prev[prev[v]]

    def kth_ancestor(self, v, k):
        # Jump by the set bits of k.
        for j in range(self.LOG):
            if k >> j & 1:
                v = self.up[j][v]
        return v

    def lca(self, u, v):
        if self.depth[u] < self.depth[v]:
            u, v = v, u
        # Step 1: lift the deeper node to the same depth.
        u = self.kth_ancestor(u, self.depth[u] - self.depth[v])
        if u == v:
            return u
        # Step 2: lift both as high as possible while they stay different.
        for j in range(self.LOG - 1, -1, -1):
            if self.up[j][u] != self.up[j][v]:
                u, v = self.up[j][u], self.up[j][v]
        # Now they are children of the LCA.
        return self.up[0][u]

    def distance(self, u, v):
        a = self.lca(u, v)
        return self.depth[u] + self.depth[v] - 2 * self.depth[a]


if __name__ == "__main__":
    #        0
    #      / | \
    #     1  2  3
    #    / \     \
    #   4   5     6
    edges = [(0, 1), (0, 2), (0, 3), (1, 4), (1, 5), (3, 6)]
    n = 7
    adj = [[] for _ in range(n)]
    for a, b in edges:
        adj[a].append(b)
        adj[b].append(a)
    t = BinaryLifting(n, 0, adj)
    assert t.lca(4, 5) == 1
    assert t.lca(4, 6) == 0
    assert t.lca(4, 1) == 1
    assert t.lca(6, 6) == 6
    assert t.lca(2, 0) == 0
    assert t.kth_ancestor(4, 2) == 0
    assert t.distance(4, 6) == 4
    # One node.
    one = BinaryLifting(1, 0, [[]])
    assert one.lca(0, 0) == 0
    # Long chain of 100000 nodes: works, and a query is about 17 steps.
    N = 100000
    chain = [[] for _ in range(N)]
    for i in range(1, N):
        chain[i - 1].append(i)
        chain[i].append(i - 1)
    c = BinaryLifting(N, 0, chain)
    assert c.lca(N - 1, 5) == 5
    assert c.distance(0, N - 1) == N - 1
    # Random trees against the naive walk.
    import random
    random.seed(3)
    for _ in range(50):
        n = random.randint(1, 40)
        par = [0] + [random.randint(0, i - 1) for i in range(1, n)]
        adj = [[] for _ in range(n)]
        for i in range(1, n):
            adj[par[i]].append(i)
            adj[i].append(par[i])
        tr = BinaryLifting(n, 0, adj)
        for _ in range(30):
            u, v = random.randrange(n), random.randrange(n)
            a, b = u, v
            while a != b:
                if tr.depth[a] >= tr.depth[b]:
                    a = par[a]
                else:
                    b = par[b]
            assert tr.lca(u, v) == a
    print("opt ok", t.lca(4, 5), t.lca(4, 6), t.distance(4, 6))
```

## 8. Dry run: `lca(4, 6)` in the tree above

| Step | u | v | note |
|---|---|---|---|
| depths | 4 (depth 2) | 6 (depth 2) | equal, no lift |
| `u != v` | | | go to jump loop |
| j = 2 (jump 4) | up[2][4] = 0 | up[2][6] = 0 | same (past the root), do not jump |
| j = 1 (jump 2) | up[1][4] = 0 | up[1][6] = 0 | same, do not jump |
| j = 0 (jump 1) | up[0][4] = 1 | up[0][6] = 3 | different, jump: u = 1, v = 3 |
| end | | | answer `up[0][1]` = 0 |

## 9. Tests and real output

Test run:

```text
opt ok 1 0 4
```

Edge cases covered: `u == v`, one node tree, `u` is an ancestor of `v`, a chain of 100,000 nodes (no recursion error), 50 random trees with 1500 queries against the naive walk.

## 10. Complexity

| | Build | Query | Space |
|---|---|---|---|
| Walk-up brute force | O(n) | O(depth) | O(n) |
| Binary lifting | O(n log n) | O(log n) | O(n log n) |

## 11. 45-minute plan

| Minutes | Do |
|---|---|
| 0-4 | Prompt, clarifying questions. |
| 4-9 | Walk-up brute force. Say the chain worst case. |
| 9-17 | Explain the jump table and the two query steps. Draw 7 nodes. |
| 17-32 | Write build (BFS), `kth_ancestor`, `lca`. |
| 32-40 | Dry run `lca(4, 6)`. Chain test. |
| 40-45 | Follow-ups. |

## 12. Follow-ups (spoken)

- **Other ways to get LCA?** Euler tour plus a sparse table gives O(1) per query after O(n log n) build. Tarjan offline LCA uses union-find. Binary lifting is the easiest to write.
- **Distance between two nodes?** `depth[u] + depth[v] - 2 * depth[lca]`. It is in my code.
- **Memory is tight?** `n log n` ints. For `n = 1e5` it is about 1.7 million. If that is too much, use heavy-light decomposition (only describe it).
- **Weighted edges, max edge on a path?** Store `mx[j][v]` next to `up[j][v]`. Combine as you jump.
- **Why BFS and not DFS?** A recursive DFS can hit Python's recursion limit on a chain.

## 13. Common mistakes

- Table size too small: `LOG` must satisfy `2^LOG >= n`.
- Forgetting the root's parent is itself.
- Jumping low to high in step 2. It must be high to low.
- Returning `up[0][u]` when `u == v` after the lift. Return `u`.
- Recursive DFS on a deep tree.

## 14. Say it like this

"For one query I can walk up, but a chain makes that O(n). So I build a table. up j v is the 2 to the j ancestor of v. I fill it with up j v equals up j minus 1 of up j minus 1 of v. For a query, I first lift the deeper node to the same depth, using the binary digits of the difference. If they are now equal, that is the answer. Otherwise, I go from the biggest jump to the smallest. If the two ancestors differ, I jump both. At the end they are children of the answer, so I return the parent. Build is O(n log n). Each query is O(log n). I build parents with BFS so a deep tree does not break recursion."
