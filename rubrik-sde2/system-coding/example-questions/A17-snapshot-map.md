# A17. Snapshot map (get, put, take_snapshot, get_from_snapshot) with rollback (D8)

Source: System Coding bank item A17 (marked "secondary source" in the pack), LLD bank item D8 ("key-value store with snapshot and rollback", secondary). The algorithm version is [B18](../../algorithm-coding/example-questions/B18-snapshot-array.md) (LeetCode 1146, Snapshot Array; I checked the number and the API on [algo.monster](https://algo.monster/liteproblems/1146), because leetcode.com answered me with HTTP 403). Related: [AL lesson 23](../../algorithm-coding/lessons/23-design-data-structures-lru-and-snapshots.md), [index](00-index.md).

## 1. The prompt

"Build a key-value map with `put(k, v)`, `get(k)`, `take_snapshot()` (returns an id) and `get_from_snapshot(id, k)`. Then make it thread-safe. Then add `rollback(id)`."

## 2. What the interviewer tests

- You do not copy the whole map at each snapshot.
- You store **versions per key** and find the right one with **binary search**.
- Thread-safety: `take_snapshot` must be atomic with respect to `put`. A snapshot is one exact moment.
- Rollback: undo cost proportional to what changed, and what happens to later snapshots.

## 3. Clarifying questions (with default answers)

| Question | Default |
|---|---|
| Snapshot ids? | 0, 1, 2, ... in order. |
| Missing key? | Return `None`. |
| Delete? | Supported with a marker, so old snapshots still see the old value. |
| Unknown snapshot id? | Raise `KeyError`. |
| Rollback: what happens to later snapshots? | They are dropped, and their ids are **dead**: reading them raises `KeyError`. New snapshots get new, higher ids. An id is never handed out twice. [GUESS: ask the interviewer; some designs keep a branch.] |
| Difference from LeetCode 1146? | LC 1146 is an array of fixed length with default value 0 and no delete. A17 is a key map, with delete, and a missing key gives `None`. |
| Many writes between snapshots? | Yes. Same-version writes overwrite in place. |

## 4. Assumptions

Keys are hashable. Values are any object. In memory only.

## 5. API

```
put(k, v), delete(k), get(k)
take_snapshot() -> id
get_from_snapshot(id, k)
rollback(id)
```

## 6. Single-threaded version

**Brute force:** on `take_snapshot`, `dict(cur)`. Reads are O(1). Each snapshot costs O(n) time and memory. 1,000 snapshots of a 1,000,000-key map is 10^9 entries. Too much (`CopySnapshotMap` in the code).

**Better:** per key keep a list of `(version, value)`, versions increasing. A global counter `cur` is the version of **new** writes. `take_snapshot` returns `cur` and adds 1. It is O(1). `get_from_snapshot(s, k)` finds the last entry with `version <= s` by binary search: O(log v) where v is the number of versions of that key.

Real-life picture: a document history. Each snapshot is a "save point". You do not copy the document; you keep a log of edits per paragraph.

```
key a: [(0,2) (1,3) (2,DEL)]
snapshot 0 sees a=2 | snapshot 1 sees a=3 | snapshot 2 sees "deleted"
```

## 7. Thought process to make it thread-safe

1. Shared: `hist`, `touched`, `cur`. `put` and `take_snapshot` both change `cur`-related state in several steps. The GIL does not make these multi-step changes atomic.
2. If `put` reads `cur`, then `take_snapshot` increments it, then `put` appends, the write lands in the wrong version. So both take the **same lock**.
3. Simple choice: one `Lock` for everything. Reads of old snapshots also lock, because a list can be growing while we binary search it.
4. Better (follow-up): a reader-writer lock, or per-key locks. I say it, and do not build it. Reason: each operation is short, and one lock is easy to prove correct.

## 8. Code (thread-safe Python)

```python
import random
import threading

# Marker stored for a deleted key, so old snapshots still see the old value.
_DEL = object()


class CopySnapshotMap:
    # Brute force: copy the whole dict on every snapshot. O(n) time and memory per snapshot.
    def __init__(self):
        self.cur = {}
        self.snaps = []

    def put(self, k, v):
        self.cur[k] = v

    def get(self, k):
        return self.cur.get(k)

    def take_snapshot(self):
        self.snaps.append(dict(self.cur))
        return len(self.snaps) - 1

    def get_from_snapshot(self, sid, k):
        return self.snaps[sid].get(k)


def _last_leq(vers, sid):
    # Own binary search: index of the last entry whose version <= sid, or -1.
    lo, hi = 0, len(vers) - 1
    ans = -1
    while lo <= hi:
        mid = (lo + hi) // 2
        if vers[mid][0] <= sid:
            ans = mid
            lo = mid + 1
        else:
            hi = mid - 1
    return ans


class SnapshotMap:
    # Per key: a list of (version, value), versions increasing.
    # `cur` = id the NEXT snapshot will get. A put now is stored under version `cur`.
    # Snapshot s sees every entry with version <= s.
    # `cur` only grows, also after a rollback. So a snapshot id is never handed out twice.
    def __init__(self):
        self.hist = {}
        # version -> set of keys written in that version (for rollback).
        self.touched = {}
        # Snapshot ids that a rollback threw away. Reading them raises KeyError.
        self.dead = set()
        self.cur = 0
        # One Lock guards hist, touched, dead and cur. Multi-step updates are not atomic by GIL.
        self.lock = threading.Lock()

    def put(self, k, v):
        with self.lock:
            self._put(k, v)

    def delete(self, k):
        with self.lock:
            self._put(k, _DEL)

    def _put(self, k, v):
        vers = self.hist.setdefault(k, [])
        if vers and vers[-1][0] == self.cur:
            # Same version: overwrite, do not grow.
            vers[-1] = (self.cur, v)
        else:
            vers.append((self.cur, v))
        self.touched.setdefault(self.cur, set()).add(k)

    def get(self, k):
        with self.lock:
            vers = self.hist.get(k)
            if not vers or vers[-1][1] is _DEL:
                return None
            return vers[-1][1]

    def take_snapshot(self):
        with self.lock:
            sid = self.cur
            self.cur += 1
            return sid

    def _check(self, sid):
        if not (0 <= sid < self.cur) or sid in self.dead:
            raise KeyError("unknown snapshot %r" % (sid,))

    def get_from_snapshot(self, sid, k):
        with self.lock:
            self._check(sid)
            vers = self.hist.get(k)
            if not vers:
                return None
            i = _last_leq(vers, sid)
            if i < 0 or vers[i][1] is _DEL:
                return None
            return vers[i][1]

    def rollback(self, sid):
        # Make the live state equal to snapshot sid. Later snapshots are dropped and their ids die.
        with self.lock:
            self._check(sid)
            # Newest version first: each key's list ends with its newest entry.
            for ver in range(self.cur, sid, -1):
                for k in self.touched.pop(ver, ()):
                    vers = self.hist[k]
                    while vers and vers[-1][0] == ver:
                        vers.pop()
                    if not vers:
                        del self.hist[k]
            self.dead.update(range(sid + 1, self.cur))


class ModelMap:
    # Plain model for the random test: copy everything, keep a set of live snapshot ids.
    def __init__(self):
        self.live = {}
        self.snaps = {}
        self.next_id = 0

    def put(self, k, v):
        self.live[k] = v

    def delete(self, k):
        self.live.pop(k, None)

    def take_snapshot(self):
        self.snaps[self.next_id] = dict(self.live)
        self.next_id += 1
        return self.next_id - 1

    def rollback(self, sid):
        self.live = dict(self.snaps[sid])
        for s in [s for s in self.snaps if s > sid]:
            del self.snaps[s]


if __name__ == "__main__":
    # Brute force check.
    b = CopySnapshotMap()
    b.put("a", 1)
    s0 = b.take_snapshot()
    b.put("a", 2)
    assert b.get_from_snapshot(s0, "a") == 1 and b.get("a") == 2
    # Ordering and edge cases.
    m = SnapshotMap()
    m.put("a", 1)
    # Same version: the second put overwrites the first.
    m.put("a", 2)
    s0 = m.take_snapshot()
    m.put("a", 3)
    m.put("b", 10)
    s1 = m.take_snapshot()
    m.delete("a")
    s2 = m.take_snapshot()
    assert (s0, s1, s2) == (0, 1, 2)
    assert m.get_from_snapshot(s0, "a") == 2 and m.get_from_snapshot(s0, "b") is None
    assert m.get_from_snapshot(s1, "a") == 3 and m.get_from_snapshot(s1, "b") == 10
    assert m.get_from_snapshot(s2, "a") is None
    assert m.get("a") is None and m.get("zzz") is None
    # Versions 0, 1, 2 only.
    assert len(m.hist["a"]) == 3
    try:
        m.get_from_snapshot(99, "a")
        raise SystemExit("expected KeyError")
    except KeyError:
        pass
    print("single-thread get/put/snapshot/delete: ok")
    # Rollback (D8).
    m.put("a", 7)
    m.put("c", 5)
    m.rollback(s1)
    assert m.get("a") == 3 and m.get("b") == 10 and m.get("c") is None
    # Snapshot 2 is gone, and its id is dead, not reused.
    try:
        m.get_from_snapshot(s2, "a")
        raise SystemExit("expected KeyError")
    except KeyError:
        pass
    assert m.get_from_snapshot(s0, "a") == 2
    m.put("a", 99)
    s3 = m.take_snapshot()
    assert s3 > s2, "id must not be reused after rollback"
    assert m.get_from_snapshot(s3, "a") == 99
    try:
        m.get_from_snapshot(s2, "a")
        raise SystemExit("old id must stay dead")
    except KeyError:
        pass
    try:
        m.rollback(s2)
        raise SystemExit("rollback to a dead id must fail")
    except KeyError:
        pass
    print("rollback: ok, old snapshot ids stay dead (new id %d)" % s3)
    # Model test: 400 random runs of put, delete, snapshot, rollback, get, get_from_snapshot.
    for seed in range(400):
        rnd = random.Random(seed)
        sm, md = SnapshotMap(), ModelMap()
        keys = ["a", "b", "c", "d"]
        for _ in range(60):
            op = rnd.choice(["put", "put", "del", "snap", "snap", "roll", "get", "gets"])
            if op == "put":
                k, v = rnd.choice(keys), rnd.randint(0, 9)
                sm.put(k, v)
                md.put(k, v)
            elif op == "del":
                k = rnd.choice(keys)
                sm.delete(k)
                md.delete(k)
            elif op == "snap":
                assert sm.take_snapshot() == md.take_snapshot()
            elif op == "roll" and md.snaps:
                sid = rnd.choice(sorted(md.snaps))
                sm.rollback(sid)
                md.rollback(sid)
            elif op == "get":
                k = rnd.choice(keys)
                assert sm.get(k) == md.live.get(k)
            elif op == "gets":
                sid = rnd.randrange(0, md.next_id + 2)
                k = rnd.choice(keys)
                if sid in md.snaps:
                    assert sm.get_from_snapshot(sid, k) == md.snaps[sid].get(k)
                else:
                    try:
                        sm.get_from_snapshot(sid, k)
                        raise AssertionError("expected KeyError")
                    except KeyError:
                        pass
    print("model test: 400 random runs match the plain model")
    # Stress: 8 writers each bump their own key; 1 snapshotter; 3 checkers.
    sm = SnapshotMap()
    taken = []
    # taken_lock guards: taken
    taken_lock = threading.Lock()
    # err_lock guards: errors
    errors = []
    err_lock = threading.Lock()

    def writer(w):
        for i in range(1, 3001):
            sm.put("k%d" % w, i)

    def snapper():
        for _ in range(200):
            sid = sm.take_snapshot()
            with taken_lock:
                taken.append(sid)

    ws = [threading.Thread(target=writer, args=(w,)) for w in range(8)]
    sn = threading.Thread(target=snapper)
    [t.start() for t in ws + [sn]]
    [t.join() for t in ws + [sn]]
    # After all threads end: each key's value must never go DOWN as snapshot id goes UP,
    # and a snapshot read twice gives the same answer (snapshots are frozen).
    for w in range(8):
        last = 0
        for sid in sorted(taken):
            v = sm.get_from_snapshot(sid, "k%d" % w) or 0
            assert v >= last, (w, sid, v, last)
            assert v == (sm.get_from_snapshot(sid, "k%d" % w) or 0)
            last = v
        assert sm.get("k%d" % w) == 3000
    assert sorted(taken) == list(range(200))
    print("stress: 8 writers + snapshotter, snapshots monotonic and frozen: ok")

    # Atomic snapshot test: one writer does put x=i then put y=i. A snapshot is one moment,
    # so it must see x == y (between the two puts it sees x == y + 1). Never y > x, never a gap.
    sa = SnapshotMap()
    snaps = []

    def xy_writer():
        for i in range(1, 4001):
            sa.put("x", i)
            sa.put("y", i)

    def xy_snapper(n):
        for _ in range(n):
            snaps.append(sa.take_snapshot())

    w1 = threading.Thread(target=xy_writer)
    s1_ = threading.Thread(target=xy_snapper, args=(300,))
    w1.start()
    s1_.start()
    w1.join()
    s1_.join()
    bad = 0
    for sid in snaps:
        x = sa.get_from_snapshot(sid, "x") or 0
        y = sa.get_from_snapshot(sid, "y") or 0
        if not (x == y or x == y + 1):
            bad += 1
    assert bad == 0, bad
    print("atomic snapshot: %d snapshots, 0 saw a torn x/y pair" % len(snaps))

    # Concurrent readers while writers run: a snapshot taken earlier never changes.
    sm2 = SnapshotMap()
    sm2.put("x", "old")
    frozen = sm2.take_snapshot()

    def churn():
        for i in range(2000):
            sm2.put("x", i)
            if i % 100 == 0:
                sm2.take_snapshot()

    def check():
        for _ in range(2000):
            if sm2.get_from_snapshot(frozen, "x") != "old":
                with err_lock:
                    errors.append(1)

    ts = [threading.Thread(target=churn)] + [threading.Thread(target=check) for _ in range(3)]
    [t.start() for t in ts]
    [t.join() for t in ts]
    assert not errors
    print("frozen snapshot unchanged under concurrent writes: ok")
```

## 9. What each lock guards, and why no deadlock or starvation

| Lock | Guards |
|---|---|
| `lock` | `hist` (all per-key lists), `touched`, `cur` |

- One lock, never held while calling out to user code or waiting on anything else. **No deadlock.**
- No waiting on conditions, so **no starvation from missed wake-ups**. Lock hand-off in Python is not strictly fair; with short operations that is fine.
- Snapshot atomicity: `take_snapshot` holds the lock, so every `put` is wholly before or wholly after it.

## 10. Dry run

```
put a=1, put a=2       -> a: [(0,2)]            (same version: overwritten)
take_snapshot -> 0, cur=1
put a=3, put b=10      -> a: [(0,2),(1,3)]  b: [(1,10)]
take_snapshot -> 1, cur=2
delete a               -> a: [(0,2),(1,3),(2,DEL)]
take_snapshot -> 2, cur=3
get_from_snapshot(0,a) = 2   (last version <= 0)
get_from_snapshot(1,b) = 10
get_from_snapshot(2,a) = None (DEL)
```

**Rollback(1):** go from the newest version (`cur`) down to 2. For each key written in that version (`touched[v]`), pop its entries with that version. Mark snapshot ids 2 to `cur - 1` as dead. `cur` is **not** moved back, so the next snapshot gets a new id. Newest first matters: a key's list ends with its newest entry, so popping must go newest to oldest. (I got this wrong in my first draft: the test caught it.)

## 11. Tests

- Ordering/edges: overwrite in same version, delete marker, unknown snapshot raises, missing key is `None`.
- Rollback: live state equals the old snapshot, later snapshot ids raise `KeyError`, earlier snapshots still correct, the next id is higher than every id used before (no reuse), and rollback to a dead id raises.
- Model test: 400 random runs of put, delete, snapshot, rollback, get and get_from_snapshot, compared with a plain model that copies the map. All 400 match. (This backs the claim that rollback undoes exactly the writes.)
- Atomic snapshot: one writer does `put x=i` then `put y=i` 4000 times while another thread takes 300 snapshots. A snapshot is one moment, so it must see `x == y`, or `x == y + 1` if it fell between the two puts. 0 of 300 broke this.
- Stress 1 (monotonic only; the atomic test above is the stronger one): 8 writers each write 1..3000 to their own key while a thread takes 200 snapshots. After all joins, for each key the values over increasing snapshot ids never go down, and reading the same snapshot twice gives the same value.
- Stress 2: a snapshot taken earlier must never change while one thread writes and takes snapshots and three threads keep reading it.

### Test run

```
single-thread get/put/snapshot/delete: ok
rollback: ok, old snapshot ids stay dead (new id 3)
model test: 400 random runs match the plain model
stress: 8 writers + snapshotter, snapshots monotonic and frozen: ok
atomic snapshot: 300 snapshots, 0 saw a torn x/y pair
frozen snapshot unchanged under concurrent writes: ok
```

## 12. Time and space complexity

- Compute: `put` O(1); `take_snapshot` O(1); `get_from_snapshot` O(log v); `get` O(1). Rollback O(changes undone).
- Waiting: a thread waits only for the one lock. Each critical section is short (no I/O).
- Space: O(total number of writes since the last rollback point), not O(snapshots × keys). Brute force is O(snapshots × keys).

## 13. 45-minute plan

| Minutes | Do |
|---|---|
| 0-5 | Clarify (delete? bad id?). |
| 5-10 | Copy-the-map version. Say its cost. |
| 10-25 | Version lists + binary search. Dry run. |
| 25-32 | Add the lock. Explain why snapshot and put share it. |
| 32-40 | Tests. |
| 40-45 | Rollback (D8). |

## 14. Follow-ups with spoken answers

- **Scale?** "Shard keys over many maps, each with its own lock. A snapshot then needs one shared counter; take all shard locks in a fixed order, or use an atomic counter and accept a small blur." [GUESS: design choice; confirm what 'snapshot' must guarantee.]
- **Memory limits?** "History grows with writes. Add a limit: merge or drop old snapshots, and keep only the latest version when no snapshot sits between two versions. `touched` keeps one set per version forever: drop `touched[v]` when no rollback to a snapshot before v is possible any more."
- **What does rollback mean?** "There are three designs. I built the first."

| Design | What happens to later snapshots | Cost |
|---|---|---|
| Drop (built) | They die. Their ids raise `KeyError`. | Undo the writes of the dropped versions. |
| Branch (not built) | They stay readable. History becomes a tree of versions, not a list. | A parent link per version; reads walk up the tree. |
| Restore latest only (not built) | `rollback()` with no id goes back to the newest snapshot. | Same as drop, with `sid = cur - 1`. |

[GUESS: which one the interviewer means. Ask.]
- **Exceptions?** "`with lock` releases on error. A bad snapshot id raises before any change."
- **Timeouts?** "No blocking, so none needed. A reader-writer lock would need them."
- **Shutdown?** "Nothing to stop: no threads owned by the map."
- **Fairness?** "Short critical sections. If readers dominate, use a writer-preferring reader-writer lock (see [A04](A04-reader-writer-lock.md))."
- **Persistence?** "Write the log of `(version, key, value)` to disk, replay on start."

## 15. Common mistakes

- Copying the whole map per snapshot.
- Binary search that finds `==` instead of "last `<=`".
- Appending a new entry for every put in the same version.
- Taking the snapshot id **after** incrementing (off by one).
- Rollback popping oldest first.
- Moving `cur` back after a rollback: the same snapshot id then names two different states. An old id would silently read new data.
- Reading `hist` without the lock while a writer appends.
- Deleting a key from history, so old snapshots lose it.

## 16. Say it like this

"Copying the map for each snapshot costs O(n) time and memory, so I avoid it. For each key I keep a list of version and value. A counter holds the id of the next snapshot. A put writes under the current counter. Taking a snapshot returns the counter and adds one, so it is O(1). To read from a snapshot, I binary search the key's list for the last version that is at most the snapshot id. For threads, one lock guards the lists and the counter. A put and a snapshot must not mix, because the put could land in the wrong version. For rollback, I record which keys changed in each version. I undo from the newest version down. Later snapshots are dropped and their ids die, and the counter keeps going up, so an old id never names new data."

## Sources

- SDE2 research pack: System Coding bank (A17), LLD bank (D8), Algorithm bank (B18).
- OSTEP `threads-locks-usage.pdf`, opened: https://pages.cs.wisc.edu/~remzi/OSTEP/threads-locks-usage.pdf (one lock around a structure is the simple correct start; finer locks later).
