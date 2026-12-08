# G01. Dijkstra Shortest Path (weighted graph)

> Source: Rubrik interview doc, Algo topic "Dijkstra's" (the review found no question file for it). Closest LeetCode shape: LC 743 "Network Delay Time" (number and title checked in the doocs/leetcode GitHub folder listing; I did not open the LeetCode page). Difficulty: not rated in the pack [GUESS: medium].
> Theory lives in [lesson 19](../lessons/19-shortest-paths-dijkstra-and-a-star.md). Heaps: [lesson 08](../lessons/08-heaps-and-priority-queues.md). Graph basics: [lesson 17](../lessons/17-graphs-bfs-dfs.md). Nearest question file: [D07](D07-app-install-order-cycles.md). Back to [index](00-index.md).

## 1. The prompt (my words)

A road map has `n` towns, numbered 0 to n-1. Each one-way road goes from `u` to `v` and costs `w` minutes. `w` is not negative.

Given a start town, return the fastest time to every town. Also return the actual route from the start to one target town. If a town cannot be reached, its time is infinity and its route is empty.

## 2. What the interviewer tests

- Can you say why BFS is not enough when roads have different costs?
- Do you know the heap trick: push many times, skip stale entries?
- Can you rebuild the path with a `prev` array?
- Do you know why a negative edge breaks the textbook version?
- Can you check your answer with a slow but obvious method (Bellman-Ford)?

## 3. Clarifying questions

| Question | Default answer I assume |
|---|---|
| Directed or undirected? | Directed. For undirected, add each edge both ways. |
| Can weights be 0? | Yes. |
| Can weights be negative? | No. I will explain the follow-up at the end. |
| Parallel edges and self loops? | Possible. The code handles both. |
| Size? | Up to about 10^5 edges [GUESS]. |
| Unreachable town? | Distance infinity, path empty list. |

## 4. Assumptions

- Towns are ints 0 to n-1.
- Edge list input: `(u, v, w)`.
- One start town. One call gives distances to all towns.

## 5. Brute force: Bellman-Ford

Idea: a best route has at most n-1 roads. So repeat n-1 times: try every road, and if it gives a cheaper time, keep it. Like asking every friend "do you know a faster way?" until nobody does.

```python
INF = float("inf")


def bellman_ford(n, edges, src):
    # dist[v] is the best known cost from src to v.
    dist = [INF] * n
    dist[src] = 0
    # n - 1 rounds are enough: a shortest path has at most n - 1 edges.
    for _ in range(n - 1):
        changed = False
        for u, v, w in edges:
            if dist[u] + w < dist[v]:
                dist[v] = dist[u] + w
                changed = True
        # No change in a full round means we are done early.
        if not changed:
            break
    return dist


if __name__ == "__main__":
    edges = [(0, 1, 4), (0, 2, 1), (2, 1, 2), (1, 3, 1), (2, 3, 5)]
    d = bellman_ford(4, edges, 0)
    assert d == [0, 3, 1, 4]
    assert bellman_ford(3, [(0, 1, 1)], 0)[2] == INF
    print("brute dist", d)
    print("unreachable", bellman_ford(3, [(0, 1, 1)], 0))
```

Test run:

```text
brute dist [0, 3, 1, 4]
unreachable [0, 1, inf]
```

Complexity: time O(n * m) for n towns and m roads. Space O(n). It also works with negative edges.

## 6. Thought process

| Step | Thought |
|---|---|
| 1 | Bellman-Ford checks every road again and again. Most checks are useless. |
| 2 | The closest unfinished town is already final if no road costs less than 0. Nothing later can make it cheaper. |
| 3 | So always take the closest unfinished town next. A min-heap gives it in O(log n). |
| 4 | Python `heapq` cannot lower a key. So push a new entry, and when an old entry pops, skip it. This is lazy delete. |
| 5 | Store `prev[v]` each time `dist[v]` improves. Walk back from the target to rebuild the route. |

Picture: a water pour. Water starts at the start town and flows along pipes. Longer pipes take longer. The first time water reaches a town is its shortest time. The heap tells us which town the water reaches next.

Why a stale entry is safe: when `(d, u)` pops and `d > dist[u]`, a cheaper way to `u` was already handled. Skip it.

## 7. Optimal code

```python
import heapq
import random

INF = float("inf")


def dijkstra(n, adj, src):
    # dist[v]: best known cost. prev[v]: node before v on that best path.
    dist = [INF] * n
    prev = [-1] * n
    dist[src] = 0
    # Heap holds (cost, node). We may push one node many times (lazy delete).
    heap = [(0, src)]
    while heap:
        d, u = heapq.heappop(heap)
        # A stale entry: a cheaper way to u was already found, so skip it.
        if d > dist[u]:
            continue
        for v, w in adj[u]:
            nd = d + w
            if nd < dist[v]:
                dist[v] = nd
                prev[v] = u
                heapq.heappush(heap, (nd, v))
    return dist, prev


def rebuild(prev, src, dst):
    # Walk back from dst to src using prev, then reverse.
    if src != dst and prev[dst] == -1:
        return []
    path = [dst]
    while path[-1] != src:
        path.append(prev[path[-1]])
    return path[::-1]


def build_adj(n, edges):
    adj = [[] for _ in range(n)]
    for u, v, w in edges:
        adj[u].append((v, w))
    return adj


def dijkstra_closed(n, adj, src):
    # Textbook version: a node popped once is final and never changes again.
    dist = [INF] * n
    dist[src] = 0
    done = [False] * n
    heap = [(0, src)]
    while heap:
        d, u = heapq.heappop(heap)
        if done[u]:
            continue
        done[u] = True
        for v, w in adj[u]:
            if not done[v] and d + w < dist[v]:
                dist[v] = d + w
                heapq.heappush(heap, (dist[v], v))
    return dist


def bellman_ford(n, edges, src):
    dist = [INF] * n
    dist[src] = 0
    for _ in range(n - 1):
        for u, v, w in edges:
            if dist[u] + w < dist[v]:
                dist[v] = dist[u] + w
    return dist


if __name__ == "__main__":
    edges = [(0, 1, 4), (0, 2, 1), (2, 1, 2), (1, 3, 1), (2, 3, 5)]
    dist, prev = dijkstra(4, build_adj(4, edges), 0)
    assert dist == [0, 3, 1, 4]
    assert rebuild(prev, 0, 3) == [0, 2, 1, 3]
    print("dist", dist, "path 0->3", rebuild(prev, 0, 3))
    # Edge cases: single node, unreachable node, zero-weight edge.
    d1, p1 = dijkstra(1, [[]], 0)
    assert d1 == [0] and rebuild(p1, 0, 0) == [0]
    d2, p2 = dijkstra(3, build_adj(3, [(0, 1, 0)]), 0)
    assert d2 == [0, 0, INF] and rebuild(p2, 0, 2) == []
    print("edge cases ok", d2)
    # Negative edge: Dijkstra gives a wrong answer, Bellman-Ford is right.
    neg = [(0, 1, 2), (0, 2, 3), (2, 1, -2)]
    dn = dijkstra_closed(3, build_adj(3, neg), 0)
    bf = bellman_ford(3, neg, 0)
    assert dn[1] == 2 and bf[1] == 1
    print("negative edge: closed-set dijkstra", dn[1], "bellman-ford", bf[1])
    # Random test: 300 graphs, non-negative weights, compare to Bellman-Ford.
    rng = random.Random(7)
    for _ in range(300):
        n = rng.randint(1, 9)
        edges = [(rng.randrange(n), rng.randrange(n), rng.randint(0, 9))
                 for _ in range(rng.randint(0, 25))]
        want = bellman_ford(n, edges, 0)
        got, pv = dijkstra(n, build_adj(n, edges), 0)
        assert got == want
        # The rebuilt path must cost exactly dist.
        w_of = {}
        for u, v, w in edges:
            w_of[(u, v)] = min(w, w_of.get((u, v), INF))
        for t in range(n):
            p = rebuild(pv, 0, t)
            if got[t] < INF:
                assert p[0] == 0 and p[-1] == t
                assert sum(w_of[(a, b)] for a, b in zip(p, p[1:])) == got[t]
    print("300 random graphs match Bellman-Ford")
```

## 8. Dry run

Edges: 0->1 (4), 0->2 (1), 2->1 (2), 1->3 (1), 2->3 (5). Start 0.

| Pop | Action | dist after | Heap after |
|---|---|---|---|
| (0, 0) | relax 0->1 gives 4, 0->2 gives 1 | [0, 4, 1, inf] | (1,2) (4,1) |
| (1, 2) | 2->1 gives 3 (better), 2->3 gives 6 | [0, 3, 1, 6] | (3,1) (4,1) (6,3) |
| (3, 1) | 1->3 gives 4 (better), prev[3] = 1 | [0, 3, 1, 4] | (4,1) (4,3) (6,3) |
| (4, 1) | 4 > dist[1] = 3, stale, skip | same | (4,3) (6,3) |
| (4, 3) | no outgoing roads | same | (6,3) |
| (6, 3) | 6 > 4, stale, skip | same | empty |

Route 0 to 3: follow `prev` from 3: 3, 1, 2, 0. Reverse: 0, 2, 1, 3. Cost 1 + 2 + 1 = 4.

## 9. Tests and real output

Cases in the script: the example above, a single node, an unreachable node, a zero-weight edge, the negative-edge case, and 300 random graphs (up to 9 towns, up to 25 edges, weights 0 to 9, seed 7) checked against Bellman-Ford. For each reachable town the rebuilt path must start at 0, end at the town, and cost exactly `dist`.

Test run:

```text
dist [0, 3, 1, 4] path 0->3 [0, 2, 1, 3]
edge cases ok [0, 0, inf]
negative edge: closed-set dijkstra 2 bellman-ford 1
300 random graphs match Bellman-Ford
```

The negative-edge line shows the textbook version (a town is final once popped) answering 2 where the true answer is 1.

## 10. Complexity

| | Time | Space |
|---|---|---|
| Brute force (Bellman-Ford) | O(n * m) | O(n) |
| Dijkstra with `heapq` and lazy delete | O(m log m), which is O(m log n) because m <= n^2 | O(n + m) (heap can hold up to m entries) |

## 11. How to present it in 45 minutes

| Minutes | What I do and say |
|---|---|
| 0-5 | Read the prompt. Ask the questions in section 3. Say: "I assume weights are not negative." |
| 5-10 | Say the brute force: Bellman-Ford, O(n * m). Write nothing yet, or only 5 lines. |
| 10-15 | Explain the heap idea and lazy delete. Agree with the interviewer before coding. |
| 15-30 | Write `dijkstra`, then `rebuild`. Talk while I type. |
| 30-38 | Test: the small example, a single node, an unreachable node. Dry run the heap. |
| 38-42 | Say time and space. Say what happens with a negative edge. |
| 42-45 | Answer follow-ups. Mention A* ([G02](G02-a-star-grid-pathfinding.md)). |

## 12. Follow-ups with spoken answers

**Why does Dijkstra fail with a negative edge?**
"The textbook version says a town is final when it pops. That needs every later road to add cost. A negative road can make a final town cheaper later. In my test, town 1 pops with 2, then the road through town 2 gives 1. The closed-set version keeps 2, which is wrong. I would use Bellman-Ford, O(n * m). It also finds a negative cycle: if round n still improves something, there is one."

**Does the lazy version work with negative edges?**
"My lazy version has no closed set, so it can fix a town later. In my test it printed the right answer. But it can do much more work, and with a negative cycle it never stops. I would not rely on it. I am sure about the cycle loop. I did not measure the blow-up, so I will not claim a bound."

**Is the heap needed? What about a plain array?**
"Without a heap, I scan all towns to pick the closest. That is O(n^2) in total. It is fine for a dense graph, where m is near n^2."

**What if all weights are 0 or 1?**
"Use a deque. Put 0-cost moves at the front and 1-cost moves at the back. That is O(n + m). It is called 0-1 BFS."

**Only one target?**
"Stop when the target pops. Its distance is final then."

**Many queries on the same map?**
"Run Dijkstra once per start. For many pairs, think of Floyd-Warshall on a small n, or preprocessing methods. I would name them and say I have not built them here."

## 13. Common mistakes

- Using BFS on weighted edges. It counts roads, not minutes.
- Forgetting the stale check. The code still works but does extra work.
- Marking a town done when it is pushed instead of when it is popped.
- Using `float("inf")` plus a weight in a comparison: fine in Python, but in other languages overflow is a risk.
- Forgetting `prev` is -1 for unreachable towns, so `rebuild` loops forever or crashes. My `rebuild` returns `[]` for them.
- Pushing `(node, cost)` instead of `(cost, node)`. The heap would sort by node.

## 14. Say it like this

"I have a weighted directed graph. BFS counts roads, so it is wrong here. My slow idea is Bellman-Ford. Repeat n minus 1 times and relax every road. That is O of n times m.

Better idea: the closest unfinished town is final when no road is negative. So I keep a min-heap of cost and town. I pop the smallest. If its cost is bigger than the best known cost, it is stale, so I skip it. Otherwise I relax each road and push the new cost. I also save the town before it, so I can rebuild the route.

Time is O of m log n. Space is O of n plus m.

I test with a small graph, a single node, and an unreachable town. I also tested 300 random graphs against Bellman-Ford. With a negative edge, this breaks, so I would use Bellman-Ford."
