# G02. A* Grid Pathfinding

> Source: Rubrik interview doc, Algo topic "A* algorithm" (the review found no question file for it). Closest LeetCode shape: LC 1091 "Shortest Path in Binary Matrix" (number and title checked in the doocs/leetcode GitHub folder listing; I did not open the LeetCode page). That problem uses 8 directions. Difficulty: not rated in the pack [GUESS: medium].
> Theory: [lesson 19](../lessons/19-shortest-paths-dijkstra-and-a-star.md), [lesson 17](../lessons/17-graphs-bfs-dfs.md). Related: [G01](G01-dijkstra-shortest-path.md), [G04](G04-bfs-dfs-grid-and-graph.md). Back to [index](00-index.md).

## 1. The prompt (my words)

A game map is a grid. `0` is open floor. `1` is a wall. A character moves one step up, down, left or right. Each step costs 1.

Find the fewest steps from a start cell to a goal cell, and return the path. If there is no path, return -1. Do it with A*, and explain how it compares with BFS and Dijkstra.

## 2. What the interviewer tests

- Do you know A* is Dijkstra plus a guess of the distance left?
- Can you explain admissible (never too high) and consistent?
- Do you know tie-breaking changes how many cells are visited, not the answer?
- Can you say what breaks when diagonal moves are allowed?

## 3. Clarifying questions

| Question | Default answer I assume |
|---|---|
| Moves? | 4 directions, cost 1 each. |
| Diagonals? | No. I will cover them as a follow-up. |
| Start or goal on a wall? | Return -1. |
| Start equals goal? | 0 steps. |
| Grid size? | Up to about 1,000 x 1,000 [GUESS]. |
| Need the path or only the length? | Both. |

## 4. Assumptions

- Cells are `(row, col)` tuples.
- Grid is rectangular and not empty.
- Costs are all 1, so BFS is also correct. I use it as the checker.

## 5. Brute force: BFS

Every step costs 1, so BFS finds the fewest steps. It spreads out in all directions like a ripple in a pond. It does not know where the goal is.

```python
from collections import deque

DIRS4 = [(1, 0), (-1, 0), (0, 1), (0, -1)]


def bfs_len(grid, start, goal):
    # Every move costs 1, so BFS finds the fewest moves. -1 means no path.
    rows, cols = len(grid), len(grid[0])
    if grid[start[0]][start[1]] == 1 or grid[goal[0]][goal[1]] == 1:
        return -1
    dist = {start: 0}
    q = deque([start])
    while q:
        r, c = q.popleft()
        if (r, c) == goal:
            return dist[(r, c)]
        for dr, dc in DIRS4:
            nr, nc = r + dr, c + dc
            if 0 <= nr < rows and 0 <= nc < cols and grid[nr][nc] == 0 and (nr, nc) not in dist:
                dist[(nr, nc)] = dist[(r, c)] + 1
                q.append((nr, nc))
    return -1


if __name__ == "__main__":
    grid = [
        [0, 0, 0, 0],
        [1, 1, 0, 1],
        [0, 0, 0, 0],
        [0, 1, 1, 0],
    ]
    assert bfs_len(grid, (0, 0), (3, 3)) == 6
    assert bfs_len(grid, (0, 0), (3, 0)) == 7
    assert bfs_len([[0, 1], [1, 0]], (0, 0), (1, 1)) == -1
    assert bfs_len([[0]], (0, 0), (0, 0)) == 0
    print("bfs length", bfs_len(grid, (0, 0), (3, 3)))
```

Test run:

```text
bfs length 6
```

Complexity: time O(R * C), space O(R * C) for R rows and C columns.

## 6. Thought process

| Step | Thought |
|---|---|
| 1 | BFS visits cells on all sides of the start, even the ones that point away from the goal. |
| 2 | Add a guess `h(cell)`: how many steps are left, if there were no walls. For a grid with 4 moves that is the Manhattan distance. |
| 3 | Order the heap by `f = g + h`. `g` is the cost so far. `h` is the guess left. |
| 4 | If `h` is never more than the true cost left (admissible), the first time the goal pops, the path is shortest. |
| 5 | With `h = 0` the same code is Dijkstra. So A* is Dijkstra with a compass. |

Picture: you drive from home to a city. Dijkstra looks at all roads in every direction. A* looks mostly at roads that point toward the city, because it adds the straight-line distance left.

**Admissible and consistent.**

| Word | Meaning | Why it matters |
|---|---|---|
| Admissible | `h(cell)` is never more than the true cost to the goal. | The answer is shortest. |
| Consistent | `h(a) <= cost(a, b) + h(b)` for each edge. | Once a cell pops, its `g` is final, so a closed set is safe. |

Manhattan distance on a 4-move grid with step cost 1 is consistent. Each step changes Manhattan by exactly 1, so the rule holds. (I checked this by hand. The script checks only the final lengths.)

**Tie-breaking.** Many cells have the same `f`. I put the smaller `h` first (closer to the goal). The answer stays the same. Fewer cells get visited on open maps.

## 7. Optimal code

```python
import heapq
import random
from collections import deque

DIRS4 = [(1, 0), (-1, 0), (0, 1), (0, -1)]
DIRS8 = DIRS4 + [(1, 1), (1, -1), (-1, 1), (-1, -1)]


def manhattan(a, b):
    return abs(a[0] - b[0]) + abs(a[1] - b[1])


def chebyshev(a, b):
    return max(abs(a[0] - b[0]), abs(a[1] - b[1]))


def search(grid, start, goal, h, dirs=DIRS4):
    """Best-first search on f = g + h. h = 0 gives Dijkstra.
    Returns (length, path, expanded). length is -1 if no path."""
    rows, cols = len(grid), len(grid[0])
    if grid[start[0]][start[1]] == 1 or grid[goal[0]][goal[1]] == 1:
        return -1, [], 0
    g = {start: 0}
    prev = {}
    # Heap items: (f, h, node). Ties on f go to the smaller h (closer to goal).
    heap = [(h(start, goal), h(start, goal), start)]
    closed = set()
    expanded = 0
    while heap:
        _, _, cur = heapq.heappop(heap)
        if cur in closed:
            continue
        closed.add(cur)
        expanded += 1
        if cur == goal:
            path = [cur]
            while path[-1] != start:
                path.append(prev[path[-1]])
            return g[cur], path[::-1], expanded
        for dr, dc in dirs:
            nxt = (cur[0] + dr, cur[1] + dc)
            if not (0 <= nxt[0] < rows and 0 <= nxt[1] < cols) or grid[nxt[0]][nxt[1]]:
                continue
            ng = g[cur] + 1
            if ng < g.get(nxt, float("inf")):
                g[nxt] = ng
                prev[nxt] = cur
                hv = h(nxt, goal)
                heapq.heappush(heap, (ng + hv, hv, nxt))
    return -1, [], expanded


def astar(grid, start, goal):
    return search(grid, start, goal, manhattan)


def dijkstra_grid(grid, start, goal):
    return search(grid, start, goal, lambda a, b: 0)


def bfs_len(grid, start, goal, dirs=DIRS4):
    rows, cols = len(grid), len(grid[0])
    if grid[start[0]][start[1]] == 1 or grid[goal[0]][goal[1]] == 1:
        return -1
    dist = {start: 0}
    q = deque([start])
    while q:
        r, c = q.popleft()
        if (r, c) == goal:
            return dist[(r, c)]
        for dr, dc in dirs:
            nr, nc = r + dr, c + dc
            if 0 <= nr < rows and 0 <= nc < cols and grid[nr][nc] == 0 and (nr, nc) not in dist:
                dist[(nr, nc)] = dist[(r, c)] + 1
                q.append((nr, nc))
    return -1


def random_grid(rng, n, p):
    g = [[1 if rng.random() < p else 0 for _ in range(n)] for _ in range(n)]
    g[0][0] = 0
    g[n - 1][n - 1] = 0
    return g


if __name__ == "__main__":
    grid = [
        [0, 0, 0, 0],
        [1, 1, 0, 1],
        [0, 0, 0, 0],
        [0, 1, 1, 0],
    ]
    ln, path, ex = astar(grid, (0, 0), (3, 3))
    assert ln == 6 and path[0] == (0, 0) and path[-1] == (3, 3)
    assert len(path) == ln + 1
    print("A* length", ln, "path", path)
    # Edge cases: start == goal, blocked goal, no path.
    assert astar([[0]], (0, 0), (0, 0))[0] == 0
    assert astar([[0, 1]], (0, 0), (0, 1))[0] == -1
    assert astar([[0, 1], [1, 0]], (0, 0), (1, 1))[0] == -1
    print("edge cases ok")
    # Random test: A* length equals BFS length on 500 grids.
    rng = random.Random(11)
    for _ in range(500):
        n = rng.randint(2, 9)
        g = random_grid(rng, n, rng.choice([0.1, 0.25, 0.4]))
        goal = (n - 1, n - 1)
        want = bfs_len(g, (0, 0), goal)
        assert astar(g, (0, 0), goal)[0] == want
        assert dijkstra_grid(g, (0, 0), goal)[0] == want
    print("500 random grids: A* == Dijkstra == BFS length")
    # Work compared on an open 30 x 30 grid with a wall that has a gap.
    big = [[0] * 30 for _ in range(30)]
    for r in range(25):
        big[r][15] = 1
    s, t = (0, 0), (0, 29)
    _, _, ex_a = astar(big, s, t)
    _, _, ex_d = dijkstra_grid(big, s, t)
    print("expanded nodes: A*", ex_a, "Dijkstra", ex_d)
    assert ex_a <= ex_d
    # Diagonal moves: Manhattan overestimates (a diagonal step costs 1 but
    # Manhattan says 2), so the path can be too long. Chebyshev is safe.
    bad = 0
    for _ in range(500):
        n = rng.randint(3, 9)
        g = random_grid(rng, n, 0.2)
        goal = (n - 1, n - 1)
        want = bfs_len(g, (0, 0), goal, DIRS8)
        assert search(g, (0, 0), goal, chebyshev, DIRS8)[0] == want
        if search(g, (0, 0), goal, manhattan, DIRS8)[0] != want:
            bad += 1
    print("8-way grids where Manhattan gave a wrong length:", bad, "of 500; Chebyshev: 0")
    assert bad > 0
```

## 8. Dry run

Grid (S = start at (0,0), G = goal at (3,3), # = wall):

```text
S . . .
# # . #
. . . .
. # # G
```

| Pop (cell) | g | h | f | Note |
|---|---|---|---|---|
| (0,0) | 0 | 6 | 6 | push (0,1) f=6 |
| (0,1) | 1 | 5 | 6 | push (0,2) f=6 |
| (0,2) | 2 | 4 | 6 | push (0,3) f=6 and (1,2) f=6 |
| (0,3) | 3 | 3 | 6 | dead end (wall below). Tie with (1,2): same f and h, so the smaller cell pops first |
| (1,2) | 3 | 3 | 6 | push (2,2) f=6 |
| (2,2) | 4 | 2 | 6 | push (2,1) f=8, (2,3) f=6 |
| (2,3) | 5 | 1 | 6 | push (3,3) f=6 |
| (3,3) | 6 | 0 | 6 | goal, path length 6 |

`f` stays 6 until the goal, so the guess was exact. One dead end, (0,3), was visited because of the tie. A cell with f above 6, like (2,1) with f=8, is never popped.

## 9. Tests and real output

In the script: the example above, start equals goal, a wall on the goal, no path, 500 random grids (size 2 to 9, wall chance 10%, 25% or 40%, seed 11) where A*, Dijkstra and BFS lengths must be equal, a count of visited cells on a 30 x 30 grid, and 500 random 8-direction grids.

Test run:

```text
A* length 6 path [(0, 0), (0, 1), (0, 2), (1, 2), (2, 2), (2, 3), (3, 3)]
edge cases ok
500 random grids: A* == Dijkstra == BFS length
expanded nodes: A* 416 Dijkstra 875
8-way grids where Manhattan gave a wrong length: 56 of 500; Chebyshev: 0
```

The visited-cell count (A* 416, Dijkstra 875) is for one fixed 30 x 30 map with a wall that has a gap. It is one example, not a rule.

## 10. Complexity

| | Time | Space |
|---|---|---|
| BFS | O(R * C) | O(R * C) |
| Dijkstra (h = 0) | O(R * C * log(R * C)) | O(R * C) |
| A* | Same worst case as Dijkstra. Often much less in practice. | O(R * C) |

In the worst case (for example, a wall that forces a long detour), A* visits as many cells as Dijkstra. Say that out loud. BFS is O(R * C) because the cost is always 1 and no heap is needed.

## 11. How to present it in 45 minutes

| Minutes | What I do and say |
|---|---|
| 0-5 | Ask the questions in section 3. Confirm 4 moves, cost 1. |
| 5-10 | Say BFS is correct and simple. Ask: "Do you want A*, or is BFS enough?" |
| 10-15 | Explain `f = g + h`. Say admissible and consistent in one sentence each. |
| 15-30 | Write `search` with a closed set. Pass `h` as a function so Dijkstra is the same code. |
| 30-38 | Test the example, start equals goal, no path. Say the random test idea. |
| 38-42 | Say complexity. Say worst case equals Dijkstra. |
| 42-45 | Follow-ups: diagonals, weights, tie-breaking. |

## 12. Follow-ups with spoken answers

**What if diagonal moves are allowed, cost 1?**
"Manhattan is then too high. A diagonal step costs 1 but Manhattan counts 2. Too high means not admissible, so the path can be too long. In my test, Manhattan gave a wrong length on 56 of 500 random grids. I use Chebyshev distance, max of row gap and column gap. It gave the right length on all 500."

**What if a diagonal step costs 1.4 (about the square root of 2)?**
"Then use octile distance: the larger gap plus 0.4 times the smaller gap. I derived this from the cost model and did not run it here, so I would test it first [GUESS that I would test]."

**What if the heuristic is too high on purpose?**
"The search is faster, but the path may not be shortest. Some games accept that."

**Why a closed set?**
"If `h` is consistent, a cell is final when it pops. Skipping later pops saves time. If `h` is only admissible, I would allow a cell to re-open when a cheaper `g` appears."

**Does tie-breaking change the length?**
"No. It changes which cells I visit and which equal-length path I return."

**Terrain with different costs?**
"Use `ng = g + cost(cell)`. The heuristic must stay at or below the cheapest possible cost per step times the steps left."

## 13. Common mistakes

- A heuristic that is too high (Manhattan with diagonals).
- Checking the goal when a cell is pushed, not when it pops. That can return a longer path.
- Forgetting walls on the start or goal cell.
- Using a visited set at push time with A*. It can lock in a worse `g`.
- Putting the path rebuild before the goal check.
- Saying "A* is always faster". Its worst case is the same as Dijkstra.

## 14. Say it like this

"Every step costs 1, so BFS already gives the fewest steps. It looks in every direction. A* adds a guess of the steps left. I order the heap by g plus h, where g is steps so far and h is the Manhattan distance to the goal.

Manhattan never says more than the true cost, so it is admissible. On a 4-move grid it is also consistent, so a cell is final when it pops, and I use a closed set. With h equal to zero, this is Dijkstra.

For ties on f, I take the smaller h first.

Time is the same as Dijkstra in the worst case, and often much less. Space is O of R times C.

I tested 500 random grids: A*, Dijkstra and BFS gave the same length. With diagonals, Manhattan broke on 56 of 500, so I use Chebyshev."
