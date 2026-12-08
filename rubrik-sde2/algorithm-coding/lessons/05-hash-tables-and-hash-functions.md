# 05. Hash tables and hash functions

The Rubrik doc lists "Hash Tables & Hash Functions" by name under Algo Coding (Sorting & Searching, Hash Tables & Hash Functions). Expect "how does a hash map work inside?" as well as problems that use one.

Previous: [04](04-prefix-sums-and-difference-arrays.md). Next: [06](06-linked-lists.md). [Index](00-index.md).

## 1. The idea in plain words

A hash table stores key-value pairs and finds a key in O(1) on average.

How: a hash function turns the key into a number. You take that number modulo the table size to get a slot (a "bucket"). You put the pair in that slot. To find the key, you compute the same slot and look there.

Two different keys can land in the same slot. That is a collision. You must handle it. The two classic ways are chaining and open addressing.

## 2. Real-life analogy

A big wall of mailboxes in an apartment building. The hash function is "flat number mod 10". Flat 23 and flat 53 both go to box 3. Chaining: box 3 holds a small list of letters. Open addressing: if box 3 is taken, try box 4, then 5, and so on. When the wall is nearly full, everything takes long, so the building adds a bigger wall and re-sorts all letters (resize).

## 3. Diagram

Chaining, table size 4:

```text
slot 0: -> (8, "x") -> (4, "y")
slot 1: -> (5, "z")
slot 2: (empty)
slot 3: -> (7, "w")
```

Open addressing with linear probing, size 8:

```text
slot:  0     1     2     3     4     5     6     7
      [   ] [ 9 ] [ 17] [ 25] [   ] [ 5 ] [   ] [   ]
9, 17, 25 all hash to slot 1, so they sit in 1, 2, 3.
Look up 25: start at 1, 2, 3 and find it.
```

```mermaid
flowchart LR
    K[key] --> H[hash function]
    H --> M["index = hash mod size"]
    M --> B{slot free\nor same key?}
    B -- yes --> S[store / read]
    B -- no --> P[probe next slot\nor walk the chain]
    P --> B
```

## 4. Signals in the problem

| You see | Think |
|---|---|
| "have I seen this before?" | Set |
| "count how many times" | Dict of counts (`collections.Counter`) |
| "find a pair that sums to ..." | Dict from value to index |
| "group by something" (anagrams, same pattern) | Dict from a canonical key to a list |
| "first non-repeating" | Count, then scan |
| "O(1) insert, delete, lookup" | Hash map (and for random pick, a list + map, see [B04](../example-questions/B04-random-1-to-n-no-repeat.md)) |
| "is the key a list or dict?" | Make it hashable: turn it into a tuple or a string |

## 5. Chaining vs open addressing

| | Chaining | Open addressing |
|---|---|---|
| Collision | Put in a list at the slot | Probe to another slot in the same array |
| Memory | Extra pointers per item | One flat array |
| Cache | Worse (jumps in memory) | Better (nearby slots) |
| Delete | Remove from the list | Needs a tombstone (a "deleted" mark) so probing does not stop early |
| Load factor | Can go above 1 | Must stay below 1 (usually less than about 0.7) |
| Worst case | One long chain, O(n) | Long probe run, O(n) |
| Used by | Java `HashMap` (with buckets), many textbooks | Python `dict`, many modern tables |

(Java `HashMap` uses chaining and [GUESS] turns long chains into trees in newer versions. I did not check that here; it is not needed for a Python interview.)

Load factor = items / slots. Higher means more collisions. A table resizes (usually doubles) when the load factor passes a limit, and re-inserts every key. That one resize is O(n), but it is rare, so insert is O(1) amortized (see [02](02-big-o-time-and-space.md)).

Probing styles for open addressing:

| Style | Next slot | Problem |
|---|---|---|
| Linear | i + 1, i + 2 ... | Clusters of full slots grow |
| Quadratic | i + 1, i + 4, i + 9 ... | Smaller clusters |
| Double hashing | i + step, where step comes from a second hash | More even, a bit slower |

## 6. What makes a good hash function

1. Same key always gives the same hash (deterministic during the run).
2. Equal keys give equal hashes. This is the one hard rule.
3. Different keys spread evenly over the slots (few collisions).
4. Fast to compute.
5. Uses all parts of the key (not only the first letter).

Example of a bad one: hash of a string = its length. All 5-letter words collide.

Common good ones for strings: a polynomial hash `h = h * 31 + ch`, or FNV-1a. Cryptographic hashes (SHA-256) are much slower and are not needed for a table. They are for security.

Hash flooding: if an attacker knows your hash function, they can send keys that all collide and turn O(1) into O(n) per operation. The Python docs say `str` and `bytes` hashes are salted with a random value to protect against this. They stay the same inside one process but change between runs (Python docs, data model, `object.__hash__`).

## 7. How Python's `dict` works

Facts below come from the CPython 3.12 source file `Objects/dictobject.c` comments (opened for this lesson) unless marked.

| Fact | Detail |
|---|---|
| Open addressing | Yes. No linked chains |
| Compact layout | Two arrays. `dk_indices` is the real hash table and holds small ints that point into `dk_entries`. `dk_entries` holds the (hash, key, value) items in insertion order |
| Why that is good | Insertion order is kept, and memory is smaller than a sparse array of full entries |
| Index size | The index array uses 1, 2, 4 or 8 bytes per slot depending on table size |
| Start size | `PyDict_MINSIZE` = 8 slots. Usable = 5 entries |
| Max load | `USABLE_FRACTION(n) = (n << 1) / 3`, so a table is resized when it is two-thirds full |
| Growth | `GROWTH_RATE(d) = used * 3`, and the new size is the next power of two that fits. For a dict that only grows, that is a doubling |
| Slot kinds | Unused (never held a key), Active, Dummy (a deleted key, like a tombstone) |
| Dummy rule | A dummy cannot go back to Unused, or probing would stop early and miss keys |
| First slot | The low bits of the hash. Ints hash to themselves, so `range(n)` keys never collide |
| Probe order | First part: `j = (5*j + 1) mod 2**i`. The comment also says the later steps mix in higher bits of the hash (the `PERTURB_SHIFT` = 5 idea), so that keys which differ only in high bits still get separated |
| Order guarantee | Insertion order is guaranteed from Python 3.7 (language guarantee). [From my knowledge, not re-opened] |

Cost: lookup, insert and delete are O(1) on average. Worst case is O(n) with heavy collisions.

Iteration order of a `set` is not guaranteed. Do not depend on it.

## 8. `__hash__` and `__eq__`

The rule from the Python docs: "The only required property is that objects which compare equal have the same hash value." A dict first compares hashes, and then uses `==` to confirm.

| Situation | Result |
|---|---|
| Define neither | Default: equal only to itself, hash from identity |
| Define `__eq__` only | Python sets `__hash__ = None`, so the object is unhashable (`TypeError` as a key) |
| Define both | Must hold: `a == b` implies `hash(a) == hash(b)` |
| Mutable key that changes after insert | The hash changes, so the key is in the wrong bucket and is "lost". The docs say a mutable class with `__eq__` should not define `__hash__` |
| Use a tuple of the fields | `hash((self.x, self.y))` is the style the docs suggest |

Built-in gotchas: `1 == 1.0 == True`, and their hashes are equal, so `{1: "a"}[True]` gives `"a"`. A list or dict cannot be a key (unhashable). Use `tuple(...)` or `frozenset(...)`.

## 9. Code

First a teaching table with chaining, then one with open addressing and tombstones, then an interview use (group anagrams), then the `__hash__` rules.

```python
import sys


# ---------- 1. Hash map with chaining ----------

class ChainedMap:
    def __init__(self, size=4, max_load=1.0):
        self.buckets = [[] for _ in range(size)]
        self.count = 0
        self.max_load = max_load
        self.resizes = 0

    def _slot(self, key):
        return hash(key) % len(self.buckets)

    def get(self, key, default=None):
        for k, v in self.buckets[self._slot(key)]:
            if k == key:
                return v
        return default

    def put(self, key, value):
        bucket = self.buckets[self._slot(key)]
        for i, (k, _) in enumerate(bucket):
            if k == key:
                bucket[i] = (key, value)
                return
        bucket.append((key, value))
        self.count += 1
        # Resize when the average chain gets too long.
        if self.count / len(self.buckets) > self.max_load:
            self._resize()

    def delete(self, key):
        bucket = self.buckets[self._slot(key)]
        for i, (k, _) in enumerate(bucket):
            if k == key:
                bucket.pop(i)
                self.count -= 1
                return True
        return False

    def _resize(self):
        old = self.buckets
        self.buckets = [[] for _ in range(len(old) * 2)]
        self.resizes += 1
        # Every key must be placed again, because the modulus changed.
        for bucket in old:
            for k, v in bucket:
                self.buckets[self._slot(k)].append((k, v))


# ---------- 2. Open addressing, linear probing, tombstones ----------

_EMPTY = object()
_DELETED = object()


class ProbingMap:
    def __init__(self, size=8, max_load=2 / 3):
        self.keys = [_EMPTY] * size
        self.vals = [None] * size
        # used counts live keys plus tombstones, because both slow down probing.
        self.used = 0
        self.live = 0
        self.max_load = max_load

    def _find(self, key):
        # Returns (index of key or None, first free slot seen).
        n = len(self.keys)
        i = hash(key) % n
        first_free = None
        for _ in range(n):
            k = self.keys[i]
            if k is _EMPTY:
                return None, (i if first_free is None else first_free)
            if k is _DELETED:
                if first_free is None:
                    first_free = i
            elif k == key:
                return i, None
            i = (i + 1) % n
        return None, first_free

    def get(self, key, default=None):
        i, _ = self._find(key)
        return default if i is None else self.vals[i]

    def put(self, key, value):
        i, free = self._find(key)
        if i is not None:
            self.vals[i] = value
            return
        if self.keys[free] is _EMPTY:
            self.used += 1
        self.keys[free] = key
        self.vals[free] = value
        self.live += 1
        if self.used / len(self.keys) > self.max_load:
            self._resize()

    def delete(self, key):
        i, _ = self._find(key)
        if i is None:
            return False
        # A tombstone, not EMPTY: later keys in the probe run must stay reachable.
        self.keys[i] = _DELETED
        self.vals[i] = None
        self.live -= 1
        return True

    def _resize(self):
        old_keys, old_vals = self.keys, self.vals
        n = len(old_keys) * 2
        self.keys = [_EMPTY] * n
        self.vals = [None] * n
        self.used = 0
        self.live = 0
        for k, v in zip(old_keys, old_vals):
            if k is not _EMPTY and k is not _DELETED:
                self.put(k, v)


# ---------- 3. A simple string hash (polynomial, FNV-1a style) ----------

def fnv1a(text):
    h = 2166136261
    for byte in text.encode("utf-8"):
        h ^= byte
        # Multiply by the FNV prime and keep 32 bits.
        h = (h * 16777619) & 0xFFFFFFFF
    return h


def bad_hash(text):
    return len(text)


# Count how many slots are used when hashing words into 16 slots.
def spread(words, hash_fn, slots=16):
    return len({hash_fn(w) % slots for w in words})


# ---------- 4. Interview use: group anagrams (LeetCode 49) ----------

def group_anagrams(words):
    groups = {}
    for w in words:
        # Words with the same sorted letters are anagrams. A tuple/str is hashable.
        key = "".join(sorted(w))
        groups.setdefault(key, []).append(w)
    return list(groups.values())


# ---------- 5. __hash__ and __eq__ ----------

class Point:
    def __init__(self, x, y):
        self.x = x
        self.y = y

    # Equal points must have equal hashes.
    def __eq__(self, other):
        return isinstance(other, Point) and (self.x, self.y) == (other.x, other.y)

    def __hash__(self):
        return hash((self.x, self.y))


class OnlyEq:
    def __eq__(self, other):
        return True


class Bad:
    # Broken on purpose: equal objects, different hashes.
    def __init__(self, v):
        self.v = v

    def __eq__(self, other):
        return self.v == other.v

    def __hash__(self):
        return id(self)


if __name__ == "__main__":
    for M in (ChainedMap, ProbingMap):
        m = M()
        for i in range(100):
            # i * 8 collides a lot in small tables
            m.put(i * 8, i)
        assert all(m.get(i * 8) == i for i in range(100))
        assert m.get(7) is None
        assert m.delete(16) is True and m.delete(16) is False
        assert m.get(16) is None
        # Still reachable after the delete
        assert m.get(24) == 3
        m.put(24, "new")
        assert m.get(24) == "new"
        m.put("str", 1)
        m.put(("a", 1), 2)
        assert m.get("str") == 1 and m.get(("a", 1)) == 2
    cm = ChainedMap()
    for i in range(100):
        cm.put(i, i)
    assert cm.resizes >= 5
    print("chained resizes for 100 keys:", cm.resizes, "buckets:", len(cm.buckets))

    # Tombstone test: a key behind a deleted key must stay findable.
    pm = ProbingMap(size=8)
    pm.put(1, "a")
    # 9 % 8 == 1, collides, sits in slot 2
    pm.put(9, "b")
    pm.delete(1)
    assert pm.get(9) == "b"

    # Hash spread: the length hash only uses a few slots.
    words = ["apple", "mango", "peach", "grape", "lemon", "melon", "olive", "berry"]
    assert spread(words, bad_hash) == 1
    assert spread(words, fnv1a) > 3
    assert fnv1a("a") == fnv1a("a") and fnv1a("a") != fnv1a("b")
    print("slots used: len-hash =", spread(words, bad_hash), "fnv1a =", spread(words, fnv1a))

    assert sorted(map(sorted, group_anagrams(["eat", "tea", "tan", "ate", "nat", "bat"]))) == \
        sorted(map(sorted, [["eat", "tea", "ate"], ["tan", "nat"], ["bat"]]))
    assert group_anagrams([]) == []

    # __hash__ / __eq__ rules.
    d = {Point(1, 2): "p"}
    assert d[Point(1, 2)] == "p"
    assert len({Point(1, 2), Point(1, 2), Point(2, 1)}) == 2
    # __eq__ without __hash__ -> unhashable
    assert OnlyEq.__hash__ is None
    try:
        {OnlyEq(): 1}
        raise AssertionError("should be unhashable")
    except TypeError:
        pass
    # Broken contract
    assert Bad(1) == Bad(1) and len({Bad(1), Bad(1)}) == 2
    try:
        {[1, 2]: "x"}
        raise AssertionError("list must be unhashable")
    except TypeError:
        pass
    assert {1: "a"}[True] == "a" and hash(1) == hash(1.0) == hash(True)
    assert [hash(i) for i in range(4)] == [0, 1, 2, 3]

    # Python dict: insertion order is kept, and the table grows in steps.
    sizes = []
    dd = {}
    for i in range(40):
        dd[i] = i
        sizes.append(sys.getsizeof(dd))
    assert list(dd) == list(range(40))
    assert sizes == sorted(sizes) and len(set(sizes)) >= 3
    print("dict size jumps (bytes):", sorted(set(sizes)))
    print("all ok")
```
Test run (pass):

```text
chained resizes for 100 keys: 5 buckets: 128
slots used: len-hash = 1 fnv1a = 5
dict size jumps (bytes): [224, 352, 632, 1168]
all ok
```


| Operation | Average | Worst | Space |
|---|---|---|---|
| get / put / delete | O(1) | O(n) | O(n) |
| resize | O(n), but rare, so O(1) amortized per insert | O(n) | O(n) extra while copying |

## 10. Worked example: probing with a tombstone

Table size 8, linear probing. Insert 1 (slot 1). Insert 9 (9 mod 8 = 1, slot 1 is taken, goes to slot 2). Delete 1.

- If slot 1 became EMPTY: `get(9)` starts at slot 1, sees EMPTY, and stops. It says "not found". Wrong.
- With a tombstone in slot 1: `get(9)` sees DELETED, keeps going, finds 9 in slot 2. Right.

The test in the code checks exactly this. CPython has the same rule ("Dummy slots cannot be made Unused again").

## 11. Worked example: the 2/3 limit in Python

Start size 8 gives 5 usable entries. The 6th key forces a grow. `GROWTH_RATE` is `used * 3`, so with 5 entries it asks for room for 15, which rounds up to the next power of two: 16 slots, 10 usable. The 11th key grows it again: 10 * 3 = 30 gives 32 slots, 21 usable. The 22nd key grows it again.

I checked this on Python 3.12.9 with `sys.getsizeof` while adding int keys. The size jumped when the 6th, 11th and 22nd key went in (224, 352, 632, 1168 bytes). The jump points match the source comments. The byte sizes are specific to this build, so do not memorize them.

## 12. Brute force, better, and the cost table

| Need | Brute force | Better with a hash table |
|---|---|---|
| Does x appear before? | Scan the list, O(n) per question | Set, O(1) average |
| Count each value | Nested loops, O(n^2) | Dict of counts, O(n) |
| Pair with sum k | All pairs, O(n^2) | Dict of value to index, O(n) |
| Group by key | Compare every pair of items, O(n^2) | Dict of key to list, O(n) |

| Table type | Insert / lookup / delete (average) | Worst case | Memory per item |
|---|---|---|---|
| Chaining | O(1) | O(n) (one long chain) | Item + pointer |
| Open addressing | O(1) | O(n) (long probe run) | Item only, but the table must stay under full |
| Resize | O(n) once in a while | O(n) | Old and new tables live together for a moment |

## 13. Common mistakes

1. Changing a key after using it in a dict or set (a mutable key).
2. Using a list as a key. Use a tuple.
3. Defining `__eq__` without `__hash__`, or `__hash__` that uses fields that `__eq__` ignores (or the other way round).
4. Using `hash()` values as stable IDs. Strings hash differently on each run.
5. Assuming O(1) in the worst case. Say "O(1) on average".
6. Mutating a dict while looping over it (`RuntimeError: dictionary changed size during iteration`).
7. Deleting in open addressing without a tombstone.
8. Using `dict.get` and checking truthiness, so a stored `0` looks like missing. Test `is None` or use `in`.
9. Using a hash set when the problem wants an array (the pack's B4: "array-based solution wanted, not a hash set").

## 14. How it shows up in the interview

| Question file | Connection |
|---|---|
| [B10 LRU cache](../example-questions/B10-lru-cache.md) | Hash map for O(1) lookup + doubly linked list for order ([06](06-linked-lists.md)). Use the dict here only for key to node |
| [B18 snapshot array](../example-questions/B18-snapshot-array.md) | Per-index map from snapshot id to value, plus binary search |
| [B04 random 1 to N no repeat](../example-questions/B04-random-1-to-n-no-repeat.md) | The pack says an array-based solution is wanted, not a hash set. Know why a hash set costs memory. The lesson to use is [12](12-math-and-randomness.md); hashing is the thing to avoid here |
| [D04 leaderboard](../example-questions/D04-leaderboard.md) | Map from player to score, plus an ordered view ([08](08-heaps-and-priority-queues.md)) |
| [D06 template variable expansion](../example-questions/D06-template-variable-expansion.md) | Dict of variable name to text, then DFS with a stack of names to catch cycles (read from the D06 file). See [17](17-graphs-bfs-dfs.md) |
| [D05 directory tree sizes](../example-questions/D05-directory-tree-sizes.md) | Tree walk that sums sizes (read from the D05 file). The dict part is small. See [14](14-trees-and-bst.md) and [17](17-graphs-bfs-dfs.md) |
| [T04 3Sum and 4Sum](../example-questions/T04-3sum-and-4sum.md) | Hash set approach vs sort + pointers |
| [F03 distribute elements into two arrays II](../example-questions/F03-distribute-elements-two-arrays-ii.md) | A dict from value to rank after sorting the distinct values (the pack lists LC 3072) |
| [G06 hash table from scratch](../example-questions/G06-hash-table-from-scratch.md) | Build chaining and open addressing yourself, with resize and tombstones. Same code as section 9 |
| System Coding S00 | [Request counter by IP and time window](../../system-coding/example-questions/S00-request-counter-by-ip-time-window.md): a dict of IP to counts, then made thread-safe |

## 15. Follow-ups with spoken answers

The Rubrik doc names "hash functions" on its own line. Expect these three after the basic table works. The script below runs all three.

```python
import subprocess
import sys
from bisect import bisect_left, insort


# ---------- 1. Hash flooding: many keys with the same hash ----------

eq_calls = 0


class Collide:
    def __init__(self, v):
        self.v = v

    # Every key lands in the same slot, like an attacker would arrange.
    def __hash__(self):
        return 1

    def __eq__(self, other):
        global eq_calls
        eq_calls += 1
        return self.v == other.v


def eq_calls_for(n):
    global eq_calls
    eq_calls = 0
    d = {}
    for i in range(n):
        d[Collide(i)] = i
    return eq_calls


# ---------- 2. Python str hashes change between runs ----------

def str_hash_in_new_process(seed):
    code = "print(hash('rubrik'))"
    out = subprocess.run(
        [sys.executable, "-c", code],
        env={"PYTHONHASHSEED": str(seed)},
        capture_output=True, text=True, check=True,
    )
    return int(out.stdout)


# ---------- 3. Consistent hashing with a sorted ring ----------

class Ring:
    def __init__(self, nodes, points=50):
        self.points = points
        # ring is a sorted list of (position, node name).
        self.ring = []
        for n in nodes:
            self.add(n)

    # Use a fixed hash so results do not change between runs (FNV-1a, 32 bit).
    @staticmethod
    def h(text):
        x = 2166136261
        for b in text.encode():
            x = ((x ^ b) * 16777619) & 0xFFFFFFFF
        return x

    def add(self, node):
        # Many points per node ("virtual nodes") spread the load more evenly.
        for i in range(self.points):
            insort(self.ring, (self.h(f"{node}#{i}"), node))

    def owner(self, key):
        # The first point clockwise from the key's hash. Wrap to index 0 at the end.
        i = bisect_left(self.ring, (self.h(key), ""))
        return self.ring[i % len(self.ring)][1]


if __name__ == "__main__":
    small, big = eq_calls_for(100), eq_calls_for(200)
    # Doubling n should roughly quadruple the comparisons: O(n^2) in total.
    assert big > 3 * small
    print("eq calls for 100 keys:", small, "for 200 keys:", big)

    # hash(-1) is -2 in CPython, because -1 is reserved as an error code in C.
    assert hash(-1) == hash(-2) == -2
    # It is harmless: == still tells -1 and -2 apart, so both keys can live in one dict.
    d = {-1: "a", -2: "b"}
    assert d[-1] == "a" and d[-2] == "b"
    print("hash(-1), hash(-2):", hash(-1), hash(-2))

    a = str_hash_in_new_process(1)
    b = str_hash_in_new_process(2)
    c = str_hash_in_new_process(1)
    assert a != b and a == c
    print("hash('rubrik') seed 1 vs 2 differ:", a != b, "| same seed repeats:", a == c)

    keys = [f"user{i}" for i in range(2000)]
    ring3 = Ring(["n1", "n2", "n3"])
    before = {k: ring3.owner(k) for k in keys}
    ring4 = Ring(["n1", "n2", "n3", "n4"])
    after = {k: ring4.owner(k) for k in keys}
    moved = sum(1 for k in keys if before[k] != after[k])
    # Plain "hash % 3" to "hash % 4" would move about 3 in 4 keys. The ring moves about 1 in 4.
    mod_moved = sum(1 for k in keys if Ring.h(k) % 3 != Ring.h(k) % 4)
    assert moved < mod_moved and moved < 0.5 * len(keys)
    # Every key that moved went to the new node, nothing shuffled between old nodes.
    assert all(after[k] == "n4" for k in keys if before[k] != after[k])
    print("keys moved when adding a node: ring =", moved, "| hash mod N =", mod_moved, "of", len(keys))
    print("all ok")
```
Test run (pass):

```text
eq calls for 100 keys: 4950 for 200 keys: 19900
hash(-1), hash(-2): -2 -2
hash('rubrik') seed 1 vs 2 differ: True | same seed repeats: True
keys moved when adding a node: ring = 477 | hash mod N = 1488 of 2000
all ok
```


Spoken answers:

| Question | Answer |
|---|---|
| What is hash flooding? | "An attacker picks many keys with the same hash. All of them land in one slot, so each insert compares against every earlier key. That turns O(1) into O(n), and n inserts into O(n^2). The script shows the comparisons going up about four times when n doubles." |
| How does Python protect against it? | "Python salts the hash of `str` and `bytes` with a random value at start. The value is stable inside one run and changes between runs, so an attacker cannot know it. `PYTHONHASHSEED` can fix it for tests. Ints are not salted." (Python docs, data model, `object.__hash__`.) |
| Why is `hash(-1) == hash(-2)` fine? | "CPython uses -1 as an error code from the C hash function, so it turns a -1 result into -2. Two keys with the same hash are only a collision. The dict then uses `==` and tells them apart." [Reason from my knowledge of CPython; the script only checks the values, not the reason.] |
| What is consistent hashing? | "Keys and servers are placed on a ring by hash. A key belongs to the first server clockwise from it. When I add a server, only the keys between it and the server before it move, about 1/N of all keys. With `hash % N`, changing N moves almost every key. I use many virtual points per server so the load is even." |
| When do I use it? | "When keys sit on many machines, such as a cache cluster or sharded storage, and servers come and go." |

## 16. Practice problems

Numbers checked in doocs/leetcode.

1. LeetCode 1 Two Sum.
2. LeetCode 49 Group Anagrams.
3. LeetCode 128 Longest Consecutive Sequence (set, start only at run starts).
4. LeetCode 560 Subarray Sum Equals K ([04](04-prefix-sums-and-difference-arrays.md)).
5. LeetCode 347 Top K Frequent Elements (count, then heap, see [08](08-heaps-and-priority-queues.md)).
6. LeetCode 146 LRU Cache.
7. LeetCode 355 Design Twitter (maps plus a heap merge).
8. Build `ProbingMap` with quadratic probing and compare the longest probe run with linear probing.

## 17. Say it like this

> "A hash table turns the key into a number with a hash function, then uses the number modulo the table size as the slot. Lookup is O(1) on average.
> Two keys can share a slot, which is a collision. Chaining keeps a list per slot. Open addressing, which Python's dict uses, probes to another slot in the same array. With open addressing, a delete must leave a tombstone, or later keys in the probe run become unreachable.
> The load factor is items divided by slots. When it passes a limit, about two-thirds in CPython, the table doubles and re-inserts every key. That is O(n) once in a while, so inserts are O(1) amortized.
> The rule for custom keys: if two objects are equal, their hashes must be equal. So I define `__eq__` and `__hash__` together, from the same fields, and the key must not change after I insert it."

## Sources

- CPython 3.12 `Objects/dictobject.c`, opened via raw.githubusercontent.com (python/cpython, branch 3.12): the header comments on `PyDictKeysObject`, `USABLE_FRACTION`, `GROWTH_RATE`, `PyDict_MINSIZE`, slot kinds, and the collision-resolution comment ([file on GitHub](https://github.com/python/cpython/blob/3.12/Objects/dictobject.c)).
- Python language reference, [data model: `object.__hash__`](https://docs.python.org/3/reference/datamodel.html#object.__hash__): the equal-hash rule, `__eq__` without `__hash__`, mutable keys, and salted `str`/`bytes` hashes.
- Chaining vs open addressing, probing styles, FNV-1a: standard textbook knowledge (CLRS ch. 11). Not re-opened. The FNV constants (2166136261, 16777619) are from my memory; the script only needs them to spread values, and it checks that.
- [doocs/leetcode](https://github.com/doocs/leetcode) folder names for LeetCode numbers.
