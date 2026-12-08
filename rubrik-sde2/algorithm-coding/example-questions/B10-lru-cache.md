# B10. LRU Cache

> Pack ID: B10, LC 146 (number as written in the pack; the pack asks for a doubly linked list plus hash map with O(1) get and put). I did not open LeetCode.
> Related: [design data structures lesson](../lessons/23-design-data-structures-lru-and-snapshots.md), [linked lists lesson](../lessons/06-linked-lists.md). Back to [index](00-index.md).

## 1. The prompt (my words)

Build a cache with a fixed size `capacity`.

- `get(key)` returns the value, or -1 if missing. It counts as a use.
- `put(key, value)` stores the value. It counts as a use. If the cache is full, first remove the **least recently used** key.

Both must run in O(1).

## 2. What the interviewer tests

- Do you know why one structure is not enough (dict has no order of use; list has slow moves)?
- Can you write a doubly linked list with no pointer bugs?
- Do you use dummy head and tail nodes?
- Can you talk about threads and `OrderedDict` as follow-ups?

## 3. Clarifying questions

| Question | Default answer I assume |
|---|---|
| Does `get` refresh recency? | Yes. |
| Does updating an existing key refresh it? | Yes. |
| Capacity 0? | Not allowed (capacity >= 1). |
| Keys and values? | Ints. |
| Thread-safe? | No for now. I will say how at the end. |
| May I use `OrderedDict`? | Ask. The pack wants a linked list, so I write my own first. |

## 4. Assumptions

- Single thread.
- A put on a full cache with a **new** key evicts one item.

## 5. Brute force

Keep a Python list of `[key, value]` pairs. Oldest is first. Every `get` and `put` scans the list and moves items.

```python
class LRUBrute:
    """List keeps order: oldest first. Every get/put costs O(n)."""

    def __init__(self, capacity: int):
        self.cap = capacity
        # Each item is a [key, value] pair. Last item is most recently used.
        self.items = []

    def get(self, key: int) -> int:
        for i, (k, v) in enumerate(self.items):
            if k == key:
                # Move to the end: list pop and append are O(n).
                self.items.append(self.items.pop(i))
                return v
        return -1

    def put(self, key: int, value: int) -> None:
        for i, (k, _) in enumerate(self.items):
            if k == key:
                self.items.pop(i)
                break
        else:
            if len(self.items) == self.cap:
                # Evict the oldest item at the front.
                self.items.pop(0)
        self.items.append([key, value])


if __name__ == "__main__":
    c = LRUBrute(2)
    c.put(1, 1)
    c.put(2, 2)
    assert c.get(1) == 1
    c.put(3, 3)
    assert c.get(2) == -1
    c.put(4, 4)
    assert c.get(1) == -1
    assert c.get(3) == 3
    assert c.get(4) == 4
    print("brute ok")
```

Test run:

```text
brute ok
```

Complexity: O(n) per call. Space O(capacity).

## 6. Thought process

| Need | Structure | Why |
|---|---|---|
| Find a key fast | dict `key -> node` | O(1) lookup |
| Know the order of use | doubly linked list | O(1) remove and insert if I hold the node |
| Find the oldest fast | the node before `tail` | no scan |

Picture: a stack of books. The top is the newest. When I read a book, I pull it out and put it on top. When the shelf is full, I throw away the bottom book. The dict is the index that tells me where each book is, so I never search.

Rules:

- Front (after `head`) is most recently used.
- The node before `tail` is least recently used.
- `_remove(node)` and `_add_front(node)` are the only two list moves.
- Dummy `head` and `tail` mean no `None` checks.

## 7. Optimal code

```python
class Node:
    __slots__ = ("key", "val", "prev", "next")

    def __init__(self, key=0, val=0):
        self.key = key
        self.val = val
        self.prev = None
        self.next = None


class LRUCache:
    def __init__(self, capacity: int):
        self.cap = capacity
        # key -> Node. Gives O(1) lookup.
        self.map = {}
        # Dummy head and tail so we never check for None at the ends.
        self.head = Node()
        self.tail = Node()
        self.head.next = self.tail
        self.tail.prev = self.head

    def _remove(self, node: Node) -> None:
        # Link the neighbours to each other.
        node.prev.next = node.next
        node.next.prev = node.prev

    def _add_front(self, node: Node) -> None:
        # Put node right after head: it is now the most recently used.
        node.prev = self.head
        node.next = self.head.next
        self.head.next.prev = node
        self.head.next = node

    def get(self, key: int) -> int:
        node = self.map.get(key)
        if node is None:
            return -1
        # Used now, so move it to the front.
        self._remove(node)
        self._add_front(node)
        return node.val

    def put(self, key: int, value: int) -> None:
        node = self.map.get(key)
        if node is not None:
            node.val = value
            self._remove(node)
            self._add_front(node)
            return
        if len(self.map) == self.cap:
            # The node just before tail is the least recently used.
            lru = self.tail.prev
            self._remove(lru)
            del self.map[lru.key]
        node = Node(key, value)
        self.map[key] = node
        self._add_front(node)


if __name__ == "__main__":
    c = LRUCache(2)
    c.put(1, 1)
    c.put(2, 2)
    assert c.get(1) == 1
    c.put(3, 3)
    assert c.get(2) == -1
    c.put(4, 4)
    assert c.get(1) == -1
    assert c.get(3) == 3
    assert c.get(4) == 4
    # Update existing key keeps size and refreshes recency.
    d = LRUCache(2)
    d.put(1, 1)
    d.put(2, 2)
    d.put(1, 10)
    d.put(3, 3)
    assert d.get(2) == -1 and d.get(1) == 10 and d.get(3) == 3
    # Capacity 1.
    e = LRUCache(1)
    e.put(1, 1)
    e.put(2, 2)
    assert e.get(1) == -1 and e.get(2) == 2
    # Random check against a simple list model.
    import random
    random.seed(7)
    model, fast = [], LRUCache(3)
    for _ in range(2000):
        k = random.randint(0, 5)
        if random.random() < 0.5:
            v = random.randint(0, 99)
            model = [p for p in model if p[0] != k]
            model.append((k, v))
            model = model[-3:]
            fast.put(k, v)
        else:
            exp = -1
            for p in model:
                if p[0] == k:
                    exp = p[1]
            if exp != -1:
                model = [p for p in model if p[0] != k] + [(k, exp)]
            assert fast.get(k) == exp
    print("opt ok")
```

### Follow-up: the same with `OrderedDict`

Only after I show the linked list. It does the same job in a few lines.

```python
from collections import OrderedDict


class LRUCache:
    def __init__(self, capacity: int):
        self.cap = capacity
        # OrderedDict remembers insertion order; the last item is the newest.
        self.d = OrderedDict()

    def get(self, key: int) -> int:
        if key not in self.d:
            return -1
        # O(1): move this key to the end.
        self.d.move_to_end(key)
        return self.d[key]

    def put(self, key: int, value: int) -> None:
        self.d[key] = value
        self.d.move_to_end(key)
        if len(self.d) > self.cap:
            # Drop the oldest item (front).
            self.d.popitem(last=False)


if __name__ == "__main__":
    c = LRUCache(2)
    c.put(1, 1)
    c.put(2, 2)
    assert c.get(1) == 1
    c.put(3, 3)
    assert c.get(2) == -1
    c.put(4, 4)
    assert c.get(1) == -1 and c.get(3) == 3 and c.get(4) == 4
    print("ordereddict ok")
```

## 8. Dry run (capacity 2)

| Call | List front to back (newest first) | Result |
|---|---|---|
| put(1,1) | 1 | |
| put(2,2) | 2, 1 | |
| get(1) | 1, 2 | 1 |
| put(3,3) | 3, 1 (2 evicted) | |
| get(2) | 3, 1 | -1 |
| put(4,4) | 4, 3 (1 evicted) | |
| get(1) | 4, 3 | -1 |
| get(3) | 3, 4 | 3 |
| get(4) | 4, 3 | 4 |

## 9. Tests and real output

Test run (linked list version):

```text
opt ok
```

Test run (`OrderedDict` version):

```text
ordereddict ok
```

Edge cases covered: update of an existing key refreshes recency, capacity 1, 2000 random operations checked against a list model.

## 10. Complexity

| | get | put | Space |
|---|---|---|---|
| List brute force | O(n) | O(n) | O(capacity) |
| Dict + doubly linked list | O(1) | O(1) | O(capacity) |

## 11. 45-minute plan

| Minutes | Do |
|---|---|
| 0-4 | Repeat prompt. Clarify (get refreshes, update refreshes). |
| 4-8 | Say list brute force and why it is O(n). |
| 8-14 | Draw dict + linked list with dummy head and tail. |
| 14-30 | Write Node, `_remove`, `_add_front`, `get`, `put`. |
| 30-38 | Dry run the 9 calls. Test capacity 1. |
| 38-45 | `OrderedDict`, threads, TTL follow-ups. |

## 12. Follow-ups (spoken)

- **Why a doubly linked list?** To remove a node in O(1) I need its `prev`. A singly linked list would need a scan.
- **Why store the key in the node?** When I evict the last node, I must delete its key from the dict.
- **Make it thread-safe.** One `threading.Lock` guards the dict and the list together. A `get` changes the list, so even reads need the lock. The GIL does not make "look up, unlink, relink" atomic. I would use `with self.lock:` in `get` and `put`. For more speed I would shard keys over several caches, each with its own lock. Ask the interviewer which thread classes are allowed.
- **Add expiry (TTL)?** Store an expiry time with each node. Check it on `get` (lazy delete). Use `time.monotonic`.
- **LFU cache in O(1)?** Keep one ordered dict per use count, a dict from key to its count, and a `min_freq` number. On each use, move the key from bucket `c` to bucket `c+1`. If bucket `min_freq` becomes empty, add 1 to `min_freq`. Evict the oldest key in bucket `min_freq`. A new key resets `min_freq` to 1. I would say it, not code it.

## 13. Common mistakes

- Forgetting to remove the evicted key from the dict.
- Updating the value on `put` but not moving the node to the front.
- Evicting before checking if the key already exists (a full cache and an update must not evict).
- Pointer order bugs in `_add_front`. Set the new node's pointers first.
- Not using dummy nodes, then writing many `if head is None`.

## 14. Say it like this

"I use two structures. A dict maps a key to a node. A doubly linked list keeps the order of use. The front is the newest and the node before the tail is the oldest. With a dummy head and tail I never check for None. Get looks up the node, moves it to the front, and returns the value. Put updates and moves an existing key. For a new key on a full cache, it removes the node before the tail, deletes its key from the dict, then adds the new node at the front. Every step is O(1). Space is O(capacity). If I may use OrderedDict, move_to_end and popitem give the same result. For threads I would add one lock around both structures."
