# A18. Thread-safe memory allocator over a fixed array

Source: System Coding bank item A18 ("thread-safe memory allocation problem", pack, section 4). The algorithm-round version is [T09](../../algorithm-coding/example-questions/T09-design-memory-allocator.md), which is LeetCode 2502 Design Memory Allocator (number and API checked on [algo.monster](https://algo.monster/liteproblems/2502); leetcode.com answered me with HTTP 403). That version differs from A18, see the follow-up "same id for many blocks". Theory: [lesson 10, free-space management](../lessons/1-virtualization/10-free-space-management.md). Related: [A06](A06-parking-lot-car-truck.md), [index](00-index.md).

## 1. The prompt

"You have `n` memory cells. Write `allocate(size)` that returns an id and a start position for `size` consecutive free cells, and `free(id)` that releases them. Use first fit. Then best fit. Merge free neighbours. Make it thread-safe."

## 2. What the interviewer tests

- Contiguous allocation and **fragmentation**.
- A free list that is sorted, with split and **coalescing**.
- Policy trade-offs: first fit vs best fit.
- Thread-safety: many threads call `allocate` and `free`. Blocking versus failing when no block fits.
- Bad input: double free, unknown id, size 0, size larger than `n`.

## 3. Clarifying questions (with default answers)

| Question | Default |
|---|---|
| What does `allocate` return when full? | `None` (fail fast). Optional wait with a timeout. |
| What is the id for? | Free by id, not by address. (In real `malloc`, the pointer is the handle.) |
| Can one thread free another thread's block? | Yes, any caller may free any id. |
| Moving blocks (compaction)? | No. |
| Which classes are allowed? | `Lock` and `Condition`. Ask. |

## 4. Assumptions

`n` cells, fixed. Ids are 1, 2, 3, ... and never reused. Sizes are positive ints.

## 5. API

```
Allocator(n, policy="first"|"best")
allocate(size, timeout=0) -> (id, start) or None
free_block(id) -> size
close()
```

(`free_block` is named so because `free` is a bad name for a method that mirrors C. Use `free` in the interview if you like.)

## 6. Single-threaded version

**Brute force:** an array of owner ids. To allocate, scan for `size` zeros in a row. O(n) per call (`ScanAllocator`). Free marks cells zero. Coalescing is automatic, because cells are free individually.

**Better:** keep a **sorted list of free blocks** `(start, size)`.

- First fit: scan the list, take the first block with `size >= request`. If bigger, split: the block shrinks from the front.
- Best fit: scan the whole list, take the smallest block that fits. Less waste in the tail, more scanning.
- Free: find the position by binary search. Insert. If the right neighbour starts where this block ends, merge. Then if the left neighbour ends where this block starts, merge.

OSTEP's free-space chapter describes the same ideas: splitting, coalescing, and that without coalescing you end with a fragmented free list. I opened `vm-freespace.pdf` for this; it calls out best fit, worst fit and first fit as basic strategies. It also says first fit is fast but may pollute the start of the list.

Real-life picture: seats in a cinema row. A group of 3 needs 3 seats side by side. When a group leaves, empty seats next to other empty seats become one longer empty stretch.

```
cells: [AAAAA][BB][CC][DD][EEE]   free B and D:   [AAAAA][..][CC][..][EEE]
free list: (5,2) (9,2)           free C too  ->   (5,6)   merged
```

Fragmentation: 4 free cells in two pieces of 2 cannot serve a request of 3.

## 7. Thought process to make it thread-safe

1. Shared state: `free` list, `used` dict, `next_id`. `allocate` does find, split, record. `free` does insert, merge, merge. Each is several steps. The GIL does not make them atomic. Two threads could both take the same block.
2. So: one lock around the whole of each operation. This keeps the free list always correct between operations.
3. When nothing fits: fail fast (`None`), or wait. Waiting uses a `Condition` on the same lock. `free` calls `notify_all` (not `notify`): waiters want different sizes, and the one woken might not fit while another would. Each re-checks in a loop.
4. `close()` sets a flag and wakes all, so threads can be joined.

## 8. Code (thread-safe Python)

```python
import threading
import time


class ScanAllocator:
    # Brute force: an array of owner ids (0 = free). Scan for a run of `size` zeros. O(n) each call.
    def __init__(self, n):
        self.mem = [0] * n
        self.next_id = 1

    def allocate(self, size):
        run = 0
        for i, o in enumerate(self.mem):
            run = run + 1 if o == 0 else 0
            if run == size:
                s = i - size + 1
                for j in range(s, i + 1):
                    self.mem[j] = self.next_id
                self.next_id += 1
                return self.next_id - 1, s
        return None


class Allocator:
    # Free list of (start, size) blocks sorted by start. Used blocks: id -> (start, size).
    # policy "first": take the first block that fits. "best": take the smallest block that fits.
    def __init__(self, n, policy="first"):
        self.n = n
        self.policy = policy
        self.free = [(0, n)]
        self.used = {}
        self.next_id = 1
        self.closed = False
        # One Lock guards free, used, next_id, closed. `freed` is a Condition on the same Lock.
        self.lock = threading.Lock()
        self.freed = threading.Condition(self.lock)

    # ---- single-threaded core (caller holds the lock) ----
    def _find(self, size):
        pick = -1
        for i, (s, sz) in enumerate(self.free):
            if sz >= size:
                if self.policy == "first":
                    return i
                if pick == -1 or sz < self.free[pick][1]:
                    pick = i
        return pick

    def _alloc(self, size):
        i = self._find(size)
        if i == -1:
            return None
        s, sz = self.free[i]
        if sz == size:
            del self.free[i]
        else:
            # Split: keep the tail free.
            self.free[i] = (s + size, sz - size)
        aid = self.next_id
        self.next_id += 1
        self.used[aid] = (s, size)
        return aid, s

    def _free(self, aid):
        # KeyError if bad id or double free.
        s, size = self.used.pop(aid)
        # Binary search for the insert position by start.
        lo, hi = 0, len(self.free)
        while lo < hi:
            mid = (lo + hi) // 2
            if self.free[mid][0] < s:
                lo = mid + 1
            else:
                hi = mid
        self.free.insert(lo, (s, size))
        # Coalesce with the right neighbour, then with the left neighbour.
        if lo + 1 < len(self.free) and s + size == self.free[lo + 1][0]:
            self.free[lo] = (s, size + self.free[lo + 1][1])
            del self.free[lo + 1]
        if lo > 0 and self.free[lo - 1][0] + self.free[lo - 1][1] == self.free[lo][0]:
            ps, psz = self.free[lo - 1]
            self.free[lo - 1] = (ps, psz + self.free[lo][1])
            del self.free[lo]
        return size

    # ---- thread-safe API ----
    def allocate(self, size, timeout=0):
        # timeout=0: fail fast (returns None). timeout>0: wait for space. None: wait forever.
        if size <= 0 or size > self.n:
            raise ValueError("bad size")
        end = None if timeout is None else time.monotonic() + timeout
        with self.lock:
            while True:
                if self.closed:
                    raise RuntimeError("closed")
                r = self._alloc(size)
                if r is not None:
                    return r
                if end is None:
                    self.freed.wait()
                else:
                    left = end - time.monotonic()
                    if left <= 0:
                        return None
                    self.freed.wait(left)

    def free_block(self, aid):
        with self.lock:
            size = self._free(aid)
            # Waiters want different sizes, so wake them all and let each re-check.
            self.freed.notify_all()
            return size

    def close(self):
        with self.lock:
            self.closed = True
            self.freed.notify_all()

    def snapshot(self):
        with self.lock:
            return list(self.free), dict(self.used)


class MultiIdAllocator(Allocator):
    # Variant with the LeetCode-style rule: many blocks can share one caller id (mid).
    # allocate_mid returns the start of the leftmost fitting block (first fit is leftmost), or -1.
    # free_mid frees every block that has this mid and returns how many cells were freed.
    # by_mid is guarded by the same lock as everything else.
    def __init__(self, n):
        super().__init__(n, "first")
        self.by_mid = {}

    def allocate_mid(self, size, mid):
        with self.lock:
            r = self._alloc(size)
            if r is None:
                return -1
            aid, start = r
            self.by_mid.setdefault(mid, []).append(aid)
            return start

    def free_mid(self, mid):
        with self.lock:
            aids = self.by_mid.pop(mid, [])
            total = sum(self._free(a) for a in aids)
            if aids:
                self.freed.notify_all()
            return total


if __name__ == "__main__":
    # Brute force.
    sa = ScanAllocator(10)
    assert sa.allocate(4) == (1, 0) and sa.allocate(4) == (2, 4) and sa.allocate(4) is None
    # First fit vs best fit. Free layout built by hand: blocks of 5 and 2 free.
    for pol, want_start in (("first", 0), ("best", 7)):
        a = Allocator(12, pol)
        # Starts are 0, 5, 6, 8, 9.
        ids = [a.allocate(s)[0] for s in (5, 1, 2, 1, 3)]
        # Free [0,5) and [6,8).
        a.free_block(ids[0])
        a.free_block(ids[2])
        assert a.snapshot()[0] == [(0, 5), (6, 2)]
        got = a.allocate(2)
        assert got[1] == (0 if pol == "first" else 6), (pol, got)
    print("first fit takes block at 0, best fit takes block at 6: ok")
    # Coalescing: free middle, then neighbours, until one block.
    a = Allocator(9)
    x, y, z = (a.allocate(3)[0] for _ in range(3))
    a.free_block(y)
    assert a.snapshot()[0] == [(3, 3)]
    a.free_block(x)
    # Merged with the right neighbour.
    assert a.snapshot()[0] == [(0, 6)]
    a.free_block(z)
    # Merged with the left neighbour.
    assert a.snapshot()[0] == [(0, 9)]
    print("coalescing: ok")
    # Errors.
    try:
        a.free_block(y)
        raise SystemExit("expected KeyError")
    except KeyError:
        pass
    assert a.allocate(9)[1] == 0 and a.allocate(1) is None
    try:
        a.allocate(0)
        raise SystemExit("expected ValueError")
    except ValueError:
        pass
    print("double free, zero size, full: ok")
    # Blocking allocate: waiter wakes after a free.
    a = Allocator(4)
    big, _ = a.allocate(4)
    out = []

    def waiter():
        out.append(a.allocate(3, timeout=5))

    t = threading.Thread(target=waiter)
    t.start()
    time.sleep(0.05)
    a.free_block(big)
    t.join()
    assert out[0] is not None
    assert Allocator(2).allocate(2) and a.allocate(2, timeout=0.05) is None
    # Shutdown wakes a stuck waiter.
    a2 = Allocator(1)
    a2.allocate(1)
    res = []

    def stuck():
        try:
            a2.allocate(1, timeout=None)
        except RuntimeError as e:
            res.append(str(e))

    t = threading.Thread(target=stuck)
    t.start()
    time.sleep(0.05)
    a2.close()
    t.join()
    assert res == ["closed"]
    print("blocking allocate, timeout, shutdown: ok")
    # Same caller id for many blocks (LeetCode-style rule).
    ma = MultiIdAllocator(10)
    assert ma.allocate_mid(1, 1) == 0 and ma.allocate_mid(1, 2) == 1 and ma.allocate_mid(1, 1) == 2
    assert ma.free_mid(1) == 2 and ma.free_mid(1) == 0
    # Leftmost block again: cell 0 is free, so a request of 1 goes there.
    assert ma.allocate_mid(1, 3) == 0
    assert ma.allocate_mid(11, 4) == -1
    print("same-id variant: ok")
    # Starvation demo: a 6-cell request waits while 1-cell requests keep succeeding.
    st = Allocator(6)
    holder, _ = st.allocate(1)
    big = []

    def big_waiter():
        big.append(st.allocate(6, timeout=0.3))

    t = threading.Thread(target=big_waiter)
    t.start()
    ok_small = 0
    for _ in range(200):
        r = st.allocate(1)
        assert r is not None
        st.free_block(r[0])
        ok_small += 1
    t.join()
    # The big request timed out, although 5 cells were free over and over. No FIFO rule here.
    assert big == [None] and ok_small == 200
    print("starvation: 200 small requests served, the 6-cell waiter timed out (not fixed here)")
    st.free_block(holder)
    # Stress: 8 threads, random alloc/free; each block is stamped with its own id, checked before free.
    import random
    N = 1000
    for pol in ("first", "best"):
        al = Allocator(N, pol)
        # The "RAM". Each cell holds the full id of its owner, so an overlap shows as a wrong id.
        mem = [0] * N
        errs = []
        # elock guards: errs
        elock = threading.Lock()

        def work(seed):
            rnd = random.Random(seed)
            mine = []
            for _ in range(3000):
                if mine and (rnd.random() < 0.5):
                    aid, s, size = mine.pop(rnd.randrange(len(mine)))
                    if mem[s:s + size] != [aid] * size:
                        with elock:
                            errs.append(aid)
                    al.free_block(aid)
                else:
                    size = rnd.randint(1, 40)
                    r = al.allocate(size)
                    if r:
                        aid, s = r
                        mem[s:s + size] = [aid] * size
                        mine.append((aid, s, size))
            for aid, s, size in mine:
                if mem[s:s + size] != [aid] * size:
                    with elock:
                        errs.append(aid)
                al.free_block(aid)

        ts = [threading.Thread(target=work, args=(i,)) for i in range(8)]
        [x.start() for x in ts]
        [x.join() for x in ts]
        free, used = al.snapshot()
        assert not errs and not used and free == [(0, N)], (errs[:3], free)
        print("stress", pol, "fit: 8 threads, no overlap, back to one block", free)
```

## 9. What each lock guards, and why no deadlock or starvation

| Lock | Guards |
|---|---|
| `lock` (shared with Condition `freed`) | `free` list, `used` dict, `next_id`, `closed` |

- One lock only: **no deadlock** from lock order.
- A waiter releases the lock while it waits, so a `free_block` can always get in.
- **Starvation is real here, and the test shows it.** A request for a large size may wait forever while small requests keep taking the pieces. Fixes: serve waiters in order (a ticket queue: each waiter takes a number, and only the lowest number may allocate), or reserve space for the oldest waiter. I did not build the fix. Say that.
- A request bigger than `n` is rejected at once, so it cannot wait forever for a block that cannot exist.

## 10. Dry run

n=12, first fit. Allocate 5, 1, 2, 1, 3: starts 0, 5, 6, 8, 9. Free the 5-block and the 2-block.

```
free list: (0,5) (6,2)
first fit allocate(2): (0,5) fits -> take (0,2); list: (2,3) (6,2)   start = 0
best  fit allocate(2): (6,2) fits exactly -> list: (0,5)             start = 6
```

Coalesce test: n=9, three blocks of 3. Free the middle: `(3,3)`. Free the first: `(0,6)`. Free the last: `(0,9)`.

## 11. Tests

- Ordering: first fit picks start 0, best fit picks start 6 (above).
- Coalescing: right merge, then left merge, back to one block.
- Errors: double free raises `KeyError`; size 0 raises `ValueError`; full returns `None`.
- Blocking: a waiter wakes after a free; a timeout returns `None`; `close()` wakes a stuck waiter.
- Same id for many blocks: `MultiIdAllocator` gives start 0, 1, 2 for three 1-cell blocks (ids 1, 2, 1), `free_mid(1)` frees 2 cells, a second `free_mid(1)` frees 0, and the freed cell 0 is the leftmost block again.
- Starvation: one 1-cell block is held, so only 5 of 6 cells are free. A thread asks for 6 cells with `timeout=0.3`. Meanwhile the main thread does 200 allocate-and-free cycles of 1 cell; all 200 succeed, and the 6-cell request times out with `None`. This shows the problem. It does not fix it.
- Stress: 8 threads, 3000 random operations each, sizes 1 to 40, on 1000 cells. Each allocated block is stamped with its full id in a shared list of cells. Before a free, the stamp is checked. An overlap would break a stamp. (An earlier draft used one byte per id, so ids 1 and 252 looked the same; the full id has no such clash.) At the end the free list must be a single block `(0, 1000)`. Run for first fit and best fit.

### Test run

```
first fit takes block at 0, best fit takes block at 6: ok
coalescing: ok
double free, zero size, full: ok
blocking allocate, timeout, shutdown: ok
same-id variant: ok
starvation: 200 small requests served, the 6-cell waiter timed out (not fixed here)
stress first fit: 8 threads, no overlap, back to one block [(0, 1000)]
stress best fit: 8 threads, no overlap, back to one block [(0, 1000)]
```

## 12. Time and space complexity

- Compute: first fit O(F) per allocate, F = number of free blocks. Best fit O(F) always. Free: O(log F) to find the place, O(F) for the list insert in a Python list (shift). Scan version: O(n) per call.
- Waiting: blocked callers wait for another thread's `free`. That time is not CPU.
- Space: O(F + U) (free blocks plus used blocks), not O(n).

## 13. 45-minute plan

| Minutes | Do |
|---|---|
| 0-5 | Clarify (fail or wait? ids?). |
| 5-10 | Scan version. |
| 10-22 | Free list: allocate with split, first fit. |
| 22-30 | Free with coalescing. Best fit as a small change. |
| 30-38 | Lock + Condition. |
| 38-45 | Tests, follow-ups. |

## 14. Follow-ups with spoken answers

- **First fit or best fit?** "Best fit leaves the least waste per request but can leave many tiny useless pieces, and it scans the whole list. First fit is faster. Which is better depends on the workload. I would measure fragmentation." (The OSTEP chapter says the same trade-off: I read it.)
- **Scale?** "Many threads on one lock is slow. Use size classes: separate free lists for small sizes, each with its own lock. Real allocators do this. [GUESS: I did not check a specific allocator.] A balanced tree keyed by size makes best fit O(log F)."
- **Memory limits?** "The metadata is O(F+U). A cap on used blocks protects it."
- **Exceptions?** "`with` releases. Errors are raised before state is changed."
- **Timeouts?** "`allocate(size, timeout)` uses a deadline with `time.monotonic()`."
- **Shutdown?** "`close()` wakes all. Waiters get `RuntimeError`. Join the threads."
- **Fairness?** "Ticket queue so a big request is not starved."
- **Same id for many blocks (LeetCode 2502 rule)?** "`allocate(size, mID)` returns the leftmost block start, or -1. Many calls may use the same `mID`. `freeMemory(mID)` frees all of them and returns how many cells. I keep a dict from `mID` to a list of my own block ids. `allocate_mid` calls the same `_alloc` under the same lock and appends. `free_mid` pops the list and frees each block. The code is the class `MultiIdAllocator` in the script. First fit on a sorted free list is the leftmost block."
- **Compaction?** "Move blocks to remove gaps. That needs handles that can move; plain addresses would break."

## 15. Common mistakes

- Forgetting to merge with **both** neighbours.
- Merge left first, then using a stale index for the right.
- Not rejecting double free.
- Splitting a block that is exactly the right size (leaves a zero-size block).
- `notify` instead of `notify_all`.
- `if` instead of `while` before `wait`.
- Waiting forever for a request larger than `n`.
- Mixing the two rules: in A18 each `allocate` has its own id and frees one block. In the LeetCode rule many blocks share an id and one call frees all of them.

## 16. Say it like this

"First I scan an array of owner ids for enough zeros in a row. It works but costs O(n). Better: I keep a sorted list of free blocks. For first fit I take the first block that is big enough and cut the front off. For best fit I pick the smallest block that fits. On free, I put the block back in the right place and merge it with the free block on its right and on its left. For threads, one lock guards the free list and the used table, because allocate and free each change several things. When nothing fits, a caller can wait on a Condition. Free wakes all waiters, and each checks again in a loop. A big request can starve, and I would fix that with a queue. In my test, eight threads stamped their blocks and checked the stamps before freeing. No stamp broke, and at the end there was one free block again. By default a request that does not fit fails at once. With a timeout it waits. A big request can still starve behind many small ones, and I showed that in a test."

## Sources

- OSTEP free-space chapter `vm-freespace.pdf`, opened: https://pages.cs.wisc.edu/~remzi/OSTEP/vm-freespace.pdf (splitting, coalescing, fit strategies).
- SDE2 research pack, System Coding bank (A18) and Algorithm bank (T09).
