# 13. Swapping: mechanisms and policies

**OSTEP chapters covered:** 21 (Beyond Physical Memory: Mechanisms), 22 (Beyond Physical Memory: Policies). Simulators from `ostep-homework`: `vm-beyondphys-policy/paging-policy.py` (policies FIFO, LRU, OPT, UNOPT, RAND, CLOCK; I ran it with `-a 1,2,3,2,1,4 -C 3 -p LRU -c`), `vm-smalltables/paging-multilevel-translate.py` (run, section 6b) and `vm-beyondphys/mem.c` (compiled and run for 3 seconds, section 6b).
**Python version:** 3.12. **Level:** from zero to interview.
**Back:** [12](./12-advanced-page-tables.md) | **Next:** [14 Complete VM systems](./14-complete-vm-systems.md)

---

## 1. The idea in plain words

The sum of all address spaces can be bigger than RAM. So the OS uses the disk as a backup place. That disk area is **swap space**. Pages move between RAM and swap in page-size units.

- **Mechanism (ch. 21):** how does the OS know a page is on disk, and how does it bring it back?
- **Policy (ch. 22):** when RAM is full, which page do we throw out?

The OS acts as if RAM is a **cache** for the disk. Same questions as any cache: what is the hit rate, what is the miss cost, and what do we evict?

## 2. Real-life analogy

A small desk (RAM) and a big warehouse (disk). The desk holds 3 books. To read a 4th you must put one back on the shelf. Fetching from the warehouse takes a walk of 10 minutes. Putting a book back that you scribbled on (dirty) needs extra work. Putting back a book you only read (clean) costs nothing.

| Analogy | Real part |
|---|---|
| Desk | physical memory |
| Warehouse | swap space on disk |
| Walk to the warehouse | page fault, disk I/O |
| Scribbled book | dirty page |
| Too many open projects, always fetching books | thrashing |
| The books on your desk for today's task | working set |

## 3. Diagram

```mermaid
flowchart TD
  A[Memory access] --> B{TLB hit?}
  B -->|yes| Z[Access memory]
  B -->|no| C{PTE valid?}
  C -->|no| S[Segmentation fault]
  C -->|yes| D{PTE present?}
  D -->|yes| E[Insert in TLB, retry]
  D -->|no| F[Page fault: OS handler]
  F --> G{Free frame?}
  G -->|no| H[Policy picks victim; write back if dirty]
  G -->|yes| I[Read page from swap using disk address in PTE]
  H --> I
  I --> J[Set present, PFN; retry instruction]
```

```
 PTE:  [ valid | present | dirty | accessed | prot | PFN-or-disk-address ]
        present = 1 -> page is in RAM
        present = 0 -> PFN field holds the swap address
```

## 4. Chapter 21: mechanisms

- **Swap space:** space on disk reserved for pages. Its size caps how many pages the system can hold in total. (Swap is not the only on-disk home; program code is also loaded from the binary file on disk.)
- **Present bit:** a PTE bit that says "in RAM". If the page is not present, the access causes a **page fault**.
- **Page fault:** control goes to the OS **page-fault handler** (even on hardware-managed TLBs, the OS handles it, because it needs disk I/O and policy). The PTE keeps the disk address of the page where the PFN usually sits.
- **Handler steps:** find a free frame (or evict), start the disk read, **block the process** (the CPU runs another process: this overlaps I/O with computation), when I/O finishes update the PTE (present = 1, PFN), retry the instruction. The retry may TLB-miss once more, then hit.
- **Three cases of an access:** TLB hit; TLB miss and present; TLB miss and not present (fault). Also the valid vs present difference: invalid means an illegal access (segmentation fault), not present means "fetch it".
- **When memory is full:** run a **replacement policy**. To avoid doing this in the fault path, the OS keeps a **low watermark (LW)** and **high watermark (HW)**. When free pages drop below LW, a background **swap daemon (page daemon)** evicts pages until HW pages are free. It can also group writes together.

## 5. Chapter 22: policies

Cache terms: hit, miss, **compulsory (cold-start) miss** (first touch), capacity miss, conflict miss.

| Policy | Rule | Notes |
|---|---|---|
| OPT (Belady's MIN) | evict the page used **furthest in the future** | best possible, cannot be built, used as a yardstick |
| FIFO | evict the oldest loaded page | simple; may evict a hot page; has **Belady's anomaly** |
| Random | evict a random page | simple, no corner cases, results vary run to run |
| LRU | evict the least recently used | uses history; has the **stack property**; costly to track exactly |
| Clock (approximate LRU) | pages in a circle with a **use bit**; the hand clears set bits and evicts the first clear one | cheap; a hardware use bit is set on each access |
| Clock with dirty bit | prefer pages that are not used **and clean** | a clean page can be dropped with no write |

**Other policies:** page selection (demand paging vs prefetching), write policy (cluster writes: one big write beats many small ones).

**Thrashing:** the working sets of running processes do not fit in RAM, so the system pages all the time. Remedies: **admission control** (run fewer processes so their working sets fit), or the Linux **out-of-memory killer**. The **working set** is the set of pages a process actively uses.

**Scan resistance:** modern systems add tweaks to LRU-like policies so one big sequential scan does not wipe the cache (ch. 22 summary).

## 6. Worked numbers

**Trace** `0 1 2 0 1 3 0 3 1 2 1`, 3 frames (chapter figures):

| Policy | Hits | Misses | Hit rate |
|---|---|---|---|
| OPT | 6 | 5 | 54.5% (85.7% if first-touch misses are ignored) |
| FIFO | 4 | 7 | 36.4% |
| LRU | 6 | 5 | 54.5% |
| Random | 2 to 6 across runs | | varies |

The chapter says OPT gets 85.7% when you ignore the compulsory misses. There are 4 distinct pages, so 4 compulsory misses, and 1 non-compulsory miss out of 7 non-compulsory accesses: 6/7 = 85.7%. FIFO: 4 hits out of 7 non-compulsory accesses = 57.1% (the chapter's number).

**Belady's anomaly** (trace 1 2 3 4 1 2 5 1 2 3 4 5, FIFO): 3 frames give 9 faults. 4 frames give 10 faults. More memory, more faults. LRU never does that.

**AMAT with disk** (chapter 22.1): `AMAT = T_M + P_miss x T_D`, T_M = 100 ns, T_D = 10 ms.

| P_miss | AMAT |
|---|---|
| 0 | 100 ns |
| 0.1 (the chapter's example) | 100 ns + 1 ms = about 1 ms |
| 0.001 | 100 ns + 10 us = 10.1 us |

A 0.1% miss rate makes memory about 101 times slower. Disk is that dominant.

**Dirty page cost.** Evicting a clean page: 0 disk writes. Evicting a dirty page: 1 write first, about 10 ms on the chapter's disk numbers. So a policy that prefers clean pages saves a write, if it does not hurt the hit rate too much.

**Clock walk-through.** 3 frames, trace 1 2 3 1 4. After loading 1, 2, 3 and touching 1, all use bits are 1. Page 4 faults: the hand clears bits for 1, 2, 3, comes back to 1 (now 0) and evicts **1**. True LRU would evict 2. So clock only **approximates** LRU. (The demo asserts both.)

**Thrashing math.** Each of two processes has a 4-page working set. RAM has 6 frames. 4 + 4 = 8 > 6. Run both: both fault constantly. Run one at a time: each fits (4 <= 6). That is admission control.

## 6b. Simulators run for real, thrashing numbers, and the OOM killer

### Multi-level translation: `paging-multilevel-translate.py`

Rules of this simulator (from its README): 32-byte pages, a 15-bit virtual address (5 bits directory index, 5 bits table index, 5 bits offset), 128 physical pages. A PDE and a PTE are each one byte: the top bit is VALID and the low 7 bits are the PFN. The program prints a memory dump and a page-directory base register (PDBR), then translates some addresses. I ran `python3 paging-multilevel-translate.py -s 0 -n 4 -c` (the memory dump is long, so I show only the answers). Real output:

```text
PDBR: 108  (decimal) [This means the page directory is held in this page]

Virtual Address 0x611c:
  --> pde index:0x18 [decimal 24] pde contents:0xa1 (valid 1, pfn 0x21 [decimal 33])
    --> pte index:0x8 [decimal 8] pte contents:0xb5 (valid 1, pfn 0x35 [decimal 53])
      --> Translates to Physical Address 0x6bc --> Value: 0x08
Virtual Address 0x3da8:
  --> pde index:0xf [decimal 15] pde contents:0xd6 (valid 1, pfn 0x56 [decimal 86])
    --> pte index:0xd [decimal 13] pte contents:0x7f (valid 0, pfn 0x7f [decimal 127])
      --> Fault (page table entry not valid)
Virtual Address 0x17f5:
  --> pde index:0x5 [decimal 5] pde contents:0xd4 (valid 1, pfn 0x54 [decimal 84])
    --> pte index:0x1f [decimal 31] pte contents:0xce (valid 1, pfn 0x4e [decimal 78])
      --> Translates to Physical Address 0x9d5 --> Value: 0x1c
Virtual Address 0x7f6c:
  --> pde index:0x1f [decimal 31] pde contents:0xff (valid 1, pfn 0x7f [decimal 127])
    --> pte index:0x1b [decimal 27] pte contents:0x7f (valid 0, pfn 0x7f [decimal 127])
      --> Fault (page table entry not valid)
```

Walk the first one by hand: `0x611c` = binary `11000 01000 11100`. Directory index 24, table index 8, offset 28. The PDE at index 24 of page 108 is `0xa1`: valid, PFN 0x21 (page 33). The PTE at index 8 of page 33 is `0xb5`: valid, PFN 0x35 (53). Physical address = 0x35 x 32 + 28 = 0x6bc. The byte there is `0x08`. The demo below repeats all four translations from the dumped pages and asserts the same results. Two of the four fault because the **PTE** is invalid (PDE valid, PTE not). A fault can also come from an invalid PDE.

### Thrashing, with numbers

Setup in the demo: 12 frames of RAM, global LRU. Each process loops over its own 4 pages (working set 4). Memory costs 100 ns, a disk read 10 ms (the chapter's numbers).

| Processes | Working sets total | Faults (of N x 5000 accesses) | AMAT |
|---|---|---|---|
| 1 | 4 pages | 4 of 5,000 (0.08%) | about 8.1 us |
| 2 | 8 pages | 8 of 10,000 (0.08%) | about 8.1 us |
| 3 | 12 pages, fits exactly | 12 of 15,000 (0.08%) | about 8.1 us |
| 4 | 16 pages, does not fit | **20,000 of 20,000 (100%)** | about 10 ms |

Going from 3 to 4 processes makes memory access over 1,000 times slower. Each process evicts the page the next one needs. This is **thrashing**. The CPU waits for the disk almost all the time, so useful work collapses. The cure from the chapter: **admission control**. Run fewer processes so their working sets fit (here, run 3 and the system is fast again). Doing less work well beats trying everything and doing it all slowly.

### The Linux out-of-memory (OOM) killer

Chapter 22.11 says that some Linux versions run an **out-of-memory killer** when memory is oversubscribed. It picks a memory-heavy process and kills it, which reduces pressure in a blunt way. The chapter's warning: it can kill something important, for example the X server, and then every program that needs the display stops. In an interview, say: swap and thrashing slow everything down, and the OOM killer is the last resort that ends one process to save the system. [GUESS: how it chooses its victim is not in the chapter, so I do not claim any scoring rule.]

### The homework program `mem.c`

`mem.c` (read in `ostep-homework/vm-beyondphys`) allocates an array of ints of the size you give (in MB) and then loops over it forever, adding one to each int, printing the time per loop and the bandwidth. The idea of the homework: make the array bigger than RAM and watch the bandwidth fall when the machine starts to swap. I compiled it and ran `./mem 50` for 3 seconds (50 MB fits in RAM here). Real output (the program only prints some loops):

```text
allocating 52428800 bytes (50.00 MB)
  number of integers in array: 13107200
loop 0 in 8.98 ms (bandwidth: 5565.99 MB/s)
loop 40 in 4.75 ms (bandwidth: 10531.04 MB/s)
loop 80 in 4.61 ms (bandwidth: 10845.84 MB/s)
loop 121 in 4.68 ms (bandwidth: 10679.05 MB/s)
loop 158 in 10.03 ms (bandwidth: 4986.57 MB/s)
loop 196 in 4.81 ms (bandwidth: 10403.57 MB/s)
loop 236 in 4.90 ms (bandwidth: 10210.09 MB/s)
loop 272 in 11.39 ms (bandwidth: 4389.00 MB/s)
loop 311 in 4.99 ms (bandwidth: 10027.98 MB/s)
loop 350 in 5.70 ms (bandwidth: 8771.76 MB/s)
loop 387 in 4.91 ms (bandwidth: 10183.32 MB/s)
loop 428 in 4.96 ms (bandwidth: 10086.83 MB/s)
loop 468 in 5.04 ms (bandwidth: 9926.41 MB/s)
loop 506 in 4.89 ms (bandwidth: 10223.03 MB/s)
loop 543 in 6.23 ms (bandwidth: 8025.84 MB/s)
```

I did **not** run an array bigger than RAM, because that could make my Mac swap hard. The loop times are machine-dependent and nothing in the demo depends on them. If you run it yourself with a size above your free memory, expect the bandwidth to drop a lot [GUESS: the README says to look for this; I did not measure it].

## 7. Runnable Python demo

Brute force: for OPT, scan the whole future for each eviction, O(n) per fault. It is only for studying. LRU thought process: an `OrderedDict` gives O(1) "move to end" and O(1) "oldest". For clock, one bit per page and a hand is O(1) amortized and needs no list reordering on a hit. That is why real systems pick clock over exact LRU. The same LRU structure is the interview problem [B10](../../../algorithm-coding/example-questions/B10-lru-cache.md).

No threads here. A real page daemon is a background thread: its lock would guard the free-frame list and the page table.

```python
"""Lesson 13 demo: page replacement policies, AMAT with disk, dirty pages, working set.

Single-threaded. Reproduces the OSTEP chapter 21 and 22 numbers:
trace 0,1,2,0,1,3,0,3,1,2,1 with 3 frames: OPT 6 hits, FIFO 4 hits, LRU 6 hits.
"""
import random
from collections import OrderedDict, deque


def simulate(policy, trace, frames, seed=0):
    """Return (hits, misses, evictions list). Policies: OPT FIFO LRU RAND CLOCK.

    Time per access: O(frames) for the scans below. Space: O(frames).
    """
    rng = random.Random(seed)
    mem = []            # pages in memory (order depends on policy)
    fifo = deque()
    lru = OrderedDict()
    use = {}            # CLOCK use bits
    hand = 0
    hits = misses = 0
    evicted = []
    for t, page in enumerate(trace):
        if page in mem:
            hits += 1
            if policy == "LRU":
                lru.move_to_end(page)
            if policy == "CLOCK":
                use[page] = 1
            continue
        misses += 1
        if len(mem) >= frames:
            if policy == "OPT":
                # Evict the page used furthest in the future (never used again = infinity).
                def next_use(p):
                    for k in range(t + 1, len(trace)):
                        if trace[k] == p:
                            return k
                    return float("inf")
                victim = max(mem, key=next_use)
            elif policy == "FIFO":
                victim = fifo.popleft()
            elif policy == "LRU":
                victim = next(iter(lru))
            elif policy == "RAND":
                victim = rng.choice(mem)
            elif policy == "CLOCK":
                # Sweep: a set use bit gets a second chance, a clear one is the victim.
                while True:
                    cand = mem[hand % len(mem)]
                    if use[cand]:
                        use[cand] = 0
                        hand += 1
                    else:
                        victim = cand
                        break
            else:
                raise ValueError(policy)
            evicted.append(victim)
            slot = mem.index(victim)
            mem[slot] = page            # new page takes the victim's slot
            if policy == "LRU":
                del lru[victim]
            if policy == "CLOCK":
                del use[victim]
                hand = slot + 1         # hand moves past the replaced slot
        else:
            mem.append(page)
        if policy == "FIFO":
            fifo.append(page)
        if policy == "LRU":
            lru[page] = True
        if policy == "CLOCK":
            use[page] = 1
    return hits, misses, evicted


def amat_disk(p_miss, t_mem_ns=100, t_disk_ns=10_000_000):
    """OSTEP 22.1: AMAT = T_M + P_miss * T_D."""
    return t_mem_ns + p_miss * t_disk_ns


def working_set_size(trace, t, delta):
    """Distinct pages among the last `delta` references ending at time t (inclusive)."""
    return len(set(trace[max(0, t - delta + 1): t + 1]))


class Pager:
    """Tiny pager with present bit, dirty bit and swap-space counters.

    Evicts clean pages first when it can (OSTEP 22.9), else the least recently used.
    """

    def __init__(self, frames):
        self.frames = frames
        self.resident = OrderedDict()  # page -> dirty flag, in LRU order
        self.disk_reads = 0
        self.disk_writes = 0

    def access(self, page, write=False):
        if page in self.resident:
            self.resident.move_to_end(page)
            if write:
                self.resident[page] = True
            return
        # Page fault: make room, then read the page from swap.
        if len(self.resident) >= self.frames:
            clean = [p for p, d in self.resident.items() if not d]
            victim = clean[0] if clean else next(iter(self.resident))
            if self.resident.pop(victim):
                self.disk_writes += 1   # dirty: must be written back first
        self.disk_reads += 1
        self.resident[page] = write


# Pages copied from the real output of
#   python3 paging-multilevel-translate.py -s 0 -n 4 -c
# (32-byte pages, 15-bit virtual address, 128 physical pages). Page number -> hex dump.
SIM_PAGES = {
    108: "83fee0da7fd47febbe9ed5ade4ac90d692d8c1f89fe1ede9a1e8c7c2a9d1dbff",
    33: "7f7f7f7f7f7f7f7fb57f9d7f7f7f7f7f7f7f7f7f7f7f7f7f7f7ff6b17f7f7f7f",
    53: "0f0c18090e121c0f081713071c1e191b09161b150e030d121c1d0e1a08181100",
    84: "7f7f7f7f7f7f7f7f7f7f7f7f7f7f7f7f7f7f7f7f7f7f7f7f7f947f7f7f7f7fce",
    78: "0e02171b1c1a1b1c100c1508191a1b121d110d141e1c1802120f131a07160306",
    86: "7f7f7f7f7f7f7fc57f7f7f7f7f7f7f7f7f7f7f7fca7f7fee7f7f7f7f7f7f7f7f",
    127: "7f7f7f7f7f7f7f7f7f7f7f7f7f7f7f7fdf7f7f7f7f7f7f7f7f7f7f7f7f957f7f",
}


def two_level_translate(pages, pdbr, va):
    """Walk the simulator's two-level table. Returns (physical address, value) or None on a fault.

    VA bits: 5 for the directory index, 5 for the table index, 5 for the offset.
    An entry is one byte: the top bit is VALID, the low 7 bits are the PFN.
    """
    pde = bytes.fromhex(pages[pdbr])[(va >> 10) & 31]
    if not pde >> 7:
        return None
    pte = bytes.fromhex(pages[pde & 0x7F])[(va >> 5) & 31]
    if not pte >> 7:
        return None
    pa = ((pte & 0x7F) << 5) | (va & 31)
    return pa, bytes.fromhex(pages[pte & 0x7F])[va & 31]


def thrash_run(nprocs, frames=12, working_set=4, rounds=5000):
    """Round-robin processes, each looping over its own `working_set` pages, one global LRU.

    Returns (faults, accesses).
    """
    trace = [(p, t % working_set) for t in range(rounds) for p in range(nprocs)]
    hits, misses, _ = simulate("LRU", trace, frames)
    return misses, hits + misses


def main():
    trace = [0, 1, 2, 0, 1, 3, 0, 3, 1, 2, 1]

    # ----- OSTEP figures 22.1, 22.2, 22.5: OPT, FIFO, LRU on the same trace -----
    h, m, _ = simulate("OPT", trace, 3)
    assert (h, m) == (6, 5)                      # 54.5%
    assert round(100 * h / len(trace), 1) == 54.5
    h, m, _ = simulate("FIFO", trace, 3)
    assert (h, m) == (4, 7)                      # 36.4%
    assert round(100 * h / len(trace), 1) == 36.4
    h, m, _ = simulate("LRU", trace, 3)
    assert (h, m) == (6, 5)                      # LRU matches OPT here
    # Compulsory (cold) misses: the first touch of each page. 4 distinct pages here.
    assert len(set(trace)) == 4
    # Random: OSTEP says some runs get 6 hits and some get 2.
    runs = [simulate("RAND", trace, 3, seed=s)[0] for s in range(200)]
    assert min(runs) >= 2 and max(runs) <= 6

    # ----- Belady's anomaly: FIFO gets worse with more frames -----
    belady = [1, 2, 3, 4, 1, 2, 5, 1, 2, 3, 4, 5]
    assert simulate("FIFO", belady, 3)[1] == 9
    assert simulate("FIFO", belady, 4)[1] == 10   # more frames, more misses
    # LRU has the stack property: it never gets worse.
    assert simulate("LRU", belady, 4)[1] <= simulate("LRU", belady, 3)[1]

    # ----- LRU's bad case: a loop over n+1 pages with n frames misses every time -----
    loop = [0, 1, 2, 3] * 5
    assert simulate("LRU", loop, 3)[0] == 0
    assert simulate("FIFO", loop, 3)[0] == 0
    # OPT keeps most pages and does much better.
    assert simulate("OPT", loop, 3)[0] > 5

    # ----- Clock approximates LRU -----
    t = [1, 2, 3, 1, 4]
    # LRU evicts 2 (least recently used). Clock sweeps, clears all bits, evicts 1.
    assert simulate("LRU", t, 3)[2] == [2]
    assert simulate("CLOCK", t, 3)[2] == [1]

    # ----- AMAT with a disk (OSTEP 22.1 numbers) -----
    assert amat_disk(0.0) == 100
    assert abs(amat_disk(0.1) - 1_000_100) < 1e-6          # about 1 ms
    assert abs(amat_disk(0.001) - 10_100) < 1e-6           # 10.1 microseconds
    # Even a 0.1% miss rate makes memory 101 times slower than 100 ns.
    assert round(amat_disk(0.001) / 100) == 101

    # ----- Dirty pages: writes cost an extra disk write on eviction -----
    p = Pager(2)
    p.access("a", write=True)   # dirty
    p.access("b")               # clean
    p.access("c")               # evicts clean b first, no write-back
    assert (p.disk_reads, p.disk_writes) == (3, 0)
    p.access("d")               # only a (dirty) and c (clean): c goes
    assert p.disk_writes == 0
    q = Pager(1)
    q.access("a", write=True)
    q.access("b")               # forced to evict dirty a: one write-back
    assert (q.disk_reads, q.disk_writes) == (2, 1)

    # ----- Working set and thrashing -----
    # One process loops over 4 pages: its working set is 4.
    ws = [0, 1, 2, 3] * 10
    assert working_set_size(ws, 20, 8) == 4
    # With 4 frames the loop only has 4 cold misses; with 3 frames it thrashes.
    assert simulate("LRU", ws, 4)[1] == 4
    assert simulate("LRU", ws, 3)[1] == len(ws)
    # Two such processes sharing 6 frames: each gets 3, both thrash (admission control would
    # run one at a time with 4 frames each... 4 + 4 = 8 > 6, so run only one).
    total_ws = 4 + 4
    frames = 6
    assert total_ws > frames
    # ----- Multi-level translation: the four addresses from the real simulator run -----
    assert two_level_translate(SIM_PAGES, 108, 0x611C) == (0x6BC, 0x08)
    assert two_level_translate(SIM_PAGES, 108, 0x17F5) == (0x9D5, 0x1C)
    # PDE valid but PTE invalid: a fault. PDE is valid here too, the page of PTEs is missing a mapping.
    assert two_level_translate(SIM_PAGES, 108, 0x3DA8) is None
    assert two_level_translate(SIM_PAGES, 108, 0x7F6C) is None

    # ----- Thrashing: 12 frames, each process loops over 4 pages (working set 4) -----
    t_ns, d_ns = 100, 10_000_000       # memory 100 ns, disk 10 ms (OSTEP 22.1)
    results = {}
    for n in (1, 2, 3, 4):
        faults, total = thrash_run(n)
        results[n] = (faults, total)
        assert total == n * 5000
    # Up to 3 processes the working sets (3 x 4 = 12 pages) fit: only first-touch faults.
    assert [results[n][0] for n in (1, 2, 3)] == [4, 8, 12]
    # With 4 processes, 16 pages do not fit in 12 frames: LRU faults on EVERY access.
    assert results[4][0] == results[4][1] == 20000
    amat3 = t_ns + results[3][0] / results[3][1] * d_ns
    amat4 = t_ns + results[4][0] / results[4][1] * d_ns
    assert round(amat3) == 8100            # about 8.1 microseconds
    assert amat4 == t_ns + d_ns            # about 10 milliseconds
    assert amat4 / amat3 > 1000            # over a thousand times slower
    # Admission control: run 3 of the 4 and the system is fast again.
    assert results[3][0] / results[3][1] < 0.001
    print("all asserts passed")


if __name__ == "__main__":
    main()
```

**Test run** (real output):

```text
all asserts passed
[exit code 0]
```

## 8. Common mistakes

- Mixing up **TLB miss** (a table walk) with **page fault** (a disk read).
- Mixing up **invalid** (illegal, segmentation fault) with **not present** (legal but on disk).
- Saying LRU is optimal. OPT is optimal, and it needs the future.
- Saying more RAM always means fewer faults. That fails for FIFO.
- Forgetting the cold-start misses in a hit-rate calculation.
- Forgetting that a dirty page needs a write-back.
- Calling the swap daemon part of the hardware.

## 9. How it shows up in the interview

**Question files:**

- [B10 LRU cache](../../../algorithm-coding/example-questions/B10-lru-cache.md): the exact data structure (hash map plus doubly linked list, or `OrderedDict`) behind LRU replacement.
- [B18 snapshot array](../../../algorithm-coding/example-questions/B18-snapshot-array.md) and [A17 snapshot map](../../example-questions/A17-snapshot-map.md): copy-on-write style ideas; see [14](./14-complete-vm-systems.md).
- [M01 OS and threading MCQs](../../example-questions/M01-os-and-threading-mcqs.md).

**OA-style MCQs**

1. Which policy needs knowledge of the future?
   a) LRU  b) FIFO  c) OPT  d) Clock.
   **Answer: c.**
2. A reference string has one more page than there are frames, in a loop. Which policy misses every time?
   a) OPT  b) LRU  c) Random  d) none.
   **Answer: b.** LRU always evicts the page that is needed next.
3. The PTE has valid = 1 and present = 0. What happens?
   a) segmentation fault  b) page fault, the OS loads the page  c) TLB hit  d) process is killed.
   **Answer: b.**
4. P_miss = 0.01, T_M = 100 ns, T_D = 5 ms. AMAT?
   a) 50.1 us  b) 50,100 ns  c) 5 ms  d) both a and b.
   **Answer: d.** 100 + 0.01 x 5,000,000 = 50,100 ns = 50.1 us.
5. What does the system do about thrashing?
   a) add a TLB  b) run fewer processes (admission control)  c) bigger pages only  d) turn off swap.
   **Answer: b.**

**Likely follow-ups**

- "Why do real systems use clock instead of LRU?" (tracking exact order on every memory access is too costly.)
- "Why does the OS evict in the background?" (so the fault path does not wait for a write.)
- "What is a working set?" (pages used in a recent window; if the sum is bigger than RAM, you thrash.)
- "How do you implement LRU in O(1)?" (hash map plus doubly linked list; see B10.)

## 10. Say it like this

> "Pages can live in RAM or in swap. The PTE has a present bit. If it is clear, the access page-faults, the OS finds a free frame, reads the page from swap while another process runs, updates the PTE and retries. If RAM is full a policy chooses a victim. OPT evicts the page needed furthest ahead, so it is only a benchmark. FIFO is simple but can get worse with more memory. LRU uses history. Real systems use clock, which uses a use bit and a hand, and prefer clean pages because they cost no write. A disk miss costs about 10 ms against 100 ns, so even a 0.1% miss rate makes memory about 100 times slower. If working sets do not fit, the system thrashes, and the fix is to run fewer processes."
