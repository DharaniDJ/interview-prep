# 06. Crash consistency: fsck and journaling

**OSTEP chapter:** 42 (Crash Consistency: FSCK and Journaling). Source: [file-journaling.pdf](https://pages.cs.wisc.edu/~remzi/OSTEP/file-journaling.pdf). Simulator: `file-journaling/fsck.py` in [ostep-homework](https://github.com/remzi-arpacidusseau/ostep-homework). Its options (read from the file): `-s` seed, `-S` corruption seed, `-i` number of inodes (default 16), `-d` number of data blocks (default 16), `-n` requests, `-p` print final, `-w` which corruption, `-c` compute answers. It simulates a file system plus corruptions that you must find. It is **not** a journal simulator. Previous: [05-ffs-locality](05-ffs-locality.md). Next: [07-log-structured-fs-and-ssds](07-log-structured-fs-and-ssds.md).

## 1. The idea in plain words

One file operation changes **several** disk blocks (inode, bitmap, data). The disk writes one block at a time. Power can fail in between. Then the blocks disagree. This is the **crash-consistency problem**.

Example: append one block to a file. Three writes:

- **I[v2]**: the new inode (points to the new block).
- **B[v2]**: the new data bitmap (marks the block used).
- **Db**: the new data block.

Two fixes in the chapter:

1. **fsck** (file system checker): let the crash happen, then scan the whole disk at the next boot and repair. It is slow and cannot fix everything.
2. **Journaling** (write-ahead logging): first write a note of what you will do into a log. Only then do the real writes. After a crash, read the log and **redo** what was committed.

## 2. Real-life analogy

Moving house with a checklist. fsck: after a surprise, you walk through every room and check each box against the list. Journaling: before you move anything, you write "move sofa, move bed, move lamp" on a card and sign it. If the truck breaks halfway, you read the signed card and finish. An unsigned card is ignored.

## 3. Diagram

```
 Crash outcomes: which of the 3 writes reached disk?
   I B D
   - - -   old state, fine
   - - D   data written, nobody points to it  -> fine (update lost)
   I - -   inode points to garbage, bitmap says free  -> INCONSISTENT + garbage
   - B -   bitmap says used, no owner -> space leak
   I B -   metadata consistent, but block holds GARBAGE
   I - D   inode vs bitmap disagree -> INCONSISTENT
   - B D   bitmap vs inode disagree -> space leak
   I B D   new state, fine

 Data journaling                      Ordered (metadata) journaling
  1 journal write: TxB I B Db           1 write Db to its home place
  2 journal commit: TxE                 2 journal write: TxB I B
  3 checkpoint: I B Db to home          3 journal commit: TxE
  (5 + 3 = 8 writes)                    4 checkpoint: I B to home
                                        (1 + 4 + 2 = 7 writes)
 Log:  | TxB | I[v2] | B[v2] | Db | TxE |   <- TxE must be written LAST, alone
```

## 4. Worked numbers

- Three writes -> 2^3 = **8** crash cases. Only the two ends (nothing, all) leave a good, fully new or fully old file system; the case "only Db" is also safe (the update is lost). The rest need repair or leave garbage.
- **fsck time** grows with the disk size. My own estimate (assumption: it must read 1 TB at 100 MB/s): 1,000,000 MB / 100 MB/s = 10,000 s, about 2.8 hours, and in practice more with seeks. The chapter says journaling reduces recovery time from O(size of the disk volume) to O(size of the log).
- **Data journaling** writes every data block twice (journal, then home place). For the 3-block example: 5 journal writes + 3 checkpoint writes = 8 block writes.
- **Ordered (metadata) journaling**: the data block is written **once**, before the metadata commit. Writes: 1 + 4 (TxB, I, B, TxE) + 2 (I, B checkpoint) = 7. Linux ext3 offers data, ordered and unordered modes (the chapter says so); ordered is the common one.
- The journal is a **circular log**. After a checkpoint, the transaction is freed in a journal superblock so the space can be reused.
- A **revoke record** stops replay of a deleted block that was reused (chapter, tricky case).
- Other approaches in the chapter: **Soft Updates** (careful write order), **copy-on-write** (never overwrite in place; see lesson [07](07-log-structured-fs-and-ssds.md)), **backpointer-based consistency**, **optimistic crash consistency**.
- **Write barriers** (the chapter, section on disk write caches): some disks lie about completion because of their write cache, so a barrier tells the disk to finish earlier writes first.

## 5. Runnable demo

**Brute force:** write I, B, Db in any order and hope. The table above shows what can go wrong.
**Thought process:** write the intent first, commit it with one small atomic write, and only then touch the home locations. Recovery replays committed transactions only.
**Better approach:** the simulator below crashes after every possible number of completed writes, runs recovery, and asserts the invariant: the inode points to the new block **only if** the block holds the new data, and inode and bitmap agree. It also shows two broken protocols.

Complexity: recovery is O(log size). Each enumeration is O(ops^2) here, tiny.

```python
OLD = {"I": "I1", "B": "B1", "D": "old"}
NEW = {"I": "I2", "B": "B2", "D": "new"}


def ops_for(mode):
    # each op = (where, key); journal ops are in the log, home ops go to the disk
    if mode == "data":
        return ([("J", "TxB"), ("J", "I"), ("J", "B"), ("J", "D")] +   # journal write
                [("J", "TxE")] +                                       # commit, alone
                [("H", "I"), ("H", "B"), ("H", "D")])                  # checkpoint
    if mode == "ordered":
        return ([("H", "D")] +                                         # data first
                [("J", "TxB"), ("J", "I"), ("J", "B")] +
                [("J", "TxE")] +
                [("H", "I"), ("H", "B")])
    if mode == "bad-ordered":
        # data written AFTER the commit: wrong order
        return ([("J", "TxB"), ("J", "I"), ("J", "B")] + [("J", "TxE")] +
                [("H", "D"), ("H", "I"), ("H", "B")])
    raise ValueError(mode)


def run(ops, applied_idx):
    """Apply the ops at the given indexes (in order), then recover."""
    home = dict(OLD)
    log = {}
    for i in applied_idx:
        where, key = ops[i]
        if where == "J":
            log[key] = NEW.get(key, key)
        else:
            home[key] = NEW[key]
    return recover(home, log)


def recover(home, log):
    # redo: replay only if TxB and TxE are both present (committed)
    if "TxB" in log and "TxE" in log:
        # recovery trusts the commit and copies every logged block to its home
        for k in ("I", "B", "D"):
            if k in log:
                home[k] = log[k]
    return home


def ok(home):
    inode_new = home["I"] == "I2"
    bitmap_new = home["B"] == "B2"
    data_new = home["D"] == "new"
    # inode and bitmap agree, and the inode never points to garbage
    return inode_new == bitmap_new and (not inode_new or data_new)


def crash_everywhere(mode):
    ops = ops_for(mode)
    bad = []
    for k in range(len(ops) + 1):
        state = run(ops, range(k))
        if not ok(state):
            bad.append(k)
    return len(ops), bad


def unordered_commit_bad_cases():
    # all 5 journal writes issued at once; disk may finish any subset
    keys = ["TxB", "I", "B", "D", "TxE"]
    bad = []
    for mask in range(32):
        done = [keys[i] for i in range(5) if mask >> i & 1]
        home = dict(OLD)
        log = {k: NEW.get(k, k) for k in done}
        # a log that has TxB and TxE but is missing Db: replay writes the OLD/garbage block
        if "TxB" in log and "TxE" in log:
            # a block missing from the log leaves the old (garbage) home block
            for k in ("I", "B", "D"):
                if k in log:
                    home[k] = log[k]
        if not ok(home):
            bad.append(done)
    return bad


if __name__ == "__main__":
    # 8 crash cases for 3 writes
    assert 2 ** 3 == 8

    n_data, bad_data = crash_everywhere("data")
    n_ord, bad_ord = crash_everywhere("ordered")
    n_badord, bad_badord = crash_everywhere("bad-ordered")
    print("data journaling:    writes", n_data, " bad crash points", bad_data)
    print("ordered journaling: writes", n_ord, " bad crash points", bad_ord)
    print("wrong order:        writes", n_badord, " bad crash points", bad_badord)
    # write counts from the chapter's example
    assert n_data == 8
    assert n_ord == 7
    # both correct protocols survive a crash at every point
    assert bad_data == [] and bad_ord == []
    # writing data after commit is broken
    assert bad_badord != []

    # issuing all journal writes together lets TxE land before Db
    bad = unordered_commit_bad_cases()
    print("unordered journal writes: bad subsets:", len(bad), "of 32")
    assert any("TxE" in s and "D" not in s and "TxB" in s for s in bad)
    # the two-step commit only lets TxE land after all four others, so the
    # only subset with TxE that can happen is the full one, and it is fine
    assert ["TxB", "I", "B", "D", "TxE"] not in bad
    print("all asserts passed")
```

**Test run**

```text
data journaling:    writes 8  bad crash points []
ordered journaling: writes 7  bad crash points []
wrong order:        writes 7  bad crash points [4]
unordered journal writes: bad subsets: 5 of 32
all asserts passed
```

### 5b. What fsck checks (OSTEP 42.1)

fsck runs **before** the file system is mounted. It assumes nobody else is using the disk.

| Check | What it does | How it repairs |
|---|---|---|
| Superblock | sanity checks, for example the file system size is larger than the blocks allocated | use an alternate copy of the superblock |
| Free blocks | scan inodes and indirect blocks to learn which blocks are in use | rebuild the bitmaps and **trust the inodes** |
| Inode state | each allocated inode has a valid type (file, directory, symbolic link) | clear a suspect inode and update the inode bitmap |
| Inode links | walk the tree from the root and count the links to each inode | fix the count in the inode. An allocated inode with no directory pointing to it goes to `lost+found` |
| Duplicates | two inodes point to the same block | clear the bad inode, or copy the block so each has its own |
| Bad blocks | a pointer outside the valid range | clear the pointer |
| Directory checks | `.` and `..` are the first entries, every entry names an allocated inode, no directory is linked twice | fix or remove the entry |

fsck never understands user file contents. It only makes the **metadata** consistent. The chapter's main complaint is speed: it must scan the whole volume, so recovery is O(size of the disk).

**Assumption in section 5:** the crash simulator cuts the write sequence at a prefix, and the journal protocol uses a barrier (wait until the earlier writes are on disk before issuing the next). So "both correct protocols survive a crash at every point" holds only if the disk really honours that order. The `unordered_commit_bad_cases` check shows what goes wrong when it does not. OSTEP also warns that some disks ignore write barriers to look faster.

### 5c. Practice exercise P3-03: write a file system checker

This is an exercise, not a question file. [GUESS] The review RV-3 says it is close to OSTEP Appendix G.6 and to the file-system question in the Python handoff file; I did not open either for this fix. The nearest question file is [D02-in-memory-file-system](../../example-questions/D02-in-memory-file-system.md).

**Prompt.** "You get a toy file system: a superblock, two bitmaps, an inode table and directory data. A crash left it inconsistent. Write `fsck` so that the metadata is consistent after it runs, and a second run finds nothing."

**Brute force.** Check each rule alone and patch what you see. Problem: fixes interact. If you rebuild the bitmaps first and clear a bad pointer later, the bitmap is wrong again.

**Thought process.** Fix the inodes first (they are the truth), then the directories, then the counts that are derived from the directories, then the bitmaps, which are derived from the inodes. Use the order of the OSTEP list. Prove it with a second read-only checker and a random test: build a random tree, corrupt it in random ways, run `fsck`, expect no problems, run it again, expect no fixes.

**Better approach.** One pass per rule, in the order: superblock, inode types, bad pointers, duplicates, directory entries and reachability, orphans to `lost+found`, `.` and `..`, link counts, bitmaps.

Complexity: O(inodes + entries + blocks) time, O(blocks) extra space. Single-threaded: fsck runs offline.

Say it like this: "I trust the inodes. I fix them first, then the directory tree, then the link counts and bitmaps that come from them. I run it twice in tests: the second run must change nothing."

```python
import random

FILE, DIR = "file", "dir"
ROOT, LOSTFOUND = 0, 1


class ToyFS:
    """A tiny vsfs: superblock, two bitmaps, inodes, directory data."""

    def __init__(self, nblocks=40, ninodes=20):
        self.sb = {"nblocks": nblocks, "ninodes": ninodes}
        # the backup copy of the superblock that fsck can fall back to
        self.sb_copy = dict(self.sb)
        self.ibitmap = [0] * ninodes
        self.dbitmap = [0] * nblocks
        self.inodes = {}      # ino -> {"type", "links", "blocks"}
        self.dirs = {}        # dir ino -> {name: ino}, the directory's data
        self._make(DIR, ROOT)
        self._make(DIR, LOSTFOUND)
        self.dirs[ROOT] = {".": ROOT, "..": ROOT, "lost+found": LOSTFOUND}
        self.dirs[LOSTFOUND] = {".": LOSTFOUND, "..": ROOT}
        self.recount()

    def _make(self, kind, ino=None, nblocks=1):
        if ino is None:
            ino = self.ibitmap.index(0)
        self.ibitmap[ino] = 1
        blocks = []
        for _ in range(nblocks):
            b = self.dbitmap.index(0)
            self.dbitmap[b] = 1
            blocks.append(b)
        self.inodes[ino] = {"type": kind, "links": 0, "blocks": blocks}
        return ino

    def recount(self):
        counts = count_links(self)
        for ino, node in self.inodes.items():
            node["links"] = counts.get(ino, 0)

    def mkdir(self, parent, name):
        ino = self._make(DIR)
        self.dirs[ino] = {".": ino, "..": parent}
        self.dirs[parent][name] = ino
        self.recount()
        return ino

    def create(self, parent, name, nblocks):
        ino = self._make(FILE, None, nblocks)
        self.dirs[parent][name] = ino
        self.recount()
        return ino


def count_links(fs):
    """Number of directory entries (including . and ..) that name each inode."""
    counts = {}
    for ents in fs.dirs.values():
        for target in ents.values():
            counts[target] = counts.get(target, 0) + 1
    return counts


def walk(fs, fixes=None):
    """Walk from the root. Returns (reachable set, parent map).
    With `fixes` given, it also removes bad entries and a directory linked twice."""
    reach, parent, stack = {ROOT}, {ROOT: ROOT}, [ROOT]
    while stack:
        d = stack.pop()
        ents = fs.dirs.get(d, {})
        for name, t in list(ents.items()):
            if name in (".", ".."):
                continue
            if t not in fs.inodes:
                if fixes is not None:
                    del ents[name]
                    fixes.append("removed entry %r in dir %d: inode %d is not allocated" % (name, d, t))
                continue
            if fs.inodes[t]["type"] == DIR:
                if t in reach:
                    if fixes is not None:
                        del ents[name]
                        fixes.append("removed second link %r to dir %d" % (name, t))
                    continue
                reach.add(t)
                parent[t] = d
                stack.append(t)
            else:
                reach.add(t)
    return reach, parent


def fsck(fs):
    """Repair the metadata in the order of OSTEP ch. 42. Returns the list of fixes."""
    fixes = []
    # 1. superblock sanity: fall back to the copy
    if fs.sb != fs.sb_copy or fs.sb["nblocks"] != len(fs.dbitmap):
        fs.sb = dict(fs.sb_copy)
        fixes.append("superblock restored from the copy")
    # 2. inode state: clear an inode with a bad type
    for ino in sorted(fs.inodes):
        if fs.inodes[ino]["type"] not in (FILE, DIR):
            del fs.inodes[ino]
            fs.dirs.pop(ino, None)
            fixes.append("cleared inode %d: bad type" % ino)
    for ino, node in fs.inodes.items():
        if node["type"] == DIR:
            fs.dirs.setdefault(ino, {})
    # 3. bad blocks: a pointer outside the disk is cleared
    for ino in sorted(fs.inodes):
        node = fs.inodes[ino]
        good = [b for b in node["blocks"] if 0 <= b < fs.sb["nblocks"]]
        if good != node["blocks"]:
            node["blocks"] = good
            fixes.append("cleared bad pointer in inode %d" % ino)
    # 4. duplicates: the lower inode number keeps the block
    owner = {}
    for ino in sorted(fs.inodes):
        keep = []
        for b in fs.inodes[ino]["blocks"]:
            if b in owner and owner[b] != ino:
                fixes.append("inode %d lost duplicate block %d" % (ino, b))
            else:
                owner[b] = ino
                keep.append(b)
        fs.inodes[ino]["blocks"] = keep
    # 5. directory checks and reachability
    reach, parent = walk(fs, fixes)
    # an unreachable inode that no unreachable directory names goes to lost+found
    unreachable = set(fs.inodes) - reach
    named = set()
    for d in unreachable:
        if fs.inodes[d]["type"] == DIR:
            named.update(t for n, t in fs.dirs[d].items() if n not in (".", ".."))
    for ino in sorted(unreachable - named):
        fs.dirs[LOSTFOUND]["#%d" % ino] = ino
        fixes.append("moved orphan inode %d to lost+found" % ino)
    reach, parent = walk(fs, fixes)
    for d in sorted(reach):
        if fs.inodes[d]["type"] != DIR:
            continue
        rest = {n: t for n, t in fs.dirs[d].items() if n not in (".", "..")}
        fixed = {".": d, "..": parent[d]}
        fixed.update(rest)
        if list(fs.dirs[d].items()) != list(fixed.items()):
            fs.dirs[d] = fixed
            fixes.append("fixed . and .. in dir %d" % d)
    # 6. link counts: rebuilt from the directory tree
    counts = count_links(fs)
    for ino in sorted(fs.inodes):
        if fs.inodes[ino]["links"] != counts.get(ino, 0):
            fs.inodes[ino]["links"] = counts.get(ino, 0)
            fixes.append("fixed link count of inode %d" % ino)
    # 7. bitmaps: trust the inodes, as OSTEP says
    used = {b for n in fs.inodes.values() for b in n["blocks"]}
    want_d = [1 if i in used else 0 for i in range(len(fs.dbitmap))]
    if want_d != fs.dbitmap:
        fs.dbitmap = want_d
        fixes.append("rebuilt the data bitmap")
    want_i = [1 if i in fs.inodes else 0 for i in range(len(fs.ibitmap))]
    if want_i != fs.ibitmap:
        fs.ibitmap = want_i
        fixes.append("rebuilt the inode bitmap")
    return fixes


def problems(fs):
    """Read-only checker used by the tests (it never changes the file system)."""
    out = []
    if fs.sb != fs.sb_copy:
        out.append("superblock")
    for ino, node in fs.inodes.items():
        if node["type"] not in (FILE, DIR):
            out.append("type %d" % ino)
        if any(not 0 <= b < len(fs.dbitmap) for b in node["blocks"]):
            out.append("bad pointer %d" % ino)
    blocks = [b for n in fs.inodes.values() for b in n["blocks"]]
    if len(blocks) != len(set(blocks)):
        out.append("duplicate blocks")
    if fs.dbitmap != [1 if i in set(blocks) else 0 for i in range(len(fs.dbitmap))]:
        out.append("data bitmap")
    if fs.ibitmap != [1 if i in fs.inodes else 0 for i in range(len(fs.ibitmap))]:
        out.append("inode bitmap")
    named = {ROOT: 0}
    stack, seen = [ROOT], {ROOT}
    while stack:
        d = stack.pop()
        ents = fs.dirs.get(d)
        if ents is None or list(ents)[:2] != [".", ".."] or ents["."] != d:
            out.append("dir %d . or .." % d)
            continue
        for n, t in ents.items():
            if t not in fs.inodes:
                out.append("dangling entry in %d" % d)
                continue
            if n in (".", ".."):
                continue
            named[t] = named.get(t, 0) + 1
            if fs.inodes[t]["type"] == DIR:
                if t in seen:
                    out.append("dir %d linked twice" % t)
                    continue
                seen.add(t)
                if fs.dirs[t].get("..") != d:
                    out.append("dir %d has wrong .." % t)
                stack.append(t)
    for ino in fs.inodes:
        if ino not in named and ino != ROOT:
            out.append("unreachable %d" % ino)
    counts = count_links(fs)
    for ino, node in fs.inodes.items():
        if node["links"] != counts.get(ino, 0):
            out.append("link count %d" % ino)
    return out


def build(rng):
    fs = ToyFS()
    dirs = [ROOT]
    for i in range(rng.randint(3, 8)):
        parent = rng.choice(dirs)
        if rng.random() < 0.4:
            dirs.append(fs.mkdir(parent, "d%d" % i))
        else:
            fs.create(parent, "f%d" % i, rng.randint(0, 3))
    return fs


def corrupt(fs, rng):
    """Apply one random corruption; returns its name."""
    inos = [i for i in fs.inodes if i not in (ROOT, LOSTFOUND)]
    kind = rng.choice(["dbit", "ibit", "links", "orphan", "badptr", "dup",
                       "dangling", "type", "super", "dot", "twice"])
    if kind == "dbit":
        i = rng.randrange(len(fs.dbitmap))
        fs.dbitmap[i] ^= 1
    elif kind == "ibit":
        i = rng.randrange(len(fs.ibitmap))
        fs.ibitmap[i] ^= 1
    elif kind == "links" and inos:
        fs.inodes[rng.choice(inos)]["links"] += rng.randint(1, 3)
    elif kind == "orphan" and inos:
        ino = rng.choice(inos)
        for ents in fs.dirs.values():
            for n in [n for n, t in ents.items() if t == ino and n not in (".", "..")]:
                del ents[n]
    elif kind == "badptr" and inos:
        fs.inodes[rng.choice(inos)]["blocks"].append(999)
    elif kind == "dup" and len(inos) >= 2:
        a, b = rng.sample(inos, 2)
        if fs.inodes[a]["blocks"]:
            fs.inodes[b]["blocks"].append(fs.inodes[a]["blocks"][0])
    elif kind == "dangling":
        free = [i for i in range(len(fs.ibitmap)) if i not in fs.inodes]
        fs.dirs[ROOT]["ghost"] = rng.choice(free)
    elif kind == "type" and inos:
        fs.inodes[rng.choice(inos)]["type"] = "???"
    elif kind == "super":
        fs.sb["nblocks"] = 5
    elif kind == "dot":
        d = rng.choice([i for i in fs.dirs if i in fs.inodes])
        fs.dirs[d][".."] = rng.randrange(20)
    elif kind == "twice":
        dd = [i for i in inos if fs.inodes[i]["type"] == DIR]
        if dd:
            fs.dirs[LOSTFOUND]["again"] = rng.choice(dd)
    return kind


if __name__ == "__main__":
    rng = random.Random(3)
    # a clean file system has nothing to fix
    fs = build(rng)
    assert problems(fs) == [] and fsck(fs) == []

    # one hand-made case of each kind from the OSTEP list
    fs = ToyFS()
    d = fs.mkdir(ROOT, "docs")
    f = fs.create(d, "a.txt", 2)
    g = fs.create(ROOT, "b.txt", 1)
    fs.inodes[f]["links"] = 5                    # wrong link count
    del fs.dirs[ROOT]["b.txt"]                   # orphan inode
    fs.inodes[f]["blocks"].append(500)           # pointer outside the disk
    fs.dbitmap[30] = 1                           # block marked used, nobody owns it
    fixes = fsck(fs)
    for line in fixes:
        print("fix:", line)
    assert any("orphan" in x for x in fixes)
    assert fs.dirs[LOSTFOUND]["#%d" % g] == g
    assert problems(fs) == [] and fsck(fs) == []

    # random check against the read-only checker: 400 trials, 1 to 3 corruptions each
    kinds = set()
    for trial in range(400):
        fs = build(rng)
        for _ in range(rng.randint(1, 3)):
            kinds.add(corrupt(fs, rng))
        fsck(fs)
        assert problems(fs) == [], (trial, problems(fs))
        # fsck is idempotent: a second run finds nothing
        assert fsck(fs) == []
    print("corruption kinds seen:", sorted(kinds))
    assert len(kinds) == 11
    print("all asserts passed")
```

**Test run**

```text
fix: cleared bad pointer in inode 3
fix: moved orphan inode 4 to lost+found
fix: fixed link count of inode 3
fix: rebuilt the data bitmap
corruption kinds seen: ['badptr', 'dangling', 'dbit', 'dot', 'dup', 'ibit', 'links', 'orphan', 'super', 'twice', 'type']
all asserts passed
```

## 6. Common mistakes

- Thinking journaling stops all data loss. It keeps the file system **consistent**. The last few operations can still be lost.
- Writing the commit block together with the other journal blocks. The disk may reorder them. Write TxE **after** the rest finished, and keep it one 512-byte atomic sector.
- In ordered journaling, writing the data **after** the metadata commit. A crash then leaves an inode that points to garbage (the "wrong order" case above).
- Saying fsck is bad because it is wrong. It is slow (O(disk size)) and fixes only structure, not user data.
- Forgetting the disk's own write cache. Barriers or flushes are needed (`fsync` does this work; see [03](03-files-and-directories-syscalls.md)).
- Mixing "redo logging" (replay committed writes forward) with "undo logging" (roll back). ext3-style journaling is redo.

## 7. How it shows up in the interview

The Rubrik interview document (opened, `/Users/nvchinta/Downloads/Rubrik_Interview Preparation Document - SWE (1) (1).pdf`) says Rubrik's mission is to secure the world's data and that it helps customers uphold data integrity. So backup, snapshot and recovery ideas fit the system and culture rounds. [GUESS] That a persistence question is asked in your loop is my reading; the document does not list one. For code, the atomic `rename` pattern from [03](03-files-and-directories-syscalls.md) is the small version of "write new, commit, switch". See also [A17-snapshot-map](../../example-questions/A17-snapshot-map.md) and [D02-in-memory-file-system](../../example-questions/D02-in-memory-file-system.md).

**MCQs**

1. Appending a block writes I, B and Db. Which crash leaves an inode that points to garbage? a) only Db b) only I c) all three d) none. **Answer: b.** The inode points to a block that was never written, and the bitmap says free. (Also "I and B only" gives garbage.)
2. In data journaling, how many block writes for one 1-block append (TxB, I, B, Db, TxE)? a) 5 b) 7 c) 8 d) 10. **Answer: c.** 5 journal + 3 checkpoint.
3. In ordered journaling, when is the data block written? a) after the commit b) before the metadata commit c) never d) in the journal. **Answer: b.**
4. Why is TxE written alone, after the other journal blocks? a) space b) disks can reorder writes, so TxE could land before the data c) speed d) checksums. **Answer: b.**
5. What does recovery do with an uncommitted transaction? a) replays it b) ignores it c) deletes the disk d) rolls forward half. **Answer: b.**

**Likely follow-ups, with spoken answers**

- **What is a journal checksum?** "Instead of writing the commit block alone after waiting, I put a checksum of the whole transaction in the begin and end blocks, and write everything at once. At recovery, if the checksum does not match, the crash hit during the write, so I throw that transaction away. It removes an extra wait, and ext4 does this."
- **Metadata journaling versus data journaling?** "Data journaling writes the data block twice, once to the journal and once to its home. Metadata (ordered) journaling writes the data once, before the metadata commit, and journals only the metadata. It is cheaper. Which one a given file system uses by default, I would check, I do not want to guess."
- **How does copy-on-write avoid the journal?** "It never overwrites in place. New versions go to unused places, and one last write flips the root pointer to the new tree. A crash leaves the old tree or the new tree, both consistent. ZFS and LFS work like this."
- **What is a revoke record?** "A block is deleted and reused for user data. A crash then replays the old directory write from the journal over the new data. A revoke record in the journal says, do not replay this block. Recovery reads revoke records first."
- **Why not just run fsck?** "It scans the whole disk, so recovery time grows with disk size, and it only fixes metadata, not user data. Journaling recovery reads only the log."
- **What other approaches exist?** "Soft Updates, which orders writes carefully. Backpointer-based consistency, which stores a back pointer in each block. Optimistic crash consistency, which issues writes without waiting and detects problems with checksums."

## 8. Say it like this

> "One file change touches several blocks, and a crash can stop between them. fsck repairs after the fact by scanning the whole disk, so it takes time proportional to the disk size. Journaling writes the plan first: transaction begin, the blocks, then a commit block, written last and alone. Only then do I update the real places. After a crash I replay committed transactions and ignore the rest. Ordered journaling writes the data first, then logs only the metadata, so data is written once, not twice."
