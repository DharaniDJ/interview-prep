# 16. CPU caches: hierarchy, locality, cache lines, coherence and false sharing

**OSTEP chapters connected:** 19 (TLBs: the same caching and locality ideas), 22 (policies: cache management, hit rate and AMAT), 24 (the summary dialogue where odd memory timings turn out to be TLB misses). OSTEP has no separate CPU-cache chapter in this range. The cache numbers come from the source below.
**Sources opened for this lesson:**
- [Latency numbers every programmer should know, by Jeff Dean and Peter Norvig, gist by jboner](https://gist.github.com/jboner/2841832) (I fetched the raw text; numbers are marked "~2012 except when noted").
- [The shorter "humanized" gist by hellerbarde](https://gist.github.com/hellerbarde/2843375) (same table; I fetched it too).
- The everyday analogies below are **my own** (they are not from those sources).

**Python version:** 3.12. **Level:** from zero to interview.
**Back:** [15](./15-python-memory-heap-stack-gc.md) | **Next:** [17 Virtual machines](./17-virtual-machines-appendix.md)

---

## 1. The idea in plain words

Main memory is slow compared with the CPU. A **cache** is a small, fast memory that keeps copies of recently used data. Modern CPUs have several levels: L1 (smallest, fastest), L2, often L3, then main memory.

Why does it work? **Locality**:

- **Temporal locality:** if you used it just now, you will likely use it again soon.
- **Spatial locality:** if you used address x, you will likely use x + 1 soon.

The cache moves data in **cache lines**, not single bytes. A common line size is 64 bytes [GUESS: true for most x86 CPUs; I did not open a vendor manual]. On the Apple-silicon Mac where I ran this lesson, `sysctl hw.cachelinesize` printed **128** (and `hw.l1dcachesize` printed 65536, `hw.pagesize` printed 16384). So the line size depends on the CPU: check yours. With 64-byte lines, one miss brings in 16 four-byte ints, and the next 15 reads of neighbors are hits. With 128-byte lines it is 32 ints. The demo takes the line size as a parameter and uses 64.

## 2. Latency numbers (source: the gists above)

| Operation | Time | Times L1 |
|---|---|---|
| L1 cache reference | 0.5 ns | 1x |
| Branch mispredict | 5 ns | 10x |
| L2 cache reference | 7 ns | 14x |
| Mutex lock/unlock | 25 ns | 50x |
| Main memory reference | 100 ns | 200x |
| Read 4 KB randomly from SSD | 150,000 ns (150 us) | 300,000x |
| Read 1 MB sequentially from memory | 250,000 ns (250 us) | |
| Round trip in the same datacenter | 500,000 ns (0.5 ms) | |
| Disk seek | 10,000,000 ns (10 ms) | 20,000,000x |

The jboner gist says the table is about 2012 and the SSD figures assume about 1 GB/s. Today's CPUs are different in detail, but the **ratios** still teach the right lesson: each step down is about 10 to 100 times slower. I did not find a source in this task for the numbers of a specific modern CPU, so treat these as orders of magnitude.

## 3. Real-life analogy (mine, not from the sources)

Stretch time: let **0.5 ns be 1 second**. Then:

| Where the data is | Real time | Scaled time | Everyday picture |
|---|---|---|---|
| L1 | 0.5 ns | 1 second | the pen in your hand |
| L2 | 7 ns | 14 seconds | the notebook on your desk |
| Main memory | 100 ns | 200 seconds (about 3 minutes) | the book on a shelf in the next room |
| SSD random read | 150 us | 300,000 seconds (about 3.5 days) | ordering from a shop and waiting |
| Disk seek | 10 ms | 20,000,000 seconds (about 231 days) | a parcel from another continent by boat |

(Arithmetic: scale factor is 1 s / 0.5 ns = 2,000,000,000. 100 ns x that factor = 200 s. 150,000 ns x factor = 300,000 s = 3.47 days. 10,000,000 ns x factor = 20,000,000 s = 231 days.)

A cache line is like a **tray**: you ask for one cookie from the next room, and the helper brings the whole tray of 16.

## 4. Diagram

```
   CPU core
   +--------+
   | regs   |
   | L1 32K |  0.5 ns        (per core)
   | L2     |  7 ns          (per core or shared, depends on the CPU)
   +---+----+
       |
     L3 (shared)               (bigger, slower)
       |
   Main memory   100 ns
       |
   SSD  150 us          Disk  10 ms
```

```mermaid
flowchart LR
  CPU --> L1 -->|miss| L2 -->|miss| L3 -->|miss| RAM[Main memory] -->|page fault| Disk
```

The L1/L2/L3 sizes in the sketch are only for shape. Real sizes depend on the CPU.

## 5. Cache design words

| Term | Meaning |
|---|---|
| Cache line | the unit moved between levels (often 64 bytes) |
| Direct-mapped | each line can go in exactly one place |
| N-way set associative | each line can go in any of N places in one set |
| Fully associative | any place (the TLB in lesson 11 is like this) |
| Compulsory miss | first touch |
| Capacity miss | working set is bigger than the cache |
| Conflict miss | too many hot lines map to the same set |
| Write-back | writes go to the cache first, written to memory on eviction (dirty bit) |

The set index is `(address / line_size) mod number_of_sets`. If your stride makes many addresses map to the same set, you get conflict misses even though the cache is mostly empty. The demo shows it.

## 6. Coherence and false sharing

Each core has its own L1 and L2. If two cores cache the same line, they must agree on its contents. This is **cache coherence**. A common protocol idea (MSI / MESI) [GUESS: from memory, not from a source I opened; the lesson's model is a simplified MSI]:

- A line can be **Modified** (this core has the only, changed copy), **Shared** (clean copies in several caches), or **Invalid**. (MESI adds **Exclusive**.)
- To **write**, a core needs the line as Modified. It sends an **invalidate** to other cores that hold it. Those copies become Invalid.

**False sharing:** two threads write **different variables** that sit in the **same cache line**. The variables are independent, but the line bounces between cores on every write. Each bounce costs a coherence transfer (a cross-core cache access [GUESS: tens to hundreds of nanoseconds, I have no source for a number]).

**Fix:** pad or align hot per-thread data so each item has its own cache line (e.g. 64 bytes apart), or keep per-thread counters and add them at the end. **True sharing** (all threads update one counter) is not fixed by padding. It needs a different design (per-thread counters, sharding).

**In Python:** you cannot show this with threads. The GIL lets one thread run bytecode at a time, and a Python int is a heap object, not a raw slot in an array. The demo therefore simulates the protocol and counts invalidations. In C, Java or Go, false sharing is real. Mention this in an interview, with the fix. The multi-thread locking lessons are in [03 locks](../2-concurrency/03-locks.md) and [04 lock-based data structures](../2-concurrency/04-lock-based-data-structures.md). OSTEP's approximate (sloppy) counter, which keeps a counter per CPU, is the standard example of avoiding one hot line.

## 7. Worked numbers

**Matrix walk** (the demo): 256 x 256 ints of 4 bytes = 256 KB. Cache: 32 KB, 64-byte lines, 8-way. Number of lines = 32768 / 64 = 512. Sets = 512 / 8 = 64.

| Walk | Misses | Miss rate | Why |
|---|---|---|---|
| By rows | 4096 | 6.25% | 16 ints per line: 1 miss in 16 (65,536 / 16 = 4,096). Only first-touch misses. |
| By columns | 65,536 | 100% | Row = 256 x 4 = 1024 bytes = 16 lines. Every access in a column lands in set 0, 16, 32 or 48. Only 4 sets x 8 ways = 32 lines are usable. A column needs 256 lines. They evict each other. |
| By columns, rows padded to 272 ints | fewer than 100% | row = 1088 bytes = 17 lines, so sets spread out | |

**Average access time (AMAT).** `AMAT = L1 + miss1 x (L2 + miss2 x memory)`. With L1 0.5 ns, L2 7 ns, memory 100 ns (from the table), and my example miss rates miss1 = 5%, miss2 = 20%:
`0.5 + 0.05 x (7 + 0.20 x 100) = 0.5 + 0.05 x 27 = 1.85 ns`.
If miss2 becomes 50%: `0.5 + 0.05 x (7 + 50) = 3.35 ns`. A small change in the lower miss rate nearly doubles the average.

**False sharing count.** Two cores write 1,000 times each, alternating. Same line: 1,999 invalidations (every write after the first moves the line). Counters 64 bytes apart: 0.

**Same idea as a TLB:** lesson 11's 70% hit rate on the 10-int array is spatial locality at page level.

**Row by row vs column by column in Python (real timing, this Mac).** A list of lists of 2000 x 2000 ints. Python lists hold pointers, and each int is its own object, so this is not a flat array. Still, walking one row list keeps the pointer array hot, while walking down a column jumps to a new row list on each step. In one run I got (best of 3, not asserted; the Test run below is another run): by rows 0.120 s, by columns 0.417 s, a ratio of 3.5x. The same answer both ways (the script asserts the sums match). The exact times change from run to run. In C with a flat array the gap is usually bigger because there is no interpreter cost to hide it [GUESS: I did not measure C].

## 8. Runnable Python demo

Brute force: just run the loops and time them. In Python the timing is noisy, because interpreter overhead hides the cache effect. The better approach is to model the cache and count hits and misses, which is deterministic. The model is a set-associative cache with LRU per set (O(1) per access). The two-core model counts invalidations. No threads are used, so no locks are needed.

```python
"""Lesson 16 demo: CPU cache model, locality, cache lines, coherence and false sharing.

Everything here is a SIMULATION, run on one thread. Python threads cannot show real
false sharing: the GIL, the interpreter and boxed ints hide the effect. The simulation
counts what the hardware protocol would do. Timing prints at the end are information only.
"""
import time
from array import array
from collections import OrderedDict


class Cache:
    """Set-associative cache with LRU inside each set.

    size and line are in bytes. ways = lines per set.
    Time per access O(1). Space O(number of lines).
    """

    def __init__(self, size, line=64, ways=8):
        self.line = line
        self.ways = ways
        self.nsets = size // line // ways
        self.sets = [OrderedDict() for _ in range(self.nsets)]
        self.hits = 0
        self.misses = 0

    def access(self, addr):
        line_no = addr // self.line        # the cache moves whole lines, not bytes
        s = self.sets[line_no % self.nsets]
        if line_no in s:
            s.move_to_end(line_no)
            self.hits += 1
        else:
            self.misses += 1
            if len(s) >= self.ways:
                s.popitem(last=False)      # evict the least recently used line in the set
            s[line_no] = True

    def miss_rate(self):
        return self.misses / (self.hits + self.misses)


def walk(n_rows, row_len, order, elem=4, cache=None):
    """Touch an n_rows x row_len matrix of `elem`-byte items, row by row or column by column."""
    cache = cache or Cache(32 * 1024, 64, 8)
    for a in range(n_rows):
        for b in range(n_rows):
            i, j = (a, b) if order == "row" else (b, a)
            cache.access((i * row_len + j) * elem)
    return cache


class TwoCoreCaches:
    """Very small MSI-style model for 2 cores and 64-byte lines.

    A write needs the line in state M (modified). If the other core holds it, that copy is
    invalidated. We count invalidations and line transfers between cores.
    """

    def __init__(self, line=64):
        self.line = line
        self.state = [dict(), dict()]  # per core: line -> "S" or "M"
        self.invalidations = 0
        self.transfers = 0

    def read(self, core, addr):
        ln = addr // self.line
        other = 1 - core
        if ln in self.state[core]:
            return
        if self.state[other].get(ln) == "M":
            self.state[other][ln] = "S"    # other core must share its modified copy
            self.transfers += 1
        self.state[core][ln] = "S"

    def write(self, core, addr):
        ln = addr // self.line
        other = 1 - core
        if self.state[core].get(ln) == "M":
            return                         # already owned: no traffic
        if ln in self.state[other]:
            del self.state[other][ln]      # invalidate the other copy
            self.invalidations += 1
            self.transfers += 1
        self.state[core][ln] = "M"


def amat(l1_ns, l2_ns, mem_ns, miss1, miss2):
    """Average access time: L1 + miss1 * (L2 + miss2 * memory)."""
    return l1_ns + miss1 * (l2_ns + miss2 * mem_ns)


def main():
    # ----- Cache lines: 64-byte line holds 16 four-byte ints -----
    assert 64 // 4 == 16
    row = walk(256, 256, "row")
    # One miss per line, then 15 hits: miss rate 1/16 = 6.25%. Only cold misses.
    assert row.misses == 256 * 256 // 16 and row.miss_rate() == 1 / 16
    # Column order: stride of 1024 bytes = 16 lines, so all accesses land in 4 of 64 sets.
    col = walk(256, 256, "col")
    assert col.miss_rate() == 1.0          # every access misses (conflict misses)
    # Padding each row by 16 ints changes the stride to 1088 bytes (17 lines): sets spread out.
    padded = walk(256, 272, "col")
    assert padded.miss_rate() < col.miss_rate()
    # Total bytes: 256 x 256 x 4 = 256 KB, the cache holds 32 KB. Capacity misses were possible.
    assert 256 * 256 * 4 == 256 * 1024

    # ----- Multi-level AMAT with the numbers from the latency table (source in the lesson) -----
    # L1 0.5 ns, L2 7 ns, main memory 100 ns. Miss rates are my example values.
    assert abs(amat(0.5, 7, 100, 0.05, 0.20) - 1.85) < 1e-9
    # If the L2 miss rate goes from 20% to 50%, the average gets worse by 0.05 x 0.3 x 100 = 1.5 ns.
    assert abs(amat(0.5, 7, 100, 0.05, 0.50) - 3.35) < 1e-9
    # Memory is 200x L1 and about 14x L2 (100 / 0.5, 100 / 7).
    assert 100 / 0.5 == 200 and round(100 / 7) == 14

    # ----- False sharing: two cores increment two DIFFERENT counters -----
    # Layout A: counters 8 bytes apart, so they share one 64-byte line.
    shared = TwoCoreCaches()
    n = 1000
    for _ in range(n):
        shared.write(0, 0)    # core 0 owns counter at address 0
        shared.write(1, 8)    # core 1 owns counter at address 8 (same line)
    assert shared.invalidations == 2 * n - 1   # the line ping-pongs on every write
    # Layout B: padded to 64 bytes, so each counter has its own line.
    padded_c = TwoCoreCaches()
    for _ in range(n):
        padded_c.write(0, 0)
        padded_c.write(1, 64)
    assert padded_c.invalidations == 0
    # True sharing (same counter) also ping-pongs, but then the sharing is real.
    true_share = TwoCoreCaches()
    for _ in range(n):
        true_share.write(0, 0)
        true_share.write(1, 0)
    assert true_share.invalidations == 2 * n - 1
    # Read-only sharing is cheap: both cores can hold the line as S.
    ro = TwoCoreCaches()
    for _ in range(n):
        ro.read(0, 0)
        ro.read(1, 8)
    assert ro.invalidations == 0 and ro.transfers == 0

    # ----- Row-major vs column-major sum of a list of lists (timing printed, NOT asserted) -----
    n = 2000
    grid = [[i * n + j for j in range(n)] for i in range(n)]

    def sum_rows():
        # Inner loop walks one row list: neighbours in the pointer array, good locality.
        s = 0
        for i in range(n):
            row = grid[i]
            for j in range(n):
                s += row[j]
        return s

    def sum_cols():
        # Inner loop jumps to a different row list on every step: poor locality.
        s = 0
        for j in range(n):
            for i in range(n):
                s += grid[i][j]
        return s

    def best_of(fn, tries=3):
        best = float("inf")
        result = None
        for _ in range(tries):
            t0 = time.perf_counter()
            result = fn()
            best = min(best, time.perf_counter() - t0)
        return best, result

    t_rows, s_rows = best_of(sum_rows)
    t_cols, s_cols = best_of(sum_cols)
    # The answers must match. The times are machine-dependent and are only printed.
    assert s_rows == s_cols == n * n * (n * n - 1) // 2
    print(f"list of lists, by rows   : {t_rows:.3f} s (best of 3)")
    print(f"list of lists, by columns: {t_cols:.3f} s (best of 3), ratio {t_cols / t_rows:.1f}x")

    # ----- Timing, printed only (machine-dependent, NOT asserted) -----
    N = 1500
    flat = array("i", range(N * N))
    t0 = time.perf_counter()
    by_rows = sum(sum(flat[i * N:(i + 1) * N]) for i in range(N))
    t1 = time.perf_counter()
    by_cols = sum(sum(flat[j::N]) for j in range(N))
    t2 = time.perf_counter()
    assert by_rows == by_cols
    print(f"sum by rows   : {t1 - t0:.4f} s")
    print(f"sum by columns: {t2 - t1:.4f} s (strided slices; interpreter overhead also counts)")
    print("all asserts passed")


if __name__ == "__main__":
    main()
```

**Test run** (real output; the four timing lines change from run to run and are not asserted):

```text
list of lists, by rows   : 0.117 s (best of 3)
list of lists, by columns: 0.407 s (best of 3), ratio 3.5x
sum by rows   : 0.0315 s
sum by columns: 0.0419 s (strided slices; interpreter overhead also counts)
all asserts passed
[exit code 0]
```

## 9. Common mistakes

- Saying the cache stores single bytes. It stores **lines**.
- Looping over a 2D array column by column (in a row-major layout) and wondering why it is slow.
- Saying false sharing means two threads write the **same** variable. That is true sharing.
- Using a mutex to "fix" false sharing. Padding fixes it.
- Quoting the latency table as exact for today's CPU.
- Mixing up the **TLB** (caches translations) and the **data cache** (caches data). Both exist and both can miss.
- Forgetting that Python's list of ints is a list of **pointers** to objects scattered over the heap. Locality in Python is much worse than in C. Use `array`, `bytearray`, or NumPy for numbers.

## 10. How it shows up in the interview

**Question files:**

- [A05 bounded queue and thread pool](../../example-questions/A05-bounded-queue-and-thread-pool.md): head and tail counters that sit in one line can false-share.
- [A14 atomic stack with CAS](../../example-questions/A14-atomic-stack-cas.md): CAS on one hot variable is true sharing, and it limits scaling.
- [A16 two queues one array](../../example-questions/A16-two-queues-one-array.md): array layout and locality.
- [B10 LRU cache](../../../algorithm-coding/example-questions/B10-lru-cache.md): why a linked list is cache-unfriendly versus an array.
- [M01 OS and threading MCQs](../../example-questions/M01-os-and-threading-mcqs.md).

**OA-style MCQs**

1. A 64-byte line holds 4-byte ints. A sequential scan of a big array has what miss rate (cold misses only)?
   a) 1/4  b) 1/8  c) 1/16  d) 1/64.
   **Answer: c.**
2. Two threads increment two separate counters, 8 bytes apart. It runs slowly. Likely reason?
   a) deadlock  b) false sharing  c) a page fault  d) the GIL only.
   **Answer: b.** (In C or Java. In CPython the GIL is the bigger limit, as section 6 says.)
3. Which is the best fix for the case above?
   a) a mutex  b) pad each counter to its own cache line  c) a bigger stack  d) more threads.
   **Answer: b.**
4. L1 0.5 ns, L2 7 ns, memory 100 ns, miss1 10%, miss2 50%. AMAT?
   a) 6.2 ns  b) 7.0 ns  c) 57 ns  d) 10 ns.
   **Answer: a.** 0.5 + 0.1 x (7 + 0.5 x 100) = 0.5 + 5.7 = 6.2.
5. Which access pattern has better spatial locality?
   a) pointer chasing in a linked list  b) walking an array in order  c) random array access  d) hash table lookups.
   **Answer: b.**

**Likely follow-ups**

- "Why is iterating a 2D array row by row faster?" (cache lines, prefetching.)
- "What is false sharing, and how do you detect and fix it?" (profile cache-line contention; pad or align; per-thread data.)
- "Why can a linked list be slow even with the same big-O?" (poor locality, one cache miss per node.)
- "What is cache coherence?" (the protocol that keeps core caches consistent.)
- "How does the TLB relate to the cache?" (both are caches; the TLB caches translations: [11](./11-paging-and-tlbs.md).)

## 11. Say it like this

> "Memory is about 200 times slower than L1, roughly 100 ns against 0.5 ns, using the well-known latency table. Caches hide that with locality. They move 64-byte lines, so walking an array in order has one miss per 16 ints, while a bad stride can miss every time. Each core has its own cache, and a coherence protocol keeps them consistent: a write invalidates the other copies. False sharing is when two threads write different variables on the same line, so the line bounces between cores. The fix is padding, or per-thread data merged at the end. In Python I cannot show it with threads, because of the GIL, so I would model the protocol or say how I would test it in a language without a GIL."
