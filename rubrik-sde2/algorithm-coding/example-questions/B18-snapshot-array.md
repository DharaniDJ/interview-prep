# B18. Snapshot Array

> Secondary question in the pack, so this file is short. Pack ID: B18, LC 1146 Snapshot Array (number as written in the pack; I did not open LeetCode).
> The thread-safe snapshot map is a different problem: see [A17](../../system-coding/example-questions/A17-snapshot-map.md). Related lesson: [design data structures](../lessons/23-design-data-structures-lru-and-snapshots.md). Back to [index](00-index.md).

## 1. The prompt (my words)

Build an array of fixed `length`, all zeros at the start.

- `set(index, val)` changes one value.
- `snap()` takes a snapshot and returns its id (0, 1, 2, ...).
- `get(index, snap_id)` returns the value at `index` when snapshot `snap_id` was taken.

## 2. What the interviewer tests

- Do you avoid copying the whole array on each snap?
- Do you store only the changes?
- Can you use binary search on a history list?

## 3. Clarifying questions

| Question | Default answer I assume |
|---|---|
| Is `length` large (1e5)? | Yes. So copying is bad. |
| Many snaps? | Yes, up to about 5e4. [GUESS] |
| `get` with an id that was never taken? | Not allowed. |
| Is it called from many threads? | No here. See A17 for threads. |

## 4. Assumptions

- Ids start at 0 and go up by 1.

## 5. Brute force

Copy the whole array on each `snap`.

```python
class SnapshotBrute:
    def __init__(self, length):
        self.arr = [0] * length
        # One full copy of the array per snapshot: O(length) each.
        self.snaps = []

    def set(self, index, val):
        self.arr[index] = val

    def snap(self):
        self.snaps.append(self.arr[:])
        return len(self.snaps) - 1

    def get(self, index, snap_id):
        return self.snaps[snap_id][index]


if __name__ == "__main__":
    s = SnapshotBrute(3)
    s.set(0, 5)
    assert s.snap() == 0
    s.set(0, 6)
    assert s.get(0, 0) == 5
    print("brute ok")
```

Test run:

```text
brute ok
```

Complexity: `snap` is O(length) time and space each. 1e5 length times 5e4 snaps is 5e9 numbers. Too much.

## 6. Thought process

Only a few cells change between two snaps. So for each index keep a list of `[snap_id, value]`, only when it changed.

- `set`: if the last entry already has the current snap id, overwrite it. Else append a new entry.
- `snap`: add 1 to the counter. O(1).
- `get`: binary search the index's list for the last entry with `snap_id <= asked id`.

Real-life picture: a document history. You do not save the whole book at each version. You save only the pages that changed, with the version number.

## 7. Optimal code

```python
from bisect import bisect_right


class SnapshotArray:
    def __init__(self, length: int):
        self.snap_id = 0
        # For each index, a list of [snap_id, value], snap_id increasing.
        self.hist = [[[0, 0]] for _ in range(length)]

    def set(self, index: int, val: int) -> None:
        h = self.hist[index]
        if h[-1][0] == self.snap_id:
            # Same snapshot period: overwrite.
            h[-1][1] = val
        else:
            h.append([self.snap_id, val])

    def snap(self) -> int:
        self.snap_id += 1
        return self.snap_id - 1

    def get(self, index: int, snap_id: int) -> int:
        h = self.hist[index]
        # Last entry whose snap_id is <= the asked snap_id.
        i = bisect_right(h, [snap_id, float("inf")]) - 1
        return h[i][1]


if __name__ == "__main__":
    s = SnapshotArray(3)
    s.set(0, 5)
    assert s.snap() == 0
    s.set(0, 6)
    assert s.get(0, 0) == 5
    assert s.snap() == 1
    assert s.get(0, 1) == 6
    assert s.get(1, 1) == 0
    # Set twice in one period: last one wins.
    s.set(1, 1)
    s.set(1, 2)
    s.snap()
    assert s.get(1, 2) == 2 and s.get(1, 1) == 0
    # Random check against full copies.
    import random
    random.seed(2)
    a, b = SnapshotArray(4), [0] * 4
    copies = []
    for _ in range(500):
        if random.random() < 0.3:
            assert a.snap() == len(copies)
            copies.append(b[:])
        elif random.random() < 0.6 or not copies:
            i, v = random.randrange(4), random.randint(0, 9)
            a.set(i, v)
            b[i] = v
        else:
            k, i = random.randrange(len(copies)), random.randrange(4)
            assert a.get(i, k) == copies[k][i]
    print("opt ok")
```

## 8. Dry run

| Call | State of index 0 history | Result |
|---|---|---|
| start | `[[0, 0]]` | |
| set(0, 5) | `[[0, 5]]` (same period, overwrite) | |
| snap() | counter becomes 1 | returns 0 |
| set(0, 6) | `[[0, 5], [1, 6]]` | |
| get(0, 0) | last entry with id <= 0 is `[0, 5]` | 5 |

## 9. Tests and real output

Test run:

```text
opt ok
```

Edge cases covered: two sets in one period (last wins), reading an untouched index (0), and 500 random operations against full copies.

## 10. Complexity

| | set | snap | get | Space |
|---|---|---|---|---|
| Copy on snap | O(1) | O(length) | O(1) | O(length * snaps) |
| History + bisect | O(1) | O(1) | O(log changes) | O(length + sets) |

## 11. 45-minute plan

| Minutes | Do |
|---|---|
| 0-4 | Prompt, clarify. |
| 4-8 | Copy-on-snap brute force. |
| 8-14 | History per index + bisect. |
| 14-26 | Code. |
| 26-34 | Dry run and tests. |
| 34-45 | Follow-ups, threads (A17). |

## 12. Follow-ups (spoken)

- **Make it thread-safe?** See [A17](../../system-coding/example-questions/A17-snapshot-map.md). In short: one lock guards the history lists and the snapshot counter. `set`, `snap` and `get` take the lock. The GIL does not make "check last entry, then append" atomic.
- **Why overwrite inside one period?** Only the last value before a snap matters. It also keeps lists short.
- **Free old snapshots?** Drop history entries older than the oldest snapshot still needed. It needs extra bookkeeping.
- **Sparse array with a huge length?** Use a dict from index to history. Create lists only when set.

## 13. Common mistakes

- Using `bisect_left` and returning the wrong entry when ids match. `bisect_right` minus 1 is the safe form.
- Forgetting the initial `[0, 0]` entry, then `get` of an untouched index fails.
- Appending for every `set` even in the same period.
- Returning `snap_id + 1` from `snap`.

## 14. Say it like this

"If I copy the array on every snap, it is too big. Only a few cells change, so I keep for each index a list of snapshot id and value, only when it changes. Set writes into the current period. Snap just adds one to a counter. Get does a binary search for the last change at or before the asked snapshot. Set and snap are O of 1. Get is O of log of the changes at that index. For threads, I would guard all of it with one lock. That is the A17 problem."
