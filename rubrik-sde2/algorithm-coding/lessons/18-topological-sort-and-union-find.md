# Lesson 18: Topological Sort and Union-Find

Previous: [17](17-graphs-bfs-dfs.md). Next: [19](19-shortest-paths-dijkstra-and-a-star.md). [Index](00-index.md).

Builds on lesson 17 (graphs). Two tools for "dependencies" and "groups".

## 1. The idea in plain words

**Topological sort:** put the nodes in a line so every edge `u -> v` has `u` before `v`. It only exists if the graph is a DAG (directed, no cycle). If there is a cycle, no order exists.

**Union-find (disjoint set union):** keep a set of groups. Two operations: `find(x)` says which group x is in. `union(a, b)` merges two groups. Both are almost O(1) with two tricks: path compression and union by rank.

### Real-life analogy
- Topological sort is getting dressed. Socks before shoes, shirt before jacket. If "socks need shoes" and "shoes need socks", you are stuck. That is a cycle.
- Union-find is friend circles at a party. When two people shake hands, their whole circles become one circle. You can ask "are we in the same circle?" fast.

## 2. Diagram

```mermaid
graph LR
  5 --> 2
  5 --> 0
  4 --> 0
  4 --> 1
  2 --> 3
  3 --> 1
```

```
Kahn's algorithm (indegree):
indegree: 0:2  1:2  2:1  3:1  4:0  5:0
queue [4,5] -> take 4 -> 0:1, 1:1
               take 5 -> 2:0 (push), 0:0 (push)
               take 2 -> 3:0 (push) ... order 4 5 2 0 3 1 (one valid order)

Union-find with path halving:
before find(4):  4 -> 3 -> 2 -> 1 -> 0 (root)
after  find(4):  4 -> 2,  3 -> 1 ...  chains get shorter every time you look
```

## 3. Signals in a problem

| You read | Think |
|---|---|
| "A must happen before B", "prerequisites", "build order", "install order" | topological sort |
| "is there a circular dependency" | topo sort fails = cycle |
| "return any valid order" | Kahn or DFS |
| "lexicographically smallest valid order" | Kahn with a min-heap |
| "merge groups", "are these connected", "number of groups" as pairs arrive | union-find |
| "pairs can be swapped any number of times" | union-find, then sort inside each group |
| "add edges one by one, which edge makes a cycle" | union returns False |
| "minimum spanning tree" | Kruskal with union-find |

## 4. Template code

The script has Kahn, DFS topological sort, Kahn with a min-heap (smallest valid order), the `UnionFind` class, and the "smallest string with swaps" idea. It ends with asserts and a random check against brute force (all permutations, and a plain component count).

```python
import heapq
import random
from collections import deque
from itertools import permutations


# Kahn: repeatedly remove nodes with indegree 0. Returns order, or None on a cycle
def topo_kahn(n, edges):
    adj = [[] for _ in range(n)]
    indeg = [0] * n
    # edge u -> v means "u before v"
    for u, v in edges:
        adj[u].append(v)
        indeg[v] += 1
    q = deque(i for i in range(n) if indeg[i] == 0)
    order = []
    while q:
        u = q.popleft()
        order.append(u)
        for v in adj[u]:
            indeg[v] -= 1
            if indeg[v] == 0:
                q.append(v)
    return order if len(order) == n else None


# DFS version: reversed post-order. Meeting a node still on the path means a cycle
def topo_dfs(n, edges):
    adj = [[] for _ in range(n)]
    for u, v in edges:
        adj[u].append(v)
    color, post = [0] * n, []

    def go(u):
        color[u] = 1
        for v in adj[u]:
            if color[v] == 1:
                return False
            if color[v] == 0 and not go(v):
                return False
        color[u] = 2
        post.append(u)
        return True

    for s in range(n):
        if color[s] == 0 and not go(s):
            return None
    return post[::-1]


# Union-Find with path compression (halving) and union by rank
class UnionFind:
    def __init__(self, n):
        self.parent = list(range(n))
        self.rank = [0] * n
        # number of separate sets
        self.count = n

    def find(self, x):
        while self.parent[x] != x:
            # path halving: point x at its grandparent
            self.parent[x] = self.parent[self.parent[x]]
            x = self.parent[x]
        return x

    def union(self, a, b):
        ra, rb = self.find(a), self.find(b)
        if ra == rb:
            # already together: this edge would close a cycle
            return False
        if self.rank[ra] < self.rank[rb]:
            ra, rb = rb, ra
        self.parent[rb] = ra
        if self.rank[ra] == self.rank[rb]:
            self.rank[ra] += 1
        self.count -= 1
        return True


# Smallest string with swaps (T08 idea): sort the letters inside each set
def smallest_with_swaps(s, pairs):
    uf = UnionFind(len(s))
    for a, b in pairs:
        uf.union(a, b)
    groups = {}
    for i in range(len(s)):
        groups.setdefault(uf.find(i), []).append(i)
    out = list(s)
    for idx in groups.values():
        letters = sorted(out[i] for i in idx)
        for i, ch in zip(sorted(idx), letters):
            out[i] = ch
    return "".join(out)


# Kahn with a min-heap: the smallest valid order (follow-up), or None on a cycle
def topo_smallest(n, edges):
    adj = [[] for _ in range(n)]
    indeg = [0] * n
    for u, v in edges:
        adj[u].append(v)
        indeg[v] += 1
    heap = [i for i in range(n) if indeg[i] == 0]
    heapq.heapify(heap)
    order = []
    while heap:
        u = heapq.heappop(heap)
        order.append(u)
        for v in adj[u]:
            indeg[v] -= 1
            if indeg[v] == 0:
                heapq.heappush(heap, v)
    return order if len(order) == n else None


def valid_order(order, edges):
    pos = {v: i for i, v in enumerate(order)}
    return all(pos[u] < pos[v] for u, v in edges)


if __name__ == "__main__":
    edges = [(5, 2), (5, 0), (4, 0), (4, 1), (2, 3), (3, 1)]
    for f in (topo_kahn, topo_dfs):
        o = f(6, edges)
        assert o is not None and sorted(o) == list(range(6)) and valid_order(o, edges)
        assert f(3, [(0, 1), (1, 2), (2, 0)]) is None
    uf = UnionFind(5)
    assert uf.union(0, 1) and uf.union(1, 2)
    assert not uf.union(0, 2)
    assert uf.find(0) == uf.find(2) and uf.find(3) != uf.find(0)
    assert uf.count == 3
    assert smallest_with_swaps("dcab", [(0, 3), (1, 2)]) == "bacd"
    assert smallest_with_swaps("dcab", [(0, 3), (1, 2), (0, 2)]) == "abcd"
    assert topo_smallest(6, edges) == [4, 5, 0, 2, 3, 1]
    # random check: brute force over all permutations, and union-find vs a component count
    random.seed(18)
    for _ in range(200):
        n = random.randint(1, 6)
        es = list({(random.randrange(n), random.randrange(n)) for _ in range(random.randint(0, 7))})
        es = [(a, b) for a, b in es if a != b]
        good = [p for p in permutations(range(n)) if valid_order(p, es)]
        for f in (topo_kahn, topo_dfs):
            o = f(n, es)
            assert (o is None) == (not good)
            if o is not None:
                assert valid_order(o, es)
        sm = topo_smallest(n, es)
        assert sm == (list(min(good)) if good else None)
        pairs = [(random.randrange(n), random.randrange(n)) for _ in range(random.randint(0, 5))]
        uf2 = UnionFind(n)
        comp = list(range(n))
        for a, b in pairs:
            uf2.union(a, b)
            ca, cb = comp[a], comp[b]
            comp = [ca if c == cb else c for c in comp]
        assert uf2.count == len(set(comp))
        assert all((uf2.find(i) == uf2.find(j)) == (comp[i] == comp[j]) for i in range(n) for j in range(n))
    print("Kahn order:", topo_kahn(6, edges), "| DFS order:", topo_dfs(6, edges), "| smallest:", topo_smallest(6, edges))
    print("cycle gives:", topo_kahn(3, [(0, 1), (1, 2), (2, 0)]), "| sets left:", uf.count)
    print("swaps 'dcab':", smallest_with_swaps("dcab", [(0, 3), (1, 2)]), smallest_with_swaps("dcab", [(0, 3), (1, 2), (0, 2)]))
    print("topo + union-find: all asserts passed")
```

### Test run

```text
Kahn order: [4, 5, 2, 0, 3, 1] | DFS order: [5, 4, 2, 3, 1, 0] | smallest: [4, 5, 0, 2, 3, 1]
cycle gives: None | sets left: 3
swaps 'dcab': bacd abcd
topo + union-find: all asserts passed
```

Exit code: 0

## 5. Brute force, then thought process, then better approach

**Brute force for build order:** try all n! orders and check every edge. Not possible for n = 20.

**Thought process:** something with no prerequisites can go first. Take it. Now it no longer blocks anyone. Repeat. If I get stuck with items left, those items wait on each other. That is a cycle.

**Better approach (Kahn):** keep an `indegree` count (number of unmet prerequisites). Queue all with 0. Pop, and lower the count of its neighbours. O(V+E).

**Brute force for "same group?":** run BFS each time. O(V+E) per query.
**Better:** union-find, almost O(1) per query. The cost is the inverse Ackermann function, written alpha(n). It is at most 4 or so for any real input. So path compression plus union by rank is "near-constant" per call. Each trick alone gives O(log n).

## 6. Complexity

| Operation | Time | Space |
|---|---|---|
| Kahn or DFS topo sort | O(V+E) | O(V+E) |
| `find` or `union` (both tricks) | amortized O(alpha(n)), near O(1) | O(n) |
| Kahn with a min-heap | O((V+E) log V) | O(V+E) |
| Smallest string with swaps | O(n log n) for the sorts | O(n) |

## 7. Worked examples with dry runs

**Example 1: Kahn on a cycle.** Edges 0->1, 1->2, 2->0. Indegrees are all 1. The queue starts empty. Order length is 0, not 3. Return `None`. The rule: `len(order) != n` means a cycle.

**Example 2: DFS topological order.** Edges 0->1, 0->2, 1->2.
1. go(0): visit 1. go(1): visit 2. go(2): no neighbours. post = [2].
2. Back in 1: post = [2,1].
3. Back in 0: 2 is done. post = [2,1,0].
4. Reverse: [0,1,2]. Every edge goes left to right.

**Example 3: union-find step by step.** n = 5.

| Call | parent | count | Returns |
|---|---|---|---|
| start | [0,1,2,3,4] | 5 | |
| union(0,1) | [0,0,2,3,4] | 4 | True |
| union(1,2) | [0,0,0,3,4] | 3 | True |
| union(0,2) | no change | 3 | False (same set: cycle) |

**Example 4: smallest string with swaps.** `s = "dcab"`, pairs (0,3) and (1,2).
- Sets: {0,3} holds d and b. {1,2} holds c and a.
- Sort the letters in each set and put them back in sorted index order: positions 0,3 get b,d. Positions 1,2 get a,c.
- Result `"bacd"`. With pair (0,2) added, all four are one set. Sorted: `"abcd"`.

## 8. Common mistakes

- Edge direction reversed. Say it aloud: "`u -> v` means u comes first."
- Kahn: forgetting the cycle check at the end.
- DFS topo sort without colours (only a `seen` set). It will miss cycles.
- Union-find: calling `union` on the raw nodes, not on the roots.
- Skipping union by rank and path compression. Without them `find` can be O(n).
- Union-find cannot delete an edge. If the problem removes edges, process in reverse, or use another tool.
- Recursion depth in DFS for big graphs. Use Kahn, or an explicit stack.

## 9. How it shows up in the interview

- [D07-app-install-order-cycles](../example-questions/D07-app-install-order-cycles.md): install order is a topological sort. Circular dependency is the cycle check.
- [A01-dependency-job-scheduler](../../system-coding/example-questions/A01-dependency-job-scheduler.md): `get_next_jobs(finished_jobs)` is Kahn's algorithm, one batch at a time. Do the single-thread version first. This lesson is the single-thread part.
- [A02-dependency-graph-with-retention](../../system-coding/example-questions/A02-dependency-graph-with-retention.md): the same graph plus retention rules.
- [T08-smallest-string-with-swaps](../example-questions/T08-smallest-string-with-swaps.md): union-find plus sort per group.

Tell the interviewer which one you pick and why: "Kahn gives me the batches of ready work, so I use it for a scheduler."

## 10. Practice problems

1. Course schedule: return one valid order, or empty if there is a cycle.
2. Alien dictionary: build edges from adjacent words, then topo sort.
3. Parallel courses: the number of semesters is the longest chain. Count Kahn levels.
4. Number of provinces with union-find.
5. Redundant connection: the first edge where `union` returns False.
6. Accounts merge: union emails that share an owner.
7. Smallest string with swaps (T08).
8. Minimum spanning tree with Kruskal: sort edges, union if different sets.

## 11. Say it like this

> "The order must respect prerequisites, so this is a topological sort. I count how many unmet prerequisites each task has. I start with the tasks at zero, and each time I finish one I lower the count of the tasks that wait on it. If I finish with fewer tasks than I started with, there is a cycle. This is O(V+E).
> For the swap problem I use union-find. Swap pairs join positions into groups, and inside a group any order is possible. So I sort the letters in each group and write them back. With path compression and union by rank each union is almost O(1)."

## 12. Follow-ups

**Q: Edges arrive one by one. How do I keep the number of groups?**
A: Union-find fits an online stream. Each new edge is one `union`. `count` goes down by one only when the two roots differ. Each call is near-constant.

**Q: I need the smallest valid order, not any order.**
A: I swap the queue in Kahn for a min-heap. The smallest ready node always goes first. It costs O((V+E) log V). The script has `topo_smallest`.

**Q: Why do you need both path compression and union by rank?**
A: Rank keeps trees short when I join them. Compression flattens a path when I walk it. With both, the cost per call is the inverse Ackermann function, which is at most 4 for any input that fits in memory. With one trick the cost is O(log n).

**Q: Can union-find remove an edge?**
A: No. If the problem removes edges, I process the operations in reverse and turn removals into unions, or I pick another structure.

## 13. Sources

- Rubrik interview doc, Algo Coding list (graphs). The pack's DSA bank lists D7 (app install order, cycles) and T08 (smallest string with swaps). No web page was opened for this lesson.
- The rest is standard algorithms knowledge. Each script was run (see "Test run").
