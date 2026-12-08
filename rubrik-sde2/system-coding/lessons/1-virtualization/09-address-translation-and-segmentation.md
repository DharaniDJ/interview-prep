# 09. Address translation and segmentation

**OSTEP chapters covered:** 15 (Mechanism: Address Translation), 16 (Segmentation).
**Python version:** 3.12. **Level:** from zero to interview.
**Back:** [08 Address spaces and the memory API](./08-address-spaces-and-memory-api.md) | **Next:** [10 Free-space management](./10-free-space-management.md)

---

## 1. The idea in plain words

The hardware must turn a virtual address into a physical address on **every** memory access. The OSTEP name for this is **hardware-based address translation**. The OS sets it up. The hardware does it each time.

The first version is **base and bounds** (also called dynamic relocation). Each CPU has two registers:

- **base**: where the process starts in physical memory.
- **bounds** (or limit): how big the address space is.

Rule: `physical = base + virtual`, but only if `virtual < bounds`. If not, the CPU raises an exception and the OS usually kills the process.

The second version is **segmentation**. A process gets one base and bounds pair **per segment** (code, heap, stack). Now the empty space between the heap and the stack needs no physical memory.

## 2. Real-life analogy

**Base and bounds:** a hotel gives your group a block of rooms from room 400 up, 30 rooms in total. You call your rooms "1 to 30". The front desk adds 399. If you ask for "room 31" the desk says no.

**Segmentation:** three separate blocks: one for the kitchen supplies, one for guests, one for storage. Each has its own start and size. Nobody pays for the empty corridor between them.

| Analogy | Real part |
|---|---|
| Your room name "7" | virtual address |
| Front desk adding 399 | MMU adding base |
| "30 rooms only" | bounds register |
| Three blocks | three segments |

## 3. Diagram

```
 Base and bounds (ch. 15)

 virtual address --> [ < bounds ? ] --yes--> [ + base ] --> physical address
                          |
                          no --> exception (fault)
```

```
 Segmentation (ch. 16): 14-bit virtual address, 16 KB space

 bit 13 12 | 11 ................. 0
 +--------+-----------------------+
 | seg no |        offset         |
 +--------+-----------------------+
   seg  name   Base  Size  Grows +?
   00   code   32K   2K    1
   01   heap   34K   3K    1
   11   stack  28K   2K    0   (grows toward lower addresses)
```

```mermaid
flowchart TD
  A[Virtual address] --> B[Top bits pick segment]
  B --> C{Offset within size?}
  C -->|yes| D[Physical = base + offset]
  C -->|no| E[Segmentation fault]
  B -->|stack: negative growth| F[offset minus max segment size]
  F --> C
```

## 4. What the hardware and the OS must do (ch. 15)

| Who | Needs |
|---|---|
| Hardware | privileged mode, base and bounds registers, translate each address, check bounds, privileged instructions to set the registers, raise exceptions |
| OS | find free physical space for a new process, free it at exit, **save and restore base and bounds on a context switch**, handle the exceptions |

The OS keeps a **free list** of physical memory (see [lesson 10](./10-free-space-management.md)). On a context switch the OS saves the old process's base and bounds in its process control block (PCB) and loads the new process's pair. (Context switch itself: [03](./03-limited-direct-execution-and-context-switch.md).)

### The weakness: internal waste

A 16 KB address space with only a little in use still needs one big block in physical memory. The unused middle (between heap and stack) is waste **inside** the block. This is **internal fragmentation**.

### Segmentation fixes this (ch. 16)

- Each segment can sit in a different place and has its own size. The gap is not mapped.
- **Which segment?** Use the top bits of the virtual address (explicit approach). Two bits give four segments.
- **The stack grows backward.** The hardware needs a "grows positive?" bit. For negative growth, the offset becomes `offset - max_segment_size`.
- **Sharing.** A code segment can be shared by two processes if it has a **protection bit** (read-execute only).
- **Coarse vs fine grained.** A few big segments is coarse. Thousands of small ones is fine and needs a segment table in memory.

### The new problem: external fragmentation

Segments have different sizes, so physical memory becomes full of small gaps. A request for a big segment may fail even if the total free space is big enough. Two cures:

- **Compaction**: copy segments next to each other. It costs a lot of copying and makes growth hard.
- **Smarter free-list algorithms** (best fit, buddy, etc.): see [lesson 10](./10-free-space-management.md). None of them fix it for good. Paging does ([lesson 11](./11-paging-and-tlbs.md)).

## 5. Worked numbers

**Base and bounds** (OSTEP ch. 15: 4 KB space loaded at 16 KB):

| Virtual | Check | Physical |
|---|---|---|
| 0 | 0 < 4096 | 16384 (16 KB) |
| 1 KB (1024) | ok | 17408 (17 KB) |
| 3000 | ok | 16384 + 3000 = 19384 |
| 4400 | 4400 >= 4096 | **fault** |

**Segmentation** (ch. 16: 16 KB space, 2 segment bits, 12 offset bits, max segment 4 KB):

- Heap, virtual 4200. Segment bits `01`. Offset = 4200 - 4096 = 104. Physical = 34 KB + 104 = 34816 + 104 = **34920**.
- Stack, virtual 15 KB = 15360 = `0x3C00`. Segment bits `11`. Offset = 3072 (3 KB). Negative offset = 3072 - 4096 = -1024. Physical = 28 KB - 1 KB = **27 KB** = 27648.
- Heap, virtual 7 KB. Offset 3 KB, size is 3 KB, so offset >= size: **fault**.

**Simulator cross-check.** OSTEP's `segmentation.py` with `-a 128 -p 512 -b 0 -l 20 -B 512 -L 20 -s 0 -c` (I ran it) gives: VA 108 is valid in segment 1 and maps to 492. VA 97, 53, 33 and 65 are violations. The demo below asserts the same. For 108: top bit is 1, so segment 1, offset is 108 - 64 = 44, negative offset is 44 - 64 = -20, and 512 - 20 = 492. And `relocation.py -s 1 -c` (base 13884, limit 290): VA 261 maps to 14145. VA 782 and 507 fault.

**Waste math.** A 16 KB slot that holds 3 KB of real data wastes 13 KB inside it. With three segments of 2 KB, 3 KB and 2 KB you reserve 7 KB. The real use differs, but the empty gap is free.

## 6. Runnable Python demo

Brute force first: in software, add the base to every address in the loader (static relocation). It needs no hardware, but it cannot protect one process from another and cannot move a process later. The better idea is the two schemes below. Each translation is O(1) time and O(1) space (a few registers).

```python
"""Lesson 09 demo: base-and-bounds and segmentation.

Single-threaded. Asserts reproduce numbers printed in OSTEP chapters 15 and 16
and the output of the OSTEP simulators relocation.py and segmentation.py.
"""


class Fault(Exception):
    """Raised for a segmentation violation (out of bounds)."""


# ---------- Brute-force idea: no hardware, add base in software every time ----------
# (Static relocation: the loader rewrites addresses once, no protection.)
# We skip it in code. It is slow to load and cannot protect processes.


# ---------- Better idea 1: dynamic relocation (base and bounds) ----------
def base_bounds(vaddr, base, bounds):
    """Hardware check: bounds first (bounds = size of the address space), then add base.

    Time O(1), space O(1): two registers per CPU.
    """
    if vaddr < 0 or vaddr >= bounds:
        raise Fault(f"vaddr {vaddr} outside bounds {bounds}")
    return base + vaddr


# ---------- Better idea 2: segmentation (a base and bounds pair per segment) ----------
class Segment:
    def __init__(self, base, size, grows_positive=True):
        self.base = base
        self.size = size
        self.grows_positive = grows_positive


def segment_translate(vaddr, segs, seg_bits, va_bits):
    """Top `seg_bits` bits pick the segment, the rest is the offset.

    segs is a dict: segment number -> Segment.
    Negative-growing segments (the stack) use offset - max_segment_size.
    """
    offset_bits = va_bits - seg_bits
    max_seg = 1 << offset_bits
    seg_no = vaddr >> offset_bits
    offset = vaddr & (max_seg - 1)
    seg = segs.get(seg_no)
    if seg is None:
        raise Fault(f"no segment {seg_no}")
    if seg.grows_positive:
        if offset >= seg.size:
            raise Fault(f"offset {offset} >= size {seg.size}")
        return seg.base + offset
    # Negative growth: the real offset is negative.
    neg = offset - max_seg
    if -neg > seg.size:
        raise Fault(f"neg offset {neg} beyond size {seg.size}")
    return seg.base + neg


KB = 1024


def main():
    # ----- OSTEP ch. 15 example: 4 KB space loaded at 16 KB -----
    assert base_bounds(0, 16 * KB, 4 * KB) == 16 * KB
    assert base_bounds(1 * KB, 16 * KB, 4 * KB) == 17 * KB
    assert base_bounds(3000, 16 * KB, 4 * KB) == 19384
    try:
        base_bounds(4400, 16 * KB, 4 * KB)
        raise AssertionError("4400 must fault")
    except Fault:
        pass

    # ----- Cross-check with relocation.py -s 1 (base 13884, limit 290) -----
    assert base_bounds(261, 13884, 290) == 14145
    for bad in (782, 507):
        try:
            base_bounds(bad, 13884, 290)
            raise AssertionError("must fault")
        except Fault:
            pass

    # ----- OSTEP ch. 16 example: 16 KB space, 2 segment bits, 12 offset bits -----
    segs = {
        0: Segment(32 * KB, 2 * KB, True),   # code
        1: Segment(34 * KB, 3 * KB, True),   # heap
        3: Segment(28 * KB, 2 * KB, False),  # stack
    }
    # Heap VA 4200: offset 104, so 34 KB + 104 = 34920.
    assert segment_translate(4200, segs, 2, 14) == 34920
    # Stack VA 15 KB: offset 3 KB, minus 4 KB = -1 KB, so 28 KB - 1 KB = 27 KB.
    assert segment_translate(15 * KB, segs, 2, 14) == 27 * KB
    # Heap VA 7KB is offset 3 KB, which is at the 3 KB limit: fault.
    try:
        segment_translate(4 * KB + 3 * KB, segs, 2, 14)
        raise AssertionError("heap 7KB must fault")
    except Fault:
        pass
    # Segment 2 is unused here: fault.
    try:
        segment_translate(2 * 4 * KB, segs, 2, 14)
        raise AssertionError("seg 2 must fault")
    except Fault:
        pass

    # ----- Cross-check with segmentation.py -a 128 -p 512 -b 0 -l 20 -B 512 -L 20 -s 0 -----
    sim = {
        0: Segment(0, 20, True),
        1: Segment(512, 20, False),
    }
    # VA 108 is in segment 1, offset 44, negative -20, so 512 - 20 = 492.
    assert segment_translate(108, sim, 1, 7) == 492
    # These four are violations in the simulator output.
    for va in (97, 53, 33, 65):
        try:
            segment_translate(va, sim, 1, 7)
            raise AssertionError(f"VA {va} must fault")
        except Fault:
            pass

    # ----- Waste math: base-and-bounds with a 16 KB space but only 3 KB used -----
    used = 1 * KB + 1 * KB + 1 * KB  # code + heap + stack in use
    space = 16 * KB
    internal_waste = space - used
    assert internal_waste == 13 * KB
    # With segmentation we only reserve what each segment needs.
    seg_reserved = 2 * KB + 3 * KB + 2 * KB
    assert seg_reserved < space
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

- Forgetting the bounds check, or doing it after the add with the wrong limit meaning.
- Mixing "bounds = size" with "bounds = end address". Both are fine, but pick one.
- For the stack: using `base + offset` and not `base + (offset - max_segment_size)`.
- Saying segmentation has no fragmentation. It removes internal waste but adds **external** fragmentation.
- Saying the OS translates every address. The **hardware** does it. The OS sets up and handles faults.
- Using "segmentation fault" for every crash. It is an access outside valid memory.

## 8. How it shows up in the interview

**Question files that use this lesson:**

- [A18 thread-safe memory allocator](../../example-questions/A18-thread-safe-memory-allocator.md): free-list fragmentation is the same problem as external fragmentation here.
- [T09 design memory allocator](../../../algorithm-coding/example-questions/T09-design-memory-allocator.md).
- [M01 OS and threading MCQs](../../example-questions/M01-os-and-threading-mcqs.md).

**OA-style MCQs**

1. A process has base 8000 and bounds 1000. What happens for virtual address 1200?
   a) 9200  b) 8000  c) fault  d) wraps to 200.
   **Answer: c.** 1200 >= 1000.
2. Same registers. Virtual address 999 maps to:
   a) 8999  b) 9000  c) 999  d) fault.
   **Answer: a.** 8000 + 999.
3. What does segmentation add that base and bounds lacks?
   a) a TLB  b) no gap cost between heap and stack  c) no fragmentation  d) disk swapping.
   **Answer: b.**
4. What problem does segmentation bring?
   a) internal fragmentation inside each page  b) external fragmentation  c) page faults  d) cache misses.
   **Answer: b.**
5. On a context switch, the OS must:
   a) flush the disk  b) save and restore base and bounds  c) change the clock  d) nothing.
   **Answer: b.**

**Likely follow-ups**

- "Who does the translation, the OS or the hardware?" (hardware, with registers the OS set.)
- "How does the hardware know which segment?" (top bits, or the instruction type; OSTEP shows top bits.)
- "How do you handle a stack that grows down?" (a grows-positive bit and a negative offset.)
- "What is compaction and why avoid it?" (copy cost, and every pointer into a moved segment must be fixed if not translated.)
- "What replaced segmentation?" (paging, [lesson 11](./11-paging-and-tlbs.md).)

## 9. Say it like this

> "Base and bounds is two registers per CPU. The hardware checks the virtual address against bounds, then adds base. The OS sets the registers and saves them on a context switch. It wastes memory inside the block when the space is mostly empty. Segmentation gives a pair per segment, so the empty gap is free, and code can be shared with protection bits. The stack needs a negative offset. The cost is external fragmentation, because segments have different sizes. That is why systems moved to paging."
