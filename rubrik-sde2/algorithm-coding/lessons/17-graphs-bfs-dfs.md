# Lesson 17: Graphs, BFS and DFS

Previous: [16](16-tries.md). Next: [18](18-topological-sort-and-union-find.md). [Index](00-index.md).

Part of the Rubrik SDE2 Algo Coding prep. The Rubrik doc lists "Graphs & Trees (DFS, BFS, Dijkstra's, A*, Trie)" under Algo Coding. This lesson is the base for 18 and 19.

## 1. The idea in plain words

A graph is dots (nodes) and lines (edges). A line can have a direction. A line can have a cost.

Two ways to walk it:

- **BFS** visits the near nodes first, then the next ring. It uses a queue. On a graph with no costs it gives the fewest edges to every node.
- **DFS** goes as deep as it can, then backs up. It uses a stack (or recursion). It is good for "does a path exist", cycles, and components.

### Real-life analogy

A rumour in an office. BFS is the rumour reaching everyone one hop away, then everyone two hops away. DFS is one person who tells one friend, who tells one friend, until someone has no new friend to tell. Then it goes back.

## 2. Diagram

```mermaid
graph LR
  0 --- 1
  0 --- 2
  1 --- 3
  2 --- 3
  4 --- 5
```

```
BFS from 0:  ring 0: [0]   ring 1: [1,2]   ring 2: [3]     (4 and 5 never reached)
DFS from 0:  0 -> 1 -> 3 -> (back) -> 2
```

Two components: {0,1,2,3} and {4,5}.

## 3. Signals in a problem

| You read | Think |
|---|---|
| "fewest steps", "minimum moves", no costs | BFS |
| "is there a path", "can we reach" | DFS or BFS |
| "number of groups", "islands", "provinces" | components |
| "grid" with walls and moves | grid graph, BFS |
| "can we split into two teams", "no two enemies together" | bipartite check |
| "circular dependency", "deadlock" | cycle detection |

## 4. Representations

| Form | Space | Edge check | Use when |
|---|---|---|---|
| Adjacency list `adj[u] = [v, ...]` | O(V+E) | O(deg) | Almost always |
| Adjacency matrix | O(V^2) | O(1) | Dense graph, small V |
| Edge list | O(E) | O(E) | Bellman-Ford, union-find |
| Implicit (grid, state) | none | compute | Grid cells, puzzle states |

In an interview, say: "I will use an adjacency list." Ask first: directed or not? Can there be self loops or repeated edges? Can nodes be disconnected?

## 5. Template code

The script has: BFS distances, DFS recursive and iterative, connected components, cycle detection (undirected and directed), a directed cycle that is printed, bipartite check, grid islands, grid shortest path, and multi-source BFS (rotting oranges). It ends with asserts and a random check against brute force.

**Multi-source BFS.** Put all sources in the queue at distance 0 before the loop. The rings then grow from every source at the same time. Use it for "rotting oranges", "walls and gates" and "distance to the nearest 0".

```python
import random
from collections import deque


# Build an adjacency list from an edge list (undirected or directed)
def build(n, edges, directed=False):
    adj = [[] for _ in range(n)]
    for u, v in edges:
        adj[u].append(v)
        if not directed:
            adj[v].append(u)
    return adj


# BFS from src: returns the distance (edge count) to every node, -1 if unreachable
def bfs(adj, src):
    dist = [-1] * len(adj)
    dist[src] = 0
    q = deque([src])
    while q:
        u = q.popleft()
        for v in adj[u]:
            if dist[v] == -1:
                dist[v] = dist[u] + 1
                q.append(v)
    return dist


# DFS, recursive version: returns the visit order
def dfs_rec(adj, src):
    seen, order = set(), []

    def go(u):
        seen.add(u)
        order.append(u)
        for v in adj[u]:
            if v not in seen:
                go(v)

    go(src)
    return order


# DFS, iterative version with an explicit stack (no recursion limit problem)
def dfs_iter(adj, src):
    seen, order, stack = set(), [], [src]
    while stack:
        u = stack.pop()
        if u in seen:
            continue
        seen.add(u)
        order.append(u)
        # push in reverse so the first neighbour is visited first
        for v in reversed(adj[u]):
            if v not in seen:
                stack.append(v)
    return order


# Count connected components of an undirected graph
def components(adj):
    seen, count = [False] * len(adj), 0
    for s in range(len(adj)):
        if not seen[s]:
            count += 1
            seen[s] = True
            q = deque([s])
            while q:
                u = q.popleft()
                for v in adj[u]:
                    if not seen[v]:
                        seen[v] = True
                        q.append(v)
    return count


# Undirected cycle: an edge to a visited node that is not my parent
def has_cycle_undirected(adj):
    seen = [False] * len(adj)
    for s in range(len(adj)):
        if seen[s]:
            continue
        seen[s] = True
        stack = [(s, -1)]
        while stack:
            u, parent = stack.pop()
            for v in adj[u]:
                # shortcut: wrong on parallel edges, so dedupe them first
                if v == parent:
                    continue
                if seen[v]:
                    return True
                seen[v] = True
                stack.append((v, u))
    return False


# Directed cycle: three colours. 0 new, 1 on the current path, 2 done
def has_cycle_directed(adj):
    color = [0] * len(adj)

    def go(u):
        color[u] = 1
        for v in adj[u]:
            if color[v] == 1:
                return True
            if color[v] == 0 and go(v):
                return True
        color[u] = 2
        return False

    return any(color[s] == 0 and go(s) for s in range(len(adj)))


# Bipartite check: 2-colour with BFS; same colour on an edge means odd cycle
def is_bipartite(adj):
    color = [-1] * len(adj)
    for s in range(len(adj)):
        if color[s] != -1:
            continue
        color[s] = 0
        q = deque([s])
        while q:
            u = q.popleft()
            for v in adj[u]:
                if color[v] == -1:
                    color[v] = 1 - color[u]
                    q.append(v)
                elif color[v] == color[u]:
                    return False
    return True


# Grid as a graph: count islands of '1' (4-direction neighbours)
def num_islands(grid):
    rows, cols, count = len(grid), len(grid[0]), 0
    seen = set()
    for r in range(rows):
        for c in range(cols):
            if grid[r][c] == '1' and (r, c) not in seen:
                count += 1
                seen.add((r, c))
                q = deque([(r, c)])
                while q:
                    x, y = q.popleft()
                    for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1)):
                        nx, ny = x + dx, y + dy
                        if 0 <= nx < rows and 0 <= ny < cols \
                                and grid[nx][ny] == '1' and (nx, ny) not in seen:
                            seen.add((nx, ny))
                            q.append((nx, ny))
    return count


# Grid shortest path: BFS from top-left to bottom-right, '#' is a wall
def grid_shortest(grid):
    rows, cols = len(grid), len(grid[0])
    if grid[0][0] == '#' or grid[-1][-1] == '#':
        return -1
    dist = {(0, 0): 0}
    q = deque([(0, 0)])
    while q:
        x, y = q.popleft()
        if (x, y) == (rows - 1, cols - 1):
            return dist[(x, y)]
        for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1)):
            nx, ny = x + dx, y + dy
            if 0 <= nx < rows and 0 <= ny < cols and grid[nx][ny] != '#' \
                    and (nx, ny) not in dist:
                dist[(nx, ny)] = dist[(x, y)] + 1
                q.append((nx, ny))
    return -1


# Directed cycle that also returns the cycle itself (follow-up), or None
def find_cycle_directed(adj):
    color = [0] * len(adj)
    path = []

    def go(u):
        color[u] = 1
        path.append(u)
        for v in adj[u]:
            if color[v] == 1:
                # v is on the current path: the cycle is path from v to the end
                return path[path.index(v):] + [v]
            if color[v] == 0:
                found = go(v)
                if found:
                    return found
        path.pop()
        color[u] = 2
        return None

    for s in range(len(adj)):
        if color[s] == 0:
            found = go(s)
            if found:
                return found
    return None


# Multi-source BFS: all sources start in the queue at distance 0
def multi_source_bfs(adj, sources):
    dist = [-1] * len(adj)
    q = deque()
    for s in sources:
        dist[s] = 0
        q.append(s)
    while q:
        u = q.popleft()
        for v in adj[u]:
            if dist[v] == -1:
                dist[v] = dist[u] + 1
                q.append(v)
    return dist


# Rotting oranges on a grid: minutes until all fresh (1) rot, -1 if impossible
def rotting_oranges(grid):
    rows, cols = len(grid), len(grid[0])
    q = deque((r, c) for r in range(rows) for c in range(cols) if grid[r][c] == 2)
    fresh = sum(row.count(1) for row in grid)
    grid = [row[:] for row in grid]
    minutes = 0
    while q and fresh:
        minutes += 1
        for _ in range(len(q)):
            x, y = q.popleft()
            for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1)):
                nx, ny = x + dx, y + dy
                if 0 <= nx < rows and 0 <= ny < cols and grid[nx][ny] == 1:
                    grid[nx][ny] = 2
                    fresh -= 1
                    q.append((nx, ny))
    return minutes if fresh == 0 else -1


# Brute force for the random check: shortest distance to the nearest source
def nearest_source_brute(adj, sources):
    best = []
    for u in range(len(adj)):
        ds = [bfs(adj, s)[u] for s in sources]
        ds = [d for d in ds if d != -1]
        best.append(min(ds) if ds else -1)
    return best


# Brute force for the random check: is there any directed cycle (reachability test)
def has_cycle_brute(adj):
    n = len(adj)
    reach = [set(adj[u]) for u in range(n)]
    for _ in range(n):
        for u in range(n):
            for v in list(reach[u]):
                reach[u] |= reach[v]
    return any(u in reach[u] for u in range(n))


if __name__ == "__main__":
    g = build(6, [(0, 1), (0, 2), (1, 3), (2, 3), (4, 5)])
    assert bfs(g, 0) == [0, 1, 1, 2, -1, -1]
    assert dfs_rec(g, 0) == [0, 1, 3, 2]
    assert dfs_iter(g, 0) == [0, 1, 3, 2]
    assert components(g) == 2
    assert has_cycle_undirected(g) is True
    assert has_cycle_undirected(build(3, [(0, 1), (1, 2)])) is False
    d = build(3, [(0, 1), (1, 2), (2, 0)], directed=True)
    assert has_cycle_directed(d) is True
    assert has_cycle_directed(build(3, [(0, 1), (1, 2), (0, 2)], True)) is False
    assert is_bipartite(build(4, [(0, 1), (1, 2), (2, 3), (3, 0)])) is True
    assert is_bipartite(build(3, [(0, 1), (1, 2), (2, 0)])) is False
    grid = ["11000", "11000", "00100", "00011"]
    assert num_islands(grid) == 3
    maze = ["..#", "..#", "..."]
    assert grid_shortest(maze) == 4
    assert grid_shortest([".#", "#."]) == -1
    cyc = find_cycle_directed(d)
    assert cyc == [0, 1, 2, 0]
    assert find_cycle_directed(build(3, [(0, 1), (1, 2)], True)) is None
    assert multi_source_bfs(build(5, [(0, 1), (1, 2), (2, 3), (3, 4)]), [0, 4]) == [0, 1, 2, 1, 0]
    assert rotting_oranges([[2, 1, 1], [1, 1, 0], [0, 1, 1]]) == 4
    assert rotting_oranges([[2, 1, 1], [0, 1, 1], [1, 0, 1]]) == -1
    # random check: optimal code against brute force
    random.seed(17)
    for _ in range(300):
        n = random.randint(1, 7)
        edges = [(random.randrange(n), random.randrange(n)) for _ in range(random.randint(0, 9))]
        edges = [(a, b) for a, b in edges if a != b]
        und = build(n, list(set(tuple(sorted(e)) for e in edges)))
        srcs = random.sample(range(n), random.randint(1, min(2, n)))
        assert multi_source_bfs(und, srcs) == nearest_source_brute(und, srcs)
        dg = build(n, edges, directed=True)
        assert has_cycle_directed(dg) == has_cycle_brute(dg)
        c = find_cycle_directed(dg)
        assert (c is not None) == has_cycle_brute(dg)
        if c:
            assert c[0] == c[-1] and all(c[i + 1] in dg[c[i]] for i in range(len(c) - 1))
    print("BFS distances from 0:", bfs(g, 0))
    print("DFS order from 0:", dfs_rec(g, 0))
    print("components:", components(g), "| islands:", num_islands(grid), "| maze steps:", grid_shortest(maze))
    print("cycle found:", cyc, "| rotting oranges minutes:", rotting_oranges([[2, 1, 1], [1, 1, 0], [0, 1, 1]]))
    print("graphs: all asserts passed")
```

### Test run

```text
BFS distances from 0: [0, 1, 1, 2, -1, -1]
DFS order from 0: [0, 1, 3, 2]
components: 2 | islands: 3 | maze steps: 4
cycle found: [0, 1, 2, 0] | rotting oranges minutes: 4
graphs: all asserts passed
```

Exit code: 0

## 6. Brute force, then thought process, then better approach

**Brute force for "number of groups":** for each pair of nodes, test if a path exists. That is O(V^2 * (V+E)). Too slow.

**Thought process:** if I start at one node and mark everything I can reach, all of those are one group. I never need to start from a marked node again.

**Better approach:** one loop over nodes. Start a BFS only from unmarked nodes. Count the starts. Each node and edge is touched once: O(V+E).

## 7. Complexity

| Task | Time | Space |
|---|---|---|
| BFS or DFS | O(V+E) | O(V) |
| Components | O(V+E) | O(V) |
| Cycle check | O(V+E) | O(V) |
| Bipartite | O(V+E) | O(V) |
| Grid R x C | O(R*C) | O(R*C) |

## 8. Worked examples with dry runs

**Example 1: BFS distances.** Graph from the diagram, `bfs(g, 0)`.

| Step | Pop | dist after | queue after |
|---|---|---|---|
| start | | [0,-1,-1,-1,-1,-1] | [0] |
| 1 | 0 | dist[1]=1, dist[2]=1 | [1,2] |
| 2 | 1 | dist[3]=2 | [2,3] |
| 3 | 2 | 3 already set | [3] |
| 4 | 3 | nothing new | [] |

Result `[0,1,1,2,-1,-1]`. The -1 values are nodes 4 and 5.

**Example 2: directed cycle with colours.** Edges 0->1, 1->2, 2->0.

1. go(0): colour[0]=1. Neighbour 1 is colour 0, so go(1).
2. go(1): colour[1]=1. Neighbour 2 is colour 0, so go(2).
3. go(2): colour[2]=1. Neighbour 0 has colour 1. It is on the current path. Cycle found.

Why three colours: in a directed graph, seeing a node that is "done" (colour 2) is fine. Edges 0->1, 1->2, 0->2 have no cycle, but 2 is reached twice.

**Example 3: undirected cycle.** Edge to a seen node that is not my parent means a cycle. For 0-1, 1-2, 0-2: from 0 go to 1, from 1 go to 2, from 2 see 0 (seen, not parent 1). Cycle.

**Example 4: grid shortest path.** Maze `["..#","..#","..."]`. Moves right/down only on open cells: (0,0) -> (1,0) -> (2,0) -> (2,1) -> (2,2). That is 4 steps. BFS finds it because it reaches (2,2) in ring 4 first.

## 9. Common mistakes

- Marking visited when you **pop** from the BFS queue instead of when you **push**. The same node gets pushed many times and it is slow.
- Using recursion DFS on 10^5 nodes. Python's default limit is about 1000 frames. Use the iterative version, or ask the interviewer about input size.
- Using the undirected "skip parent" trick on a directed graph. Directed graphs need the colour method.
- Forgetting disconnected graphs. Always loop over all start nodes.
- Parallel edges between the same two nodes break the "skip parent" shortcut. Dedupe first.
- Bipartite check only from node 0. Graphs can be disconnected.
- Grid: mixing up (row, col) and (x, y). Check the bounds before indexing.

## 10. How it shows up in the interview

- [G04-bfs-dfs-grid-and-graph](../example-questions/G04-bfs-dfs-grid-and-graph.md): a full BFS and DFS question (name from the review plan; the file is being written).
- [D07-app-install-order-cycles](../example-questions/D07-app-install-order-cycles.md): a directed dependency graph. Cycle detection and order. Continue in lesson 18.
- [A01-dependency-job-scheduler](../../system-coding/example-questions/A01-dependency-job-scheduler.md): jobs and dependencies. Same graph, with threads.
- [T08-smallest-string-with-swaps](../example-questions/T08-smallest-string-with-swaps.md): swap pairs are edges. Components decide the answer (lesson 18).
- [B15-stamping-the-grid](../example-questions/B15-stamping-the-grid.md): grid thinking (the pack points to prefix sums for this one).

The Rubrik doc names DFS and BFS directly. Expect to code one from memory without help.

## 11. Practice problems

1. Number of islands on a grid (done in the script; redo with DFS).
2. Shortest path in a grid with walls (BFS). Then allow diagonal moves.
3. Clone a graph.
4. Course schedule: can all courses be finished? (cycle in a directed graph)
5. Is the graph a valid tree? (connected and V-1 edges)
6. Possible bipartition of people with a dislike list.
7. Rotting oranges, or any "multi-source BFS": start the queue with all sources at once.
8. Word ladder (implicit graph; neighbours are words that differ by one letter).

LeetCode numbers are not printed here because I did not check them. Search by the title.

## 12. Say it like this

> "I model this as a graph with an adjacency list. The question asks for the fewest steps and every move costs the same, so I use BFS with a queue. I mark a node visited when I push it, so each node enters the queue once. That gives O(V+E) time and O(V) space. For a disconnected graph I loop over all start nodes. I will test with a graph that has two components and with one that has a cycle."

## 13. Follow-ups

**Q: Detect a cycle in a directed graph and print it.**
A: I use DFS with three colours. When I see a node that is still on the current path, I have a cycle. I keep the path in a list, and I cut it from that node to the end. The script does this in `find_cycle_directed`. It is O(V+E).

**Q: BFS or DFS: which uses more memory?**
A: BFS holds one whole ring in the queue, so on a wide graph it can hold O(V). DFS holds one path, so on a deep graph it holds O(depth). On a chain DFS is the bigger one. On a star BFS is the bigger one.

**Q: The graph has 10^5 nodes in a chain. DFS crashes. Why, and what do I do?**
A: Python stops at about 1000 nested calls by default, so recursive DFS raises `RecursionError`. I switch to the iterative version with my own stack. I would not raise the limit as the main fix.

**Q: Shortest path in a 0/1 grid with many starts?**
A: Multi-source BFS. All starts go in the queue first, and every cell gets its distance to the nearest start in O(R*C).

## 14. Sources

- Rubrik interview doc, Algo Coding list: "Graphs & Trees (DFS, BFS, Dijkstra's, A*, Trie)". No web page was opened for this lesson.
- The rest is standard algorithms knowledge. Each script was run (see "Test run").
