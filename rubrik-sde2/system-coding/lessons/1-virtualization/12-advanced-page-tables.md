# 12. Advanced page tables (smaller tables)

**OSTEP chapter covered:** 20 (Paging: Smaller Tables). Simulator read: `ostep-homework/vm-smalltables/paging-multilevel-translate.py` (README read; I did not use its exact seeds here).
**Python version:** 3.12. **Level:** from zero to interview.
**Back:** [11 Paging and TLBs](./11-paging-and-tlbs.md) | **Next:** [13 Swapping mechanisms and policies](./13-swapping-mechanisms-and-policies.md)

---

## 1. The idea in plain words

A linear page table has one entry for every possible page, even pages the process never uses. A 32-bit space with 4 KB pages needs 4 MB per process. Most of that is empty, because the middle of the address space (between heap and stack) is unused.

Goal: **spend table memory only on the parts of the address space that exist.**

The chapter shows these ways:

| Way | Idea | Problem |
|---|---|---|
| Bigger pages | fewer pages, fewer PTEs | **internal fragmentation** (waste inside big pages) |
| Hybrid: paging + segments | one small page table per segment (code, heap, stack) | segments again: **external fragmentation** of page tables, and less flexible |
| **Multi-level page table** | a tree: a page directory points to pages of PTEs; unused parts have no page | extra memory reads on a TLB miss, more complex |
| Inverted page table | one table for the whole machine, one entry per **physical** frame, found with a hash | search cost, sharing is harder |
| Swap page tables to disk | keep page tables in kernel virtual memory, so they can be paged out | more page faults inside the kernel |

## 2. Real-life analogy

A company phone book. A flat list with one line for every possible 7-digit number would be 10 million lines. Instead, keep a top sheet "numbers starting 555 are on page 12", and only print pages for prefixes that exist. Empty prefixes cost zero pages.

| Analogy | Real part |
|---|---|
| Top sheet | page directory |
| Printed pages | pages of PTEs |
| Prefix with no page | invalid PDE (no table page allocated) |
| Looking at two sheets per call | two memory reads on a miss |

## 3. Diagram

```
 14-bit VA, 64-byte pages  ->  VPN = 8 bits, offset = 6 bits
 A page of 64 bytes holds 16 four-byte PTEs, so index the table page with 4 bits.

   VA:  [ PD index 4 | PT index 4 | offset 6 ]

   page directory           PT page (VPN 0-15)      PT page (VPN 240-255)
   idx 0   -> valid ------> [pte0 pte1 ... ]
   idx 1   -> invalid
   ...
   idx 15  -> valid -----------------------------> [... pte254 pte255]
```

```mermaid
flowchart LR
  VA[VA] --> PDI[PD index]
  VA --> PTI[PT index]
  VA --> OFF[Offset]
  PDI --> PDE{PDE valid?}
  PDE -->|no| F[Fault]
  PDE -->|yes| PTP[Page of PTEs]
  PTI --> PTP
  PTP --> PTE{PTE valid?}
  PTE -->|no| F
  PTE -->|yes| PA[PFN joined with offset]
  OFF --> PA
```

Translation steps (from the chapter's control flow): `PDIndex = VPN >> PT_BITS`, `PDE = read(PDBR + PDIndex x sizeof(PDE))`, check valid, then `PTE = read((PDE.PFN << SHIFT) + PTIndex x sizeof(PTE))`, check valid and protection, then form the physical address.

## 4. The OSTEP ideas in more detail

- **PDE valid bit means:** at least one PTE in that page is valid. If the PDE is invalid, the whole page of PTEs does not exist.
- **Benefit:** table memory grows with the **used** address space. Table pages are page-sized, so the OS can place them anywhere (no need for one big contiguous block).
- **Cost:** on a TLB miss, **two** memory loads instead of one. This is a **time-space trade-off**. The TLB hides most of it.
- **More than two levels:** if the directory is still bigger than one page, split it again (a 30-bit example in the chapter ends with three levels).
- **Real systems:** the 64-bit x86 version in chapter 23 uses a four-level table and only the bottom 48 bits of address (see [14](./14-complete-vm-systems.md)).
- **Page tables are just data structures** (the summary dialogue, ch. 24): linear, tree, hash. Any shape that gives fast lookup and small size is allowed.

## 5. Worked numbers

**Tiny example** (chapter): 16 KB space, 64-byte pages.

| Item | Math | Result |
|---|---|---|
| Pages | 16,384 / 64 | 256 |
| Linear table | 256 x 4 B | 1 KB = 16 pages of PTEs |
| Bits | VPN 8, offset 6, PT index 4 (16 PTEs per page), PD index 4 | |
| Pages used | code VPN 0 and 1, heap VPN 4 and 5, stack VPN 254 and 255 | |
| Table pages needed | 1 directory + 2 PTE pages | 3 pages = 192 bytes |
| Saving | 1 - 192 / 1024 | about 81% |

**Real size** (32-bit, 4 KB pages, 4 B PTE, a small sparse process):

| | Linear | Two-level (10 + 10 + 12 bits) |
|---|---|---|
| Table memory | 2^20 x 4 B = 4 MB | directory 4 KB + 3 PTE pages x 4 KB = 16 KB |
| Ratio | | 4 MB / 16 KB = 256 times smaller |
| Reads per TLB miss | 1 | 2 |

The "3 PTE pages" is my assumption for a small process (code, heap, stack in three different regions).

**Chapter's 30-bit example:** 512-byte pages: offset 9 bits, VPN 21 bits. One page holds 512 / 4 = 128 PTEs, so the PT index is 7 bits and the directory index is 14 bits. A directory of 2^14 x 4 B = 64 KB spans 128 pages, so it does not fit in one page. Split again: 7 + 7 + 7 = 21. That is three levels.

**Bigger pages instead:** 32-bit space, 16 KB pages: 2^18 PTEs x 4 B = 1 MB (4 times smaller than 4 MB). But a process that needs 1 byte still takes 16 KB.

## 6. Runnable Python demo

Brute force: a list with one entry per page, 256 entries here. The thought process: most entries are empty, so store only table pages that exist, and use the top index bits to find them. In Python a dict of dicts models "page exists or not". Translation is O(levels) = O(2) reads. Space is O(used table pages) instead of O(all pages).

```python
"""Lesson 12 demo: multi-level page tables, size math, and an inverted table.

Single-threaded. Reproduces the OSTEP chapter 20 numbers.
"""
import math


class Fault(Exception):
    pass


class TwoLevelTable:
    """Page directory of page-table pages. A PT page is only created on demand.

    Memory model: every page-table page is one page_size chunk.
    Translate: two table reads on a TLB miss (PDE, then PTE).
    """

    def __init__(self, page_size, va_bits, pte_bytes=4):
        self.page_size = page_size
        self.offset_bits = int(math.log2(page_size))
        self.vpn_bits = va_bits - self.offset_bits
        self.ptes_per_page = page_size // pte_bytes
        self.pt_bits = int(math.log2(self.ptes_per_page))
        self.pd_bits = self.vpn_bits - self.pt_bits
        # directory: index -> dict (the page-table page). Missing index = invalid PDE.
        self.directory = {}
        self.reads = 0

    def map(self, vpn, pfn):
        pd_i = vpn >> self.pt_bits
        pt_i = vpn & (self.ptes_per_page - 1)
        self.directory.setdefault(pd_i, {})[pt_i] = pfn

    def translate(self, va):
        off = va & (self.page_size - 1)
        vpn = va >> self.offset_bits
        pd_i = vpn >> self.pt_bits
        pt_i = vpn & (self.ptes_per_page - 1)
        self.reads += 1  # read the PDE
        pt_page = self.directory.get(pd_i)
        if pt_page is None:
            raise Fault("invalid PDE")
        self.reads += 1  # read the PTE
        pfn = pt_page.get(pt_i)
        if pfn is None:
            raise Fault("invalid PTE")
        return (pfn << self.offset_bits) | off

    def table_pages(self):
        # 1 directory page plus one page per PT page that exists.
        return 1 + len(self.directory)


class InvertedTable:
    """One entry per physical frame: (pid, vpn). A dict is the hash over the table."""

    def __init__(self, frames):
        self.frames = frames
        self.owner = [None] * frames
        self.index = {}  # (pid, vpn) -> frame, the hash lookup

    def map(self, pid, vpn, frame):
        self.owner[frame] = (pid, vpn)
        self.index[(pid, vpn)] = frame

    def lookup(self, pid, vpn):
        frame = self.index.get((pid, vpn))
        if frame is None:
            raise Fault("not mapped")
        return frame


def main():
    # ----- Linear table size for the chapter's tiny example -----
    # 16 KB address space, 64-byte pages: 256 pages, 4-byte PTEs.
    va_bytes, page = 16 * 1024, 64
    npages = va_bytes // page
    assert npages == 256
    linear_bytes = npages * 4
    assert linear_bytes == 1024                # 1 KB
    assert linear_bytes // page == 16          # 16 page-table pages

    # ----- Two-level table for the same space -----
    t = TwoLevelTable(page_size=64, va_bits=14)
    assert (t.vpn_bits, t.pt_bits, t.pd_bits) == (8, 4, 4)
    # Code at VPN 0,1. Heap at VPN 4,5. Stack at VPN 254,255 (OSTEP Figure 20.4 idea).
    for vpn, pfn in ((0, 10), (1, 23), (4, 80), (5, 59), (254, 55), (255, 45)):
        t.map(vpn, pfn)
    # Three table pages in use: 1 directory + 2 page-table pages (VPN 0-15 and 240-255).
    assert t.table_pages() == 3
    two_level_bytes = t.table_pages() * page
    assert two_level_bytes == 192              # versus 1024 linear
    assert round(100 * (1 - two_level_bytes / linear_bytes)) == 81  # 81% saved
    # 0x3F80 is the 0th byte of VPN 254.
    assert t.translate(0x3F80) == (55 << 6)
    # VPN 100 has no PT page: invalid PDE.
    try:
        t.translate(100 << 6)
        raise AssertionError("must fault")
    except Fault as e:
        assert "PDE" in str(e)
    # VPN 2 has a PT page but no entry: invalid PTE.
    try:
        t.translate(2 << 6)
        raise AssertionError("must fault")
    except Fault as e:
        assert "PTE" in str(e)
    # Cost: a good translation costs two table reads (the extra price of the tree).
    t.reads = 0
    t.translate(0x3F80)
    assert t.reads == 2

    # ----- Chapter's 30-bit example: 512-byte pages, 4-byte entries -----
    page, va_bits = 512, 30
    offset_bits = 9
    vpn_bits = va_bits - offset_bits
    assert vpn_bits == 21
    ptes_per_page = page // 4
    assert ptes_per_page == 128                # 7 bits of index fit one page
    pd_bits = vpn_bits - 7
    assert pd_bits == 14
    # A one-level directory of 2^14 entries x 4 B = 64 KB = 128 pages: too big for one page.
    assert (1 << pd_bits) * 4 // page == 128
    # So split the directory again: 3 levels (7 + 7 + 7 index bits).
    assert 7 * 3 == vpn_bits

    # ----- Real-world size: 32-bit VA, 4 KB pages, 4-byte PTE, only 3 pages used (1 MB heap not used) -----
    lin = (1 << 20) * 4
    assert lin == 4 * 1024 * 1024
    # Two-level: 10 + 10 bits. Directory = 1024 x 4 B = 4 KB. A small program touches 3 regions
    # that live in 3 different PT pages, each 4 KB.
    two = 4096 + 3 * 4096
    assert two == 16 * 1024
    assert lin // two == 256                   # 256 times smaller for this sparse process

    # ----- Inverted table: size follows physical memory, not the number of processes -----
    inv = InvertedTable(frames=8)
    inv.map(pid=1, vpn=3, frame=5)
    inv.map(pid=2, vpn=3, frame=6)
    assert inv.lookup(1, 3) == 5 and inv.lookup(2, 3) == 6
    try:
        inv.lookup(3, 3)
        raise AssertionError("must fault")
    except Fault:
        pass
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

- Making each level's index bits equal to a guess. The PT index size comes from **page size / PTE size**.
- Forgetting the directory page itself in the memory count.
- Saying multi-level tables are faster. They are **smaller** and slower on a TLB miss.
- Mixing up PDE valid (whole PTE page exists) with PTE valid (one page is mapped).
- Saying bigger pages are free. They bring internal fragmentation.
- For an inverted table: forgetting that you need a hash to avoid a linear scan.

## 8. How it shows up in the interview

**Question files:**

- [A18 thread-safe memory allocator](../../example-questions/A18-thread-safe-memory-allocator.md): sparse structures that grow on demand are the same idea.
- [A17 snapshot map](../../example-questions/A17-snapshot-map.md) and [D02 in-memory file system](../../example-questions/D02-in-memory-file-system.md): tree-of-maps designs that allocate nodes only when used.
- [M01 OS and threading MCQs](../../example-questions/M01-os-and-threading-mcqs.md).

**OA-style MCQs**

1. 32-bit VA, 4 KB pages, 4-byte PTE, two levels with equal index sizes. Bits per index?
   a) 8  b) 10  c) 12  d) 20.
   **Answer: b.** 20 VPN bits split evenly.
2. Why is a PTE page sized to one page?
   a) it is easy to allocate and place anywhere in memory  b) it needs no TLB  c) for security  d) for swap only.
   **Answer: a.**
3. How many memory reads does a TLB miss cost with a 3-level table, before the data read?
   a) 1  b) 2  c) 3  d) 4.
   **Answer: c.** One per level.
4. 64-byte pages, 4-byte PTEs. How many PT index bits?
   a) 3  b) 4  c) 5  d) 6.
   **Answer: b.** 64 / 4 = 16 PTEs, so 4 bits.
5. What is the main downside of an inverted page table?
   a) it is huge  b) lookup needs a search or hash  c) no sharing of code is possible at all  d) it needs a TLB flush.
   **Answer: b.**

**Likely follow-ups**

- "What do you pay for the saving?" (an extra read per level on a miss.)
- "How many levels would you use for 48-bit addresses with 4 KB pages?" (9 index bits per level means 36 VPN bits, so 4 levels; this is the x86-64 layout in ch. 23.)
- "How big are the tables if the process uses all memory?" (bigger than linear, because of the directory.)

## 9. Say it like this

> "A linear page table has an entry for every page, so it is 4 MB per process for 32 bits and 4 KB pages. Most entries are empty. A multi-level table is a tree. The top bits index a page directory, and the directory only points to pages of PTEs that exist. In the chapter's tiny example that is 192 bytes instead of 1 KB. The price is one more memory read per level on a TLB miss, and the TLB hides most of it. Bigger pages and inverted tables are other trade-offs."
