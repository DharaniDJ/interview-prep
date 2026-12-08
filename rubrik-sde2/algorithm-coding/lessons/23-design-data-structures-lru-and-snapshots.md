# Lesson 23: Design Data Structures (LRU, Snapshot Array, Circular Queue, Iterators)

Previous: [22](22-segment-tree-and-fenwick-tree.md). Next: [Index](00-index.md).

The pack's DSA bank lists LRU Cache (B10, LC 146), Snapshot Array (B18, LC 1146) and, in the later set, Design Circular Queue (T10). In the system-coding set it lists a snapshot map (A17) and a circular-buffer style problem (A16). This lesson teaches the **idea**. The full solutions and follow-ups live in the question files. One problem lives in one file.

## 1. The idea in plain words

A "design a data structure" question gives you a class with a few methods and a speed target, such as O(1) `get` and `put`. You pick the **building blocks** so every method meets the target.

The method: for each method, ask "what is the slowest step?" Then add one helper structure to fix that step.

| Need | Helper |
|---|---|
| Find by key in O(1) | dict |
| Remove from the middle in O(1) | doubly linked list (you already hold the node) |
| Know the oldest or newest in O(1) | linked list ends, or deque |
| Find "last change at or before time t" | sorted list plus `bisect` |
| Fixed memory, reuse slots | array with head index and size, wrap with `%` |
| Walk lazily over a nested thing | stack of iterators |

### Real-life analogy
- LRU: a pile of books on a desk. When you read a book you put it on top. When the desk is full, you remove the one at the bottom. A dict is the index card that says where each book sits, so you do not search the pile.
- Snapshot array: a photo album of a whiteboard. You do not copy the whole board for each photo. You only write down what changed since the last photo.
- Circular queue: a round sushi belt with a fixed number of plates. The "front" marker moves around. Space is reused.

## 2. Diagram

```
LRU  (head = oldest, tail = newest)

 dict:  {1: n1, 2: n2, 3: n3}
 list:  [head] <-> n1 <-> n2 <-> n3 <-> [tail]
                   ^ evict this          ^ newest, put and get go here

Snapshot array  (only changes are stored, per index)

 index 0: [(snap 0, 5), (snap 1, 6)]
 get(0, snap_id=0) -> bisect to the last entry with snap <= 0 -> 5

Circular queue, capacity 4
 buf:  [ 5 | 6 | _ | 4 ]     head=3, size=3
 next enqueue goes to (head + size) % cap = (3+3)%4 = 2
```

## 3. Signals in a problem

| You read | Think |
|---|---|
| "O(1) get and put", "evict the least recently used" | dict + doubly linked list (or `OrderedDict`; ask if allowed) |
| "take snapshots, read an old version" | store only changes, binary search by snapshot id |
| "fixed size", "reuse space", "ring" | circular buffer |
| "iterator", "next and hasNext", "flatten" | keep state in the object; advance lazily |
| "at a time t what was the value" | per-key sorted history + bisect |
| "implement it without library help" | build the list yourself |

## 4. Template code

All in one script: `LRUCache`, `SnapshotArray`, `CircularQueue`, `NestedIterator`, `TimeMap` (the exact LeetCode form of "hash map plus binary search") and `TTLCache` (LRU with expiry; time is passed in, so the test needs no sleep). The solutions here are the clean base. The question files carry the full follow-ups. Random tests compare LRU with `OrderedDict`, the snapshot array with a list of copies, and `TimeMap` with a log scan.

```python
import random
from bisect import bisect_right
from collections import OrderedDict


# LRU cache: dict for O(1) lookup, doubly linked list for O(1) order changes
class Node:
    __slots__ = ("key", "val", "prev", "next")

    def __init__(self, key=0, val=0):
        self.key, self.val = key, val
        self.prev = self.next = None


class LRUCache:
    def __init__(self, capacity):
        self.cap = capacity
        self.map = {}
        # sentinels: head.next is the oldest, tail.prev is the newest
        self.head, self.tail = Node(), Node()
        self.head.next, self.tail.prev = self.tail, self.head

    def _remove(self, n):
        n.prev.next, n.next.prev = n.next, n.prev

    def _push_back(self, n):
        last = self.tail.prev
        last.next = n
        n.prev, n.next = last, self.tail
        self.tail.prev = n

    def get(self, key):
        if key not in self.map:
            return -1
        n = self.map[key]
        # touched: move to the newest end
        self._remove(n)
        self._push_back(n)
        return n.val

    def put(self, key, val):
        if key in self.map:
            self._remove(self.map[key])
        elif len(self.map) == self.cap:
            oldest = self.head.next
            self._remove(oldest)
            del self.map[oldest.key]
        n = Node(key, val)
        self.map[key] = n
        self._push_back(n)


# Snapshot array: store only changes, as (snap_id, value) lists per index
class SnapshotArray:
    def __init__(self, length):
        self.hist = [[(0, 0)] for _ in range(length)]
        self.snap_id = 0

    def set(self, i, val):
        h = self.hist[i]
        # same snapshot window: overwrite instead of append
        if h[-1][0] == self.snap_id:
            h[-1] = (self.snap_id, val)
        else:
            h.append((self.snap_id, val))

    def snap(self):
        self.snap_id += 1
        return self.snap_id - 1

    def get(self, i, snap_id):
        h = self.hist[i]
        # last change with id <= snap_id
        k = bisect_right(h, (snap_id, float("inf"))) - 1
        return h[k][1]


# Circular queue on a fixed list: head index + size, wrap with modulo
class CircularQueue:
    def __init__(self, k):
        self.buf = [None] * k
        self.head = 0
        self.size = 0

    def enqueue(self, x):
        if self.size == len(self.buf):
            return False
        self.buf[(self.head + self.size) % len(self.buf)] = x
        self.size += 1
        return True

    def dequeue(self):
        if self.size == 0:
            return False
        self.head = (self.head + 1) % len(self.buf)
        self.size -= 1
        return True

    def front(self):
        return self.buf[self.head] if self.size else -1


# Iterator design: flatten nested lists lazily with a stack of iterators
class NestedIterator:
    def __init__(self, nested):
        self.stack = [iter(nested)]
        self.nxt = None
        self._advance()

    # find the next int and keep it in self.nxt (None when finished)
    def _advance(self):
        self.nxt = None
        while self.stack:
            try:
                x = next(self.stack[-1])
            except StopIteration:
                self.stack.pop()
                continue
            if isinstance(x, list):
                self.stack.append(iter(x))
            else:
                self.nxt = x
                return

    def has_next(self):
        return self.nxt is not None

    def next(self):
        x = self.nxt
        self._advance()
        return x


# TimeMap (LeetCode-style): set(key, value, t) with growing t, get(key, t) = latest value with time <= t
class TimeMap:
    def __init__(self):
        self.times = {}
        self.vals = {}

    def set(self, key, value, t):
        self.times.setdefault(key, []).append(t)
        self.vals.setdefault(key, []).append(value)

    def get(self, key, t):
        ts = self.times.get(key)
        if not ts:
            return ""
        i = bisect_right(ts, t) - 1
        return self.vals[key][i] if i >= 0 else ""


# LRU with TTL (follow-up): time is passed in, so the test needs no sleep.
# An expired key is removed when it is read (lazy expiry).
class TTLCache(LRUCache):
    def __init__(self, capacity, ttl):
        super().__init__(capacity)
        self.ttl = ttl
        self.expiry = {}

    def put_at(self, key, val, now):
        if key not in self.map and len(self.map) == self.cap:
            self.expiry.pop(self.head.next.key, None)
        self.put(key, val)
        self.expiry[key] = now + self.ttl

    def get_at(self, key, now):
        if key in self.map and self.expiry[key] <= now:
            self._remove(self.map.pop(key))
            del self.expiry[key]
            return -1
        return self.get(key)


if __name__ == "__main__":
    c = LRUCache(2)
    c.put(1, 1)
    c.put(2, 2)
    assert c.get(1) == 1
    c.put(3, 3)
    assert c.get(2) == -1
    c.put(4, 4)
    assert c.get(1) == -1 and c.get(3) == 3 and c.get(4) == 4
    s = SnapshotArray(3)
    s.set(0, 5)
    assert s.snap() == 0
    s.set(0, 6)
    assert s.get(0, 0) == 5 and s.snap() == 1 and s.get(0, 1) == 6
    assert s.get(2, 1) == 0
    q = CircularQueue(3)
    assert q.enqueue(1) and q.enqueue(2) and q.enqueue(3) and not q.enqueue(4)
    assert q.dequeue() and q.enqueue(4) and q.front() == 2
    it = NestedIterator([1, [4, [6]], [], 7])
    out = []
    while it.has_next():
        out.append(it.next())
    assert out == [1, 4, 6, 7]
    tm = TimeMap()
    tm.set("a", "x", 1)
    tm.set("a", "y", 4)
    assert tm.get("a", 3) == "x" and tm.get("a", 4) == "y" and tm.get("a", 0) == "" and tm.get("b", 9) == ""
    tc = TTLCache(2, 10)
    tc.put_at(1, "a", 0)
    assert tc.get_at(1, 5) == "a" and tc.get_at(1, 10) == -1 and tc.get_at(1, 11) == -1
    # random checks against simple models
    random.seed(23)
    for _ in range(300):
        cap = random.randint(1, 4)
        lru, ref = LRUCache(cap), OrderedDict()
        for _ in range(40):
            k = random.randint(0, 5)
            if random.random() < 0.5:
                v = random.randint(0, 99)
                lru.put(k, v)
                ref[k] = v
                ref.move_to_end(k)
                if len(ref) > cap:
                    ref.popitem(last=False)
            else:
                got = lru.get(k)
                if k in ref:
                    ref.move_to_end(k)
                assert got == ref.get(k, -1)
        n = random.randint(1, 4)
        sa, hist, cur = SnapshotArray(n), [], [0] * n
        for _ in range(30):
            r = random.random()
            if r < 0.4:
                i, v = random.randrange(n), random.randint(0, 9)
                sa.set(i, v)
                cur[i] = v
            elif r < 0.6:
                assert sa.snap() == len(hist)
                hist.append(cur[:])
            elif hist:
                sid, i = random.randrange(len(hist)), random.randrange(n)
                assert sa.get(i, sid) == hist[sid][i]
        m, log, now = TimeMap(), [], 0
        for _ in range(30):
            now += random.randint(0, 2)
            k = random.choice("ab")
            if random.random() < 0.5:
                m.set(k, str(now) + k, now)
                log.append((k, now, str(now) + k))
            else:
                qt = random.randint(0, now + 1)
                want = [v for kk, tt, v in log if kk == k and tt <= qt]
                assert m.get(k, qt) == (want[-1] if want else "")
    print("LRU: get(2) after evict =", c.get(2), "| get(3) =", c.get(3))
    print("snapshot: get(0, snap 0) =", s.get(0, 0), "| get(0, snap 1) =", s.get(0, 1))
    print("circular queue front =", q.front(), "| nested iterator =", out, "| TimeMap get('a',3) =", tm.get("a", 3))
    print("design structures: all asserts passed")
```

### Test run

```text
LRU: get(2) after evict = -1 | get(3) = 3
snapshot: get(0, snap 0) = 5 | get(0, snap 1) = 6
circular queue front = 2 | nested iterator = [1, 4, 6, 7] | TimeMap get('a',3) = x
design structures: all asserts passed
```

Exit code: 0

## 5. Brute force, then thought process, then better approach

**LRU brute force:** keep a list of keys in use order. `get` finds the key in O(n) and moves it to the end in O(n).

**Thought process:** two jobs. (1) find a key fast: a dict. (2) move a key to "newest" and drop "oldest" fast: a linked list, because removing from the middle is O(1) if you hold the node. The dict value is the node itself. Sentinel head and tail nodes remove the "empty list" and "single node" special cases.

**Better approach:** dict + doubly linked list. Every method is O(1).

**Snapshot brute force:** copy the whole array at each `snap()`. O(n) time and space per snapshot.
**Better:** per index, store `(snap_id, value)` only when it changes. `get` uses `bisect_right`: O(log s) where s is the number of changes at that index.

**Circular queue:** keep `head` and `size`. Do not track `tail` separately. `(head + size) % cap` is the next free slot. This avoids the "full vs empty" confusion that two pointers cause.

## 6. Complexity

| Structure | Operation | Time | Space |
|---|---|---|---|
| LRU | get, put | O(1) | O(capacity) |
| Snapshot array | set | O(1) | O(changes) |
| Snapshot array | snap | O(1) | O(1) |
| Snapshot array | get | O(log changes at that index) | |
| Circular queue | enqueue, dequeue, front | O(1) | O(k) |
| Nested iterator | next, has_next | amortized O(1) | O(depth) |

## 7. Worked examples with dry runs

**LRU with capacity 2** (the asserts in the script):

| Call | dict keys (old to new) | Result |
|---|---|---|
| put(1,1) | 1 | |
| put(2,2) | 1, 2 | |
| get(1) | 2, 1 | 1 |
| put(3,3) | cap full: evict oldest (2). Keys 1, 3 | |
| get(2) | 1, 3 | -1 |
| put(4,4) | evict oldest (1). Keys 3, 4 | |
| get(1) | 3, 4 | -1 |
| get(3) | 4, 3 | 3 |

**Snapshot array.** `set(0,5)`, `snap()` returns 0, `set(0,6)`, `get(0,0)`.
- hist[0] = [(0,0)] at the start (initial value 0 at snap id 0).
- `set(0,5)` with snap_id 0: the last entry has id 0, so overwrite: [(0,5)].
- `snap()`: returns 0, snap_id becomes 1.
- `set(0,6)`: last entry id 0 is not 1, so append: [(0,5),(1,6)].
- `get(0,0)`: `bisect_right(h, (0, inf)) - 1` = index 0, value 5. Right.
- `snap()` returns 1. `get(0,1)`: last entry with id <= 1 is (1,6). Value 6.

**Circular queue, k = 3.** Enqueue 1,2,3: buf [1,2,3], head 0, size 3. Enqueue 4 fails (full). Dequeue: head 1, size 2. Enqueue 4: slot (1+2)%3 = 0. buf [4,2,3]. Front is buf[1] = 2.

**Iterator.** `[1,[4,[6]],[],7]`. The stack starts with iter(outer). Read 1: found. Next read gives list [4,[6]]: push its iterator. Read 4: found. Read [6]: push. Read 6. Inner iterators end and are popped. The empty list `[]` is pushed and popped with no value. Then 7. Output 1,4,6,7. The tricky bit is that `has_next` must look ahead past empty lists, so `_advance` runs after every `next`.

## 8. Common mistakes

- LRU: forgetting to update recency on `get`. Or on `put` of an existing key.
- LRU: evicting after inserting. With capacity 0 or 1 this breaks. Evict before the insert, as the script does.
- LRU: forgetting to delete the evicted key from the dict. The dict and list must agree.
- Linked list: no sentinels, so you write `if node.prev is None` everywhere.
- Snapshot: `get` before the first change at that index. The initial `(0, 0)` entry covers it.
- Snapshot: the same snapshot window gets two sets on one index. Overwrite, do not append, or the list grows.
- Circular queue: using both `head == tail` for empty and for full. Use `size`.
- Iterator: computing the next value in `next()` instead of looking ahead. `has_next()` is then wrong on empty nested lists.
- Python `collections.OrderedDict` makes LRU short. Ask if it is allowed. Many interviewers want the manual list.
- Thread safety: if the interviewer asks, one lock around every method is correct. The GIL does not make a multi-step update (dict change plus list change) atomic, so the lock must cover both. I did not write a threaded version here. Solve single-threaded first, as the rules say. Ask which classes are allowed.

## 9. How it shows up in the interview

- [B10-lru-cache](../example-questions/B10-lru-cache.md): the full problem and follow-ups. The pack says "doubly-linked list + hash map, O(1) get/put".
- [B18-snapshot-array](../example-questions/B18-snapshot-array.md): the pack lists it as LC 1146 (secondary). It points to the system-coding version for the map variant.
- [A17-snapshot-map](../../system-coding/example-questions/A17-snapshot-map.md): the system-coding snapshot map, with threads.
- [T10-design-circular-queue](../example-questions/T10-design-circular-queue.md): the circular queue, with the full follow-ups.
- [D04-leaderboard](../example-questions/D04-leaderboard.md): add_score, get_rank, top_k. A Fenwick tree over scores gives the rank in O(log n) (lesson 22). The lesson on heaps (08) covers top_k.
- [A16-two-queues-one-array](../../system-coding/example-questions/A16-two-queues-one-array.md): the circular idea, harder.
- [T09-design-memory-allocator](../example-questions/T09-design-memory-allocator.md) and [A18-thread-safe-memory-allocator](../../system-coding/example-questions/A18-thread-safe-memory-allocator.md): another design question with the same "pick the helper structure" method.

## 10. Practice problems

1. LRU cache (B10), then LFU as a stretch.
2. Snapshot array (B18).
3. Design circular queue and circular deque (T10).
4. Flatten nested list iterator (script).
5. Peeking iterator: add `peek()` to any iterator.
6. Time-based key-value store: `set(key, value, t)` and `get(key, t)` with bisect.
7. Min stack: `get_min` in O(1).
8. Insert, delete, get random in O(1) (list + dict of positions).

## 11. Say it like this

> "I need get and put in O(1). A dict finds the key fast. But I also need to move a key to 'newest' and drop the 'oldest' fast. A doubly linked list does that in O(1) if I already hold the node. So the dict maps a key to its node. I use two sentinel nodes so there are no empty-list cases. On get I move the node to the tail. On put I evict the node after the head if I am full. I will first write it single-threaded. If you want it thread-safe, I would put one lock around each method, because the dict and the list change together."

## 12. Follow-ups

**Q: Make the LRU thread-safe.**
A: I put one lock around every method, because `get` and `put` each change the dict and the list together. The GIL does not make two steps like that atomic. The lock guards both structures. I use `with lock:` so it is always released. A lock per key does not work, because the order list is shared. I would ask which classes I may use. I did not write threaded code in this lesson.

**Q: Add expiry (TTL).**
A: I store an expiry time with each key. On `get`, if the time has passed, I remove the key and return -1 (lazy expiry). Memory for keys nobody reads stays until the LRU evicts them, so for a strict limit I add a min-heap of expiry times. The script has `TTLCache`.

**Q: Why is the list doubly linked?**
A: To remove a node from the middle in O(1), I need its previous node. With a singly linked list I would have to walk from the head to find it.

**Q: What if there are millions of snapshots with few changes?**
A: My snapshot array stores only changes, so memory grows with the number of `set` calls, not with the number of snapshots. `snap` is O(1). `get` is a binary search over the changes at one index.

## 13. Sources

- Pack DSA bank: B10 (LC 146 LRU), B18 (LC 1146 snapshot array), T10 (circular queue), D4 (leaderboard). The Rubrik doc names no design question; this lesson follows the pack.
- Standard algorithms knowledge. Each script was run (see "Test run").
