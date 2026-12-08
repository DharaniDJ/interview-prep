# 10. Free-space management

**OSTEP chapter covered:** 17 (Free-Space Management). Simulator run: `ostep-homework/vm-freespace/malloc.py` (options: policy BEST/WORST/FIRST, list order, coalescing, header size); real output in section 5b.
**Python version:** 3.12. **Level:** from zero to interview.
**Back:** [09](./09-address-translation-and-segmentation.md) | **Next:** [11 Paging and TLBs](./11-paging-and-tlbs.md)

---

## 1. The idea in plain words

An allocator hands out pieces of a big memory region and takes them back. The hard part is that requests have **different sizes** and come in **any order**. After a while the free space is cut into small holes. This is **external fragmentation**: the total free space is enough, but no single hole is.

Example from the chapter: 30 bytes of heap, two holes of 10 bytes with a used 10-byte block between them. You have 20 bytes free. A request for 15 fails.

If you hand out more than asked (rounding up), the extra is **internal fragmentation**.

## 2. Real-life analogy

A parking lot with no painted lines. Cars of different lengths come and go. Soon you have gaps of 3 m, 4 m and 2 m. A 6 m truck cannot park, though 9 m is free. **Coalescing** is when two gaps touch after a car leaves, so you merge them into one gap. 

| Analogy | Real part |
|---|---|
| Gap between cars | free chunk |
| Car length plus its ticket | allocation plus header |
| Merging touching gaps | coalescing |
| Truck cannot park | external fragmentation |

(That lot is also the interview problem [A06 parking lot, car and truck](../../example-questions/A06-parking-lot-car-truck.md): best fit is the key idea there.)

## 3. Diagram

```
 Heap of 30 bytes                 Request 15 -> FAIL

 | free 10 |  used 10  | free 10 |   (20 free, but split in two)
 0         10          20        30
```

```
 Header trick: free(ptr) has no size argument, so the allocator hides it.

        hptr -> +--------------------+
                | size  : 100        |   header (8 bytes in the chapter)
                | magic : 1234567    |   sanity check
        ptr  -> +--------------------+
                | the 100 bytes      |   what the caller gets
                +--------------------+
   request 100  ->  the allocator uses 108 bytes (100 + 8 header)
```

```mermaid
flowchart TD
  R[malloc n] --> S[Find chunk with size >= n + header]
  S -->|found| P[Split: front to caller, rest stays on free list]
  S -->|none| N[Return NULL or ask OS for more with brk or mmap]
  F[free ptr] --> H[Read header, put chunk back on free list]
  H --> C[Coalesce with touching neighbours]
```

## 4. The OSTEP ideas

### 4.1 Mechanisms

- **Splitting.** Take a free chunk, give the caller the front, keep the remainder free.
- **Header.** Stores the size (and a magic number). When you free `ptr`, the allocator looks at `ptr - header`.
- **Free list.** A linked list that lives **inside** the free chunks. Each node has `size` and `next`. A 4 KB heap starts as one node of `4096 - 8 = 4088` bytes.
- **Coalescing.** On `free`, merge a chunk with a free chunk right before or right after it. Without it, you get the "non-coalesced" mess of the chapter: all memory free, yet a request for the full size fails.
- **Growing the heap.** If the list has nothing big enough, ask the OS (`brk`/`sbrk`, `mmap`).

```c
typedef struct __node_t {
    int size;
    struct __node_t *next;
} node_t;
```

### 4.2 Basic strategies

| Strategy | Rule | Good | Bad |
|---|---|---|---|
| Best fit | smallest chunk that fits | little waste per request | full scan, leaves tiny useless leftovers |
| Worst fit | largest chunk | big leftovers stay big | full scan; studies say it does badly |
| First fit | first chunk that fits | fast, stops early | pollutes the list start with small pieces |
| Next fit | first fit, but start where the last search ended | spreads the work | similar to first fit |

Keeping the free list sorted by address makes coalescing easy.

### 4.3 Other approaches

- **Segregated lists.** One free list per popular size. Fast, no search, little fragmentation. Question: how much space for each list?
- **Slab allocator** (Bonwick, Solaris kernel). Object caches for hot kernel objects (locks, inodes). A cache asks the general allocator for slabs (a multiple of the page size). Freed objects stay **pre-initialized**, so setup cost is paid once. A slab is given back when all its objects are free.
- **Buddy allocator.** Think of memory as one block of size 2^N. To serve a request, split in halves until the next split would be too small. Example: 64 KB, request 7 KB. You split to 32, 16, 8 KB and give the 8 KB block. 1 KB is lost to **internal fragmentation**. On free, check the **buddy**: its address differs in **one bit**, so `buddy = addr XOR size`. If it is free, merge, and repeat up the tree.
- **Trees and multi-core allocators.** Balanced trees and per-CPU pools fix the slow list search. The chapter points to glibc malloc for a real example.

## 5. Worked numbers

**Strategy example** (chapter): free list 10, 30, 20, request 15.

| Strategy | Chunk picked | Left over | List after |
|---|---|---|---|
| Best | 20 | 5 | 10, 30, 5 |
| Worst | 30 | 15 | 10, 15, 20 |
| First | 30 (first that fits) | 15 | 10, 15, 20 |

**Header math.** 4 KB heap, 8-byte header. First free node = 4096 - 8 = 4088 (the chapter). Request 100 bytes uses 108. Free space becomes 4088 - 108 = 3980 in the chapter's picture (the node header itself costs 8). In my demo the node has no separate header, so the tail is 4096 - 108 = 3988. That is a model difference, not a bug.

**Buddy math.** 64 KB heap, request 7 KB.

| Step | Free blocks |
|---|---|
| start | 64K |
| split | 32K, 32K |
| split | 16K, 16K, 32K |
| split | 8K, 8K, 16K, 32K |
| allocate first 8K | 8K, 16K, 32K free |
| waste | 8K - 7K = 1K (12.5% of the block) |

**Slab math.** One 4096-byte slab holds 4096 / 64 = 64 objects of 64 bytes. They are prepared once. Allocating and freeing 10 of them again costs 0 extra initializations.

**Cost.** First fit scans until it fits: O(k) with k free chunks. Best and worst fit scan all: O(k). Buddy alloc and free: O(log N) for N = heap / min block. Slab alloc and free: O(1).

## 5b. The OSTEP simulator `malloc.py`, run for real

I cloned `ostep-homework` and ran `vm-freespace/malloc.py`. Settings: heap size 100 bytes starting at address 1000, header 4 bytes, alignment 4, free list sorted by address, **best fit**, 5 random operations, seed 0, `-c` to show the answers. The first run is **without** coalescing. Real output:

```text
seed 0
size 100
baseAddr 1000
headerSize 4
alignment 4
policy BEST
listOrder ADDRSORT
coalesce False
numOps 5
range 10
percentAlloc 50
allocList 
compute True

ptr[0] = Alloc(3) returned 1004 (searched 1 elements)
Free List [ Size 1 ]: [ addr:1008 sz:92 ]

Free(ptr[0])
returned 0
Free List [ Size 2 ]: [ addr:1000 sz:8 ][ addr:1008 sz:92 ]

ptr[1] = Alloc(5) returned 1012 (searched 2 elements)
Free List [ Size 2 ]: [ addr:1000 sz:8 ][ addr:1020 sz:80 ]

Free(ptr[1])
returned 0
Free List [ Size 3 ]: [ addr:1000 sz:8 ][ addr:1008 sz:12 ][ addr:1020 sz:80 ]

ptr[2] = Alloc(8) returned 1012 (searched 3 elements)
Free List [ Size 2 ]: [ addr:1000 sz:8 ][ addr:1020 sz:80 ]
```

How to read it:

- `Alloc(3)`: 3 + 4 header = 7 bytes, rounded up to 8 by the alignment of 4. The pointer is 1000 + 4 header = 1004. The free list is now one chunk, 1008 with size 92.
- `Free(ptr[0])`: the 8 bytes go back at address 1000. Without coalescing, they stay a **separate** chunk of 8 next to the big chunk at 1008. This is the fragmentation of section 4.
- `Alloc(5)`: 5 + 4 = 9, rounded to 12. Best fit looks at both chunks (the simulator says it searched 2). The 8-byte chunk is too small, so the big one is cut.
- After the next free, the list has three chunks: 8, 12 and 80.
- `Alloc(8)`: 8 + 4 = 12. Best fit takes the **exact** 12-byte chunk. The list loses one entry.

The same five operations **with** coalescing (`-C`). Real output:

```text
seed 0
size 100
baseAddr 1000
headerSize 4
alignment 4
policy BEST
listOrder ADDRSORT
coalesce True
numOps 5
range 10
percentAlloc 50
allocList 
compute True

ptr[0] = Alloc(3) returned 1004 (searched 1 elements)
Free List [ Size 1 ]: [ addr:1008 sz:92 ]

Free(ptr[0])
returned 0
Free List [ Size 1 ]: [ addr:1000 sz:100 ]

ptr[1] = Alloc(5) returned 1004 (searched 1 elements)
Free List [ Size 1 ]: [ addr:1012 sz:88 ]

Free(ptr[1])
returned 0
Free List [ Size 1 ]: [ addr:1000 sz:100 ]

ptr[2] = Alloc(8) returned 1004 (searched 1 elements)
Free List [ Size 1 ]: [ addr:1012 sz:88 ]
```

Now each free merges the chunk back into one big chunk (`Size 1` every time), and every allocation returns the same pointer, 1004. The demo below replays the first run with my `FreeListHeap` and asserts the same free lists.

**Two more things a strict interviewer may ask**

- **Alignment.** Real allocators hand out addresses that are multiples of 8 or 16, so any data type can sit there. That is the rounding you saw (7 to 8, 9 to 12 with an alignment of 4). The price is a little internal fragmentation.
- **`malloc(0)`.** OSTEP's chapter does not say what it returns. [GUESS: real implementations may return NULL or a unique pointer that you can still pass to `free`.] My toy returns a unique pointer with a header-only block, and the demo asserts that two calls give two different pointers. Ask the interviewer which behaviour they want.

## 6. Runnable Python demo

Brute force: a plain list of free `[addr, size]` and a scan, with no coalescing. It works, but it fragments. The thought process: keep the list sorted by address, so that after `free` you can merge touching neighbors in one pass. The better options for speed are the buddy allocator (O(log N), cheap coalescing) and size-class lists or slabs (O(1)).

The code is single-threaded. To make it thread-safe, put **one lock** around every public method. That lock guards the free list and the live table. A GIL does **not** make the multi-step split or merge atomic. The full thread-safe design is in [A18](../../example-questions/A18-thread-safe-memory-allocator.md). Ask the interviewer which classes you may use.

```python
"""Lesson 10 demo: free-space management.

Free list with header, split, coalesce, and first / best / worst / next fit.
Buddy allocator. Segregated list (slab-style object cache).
Single-threaded on purpose. For the thread-safe version, wrap each public
method in one lock: see example question A18.
"""


# ---------- Policy picker on a plain list of chunk sizes (OSTEP 17.3 example) ----------
def pick_chunk(sizes, req, policy, start=0):
    """Return the index of the chosen free chunk, or None.

    Time O(n) for best and worst (full scan). First fit stops early.
    """
    n = len(sizes)
    best = None
    for k in range(n):
        # Next fit starts at `start` and wraps; others start at 0.
        i = (start + k) % n if policy == "next" else k
        if sizes[i] < req:
            continue
        if policy in ("first", "next"):
            return i
        if best is None:
            best = i
        elif policy == "best" and sizes[i] < sizes[best]:
            best = i
        elif policy == "worst" and sizes[i] > sizes[best]:
            best = i
    return best


# ---------- Free-list allocator with headers ----------
class FreeListHeap:
    """A heap of `size` bytes. Each allocation has an `header`-byte header.

    free_list: list of [addr, size], kept sorted by address (makes coalescing easy).
    live: dict user_pointer -> (block_addr, block_size).
    Space O(blocks). Allocation O(free chunks). Free O(free chunks) for the insert.
    """

    def __init__(self, size, header=8, policy="first", coalesce=True, base=0, align=1):
        self.size = size
        self.header = header
        self.policy = policy
        self.coalesce = coalesce
        # align: every block (header plus user bytes) is rounded up to a multiple of this.
        self.align = align
        self.free_list = [[base, size]]
        self.live = {}
        self.next_idx = 0

    def malloc(self, n):
        need = n + self.header
        # Round up to the alignment, like the simulator's -a option.
        need = -(-need // self.align) * self.align
        sizes = [c[1] for c in self.free_list]
        if not sizes:
            return None
        idx = pick_chunk(sizes, need, self.policy, self.next_idx % len(sizes))
        if idx is None:
            return None
        addr, sz = self.free_list[idx]
        if sz == need:
            del self.free_list[idx]
        else:
            # Split: the front goes to the caller, the rest stays free.
            self.free_list[idx] = [addr + need, sz - need]
        self.next_idx = idx
        user_ptr = addr + self.header
        self.live[user_ptr] = (addr, need)
        return user_ptr

    def free(self, ptr):
        if ptr not in self.live:
            raise RuntimeError("invalid or double free")
        addr, need = self.live.pop(ptr)
        # Insert keeping address order.
        pos = 0
        while pos < len(self.free_list) and self.free_list[pos][0] < addr:
            pos += 1
        self.free_list.insert(pos, [addr, need])
        if self.coalesce:
            self._merge()

    def _merge(self):
        # Walk once and join neighbours whose addresses touch.
        merged = [self.free_list[0][:]]
        for addr, sz in self.free_list[1:]:
            last = merged[-1]
            if last[0] + last[1] == addr:
                last[1] += sz
            else:
                merged.append([addr, sz])
        self.free_list = merged

    def largest_free(self):
        return max((s for _, s in self.free_list), default=0)

    def total_free(self):
        return sum(s for _, s in self.free_list)


# ---------- Buddy allocator ----------
class BuddyHeap:
    """Power-of-two blocks. The buddy of a block differs in exactly one address bit."""

    def __init__(self, total, min_block=1):
        assert total & (total - 1) == 0, "total must be a power of two"
        self.total = total
        self.min_block = min_block
        # free[size] = set of block start addresses of that size
        self.free = {total: {0}}
        self.live = {}

    def _round(self, n):
        s = self.min_block
        while s < n:
            s *= 2
        return s

    def malloc(self, n):
        want = self._round(n)
        # Find the smallest free block that is big enough.
        size = want
        while size <= self.total and not self.free.get(size):
            size *= 2
        if size > self.total:
            return None
        addr = min(self.free[size])
        self.free[size].remove(addr)
        # Split down until the block has the wanted size.
        while size > want:
            size //= 2
            # The upper half becomes a free buddy.
            self.free.setdefault(size, set()).add(addr + size)
        self.live[addr] = want
        return addr

    def free_block(self, addr):
        if addr not in self.live:
            # Same error type as FreeListHeap.free.
            raise RuntimeError("invalid or double free")
        size = self.live.pop(addr)
        # Join with the buddy as long as the buddy is also free.
        while size < self.total:
            buddy = addr ^ size
            if buddy in self.free.get(size, set()):
                self.free[size].remove(buddy)
                addr = min(addr, buddy)
                size *= 2
            else:
                break
        self.free.setdefault(size, set()).add(addr)


# ---------- Segregated list / slab-style object cache ----------
class ObjectCache:
    """One free list for one object size. Freed objects stay initialized."""

    def __init__(self, obj_size, slab_bytes, backing):
        self.obj_size = obj_size
        self.slab_bytes = slab_bytes
        self.backing = backing  # a FreeListHeap (the general allocator)
        self.free_objs = []
        self.init_calls = 0
        self.slabs = []

    def alloc(self):
        if not self.free_objs:
            # Cache is empty: ask the general allocator for one slab, cut it into objects.
            base = self.backing.malloc(self.slab_bytes)
            if base is None:
                return None
            self.slabs.append(base)
            for off in range(0, self.slab_bytes - self.obj_size + 1, self.obj_size):
                self.free_objs.append(base + off)
                # Initialization happens once per object here, not on every alloc.
                self.init_calls += 1
        return self.free_objs.pop()

    def free(self, obj):
        # Back on the list, still initialized. O(1).
        self.free_objs.append(obj)


def main():
    # ----- OSTEP 17.3 example: free list 10, 30, 20 and a request of 15 -----
    sizes = [10, 30, 20]
    assert pick_chunk(sizes, 15, "best") == 2    # 20, leaves 5
    assert pick_chunk(sizes, 15, "worst") == 1   # 30, leaves 15
    assert pick_chunk(sizes, 15, "first") == 1   # first that fits is 30
    assert pick_chunk(sizes, 15, "next", start=2) == 2  # starts at the 20
    assert pick_chunk(sizes, 100, "best") is None

    # ----- OSTEP 17.2 numbers: 4 KB heap, 8-byte header, request 100 -> 108 -----
    h = FreeListHeap(4096, header=8)
    p1 = h.malloc(100)
    assert h.free_list == [[108, 3988]]  # 4096 - 108
    p2 = h.malloc(100)
    p3 = h.malloc(100)
    assert h.total_free() == 4096 - 3 * 108
    # Free the middle one: free list has two chunks (a hole and the tail).
    h.free(p2)
    assert len(h.free_list) == 2
    # Free the others: with coalescing, one chunk of 4096 is back.
    h.free(p1)
    h.free(p3)
    assert h.free_list == [[0, 4096]]

    # Same steps without coalescing: the heap stays cut into pieces.
    h2 = FreeListHeap(4096, header=8, coalesce=False)
    a, b, c = h2.malloc(100), h2.malloc(100), h2.malloc(100)
    h2.free(b)
    h2.free(a)
    h2.free(c)
    assert len(h2.free_list) == 4
    assert h2.total_free() == 4096 and h2.largest_free() < 4096
    # External fragmentation: the space is free, but a big request fails.
    assert h2.malloc(4000) is None

    # Invalid free and double free are caught.
    try:
        h.free(p1)
        raise AssertionError("double free must raise")
    except RuntimeError:
        pass

    # ----- Fragmentation by policy: same request stream, different leftovers -----
    def run(policy):
        hp = FreeListHeap(1000, header=0, policy=policy)
        ptrs = [hp.malloc(s) for s in (100, 50, 200, 50, 300)]
        # Free alternating blocks to make holes of 100, 200 and 300.
        for i in (0, 2, 4):
            hp.free(ptrs[i])
        return hp

    best = run("best")
    # Request 150: best fit picks the 200 hole, leaving 50 behind.
    q = best.malloc(150)
    assert q == 150
    worst = run("worst")
    # The tail chunk (300 + 300 free at the end) is the largest, so worst fit uses it.
    q2 = worst.malloc(150)
    assert q2 != 150

    # ----- Buddy: 64 KB heap, a 7 KB request becomes an 8 KB block -----
    b = BuddyHeap(64 * 1024, min_block=1024)
    x = b.malloc(7 * 1024)
    assert x == 0 and b.live[0] == 8 * 1024
    internal_waste = b.live[0] - 7 * 1024
    assert internal_waste == 1024
    # The split leaves free blocks of 8K, 16K and 32K.
    assert {s for s, v in b.free.items() if v} == {8 * 1024, 16 * 1024, 32 * 1024}
    # Buddy of block 0 at size 8K is 8K (one bit differs).
    assert 0 ^ (8 * 1024) == 8 * 1024
    b.free_block(x)
    # Recursive coalescing restores the whole 64 KB.
    assert b.free[64 * 1024] == {0}
    assert all(not v for s, v in b.free.items() if s != 64 * 1024)

    # ----- Slab-style cache for 64-byte objects -----
    general = FreeListHeap(1 << 16, header=8)
    cache = ObjectCache(64, 4096, general)
    objs = [cache.alloc() for _ in range(10)]
    inits_after_first_fill = cache.init_calls
    assert inits_after_first_fill == 64  # 4096 // 64 objects prepared once
    for o in objs:
        cache.free(o)
    again = [cache.alloc() for _ in range(10)]
    # No new initialization: freed objects were kept ready.
    assert cache.init_calls == inits_after_first_fill
    assert set(again) == set(objs)

    # ----- Same bad-free error from both allocators -----
    bb = BuddyHeap(1024, min_block=64)
    try:
        bb.free_block(512)
        raise AssertionError("bad buddy free must raise")
    except RuntimeError:
        pass
    # A double free in the buddy heap is caught too.
    blk = bb.malloc(10)
    bb.free_block(blk)
    try:
        bb.free_block(blk)
        raise AssertionError("buddy double free must raise")
    except RuntimeError:
        pass

    # ----- malloc(0): this toy hands out a header-only block with a unique pointer -----
    z = FreeListHeap(100, header=8)
    z1, z2 = z.malloc(0), z.malloc(0)
    assert z1 is not None and z2 is not None and z1 != z2
    z.free(z1)
    z.free(z2)

    # ----- Replay of OSTEP malloc.py: -S 100 -b 1000 -H 4 -a 4 -l ADDRSORT -p BEST -n 5 -s 0 -c -----
    # The three operations the simulator printed are Alloc(3), Free, Alloc(5), Free, Alloc(8).
    sim = FreeListHeap(100, header=4, policy="best", coalesce=False, base=1000, align=4)
    p0 = sim.malloc(3)
    assert p0 == 1004 and sim.free_list == [[1008, 92]]
    sim.free(p0)
    assert sim.free_list == [[1000, 8], [1008, 92]]
    p1 = sim.malloc(5)
    assert p1 == 1012 and sim.free_list == [[1000, 8], [1020, 80]]
    sim.free(p1)
    assert sim.free_list == [[1000, 8], [1008, 12], [1020, 80]]
    p2 = sim.malloc(8)
    # Best fit takes the exact 12-byte chunk, so the free list loses one entry.
    assert p2 == 1012 and sim.free_list == [[1000, 8], [1020, 80]]
    print("all asserts passed")


if __name__ == "__main__":
    main()
```

**Test run** (real output):

```text
all asserts passed
[exit code 0]
```

## 7. Common mistakes

- Forgetting the header size when you check "does it fit".
- Coalescing only with the next chunk and not the previous one.
- Splitting off a leftover smaller than a header (useless sliver). Real allocators keep a minimum chunk size. Mine does not, which is a limit of the demo.
- Saying best fit is always best. The leftovers are tiny, and the scan is slow.
- In buddy: forgetting that the block size must be a power of two, or computing the buddy with `+` instead of XOR.
- Letting `free` accept any pointer. Check that it came from `malloc`.

## 8. How it shows up in the interview

**Question files:**

- [A18 thread-safe memory allocator](../../example-questions/A18-thread-safe-memory-allocator.md): this lesson is the single-thread core. A18 adds the lock.
- [A06 parking lot, car and truck](../../example-questions/A06-parking-lot-car-truck.md): best fit over free spans.
- [T09 design memory allocator](../../../algorithm-coding/example-questions/T09-design-memory-allocator.md): block bookkeeping on an array (a coalescing question).
- [M01 OS and threading MCQs](../../example-questions/M01-os-and-threading-mcqs.md).

**OA-style MCQs**

1. Free list 10, 30, 20. Request 15 with best fit. Which chunk is used?
   a) 10  b) 30  c) 20  d) fails.
   **Answer: c.** 20 is the smallest chunk that fits.
2. What does coalescing fix?
   a) internal fragmentation  b) external fragmentation  c) page faults  d) cache misses.
   **Answer: b.**
3. Buddy allocator, 64 KB heap, request 9 KB. Block size and internal waste?
   a) 16 KB, 7 KB  b) 8 KB, 0  c) 32 KB, 23 KB  d) 9 KB, 0.
   **Answer: a.** The next power of two above 9 is 16.
4. Buddy of the 8 KB block at address 16 KB?
   a) 0  b) 24 KB  c) 8 KB  d) 32 KB.
   **Answer: b.** 16K XOR 8K = 24K.
5. Why does a slab allocator keep freed objects initialized?
   a) to save disk  b) to avoid repeated init and destroy cost  c) for security  d) for coalescing.
   **Answer: b.**

**Likely follow-ups**

- "How would you make this O(log n)?" (a balanced tree keyed by size, plus a map by address for coalescing.)
- "How do you make it thread-safe?" (one lock first; then per-size-class locks or per-thread caches.)
- "What if free is called twice?" (header magic, or a live table. Both of my allocators raise `RuntimeError("invalid or double free")`, and the demo asserts it.)
- "What does `malloc(0)` return?" (the chapter does not say; see section 5b. Ask what they want.)
- "Why is the pointer 1004 and not 1000?" (the 4-byte header comes first.)
- "Why best fit in the parking lot problem?" (smallest span that fits keeps big spans for trucks.)

## 9. Say it like this

> "A free list holds chunks with an address and a size. On malloc I pick a chunk by a strategy: first fit is fast, best fit wastes less per request but scans everything. I split the chunk and hide a header so free knows the size. On free I put the chunk back in address order and merge with touching neighbors, or the heap fragments. Buddy allocation rounds to powers of two and merges by flipping one address bit. Slab and size-class lists give O(1) for hot sizes. With threads I would start with one lock around the free list, then split by size class."
