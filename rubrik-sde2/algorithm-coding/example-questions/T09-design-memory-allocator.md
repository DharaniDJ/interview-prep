# T09. Design Memory Allocator

> Tier 3 breadth question. LeetCode 2502, "Design Memory Allocator". Number and title checked against the doocs/leetcode GitHub folder `2502.Design Memory Allocator` and its problem text.
> Thread-safe version: [A18, thread-safe memory allocator](../../system-coding/example-questions/A18-thread-safe-memory-allocator.md). This file is single-threaded only. Related: [B07, overlapping intervals and memory](B07-overlapping-intervals-memory.md). Back to [index](00-index.md).

## 1. The prompt (my words)

A memory array has `n` cells, all free. Build an `Allocator`:

- `allocate(size, mID)`: find the **leftmost** run of `size` free cells in a row. Mark them with `mID`. Return the first index, or `-1`.
- `free_memory(mID)`: free **every** cell owned by `mID`, even from different blocks. Return how many cells were freed.

## 2. What the interviewer tests

- Simple simulation first, then a better structure if asked.
- Do you handle "many blocks with the same id"?
- Do you merge neighbouring free runs?

## 3. Clarifying questions

| Question | Default answer I assume |
|---|---|
| Is `n` small? | The LeetCode sizes are small, so the array scan is accepted. [GUESS: I did not copy the exact limits.] |
| Can the same `mID` allocate many times? | Yes. |
| `free_memory` of an unknown id? | Return 0. |
| Thread-safe? | Not here. See A18. |
| Can `mID` be 0? | No. `mID >= 1`, so 0 can mean free. |

## 4. Assumptions

- `mID >= 1`, so `0` can mean free in the array version.
- `size >= 1`.

## 5. Brute force (simple array)

Keep an array. Scan for a run of free cells.

```python
class AllocatorArray:
    def __init__(self, n: int):
        # mem[i] = 0 if free, else the owner id.
        self.mem = [0] * n

    def allocate(self, size: int, m_id: int) -> int:
        run = 0
        # Scan left to right, counting free cells in a row.
        for i, v in enumerate(self.mem):
            run = run + 1 if v == 0 else 0
            if run == size:
                start = i - size + 1
                for j in range(start, i + 1):
                    self.mem[j] = m_id
                return start
        return -1

    def free_memory(self, m_id: int) -> int:
        freed = 0
        for i, v in enumerate(self.mem):
            if v == m_id:
                self.mem[i] = 0
                freed += 1
        return freed


if __name__ == "__main__":
    a = AllocatorArray(10)
    out = [a.allocate(1, 1), a.allocate(1, 2), a.allocate(1, 3), a.free_memory(2),
           a.allocate(3, 4), a.allocate(1, 1), a.allocate(1, 1), a.free_memory(1),
           a.allocate(10, 2), a.free_memory(7)]
    assert out == [0, 1, 2, 1, 3, 1, 6, 3, -1, 0], out
    print("array ok", out)
```

Test run:

```text
array ok [0, 1, 2, 1, 3, 1, 6, 3, -1, 0]
```

Complexity: `allocate` `O(n + size)`, `free_memory` `O(n)`. Space `O(n)`. For a small `n` this is the answer I would code first.

## 6. Thought process

1. Scanning all `n` cells for every call is wasteful when memory is large and mostly one block.
2. Keep a **sorted list of free intervals** `[start, end)`. `allocate` takes the first interval that is big enough. That is the leftmost fit, because the list is sorted.
3. Remember each owner's blocks in a dict: `mID -> list of (start, end)`.
4. `free_memory` puts every block of that owner back in the free list, then merges touching intervals.
5. The cost now depends on the number of free intervals, not on `n`.

Picture: a parking row. Instead of walking the whole row each time, you keep a list of the empty stretches.

| Structure | Holds |
|---|---|
| `free` | sorted `[start, end)` empty stretches, never touching |
| `owned` | for each `mID`, the blocks it holds |

## 7. Optimal code

```python
import random
from bisect import insort


class Allocator:
    def __init__(self, n: int):
        # Sorted list of free intervals [start, end), never touching each other.
        self.free = [[0, n]] if n > 0 else []
        # Per owner: list of [start, end) blocks it holds.
        self.owned: dict[int, list[tuple[int, int]]] = {}

    def allocate(self, size: int, m_id: int) -> int:
        # First free interval that is big enough is the leftmost fit.
        for k, (s, e) in enumerate(self.free):
            if e - s >= size:
                if e - s == size:
                    del self.free[k]
                else:
                    self.free[k][0] = s + size
                self.owned.setdefault(m_id, []).append((s, s + size))
                return s
        return -1

    def free_memory(self, m_id: int) -> int:
        blocks = self.owned.pop(m_id, [])
        total = 0
        for s, e in blocks:
            total += e - s
            insort(self.free, [s, e])
        # Merge neighbours so free intervals stay maximal.
        merged: list[list[int]] = []
        for s, e in self.free:
            if merged and merged[-1][1] == s:
                merged[-1][1] = e
            else:
                merged.append([s, e])
        self.free = merged
        return total


class AllocatorArray:
    def __init__(self, n):
        self.mem = [0] * n

    def allocate(self, size, m_id):
        run = 0
        for i, v in enumerate(self.mem):
            run = run + 1 if v == 0 else 0
            if run == size:
                for j in range(i - size + 1, i + 1):
                    self.mem[j] = m_id
                return i - size + 1
        return -1

    def free_memory(self, m_id):
        c = 0
        for i, v in enumerate(self.mem):
            if v == m_id:
                self.mem[i] = 0
                c += 1
        return c


if __name__ == "__main__":
    a = Allocator(10)
    out = [a.allocate(1, 1), a.allocate(1, 2), a.allocate(1, 3), a.free_memory(2),
           a.allocate(3, 4), a.allocate(1, 1), a.allocate(1, 1), a.free_memory(1),
           a.allocate(10, 2), a.free_memory(7)]
    assert out == [0, 1, 2, 1, 3, 1, 6, 3, -1, 0], out
    assert Allocator(0).allocate(1, 1) == -1
    assert Allocator(5).allocate(5, 9) == 0
    random.seed(9)
    for _ in range(200):
        n = random.randint(1, 20)
        x, y = Allocator(n), AllocatorArray(n)
        for _ in range(40):
            if random.random() < 0.6:
                sz, mid = random.randint(1, 6), random.randint(1, 4)
                assert x.allocate(sz, mid) == y.allocate(sz, mid)
            else:
                mid = random.randint(1, 4)
                assert x.free_memory(mid) == y.free_memory(mid)
    print("best ok", out, "200 random runs match array version")
```

## 8. Dry run

`n = 10`. Free list starts as `[[0, 10]]`.

| Call | Free list after | Return |
|---|---|---|
| `allocate(1, 1)` | `[[1,10]]` | 0 |
| `allocate(1, 2)` | `[[2,10]]` | 1 |
| `allocate(1, 3)` | `[[3,10]]` | 2 |
| `free_memory(2)` | `[[1,2],[3,10]]` | 1 |
| `allocate(3, 4)` | `[[1,2],[6,10]]` (`[1,2]` is too small, uses 3..5) | 3 |
| `allocate(1, 1)` | `[[6,10]]` (`[1,2]` is used up) | 1 |
| `allocate(1, 1)` | `[[7,10]]` | 6 |
| `free_memory(1)` | blocks 0, 1, 6 return and merge: `[[0,2],[6,10]]` | 3 |
| `allocate(10, 2)` | no stretch has 10 cells | -1 |
| `free_memory(7)` | unknown id | 0 |

This is the LeetCode example, and the output `[0, 1, 2, 1, 3, 1, 6, 3, -1, 0]` matches.

## 9. Tests

The script checks that example, `n = 0`, a full-size allocation, and 200 random runs (40 operations each) comparing the interval version to the array version.

Test run:

```text
best ok [0, 1, 2, 1, 3, 1, 6, 3, -1, 0] 200 random runs match array version
```

## 10. Complexity

| | `allocate` | `free_memory` | Space |
|---|---|---|---|
| Array | `O(n)` | `O(n)` | `O(n)` |
| Free list | `O(F)` scan, `F` = free intervals | `O(B log F + F)` (re-merge each time, `B` = blocks of that owner) | `O(F + blocks)` |

My `free_memory` rebuilds the whole list. A real allocator would merge only around each inserted block. That is a shortcut I took to keep the code short.

## 11. 45-minute plan

| Minute | What I do |
|---|---|
| 0-4 | Prompt, clarifying questions. |
| 4-12 | Array version, code it fully. |
| 12-18 | Say what is slow, show the free-list idea. |
| 18-32 | Code the free list (or only describe it if time is short). |
| 32-38 | Dry run the example. |
| 38-45 | Threads: mention A18. Other follow-ups. |

## 12. Follow-ups

| Question | Spoken answer |
|---|---|
| Make it thread-safe? | One lock around `allocate` and `free_memory`, because both read and write shared state. The GIL does not make a multi-step update atomic. Details are in [A18](../../system-coding/example-questions/A18-thread-safe-memory-allocator.md). Ask the interviewer which classes are allowed. |
| Best fit instead of leftmost? | Scan the free list and keep the smallest interval that fits. Ties go to the left. |
| Strict version of `free_memory`: do not rebuild the whole list? | For each freed block `[s, e)`, use `bisect` on the sorted free list to find its left and right neighbours. If the left neighbour ends at `s`, join it. If the right neighbour starts at `e`, join it. Then insert or extend in place. That is `O(log F)` to find the spot plus `O(F)` for a list insert, per block. It is better than my full re-merge when only a few blocks are freed. I wrote the simple re-merge to keep the code short. |
| Faster free-list search? | A balanced tree keyed by start, plus a max-size per subtree (segment tree). That gives `O(log n)`. I would describe it, not code it. |
| Fragmentation? | Free cells exist but no run is big enough. Merging neighbours helps. Moving blocks (compaction) is another idea. |

## 13. Common mistakes

- Freeing only the last block of an `mID`.
- Not merging neighbouring free intervals.
- Off-by-one on `[start, end)` versus `[start, end]`.
- Returning the last index of the run instead of the first.

## 14. Say it like this

"I start with an array where 0 means free. To allocate, I scan for the first run of `size` zeros and fill it. To free, I clear every cell with that id and count them. That is `O(n)` per call, which is fine for small `n`. If memory is big, I keep a sorted list of free intervals and a dict from id to its blocks. Allocate takes the first interval that fits, so it is leftmost. Free puts the blocks back and merges touching intervals. For threads, I would put one lock around both methods, because each is a multi-step update. The thread-safe version is in A18."
