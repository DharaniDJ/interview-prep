# 11. Paging and TLBs

**OSTEP chapters covered:** 18 (Paging: Introduction), 19 (Paging: Faster Translations, TLBs). Simulator read: `ostep-homework/vm-paging/paging-linear-translate.py` (options: page size, address space size, physical size, `-u` percent valid, `-c` solve).
**Python version:** 3.12. **Level:** from zero to interview.
**Back:** [10](./10-free-space-management.md) | **Next:** [12 Advanced page tables](./12-advanced-page-tables.md)

---

## 1. The idea in plain words

**Paging** cuts the virtual address space into equal **pages**, and physical memory into equal **page frames** of the same size. Any page can go in any frame. There is no external fragmentation, because all pieces have one size, and the OS does not need to know how the heap and stack grow.

The OS keeps a **page table** per process. It maps **VPN** (virtual page number) to **PFN** (page frame number). A virtual address is split in two:

```
 virtual address = [ VPN | offset ]
 physical address = [ PFN | offset ]     (the offset does not change)
```

Problem: a page table is big and lives in memory, so each access needs an **extra memory read**. Paging alone is too slow. The fix is a **TLB** (translation-lookaside buffer), a small, fast hardware cache of recent translations. The better name is "address-translation cache".

## 2. Real-life analogy

A library with a huge card catalog in the basement (page table). Going down for every book is slow. So the clerk keeps a sticky note pad at the desk with the last 64 books asked about (TLB). Most of the time the answer is on the pad.

| Analogy | Real part |
|---|---|
| Book title | VPN |
| Shelf number | PFN |
| Position on the shelf | offset |
| Basement catalog | page table in memory |
| Sticky notes at the desk | TLB |
| Not on the notes: go down | TLB miss |

## 3. Diagram

```
 VA = 21 in a 64-byte space, 16-byte pages (6-bit address)

   bit: 5 4 | 3 2 1 0
        0 1 | 0 1 0 1        VPN = 01 = 1, offset = 0101 = 5
            |
            v   page table (OSTEP fig): 0->3, 1->7, 2->5, 3->2
          PFN = 7 = 111
   PA  = 111 0101 = 1110101 = 117
```

```mermaid
flowchart TD
  A[Virtual address] --> B[Get VPN]
  B --> C{In TLB?}
  C -->|hit| D[PFN from TLB]
  C -->|miss| E[Read PTE from page table in memory]
  E --> F{Valid and allowed?}
  F -->|no| G[Fault]
  F -->|yes| H[Put in TLB, retry]
  H --> D
  D --> I[PA = PFN and offset, access memory]
```

## 4. The OSTEP ideas

### Ch. 18: paging

- **Page table entry (PTE) bits:** valid, protection (read, write, execute), present (in RAM or swapped out), dirty, accessed (reference). Valid is not the same as present (see [13](./13-swapping-mechanisms-and-policies.md)).
- **Where does the page table live?** In memory the OS manages. The hardware has a **page-table base register (PTBR)**.
- **Without a TLB, each access is two reads:** one for the PTE, one for the data. The chapter's memory trace of `array[i] = 0` shows how many extra reads this adds.
- **Size problem:** 32-bit space, 4 KB pages: 20-bit VPN, so 2^20 PTEs, at 4 bytes each = 4 MB per process. 100 processes = 400 MB. Fixed in [lesson 12](./12-advanced-page-tables.md).

### Ch. 19: TLBs

- **Algorithm:** extract VPN, look in the TLB. Hit: build PA. Miss: read the PTE, check valid and protection, insert into the TLB, retry the instruction.
- **Locality is why it works.** Spatial locality: nearby bytes share a page. Temporal locality: you reuse what you just used.
- **Who handles a miss?** Older CISC hardware (x86) walks the page table itself. RISC machines like MIPS use a **software-managed TLB**: it traps into the OS, which fills the TLB.
- **TLB entry:** VPN, PFN, and other bits: valid, protection, ASID, dirty. A TLB valid bit is not a page-table valid bit.
- **Context switch problem.** The new process uses the same VPNs for different frames. Two cures: **flush** the TLB on every switch (many misses afterward), or tag entries with an **ASID** (address-space ID) so both processes can coexist. A global bit marks shared pages.
- **Replacement:** LRU or random. A loop over n+1 pages with an n-entry TLB makes LRU miss every time, while random does better.
- **Real TLB:** MIPS R4000 entry: 19-bit VPN, up to 24-bit PFN, G, 8-bit ASID, and C, D, V bits.
- From the summary dialogue (ch. 24): a TLB miss was the answer when memory timings were slower than expected. Know your working set against the TLB **coverage** (reach).

## 5. Worked numbers

**Translation.** VA 21, 16-byte pages. 16 = 2^4, so 4 offset bits. 21 = 010101. VPN = 01 = 1, offset = 0101 = 5. PFN 7. PA = 7 x 16 + 5 = 117. ✔ (matches the chapter.)

**Page table size.** 32-bit VA, 4 KB pages.
- VPN bits = 32 - 12 = 20, entries = 2^20 = 1,048,576.
- Size = 1,048,576 x 4 B = 4 MB per process. For 100 processes: 400 MB.
- On a machine with 1 GB of RAM, 400 MB of tables would be 400 / 1024 = about 39% of memory (my arithmetic).

**TLB hit rate (OSTEP array example).** 10 ints of 4 bytes starting at VA 100, 16-byte pages. Pages: 96 to 111 (VPN 6) holds a[0..2]; 112 to 127 (VPN 7) holds a[3..6]; 128 to 143 (VPN 8) holds a[7..9]. Results: miss, hit, hit, miss, hit, hit, hit, miss, hit, hit = 7/10 = **70%**. Read it again soon after: 10/10 hits.

**Average memory access time (AMAT).** Assume TLB lookup 1 ns, memory 100 ns (my example numbers, round values in the style of the latency table in [lesson 16](./16-cpu-caches-locality-false-sharing.md)).

```
 AMAT = TLB + memory + (1 - hit rate) x memory      (one-level page table)
```

| Hit rate | AMAT |
|---|---|
| 0% (no TLB help) | 1 + 100 + 100 = 201 ns |
| 70% | 1 + 100 + 30 = 131 ns |
| 99% | 1 + 100 + 1 = 102 ns |
| 100% | 101 ns |

So going from 70% to 99% cuts the access time by (131 - 102) / 131 = about 22%. With 4 bytes per int and 4 KB pages, a sequential scan touches 1024 ints per page, so the first access misses and 1023 hit: hit rate = 1023 / 1024 = 99.9%.

**TLB reach.** 64 entries x 4 KB = 256 KB. With 2 MB huge pages it is 64 x 2 MB = 128 MB. A working set bigger than the reach misses a lot.

## 5b. Hard follow-ups with numbers

**What does a TLB miss cost with a multi-level table?** Each level is one memory read. A miss on a 4-level table (the x86-64 shape, [lesson 14](./14-complete-vm-systems.md)) needs up to **4 reads for the walk, then 1 read for the data**.

| Hit rate | 1 level | 4 levels |
|---|---|---|
| 99% | 102 ns | 105 ns |
| 90% | 111 ns | 141 ns |
| 0% (every access misses) | 201 ns | 501 ns |

(Formula: `TLB + memory + (1 - hit rate) x levels x memory`, TLB 1 ns, memory 100 ns. These are my example numbers. Real CPUs also cache the upper levels of the walk, but I did not open a source for that, so I do not count it here.) A hit costs 101 ns, so one miss on 4 levels is about 5 times a hit. This is why the TLB hit rate matters more as tables get deeper.

**Flush or ASID on a context switch, with numbers.** Two processes take turns. Each turn is 12 accesses over 6 pages (each page twice). 20 turns, so 240 accesses. TLB size 16.

| Method | Misses | Hit rate | AMAT (1 level) |
|---|---|---|---|
| Flush at every switch | 120 (6 cold misses per turn) | 50% | 151 ns |
| ASID tags, no flush | 12 (6 per process, once) | 95% | 106 ns |

ASIDs keep each process's entries alive across switches. The chapter says the OS can use an address-space identifier so the same VPN of two processes can sit in the TLB together. A **global bit** marks pages shared by all processes, and then the ASID is ignored (MIPS entry, ch. 19).

**TLB shootdown.** Each core has its own TLB. If the OS unmaps or changes a page that other cores may have cached, those cores must drop the stale entry, or they keep using the old frame. The core that changed the mapping sends a message to each core that may hold it (an inter-processor interrupt, IPI). In the demo, 4 cores all cached VPN 7. Unmapping it costs 3 messages (the 3 remote cores). [GUESS: OSTEP does not use the word "shootdown" (I searched the chapter texts). The mechanism and the IPI name are general OS knowledge that I did not check in a source. Shootdowns are one reason frequent unmapping on many cores is slow.]

## 6. Runnable Python demo

Brute force: no TLB, so every access reads the page table and then the data. The thought process: most accesses repeat recent pages, so cache them. A TLB is a small LRU cache keyed by (ASID, VPN). Lookup is O(1) with a hash map in my model (real hardware compares all entries in parallel). Space is O(entries).

No threads. If a real TLB is shared by many cores, each core has its own, and the OS must **shoot down** stale entries when a mapping changes. That is beyond this demo.

```python
"""Lesson 11 demo: linear page table, TLB, hit-rate and access-time math.

Single-threaded. Numbers match OSTEP chapters 18 and 19.
"""
from collections import OrderedDict


class PageFault(Exception):
    pass


class LinearPageTable:
    """One entry per virtual page: (valid, pfn). Index is the VPN.

    Translate cost: one extra memory read (the PTE) per access without a TLB.
    Space: one entry per virtual page, even for pages never used.
    """

    def __init__(self, page_size, va_bits, mapping):
        self.page_size = page_size
        self.offset_bits = page_size.bit_length() - 1
        self.npages = (1 << va_bits) // page_size
        self.ptes = [None] * self.npages
        for vpn, pfn in mapping.items():
            self.ptes[vpn] = pfn

    def split(self, va):
        return va >> self.offset_bits, va & (self.page_size - 1)

    def lookup_pfn(self, vpn):
        pfn = self.ptes[vpn]
        if pfn is None:
            raise PageFault(f"invalid VPN {vpn}")
        return pfn

    def translate(self, va):
        vpn, off = self.split(va)
        return (self.lookup_pfn(vpn) << self.offset_bits) | off


class TLB:
    """Fully associative TLB with LRU replacement, tagged with an ASID.

    OrderedDict gives O(1) lookup and O(1) move to end.
    """

    def __init__(self, entries):
        self.entries = entries
        self.cache = OrderedDict()  # (asid, vpn) -> pfn
        self.hits = 0
        self.misses = 0

    def access(self, asid, vpn, table):
        key = (asid, vpn)
        if key in self.cache:
            self.cache.move_to_end(key)
            self.hits += 1
            return self.cache[key]
        self.misses += 1
        pfn = table.lookup_pfn(vpn)  # TLB miss: walk the page table
        if len(self.cache) >= self.entries:
            self.cache.popitem(last=False)  # evict least recently used
        self.cache[key] = pfn
        return pfn

    def flush(self):
        self.cache.clear()

    def hit_rate(self):
        total = self.hits + self.misses
        return self.hits / total if total else 0.0


def amat(hit_rate, tlb_ns, mem_ns):
    """Average time of one memory access with one-level page table.

    Hit: TLB lookup + the data access.
    Miss: TLB lookup + PTE read + the data access.
    """
    return tlb_ns + mem_ns + (1 - hit_rate) * mem_ns


def amat_walk(hit_rate, tlb_ns, mem_ns, levels):
    """AMAT when a TLB miss walks `levels` page-table levels (one memory read each).

    Hit: TLB + data read. Miss: TLB + levels table reads + data read.
    """
    return tlb_ns + mem_ns + (1 - hit_rate) * levels * mem_ns


def switch_misses(quanta, pages, asid_tagged, tlb_entries=16, accesses_per_quantum=12):
    """Two processes take turns. Each quantum touches `pages` pages twice over.

    Returns (misses, accesses). Without ASIDs the TLB is flushed at every switch.
    """
    tlb = TLB(tlb_entries)
    tables = {1: LinearPageTable(16, 8, {v: v for v in range(16)}),
              2: LinearPageTable(16, 8, {v: v + 8 for v in range(8)})}
    total = 0
    for q in range(quanta):
        asid = 1 + q % 2
        if not asid_tagged:
            tlb.flush()
        for i in range(accesses_per_quantum):
            tlb.access(asid, i % pages, tables[asid])
            total += 1
    return tlb.misses, total


class ShootdownTLBs:
    """One TLB per core. Unmapping a page must remove it from every core that cached it.

    Each remote core that holds the entry costs one inter-processor message (an IPI).
    """

    def __init__(self, cores):
        self.tlbs = [set() for _ in range(cores)]
        self.ipis = 0

    def touch(self, core, vpn):
        self.tlbs[core].add(vpn)

    def unmap(self, initiator, vpn):
        # The initiating core clears its own entry for free.
        self.tlbs[initiator].discard(vpn)
        for core, entries in enumerate(self.tlbs):
            if core != initiator and vpn in entries:
                entries.discard(vpn)
                self.ipis += 1


def main():
    # ----- Cost of a TLB miss by number of levels -----
    # 1 level: 1 table read + 1 data read after a miss. 4 levels: 4 + 1.
    assert 1 + 1 == 2 and 4 + 1 == 5
    # With TLB 1 ns and memory 100 ns, hit rate 99%.
    assert round(amat_walk(0.99, 1, 100, 1), 6) == 102.0
    assert round(amat_walk(0.99, 1, 100, 4), 6) == 105.0
    # At 90% the same walk hurts more: 1 + 100 + 0.1 x 4 x 100 = 141.
    assert round(amat_walk(0.90, 1, 100, 4), 6) == 141.0
    # A single miss on a 4-level table: 1 + 4 x 100 + 100 = 501 ns, about 5x a hit (101 ns).
    assert round(amat_walk(0.0, 1, 100, 4), 6) == 501.0

    # ----- Flush versus ASID with a numeric example -----
    # 20 quanta of 12 accesses over 6 pages (each page touched twice per quantum).
    flush_miss, total = switch_misses(20, 6, asid_tagged=False)
    asid_miss, _ = switch_misses(20, 6, asid_tagged=True)
    assert total == 240
    assert flush_miss == 120           # 6 cold misses in every quantum
    assert asid_miss == 12             # 6 cold misses for each process, once
    assert round(1 - flush_miss / total, 3) == 0.5
    assert round(1 - asid_miss / total, 3) == 0.95
    # AMAT with a 1-level table: 151 ns with flushes versus 106 ns with ASIDs.
    assert round(amat_walk(0.5, 1, 100, 1), 6) == 151.0
    assert round(amat_walk(0.95, 1, 100, 1), 6) == 106.0

    # ----- TLB shootdown: 4 cores share one address space -----
    sd = ShootdownTLBs(4)
    for core in range(4):
        sd.touch(core, 7)              # every core cached VPN 7
    sd.unmap(0, 7)
    assert sd.ipis == 3                # 3 remote cores had to be told
    assert all(7 not in t for t in sd.tlbs)
    # A page cached on only one other core costs one message.
    sd.touch(2, 9)
    sd.unmap(0, 9)
    assert sd.ipis == 4

    # ----- OSTEP 18.1: 64-byte address space, 16-byte pages, VA 21 -> PA 117 -----
    pt = LinearPageTable(16, 6, {0: 3, 1: 7, 2: 5, 3: 2})
    assert pt.split(21) == (1, 5)
    assert pt.translate(21) == 117
    try:
        LinearPageTable(16, 6, {0: 3}).translate(40)
        raise AssertionError("invalid page must fault")
    except PageFault:
        pass

    # ----- Page table size math (OSTEP 18.2) -----
    va_bits, page = 32, 4096
    npages = (1 << va_bits) // page
    assert npages == 1 << 20
    pte_bytes = 4
    table_bytes = npages * pte_bytes
    assert table_bytes == 4 * 1024 * 1024         # 4 MB per process
    assert 100 * table_bytes == 400 * 1024 * 1024  # 100 processes: 400 MB

    # ----- OSTEP 19.2: ten ints at VA 100.., 16-byte pages, 8-bit space -----
    big = LinearPageTable(16, 8, {v: v + 10 for v in range(16)})
    tlb = TLB(entries=4)
    for i in range(10):
        va = 100 + 4 * i
        vpn, _ = big.split(va)
        tlb.access(0, vpn, big)
    # miss, hit, hit, miss, hit, hit, hit, miss, hit, hit
    assert (tlb.hits, tlb.misses) == (7, 3)
    assert abs(tlb.hit_rate() - 0.70) < 1e-9
    # Touch the array again soon after: temporal locality, all ten hit.
    for i in range(10):
        tlb.access(0, big.split(100 + 4 * i)[0], big)
    assert (tlb.hits, tlb.misses) == (17, 3)

    # ----- Access time math: TLB 1 ns, memory 100 ns -----
    assert round(amat(0.70, 1, 100), 6) == 131.0
    assert round(amat(0.99, 1, 100), 6) == 102.0
    assert round(amat(0.0, 1, 100), 6) == 201.0   # no TLB help: two memory reads
    assert amat(1.0, 1, 100) == 101.0

    # ----- TLB reach: entries x page size -----
    assert 64 * 4096 == 256 * 1024                 # 64 entries, 4 KB pages: 256 KB
    assert 64 * 2 * 1024 * 1024 == 128 * 1024 * 1024  # with 2 MB pages: 128 MB

    # ----- Context switch: flush versus ASID tag -----
    # Two processes share VPN 0 and 1 but map them to different frames.
    ta = LinearPageTable(16, 6, {0: 1, 1: 2})
    tb = LinearPageTable(16, 6, {0: 5, 1: 6})
    t1 = TLB(8)
    for _ in range(3):
        for asid, table in ((1, ta), (2, tb)):
            t1.flush()  # no ASID support: flush on every switch
            t1.access(asid, 0, table)
            t1.access(asid, 1, table)
    assert t1.misses == 12  # 3 rounds x 2 procs x 2 pages: every access misses
    t2 = TLB(8)
    for _ in range(3):
        for asid, table in ((1, ta), (2, tb)):
            t2.access(asid, 0, table)
            t2.access(asid, 1, table)
    # With ASIDs only the first round misses. The same VPN never returns the wrong frame.
    assert t2.misses == 4 and t2.hits == 8
    assert t2.access(1, 0, ta) == 1 and t2.access(2, 0, tb) == 5

    # ----- OSTEP 19.6: looping over n+1 pages with an LRU TLB of n entries misses every time -----
    loop_table = LinearPageTable(16, 8, {v: v for v in range(16)})
    t3 = TLB(4)
    for _ in range(5):
        for vpn in range(5):
            t3.access(0, vpn, loop_table)
    assert t3.hits == 0 and t3.misses == 25

    # ----- Brute force vs better: no TLB means every access reads memory twice -----
    accesses = 1000
    no_tlb_reads = accesses * 2
    assert no_tlb_reads == 2000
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

- Putting the offset through translation. The offset is copied unchanged.
- Computing the page table size with the number of **used** pages. A linear table has one PTE per **possible** page.
- Mixing up VPN bits with offset bits: offset bits = log2(page size).
- Confusing the TLB valid bit with the page-table valid bit.
- Saying the TLB caches data. It caches **translations**.
- Forgetting the ASID or flush on a context switch (a wrong-frame bug).
- Treating a TLB miss like a page fault. A miss only costs a table walk. A page fault means the page is not in RAM.

## 8. How it shows up in the interview

**Question files:**

- [A18 thread-safe memory allocator](../../example-questions/A18-thread-safe-memory-allocator.md): block alignment and page-size rounding.
- [B10 LRU cache](../../../algorithm-coding/example-questions/B10-lru-cache.md): the TLB above is an LRU cache in disguise (`OrderedDict` or hash map plus linked list).
- [M01 OS and threading MCQs](../../example-questions/M01-os-and-threading-mcqs.md).

**OA-style MCQs**

1. 32-bit VA, 8 KB pages, 4-byte PTE. Linear page table size?
   a) 2 MB  b) 4 MB  c) 8 MB  d) 16 MB.
   **Answer: a.** Offset 13 bits, VPN 19 bits, 2^19 x 4 B = 2 MB.
2. TLB lookup 2 ns, memory 80 ns, hit rate 90%. AMAT (one-level table)?
   a) 82 ns  b) 90 ns  c) 98 ns  d) 170 ns.
   **Answer: b.** 2 + 80 + 0.1 x 80 = 90.
3. What is the reason to add an ASID to a TLB entry?
   a) bigger entries  b) avoid flush on context switch  c) speed up the disk  d) save PFN bits.
   **Answer: b.**
4. Page size 1 KB, VA = 3000. VPN and offset?
   a) 2 and 952  b) 3 and 0  c) 2 and 1000  d) 1 and 3000.
   **Answer: a.** 3000 = 2 x 1024 + 952.
5. A loop reads pages 0..4 repeatedly, with a 4-entry LRU TLB. Hit rate after warm-up?
   a) 100%  b) 80%  c) 0%  d) 50%.
   **Answer: c.** Every access evicts the page needed next.

**Likely follow-ups**

- "How bad is a TLB miss with a 4-level table?" (up to 4 table reads plus the data read, about 5 times a hit; see section 5b.)
- "Flush or ASID, and what is the cost of each?" (flush: many cold misses after each switch; ASID: bigger entries, no flush.)
- "What is a TLB shootdown?" (a core that changes a mapping tells the other cores to drop their stale entries; cost grows with the number of cores that cached it. [GUESS: general knowledge].)
- "Why is the TLB so important?" (without it each access costs two memory reads.)
- "Hardware or software TLB miss handler?" (x86 hardware; MIPS software.)
- "What happens to the TLB on a context switch?" (flush or ASIDs.)
- "What are huge pages for?" (more TLB reach, fewer misses; cost: internal waste.)
- "Where is the PTE bit that tells me the page is on disk?" (the present bit, [13](./13-swapping-mechanisms-and-policies.md).)

## 9. Say it like this

> "Paging splits memory into fixed pages and frames. A virtual address is a VPN plus an offset. The page table maps VPN to PFN. A linear page table for a 32-bit space with 4 KB pages is 4 MB per process, and every access needs an extra memory read. So hardware adds a TLB, a small cache of translations. With a 99% hit rate and a 100 ns memory, the average access is about 102 ns instead of 200. It works because of locality. On a context switch I either flush the TLB or tag entries with an address-space ID."
