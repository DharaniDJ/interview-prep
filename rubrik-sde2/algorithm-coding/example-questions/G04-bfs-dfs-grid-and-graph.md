# G04. BFS and DFS on a Grid and a Graph

> Source: Rubrik interview doc, topics "DFS, BFS" (before this file only D07 and T07 touched them). LeetCode shapes, number and title checked in the doocs/leetcode GitHub folder listing (I did not open the LeetCode pages): LC 200 "Number of Islands", LC 994 "Rotting Oranges" (multi-source BFS). Difficulty: not rated in the pack [GUESS: medium].
> Theory: [lesson 17](../lessons/17-graphs-bfs-dfs.md), [lesson 18](../lessons/18-topological-sort-and-union-find.md). Related: [D07](D07-app-install-order-cycles.md), [G02](G02-a-star-grid-pathfinding.md). Back to [index](00-index.md).

## 1. The prompt (my words)

This file has five small tasks on grids and graphs:

1. **Islands.** A grid has `1` for land and `0` for water. Count the islands. Land cells touch up, down, left, right.
2. **Shortest steps.** From a start cell to a goal cell, `0` is open and `1` is a wall. Return the fewest steps, or -1.
3. **Iterative DFS.** Do the island count without recursion, so a huge grid does not crash.
4. **Multi-source BFS.** Several cells are sources. For each open cell, return the distance to the nearest source.
5. **Cycle detection.** Does a directed graph have a cycle? Does an undirected graph?

## 2. What the interviewer tests

- Do you pick BFS for fewest steps and DFS for "connected" questions?
- Do you know Python's recursion limit and how to avoid it?
- Can you start BFS from many sources at once?
- Do you know the three-color idea for directed cycles, and union-find for undirected?

## 3. Clarifying questions

| Question | Default answer I assume |
|---|---|
| Diagonal neighbors? | No. 4 directions. |
| Grid values? | Ints 0 and 1. |
| Can I change the input grid? | I use a separate `seen` array, so no. |
| Empty grid? | 0 islands. |
| Graph input? | `n` nodes and an edge list. |
| Self loop? | Counts as a cycle. |

## 4. Assumptions

- Grid is rectangular. Sizes up to about 1,000 x 1,000 [GUESS].
- Nodes are ints 0 to n-1.

## 5. Brute force

For islands, the shortest code is a recursive flood fill. It is correct, but Python's default recursion limit is 1000. A long snake of land crashes it.

```python
def count_islands_recursive(grid):
    # Simple recursive flood fill. Short, but deep recursion can crash.
    if not grid:
        return 0
    rows, cols = len(grid), len(grid[0])
    seen = set()

    def dfs(r, c):
        if not (0 <= r < rows and 0 <= c < cols) or grid[r][c] != 1 or (r, c) in seen:
            return
        seen.add((r, c))
        dfs(r + 1, c)
        dfs(r - 1, c)
        dfs(r, c + 1)
        dfs(r, c - 1)

    count = 0
    for r in range(rows):
        for c in range(cols):
            if grid[r][c] == 1 and (r, c) not in seen:
                count += 1
                dfs(r, c)
    return count


if __name__ == "__main__":
    isl = [[1, 1, 0, 0], [1, 0, 0, 1], [0, 0, 1, 1], [0, 0, 0, 0]]
    assert count_islands_recursive(isl) == 2
    print("recursive islands", count_islands_recursive(isl))
    # A long snake of land is one path 5,000 cells deep: Python stops it.
    snake = [[1] * 5000]
    try:
        count_islands_recursive(snake)
        print("no crash")
    except RecursionError:
        print("RecursionError on a 5,000-cell line")
```

Test run:

```text
recursive islands 2
RecursionError on a 5,000-cell line
```

Complexity: time O(R * C), space O(R * C) for the `seen` set and the call stack.

For cycle detection the brute force is "from each node, can I come back to it?" That is O(n * (n + m)). It is in the optimal script as `has_cycle_brute`, used as the checker.

## 6. Thought process

| Task | Tool | Why |
|---|---|---|
| Count islands | DFS or BFS with `seen` | Each island is one connected group. Start a fill from each unseen land cell. |
| Fewest steps | BFS by levels | The first time BFS reaches a cell, it used the fewest steps, because every step costs 1. |
| No recursion | Own stack of cells | Python has no tail calls. Stack in a list has no depth limit but memory. |
| Nearest source | Put all sources in the queue first | It is like one source that touches all of them. One pass. |
| Directed cycle | 3 colors | White = new, gray = on the current path, black = done. A gray neighbor means a cycle. |
| Undirected cycle | Union-find | An edge between two nodes already in one group closes a cycle. |

Picture for BFS: drop a stone in a pond. Ripple 1 reaches the nearest cells, then ripple 2, and so on. Several stones make several ripples that meet in the middle: that is multi-source BFS.

Picture for DFS: walk a maze and always take the first unexplored door. When stuck, go back.

BFS uses a queue (`deque`). DFS uses a stack (a list). The code is the same with a different end of the list. `list.pop(0)` is O(n), so never use it as a queue.

## 7. Optimal code

```python
import random
from collections import deque

DIRS = [(1, 0), (-1, 0), (0, 1), (0, -1)]


def count_islands(grid):
    # Iterative DFS with a stack: no recursion limit problem on big grids.
    if not grid:
        return 0
    rows, cols = len(grid), len(grid[0])
    seen = [[False] * cols for _ in range(rows)]
    count = 0
    for r in range(rows):
        for c in range(cols):
            if grid[r][c] == 1 and not seen[r][c]:
                count += 1
                seen[r][c] = True
                stack = [(r, c)]
                while stack:
                    cr, cc = stack.pop()
                    for dr, dc in DIRS:
                        nr, nc = cr + dr, cc + dc
                        if (0 <= nr < rows and 0 <= nc < cols
                                and grid[nr][nc] == 1 and not seen[nr][nc]):
                            seen[nr][nc] = True
                            stack.append((nr, nc))
    return count


def shortest_steps(grid, start, goal):
    # BFS by levels. 0 = open, 1 = wall. Returns -1 if unreachable.
    rows, cols = len(grid), len(grid[0])
    if grid[start[0]][start[1]] or grid[goal[0]][goal[1]]:
        return -1
    seen = {start}
    q = deque([start])
    steps = 0
    while q:
        # Process one whole level at a time: that is one more step.
        for _ in range(len(q)):
            r, c = q.popleft()
            if (r, c) == goal:
                return steps
            for dr, dc in DIRS:
                nr, nc = r + dr, c + dc
                if (0 <= nr < rows and 0 <= nc < cols and not grid[nr][nc]
                        and (nr, nc) not in seen):
                    seen.add((nr, nc))
                    q.append((nr, nc))
        steps += 1
    return -1


def multi_source_distance(grid, sources):
    # All sources start in the queue at distance 0. One BFS gives the
    # distance to the nearest source for every open cell.
    rows, cols = len(grid), len(grid[0])
    dist = [[-1] * cols for _ in range(rows)]
    q = deque()
    for r, c in sources:
        dist[r][c] = 0
        q.append((r, c))
    while q:
        r, c = q.popleft()
        for dr, dc in DIRS:
            nr, nc = r + dr, c + dc
            if 0 <= nr < rows and 0 <= nc < cols and not grid[nr][nc] and dist[nr][nc] == -1:
                dist[nr][nc] = dist[r][c] + 1
                q.append((nr, nc))
    return dist


def has_cycle_directed(n, edges):
    # Iterative DFS with colors: 0 new, 1 on the current path, 2 finished.
    adj = [[] for _ in range(n)]
    for u, v in edges:
        adj[u].append(v)
    color = [0] * n
    for s in range(n):
        if color[s]:
            continue
        color[s] = 1
        stack = [(s, 0)]
        while stack:
            u, i = stack.pop()
            if i < len(adj[u]):
                # Come back to u later for its next neighbour.
                stack.append((u, i + 1))
                v = adj[u][i]
                if color[v] == 1:
                    return True
                if color[v] == 0:
                    color[v] = 1
                    stack.append((v, 0))
            else:
                color[u] = 2
    return False


def has_cycle_undirected(n, edges):
    # Union-find: an edge inside one group closes a cycle.
    parent = list(range(n))

    def find(x):
        while parent[x] != x:
            parent[x] = parent[parent[x]]
            x = parent[x]
        return x

    for u, v in edges:
        ru, rv = find(u), find(v)
        if ru == rv:
            return True
        parent[ru] = rv
    return False


def has_cycle_brute(n, edges):
    # Brute force: a directed cycle exists if some node can reach itself.
    adj = [[] for _ in range(n)]
    for u, v in edges:
        adj[u].append(v)
    for s in range(n):
        seen, stack = set(), list(adj[s])
        while stack:
            u = stack.pop()
            if u == s:
                return True
            if u not in seen:
                seen.add(u)
                stack.extend(adj[u])
    return False


if __name__ == "__main__":
    isl = [[1, 1, 0, 0], [1, 0, 0, 1], [0, 0, 1, 1], [0, 0, 0, 0]]
    assert count_islands(isl) == 2
    assert count_islands([]) == 0 and count_islands([[0]]) == 0
    assert count_islands([[1]]) == 1
    print("islands", count_islands(isl))
    # A 700 x 700 snake-free full grid: recursion would crash, this does not.
    big = [[1] * 700 for _ in range(700)]
    assert count_islands(big) == 1
    print("490,000 land cells, islands:", count_islands(big))
    grid = [[0, 0, 0, 0], [1, 1, 0, 1], [0, 0, 0, 0], [0, 1, 1, 0]]
    assert shortest_steps(grid, (0, 0), (3, 3)) == 6
    assert shortest_steps(grid, (0, 0), (0, 0)) == 0
    assert shortest_steps([[0, 1], [1, 0]], (0, 0), (1, 1)) == -1
    print("shortest steps", shortest_steps(grid, (0, 0), (3, 3)))
    d = multi_source_distance(grid, [(0, 0), (3, 3)])
    assert d[3][3] == 0 and d[0][3] == 3 and d[1][0] == -1
    print("multi-source row 0:", d[0], "row 2:", d[2])
    assert has_cycle_directed(3, [(0, 1), (1, 2), (2, 0)])
    assert not has_cycle_directed(3, [(0, 1), (1, 2), (0, 2)])
    assert has_cycle_directed(1, [(0, 0)])
    assert has_cycle_undirected(3, [(0, 1), (1, 2), (2, 0)])
    assert not has_cycle_undirected(3, [(0, 1), (1, 2)])
    print("cycle checks ok")
    # Random tests: directed cycle vs brute force; BFS steps vs a Bellman-style relax.
    rng = random.Random(3)
    for _ in range(300):
        n = rng.randint(1, 7)
        edges = [(rng.randrange(n), rng.randrange(n)) for _ in range(rng.randint(0, 9))]
        assert has_cycle_directed(n, edges) == has_cycle_brute(n, edges)
    for _ in range(300):
        n = rng.randint(2, 7)
        g = [[1 if rng.random() < 0.3 else 0 for _ in range(n)] for _ in range(n)]
        g[0][0] = g[n - 1][n - 1] = 0
        # Brute force: relax distances until nothing changes.
        INF = 10 ** 9
        dist = [[INF] * n for _ in range(n)]
        dist[0][0] = 0
        changed = True
        while changed:
            changed = False
            for r in range(n):
                for c in range(n):
                    if g[r][c]:
                        continue
                    for dr, dc in DIRS:
                        pr, pc = r + dr, c + dc
                        if 0 <= pr < n and 0 <= pc < n and dist[pr][pc] + 1 < dist[r][c]:
                            dist[r][c] = dist[pr][pc] + 1
                            changed = True
        want = dist[n - 1][n - 1] if dist[n - 1][n - 1] < INF else -1
        assert shortest_steps(g, (0, 0), (n - 1, n - 1)) == want
    print("600 random tests match brute force")
```

## 8. Dry run

Islands grid:

```text
1 1 0 0
1 0 0 1
0 0 1 1
0 0 0 0
```

| Scan cell | Action | Count |
|---|---|---|
| (0,0) | land, unseen. Start fill: visits (0,1), (1,0) | 1 |
| (0,1), (1,0) | already seen | 1 |
| (1,3) | land, unseen. Fill visits (2,3), then (2,2) | 2 |
| rest | water or seen | 2 |

Multi-source BFS on the shortest-steps grid, sources (0,0) and (3,3): both start at distance 0. Cell (0,3) is reached from (0,0) in 3 steps. Cell (1,0) is a wall, so it stays -1. The real output below shows rows 0 and 2.

Directed cycle with colors, edges 0->1, 1->2, 2->0: visit 0 (gray), 1 (gray), 2 (gray), then 2 sees 0, which is gray: cycle.

## 9. Tests and real output

In the script: the islands example, empty grid, one cell, a 700 x 700 all-land grid (490,000 cells, one island, no crash), shortest steps on the same grid as [G02](G02-a-star-grid-pathfinding.md), start equals goal, no path, multi-source distances, directed and undirected cycle cases, a self loop, 300 random graphs for directed cycles against `has_cycle_brute`, and 300 random grids for shortest steps against a relaxation brute force (seed 3).

Test run:

```text
islands 2
490,000 land cells, islands: 1
shortest steps 6
multi-source row 0: [0, 1, 2, 3] row 2: [4, 3, 2, 1]
cycle checks ok
600 random tests match brute force
```

## 10. Complexity

| Task | Time | Space |
|---|---|---|
| Islands | O(R * C) | O(R * C) |
| Shortest steps | O(R * C) | O(R * C) |
| Multi-source BFS | O(R * C) | O(R * C) |
| Directed cycle (colors) | O(n + m) | O(n + m) |
| Undirected cycle (union-find) | O(m * alpha(n)), almost O(m) | O(n) |

## 11. How to present it in 45 minutes

| Minutes | What I do and say |
|---|---|
| 0-5 | Ask section 3 questions. Say which task wants BFS and which wants DFS. |
| 5-10 | Brute force: recursive flood fill. Say it breaks at depth 1000. |
| 10-15 | Plan: own stack. Same `seen` idea. |
| 15-25 | Write `count_islands`. |
| 25-32 | Write `shortest_steps` with level-by-level BFS. |
| 32-38 | Test and dry run. Show the 700 x 700 case. |
| 38-42 | Multi-source BFS and the cycle check, as time allows. |
| 42-45 | Complexity and follow-ups. |

## 12. Follow-ups with spoken answers

**Why not recursion?**
"Python stops at depth 1000 by default. A snake of 5,000 land cells crashes the recursive version, which my test shows. I could raise the limit, but the C stack can still overflow. A list as a stack is safe."

**DFS or BFS for islands?**
"Both work. I only need to mark the connected group. I choose DFS with a stack, but BFS is the same size."

**Level order?**
"Use BFS and read `len(q)` at the start of each round. That many items are one level. My `shortest_steps` does this."

**Many sources, many targets?**
"Multi-source BFS from the sources gives each cell its nearest source in one pass. That is O(R * C), not one BFS per source."

**Print the cycle, not only detect it?**
"Keep a `parent` map in the DFS. When a gray node is found, walk `parent` back from the current node until I reach it. I have not coded this here."

**Edges arrive online (undirected)?**
"Union-find. Each new edge: if both ends have the same root, a cycle was just made. Cost is almost O(1) per edge."

**Count islands as land is added one cell at a time?**
"Union-find again: each added cell is a new group, then merge with land neighbors. I name it and have not coded it."

## 13. Common mistakes

- `list.pop(0)` as a queue. Use `deque.popleft()`.
- Marking `seen` when popping, not pushing. The same cell enters the queue many times.
- Row and column swapped in bounds checks on non-square grids.
- Forgetting that start or goal can be a wall.
- For directed cycles, using a plain visited set. A node reached twice by two paths is not a cycle. Use 3 colors.
- Using the undirected union-find check on a directed graph. It gives wrong answers (edges 0->1, 0->2, 1->2 have no directed cycle).
- Counting steps by nodes instead of by edges (off by one).

## 14. Say it like this

"For islands, I scan the grid. When I see unseen land, I count one island and fill all connected land with a stack. I do not use recursion, because Python stops at depth 1000. My own test with a 5,000-cell line shows the crash.

For fewest steps, every move costs 1, so BFS works. I process the queue one level at a time, and each level is one more step.

For many sources, I put all of them in the queue at the start. One pass gives the distance to the nearest source.

For a directed cycle, I use three colors. A gray neighbor means a cycle. For an undirected graph, I use union-find.

All are O of R times C for a grid, and O of n plus m for a graph. I tested the cycle check and the shortest steps on 300 random cases each, against a slow brute force."
