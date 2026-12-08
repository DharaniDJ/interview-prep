# 07. Log-structured file systems and flash SSDs

**OSTEP chapters:** 43 (Log-structured File Systems) and 44 (Flash-based SSDs). Source: [file-lfs.pdf](https://pages.cs.wisc.edu/~remzi/OSTEP/file-lfs.pdf), [file-ssd.pdf](https://pages.cs.wisc.edu/~remzi/OSTEP/file-ssd.pdf). Simulators: `file-lfs/lfs.py` and `file-ssd/ssd.py` in [ostep-homework](https://github.com/remzi-arpacidusseau/ostep-homework) (I listed these files; I did not run them). Previous: [06-crash-consistency-fsck-journaling](06-crash-consistency-fsck-journaling.md). Next: [08-data-integrity-checksums](08-data-integrity-checksums.md).

## 1. The idea in plain words

**LFS.** Writes in place cost seeks. LFS never overwrites. It collects all updates (data, inodes) in memory, and when a **segment** (a few MB) is full, it writes it to the disk in **one long sequential write**. The disk is used like a log. Old versions become garbage. A **cleaner** later compacts live data into new segments.

Because inodes now move, LFS adds one level of indirection: the **inode map (imap)** maps inode number -> current inode address. A fixed **checkpoint region (CR)** points to the latest imap pieces. The CR is written rarely (about every 30 seconds in the chapter).

**Flash SSD.** Flash has three operations: **read a page** (fast), **erase a block** (slow, wipes many pages), **program a page** (only on an erased page). You cannot overwrite a page. Blocks also **wear out** (the chapter: about 10,000 erase cycles for MLC, 100,000 for SLC). So an SSD has an **FTL** (flash translation layer) that is itself **log-structured**: it writes new data to a fresh page, remembers the mapping, and cleans old blocks later (garbage collection).

The summary dialogue (chapter 46) says exactly this: FTLs use log structuring inside, so the ideas live on.

## 2. Real-life analogy

A diary. In-place update: you tear out the page and rewrite it (slow, messy). Log: you always write on the next empty page and cross out the old entry. Now the diary fills up with crossed-out lines. The cleaner copies the live entries to a new diary and throws the old one away. The imap is the index at the front: "my topic X is now on page 213".

## 3. Diagram

```
 LFS on disk (time goes right)
 | CR | [ D0 D1 I(k) imap | D2 I(j) imap | ... ] ----> log grows
        ^ segment 0       ^ segment 1
 CR -> imap chunk -> inode k -> data D0, D1

 Update block 0 of file k:  write D0' + I(k)' + imap' at the log end (D0, I(k) become garbage)

 Cleaner:  read M old segments -> keep only live blocks -> write N new segments (N < M)
 live check: segment summary says block = (inode N, offset T)
             live iff imap[N] -> inode -> pointer at T == this address

 SSD
 +-- block (e.g. 256 KB) -------------------+
 | page | page | page | ... (4 KB each)      |   erase = whole block
 +------------------------------------------+
 FTL mapping table:  logical page 100 -> physical page 4
 rewrite 100:  program a new free page (say 6), map 100 -> 6, page 4 becomes garbage
```

## 4. Worked numbers

**LFS buffering (chapter 43):** to reach a fraction F of peak bandwidth, buffer `D = F/(1-F) * R_peak * T_position`. With a positioning time of 10 ms and 100 MB/s, F = 0.9: D = 9 * 100 MB/s * 0.01 s = **9 MB** (the book's own example).

**Flash latencies (chapter 44, Figure 44.2):**

| Type | Read | Program | Erase |
|---|---|---|---|
| SLC | 25 us | 200-300 us | 1500-2000 us |
| MLC | 50 us | 600-900 us | about 3000 us |
| TLC | about 75 us | about 900-1350 us | about 4500 us |

**Direct-mapped FTL (the bad design):** to write one 4 KB page, read the whole block, erase it, program all pages again. With 256 KB blocks, that is 64 pages. My calculation with MLC (read 50 us, program 600 us, erase 3000 us): read 63 pages = 3.15 ms, erase 3 ms, program 64 pages = 38.4 ms. Total about **44.5 ms** for one 4 KB write. A log-structured write costs about one program, **0.6 ms**. That is about 74 times less. Write amplification is 64.

**Mapping table size (chapter 44.9):** a 1 TB SSD with one 4-byte entry per 4 KB page needs 1 GB of RAM for mapping. Fixes in the chapter: block-level mapping (smaller table, bad small writes), **hybrid** mapping, caching only the active part of the table.

**Wear leveling:** the FTL spreads erases over all blocks so that they die at about the same time. **Overprovisioning** (extra hidden capacity) and **TRIM** (the OS tells the SSD that a block is dead) reduce garbage collection cost.

## 5. Runnable demo

**Brute force:** overwrite in place. Fine on a RAM array; wrong for flash and for a disk with seeks.
**Thought process:** never overwrite. Append new versions, keep a map from name to latest address, clean later.
**Better approach:** two small simulators. Part 1 is a mini LFS (buffered segments, imap, checkpoint, cleaner, crash). Part 2 compares a direct-mapped FTL and a log-structured FTL on the same hot workload and counts programs and erases.

Complexity: LFS read is O(1) (imap, inode, data). The cleaner is O(blocks in cleaned segments). FTL write is O(1) amortized, GC is O(pages per block). Single-threaded; a real one needs a lock around the log tail and the mapping table.

```python
# ======================= part 1: mini LFS =======================
class MiniLFS:
    def __init__(self, seg_size=8):
        self.seg_size = seg_size
        self.log = []              # flushed log; entry = (kind, a, b, c)
        self.buf = []              # in-memory segment buffer, not yet on "disk"
        self.imap = {}             # inode number -> address of latest inode
        self.cr = {"imap": {}, "end": 0}      # checkpoint region
        self.flushes = 0           # number of big sequential segment writes
        self.freed = set()

    def _append(self, entry):
        self.buf.append(entry)
        addr = len(self.log) + len(self.buf) - 1
        if len(self.buf) == self.seg_size:
            self._flush()
        return addr

    def _flush(self):
        if self.buf:
            self.log.extend(self.buf)
            self.buf = []
            self.flushes += 1      # ONE long write for the whole segment

    def _entry(self, addr):
        if addr < len(self.log):
            return self.log[addr]
        return self.buf[addr - len(self.log)]

    def write(self, ino, off, payload):
        # new data block, then a new inode that points to it, then update the imap
        old = self._entry(self.imap[ino])[2] if ino in self.imap else {}
        daddr = self._append(("data", ino, off, payload))
        blocks = dict(old)
        blocks[off] = daddr
        iaddr = self._append(("inode", ino, blocks, None))
        self.imap[ino] = iaddr

    def read(self, ino, off):
        inode = self._entry(self.imap[ino])
        return self._entry(inode[2][off])[3]

    def checkpoint(self):
        self._flush()
        self.cr = {"imap": dict(self.imap), "end": len(self.log)}

    def crash(self):
        # the in-memory buffer and imap are lost; flushed segments stay on disk.
        # the imap comes back from the last checkpoint region
        self.buf = []
        self.imap = dict(self.cr["imap"])

    def roll_forward(self):
        # read the log after the checkpoint and re-apply every valid inode
        replayed = 0
        for addr in range(self.cr["end"], len(self.log)):
            kind, ino = self.log[addr][0], self.log[addr][1]
            if kind == "inode":
                self.imap[ino] = addr
                replayed += 1
        return replayed

    def live(self, addr):
        kind, ino, a, _ = self._entry(addr)
        if ino not in self.imap:
            return False
        inode_addr = self.imap[ino]
        if kind == "inode":
            return inode_addr == addr
        return self._entry(inode_addr)[2].get(a) == addr

    def clean(self, seg_index):
        # read one old segment, copy live blocks to the log end, free the segment
        start = seg_index * self.seg_size
        live = [a for a in range(start, start + self.seg_size)
                if a not in self.freed and self.live(a)]
        moved = 0
        for a in live:
            kind, ino, x, payload = self._entry(a)
            if kind == "data":
                self.write(ino, x, payload)
                moved += 1
            # a live inode is rewritten by the data write above (its block changed)
        self.freed.update(range(start, start + self.seg_size))
        return moved


# ======================= part 2: two FTLs =======================
PAGES = 4          # pages per block (small on purpose)
NBLOCKS = 8


class DirectFTL:
    def __init__(self):
        self.programs = self.erases = self.reads = 0
        self.erase_count = [0] * NBLOCKS
        self.user_writes = 0

    def write(self, lpn):
        self.user_writes += 1
        blk = lpn // PAGES
        self.reads += PAGES - 1             # read the other pages of the block
        self.erases += 1                    # erase the whole block
        self.erase_count[blk] += 1
        self.programs += PAGES              # program all pages again


class LogFTL:
    def __init__(self):
        self.map = {}                        # logical page -> (block, slot)
        self.store = {}                      # (block, slot) -> value kept in that page
        self.valid = [set() for _ in range(NBLOCKS)]   # valid slots per block
        self.next_free = [0] * NBLOCKS       # next slot to program in each block
        self.cur = 0                         # the block we are programming now
        self.programs = self.erases = self.reads = 0
        self.erase_count = [0] * NBLOCKS
        self.user_writes = 0

    def _free_blocks(self):
        return [b for b in range(NBLOCKS) if self.next_free[b] == 0 and b != self.cur]

    def _program(self, block, lpn, value):
        slot = self.next_free[block]
        self.next_free[block] += 1
        self.valid[block].add(slot)
        self.map[lpn] = (block, slot)
        self.store[(block, slot)] = value
        self.programs += 1

    def write(self, lpn, value=None):
        self.user_writes += 1
        if lpn in self.map:
            b, s = self.map.pop(lpn)         # forget the old copy, so GC cannot move it
            self.valid[b].discard(s)         # the old copy becomes garbage
        if self.next_free[self.cur] == PAGES:
            self._new_cur()
        self._program(self.cur, lpn, value)

    def read(self, lpn):
        return self.store[self.map[lpn]]

    def _new_cur(self):
        # invariant: at least one free block is always kept in reserve for GC
        free = self._free_blocks()
        if len(free) >= 2:
            self.cur = free[0]
        else:
            self._gc(free[0])

    def _gc(self, dest):
        # victim = the full block with the fewest valid pages (may be the old cur)
        full = [b for b in range(NBLOCKS) if self.next_free[b] == PAGES]
        victim = min(full, key=lambda b: len(self.valid[b]))
        live = sorted(lpn for lpn, (b, s) in self.map.items() if b == victim)
        if len(live) == PAGES:
            raise OSError("no garbage to collect: the device is full of valid data")
        # copy the live pages into the reserve block, then erase the victim
        for lpn in live:
            _, s = self.map[lpn]
            value = self.store.pop((victim, s))
            self.reads += 1
            self._program(dest, lpn, value)
        for s in range(PAGES):
            self.store.pop((victim, s), None)
        self.erases += 1
        self.erase_count[victim] += 1
        self.next_free[victim] = 0
        self.valid[victim] = set()
        # the partly filled reserve block becomes the block we program next
        self.cur = dest


if __name__ == "__main__":
    # ---------- LFS ----------
    fs = MiniLFS(seg_size=8)
    # 4 files, one block each: 4 data + 4 inode = 8 entries = exactly 1 segment write
    for ino in range(1, 5):
        fs.write(ino, 0, f"v1-of-{ino}".encode())
    print("8 small writes -> segment flushes:", fs.flushes)
    assert fs.flushes == 1
    assert fs.read(3, 0) == b"v1-of-3"
    fs.checkpoint()
    # update file 1 twice; the old copies are garbage
    fs.write(1, 0, b"v2")
    fs.write(1, 0, b"v3")
    assert fs.read(1, 0) == b"v3"
    # first segment holds old inode/data of file 1 (dead) and live ones of files 2-4
    live_in_seg0 = [a for a in range(8) if fs.live(a)]
    print("live entries in segment 0:", live_in_seg0)
    assert len(live_in_seg0) == 6          # file 1's old data + inode are garbage
    moved = fs.clean(0)
    assert moved == 3                      # data of files 2, 3, 4 were copied forward
    assert fs.read(2, 0) == b"v1-of-2" and fs.read(1, 0) == b"v3"
    # crash: unflushed buffer is lost, state returns to the checkpoint
    fs.crash()
    assert fs.read(1, 0) == b"v1-of-1"

    # crash recovery with roll forward: updates flushed after the checkpoint come back
    lf = MiniLFS(seg_size=8)
    for ino in range(1, 5):
        lf.write(ino, 0, b"old")
    lf.checkpoint()
    for ino in range(1, 5):
        lf.write(ino, 0, b"new")             # 8 entries: one full segment, flushed
    lf.write(1, 0, b"lost")                  # still in the buffer when we crash
    lf.crash()
    # without roll forward we only see the checkpoint
    assert lf.read(1, 0) == b"old"
    assert lf.roll_forward() == 4
    assert [lf.read(i, 0) for i in range(1, 5)] == [b"new"] * 4
    # the buffered write was never on disk, so it is gone (the last seconds are lost)
    # random check against a simple model: a dict of the last value written per file
    import random
    rng = random.Random(5)
    for _ in range(200):
        t = MiniLFS(seg_size=rng.choice([2, 4, 8]))
        model, ckpt = {}, {}
        for step in range(rng.randint(1, 30)):
            ino = rng.randint(1, 4)
            v = b"v%d" % step
            t.write(ino, 0, v)
            model[ino] = v
            if rng.random() < 0.15:
                t.checkpoint()
                ckpt = dict(model)
        for ino, v in model.items():
            assert t.read(ino, 0) == v           # reads see the newest value
        t.crash()
        t.roll_forward()
        # after recovery, every file shows its value from the checkpoint or a newer one
        flushed = {}
        for addr in range(len(t.log)):
            if t.log[addr][0] == "data":
                flushed[t.log[addr][1]] = t.log[addr][3]
        for ino, v in ckpt.items():
            assert t.read(ino, 0) in (v, flushed.get(ino))

    # ---------- FTL ----------
    d, l = DirectFTL(), LogFTL()
    # hot workload: keep overwriting 6 logical pages (of 32 total)
    work = [i % 6 for i in range(600)]
    for lpn in work:
        d.write(lpn)
        l.write(lpn, lpn)
    wa_direct = d.programs / d.user_writes
    wa_log = l.programs / l.user_writes
    print("write amplification  direct:", wa_direct, " log:", round(wa_log, 2))
    assert wa_direct == PAGES
    assert wa_log < 2
    # wear: direct mapped hammers 2 blocks; log spreads erases
    print("max erases per block  direct:", max(d.erase_count), " log:", max(l.erase_count))
    assert max(l.erase_count) < max(d.erase_count)
    # the log FTL still returns the right place for every logical page
    assert sorted(l.map) == [0, 1, 2, 3, 4, 5]

    # random workloads against a simple model (a dict of the last value per page)
    import random
    rng = random.Random(1)
    for working_set in (6, 16, 20):
        for trial in range(30):
            t = LogFTL()
            model = {}
            for step in range(rng.randint(50, 400)):
                lpn = rng.randrange(working_set)
                t.write(lpn, (lpn, step))
                model[lpn] = (lpn, step)
            assert {k: t.read(k) for k in model} == model
            # the number of valid pages equals the number of mapped pages
            assert sum(len(v) for v in t.valid) == len(t.map) == len(model)
            assert sum(t.erase_count) == t.erases
    # a full device of valid data cannot be garbage collected: refuse, do not crash
    full = LogFTL()
    try:
        for lpn in range(NBLOCKS * PAGES):
            full.write(lpn, lpn)
        raise SystemExit("expected OSError")
    except OSError:
        pass

    # hot and cold mix: GC must copy cold pages, so write amplification is above 1
    mix = LogFTL()
    for lpn in range(16):                       # cold data, written once
        mix.write(lpn, lpn)
    for _ in range(1500):                       # hot data, rewritten again and again
        mix.write(16 + rng.randrange(4), 0)
    wa_mix = mix.programs / mix.user_writes
    print("write amplification with cold data:", round(wa_mix, 2))
    assert wa_mix > 1.0

    # ---------- chapter numbers ----------
    assert round(0.9 / 0.1 * 100 * 0.01) == 9               # LFS buffer in MB
    assert 1024 ** 4 // 4096 * 4 == 1024 ** 3               # 1 TB map = 1 GiB
    direct_us = 63 * 50 + 3000 + 64 * 600                   # MLC, 64-page block
    assert direct_us == 44550 and direct_us // 600 == 74
    print("all asserts passed")
```

**Test run**

```text
8 small writes -> segment flushes: 1
live entries in segment 0: [2, 3, 4, 5, 6, 7]
write amplification  direct: 4.0  log: 1.0
max erases per block  direct: 400  log: 36
write amplification with cold data: 1.02
all asserts passed
```

The log FTL shows write amplification 1.0 because this hot workload leaves whole blocks dead, so GC copies nothing. That is the best case. With a mix of cold pages (written once) and hot pages (rewritten a lot), some blocks hold live cold pages and GC must copy them, so amplification goes above 1. The mixed run prints a small number, 1.02, because only a few blocks mix the two kinds. The first version of this simulator crashed with an `IndexError` on non-cyclic workloads. The random check against a dictionary found a second bug (GC copied a page that was being rewritten). Both are fixed. The simulator keeps one free block in reserve for GC and raises `OSError` if the device is full of valid data.

### 5b. LFS crash recovery and the wandering tree (OSTEP 43.12)

Two things can be cut by a crash: a segment write and a checkpoint-region (CR) write.

- **CR write.** LFS keeps **two CRs**, one at each end of the disk, and writes them **alternately**. Each CR update writes a header with a timestamp, then the body, then a last block with a timestamp. After a crash, LFS uses the **newest CR whose two timestamps match**. A half-written CR is detected and ignored.
- **Segment writes.** The CR is written only about every 30 seconds, so the last consistent snapshot may be old. Reading the CR, the imap pieces and what they point to loses the last seconds. To get most of them back LFS uses **roll forward**: start at the last CR, find the end of the log (the CR holds it), read the later segments, and re-apply every valid update. The demo's `roll_forward` does this for inodes. Whatever was still only in the memory buffer is lost.
- **Recursive update problem** (the "wandering tree"). In a copy-on-write file system an update writes a **new** inode. The directory that names the file holds the inode's address, so the directory must be rewritten too. Then its parent holds the directory's address, and so on up to the root. Example for `/a/b/c`: moving the inode of `c` rewrites `c`'s inode, then directory `b`, then `a`, then `/`: 4 writes up the tree. LFS avoids this with the **imap**: directories hold the stable inode **number**, and only the imap entry changes. The numbers 4 and the path are my own example, not from OSTEP.

### 5c. SSD versus HDD (OSTEP 44.11)

Table 44.4 in the chapter, in MB/s. The text extraction of that table was jumbled, so I matched the rows by the order of the device names. I checked the pattern with the chapter text, which says random write beats random read on SSDs.

| Device | Random read | Random write | Sequential read | Sequential write |
|---|---|---|---|---|
| Samsung 840 Pro SSD | 103 | 287 | 421 | 384 |
| Seagate 600 SSD | 84 | 252 | 424 | 374 |
| Intel 335 SSD | 39 | 222 | 344 | 354 |
| Seagate Savvio 15K.3 HDD | 2 | 2 | 223 | 223 |

- **Random I/O:** SSDs reach tens to hundreds of MB/s. The fast HDD gets about 2 MB/s (the chapter rounded up to get 2).
- **Sequential I/O:** the gap is small. A hard drive is a fine choice if sequential speed is all you need.
- **Random write beats random read** on these SSDs, because the log-structured FTL turns random writes into sequential ones.
- **Cost (the chapter, with a 2015-era number):** an SSD at about $150 for 250 GB is 60 cents per GB. A hard drive at about $50 for 1 TB is 5 cents per GB. More than 10 times. So big data centers use hard drives for cold data and SSDs for hot data.
- **Reliability:** wear out (about 10,000 erase cycles for MLC, 100,000 for SLC, and real lifetimes may be longer) and **disturbance**, where reading or programming a page flips bits in neighbours.

## 6. Common mistakes

- Saying LFS has no inodes. It has inodes, but they move, so it needs the **imap**.
- Forgetting the CR. Without a fixed place to start, nothing can find the imap.
- Saying SSDs "overwrite a page". They program an erased page, and erase a whole block.
- Mixing up the flash words: a **block** (erase unit, 128-256 KB) and a **page** (program/read unit, a few KB) differ from the same words in the disk and VM chapters.
- Ignoring garbage collection cost. A block with many live pages costs reads and writes before it can be erased.
- Treating SSD wear as zero. The chapter notes the rated cycles, and also notes real lifetimes may be longer than the rating.
- In LFS, forgetting that a long run of cold data makes the cleaner choose between hot and cold segments (the chapter: clean cold segments sooner, hot ones later).
- Forgetting that LFS crash recovery uses the newest consistent checkpoint plus **roll forward** over the log written after it (section 5b).

## 7. How it shows up in the interview

Linked questions: [A17-snapshot-map](../../example-questions/A17-snapshot-map.md) (versions kept, old ones kept readable: the log idea), [B18-snapshot-array](../../../algorithm-coding/example-questions/B18-snapshot-array.md) (same idea, array form), [A18-thread-safe-memory-allocator](../../example-questions/A18-thread-safe-memory-allocator.md) (free space and compaction).

**MCQs**

1. Why does LFS need an imap? a) inodes move on every write b) bitmaps are too big c) to cache blocks d) for security. **Answer: a.**
2. What does the LFS cleaner do? a) erases flash b) copies live blocks from old segments to new ones and frees the old ones c) compresses files d) syncs the CR. **Answer: b.**
3. What can a flash chip NOT do directly? a) read a page b) program an erased page c) overwrite a programmed page d) erase a block. **Answer: c.**
4. Why does the FTL spread writes across blocks? a) wear leveling b) RAID c) caching d) encryption. **Answer: a.**
5. A 1 TB SSD, 4 KB pages, 4-byte entries: page-level mapping table size? a) 1 MB b) 1 GB c) 1 TB d) 4 GB. **Answer: b.**

**Likely follow-ups, with spoken answers**

- **What is TRIM and who sends it?** "The operating system sends TRIM to tell the SSD that a range of addresses is dead, for example after a file is deleted. The SSD can then skip copying those pages during garbage collection. A hard drive does not need it."
- **What is overprovisioning?** "The SSD hides extra flash that the user cannot address. GC then always has free blocks and finds blocks with more garbage, so it copies less."
- **What is write amplification, and how do I compute it?** "It is the bytes the FTL writes to flash divided by the bytes the user wrote. In my demo a direct-mapped FTL with 4-page blocks has 4. A log FTL on a hot cyclic workload has 1.0. With cold data mixed in it is a little above 1. Wear leveling also adds to it."
- **How does a log give crash consistency?** "I never overwrite. The last checkpoint is a consistent snapshot. Two checkpoint regions are written alternately with timestamps, so a torn one is detected. Roll forward then re-applies valid updates from the log after the checkpoint. The last few seconds that were only in memory are lost."
- **What is the recursive update problem?** "If a new copy of a file must be named by its parent, the parent changes too, and so on to the root. LFS stops this with the inode map: directories keep the inode number, and only the imap entry changes."
- **SSD versus HDD?** "SSD wins by about 20 to 140 times on random I/O in the chapter table (my own division). On sequential I/O it wins by about 1.5 to 2 times. HDD wins on cost per GB, by more than 10 times in the chapter. SSD random writes can beat random reads because of the log."
- **Why does the cleaner prefer cold segments first?** "A hot segment keeps being overwritten, so waiting makes more of it garbage. A cold segment stays the same, so cleaning it early pays off. The chapter says this."

## 8. Say it like this

> "LFS never overwrites. It buffers writes in a segment and writes the segment in one long sequential write. Because inodes move, an inode map tells me where each inode is now, and a checkpoint region tells me where the imap is. Old versions are garbage, so a cleaner copies live blocks forward. An SSD does the same inside, in the FTL. Flash can read a page, but to write it must program an erased page, and erase works on a whole block. So the FTL writes to a fresh page, remembers the mapping, spreads the erases for wear leveling, and runs garbage collection."
