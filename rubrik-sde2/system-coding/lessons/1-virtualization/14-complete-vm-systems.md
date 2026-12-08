# 14. Complete VM systems (VAX/VMS and Linux) and the summary

**OSTEP chapters covered:** 23 (Complete Virtual Memory Systems), 24 (Summary Dialogue on Memory Virtualization).
**Python version:** 3.12. **Level:** from zero to interview.
**Back:** [13](./13-swapping-mechanisms-and-policies.md) | **Next:** [15 Python memory](./15-python-memory-heap-stack-gc.md)

---

## 1. The idea in plain words

Real systems combine everything you have learned: paging, TLBs, multi-level tables, swapping, and many **lazy** tricks. Two case studies:

- **VAX/VMS** (1970s to 80s): shows how software hides hardware flaws.
- **Linux on x86**: shows what a modern system does.

The lesson from both: **be lazy**. Delay work until it is really needed. If the work is never needed, you never pay for it.

## 2. Real-life analogy

A new employee gets a desk number (an address) on day one, but the facility team only sets up the desk when the person first sits at it (**demand zeroing**). Two employees share one binder until one of them wants to write in it, and only then does a second binder get printed (**copy-on-write**).

| Analogy | Real part |
|---|---|
| Desk number given, desk not built | page mapped as "demand zero", no frame yet |
| Sitting down for the first time | first access: trap, zero a frame, map it |
| Shared binder | COW page, read-only in both |
| Printing a private copy on first write | the write trap and the copy |

## 3. Diagram

```
 Linux 32-bit address space (simplified)          x86-64: 48 of 64 bits used

 0x00000000  +--------------------+               VA: [ 9 | 9 | 9 | 9 | 12 offset ]
             | page 0: invalid    |  <- NULL                L4  L3  L2  L1
             | user code          |
             | user heap          |   user          Each level is a 4 KB page of
             | user stack         |   (changes on   512 eight-byte entries (2^9).
 0xC0000000  +--------------------+   a context     4 x 9 + 12 = 48 bits.
             | kernel logical     |   switch)
             | kernel virtual     |   kernel (same in every process)
 0xFFFFFFFF  +--------------------+
```

```mermaid
sequenceDiagram
  participant P as Parent
  participant C as Child
  participant OS as OS
  P->>OS: fork()
  OS->>OS: map same frames in both, mark read-only (no copy)
  C->>OS: write to shared page
  OS->>OS: trap: frame refs = 2 so copy page, map copy writable in child
  OS-->>C: retry write succeeds
```

## 4. VAX/VMS (ch. 23.1)

- **Hardware:** 32-bit virtual space, **512-byte pages**: 23-bit VPN, 9-bit offset. The top two bits of the VPN pick a segment, so it is a paging plus segments hybrid. Process space is split into P0 (code, heap) and P1 (stack). System space (S) holds the OS, shared by all processes.
- **Small page, big problem:** linear page tables become huge. Fixes: a table **per segment** (P0 and P1) and putting user page tables in **kernel virtual memory**, so the kernel can swap them out.
- **Kernel mapped into every process:** the kernel can use user pointers directly, and can swap its own tables. Protection bits keep user code out.
- **Page 0 invalid:** a null pointer access causes a fault. (A null dereference: VPN 0 is invalid, so the OS stops the process; on UNIX it sends a signal.)
- **No reference bit in the hardware.** VMS found two answers:
  - **Segmented FIFO.** Each process has a **resident set size (RSS)** limit and a FIFO list. A page that falls off goes to a global **clean list** or **dirty list** (second chance). If the owner touches it again soon, it is reclaimed with no disk read. Bigger lists make this closer to LRU. It also stops one memory hog from taking everything.
  - **Emulating reference bits** with protection bits: mark pages inaccessible, and a trap tells the OS which pages are in use.
- **Clustering:** group many dirty pages and write them in one large I/O. Disks like big writes.
- **Demand zeroing:** adding a page to the heap only records "this is a zero page". On first touch, the OS zeroes a frame and maps it. (Zeroing is also a security need: you must not see another process's old data.)
- **Copy-on-write (COW):** to copy a page, map it into both spaces as **read-only**. A write traps, and the OS copies. Shared libraries and `fork()` + `exec()` need this: without it, `fork` would copy the whole address space just to throw it away at `exec`.

## 5. Linux (ch. 23.2)

- **Split:** classic 32-bit Linux puts user space at 0 to 0xBFFFFFFF and kernel at 0xC0000000 and up. Kernel part is the same in each process.
- **Kernel logical addresses** (from `kmalloc`): direct map to the first part of physical memory (0xC0000000 maps to physical 0). Contiguous, good for DMA, **cannot be swapped**.
- **Kernel virtual addresses** (from `vmalloc`): virtually contiguous but not physically. Good for big buffers. Used to let a 32-bit kernel use more than about 1 GB of RAM.
- **Page tables:** x86 hardware-managed multi-level; 64-bit Linux uses four levels and the bottom 48 bits.
- **Huge pages (2 MB):** fewer table levels to walk, fewer TLB entries needed, so more **TLB reach**. Cost: **internal fragmentation** and swapping works poorly. Linux can use them with an explicit option or automatically with transparent huge pages.
- **Page cache:** one cache for file data, memory-mapped files and anonymous (heap, stack) pages. It keeps clean/dirty state, and background threads (pdflush in the chapter) write dirty pages back.
- **Replacement:** a modified **2Q**: an inactive list and an active list. A page first goes on the inactive list; a second access moves it to the active list. The active list is kept to about two thirds of the cache. This makes it **scan resistant** (a one-time scan does not evict hot pages).
- **Security:** buffer overflows led to the **NX bit** (no execute on stack), **return-oriented programming (ROP)** attacks, **address space layout randomization (ASLR)** and **KASLR** for the kernel. **Meltdown and Spectre** led to **kernel page-table isolation (KPTI)**: do not map the kernel into user page tables. It costs performance on each trap.

## 6. Chapter 24: the summary dialogue

Key points the chapter stresses:

- Every address you see in a program is **virtual**.
- The **TLB** makes virtual memory possible. A working set bigger than the TLB reach is slow. In the story, odd timings were explained by "TLB".
- A page table is **just a data structure**: linear, tree, or hash.
- Structures must fit what programmers want. Multi-level tables only create space for what is used.
- The Student finds mechanisms more interesting than policies, because, as the Professor said, the best solution to policy problems is to buy more memory. But you still need the mechanisms to know how things really work.

## 6b. mmap, the page cache and madvise

**mmap (ch. 23, "The ubiquity of memory-mapping").** Calling `mmap()` on an open file gives you a pointer to a region of virtual memory where the file's contents seem to sit. You read and write the file with plain memory accesses. Parts not yet in memory cause a **page fault**, and the OS pages the data in (demand paging, as in [13](./13-swapping-mechanisms-and-policies.md)). The chapter says every Linux process uses memory-mapped files, because the program code and shared libraries are loaded that way (the `pmap` listing in the chapter shows it).

**The page cache (ch. 23).** Linux keeps one **unified** page cache. It holds pages from memory-mapped files, file data and metadata read with `read()` and `write()`, and heap and stack pages (anonymous memory, backed by swap). Each entry is clean or dirty. Background threads (`pdflush` in the chapter) write dirty pages back, after a time or when too many are dirty. This is why a `read()` of a file and a read through `mmap` can see the same bytes: both go through the same cached pages. The demo asserts it: a store through the mapping and `os.pread` on the file descriptor agree.

**madvise (not in OSTEP).** `madvise` gives the kernel a **hint** about how you will use a mapped range, for example `MADV_SEQUENTIAL` (reading in order, so read ahead and drop old pages) or `MADV_WILLNEED` (fetch these soon). In Python 3.12 it is `mmap.madvise(option, start, length)` on Unix systems, and the `MADV_*` names exist only where the system has them (Python `mmap` docs, opened). On Linux `start` must be a multiple of `PAGESIZE`. What the kernel does with each hint is up to the kernel [GUESS: I did not read the kernel docs]. A hint never changes your data.

**Copy-on-write mapping.** `mmap.mmap(fd, 0, access=mmap.ACCESS_COPY)` gives a private copy-on-write view: writes change only your memory, not the file. It is the same idea as `fork` in section 4. The demo asserts that the file keeps its old bytes.

| Mapping | Write goes to | Same idea as |
|---|---|---|
| shared (default) | the page cache, then the file | two processes sharing a page |
| `ACCESS_COPY` | a private copy of the page | COW after `fork` |

On this Mac `mmap.PAGESIZE` is 16384 (the demo asserts it equals `os.sysconf("SC_PAGE_SIZE")`). Page size is not always 4096: check it.

For file I/O with `os.pread`, `os.pwrite` and `mmap` in more detail, see [persistence lesson 09](../3-persistence/09-python-file-io-pread-pwrite-mmap.md). The related interview problems are [A11 parallel file copy](../../example-questions/A11-parallel-file-copy-pread-pwrite.md) and [A12 file read and write at offset](../../example-questions/A12-file-read-write-at-offset.md).

## 7. Worked numbers

| Item | Math | Result |
|---|---|---|
| x86-64 address bits | 4 x 9 + 12 | 48 |
| Virtual space | 2^48 | 256 TiB |
| Entries per table page | 4096 B / 8 B | 512 = 2^9 |
| Huge page vs small | 2 MB / 4 KB | 512 pages |
| TLB reach, 64 entries | 64 x 4 KB; 64 x 2 MB | 256 KB; 128 MB |
| VMS VPN bits | 32 - 9 | 23 |
| Cost of `fork` of 10 pages, child writes 1 | COW copies | 1 page, not 10 |

The demo shows a 10-page parent. After `fork`, 0 copies. The child writes 1 page: 1 copy. The parent writing that same page later needs 0 copies, because it is the last owner.

## 8. Runnable Python demo

Brute force: `fork` copies every frame (cost O(pages) data copied, and most of it is thrown away at `exec`). The thought process: share frames and use a reference count per frame. The better approach is lazy copy on the first write, O(1) per fork plus O(touched pages) later. Space is O(pages written). Demand zeroing works the same way: do nothing at `sbrk` and zero the frame on first touch.

The same "copy only what changed" idea is behind snapshot structures: see [A17 snapshot map](../../example-questions/A17-snapshot-map.md) and [B18 snapshot array](../../../algorithm-coding/example-questions/B18-snapshot-array.md).

No threads. A real COW fault handler takes a lock on the page table and the frame reference count, because two cores may write at once.

```python
"""Lesson 14 demo: lazy tricks from VMS and Linux (OSTEP chapter 23).

Demand zeroing, copy-on-write fork, VMS-style segmented FIFO with second-chance lists,
and x86-64 / huge page math. Single-threaded.
"""
import mmap
import os
import tempfile
from collections import OrderedDict, deque


class Machine:
    """A tiny physical memory with reference counts per frame (for COW)."""

    def __init__(self, nframes):
        self.free = list(range(nframes))
        self.data = {}      # frame -> bytearray
        self.refs = {}      # frame -> number of page tables pointing to it
        self.zero_work = 0  # how many frames were really zeroed
        self.copies = 0     # how many frames were really copied

    def alloc_zeroed(self):
        f = self.free.pop(0)
        self.data[f] = bytearray(8)
        self.refs[f] = 1
        self.zero_work += 1
        return f


class Process:
    """page table: vpn -> ("zero",) | (frame, writable)."""

    def __init__(self, m):
        self.m = m
        self.pt = {}

    def sbrk_pages(self, vpns):
        # Demand zeroing: only record that the page exists. No frame yet.
        for v in vpns:
            self.pt[v] = ("zero",)

    def read(self, vpn):
        e = self.pt[vpn]
        if e[0] == "zero":
            # Trap: now do the real work (find a frame, zero it, map it).
            f = self.m.alloc_zeroed()
            self.pt[vpn] = (f, True)
            e = self.pt[vpn]
        return self.m.data[e[0]][0]

    def write(self, vpn, byte):
        e = self.pt[vpn]
        if e[0] == "zero":
            self.read(vpn)
            e = self.pt[vpn]
        frame, writable = e
        if not writable:
            # Write trap on a COW page.
            if self.m.refs[frame] > 1:
                # Still shared: make a private copy.
                new = self.m.free.pop(0)
                self.m.data[new] = bytearray(self.m.data[frame])
                self.m.refs[new] = 1
                self.m.refs[frame] -= 1
                self.m.copies += 1
                frame = new
            # If we are the last user, just make it writable again.
            self.pt[vpn] = (frame, True)
        self.m.data[frame][0] = byte

    def fork(self):
        # Copy-on-write: share every frame, mark both sides read-only. No data copied.
        child = Process(self.m)
        for v, e in self.pt.items():
            if e[0] == "zero":
                child.pt[v] = ("zero",)
            else:
                frame = e[0]
                self.pt[v] = (frame, False)
                child.pt[v] = (frame, False)
                self.m.refs[frame] += 1
        return child


class SegmentedFIFO:
    """VMS idea: per-process FIFO (limited by RSS) plus global clean and dirty lists.

    A page that falls off the FIFO goes to a second-chance list, not straight to disk.
    If the owner faults on it before it is reused, it is reclaimed with no disk read.
    """

    def __init__(self, rss):
        self.rss = rss
        self.fifo = deque()
        self.dirty = {}
        self.second_chance = OrderedDict()  # page -> dirty flag
        self.disk_reads = 0
        self.reclaims = 0

    def access(self, page, write=False):
        if page in self.fifo:
            if write:
                self.dirty[page] = True
            return
        if page in self.second_chance:
            # Soft fault: take it back from the list, no I/O.
            self.reclaims += 1
            self.dirty[page] = self.second_chance.pop(page) or write
        else:
            self.disk_reads += 1
            self.dirty[page] = write
        self.fifo.append(page)
        if len(self.fifo) > self.rss:
            old = self.fifo.popleft()
            self.second_chance[old] = self.dirty.pop(old, False)


def mmap_demo():
    """Map a 3-page file. Shared writes reach the file, private (copy) writes do not."""
    page = mmap.PAGESIZE
    fd, path = tempfile.mkstemp()
    try:
        os.write(fd, b"A" * page + b"B" * page + b"C" * page)
        # Shared mapping: the file pages sit in the page cache, and the mapping points at them.
        with mmap.mmap(fd, 0) as mm:
            assert len(mm) == 3 * page
            assert mm[0:1] == b"A" and mm[page:page + 1] == b"B"
            # Advice is a hint only. It may be ignored, and it never changes the data.
            if hasattr(mmap, "MADV_SEQUENTIAL"):
                mm.madvise(mmap.MADV_SEQUENTIAL)
            if hasattr(mmap, "MADV_WILLNEED"):
                mm.madvise(mmap.MADV_WILLNEED)
            # A store through the mapping changes the cached page.
            mm[0:5] = b"HELLO"
            mm.flush()
            # pread sees the change: both go through the same page cache.
            assert os.pread(fd, 5, 0) == b"HELLO"
        # Copy-on-write mapping: a write makes a private copy of that page (like fork).
        with mmap.mmap(fd, 0, access=mmap.ACCESS_COPY) as cow:
            cow[0:5] = b"XXXXX"
            assert cow[0:5] == b"XXXXX"
            assert os.pread(fd, 5, 0) == b"HELLO"   # the file did not change
    finally:
        os.close(fd)
        os.unlink(path)
    return page


def main():
    # ----- mmap, page cache, madvise -----
    assert mmap_demo() == os.sysconf("SC_PAGE_SIZE")

    # ----- Demand zeroing: a 100-page request does zero work until pages are touched -----
    m = Machine(64)
    p = Process(m)
    p.sbrk_pages(range(100))
    assert m.zero_work == 0
    assert p.read(7) == 0         # first touch: one frame zeroed
    assert m.zero_work == 1
    p.write(7, 42)
    assert p.read(7) == 42 and m.zero_work == 1

    # ----- Copy-on-write fork -----
    m = Machine(64)
    parent = Process(m)
    parent.sbrk_pages(range(10))
    for v in range(10):
        parent.write(v, v + 1)     # 10 real frames
    assert m.zero_work == 10
    child = parent.fork()
    assert m.copies == 0           # fork copied nothing
    assert all(m.refs[parent.pt[v][0]] == 2 for v in range(10))
    # Reading is free for both.
    assert child.read(3) == 4
    assert m.copies == 0
    # Child writes one page: only that page is copied.
    child.write(3, 99)
    assert m.copies == 1
    assert child.read(3) == 99 and parent.read(3) == 4   # the parent still sees its own data
    # Parent writes the same page later: it is now the only owner, no copy needed.
    parent.write(3, 5)
    assert m.copies == 1
    # fork then exec-like behaviour: the child touches 1 of 10 pages, so 1 copy, not 10.
    assert m.copies / 10 == 0.1

    # ----- Segmented FIFO: second chance saves disk reads -----
    s = SegmentedFIFO(rss=2)
    for pg in ("a", "b", "c"):     # c pushes a out of the FIFO, a goes to the second-chance list
        s.access(pg)
    assert s.disk_reads == 3
    s.access("a")                  # reclaimed from the list, no disk read
    assert s.disk_reads == 3 and s.reclaims == 1
    # Pure FIFO of the same size would have needed a disk read for "a".

    # ----- x86-64: four levels of 9 bits plus a 12-bit offset = 48 bits -----
    assert 4 * 9 + 12 == 48
    assert 2 ** 48 == 256 * 1024 ** 4        # 256 TiB of virtual space
    # One table page holds 4096 / 8 = 512 entries, so 9 index bits (8-byte entries).
    assert 4096 // 8 == 512 and 512 == 2 ** 9

    # ----- Huge pages (2 MB) -----
    small, huge = 4096, 2 * 1024 * 1024
    assert huge // small == 512              # one huge page covers 512 small ones
    assert 64 * huge == 128 * 1024 * 1024    # 64 TLB entries reach 128 MB
    # Cost: a process that needs 1 byte still uses 2 MB.
    assert huge - 1 == 2097151
    print("all asserts passed")


if __name__ == "__main__":
    main()
```

**Test run** (real output):

```text
all asserts passed
[exit code 0]
```

## 9. Common mistakes

- Saying `fork` copies memory. It copies page tables and uses COW.
- Forgetting that the COW page must be **read-only in both** parent and child.
- Forgetting the reference count (the last owner can just make the page writable).
- Calling the second-chance list in VMS "disk". It is in memory.
- Mixing up kernel logical (`kmalloc`, direct-mapped, not swappable) and kernel virtual (`vmalloc`).
- Saying huge pages are always better. They waste memory and swap badly.
- Saying ASLR stops all attacks. It makes gadget addresses hard to guess; ROP and side channels (Meltdown, Spectre) still needed new fixes.

## 10. How it shows up in the interview

**Question files:**

- [A17 snapshot map](../../example-questions/A17-snapshot-map.md) and [B18 snapshot array](../../../algorithm-coding/example-questions/B18-snapshot-array.md): "copy only what changes" in data-structure form.
- [D02 in-memory file system](../../example-questions/D02-in-memory-file-system.md): lazy allocation of blocks.
- [M01 OS and threading MCQs](../../example-questions/M01-os-and-threading-mcqs.md).

**OA-style MCQs**

1. After `fork()`, what do parent and child share until someone writes?
   a) nothing  b) the same frames, read-only  c) the same stack pointer  d) one page table.
   **Answer: b.**
2. What does demand zeroing avoid?
   a) TLB misses  b) zeroing and mapping pages that are never touched  c) swap space  d) segmentation.
   **Answer: b.**
3. Which Linux kernel memory cannot be swapped and is physically contiguous?
   a) kernel virtual (`vmalloc`)  b) kernel logical (`kmalloc`)  c) user heap  d) page cache.
   **Answer: b.**
4. A 4-level x86-64 table, 4 KB pages, 8-byte entries. Index bits per level?
   a) 8  b) 9  c) 10  d) 12.
   **Answer: b.** 4096 / 8 = 512 = 2^9.
5. Why did VMS use segmented FIFO?
   a) the hardware had no reference bit  b) it was faster than a TLB  c) to disable swapping  d) for DMA.
   **Answer: a.**

**Likely follow-ups**

- "What happens when you read a memory-mapped file that is not in RAM yet?" (page fault, the OS reads the page into the page cache and maps it.)
- "What is the page cache?" (one cache for file data, mapped files and anonymous pages, with clean and dirty tracking.)
- "What does `madvise` do?" (a hint such as sequential or will-need; it does not change the data.)

- "What happens on a null pointer dereference?" (VPN 0 is invalid, so a fault, and a signal kills the process.)
- "Why is `fork` cheap on Linux?" (COW.)
- "What are the downsides of COW?" (a write fault later; memory spikes if many pages are written; page-table copying still costs.)
- "What does KPTI cost?" (a bigger cost on each user to kernel transition, because the page table changes; I do not have a number from the chapter.)

## 11. Say it like this

> "Real systems are lazy. Demand zeroing maps a page without a frame and zeroes one on first touch. Copy-on-write lets `fork` share all frames read-only, and a write fault copies just that page. VMS had no reference bit, so it used segmented FIFO with second-chance lists and clustered writes. Linux uses a four-level table with 48 bits, a page cache with a 2Q-style replacement, and optional huge pages to raise TLB reach. For security it uses NX, ASLR and KPTI. The main takeaways: addresses are virtual, the TLB makes it fast, and a page table is just a data structure."
