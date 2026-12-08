# Lesson 19: Shortest Paths: Dijkstra, 0-1 BFS, Bellman-Ford and A*

Previous: [18](18-topological-sort-and-union-find.md). Next: [20](20-dynamic-programming.md). [Index](00-index.md).

Builds on lesson 17. The Rubrik doc names Dijkstra and A* directly.

## 1. The idea in plain words

BFS finds the fewest edges. When edges have costs, you want the lowest total cost. Pick the tool by the kind of cost:

| Edge costs | Tool | Time |
|---|---|---|
| All equal | BFS | O(V+E) |
| Only 0 or 1 | 0-1 BFS (deque) | O(V+E) |
| Zero or positive | Dijkstra (heap) | O((V+E) log V) |
| Can be negative | Bellman-Ford | O(V*E) |
| Positive, one target, you have a good guess of distance left | A* | depends on the guess |

**Dijkstra:** always settle the closest unsettled node next. Once a node is the closest, no later path can beat it, because all costs are zero or more.

**A\*:** Dijkstra, but you sort by `g + h`. `g` is the cost so far. `h` is a guess of the cost left. A good guess pulls the search toward the goal.

### Real-life analogy

Driving across a city. Dijkstra is checking every road within 10 minutes, then 11 minutes, in a growing circle around you. A* is the same, but you also look at the straight-line distance to the goal. You stop checking roads that go the wrong way.

## 2. Diagram

```mermaid
graph LR
  A((0)) -- 4 --> B((1))
  A -- 1 --> C((2))
  C -- 2 --> B
  B -- 1 --> D((3))
  C -- 5 --> D
```

```
Dijkstra from 0:
pop (0,0): relax 1 -> 4, 2 -> 1
pop (1,2): relax 1 -> 3 (better than 4), 3 -> 6
pop (3,1): relax 3 -> 4 (better than 6)
pop (4,3): done           dist = [0, 3, 1, 4]

A* heuristic rule:
admissible : h(n) <= true cost from n to goal   (never too big)
consistent : h(a) <= cost(a,b) + h(b)           (never drops faster than the real cost)
consistent  =>  admissible, and each node is settled once, like Dijkstra
```

## 3. Signals in a problem

| You read | Think |
|---|---|
| "cheapest", "minimum cost", "fastest route", with positive weights | Dijkstra |
| "minimum number of obstacles removed", weights 0 or 1 | 0-1 BFS |
| "negative", "refund", "discount" edge | Bellman-Ford |
| "at most K stops" | Bellman-Ford with K rounds, or BFS over (node, stops) |
| grid, one start, one goal, coordinates known | A* with Manhattan distance |
| "minimise the maximum edge on the path" | Dijkstra variant (use max instead of sum) or union-find |

## 4. Template code: Dijkstra, 0-1 BFS, Bellman-Ford

The script also has `dijkstra_path`. It keeps `prev[v]`, the node before `v` on the best path, and walks back from the goal to rebuild the route. It stops early when the goal is popped, because the first pop of a node is final. A random check compares everything with Floyd-Warshall (all pairs, brute force).

```python
import heapq
import random
from collections import deque

INF = float("inf")


# Dijkstra with a heap. adj[u] = list of (v, weight), all weights >= 0
def dijkstra(adj, src):
    dist = [INF] * len(adj)
    dist[src] = 0
    heap = [(0, src)]
    while heap:
        d, u = heapq.heappop(heap)
        # stale entry: a shorter path to u was already found
        if d > dist[u]:
            continue
        for v, w in adj[u]:
            nd = d + w
            if nd < dist[v]:
                dist[v] = nd
                heapq.heappush(heap, (nd, v))
    return dist


# 0-1 BFS: weights are only 0 or 1. Use a deque, no heap
def zero_one_bfs(adj, src):
    dist = [INF] * len(adj)
    dist[src] = 0
    dq = deque([src])
    while dq:
        u = dq.popleft()
        for v, w in adj[u]:
            if dist[u] + w < dist[v]:
                dist[v] = dist[u] + w
                # weight 0 goes to the front, weight 1 to the back
                if w == 0:
                    dq.appendleft(v)
                else:
                    dq.append(v)
    return dist


# Bellman-Ford: handles negative edges. Returns None if a negative cycle is reachable
def bellman_ford(n, edges, src):
    dist = [INF] * n
    dist[src] = 0
    for _ in range(n - 1):
        changed = False
        for u, v, w in edges:
            if dist[u] + w < dist[v]:
                dist[v] = dist[u] + w
                changed = True
        if not changed:
            break
    # one more pass: any improvement means a negative cycle
    for u, v, w in edges:
        if dist[u] + w < dist[v]:
            return None
    return dist


# Dijkstra with the route: prev[v] = the node before v on the best path, early exit at dst
def dijkstra_path(adj, src, dst):
    dist = [INF] * len(adj)
    prev = [-1] * len(adj)
    dist[src] = 0
    heap = [(0, src)]
    while heap:
        d, u = heapq.heappop(heap)
        if d > dist[u]:
            continue
        # first pop of dst is final: stop early
        if u == dst:
            break
        for v, w in adj[u]:
            if d + w < dist[v]:
                dist[v] = d + w
                prev[v] = u
                heapq.heappush(heap, (d + w, v))
    if dist[dst] == INF:
        return INF, []
    path = [dst]
    while path[-1] != src:
        path.append(prev[path[-1]])
    return dist[dst], path[::-1]


# Floyd-Warshall, only for the random check (brute force for all pairs)
def floyd(adj):
    n = len(adj)
    d = [[INF] * n for _ in range(n)]
    for u in range(n):
        d[u][u] = 0
        for v, w in adj[u]:
            d[u][v] = min(d[u][v], w)
    for k in range(n):
        for i in range(n):
            for j in range(n):
                if d[i][k] + d[k][j] < d[i][j]:
                    d[i][j] = d[i][k] + d[k][j]
    return d


if __name__ == "__main__":
    adj = [[(1, 4), (2, 1)], [(3, 1)], [(1, 2), (3, 5)], []]
    assert dijkstra(adj, 0) == [0, 3, 1, 4]
    adj01 = [[(1, 0), (2, 1)], [(2, 1), (3, 1)], [(3, 0)], []]
    assert zero_one_bfs(adj01, 0) == [0, 0, 1, 1]
    edges = [(0, 1, 4), (0, 2, 5), (1, 2, -3), (2, 3, 2)]
    assert bellman_ford(4, edges, 0) == [0, 4, 1, 3]
    assert bellman_ford(3, [(0, 1, 1), (1, 2, -2), (2, 1, 1)], 0) is None
    assert dijkstra_path(adj, 0, 3) == (4, [0, 2, 1, 3])
    assert dijkstra_path([[], []], 0, 1) == (INF, [])
    # random check against Floyd-Warshall, with and without 0 weights
    random.seed(19)
    for _ in range(300):
        n = random.randint(1, 7)
        a = [[] for _ in range(n)]
        for _ in range(random.randint(0, 14)):
            u, v = random.randrange(n), random.randrange(n)
            a[u].append((v, random.randint(0, 6)))
        fw = floyd(a)
        for s0 in range(n):
            assert dijkstra(a, s0) == fw[s0]
            for t in range(n):
                dd, path = dijkstra_path(a, s0, t)
                assert dd == fw[s0][t]
                if path:
                    assert path[0] == s0 and path[-1] == t
                    cost = sum(min(w for x, w in a[path[i]] if x == path[i + 1]) for i in range(len(path) - 1))
                    assert cost == dd
        b = [[(v, 1 if w else 0) for v, w in row] for row in a]
        assert all(zero_one_bfs(b, s0) == floyd(b)[s0] for s0 in range(n))
    print("Dijkstra dist from 0:", dijkstra(adj, 0), "| path 0->3:", dijkstra_path(adj, 0, 3))
    print("0-1 BFS:", zero_one_bfs(adj01, 0), "| Bellman-Ford:", bellman_ford(4, edges, 0))
    print("negative cycle:", bellman_ford(3, [(0, 1, 1), (1, 2, -2), (2, 1, 1)], 0))
    print("shortest paths: all asserts passed")
```

### Test run

```text
Dijkstra dist from 0: [0, 3, 1, 4] | path 0->3: (4, [0, 2, 1, 3])
0-1 BFS: [0, 0, 1, 1] | Bellman-Ford: [0, 4, 1, 3]
negative cycle: None
shortest paths: all asserts passed
```

Exit code: 0

## 5. Template code: A* and a worked grid comparison

The grid is 10 x 10. A wall at column 5 covers rows 0 to 7. The gap is at rows 8 and 9. Start (0,0), goal (0,9). Both searches count how many nodes they pop.

```python
import heapq
import random
from collections import deque

DIRS = ((1, 0), (-1, 0), (0, 1), (0, -1))


# Manhattan distance: admissible and consistent on a 4-direction grid with step cost 1
def manhattan(a, b):
    return abs(a[0] - b[0]) + abs(a[1] - b[1])


# A* on a grid. h=None gives plain Dijkstra. Returns (path length, nodes popped)
def search(grid, start, goal, h=None):
    rows, cols = len(grid), len(grid[0])
    h = h or (lambda p, g: 0)
    best = {start: 0}
    heap = [(h(start, goal), 0, start)]
    popped = 0
    while heap:
        f, g, cur = heapq.heappop(heap)
        # stale entry
        if g > best[cur]:
            continue
        popped += 1
        if cur == goal:
            return g, popped
        for dx, dy in DIRS:
            nx, ny = cur[0] + dx, cur[1] + dy
            if 0 <= nx < rows and 0 <= ny < cols and grid[nx][ny] != '#':
                ng = g + 1
                if ng < best.get((nx, ny), float("inf")):
                    best[(nx, ny)] = ng
                    heapq.heappush(heap, (ng + h((nx, ny), goal), ng, (nx, ny)))
    return -1, popped


if __name__ == "__main__":
    # 10x10 open grid with a wall in the middle that has a gap at the bottom
    grid = [list("." * 10) for _ in range(10)]
    for r in range(8):
        grid[r][5] = '#'
    grid = ["".join(r) for r in grid]
    start, goal = (0, 0), (0, 9)
    d_len, d_pop = search(grid, start, goal)
    a_len, a_pop = search(grid, start, goal, manhattan)
    print("Dijkstra: length", d_len, "popped", d_pop)
    print("A*      : length", a_len, "popped", a_pop)
    # both must find the same shortest length
    assert d_len == a_len == 25
    # A* with a good heuristic should pop no more nodes
    assert a_pop <= d_pop
    # open grid, goal straight ahead: A* pops far fewer
    open_grid = ["." * 10] * 10
    dl, dp = search(open_grid, (0, 0), (0, 9))
    al, ap = search(open_grid, (0, 0), (0, 9), manhattan)
    print("open grid Dijkstra popped", dp, "A* popped", ap)
    assert dl == al == 9 and ap < dp
    # random check: A* (Manhattan) and Dijkstra against plain BFS on random grids
    random.seed(21)
    for _ in range(300):
        R, C = random.randint(1, 7), random.randint(1, 7)
        g = ["".join('#' if random.random() < 0.3 else '.' for _ in range(C)) for _ in range(R)]
        s0, t0 = (0, 0), (R - 1, C - 1)
        if g[0][0] == '#' or g[R - 1][C - 1] == '#':
            continue
        ref = {s0: 0}
        q = deque([s0])
        while q:
            x, y = q.popleft()
            for dx, dy in DIRS:
                nx, ny = x + dx, y + dy
                if 0 <= nx < R and 0 <= ny < C and g[nx][ny] != '#' and (nx, ny) not in ref:
                    ref[(nx, ny)] = ref[(x, y)] + 1
                    q.append((nx, ny))
        want = ref.get(t0, -1)
        assert search(g, s0, t0)[0] == want
        assert search(g, s0, t0, manhattan)[0] == want
    print("a-star: all asserts passed")
```

### Test run

```text
Dijkstra: length 25 popped 92
A*      : length 25 popped 82
open grid Dijkstra popped 46 A* popped 10
a-star: all asserts passed
```

Exit code: 0

**Reading the result.** Both return 25. Down 8 rows, across 9 columns, up 8 rows. A* pops 82 nodes and Dijkstra pops 92. The gain is small here, because the wall forces the path to go away from the goal first. On an open grid with the goal straight ahead, A* pops 10 and Dijkstra pops 46. Lesson: A* helps most when the guess points the right way. A wall that forces a detour makes the guess less useful. A* is never worse in correctness if `h` is consistent.

**Admissible vs consistent.** Admissible: `h` never goes above the true cost left. Consistent: `h(a) <= cost(a,b) + h(b)` on every edge. Consistent implies admissible. With a consistent `h`, the first pop of a node is final. This script also lets a node be pushed again when it finds a cheaper cost (the `best` check), so it stays correct with an admissible `h` that is not consistent. A random check compares A* and Dijkstra with plain BFS on random grids.

These counts are from the run above. They change if you change the grid or the order of neighbours.

## 6. Brute force, then thought process, then better approach

**Brute force:** list every path from the start to the end, add the costs, take the smallest. The number of paths grows very fast.

**Thought process:** if I know the cheapest way to reach a node, any longer way to that node is useless. So I only need one best value per node. I take the smallest unfinished value, and try to improve its neighbours. That is "relaxing" an edge.

**Better approach:** keep the values in a heap so the smallest is cheap to find. Push a new pair each time a value improves. When a popped pair is older than the stored best (`d > dist[u]`), skip it.

## 7. Complexity

| Algorithm | Time | Space |
|---|---|---|
| Dijkstra with heapq | O((V+E) log V) | O(V+E) |
| 0-1 BFS | O(V+E) | O(V) |
| Bellman-Ford | O(V*E) | O(V) |
| A* | up to Dijkstra's bound; often much less | same |

## 8. Worked examples with dry runs

**Example 1: Dijkstra.** The graph in the diagram.

| Pop | dist after relax | heap after |
|---|---|---|
| (0, node 0) | [0,4,1,inf] | (1,n2),(4,n1) |
| (1, node 2) | n1: 1+2=3 wins. n3: 1+5=6 | (3,n1),(4,n1),(6,n3) |
| (3, node 1) | n3: 3+1=4 wins | (4,n1),(4,n3),(6,n3) |
| (4, node 1) | stale: 4 > dist[1]=3, skip | |
| (4, node 3) | no neighbours | |

Answer `[0,3,1,4]`.

**Example 2: 0-1 BFS.** Weight 0 goes to the front of the deque, weight 1 to the back. The deque stays sorted by distance, so no heap is needed.

**Example 3: Bellman-Ford with a negative edge.** Edges (0,1,4), (0,2,5), (1,2,-3), (2,3,2). Edges are scanned in list order. After the first pass dist = [0,4,1,3]. Node 2 first gets 5 from the edge (0,2), then 4-3 = 1 from the edge (1,2). Dijkstra's "closest is final" rule is not safe with negative edges, even though this small graph happens to work. A negative cycle keeps improving on the n-th pass. Example: 1->2 costs -2 and 2->1 costs 1, so one loop costs -1. That extra pass returns `None`.

## 9. Common mistakes

- Dijkstra with a negative edge. It silently gives a wrong answer.
- No stale check. The code is still right but slower.
- Pushing the node first and the cost second in the heap tuple. Heap sorts by the first item.
- A* with an `h` that is too big (not admissible). It can return a path that is not the cheapest.
- Manhattan distance used when diagonal moves are allowed. Then it is too big. Use Chebyshev distance.
- Marking a node "done" at push time in Dijkstra. Mark it at pop time.
- Equal costs in the heap and un-comparable nodes in the tuple. Use ints or add an index.

## 10. How it shows up in the interview

The Rubrik doc names Dijkstra and A* under Graphs & Trees. The pack's bank has no Dijkstra or A* row, so the questions G01 and G02 were added for this named topic. The pack's tiers say the hard contest set includes graphs. [GUESS] A routing or "cheapest path" prompt could appear.

Related files:
- [G01-dijkstra-shortest-path](../example-questions/G01-dijkstra-shortest-path.md) and [G02-a-star-grid-pathfinding](../example-questions/G02-a-star-grid-pathfinding.md): full Dijkstra and A* questions (names from the review plan; the files are being written).
- [D07-app-install-order-cycles](../example-questions/D07-app-install-order-cycles.md): graph reasoning, no costs.
- [B15-stamping-the-grid](../example-questions/B15-stamping-the-grid.md): grid practice.

Be ready to answer: "Why is A* correct?" Say: "If `h` never overestimates, the first time A* pops the goal, the path is the cheapest."

## 11. Practice problems

1. Network delay time: Dijkstra from one source, answer is the max distance.
2. Cheapest path in a grid with different cell costs.
3. Path with the minimum effort (Dijkstra with max instead of sum).
4. Minimum obstacles to remove in a grid (0-1 BFS).
5. Cheapest flights with at most K stops (Bellman-Ford, K+1 rounds).
6. Implement A* on a grid with 8 directions and a correct heuristic.
7. Find a negative cycle (Bellman-Ford extra pass).

## 12. Say it like this

> "The edges have positive costs, so I use Dijkstra with a heap. I keep the best known distance for each node. I pop the smallest, skip it if it is stale, and relax its neighbours. That is O((V+E) log V).
> If I know the goal and the grid, I can use A*. I order by cost so far plus a guess. The guess must never be more than the real cost left. Manhattan distance is safe on a 4-direction grid. With a good guess it expands fewer nodes. With a guess of zero it is Dijkstra."

## 13. Follow-ups

**Q: Why does Dijkstra fail with a negative edge?**
A: Dijkstra says "the closest unsettled node is final". That is true only if every edge costs zero or more, because a later edge can never make a path shorter. With a negative edge, a node I already settled may get a cheaper path later. I use Bellman-Ford for that case.

**Q: Is Manhattan distance admissible with diagonal moves?**
A: No. A diagonal step covers two units of Manhattan distance for one unit of cost, so `h` can be too big. I use Chebyshev distance, `max(dx, dy)`, if a diagonal costs 1.

**Q: How do I return the route and not only the cost?**
A: I keep `prev[v]` each time I improve `dist[v]`. At the end I walk from the goal back to the start and reverse the list. The script has `dijkstra_path`.

**Q: When is A* no better than Dijkstra?**
A: When `h` is zero, it is Dijkstra. When a wall forces a detour away from the goal, as in the worked grid, A* pops 82 nodes against 92. The guess helps most when the goal is straight ahead (10 against 46 on the open grid).

## 14. Sources

- Rubrik interview doc, Algo Coding list: "Dijkstra's, A*". The pack has no Dijkstra row. No web page was opened for this lesson.
- Standard algorithms knowledge. The pop counts above come from the run in "Test run".
