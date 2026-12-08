# G06. Hash Table From Scratch

> Source: Rubrik interview doc, topic "Hash tables and hash functions". LeetCode shape: LC 706 "Design HashMap" (number and title checked in the doocs/leetcode GitHub folder listing; I did not open the LeetCode page). Difficulty: not rated in the pack [GUESS: easy to medium].
> Theory: [lesson 05](../lessons/05-hash-tables-and-hash-functions.md). Related: [B10](B10-lru-cache.md), [lesson 23](../lessons/23-design-data-structures-lru-and-snapshots.md). Back to [index](00-index.md).

## 1. The prompt (my words)

Build a map without using `dict` or `set` for the table itself. It supports:

- `put(key, value)`: add or replace.
- `get(key, default)`: return the value or the default.
- `remove(key)`: delete the key and return whether it existed.

Lookups should be O(1) on average. The table must grow when it gets full. Show two ways to handle collisions: chaining and open addressing.

## 2. What the interviewer tests

- Can you map a key to a slot with `hash(key) % capacity`?
- Do you handle collisions correctly?
- Do you resize at a load factor and re-insert all keys?
- Do you know why delete in open addressing needs a tombstone?
- Can you say what a bad hash function does?

## 3. Clarifying questions

| Question | Default answer I assume |
|---|---|
| Key types? | Any hashable. I use Python's `hash()`. |
| Can I use `hash()`? | Ask. If not, I write a polynomial string hash (follow-up). |
| Resize? | Yes, double at a load factor limit. |
| Shrink on delete? | No. |
| Thread-safe? | No. |
| Order of iteration? | Not required. |

## 4. Assumptions

- Keys are hashable, equal keys have equal hashes.
- Single thread.
- Load factor = items / slots.

## 5. Brute force

A list of `[key, value]` pairs. Each call scans the list.

```python
class ListMap:
    """Brute force: a list of [key, value] pairs. Every call scans. O(n)."""

    def __init__(self):
        self.items = []

    def put(self, k, v):
        for pair in self.items:
            if pair[0] == k:
                pair[1] = v
                return
        self.items.append([k, v])

    def get(self, k, default=None):
        for pair in self.items:
            if pair[0] == k:
                return pair[1]
        return default

    def remove(self, k):
        for i, pair in enumerate(self.items):
            if pair[0] == k:
                self.items.pop(i)
                return True
        return False


if __name__ == "__main__":
    m = ListMap()
    m.put("a", 1)
    m.put("b", 2)
    m.put("a", 3)
    assert m.get("a") == 3 and m.get("z") is None and m.get("z", 0) == 0
    assert m.remove("b") and not m.remove("b")
    print("list map ok", m.items)
```

Test run:

```text
list map ok [['a', 3]]
```

Complexity: O(n) per call, O(n) space.

## 6. Thought process

| Step | Thought |
|---|---|
| 1 | Scanning is slow. I want to jump straight to where the key lives. |
| 2 | Use an array of `cap` slots. Slot = `hash(key) % cap`. |
| 3 | Two keys can land in one slot. This is a collision. Two common fixes. |
| 4 | **Chaining:** each slot holds a small list. Add to the list. |
| 5 | **Open addressing:** if the slot is taken, try the next one (linear probing). |
| 6 | When the table fills, lists get long or probes get long. So when load passes a limit, double the array and re-insert everything. The slot depends on `cap`, so I cannot just copy. |
| 7 | Delete in open addressing: do not set the slot to empty. A later key may have probed past it. Mark it with a tombstone instead. |

Picture: a hotel with numbered rooms. Your key picks a room number. If a room is taken, chaining adds a second bed in the room, and open addressing walks you to the next free room. A guest who left is not removed from the sign-in book (tombstone), or the next guest looking for a friend who checked in later would stop too early.

**Load factor limits.** I use 0.75 for chaining and 0.5 for probing. These are common choices. I do not claim they are best [GUESS]. Python's own `dict` uses open addressing with a different probe order and tuning. I did not read its source for this file.

**Tombstones count in the load.** If deleted slots do not count, a table full of tombstones and live keys has no empty slot, and a failed lookup would loop forever. So `used = live + tombstones` triggers the rebuild. The rebuild drops the tombstones.

**Hash function choice.** A good hash spreads keys evenly and is fast. A bad one (my demo returns 42 for every key) puts everything in one bucket, so every lookup is O(n). With ints 0 to 99, `hash(i) == i`, so they spread perfectly: that is why the chain length in my demo is 1. This is a nice case, not a typical one. Real data can cluster, for example keys that are all multiples of the table size.

## 7. Optimal code

```python
import random

# Marks a slot whose key was deleted. Probing must walk past it.
TOMB = object()


class ChainMap:
    """Separate chaining: each bucket is a small list of [key, value]."""

    def __init__(self, cap=8, max_load=0.75, hasher=hash):
        self.buckets = [[] for _ in range(cap)]
        self.size = 0
        self.max_load = max_load
        self.hasher = hasher
        self.resizes = 0

    def _bucket(self, k):
        # Python's % gives a non-negative index even for a negative hash.
        return self.buckets[self.hasher(k) % len(self.buckets)]

    def put(self, k, v):
        b = self._bucket(k)
        for pair in b:
            if pair[0] == k:
                pair[1] = v
                return
        b.append([k, v])
        self.size += 1
        if self.size / len(self.buckets) > self.max_load:
            self._grow()

    def get(self, k, default=None):
        for key, val in self._bucket(k):
            if key == k:
                return val
        return default

    def remove(self, k):
        b = self._bucket(k)
        for i, pair in enumerate(b):
            if pair[0] == k:
                b.pop(i)
                self.size -= 1
                return True
        return False

    def _grow(self):
        # Double the table and put every pair in its new bucket.
        old = self.buckets
        self.buckets = [[] for _ in range(len(old) * 2)]
        self.resizes += 1
        for b in old:
            for k, v in b:
                self.buckets[self.hasher(k) % len(self.buckets)].append([k, v])

    def longest_chain(self):
        return max(len(b) for b in self.buckets)


class ProbeMap:
    """Open addressing with linear probing and tombstones."""

    def __init__(self, cap=8, max_load=0.5):
        self.keys = [None] * cap
        self.vals = [None] * cap
        # live = real keys. used = live + tombstones (they still cost probes).
        self.live = 0
        self.used = 0
        self.max_load = max_load

    def _find(self, k):
        # Return (slot of k or -1, first free slot to insert into).
        cap = len(self.keys)
        i = hash(k) % cap
        first_tomb = -1
        for _ in range(cap):
            cur = self.keys[i]
            if cur is None:
                return -1, (first_tomb if first_tomb != -1 else i)
            if cur is TOMB:
                if first_tomb == -1:
                    first_tomb = i
            elif cur == k:
                return i, i
            i = (i + 1) % cap
        return -1, first_tomb

    def put(self, k, v):
        slot, free = self._find(k)
        if slot != -1:
            self.vals[slot] = v
            return
        if self.keys[free] is None:
            self.used += 1
        self.keys[free] = k
        self.vals[free] = v
        self.live += 1
        # Count tombstones in the load, or probes could loop through a full table.
        if self.used / len(self.keys) > self.max_load:
            self._rebuild(len(self.keys) * 2 if self.live / len(self.keys) > self.max_load / 2 else len(self.keys))

    def get(self, k, default=None):
        slot, _ = self._find(k)
        return default if slot == -1 else self.vals[slot]

    def remove(self, k):
        slot, _ = self._find(k)
        if slot == -1:
            return False
        # Do not set None: that would cut the probe chain of other keys.
        self.keys[slot] = TOMB
        self.vals[slot] = None
        self.live -= 1
        return True

    def _rebuild(self, new_cap):
        old_k, old_v = self.keys, self.vals
        self.keys = [None] * new_cap
        self.vals = [None] * new_cap
        self.live = self.used = 0
        for k, v in zip(old_k, old_v):
            if k is not None and k is not TOMB:
                self.put(k, v)


if __name__ == "__main__":
    for cls in (ChainMap, ProbeMap):
        m = cls()
        m.put("a", 1)
        m.put("b", 2)
        m.put("a", 3)
        assert m.get("a") == 3 and m.get("zz") is None and m.get("zz", 7) == 7
        assert m.remove("b") and not m.remove("b") and m.get("b") is None
        print(cls.__name__, "basic ok")
    # Tombstone: a key placed after a collision must stay findable after a delete.
    p = ProbeMap(cap=8)
    p.put(0, "x")
    p.put(8, "y")
    assert p.remove(0)
    assert p.get(8) == "y"
    print("tombstone keeps key 8 findable")
    # Resize: 100 keys. Chain map grows from 8 buckets.
    c = ChainMap()
    for i in range(100):
        c.put(i, i * i)
    assert all(c.get(i) == i * i for i in range(100))
    print("ChainMap buckets", len(c.buckets), "resizes", c.resizes, "longest chain", c.longest_chain())
    # Bad hash: everything lands in one bucket, so lookups are O(n).
    bad = ChainMap(hasher=lambda k: 42)
    for i in range(100):
        bad.put(i, i)
    print("bad hash longest chain", bad.longest_chain())
    assert bad.longest_chain() == 100
    # Random test against dict: put, get, remove.
    rng = random.Random(21)
    for cls in (ChainMap, ProbeMap):
        for _ in range(100):
            m, ref = cls(), {}
            for _ in range(200):
                k = rng.randint(0, 40)
                op = rng.random()
                if op < 0.5:
                    m.put(k, op)
                    ref[k] = op
                elif op < 0.75:
                    assert m.remove(k) == (k in ref)
                    ref.pop(k, None)
                else:
                    assert m.get(k) == ref.get(k)
            assert all(m.get(k) == v for k, v in ref.items())
        print(cls.__name__, "100 random runs match dict")
```

## 8. Dry run

`ProbeMap` with capacity 8. Python's `hash(0) = 0` and `hash(8) = 8` for ints (small ints hash to themselves in CPython; I rely on this as known behavior and did not print it).

| Step | Slot | Table (slots 0 to 3) |
|---|---|---|
| put(0, "x") | 0 % 8 = 0, free | [0, -, -, -] |
| put(8, "y") | 8 % 8 = 0, taken, probe slot 1, free | [0, 8, -, -] |
| remove(0) | find slot 0, set TOMB | [T, 8, -, -] |
| get(8) | slot 0 is a tombstone, keep probing, slot 1 matches | "y" |

If `remove` had set slot 0 to empty, `get(8)` would stop at slot 0 and say "not found". That is the bug tombstones prevent.

## 9. Tests and real output

In the script: basic put, get, remove for both maps, the tombstone case above, 100 keys causing 5 resizes in `ChainMap`, a bad hash demo, and for each map 100 random runs of 200 operations on keys 0 to 40 (put, remove, get) compared with a real `dict` after each step (seed 21).

Test run:

```text
ChainMap basic ok
ProbeMap basic ok
tombstone keeps key 8 findable
ChainMap buckets 256 resizes 5 longest chain 1
bad hash longest chain 100
ChainMap 100 random runs match dict
ProbeMap 100 random runs match dict
```

The final check in each run compares every key left in the `dict` with the map.

## 10. Complexity

| | put | get | remove | Space |
|---|---|---|---|---|
| List of pairs | O(n) | O(n) | O(n) | O(n) |
| Chaining, good hash | O(1) average, plus resize | O(1) average | O(1) average | O(n + cap) |
| Open addressing, good hash | O(1) average | O(1) average | O(1) average | O(cap) |
| Bad hash (all keys collide) | O(n) | O(n) | O(n) | same |

One resize costs O(n). With doubling, the cost spread over all puts is O(1) per put (amortized). I know this standard argument and did not measure it.

## 11. How to present it in 45 minutes

| Minutes | What I do and say |
|---|---|
| 0-5 | Ask section 3 questions. Ask if I may use `hash()`. |
| 5-10 | List brute force, O(n). |
| 10-15 | Explain slot = hash % cap, collisions, and the two fixes. Pick chaining first. |
| 15-27 | Write `ChainMap`: put, get, remove, `_grow`. |
| 27-33 | Test with 100 keys and a constant hash. |
| 33-42 | Explain or write `ProbeMap`, with tombstones. |
| 42-45 | Follow-ups. |

## 12. Follow-ups with spoken answers

**Chaining or open addressing?**
"Chaining is easier and is fine at a high load. Open addressing has no node objects and is friendlier to the CPU cache, but needs tombstones and a lower load factor. I would start with chaining in an interview."

**Why a prime or power-of-two capacity?**
"With `%` and a weak hash, a capacity that shares factors with the keys makes clusters. A prime capacity helps. A power of two allows a fast bit mask, but then the hash must mix the low bits well. I know this as general guidance and did not test it here."

**Write the hash function for a string.**
"A polynomial hash: start at some number, for each character do `h = h * 31 + ord(ch)`, and keep it in a fixed size with `& 0xFFFFFFFF`. The idea is that order matters, so 'ab' and 'ba' differ. Python's built-in `hash()` for strings is salted per process, so the value changes between runs." (The salting is documented behavior of Python; I did not re-open the docs for this file.)

**What is hash flooding?**
"An attacker picks many keys that collide, so lookups are O(n) and the server slows down. Defense: a random seed in the hash, as Python does for strings, or a tree in the bucket after a long chain."

**Why does the resize re-insert every key?**
"The slot depends on the capacity. A key at slot 3 of 8 may belong at slot 11 of 16."

**What about deleting with a lot of tombstones?**
"My `put` counts used slots including tombstones, so the table rebuilds and drops them. Without that, lookups slow down and may never end."

**Make it thread safe?**
"One lock around each call is the simple answer. Finer: a lock per bucket in chaining. Resize needs all locks. See the system coding folder for threads. I did not code it here."

## 13. Common mistakes

- Setting a deleted slot to empty in open addressing: later keys become unreachable.
- Not counting tombstones in the load: probe loops can run forever.
- Resizing by copying slots without re-hashing.
- Comparing hashes instead of keys. Equal hash does not mean equal key.
- A negative hash with `%` in other languages. Python's `%` is safe.
- Resizing before the insert in a way that loses the new key.
- Using a mutable key like a list.

## 14. Say it like this

"My slow idea is a list of pairs, O of n per call. I want to jump to the key. So I make an array of slots and use the hash of the key mod the size as the slot.

Two keys can share a slot. With chaining, each slot is a small list. With open addressing, I take the next free slot.

When the load factor passes a limit, like 0.75 for chaining, I double the array and re-insert every key, because the slot depends on the size. Doubling gives O of 1 amortized per put.

For delete in open addressing, I put a tombstone, not an empty mark. Otherwise a key that probed past this slot is lost. Tombstones count toward the load, and a rebuild clears them.

A bad hash puts every key in one bucket, and lookups become O of n. I tested both maps against a real dict on 100 random runs each."
