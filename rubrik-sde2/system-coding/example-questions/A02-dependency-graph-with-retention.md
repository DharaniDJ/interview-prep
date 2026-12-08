# A02: Dependency graph with per-backup retention

Family: schedulers and graphs (storage flavour). Source: pack System Coding bank, row A2. Difficulty in the pack: **Hard, 2026 variant**. Tier: **1** (item 1: "including the 2026 dependency-graph variant with retention and expiry"). The pack also lists it as the "System Coding (dependency graph)" round of a 2026 G6 loop that was rejected.

Back to the [questions index](00-index.md). Related: [A01 dependency job scheduler](A01-dependency-job-scheduler.md), [storage snapshots, backups and retention](../lessons/3-persistence/15-storage-snapshots-backups-retention.md), [A17 snapshot map](A17-snapshot-map.md), [locks](../lessons/2-concurrency/03-locks.md).

## 1. The prompt

> Dependency graph with retention: `add_dependency`, `find_recovery_chain`, `expire_backups`; single-threaded first, then thread-safe.
> (Pack, row A2. That is all the pack says.)

The pack gives only the three method names and the words "retention and expiry". It does **not** give the exact rules. A public 2026 G6 report (a LeetCode discussion post; its page returns HTTP 403 for me, so I could not open it; the wording comes from the RV-4a review's search snippet) says: "Design a backup system with dependency graph (each backup has end time + retention)". So each backup carries **its own end time and its own retention**, and it is due to expire at `end_time + retention`. I use that as the main model. [GUESS] that this is the exact meaning in your round. The simple variant (one global retention for all backups) is the same code with the same retention on every backup. Everything else below (edge direction, what "needed" means) is my reading, marked [GUESS]. Ask the interviewer to confirm each rule in section 3.

## 2. What the interviewer tests

| They look at | What a good answer shows |
|---|---|
| Modeling | Backups as nodes, "needs" as edges. A graph, not a list |
| Graph algorithms | Cycle check, DFS, topological (restore) order |
| Retention rule | An old backup cannot be deleted if a kept backup needs it |
| Invariants | After any call, no edge points to a missing backup, and no cycle |
| Order of work | Single-threaded first, then thread-safe |
| Thread safety | Check-then-act in `add_dependency`; `expire` racing with `find_recovery_chain` |
| Storage thinking | Incremental backups, recovery chains, why you cannot delete a base |

## 3. Clarifying questions (with defaults)

| Question | Default |
|---|---|
| What is a node? | A backup with an id, an end time, its own retention, and a kind (full, differential, incremental) |
| What does `add_dependency(a, b)` mean: a needs b, or b needs a? | `a` needs `b` to be restored (an incremental needs its base) [GUESS] |
| Can a backup need many others (a DAG), or only one (a chain)? | Many (DAG). A chain is a special case |
| What does `find_recovery_chain(x)` return? | All backups needed to restore `x`, including `x`, in restore order: bases first, `x` last |
| What if `x` does not exist or already expired? | `KeyError` |
| What does `expire_backups(now)` do? | Removes every backup that is due (`now >= end_time + retention`), **except** those still needed by a backup we keep |
| Is a backup due AT `end_time + retention` or only after it? | Due at that time (`>=`). Ask: `>` is a one-character change |
| A due backup that a young backup still needs: is it deleted or pinned? | Pinned, kept until nothing young needs it. Ask this one first: it changes the answer |
| Can a backup be locked (legal hold, "do not delete until T")? | Yes: `lock_backup(bid, until)`. A locked backup is kept like a young one, **and so is everything it needs**. This is the bug class in the next section |
| Does expiring return something? | The sorted list of expired ids |
| Do I need `add_backup`? | The prompt lists three methods, so I add `add_backup(id, end_time, retention, kind)` as a helper and say so |
| Cycle on `add_dependency`? | Refuse with `ValueError` |
| Unknown ids? | `KeyError` |
| Time source | `now` is passed in (testable). In a service I would pass `time.time()` because backups have calendar times, not `monotonic` |
| Thread-safe: what is the contract if `expire` runs during a restore? | Say it: the chain you got is a snapshot. A lease/pin is a follow-up |

## 4. Assumptions

1. Edge direction: `add_dependency(bid, depends_on)` means "`bid` needs `depends_on`".
2. A backup is a **root** if it is young (`now < end_time + retention`) or locked (`now < locked_until`). A backup is kept if it is a root **or** a kept backup needs it (transitively). Retention, locks and chains must agree: never expire a backup that a kept or locked backup still needs. [GUESS: the natural reading of "retention" with dependencies. One secondary web page (a backup-retention article, not a candidate report) says recovery points stay while others still need them. Confirm.]
3. Expired backups are deleted from the graph, with their edges.
4. One process, many threads.
5. Allowed: `threading.Lock`, plain dict/set. **Ask which classes are allowed.**

## 5. The API

```text
add_backup(bid, end_time, retention, kind)   # helper (not in the prompt)
add_dependency(bid, depends_on)          # ValueError on cycle/self; KeyError on unknown id
lock_backup(bid, until)                  # legal hold; a lock only grows
find_recovery_chain(bid) -> [ids]        # bases first, bid last; KeyError if missing
expire_backups(now) -> [ids]             # returns sorted expired ids
restore_plan(bid) -> [(id, kind)]        # chain with kinds; ValueError if a base is not a full backup
orphans() -> [ids]                       # non-full backups with no full backup below them
cheapest(candidates) -> id               # the candidate with the shortest chain
```

## 6. Single-threaded versions

### 6.1 Brute force: a flat list of edges

Like a box of index cards "B needs A". To find who a backup needs, read every card.

```python
# Brute force: keep a flat list of (backup, depends_on) pairs and rescan it every time.
class BackupsBrute:
    def __init__(self):
        self.created = {}
        self.edges = []

    def add_backup(self, bid, end_time, retention):
        # Brute force ignores retention. It only shows the chain walk.
        self.created[bid] = end_time

    def add_dependency(self, bid, depends_on):
        self.edges.append((bid, depends_on))

    def find_recovery_chain(self, bid):
        chain, todo = [], [bid]
        while todo:
            cur = todo.pop()
            if cur not in chain:
                chain.append(cur)
                # O(E) scan to find parents of cur.
                todo.extend(p for (b, p) in self.edges if b == cur)
        # Put base backups first (sort by end time: a base is older than what depends on it).
        return sorted(chain, key=lambda b: self.created[b])


if __name__ == "__main__":
    g = BackupsBrute()
    for i, b in enumerate(["full", "inc1", "inc2"]):
        g.add_backup(b, i, 100)
    g.add_dependency("inc1", "full")
    g.add_dependency("inc2", "inc1")
    assert g.find_recovery_chain("inc2") == ["full", "inc1", "inc2"]
    print("brute force OK")
```

Test run:

```text
$ python3 a02_brute.py
brute force OK
```
Result: PASS

Cost: `find_recovery_chain` is O(V x E) because each step scans all edges. No cycle check, no expiry, no retention (it ignores that argument). Sorting by end time to get the restore order only works if a base is always older; that is an extra assumption.

### 6.2 Better: adjacency sets, DFS, mark-and-keep

Picture a family tree. To restore a grandchild you need the parent and grandparent. To clean up the tree, first mark everyone young, then mark everyone those young people need. Delete the rest.

```mermaid
flowchart LR
  inc2 --> inc1 --> full1
  inc3 --> full2
```

Every backup here has retention 30. At `now=70`: due times are 30, 40, 50, 80, 90. Young: `full2` (due 80) and `inc3` (due 90). Keep = `{inc3, full2}`. `full1`, `inc1`, `inc2` are due and nobody young needs them, so they expire.

The simple variant: give every backup the same retention. The code does not change.

| Method | How | Cost |
|---|---|---|
| `add_dependency` | Refuse if `depends_on` can already reach `bid` (DFS). Else add both directions | O(V + E) for the check |
| `find_recovery_chain` | Iterative DFS, post-order: a node is emitted after everything it needs | O(V + E) |
| `expire_backups` | One DFS from all young backups with one shared `keep` set, delete the rest | O(V + E) |

Note on `expire` cost: my first version called `find_recovery_chain` for every young backup, which repeats work. The RV-4a review measured 3.05 s for a 3,000-backup chain with all backups young (O(Y x (V + E))). The shared-`keep` DFS fixes that: the same chain now takes about a millisecond (the script asserts under 1 s).

```python
# Better, single-threaded: per-backup end_time + retention, adjacency sets, DFS chain, mark-and-keep expiry.
KINDS = ("full", "differential", "incremental")


class BackupGraph:
    def __init__(self):
        # id -> end time of the backup (when it finished).
        self._end = {}
        # id -> how long to keep it, counted from its end time.
        self._retention = {}
        # id -> time until which the backup is locked (legal hold). 0 means not locked.
        self._locked_until = {}
        # id -> "full" | "differential" | "incremental".
        self._kind = {}
        # id -> set of ids it needs to restore.
        self._needs = {}
        # id -> set of ids that need it.
        self._needed_by = {}

    def add_backup(self, bid, end_time, retention, kind="full"):
        if bid in self._end:
            raise ValueError(f"duplicate backup {bid!r}")
        if retention < 0 or kind not in KINDS:
            raise ValueError("bad retention or kind")
        self._end[bid] = end_time
        self._retention[bid] = retention
        self._kind[bid] = kind
        self._locked_until[bid] = 0
        self._needs[bid] = set()
        self._needed_by[bid] = set()

    def add_dependency(self, bid, depends_on):
        # bid needs depends_on to be restored.
        if bid not in self._end or depends_on not in self._end:
            raise KeyError("unknown backup")
        if bid == depends_on or self._reaches(depends_on, bid):
            # depends_on already (transitively) needs bid: this edge makes a cycle.
            raise ValueError("dependency cycle")
        self._needs[bid].add(depends_on)
        self._needed_by[depends_on].add(bid)

    def lock_backup(self, bid, until):
        # Lock a backup until time `until`. A lock only grows: a shorter lock does not undo a longer one.
        if bid not in self._end:
            raise KeyError(bid)
        self._locked_until[bid] = max(self._locked_until[bid], until)

    def _reaches(self, start, target):
        # Iterative DFS: can we go from start to target following "needs" edges?
        seen, stack = set(), [start]
        while stack:
            cur = stack.pop()
            if cur == target:
                return True
            if cur in seen:
                continue
            seen.add(cur)
            stack.extend(self._needs[cur])
        return False

    def _order(self, ids):
        # Stable order: oldest end time first, id as the tie-break.
        return sorted(ids, key=lambda b: (self._end[b], b))

    def find_recovery_chain(self, bid):
        # Returns ids in restore order: bases first, bid last.
        if bid not in self._end:
            raise KeyError(bid)
        order, seen = [], set()
        # Iterative post-order DFS: a node is emitted after all it needs.
        stack = [(bid, iter(self._order(self._needs[bid])))]
        seen.add(bid)
        while stack:
            node, it = stack[-1]
            for nxt in it:
                if nxt not in seen:
                    seen.add(nxt)
                    stack.append((nxt, iter(self._order(self._needs[nxt]))))
                    break
            else:
                order.append(node)
                stack.pop()
        return order

    def due_at(self, bid):
        # A backup is due for expiry at end_time + retention. At exactly that time it is due (>=).
        return self._end[bid] + self._retention[bid]

    def _is_root(self, b, now):
        # A root is kept for its own reason: not due yet, or locked. Everything a root needs is kept too.
        return now < self.due_at(b) or now < self._locked_until[b]

    def expire_backups(self, now):
        # Keep every root (young or locked) and everything a root needs. A backup is only
        # deleted if it is due, not locked, AND no kept backup needs it.
        # One DFS from all roots with one shared "keep" set: O(V + E) in total.
        keep = set()
        stack = [b for b in self._end if self._is_root(b, now)]
        while stack:
            b = stack.pop()
            if b in keep:
                continue
            keep.add(b)
            stack.extend(self._needs[b])
        expired = [b for b in self._end if b not in keep]
        for b in expired:
            # A kept backup may still list b in needed_by; remove that back-edge.
            for p in self._needs[b]:
                if p in keep:
                    self._needed_by[p].discard(b)
        for b in expired:
            for d in (self._end, self._retention, self._kind, self._locked_until, self._needs, self._needed_by):
                del d[b]
        return sorted(expired)

    def restore_plan(self, bid):
        # The chain with kinds. A plan is only valid if every base (no needs) is a full backup.
        chain = self.find_recovery_chain(bid)
        for b in chain:
            if not self._needs[b] and self._kind[b] != "full":
                raise ValueError(f"{b!r} has no full backup below it")
        return [(b, self._kind[b]) for b in chain]

    def orphans(self):
        # Non-full backups whose chain ends in a base that is not full. O(V x (V + E)): fine for a report.
        bad = []
        for b in self._end:
            if any(not self._needs[x] and self._kind[x] != "full" for x in self.find_recovery_chain(b)):
                bad.append(b)
        return sorted(bad)

    def cheapest(self, candidates):
        # Among backups that restore the same point in time, pick the one with the shortest chain.
        # Ties go to the newest end time, then the id.
        return min(candidates, key=lambda b: (len(self.find_recovery_chain(b)), -self._end[b], b))


if __name__ == "__main__":
    g = BackupGraph()
    for bid, t in [("full1", 0), ("inc1", 10), ("inc2", 20), ("full2", 50), ("inc3", 60)]:
        # Every backup is kept 30 time units after it ended.
        g.add_backup(bid, t, 30)
    g.add_dependency("inc1", "full1")
    g.add_dependency("inc2", "inc1")
    g.add_dependency("inc3", "full2")
    assert g.find_recovery_chain("inc2") == ["full1", "inc1", "inc2"]
    assert g.find_recovery_chain("full1") == ["full1"]
    # Cycle and unknown ids are refused.
    for args, exc in [(("full1", "inc2"), ValueError), (("full1", "full1"), ValueError), (("full1", "nope"), KeyError)]:
        try:
            g.add_dependency(*args)
            raise SystemExit("expected error")
        except exc:
            pass
    # now=70: due times are 30, 40, 50, 80, 90. Young: full2 (80) and inc3 (90). Others are due and unneeded.
    assert g.expire_backups(70) == ["full1", "inc1", "inc2"]
    assert g.find_recovery_chain("inc3") == ["full2", "inc3"]
    # Boundary: at exactly end + retention the backup is due.
    b = BackupGraph()
    b.add_backup("x", 0, 10)
    assert b.expire_backups(9.999) == []
    assert b.expire_backups(10) == ["x"]
    # A young backup keeps its old base alive.
    h = BackupGraph()
    h.add_backup("base", 0, 10)
    h.add_backup("young", 95, 10, "incremental")
    h.add_dependency("young", "base")
    assert h.expire_backups(100) == []
    assert h.find_recovery_chain("young") == ["base", "young"]
    # Diamond: d needs b and c, both need a. Chain lists a once, before b and c.
    d = BackupGraph()
    for i, name in enumerate("abcd"):
        d.add_backup(name, i, 100)
    d.add_dependency("b", "a"); d.add_dependency("c", "a")
    d.add_dependency("d", "b"); d.add_dependency("d", "c")
    assert d.find_recovery_chain("d") == ["a", "b", "c", "d"]
    print("core ok")

    # Extra 1: expiry in the MIDDLE of an incremental chain. F, I1..I5, each incremental kept 7 days.
    c = BackupGraph()
    c.add_backup("F", 0, 30)
    prev = "F"
    for i in range(1, 6):
        c.add_backup(f"I{i}", i, 7, "incremental")
        c.add_dependency(f"I{i}", prev)
        prev = f"I{i}"
    # Day 9: I1 (due 8) and I2 (due 9) are due, I3 (10), I4 (11), I5 (12) are young. I3 needs I2, I1, F.
    assert c.expire_backups(9) == []
    # Day 11: I1..I3 are due, but I4 and I5 are young and need them. Still nothing can go.
    assert c.expire_backups(11) == []
    assert [x for x, _ in c.restore_plan("I5")] == ["F", "I1", "I2", "I3", "I4", "I5"]
    # Day 13: all are due except F (due 30). Incrementals go, F stays (young by its own retention).
    assert c.expire_backups(13) == ["I1", "I2", "I3", "I4", "I5"]
    assert c.find_recovery_chain("F") == ["F"]
    print("extra 1 ok: due backups in the middle of a chain are pinned by young ones")

    # Extra 2: tiered retention. A SHORT full is pinned by a LONG incremental.
    t = BackupGraph()
    t.add_backup("F", 0, 5)
    t.add_backup("I1", 1, 30, "incremental")
    t.add_dependency("I1", "F")
    assert t.expire_backups(20) == []
    assert t.expire_backups(31) == ["F", "I1"]
    print("extra 2 ok: tiered retention, base pinned")

    # Extra 3: differential vs incremental. Same day, the differential needs only the full.
    r = BackupGraph()
    r.add_backup("F", 0, 100)
    prev = "F"
    for i in range(1, 6):
        r.add_backup(f"I{i}", i, 100, "incremental")
        r.add_dependency(f"I{i}", prev)
        prev = f"I{i}"
    r.add_backup("D5", 5, 100, "differential")
    r.add_dependency("D5", "F")
    assert [x for x, _ in r.restore_plan("D5")] == ["F", "D5"]
    assert len(r.restore_plan("I5")) == 6
    assert r.cheapest(["I5", "D5"]) == "D5"
    print("extra 3 ok: the differential has the shorter restore plan")

    # Extra 4: gap detection. An incremental whose base is missing has no full below it.
    o = BackupGraph()
    o.add_backup("I1", 1, 10, "incremental")
    o.add_backup("I2", 2, 10, "incremental")
    o.add_dependency("I2", "I1")
    o.add_backup("F", 3, 10)
    assert o.orphans() == ["I1", "I2"]
    try:
        o.restore_plan("I2")
        raise SystemExit("expected ValueError")
    except ValueError:
        pass
    assert o.restore_plan("F") == [("F", "full")]
    print("extra 4 ok: orphans found, no restore plan for them")

    # Locks: the bug class from the persistence lesson. A LOCKED incremental must keep its parent.
    k = BackupGraph()
    k.add_backup("f", 1, 4)
    k.add_backup("i", 2, 4, "incremental")
    k.add_dependency("i", "f")
    k.lock_backup("i", 100)
    # now=60: both are due, but i is locked, so i stays and f (which i needs) stays too.
    assert k.expire_backups(60) == []
    assert k.restore_plan("i") == [("f", "full"), ("i", "incremental")]
    # A shorter lock does not shorten a longer one.
    k.lock_backup("i", 10)
    assert k.expire_backups(99) == []
    # Lock ends at 100: now both go.
    assert k.expire_backups(100) == ["f", "i"]
    print("locks ok: a locked backup keeps its parents")

    # Randomized check. Random DAGs, retention, kinds and locks. After expire:
    #   1. every survivor restores (chain exists, all parents present, every base is a full backup),
    #   2. only due AND unlocked backups were removed,
    #   3. the survivors are exactly the model's answer (a slow fixpoint, written independently).
    import random

    def model_keep(g_end, g_ret, g_lock, needs, now):
        keep = {b for b in g_end if now < g_end[b] + g_ret[b] or now < g_lock[b]}
        changed = True
        while changed:
            changed = False
            for b in list(keep):
                for p in needs[b]:
                    if p not in keep:
                        keep.add(p)
                        changed = True
        return keep

    def build(rng, cls):
        g = cls()
        n = rng.randint(1, 12)
        ends, rets, locks, needs = {}, {}, {}, {}
        for i in range(n):
            # The first backup is always full. Later ones are random kinds.
            kind = "full" if i == 0 or rng.random() < 0.2 else rng.choice(["differential", "incremental"])
            ends[i], rets[i] = i * 3, rng.randint(0, 20)
            g.add_backup(i, ends[i], rets[i], kind)
            locks[i] = 0
            needs[i] = set()
            # A non-full backup needs 1 or 2 EARLIER backups (so there is never a cycle).
            if kind != "full":
                for p in rng.sample(range(i), min(i, rng.randint(1, 2))):
                    g.add_dependency(i, p)
                    needs[i].add(p)
            if rng.random() < 0.3:
                locks[i] = rng.randint(0, 60)
                g.lock_backup(i, locks[i])
        return g, ends, rets, locks, needs

    def check_all_restorable(g, kinds_ok=True):
        for b in list(g._end):
            chain = g.find_recovery_chain(b)
            assert chain[-1] == b and len(set(chain)) == len(chain)
            for x in chain:
                assert x in g._end
            for x in chain:
                for p in g._needs[x]:
                    assert p in g._end
                    assert chain.index(p) < chain.index(x)

    for seed in range(2000):
        rng = random.Random(seed)
        g, ends, rets, locks, needs = build(rng, BackupGraph)
        now = rng.randint(0, 70)
        want = model_keep(ends, rets, locks, needs, now)
        expired = g.expire_backups(now)
        assert set(expired) == set(ends) - want, (seed, expired, want)
        for b in expired:
            assert now >= ends[b] + rets[b] and now >= locks[b], (seed, b)
        check_all_restorable(g)
    print("random check ok: 2000 trials, every survivor restores, locks and chains respected")

    # The same check must FAIL on the buggy version from the lesson: a locked backup is skipped for
    # deletion but is not a root, so its parents are deleted.
    class BuggyGraph(BackupGraph):
        def expire_backups(self, now):
            keep = set()
            stack = [b for b in self._end if now < self.due_at(b)]
            while stack:
                b = stack.pop()
                if b in keep:
                    continue
                keep.add(b)
                stack.extend(self._needs[b])
            expired = [b for b in self._end if b not in keep and now >= self._locked_until[b]]
            for b in expired:
                for p in self._needs[b]:
                    self._needed_by[p].discard(b)
            for b in expired:
                for d in (self._end, self._retention, self._kind, self._locked_until, self._needs, self._needed_by):
                    del d[b]
            return sorted(expired)

    broken = 0
    for seed in range(2000):
        rng = random.Random(seed)
        g, ends, rets, locks, needs = build(rng, BuggyGraph)
        g.expire_backups(rng.randint(0, 70))
        try:
            check_all_restorable(g)
        except (AssertionError, KeyError):
            broken += 1
    assert broken > 0
    print(f"the check catches the lesson's bug: {broken} of 2000 trials leave an unrestorable backup")

    # Scale: a chain of 3,000 young backups must expire fast (one DFS, not one per backup).
    import time
    big = BackupGraph()
    big.add_backup("b0", 0, 10**9)
    for i in range(1, 3000):
        big.add_backup(f"b{i}", i, 10**9, "incremental")
        big.add_dependency(f"b{i}", f"b{i - 1}")
    t0 = time.monotonic()
    assert big.expire_backups(5000) == []
    took = time.monotonic() - t0
    assert took < 1.0, took
    print(f"scale ok: 3000-backup chain expired in {took:.3f} s")
    print("single-threaded backups OK")
```

Test run:

```text
$ python3 a02_single.py
core ok
extra 1 ok: due backups in the middle of a chain are pinned by young ones
extra 2 ok: tiered retention, base pinned
extra 3 ok: the differential has the shorter restore plan
extra 4 ok: orphans found, no restore plan for them
locks ok: a locked backup keeps its parents
random check ok: 2000 trials, every survivor restores, locks and chains respected
the check catches the lesson's bug: 216 of 2000 trials leave an unrestorable backup
scale ok: 3000-backup chain expired in 0.001 s
single-threaded backups OK
```
Result: PASS

## 7. Thought process: make it thread-safe

1. Shared state: dicts (`_end`, `_retention`, `_kind`, `_needs`, `_needed_by`). The public methods change or read them.
2. Find the multi-step operations (check-then-act):
   - `add_dependency`: check "would this make a cycle?", then insert. Two threads can both pass the check and then together create a cycle (A needs B, and B needs A). Stress test 1 below checks for this. I did not run a lock-free version to see it fail, so I cannot say how often it happens.
   - `expire_backups`: compute the keep set, then delete. If `add_dependency(young, old)` slips in between, we may delete a backup that is now needed.
   - `find_recovery_chain`: walks many nodes. If `expire` deletes one midway, the chain is wrong or raises.
3. The GIL does not make these multi-step operations atomic. Each dict operation is safe by itself, but the groups are not.
4. Simplest correct answer: **one lock around every public method**. All of these operations are short, in-memory and CPU-only, so waiting is short.
5. Trap: `restore_plan` needs the chain, and `find_recovery_chain` is public and takes the lock. If `restore_plan` called it, the same thread would take the same non-re-entrant `Lock` twice: a self-deadlock. Fix: each public method takes the lock once and calls private helpers (`_chain`, `_reaches`) that assume the lock is held. (An `RLock` also works, but then you hide the structure; I prefer the split.)
6. Why not a reader-writer lock? Chain reads could run together, but in CPython the GIL stops two threads from running Python code at once, so readers would not run faster, and the code is harder. I would say this, then mention it as a follow-up (see [A04](A04-reader-writer-lock.md)).
7. A reader gets a snapshot (a list, a copy), never a reference to internal sets. The chain is built inside the lock and returned as a new list.

## 8. Thread-safe code

```python
# Thread-safe: same graph, one Lock around every public method.
import random
import threading
import time

KINDS = ("full", "differential", "incremental")


class BackupGraph:
    # One Lock guards _end, _retention, _kind, _needs and _needed_by. Public methods take it once.
    # Private _x methods assume the lock is held, so we never lock twice (a Lock is not re-entrant).
    def __init__(self):
        self._lock = threading.Lock()
        self._end = {}
        self._retention = {}
        self._kind = {}
        # id -> time until which the backup is locked (legal hold). 0 means not locked.
        self._locked_until = {}
        # id -> set of ids it needs to restore.
        self._needs = {}
        # id -> set of ids that need it.
        self._needed_by = {}

    def add_backup(self, bid, end_time, retention, kind="full"):
        with self._lock:
            if bid in self._end:
                raise ValueError(f"duplicate backup {bid!r}")
            if retention < 0 or kind not in KINDS:
                raise ValueError("bad retention or kind")
            self._end[bid] = end_time
            self._retention[bid] = retention
            self._kind[bid] = kind
            self._locked_until[bid] = 0
            self._needs[bid] = set()
            self._needed_by[bid] = set()

    def lock_backup(self, bid, until):
        # A lock only grows. It shares the lock with expire, so a lock cannot slip in between mark and delete.
        with self._lock:
            if bid not in self._end:
                raise KeyError(bid)
            self._locked_until[bid] = max(self._locked_until[bid], until)

    def add_dependency(self, bid, depends_on):
        # Cycle check and insert must be ONE critical section (check-then-act).
        with self._lock:
            if bid not in self._end or depends_on not in self._end:
                raise KeyError("unknown backup")
            if bid == depends_on or self._reaches(depends_on, bid):
                raise ValueError("dependency cycle")
            self._needs[bid].add(depends_on)
            self._needed_by[depends_on].add(bid)

    def _reaches(self, start, target):
        seen, stack = set(), [start]
        while stack:
            cur = stack.pop()
            if cur == target:
                return True
            if cur in seen:
                continue
            seen.add(cur)
            stack.extend(self._needs[cur])
        return False

    def _order(self, ids):
        return sorted(ids, key=lambda b: (self._end[b], b))

    def find_recovery_chain(self, bid):
        with self._lock:
            return self._chain(bid)

    def _chain(self, bid):
        if bid not in self._end:
            raise KeyError(bid)
        order, seen = [], set()
        stack = [(bid, iter(self._order(self._needs[bid])))]
        seen.add(bid)
        while stack:
            node, it = stack[-1]
            for nxt in it:
                if nxt not in seen:
                    seen.add(nxt)
                    stack.append((nxt, iter(self._order(self._needs[nxt]))))
                    break
            else:
                order.append(node)
                stack.pop()
        return order

    def expire_backups(self, now):
        # Mark and delete in ONE critical section, or an add_dependency could slip in between.
        with self._lock:
            keep = set()
            # Roots: not due yet, or locked. Everything a root needs is kept too.
            stack = [b for b in self._end if now < self._end[b] + self._retention[b] or now < self._locked_until[b]]
            while stack:
                b = stack.pop()
                if b in keep:
                    continue
                keep.add(b)
                stack.extend(self._needs[b])
            expired = [b for b in self._end if b not in keep]
            for b in expired:
                for p in self._needs[b]:
                    if p in keep:
                        self._needed_by[p].discard(b)
            for b in expired:
                for d in (self._end, self._retention, self._kind, self._locked_until, self._needs, self._needed_by):
                    del d[b]
            return sorted(expired)

    def restore_plan(self, bid):
        with self._lock:
            chain = self._chain(bid)
            for b in chain:
                if not self._needs[b] and self._kind[b] != "full":
                    raise ValueError(f"{b!r} has no full backup below it")
            return [(b, self._kind[b]) for b in chain]

    def check_invariants(self):
        # For tests: graph is consistent and has no cycle.
        with self._lock:
            for b in self._end:
                for p in self._needs[b]:
                    assert p in self._end and b in self._needed_by[p]
                for c in self._needed_by[b]:
                    assert c in self._end and b in self._needs[c]
            indeg = {b: len(self._needs[b]) for b in self._end}
            stack = [b for b, d in indeg.items() if d == 0]
            seen = 0
            while stack:
                x = stack.pop()
                seen += 1
                for y in self._needed_by[x]:
                    indeg[y] -= 1
                    if indeg[y] == 0:
                        stack.append(y)
            assert seen == len(indeg), "cycle in graph"
            # Every backup restores: its chain exists and every parent is present.
            for b in self._end:
                chain = self._chain(b)
                assert chain[-1] == b
            return len(indeg)


if __name__ == "__main__":
    base = threading.active_count()
    g = BackupGraph()
    for bid, t in [("full1", 0), ("inc1", 10), ("inc2", 20), ("full2", 50), ("inc3", 60)]:
        g.add_backup(bid, t, 30)
    g.add_dependency("inc1", "full1")
    g.add_dependency("inc2", "inc1")
    g.add_dependency("inc3", "full2")
    assert g.find_recovery_chain("inc2") == ["full1", "inc1", "inc2"]
    try:
        g.add_dependency("full1", "inc2")
        raise SystemExit("expected cycle error")
    except ValueError:
        pass
    assert g.expire_backups(70) == ["full1", "inc1", "inc2"]
    assert g.find_recovery_chain("inc3") == ["full2", "inc3"]
    assert g.restore_plan("inc3") == [("full2", "full"), ("inc3", "full")]
    # A locked backup keeps its parents even when both are due.
    lk = BackupGraph()
    lk.add_backup("f", 1, 4)
    lk.add_backup("i", 2, 4, "incremental")
    lk.add_dependency("i", "f")
    lk.lock_backup("i", 100)
    assert lk.expire_backups(60) == []
    assert lk.restore_plan("i") == [("f", "full"), ("i", "incremental")]
    assert lk.expire_backups(100) == ["f", "i"]
    g.check_invariants()
    print("ordering/edge cases ok")

    # Stress 1: 8 threads add random edges between 60 nodes. Without the lock, two threads
    # can each pass the cycle check and together create a cycle.
    h = BackupGraph()
    N = 60
    for i in range(N):
        h.add_backup(i, i, 10**9)
    refused = [0] * 8

    def adder(tid):
        rng = random.Random(tid)
        for _ in range(3000):
            a, b = rng.randrange(N), rng.randrange(N)
            try:
                h.add_dependency(a, b)
            except ValueError:
                refused[tid] += 1

    ts = [threading.Thread(target=adder, args=(i,)) for i in range(8)]
    for t in ts:
        t.start()
    for t in ts:
        t.join()
    assert h.check_invariants() == N
    print("stress 1 ok: graph is acyclic, edges refused:", sum(refused))

    # Stress 2: writers add backups + edges, readers ask chains, one thread expires. Runs for 1 s.
    k = BackupGraph()
    clock = [0]
    stop = [False]
    stop_lock = threading.Lock()
    errors = []

    def writer(tid):
        i = 0
        while True:
            with stop_lock:
                if stop[0]:
                    return
                clock[0] += 1
                now = clock[0]
            bid = f"{tid}-{i}"
            i += 1
            k.add_backup(bid, now, 200, "full" if i == 1 else "incremental")
            if i > 1:
                try:
                    k.add_dependency(bid, f"{tid}-{i - 2}")
                except KeyError:
                    # The parent was expired in between. That is a legal outcome.
                    pass

    def reader(tid):
        rng = random.Random(tid)
        while True:
            with stop_lock:
                if stop[0]:
                    return
            try:
                target = f"{rng.randrange(4)}-{rng.randrange(50)}"
                chain = k.find_recovery_chain(target)
                # The target is last, and no id appears twice.
                if not (chain[-1] == target and len(set(chain)) == len(chain)):
                    errors.append(chain)
            except KeyError:
                pass

    def locker():
        rng = random.Random(99)
        while True:
            with stop_lock:
                if stop[0]:
                    return
                now = clock[0]
            try:
                k.lock_backup(f"{rng.randrange(4)}-{rng.randrange(50)}", now + 150)
            except KeyError:
                pass
            time.sleep(0.001)

    def expirer():
        while True:
            with stop_lock:
                if stop[0]:
                    return
                now = clock[0]
            k.expire_backups(now)
            time.sleep(0.001)

    ts = [threading.Thread(target=writer, args=(i,)) for i in range(4)]
    ts += [threading.Thread(target=reader, args=(i,)) for i in range(3)]
    ts += [threading.Thread(target=expirer), threading.Thread(target=locker)]
    for t in ts:
        t.start()
    time.sleep(1.0)
    with stop_lock:
        stop[0] = True
    for t in ts:
        t.join()
    assert not errors, errors[:1]
    # Locked backups were never expired from under a lock: every survivor restores (checked below).
    n = k.check_invariants()
    assert threading.active_count() == base
    print("stress 2 ok: graph consistent, backups left:", n, "no leaked threads")

    # Scale: a chain of 3,000 young backups expires in well under a second (one shared DFS).
    big = BackupGraph()
    big.add_backup("b0", 0, 10**9)
    for i in range(1, 3000):
        big.add_backup(f"b{i}", i, 10**9, "incremental")
        big.add_dependency(f"b{i}", f"b{i - 1}")
    t0 = time.monotonic()
    assert big.expire_backups(5000) == []
    took = time.monotonic() - t0
    assert took < 1.0, took
    print(f"scale ok: 3000-backup chain expired in {took:.3f} s")
```

## 9. What each lock guards, and why no deadlock or starvation

| Lock | Guards | Held while |
|---|---|---|
| `self._lock` | `_end`, `_retention`, `_kind`, `_needs`, `_needed_by` (and the invariants between them) | One public method: add, check cycle + insert, walk a chain, or mark + delete |

| Question | Answer |
|---|---|
| Deadlock? | One lock. Private helpers never take it, so no method waits for a lock it already holds |
| Starvation? | A long `expire_backups` (O(V + E)) blocks others for that time, and `Lock` has no FIFO promise. For one in-memory graph this is short. For a huge graph, expire in batches and release the lock between batches (then say what invariant must hold between batches: the keep set must be recomputed per batch) |
| Atomicity | Cycle check + insert is one critical section. Mark + delete is one critical section |
| What a reader gets | A fresh `list`, not internal sets. The caller cannot break our invariants |
| Known gap | The chain you got can be stale a moment later (expire could remove a member). A lease (`pin(bid)`) is the fix; see follow-ups |

## 10. Dry run

Backups: `full1`(t=0), `inc1`(10), `inc2`(20), `full2`(50), `inc3`(60). Edges: inc1 needs full1; inc2 needs inc1; inc3 needs full2.

| Call | Work | Result |
|---|---|---|
| `find_recovery_chain("inc2")` | DFS: inc2 -> inc1 -> full1. Post-order emits full1, inc1, inc2 | `[full1, inc1, inc2]` |
| `add_dependency("full1", "inc2")` | Can `inc2` reach `full1`? inc2 -> inc1 -> full1. Yes, so a new edge full1 -> inc2 makes a cycle | `ValueError` |
| `expire_backups(70)` | Retention 30 for all. Due times 30, 40, 50, 80, 90. Young: `full2`, `inc3`. Keep = their chains = `{full2, inc3}`. Others expire | `[full1, inc1, inc2]` |
| `find_recovery_chain("inc3")` | After expiry | `[full2, inc3]` |
| Locked: `f`(end 1, retention 4), `i`(end 2, retention 4, needs `f`), `i` locked until 100; `expire(60)` | Both are due, but `i` is a root (locked), so `f` (which `i` needs) is kept | `[]` |
| Another graph: `base`(end 0, retention 10), `young`(end 95, retention 10), young needs base; `expire(100)` | `young` is due at 105, so it is young. `base` is due at 10 but `young` needs it, so it is kept | `[]` |
| Boundary: `x`(end 0, retention 10) | `expire(9.999)` keeps it. `expire(10)` removes it (due at `>=`) | `[]` then `[x]` |

## 11. Tests

| Kind | Check |
|---|---|
| Ordering | Chain is bases first, target last; diamond lists the shared base once |
| Edge cases | Cycle, self-edge, unknown id, expire keeps old-but-needed, nothing to expire, due boundary (`>=`), locked backup keeps its parents, a shorter lock does not undo a longer one |
| Randomized (6.2 script) | 2,000 random graphs: every survivor restores; only due and unlocked backups removed; survivors equal an independent model; a wrong version fails the same check |
| Scale | A chain of 3,000 young backups expires in under 1 s (it took 3.05 s with the first, per-backup version, in the review) |
| Concurrent stress 1 | 8 threads add random edges between 60 nodes, 3,000 tries each. At the end the graph has **no cycle** and every edge is two-sided |
| Concurrent stress 2 | 4 writers add backups and edges, 3 readers ask chains, 1 thread expires, for 1 second. At the end the invariants hold, no thread is left |

Test run (real output):

```text
$ python3 a02_threadsafe.py
ordering/edge cases ok
stress 1 ok: graph is acyclic, edges refused: 12113
stress 2 ok: graph consistent, backups left: 6594 no leaked threads
scale ok: 3000-backup chain expired in 0.001 s
```
Result: PASS

### 11a. The bug class: expiry that forgets a lock

A common wrong `expire`: it skips a locked backup when it deletes, but it does not treat the locked backup as a root. So the locked backup survives and its **parents are deleted**. Then the locked backup can no longer be restored.

| Step | Wrong version | Right version |
|---|---|---|
| Setup | Full `f` (end 1, retention 4), incremental `i` (end 2, retention 4, needs `f`), `i` locked until 100 | same |
| `expire(60)` | Roots = young only = none. Keep = {}. Delete the unlocked ones: `f` goes. `i` stays (locked) | Roots = young or locked = `i`. Keep = `i` and what it needs = `{i, f}`. Nothing goes |
| Then | `restore_plan("i")` raises `KeyError: 'f'` | `restore_plan("i")` = `[f, i]` |

The rule has two parts, and both must hold: (1) **a locked backup is a root**, so its chain is kept; (2) a backup is deleted only if it is due, not locked, and not needed by anything kept. The same bug appears in the persistence lesson's retention demo (the RV-3 review found it there: its random model left 222 of 2000 trials with an unrestorable backup; its report names this as the A02 question, and I did not open the lesson file myself to re-run it).

The single-threaded script (6.2) has a randomized check:

| Check | What it asserts |
|---|---|
| 2,000 random graphs | Random kinds, retention, end times, locks, 1 or 2 earlier parents per non-full backup, random `now` |
| Every survivor restores | Its recovery chain exists, ends at the backup, and every parent is present and comes earlier |
| Only due and unlocked backups were removed | For each expired id: `now >= end + retention` and `now >= locked_until` |
| Survivors equal a slow model | A separate fixpoint (start from roots, add parents until nothing changes) gives the same keep set |
| The check can fail | The same check on a wrong version (locked backups are not roots) fails in 216 of 2,000 trials, so the check is not empty |

The thread-safe class takes the one lock in `lock_backup` too, so a lock cannot slip in between expire's mark step and its delete step. Its stress test adds a locker thread, and `check_invariants` now also asserts every remaining backup has a valid chain.

### 11b. Extra sections: backup types, restore plan, expiry in the middle of a chain

These cover the "restore plan" flavour of the question. The pack gives no rules for it. A secondary web page (a backup-retention article, not a candidate report) hints that recovery points are kept while others still need them. Everything in this part is my own reading. [GUESS]

Backup kinds and what they need:

| Kind | Needs | Restore plan |
|---|---|---|
| full | nothing | itself |
| differential | the last full backup | full + differential (2 steps) |
| incremental | the backup before it in the chain | full + every incremental up to it (a long plan) |

The graph already holds all of this: a kind is a label, and "needs" is an edge. The new methods are in the single-threaded script of 6.2 (`restore_plan` is also in the thread-safe class; `orphans` and `cheapest` would be wrapped with the same one lock the same way):

| Need | Method | How |
|---|---|---|
| Restore plan | `restore_plan(bid)` | The recovery chain with kinds. `ValueError` if a base is not a full backup |
| Gap detection | `orphans()` | A non-full backup with no full backup under it. Cost O(V x (V + E)), fine for a report |
| Least replay | `cheapest(ids)` | Among backups that restore the same point in time, the one with the shortest chain. Example: a differential (2 steps) beats the fifth incremental (6 steps) |
| Expiry in the middle of a chain | `expire_backups(now)` | A due incremental that a young one needs is **pinned**, not deleted. It goes when the young ones go |
| Tiered retention | per-backup `retention` | Full 30 days, incremental 7 days. A short-retention base with a long-retention child is pinned by the child |

What the script shows (extras 1 to 4 in the test run of 6.2):

| Extra | Setup | Result |
|---|---|---|
| 1. Middle of a chain | `F` (retention 30), `I1..I5` (day 1 to 5, retention 7) | Day 9 and day 11: nothing expires, because `I3..I5` are young and need `I1, I2, ...`. Day 13: all five incrementals expire, `F` stays |
| 2. Tiered retention | `F` retention 5, `I1` retention 30 | `F` is due at day 5 but `I1` needs it, so `expire(20)` keeps both. `expire(31)` removes both |
| 3. Least replay | `F`, `I1..I5`, and `D5` (differential on `F`) | `restore_plan("D5")` is 2 steps, `restore_plan("I5")` is 6, `cheapest` picks `D5` |
| 4. Gaps | `I1` and `I2` with no full below them | `orphans()` returns both, and `restore_plan("I2")` raises `ValueError` |

Policy question to ask: when a pinned backup is due, should we **consolidate** (merge the chain into a new full backup so the old ones can go) instead of keeping a long chain? That is a design answer, not code here. [GUESS]

## 12. Complexity

| | Compute | Waiting |
|---|---|---|
| `add_backup` | O(1) | lock |
| `add_dependency` | O(V + E) (cycle check) | lock |
| `find_recovery_chain` | O(chain nodes + their edges), also sorting parents by time: O(d log d) per node | lock |
| `expire_backups` | O(V + E) (one DFS with a shared keep set) | lock, held for the whole call |
| Space | O(V + E) | n/a |

Waiting here is only lock contention. No sleeping, no I/O.

## 13. How to present it in a 45-minute round

| Minute | Do |
|---|---|
| 0-6 | Clarify. Say edge direction, what "retention" means, what the chain returns |
| 6-10 | Brute force. Then the data model: nodes + two adjacency maps |
| 10-25 | Code `add_dependency` (cycle), `find_recovery_chain`, `expire_backups`. Dry run on the 5-backup example |
| 25-28 | Single-threaded tests |
| 28-40 | Thread-safe: list the check-then-act spots, add one lock, `_unlocked` helpers |
| 40-45 | Say the self-deadlock trap, the stale-chain gap, follow-ups |

The pack says the thread-safe step is where candidates ran out of time. Reserve 15 minutes for it and do not over-polish `expire`.

## 14. Follow-ups, with spoken answers

**Q: Many threads read chains, few write. Better lock?**
"A reader-writer lock lets readers run together. In CPython the GIL means two readers do not run Python code at the same time, so I would not expect a speed-up for CPU-only reads. It helps if a read is slow, for example reads from disk. I would first measure."

**Q: `expire_backups` takes the lock for the whole graph. Is that OK?**
"For a small graph yes. For a big one, I expire in batches: compute the keep set, delete 1,000, release the lock, then recompute, because a new dependency may have arrived. I say clearly what is guaranteed between batches."

**Q: A restore is running while `expire` runs. What happens?**
"Now the chain is only a snapshot. I would add `pin(bid)` which returns a lease and increments a counter on every backup in the chain. `expire` does not delete a backup whose pin count is above zero. `unpin` decrements. All under the same lock."

**Q: Scale: millions of backups?**
"The graph is O(V + E) in memory. Chains are short in practice (a full backup plus N incrementals), so a chain is cheap. I would index backups by their root and keep creation order so `expire` can scan only old ones. For disk, I keep the graph in a store with an index and write changes to a log."

**Q: Memory limits?**
"I store ids and two sets per node. I can drop `_needed_by` and build it when needed, and trade memory for time. Or I keep only the edge to the parent, if the graph is a chain."

**Q: Exceptions inside a method?**
"I use `with self._lock`, so the lock is released on any exception. I validate before I change state, so a failed call leaves no half-done change. In `expire`, I compute the delete list first and only then mutate."

**Q: Timeouts?**
"`lock.acquire(timeout=...)` for callers that cannot wait. If it times out, return an error and let the caller retry."

**Q: Shutdown?**
"There are no background threads. If I add a periodic expiry thread, it waits on a Condition with a timeout, checks a stop flag in a `while` loop, and `close()` sets the flag, notifies and joins it."

**Q: Fairness?**
"`Lock` is not FIFO. If expire starves, I add a ticket queue in front. I would only do that after I see it."

**Q: What if backups have different retention?**
"They do in my model. Each backup has its own end time and retention. The keep set is 'young by its own retention' plus everything they need. A short-retention base is then pinned by a long-retention incremental (extra 2 below)."

## 15. Common mistakes

| Mistake | Fix |
|---|---|
| Deleting an old backup that a young one needs | Mark and keep the whole chain of every young backup |
| Skipping a locked backup when deleting, but not keeping its parents | Make a locked backup a root. Its chain is kept |
| Wrong direction on edges (confusing "needs" and "needed by") | Write the direction in the docstring and in the dry run |
| No cycle check on `add_dependency` | Check before insert |
| Cycle check and insert in two separate lock sections | One critical section |
| `expire` calls a public method that locks again (self-deadlock on a plain `Lock`) | Private `_unlocked` helpers |
| Returning internal sets to callers | Return copies |
| Deleting while iterating a dict | Build the list first, then delete |
| Recursion for DFS on a long chain | Iterative DFS (Python's recursion limit is 1,000 by default) [This is the CPython default; check with `sys.getrecursionlimit()`] |
| Saying "dict operations are atomic so I'm fine" | The GIL does not make multi-step updates atomic |

## 16. Say it like this

"I will ask what the edge means, what the chain returns, and what retention means when a young backup needs a due one. My reading: each backup has its own end time and retention, and is due at end time plus retention. add_dependency a, b means a needs b. The chain is every backup needed to restore a, bases first. Expire removes due backups, but never one that a kept backup still needs. I am not sure that is exactly your rule, so please confirm.

Brute force: a list of edges, and I scan the list to find parents. That is O of V times E.

Better: each backup has a set of what it needs and a set of who needs it. For the chain I do an iterative DFS and write a node after the nodes it needs. That gives restore order. For add_dependency I first check if the new parent can already reach the backup; if yes, it would make a cycle, so I refuse. For expire I run one DFS from all roots, with one shared keep set, so it is O of V plus E. A root is a young backup or a locked one. A locked backup keeps its whole chain, so I never delete the parent of a locked backup. Then I delete the rest. I check it with a random test: after expire, every survivor must still restore.

Now threads. The multi-step parts are: check cycle then insert, and mark then delete. The GIL does not make those atomic. I use one lock around each public method. Public methods take the lock once and call private helpers that assume the lock is held, because a plain Lock would block a thread on itself.

I test with threads adding random edges and check there is no cycle at the end. A known gap: a chain I return can go stale if expire runs after. A pin or lease fixes it."

## 17. Sources and notes

- Prompt, difficulty and tier: the SDE2 research pack (opened), section 3 item 1 and section 4 row A2. The pack gives no rules for the retention logic. The rules in this file are my reading, marked [GUESS], to be confirmed with the interviewer.
- Handoff (opened) mentions a dependency scheduler but says nothing about retention. It does not describe this variant.
- Public report on per-backup end time + retention: LeetCode discussion post 8026140 (2026 G6). I tried to open it and got HTTP 403, so the wording is from the RV-4a review's search snippet. The marker [GUESS] stays.
- Review RV-3 (read, not re-run): lesson 15's expire deletes the parent of a locked backup, and its add-list row P3-02 asks for locks, chains and retention to agree plus a randomized restorable check. Done in section 11a.
- Review fix (RV-4a): per-backup retention model, single multi-source DFS for expiry, stable order by `(end_time, id)`, and the extra sections below (backup types, restore plan, expiry in a chain, tiered retention, gap detection).
- OSTEP [threads-bugs.pdf](https://pages.cs.wisc.edu/~remzi/OSTEP/threads-bugs.pdf) (opened): deadlock conditions and lock ordering. The self-deadlock on a non-re-entrant lock is my own point, shown in the code split between public and private methods.
