# 05. FFS: locality and the Fast File System

**OSTEP chapter:** 41 (Locality and The Fast File System). Source: [file-ffs.pdf](https://pages.cs.wisc.edu/~remzi/OSTEP/file-ffs.pdf). Simulator: `file-ffs/ffs.py` with sample inputs `in.example1`, `in.example2`, `in.fragmented`, `in.largefile`, `in.manyfiles`, `in.medfile`, `in.empty` in [ostep-homework](https://github.com/remzi-arpacidusseau/ostep-homework) (I listed the folder; I did not run `ffs.py`). Previous: [04-file-system-implementation](04-file-system-implementation.md). Next: [06-crash-consistency-fsck-journaling](06-crash-consistency-fsck-journaling.md).

## 1. The idea in plain words

The old Unix file system treated the disk like random-access memory. It put all inodes at one end and data at the other. Reading a file meant long seeks. Files also got **fragmented** as they were created and deleted.

FFS (Berkeley, 1980s) kept the same interface (`open`, `read`, `write`) but changed the **layout**. It is **disk aware**. The rule: **put related things close together.**

- The disk is split into **block groups** (cylinder groups). Each group has its own superblock copy, bitmaps, inodes and data blocks. A seek inside one group is short.
- **Directories:** put a new directory in the group with few directories and many free inodes (to balance).
- **Files:** put the file's inode and data blocks in the same group, and put files of one directory in the directory's group.
- **Large files:** do not let one file fill a group. After the first chunk, move to another group. Chunks must be big enough to **amortize** the seek.

Small extras: sub-blocks for small files, long file names, symbolic links, and an atomic `rename`.

## 2. Real-life analogy

A school office. Old way: all student forms in one cabinet, all photos in another cabinet far away. New way: each class has its own drawer with forms and photos together. A very large project (one huge file) gets split over several drawers, so it does not take over one class's drawer.

## 3. Diagram

```
 Disk = groups of blocks
 +---------+---------+---------+---------+
 | group 0 | group 1 | group 2 | group 3 | ...
 +---------+---------+---------+---------+
 each group: [S][ib][db][inodes ... ][data ... ]

 Files /a/c /a/d /a/e  and  /b/f    (OSTEP example, 10 inodes + 10 blocks per group)
 group inodes       data
   0   /---------   /---------
   1   acde------   accddee---
   2   bf--------   bff-------
```

## 4. Worked numbers (amortization, from the chapter)

Chunk size needed to spend a fraction `f` of time transferring: positioning time P, transfer rate R.

`chunk = R * P * f / (1 - f)`

With P = 10 ms and R = 40 MB/s (1 MB = 1024 KB, as in the book):

| Target | Chunk size |
|---|---|
| 50% of peak | 409.6 KB |
| 90% of peak | about 3.6 MB |
| 99% of peak | about 39.6 MB |

The closer to peak, the bigger the chunk. The mechanical side of disks improves slowly while transfer rates grow, so chunks must get bigger over time.

FFS did not use this formula directly. It used a simple rule: with 4 KB blocks and 32-bit addresses, the first 12 blocks (48 KB, direct pointers) stay in the inode's group. Then each indirect block and all the 1024 blocks it points to (4 MB) go to a different group.

The chapter also shows **namespace locality** from the SEER traces: nearly 40% of file accesses were to the same file or to one in the same directory (path distance zero or one), and another 25% or so were at distance two. So the FFS locality assumption fits those traces.

## 5. Runnable demo

**Brute force:** put each new file in the first group with free space (first fit). Files of different directories mix, and one file can eat a whole group.
**Thought process:** choose the group by the FFS rules. Directory: fewest directories, then most free inodes. File: the directory's group. Large file: leave the group after the first chunk.
**Better approach:** the code below reproduces the book's picture exactly, then spreads a large file.

Complexity: choosing a group is O(G) for G groups. Space O(G * (inodes + blocks)). Single-threaded; a real allocator would hold a lock per group, so groups can be allocated in parallel.

```python
INODES = 10
BLOCKS = 10


class FFS:
    def __init__(self, ngroups):
        self.g = ngroups
        # per group: inode slots and data slots, each a one-letter symbol
        self.inodes = [["-"] * INODES for _ in range(ngroups)]
        self.data = [["-"] * BLOCKS for _ in range(ngroups)]
        self.ndirs = [0] * ngroups
        self.group_of = {}                     # path -> group of the inode

    def _free(self, arr):
        return arr.count("-")

    def _put(self, arr, sym, n=1):
        placed = 0
        for i in range(len(arr)):
            if arr[i] == "-" and placed < n:
                arr[i] = sym
                placed += 1
        return placed

    def make_dir(self, path, sym):
        if path == "/":
            grp = 0
        else:
            # FFS rule: few directories first, then many free inodes
            grp = min(range(self.g),
                      key=lambda x: (self.ndirs[x], -self._free(self.inodes[x]), x))
        self.ndirs[grp] += 1
        self._put(self.inodes[grp], sym)
        self._put(self.data[grp], sym)         # one data block for the directory
        self.group_of[path] = grp

    def make_file(self, path, sym, nblocks):
        parent = path.rsplit("/", 1)[0] or "/"
        grp = self.group_of[parent]            # same group as the directory
        self._put(self.inodes[grp], sym)
        self._put(self.data[grp], sym, nblocks)
        self.group_of[path] = grp

    def make_large_file(self, path, sym, nblocks, first_chunk=4, chunk=4):
        """Large file exception: first chunk near the inode, then other groups."""
        # this chunk rule is my own simple rule. OSTEP's rule is: the first 12 blocks
        # (48 KB of direct pointers) stay with the inode, then each indirect block's
        # 1024 blocks (4 MB) go to another group.
        parent = path.rsplit("/", 1)[0] or "/"
        home = self.group_of[parent]
        # refuse before changing anything, so a full disk cannot loop forever
        if sum(self._free(d) for d in self.data) < nblocks:
            raise OSError("no space")
        self._put(self.inodes[home], sym)
        left = nblocks
        placed_in = []
        grp = home
        size = first_chunk
        while left > 0:
            n = self._put(self.data[grp], sym, min(size, left))
            left -= n
            if n:
                placed_in.append(grp)
            size = chunk
            # next chunk goes to the other group with the most free data blocks;
            # if no other group has space, stay (the free-space check above
            # guarantees the current group then has room for what is left)
            others = [x for x in range(self.g) if x != grp and self._free(self.data[x]) > 0]
            if others:
                grp = max(others, key=lambda x: self._free(self.data[x]))
        return placed_in

    def show(self):
        return [("".join(self.inodes[i]), "".join(self.data[i])) for i in range(self.g)]


def chunk_kb(rate_mb_s, pos_ms, frac):
    # book style: 1 MB = 1024 KB
    return rate_mb_s * 1024 * (pos_ms / 1000) * frac / (1 - frac)


if __name__ == "__main__":
    fs = FFS(8)
    fs.make_dir("/", "/")
    fs.make_dir("/a", "a")
    fs.make_dir("/b", "b")
    fs.make_file("/a/c", "c", 2)
    fs.make_file("/a/d", "d", 2)
    fs.make_file("/a/e", "e", 2)
    fs.make_file("/b/f", "f", 2)
    for i, row in enumerate(fs.show()[:3]):
        print(i, row)
    # OSTEP Figure (41.x): same layout as the book
    assert fs.show()[0] == ("/---------", "/---------")
    assert fs.show()[1] == ("acde------", "accddee---")
    assert fs.show()[2] == ("bf--------", "bff-------")
    # files of one directory share a group; /b/f is far away
    assert fs.group_of["/a/c"] == fs.group_of["/a/d"] == fs.group_of["/a/e"] == 1
    assert fs.group_of["/b/f"] == 2

    # large file spreads across groups after the first chunk
    spread = fs.make_large_file("/a/big", "B", 12)
    print("big file chunks in groups:", spread)
    assert spread[0] == 1 and len(set(spread)) > 1

    # a file larger than all free space is refused, not an endless loop
    full = FFS(2)
    full.make_dir("/", "/")
    try:
        full.make_large_file("/big", "B", 1000)
        raise SystemExit("expected OSError")
    except OSError:
        pass
    # one group only: the file stays in that group
    one = FFS(1)
    one.make_dir("/", "/")
    assert set(one.make_large_file("/x", "X", 5)) == {0}

    # random check against a simple model: every block is placed exactly once,
    # or the call refuses when the free space is too small
    import random
    rng = random.Random(7)
    for _ in range(300):
        g = rng.randint(1, 6)
        t = FFS(g)
        t.make_dir("/", "/")
        for k in range(rng.randint(0, 3)):
            t.make_file("/f%d" % k, "f", rng.randint(0, 3))
        free_before = sum(t._free(d) for d in t.data)
        n = rng.randint(1, 4 * g * 3)
        try:
            t.make_large_file("/big", "B", n, rng.randint(1, 4), rng.randint(1, 4))
            assert sum(row.count("B") for row in t.data) == n
        except OSError:
            assert n > free_before
            assert sum(row.count("B") for row in t.data) == 0

    # amortization numbers from the chapter
    c50, c90, c99 = (chunk_kb(40, 10, f) for f in (0.5, 0.9, 0.99))
    print(round(c50, 1), "KB;", round(c90 / 1024, 2), "MB;", round(c99 / 1024, 1), "MB")
    assert abs(c50 - 409.6) < 0.01
    assert abs(c90 / 1024 - 3.6) < 0.05
    assert abs(c99 / 1024 - 39.6) < 0.05
    print("all asserts passed")
```

**Test run**

```text
0 ('/---------', '/---------')
1 ('acde------', 'accddee---')
2 ('bf--------', 'bff-------')
big file chunks in groups: [1, 3, 4, 5]
409.6 KB; 3.6 MB; 39.6 MB
all asserts passed
```

## 6. Common mistakes

- Saying FFS changed the API. It kept the same API and changed only the internals.
- Thinking FFS spreads all files out. It does the **opposite** for related files: it keeps them together. Only large files are spread.
- Forgetting the reason for spreading a large file: a file that fills a group blocks later related files from living there.
- Confusing a symbolic link (a file holding a path) with a hard link (another name for the inode). The chapter notes that a symlink can dangle.
- Forgetting that amortization means "do more work per fixed cost", used also for batching writes and network calls.

## 7. How it shows up in the interview

There is no direct FFS coding task in the example list. The same thinking appears in "design a thread-safe allocator" ([A18-thread-safe-memory-allocator](../../example-questions/A18-thread-safe-memory-allocator.md)) and in [D02-in-memory-file-system](../../example-questions/D02-in-memory-file-system.md): put related data together and use one lock per region (group) instead of one global lock.

**MCQs**

1. Why does FFS split the disk into groups? a) to add RAID b) to keep related inode and data blocks close, so seeks are short c) to encrypt d) to save inodes. **Answer: b.**
2. Where does FFS put the data blocks of a file? a) anywhere b) in the same group as the file's inode c) at the disk end d) in the root group. **Answer: b.**
3. Why does FFS split a large file across groups? a) so it does not fill one group and block related files b) to speed up reading each block c) for RAID d) to save inodes. **Answer: a.**
4. 10 ms positioning, 40 MB/s. Chunk size for 50% of peak? a) 40 KB b) 409.6 KB c) 4 MB d) 40 MB. **Answer: b.**
5. What did FFS add besides layout? a) symlinks, long names, atomic rename b) journaling c) checksums d) copy-on-write. **Answer: a.**

**Likely follow-ups, with spoken answers**

- **What is a "disk-aware" file system, and why does SSD change it?** "FFS knows that seeks are slow, so it keeps related data in one group. An SSD has no arm, so seek distance does not matter. But locality still helps: sequential access is faster and larger writes fit flash pages better. OSTEP's closing talk says these ideas still matter."
- **What is internal fragmentation, and how did sub-blocks help?** "With 4 KB blocks, a 2 KB file wastes half a block, and OSTEP says that could waste roughly half the disk. FFS added 512-byte sub-blocks. A 1 KB file takes two of them. When the file grows to a full block, FFS copies the sub-blocks into a real block."
- **Why does first-fit fragment the disk?** "It puts each new file in the first free hole, so files from different directories mix and big files split into pieces. FFS fights this with group placement."
- **What is parameterization?** "Blocks of a file are laid out with a gap, so the head arrives at the next block just as the read request arrives. Without the gap the head passes it and waits a full turn. It gets only about 50% of peak. Modern drives read the whole track into a track buffer, so this trick is not needed."
- **Why does FFS spread a large file?** "A big file could fill a whole group. Then related small files could not live there. After a first chunk, FFS moves the next chunks to other groups, and the chunks are large enough to hide the seek."

## 8. Say it like this

> "FFS keeps the same file API but lays data out in block groups. A directory goes to a group with few directories and many free inodes. A file's data goes next to its inode, and files in one directory share a group. Large files are broken into chunks across groups so they do not fill one group. Chunk size follows the amortization formula: with a 10 ms seek and 40 MB/s, about 410 KB gets 50% of peak and about 3.6 MB gets 90%."
