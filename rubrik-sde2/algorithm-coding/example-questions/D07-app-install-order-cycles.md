# D07. App install order with circular-dependency detection

> Source: SDE2 research pack, section 6, item D7: "App-dependency install order and circular-dependency detection." Marked (secondary). Inputs, tie rule and error types are my choice [GUESS]. No LeetCode number printed.
> Related lessons: [topological sort and union-find](../lessons/18-topological-sort-and-union-find.md), [graphs](../lessons/17-graphs-bfs-dfs.md), [G04 BFS and DFS on graphs](G04-bfs-dfs-grid-and-graph.md), [G01 Dijkstra](G01-dijkstra-shortest-path.md) for weighted edges, [heaps](../lessons/08-heaps-and-priority-queues.md). Same idea in a thread setting: [A01 dependency job scheduler](../../system-coding/example-questions/A01-dependency-job-scheduler.md). Related: [D06](D06-template-variable-expansion.md). Back to [index](00-index.md).

## 1. The prompt (my words)

You have apps. Each app lists the apps it needs first. Return an order to install them so every app comes **after** the apps it needs. If the apps depend on each other in a circle, report the circle.

Example: `web` needs `db` and `log`. `db` and `log` need nothing. Order: `db, log, web`.

## 2. What the interviewer tests

- Do you recognise topological sort and pick Kahn's algorithm (count of missing needs)?
- Do you report the actual cycle, not only "there is a cycle"?
- Do you handle unknown dependencies, duplicates, a self-dependency and a node that only depends on a cycle?
- Do you give a repeatable order for ties?

## 3. Clarifying questions

| Question | Default answer I assume |
|---|---|
| How is the input given? | A dict `app -> list of needed apps`. Every needed app must also be a key. |
| Needed app that is not a key? | Raise `UnknownDependency`. I do not add it silently. |
| Which order for ties? | Alphabetical, so the answer is the same each run. |
| What to return for a cycle? | Raise `CycleError` with a path like `a -> b -> c -> a`. |
| Duplicate needs in a list? | Count each once. |
| Install in parallel? | No. One order. I mention parallel levels in follow-ups. |

## 4. Assumptions

- App names are strings.
- A self-dependency (`a` needs `a`) is a cycle.

## 5. Brute force

Loop: find any app whose needs are all installed. Install it. Repeat. If none is ready but apps remain, there is a cycle.

```python
def install_order_brute(deps):
    # deps: {app: [apps it needs]}. Return an order, or None when a cycle blocks it.
    installed, order = set(), []
    remaining = set(deps)
    while remaining:
        # Scan everything every round: find an app whose needs are all installed.
        ready = sorted(a for a in remaining if all(d in installed for d in deps[a]))
        if not ready:
            return None
        pick = ready[0]
        installed.add(pick)
        order.append(pick)
        remaining.remove(pick)
    return order


if __name__ == "__main__":
    assert install_order_brute({"web": ["db", "log"], "db": [], "log": []}) == ["db", "log", "web"]
    assert install_order_brute({"a": ["b"], "b": ["a"]}) is None
    print("brute force: all asserts passed")
```

Test run of the brute force:

```text
brute force: all asserts passed
```

Time: O(n * (n + e)) because each round scans every app. Space: O(n). It says "cycle" but cannot name it.

## 6. Thought process to the better approach

1. Count, for each app, how many needs are not installed yet. Apps with count 0 are ready.
2. Keep a reverse list: for each app, who is waiting on it.
3. Take a ready app (smallest name from a min-heap). Install it. For each app waiting on it, subtract 1. If an app reaches 0, push it. This is Kahn's algorithm.
4. If we installed all apps, we are done. If some are left, they are stuck: each one waits on another stuck app. That means a cycle exists, or an app depends on one.
5. Find the real cycle: start at any stuck app and keep moving to one of its stuck needs. Because every stuck app has at least one stuck need, a name must repeat. The part from the first repeat is the cycle.
6. Why only the cycle is printed: an app like `x -> a` (x needs a, a is in a cycle) is stuck but not on the circle. The walk may start at `x`, but the printed path starts at the repeated name only.
Real-life picture: getting dressed. Socks before shoes. If shoes need socks and socks need shoes, you can never leave the house.

## 7. Optimal solution (Python 3.12)

Kahn's algorithm with a min-heap, plus a cycle finder. The test block includes three cycle shapes and 200 random acyclic graphs checked for correct order.

```python
import heapq
import random


class CycleError(Exception):
    pass


class UnknownDependency(Exception):
    pass


def install_order(deps):
    # deps: {app: [apps it needs]}. Every needed app must also be a key.
    for app, needs in deps.items():
        for d in needs:
            if d not in deps:
                raise UnknownDependency(f"{app} needs {d}, which is not listed")
    # missing[app] = how many needs are not installed yet. users[d] = apps waiting for d.
    missing = {a: len(set(n)) for a, n in deps.items()}
    users = {a: [] for a in deps}
    for a, needs in deps.items():
        for d in set(needs):
            users[d].append(a)
    # Min-heap so ties come out in alphabetical order. The answer is the same every run.
    ready = [a for a, c in missing.items() if c == 0]
    heapq.heapify(ready)
    order = []
    while ready:
        a = heapq.heappop(ready)
        order.append(a)
        # Installing a unblocks every app that was waiting for it.
        for u in users[a]:
            missing[u] -= 1
            if missing[u] == 0:
                heapq.heappush(ready, u)
    if len(order) < len(deps):
        raise CycleError(" -> ".join(_find_cycle(deps, set(order))))
    return order


def _find_cycle(deps, installed):
    # Every app left over still waits on another left-over app. Follow those waits until a name repeats.
    cur = min(a for a in deps if a not in installed)
    seen, path = {}, []
    while cur not in seen:
        seen[cur] = len(path)
        path.append(cur)
        cur = min(d for d in deps[cur] if d not in installed)
    return path[seen[cur]:] + [cur]


if __name__ == "__main__":
    assert install_order({"web": ["db", "log"], "db": [], "log": []}) == ["db", "log", "web"]
    # Edge: empty input and one app.
    assert install_order({}) == []
    assert install_order({"a": []}) == ["a"]
    # Edge: duplicate needs are counted once.
    assert install_order({"a": ["b", "b"], "b": []}) == ["b", "a"]
    # Edge: diamond.
    assert install_order({"top": ["l", "r"], "l": ["base"], "r": ["base"], "base": []}) == ["base", "l", "r", "top"]
    # Edge: self-dependency is a cycle.
    try:
        install_order({"a": ["a"]})
        raise SystemExit("expected CycleError")
    except CycleError as ex:
        assert str(ex) == "a -> a"
    # Edge: a cycle hidden behind a good app. Only the cycle is reported, not the good part.
    try:
        install_order({"ok": [], "a": ["b", "ok"], "b": ["c"], "c": ["a"]})
        raise SystemExit("expected CycleError")
    except CycleError as ex:
        assert str(ex) == "a -> b -> c -> a", str(ex)
    # Edge: an app that depends on a cycle but is not in it.
    try:
        install_order({"x": ["a"], "a": ["b"], "b": ["a"]})
        raise SystemExit("expected CycleError")
    except CycleError as ex:
        assert str(ex) in ("a -> b -> a",), str(ex)
    # Edge: unknown dependency.
    try:
        install_order({"a": ["ghost"]})
        raise SystemExit("expected UnknownDependency")
    except UnknownDependency:
        pass
    # Random check: every app comes after all its needs, on random acyclic graphs.
    random.seed(4)
    for _ in range(200):
        n = random.randint(1, 12)
        names = [f"n{i:02d}" for i in range(n)]
        random.shuffle(names)
        g = {nm: [names[j] for j in range(i) if random.random() < 0.3] for i, nm in enumerate(names)}
        order = install_order(g)
        pos = {a: i for i, a in enumerate(order)}
        assert sorted(order) == sorted(g)
        assert all(pos[d] < pos[a] for a in g for d in g[a])
    print("all asserts passed: ordering, diamond, 3 cycle shapes, unknown dependency, 200 random graphs")
    print(install_order({"web": ["db", "log"], "db": [], "log": []}))
    try:
        install_order({"ok": [], "a": ["b", "ok"], "b": ["c"], "c": ["a"]})
    except CycleError as ex:
        print("cycle:", ex)
```

## 8. Dry run on a small input

`web: [db, log]`, `db: []`, `log: []`.

```text
missing: web=2, db=0, log=0     users: db->[web], log->[web]
ready heap: [db, log]
pop db  -> order [db]      web missing 1
pop log -> order [db, log] web missing 0 -> push web
pop web -> order [db, log, web]
```

Cycle case `ok: [], a: [b, ok], b: [c], c: [a]`: `ok` installs. `a, b, c` stay stuck. Start at `a`, move to its stuck need `b`, then `c`, then `a` again. Name repeats: `a -> b -> c -> a`.

## 9. Tests with edge cases

- Empty input gives `[]`. One app with no needs.
- Duplicate needs count once.
- Diamond: `base, l, r, top`.
- Self-dependency raises `a -> a`.
- A cycle next to a good app: only the cycle is reported.
- An app that depends on a cycle but is not in it: the reported path is still only the cycle.
- Unknown dependency raises `UnknownDependency`.
- 200 random acyclic graphs: all apps appear once, and every app is after its needs.

Test run (real output of the code above):

```text
all asserts passed: ordering, diamond, 3 cycle shapes, unknown dependency, 200 random graphs
['db', 'log', 'web']
cycle: a -> b -> c -> a
```

## 10. Complexity

|  | Brute force | Optimal |
|---|---|---|
| Time | O(n * (n + e)) | O((n + e) log n) |
| Space | O(n) | O(n + e) |

n = apps, e = dependency edges. The log n is the heap for alphabetical ties. Without the tie rule, a plain queue gives O(n + e).

## 11. The 45-minute round, minute by minute

| Minutes | What I do |
|---|---|
| 0-5 | Ask about input, unknown needs, ties and the cycle output. |
| 5-9 | Brute force loop and its cost. |
| 9-17 | Explain Kahn's algorithm and the cycle walk. |
| 17-30 | Code it. |
| 30-38 | Dry run both cases. Run edge cases. |
| 38-45 | Follow-ups. |

## 12. Follow-ups with spoken answers

**Why not DFS with colours?**

DFS also works. White, grey and black colours find a cycle when we reach a grey node. It gives the cycle path directly. I chose Kahn because it gives an install order that is easy to read, and it needs no recursion.

**Install many apps at the same time?**

Take all apps with count 0 as one level. Install them together. Then the next level. If each install takes one unit of time, the number of levels is the shortest possible install time with unlimited workers.

**An app is added or removed later.**

I keep the graph and recompute. If this is frequent, I update the counts only for the changed edges. I would ask how often it happens.

**Why alphabetical order?**

Many valid orders exist. A fixed tie rule makes tests and logs the same on every run.

**Can you list every cycle?**

That is harder. The number of cycles can be exponential. I would use strongly connected components (Tarjan or Kosaraju) to list the groups that are stuck. [GUESS: I would say this and not code it.]

## 13. Common mistakes

- Counting duplicate needs twice, so an app never reaches 0.
- Saying "cycle found" without a path.
- Printing the whole stuck set as if it were the cycle.
- Missing the self-dependency case.
- Not checking for unknown names, which gives a `KeyError` deep inside.

## 14. Say it like this

> Install order with dependencies is a topological sort.
> The brute force keeps scanning for an app whose needs are done. It is O(n squared) and cannot say which apps form the circle.
> I use Kahn's algorithm. For each app I count the needs not installed yet. Apps with zero are ready. I keep a heap so ties come out alphabetically. After I install an app, I lower the count of the apps that waited on it.
> If I could not install everyone, the rest are stuck. Each stuck app waits on another stuck app. So if I follow those waits, a name has to repeat. The repeated part is the circle, and I report it.
> I also check unknown dependencies first, so I can give a clear error.
> Time is O of n plus e, times log n for the heap.
