# 04. File system implementation (vsfs)

**OSTEP chapter:** 40 (File System Implementation). Source: [file-implementation.pdf](https://pages.cs.wisc.edu/~remzi/OSTEP/file-implementation.pdf). Simulator: `file-implementation/vsfs.py` in [ostep-homework](https://github.com/remzi-arpacidusseau/ostep-homework) (I listed the folder; I did not open or run it). Previous: [03-files-and-directories-syscalls](03-files-and-directories-syscalls.md). Next: [05-ffs-locality](05-ffs-locality.md).

## 1. The idea in plain words

A file system has two sides. **Data structures** on disk (where things live) and **access methods** (what `open`, `read`, `write` do to those structures). The chapter builds a tiny one called **vsfs** (Very Simple File System).

The disk is cut into 4 KB blocks. The blocks hold:

- **Superblock**: facts about the whole file system (how many inodes, where the tables start).
- **Inode bitmap** and **data bitmap**: one bit per inode or data block. 1 = used.
- **Inode table**: an array of **inodes**. An inode holds size, type, owner, times, link count, and the block pointers.
- **Data region**: the file contents and directory contents.

An inode finds its blocks with **direct pointers** (for example 12) and then an **indirect block** (a block full of pointers), a **double indirect** one, and so on. This is a **multi-level index**, like a page table. The alternative is **extents** (start + length), which use less space but are less flexible.

A **directory** is a file whose data is a list of `(name, inode number)` entries.

## 2. Real-life analogy

A big warehouse. The superblock is the sign at the door. Bitmaps are a wall board with one light per shelf (on = taken). Inodes are index cards in a card box: each card says where the boxes of one customer are. Direct pointers: the card lists 12 shelf numbers. If that is not enough, the card points to a second card that lists 1024 more.

## 3. Diagram

```
 64 blocks of 4 KB (the book's example)
 | S | ib | db | inode table (5 blocks) | data region (56 blocks) |
 0KB  4KB  8KB  12KB                32KB                      256KB

 inode (256 B)                      directory data block
 +--------------------+             +-----------------------------+
 | type, size, nlink  |             | ino  name                   |
 | 12 direct pointers |-> data      |  2   .                      |
 | 1 indirect pointer |-> [ptr...]  |  2   ..                     |
 | 1 double indirect  |-> [[ptr]..] | 44   foo                    |
 +--------------------+             +-----------------------------+

 inode address = inode_table_start + inumber * 256
 inode 32 -> 12 KB + 32 * 256 B = 12 KB + 8 KB = 20 KB
```

## 4. Worked numbers (from the chapter)

- Inode size 256 bytes, block 4 KB -> **16 inodes per block**. Five inode-table blocks -> **80 inodes**.
- Inode 32 lives at byte 12 KB + 32*256 = **20 KB**; the OS reads the 512-byte sector (or the 4 KB block) that holds it.
- Max file size with 12 direct pointers and 1 indirect block of 1024 pointers (4-byte pointers, 4 KB block): (12 + 1024) * 4 KB = **4144 KB**.
- Add a double indirect block: 1024 * 1024 more blocks = about **4 GB** more (the chapter says that a double indirect block adds the ability for files to grow by 1 million 4 KB blocks).
- Reading `/foo/bar`: read root inode, root data, foo inode, foo data, bar inode = **5 reads**. The count grows with the path length. Then each block read costs: read inode, read data block, write inode (last-access time).
- **Creating** `/foo/bar` = **10 I/Os**, in the order of OSTEP Figure 40.4: 4 reads to walk to `/foo` (root inode, root data, foo inode, foo data), read inode bitmap, write inode bitmap, read the new inode block, write the new inode, write the directory data, write the `/foo` inode. Why is there a **read** of a new inode? An inode is smaller than a 4 KB block, so the file system reads the block, changes one inode in it, and writes the block back (OSTEP footnote 2). The text of the chapter lists the same 10 with the directory inode read and written instead; the total is the same.
- **Each allocating write** = **5 I/Os**: read data bitmap, write data bitmap, read inode, write inode, write the data.

That is why file systems cache a lot (the chapter's fixed-size cache example uses about 10% of memory) and **batch** writes (write buffering: many updates become one write).

## 5. The OSTEP C idea

```c
// how the OS finds an inode on disk (chapter 40.3)
blk    = (inumber * sizeof(inode_t)) / blockSize;   // which inode-table block
sector = ((blk * blockSize) + inodeStartAddr) / sectorSize;
```

## 6. Runnable demo

**Brute force:** keep a Python dict `path -> bytes`. It works, but it hides everything the interview may ask: inodes, bitmaps, path walk, I/O count.
**Thought process:** model the structures with the same I/O rules as the chapter. Count every read and write that touches the "disk".
**Better approach:** `VSFS` with `lookup`, `create`, `write_block`, `read_file`. Each method adds to `io`. Then assert the chapter's counts (5, 10, 5).

Complexity: lookup is O(depth * entries per directory). Allocation is O(number of blocks) with a bitmap scan. Space is O(blocks). This is single-threaded. For a thread-safe version, one lock around each public method is the first step (it guards the bitmaps, inodes and `io`); see [D02-in-memory-file-system](../../example-questions/D02-in-memory-file-system.md).

```python
BLOCK = 4096
INODE_SIZE = 256
INODE_TABLE_START = 12 * 1024      # superblock, 2 bitmaps, then inode table
N_INODES = 80
N_DATA = 56
PTRS_PER_BLOCK = BLOCK // 4
N_DIRECT = 12
ROOT = 2                           # well-known root inode number


def inode_addr(inumber):
    return INODE_TABLE_START + inumber * INODE_SIZE


def max_file_size_kb():
    return (N_DIRECT + PTRS_PER_BLOCK) * BLOCK // 1024


class VSFS:
    def __init__(self):
        self.io = 0                      # counts block reads and writes
        self.ibitmap = [0] * N_INODES
        self.dbitmap = [0] * N_DATA
        self.inodes = {}                 # inumber -> dict(type, blocks, size)
        self.data = {}                   # block number -> dir dict or bytes
        # make the root directory (not counted as I/O: this is mkfs)
        self.ibitmap[ROOT] = 1
        self.inodes[ROOT] = {"type": "dir", "blocks": [0], "size": BLOCK}
        self.dbitmap[0] = 1
        self.data[0] = {".": ROOT, "..": ROOT}

    # --- counted disk operations ---
    def _r(self):
        self.io += 1

    def _w(self):
        self.io += 1

    def lookup(self, path):
        """Walk the path. Returns inumber. Reads inode + dir data per level."""
        ino = ROOT
        for name in [p for p in path.split("/") if p]:
            self._r()                            # read inode of the directory
            inode = self.inodes[ino]
            assert inode["type"] == "dir"
            self._r()                            # read directory data
            entries = self.data[inode["blocks"][0]]
            if name not in entries:
                raise FileNotFoundError(path)
            ino = entries[name]
        self._r()                                # read inode of the final file
        return ino

    def _alloc(self, bitmap):
        for i, used in enumerate(bitmap):
            if not used:
                bitmap[i] = 1
                return i
        raise OSError("no space")

    def create(self, path, kind="file"):
        parent_path, _, name = path.rstrip("/").rpartition("/")
        before = self.io
        pino = ROOT
        # walk to the parent directory: read inode + data of every directory on
        # the way, and of the parent itself (root, then each component)
        self._r()
        self._r()
        for comp in [p for p in parent_path.split("/") if p]:
            pino = self.data[self.inodes[pino]["blocks"][0]][comp]
            self._r()
            self._r()
        # find a free inode: read bitmap, write bitmap
        self._r()
        ino = self._alloc(self.ibitmap)
        self._w()
        # read-modify-write of the new inode: an inode is smaller than a block,
        # so the block that will hold it must be read first (OSTEP footnote 2)
        self._r()
        self.inodes[ino] = {"type": kind, "blocks": [], "size": 0}
        self._w()
        # add the name to the parent directory data block
        pinode = self.inodes[pino]
        self.data[pinode["blocks"][0]][name] = ino
        self._w()
        # update the parent inode (times, size): it was read in the walk, so only write
        self._w()
        return ino, self.io - before

    def write_block(self, ino, payload):
        """Append one block to a file: the 5-I/O allocating write."""
        before = self.io
        self._r()                                # read data bitmap
        b = self._alloc(self.dbitmap)
        self._w()                                # write data bitmap
        self._r()                                # read inode
        self.inodes[ino]["blocks"].append(b)
        self.inodes[ino]["size"] += len(payload)
        self._w()                                # write inode
        self.data[b] = payload
        self._w()                                # write the data block
        return self.io - before

    def read_file(self, path):
        """open (path walk) + read every block."""
        self.io = 0
        ino = self.lookup(path)
        open_cost = self.io
        out = b""
        for b in self.inodes[ino]["blocks"]:
            self._r()                            # read inode
            self._r()                            # read data block
            self._w()                            # write inode (last-access time)
            out += self.data[b]
        return out, open_cost


if __name__ == "__main__":
    # --- the chapter's numbers ---
    assert BLOCK // INODE_SIZE == 16
    assert 5 * (BLOCK // INODE_SIZE) == N_INODES == 80
    assert inode_addr(32) == 20 * 1024
    assert max_file_size_kb() == 4144
    # double indirect adds 1024*1024 blocks of 4 KB = 4 GB
    assert PTRS_PER_BLOCK * PTRS_PER_BLOCK * BLOCK // (1024 ** 3) == 4

    fs = VSFS()
    # make /foo (a directory) then /foo/bar (a file)
    _, c = fs.create("/foo", "dir")
    foo_ino = fs.lookup("/foo")
    fs.inodes[foo_ino]["blocks"] = [fs._alloc(fs.dbitmap)]
    fs.data[fs.inodes[foo_ino]["blocks"][0]] = {".": foo_ino, "..": ROOT}
    bar_ino, create_cost = fs.create("/foo/bar")
    print("create /foo/bar I/Os:", create_cost)
    # model: parent walk = 2 reads per directory level incl. root, then 6 fixed I/Os
    assert create_cost == 2 * 2 + 6
    # a file directly in the root has one level fewer
    _, top_cost = fs.create("/top")
    assert top_cost == 2 * 1 + 6
    # OSTEP Figure 40.4: 10 I/Os to walk the path and create the file
    assert create_cost == 10

    costs = [fs.write_block(bar_ino, bytes([65 + i]) * BLOCK) for i in range(3)]
    print("3 allocating writes cost:", costs)
    assert costs == [5, 5, 5]

    data, open_cost = fs.read_file("/foo/bar")
    print("open /foo/bar reads:", open_cost, " total I/Os incl. 3 block reads:", fs.io)
    # open = root inode, root data, foo inode, foo data, bar inode
    assert open_cost == 5
    assert len(data) == 3 * BLOCK and data[:1] == b"A" and data[-1:] == b"C"
    # each block read = read inode + read block + write inode
    assert fs.io == 5 + 3 * 3

    # missing path raises
    try:
        fs.lookup("/foo/nope")
        raise SystemExit("should have raised")
    except FileNotFoundError:
        pass
    print("all asserts passed")
```

**Test run**

```text
create /foo/bar I/Os: 10
3 allocating writes cost: [5, 5, 5]
open /foo/bar reads: 5  total I/Os incl. 3 block reads: 14
all asserts passed
```

### 6b. Free space, caching and a thread-safe note

- **Free space.** vsfs uses two bitmaps. Older file systems used a **free list** (each free block holds a pointer to the next). XFS uses a **B-tree** of free chunks. ext2 and ext3 try to find a run of free blocks (say 8) for a new file, so part of it is contiguous (OSTEP 40.5).
- **Triple indirect.** One more level: 1024 * 1024 * 1024 blocks of 4 KB, which is about 4 TB (my own multiplication).
- **Caching and delayed writes.** Most file systems keep dirty blocks in memory for **five to thirty seconds** (OSTEP 40.7). This batches writes and skips writes for a file that is created and deleted fast. The cost: a crash can lose the last seconds of writes. Applications that cannot accept that call `fsync` (lesson [03](03-files-and-directories-syscalls.md)). This is the durability versus performance trade-off.
- **Thread-safe version (the idea for D02).** One global lock around every public call is correct and simple. A finer design uses one lock per inode, and takes the parent directory lock before the child lock, always in the same order, so two threads cannot deadlock. Rename across two directories must lock both in a fixed order, for example by inode number. The GIL does not make "check the name, then insert it" atomic, so the check and the insert must sit under the same lock. Ask the interviewer how much concurrency they want before you build the fine-grained one.

## 7. Common mistakes

- Saying a directory is special on disk. It is a normal file whose data is name -> inode pairs.
- Forgetting that the file name is **not** in the inode. It is in the directory.
- Saying `open` reads data. It reads the path's inodes and directories. The data comes with `read`.
- Forgetting the extra write for the last-access time on every read.
- Mixing up "inode number" (identity) with "inode address" (location computed from the number).
- Using a block size and pointer size and forgetting to multiply: file size = pointers * block size.
- Saying hard links copy the data. They add another name for the same inode.

## 8. How it shows up in the interview

Linked questions: [D02-in-memory-file-system](../../example-questions/D02-in-memory-file-system.md) (the path walk and directory model), [A12-file-read-write-at-offset](../../example-questions/A12-file-read-write-at-offset.md) (offset to block math). A common OA-style line: "how many disk reads to open `/a/b/c`?"

**MCQs**

1. 4 KB blocks, 256-byte inodes, inode table starts at 12 KB. Where is inode 64? a) 12 KB + 4 KB b) 12 KB + 16 KB c) 12 KB + 64 KB d) 16 KB. **Answer: b.** 64*256 = 16 KB.
2. 12 direct pointers, 4 KB blocks, one indirect (1024 pointers). Max file size? a) 48 KB b) 4144 KB c) 4 MB d) 4 GB. **Answer: b.**
3. Cold cache, how many reads to `open("/a/b/c")` (3 levels)? a) 3 b) 6 c) 7 d) 9. **Answer: c.** Root inode + root data, then inode + data for a and b, then the inode of c: 2 + 2 + 2 + 1 = 7.
4. Where is a file's name stored? a) inode b) superblock c) directory data d) bitmap. **Answer: c.**
5. What is the main reason to add a page cache? a) bigger files b) fewer disk I/Os for path walks and allocations c) security d) smaller inodes. **Answer: b.**

**Likely follow-ups, with spoken answers**

- **Extent-based versus pointer-based files?** "Pointers (direct, indirect) are flexible and any block can be anywhere, but a big file needs many pointers. An extent is a start block plus a length, so it needs little space when the file is contiguous. Extents are less flexible if the file is fragmented."
- **Why is the root inode number well known?** "The path walk must start somewhere. The file system knows the root inode number in advance (OSTEP uses 2), so it can read the root inode and then follow names."
- **What is a link count used for?** "It counts the directory entries that point to an inode. `unlink` lowers it. When it reaches 0 and no process has the file open, the inode and its blocks are freed."
- **What else can track free space besides bitmaps?** "A free list, where each free block points to the next, or a B-tree of free ranges like XFS."
- **Why does creating a file cost more than reading one?** "A create walks the path, then updates the inode bitmap, the new inode, the directory data and the directory inode. That is 10 I/Os for `/foo/bar`. A read of the same file needs 5 reads to open it."

## 9. Say it like this

> "A file system has a superblock, two bitmaps, an inode table and a data region. The inode holds size and block pointers, not the name. The name lives in a directory, which is a file of name to inode number pairs. To open `/foo/bar` I read the root inode and data, then foo's inode and data, then bar's inode. That is five reads before I touch any file data. An allocating write costs five I/Os: the data bitmap twice, the inode twice, and the data. That is why caching and batching matter."
