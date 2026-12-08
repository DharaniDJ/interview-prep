# 03. Files and directories: the system calls

**OSTEP chapter:** 39 (Interlude: Files and Directories). Source: [file-intro.pdf](https://pages.cs.wisc.edu/~remzi/OSTEP/file-intro.pdf). Code: `file-intro/pstack.c` in [ostep-code](https://github.com/remzi-arpacidusseau/ostep-code) (a persistent stack built on `mmap`, by Terence Kelly; I read its header comment). Previous: [02-hard-disks-and-raid](02-hard-disks-and-raid.md). Next: [04-file-system-implementation](04-file-system-implementation.md).

## 1. The idea in plain words

Two ideas: a **file** (a list of bytes with a low-level number, the inode number) and a **directory** (a list of name -> inode number pairs). Directories nest, so you get a tree starting at `/`.

A program talks to files through system calls. `open` returns a small integer, the **file descriptor** (fd). It is a private handle. `read` and `write` use the fd and move an **offset** that the OS keeps.

## 2. Real-life analogy

A library. The inode is the book's catalogue number. A directory is a catalogue card: name -> number. `open` checks out the book and gives you a ticket (fd). A bookmark inside the book is the offset. Two people with two tickets have two bookmarks. A **hard link** is a second card that points to the same catalogue number.

## 3. Diagram

```
 per-process               system-wide               on disk
 fd table                  open file table           inode table
 +----+                    +----------------+
 | 0  | -> stdin           | offset=1000    | ----->  inode 44  (size, nlink, blocks...)
 | 3  | ---------+-------> | flags, refcnt=2|
 | 4  | ---------+  (dup)  +----------------+
 | 5  | ----------------->  | offset=0       | ----->  inode 44   (separate open())
 +----+                     +----------------+

 dup(3) -> 4 : SAME open-file entry  -> shared offset
 open() again -> 5 : NEW entry       -> own offset
 fork(): child inherits fds, shares entries -> shared offset (OSTEP 39.6)
```

## 4. The OSTEP C idea

```c
// create/open a file: returns a file descriptor (a small integer)
int fd = open("foo", O_CREAT | O_WRONLY | O_TRUNC, S_IRUSR | S_IWUSR);
// write moves the kernel's offset forward by the bytes written
write(fd, buf, 5);
// force the data to disk (the OS usually buffers writes)
fsync(fd);
// move the offset yourself; does NOT touch the disk, only a kernel variable
lseek(fd, 200, SEEK_SET);
```

Atomic file update (chapter 39.8, `rename`):

```c
// write the new content to a temporary file
int fd = open("foo.txt.tmp", O_WRONLY | O_CREAT | O_TRUNC, S_IRUSR | S_IWUSR);
write(fd, buffer, size);
// make the new bytes durable before the swap
fsync(fd);
close(fd);
// rename is atomic: readers see the old file or the new file, never half
rename("foo.txt.tmp", "foo.txt");
```

Note from the chapter: for full safety you may need to `fsync` the **directory** too.

## 5. Worked numbers

- A process opens a file, reads 100 bytes, reads 50 bytes. The offset is now 150. `lseek(fd, 0, SEEK_CUR)` returns 150.
- Two `open()` calls on the same file: each has its own offset. After one reads 10 bytes, the other still reads from 0.
- `dup(fd)` or `fork()`: the offset is **shared**. Parent reads 10 bytes, child's next read starts at 10.
- Hard links: `link("a","b")` makes `st_nlink = 2`. `unlink("a")` makes it 1. The file data is freed only when the link count and the open count both reach 0 (chapter: "reference count"). That is why `unlink` has that name.
- Directory `mkdir` creates an inode with two entries, `.` and `..`.

Mapping to Python `os` (these are thin wrappers on the C calls; I checked the names on this Mac, Python 3.12):

| C call | Python | Note |
|---|---|---|
| `open` | `os.open(path, flags, mode)` | returns an int fd |
| `read` / `write` | `os.read(fd, n)` / `os.write(fd, b)` | use and move the shared offset |
| `lseek` | `os.lseek(fd, off, os.SEEK_SET)` | returns the new offset |
| `pread` / `pwrite` | `os.pread(fd, n, off)` / `os.pwrite(fd, b, off)` | explicit offset, offset not moved |
| `fsync` | `os.fsync(fd)` | on macOS see the warning below |
| `fdatasync` | `os.fdatasync(fd)` | **not on this Mac** (`hasattr` returned False), exists on Linux |
| `rename` | `os.rename` / `os.replace` | `replace` overwrites on every platform |
| `link` / `unlink` | `os.link` / `os.unlink` | |
| `stat` | `os.stat(path)` / `os.fstat(fd)` | `st_ino`, `st_nlink`, `st_size` |
| `mkdir` | `os.mkdir(path, mode)` | |
| `dup` | `os.dup(fd)` | shares the offset |

The Python docs for `os.fdatasync` (opened) say it does not force an update of metadata and that it is not available on macOS. `fsync` flushes the metadata too. [GUESS] The detail that `fdatasync` still flushes metadata needed to read the data back (like the size) is from my memory of the Linux man page, which I did not open.

**macOS warning (checked here):** `fcntl.F_FULLFSYNC` exists on this Mac. [GUESS] From memory: on macOS plain `fsync` may leave data in the drive's own cache, and `F_FULLFSYNC` asks the drive to flush. I did not open Apple's `fsync(2)` page and I did not test power loss. Only the existence of the constant was checked.

## 6. Runnable demo

**Brute force:** overwrite `config.txt` in place. A crash in the middle leaves a half-written file.
**Thought process:** never expose a half-written file. Write a new file next to it, make it durable, then swap the name in one atomic step.
**Better approach:** `atomic_write` = temp file in the **same directory** (rename is atomic only inside one file system), `write`, `fsync`, `rename`, then `fsync` the directory.

Complexity: O(size) time for the write. O(size) extra space for the temp file. The swap is O(1).

```python
import os
import tempfile


def atomic_write(path, data):
    d = os.path.dirname(os.path.abspath(path))
    # temp file in the same directory so rename stays inside one file system
    fd, tmp = tempfile.mkstemp(dir=d, prefix=".tmp-")
    try:
        os.write(fd, data)
        # make the new bytes durable before the swap
        os.fsync(fd)
    finally:
        os.close(fd)
    # atomic swap: readers see old or new, never half
    os.replace(tmp, path)
    # make the new directory entry durable too
    dfd = os.open(d, os.O_RDONLY)
    try:
        os.fsync(dfd)
    finally:
        os.close(dfd)


if __name__ == "__main__":
    with tempfile.TemporaryDirectory() as root:
        p = os.path.join(root, "foo")

        # --- open / write / read / lseek ---
        fd = os.open(p, os.O_CREAT | os.O_WRONLY | os.O_TRUNC, 0o600)
        assert os.write(fd, b"hello world") == 11
        os.fsync(fd)
        os.close(fd)

        fd = os.open(p, os.O_RDONLY)
        assert os.read(fd, 5) == b"hello"
        # offset moved by the read
        assert os.lseek(fd, 0, os.SEEK_CUR) == 5
        assert os.read(fd, 100) == b" world"
        # jump back; lseek only changes a kernel variable
        assert os.lseek(fd, 6, os.SEEK_SET) == 6
        assert os.read(fd, 5) == b"world"

        # --- pread does not move the offset ---
        os.lseek(fd, 0, os.SEEK_SET)
        assert os.pread(fd, 5, 6) == b"world"
        assert os.lseek(fd, 0, os.SEEK_CUR) == 0

        # --- two opens have two offsets; dup shares one ---
        fd2 = os.open(p, os.O_RDONLY)
        os.read(fd, 3)
        assert os.lseek(fd2, 0, os.SEEK_CUR) == 0
        fd3 = os.dup(fd)
        assert os.lseek(fd3, 0, os.SEEK_CUR) == 3
        os.read(fd3, 2)
        # reading through the dup moved the shared offset
        assert os.lseek(fd, 0, os.SEEK_CUR) == 5
        for x in (fd, fd2, fd3):
            os.close(x)

        # --- pwrite with a hole ---
        fd = os.open(p, os.O_WRONLY)
        os.pwrite(fd, b"X", 20)
        os.close(fd)
        assert os.stat(p).st_size == 21
        rfd = os.open(p, os.O_RDONLY)
        assert os.pread(rfd, 1, 15) == b"\x00"
        os.close(rfd)

        # --- link / unlink / stat ---
        q = os.path.join(root, "bar")
        os.link(p, q)
        st = os.stat(p)
        assert st.st_nlink == 2 and st.st_ino == os.stat(q).st_ino
        os.unlink(p)
        assert os.stat(q).st_nlink == 1
        assert not os.path.exists(p)

        # --- mkdir, rename ---
        sub = os.path.join(root, "dir")
        os.mkdir(sub, 0o700)
        assert os.path.isdir(sub)
        os.rename(q, os.path.join(sub, "moved"))
        assert os.listdir(sub) == ["moved"]

        # --- atomic update ---
        cfg = os.path.join(root, "config.txt")
        atomic_write(cfg, b"v1")
        atomic_write(cfg, b"v2-longer")
        assert open(cfg, "rb").read() == b"v2-longer"
        # no temp files left behind
        assert [n for n in os.listdir(root) if n.startswith(".tmp-")] == []

        # --- platform facts (printed, not asserted) ---
        import fcntl
        print("fdatasync:", hasattr(os, "fdatasync"),
              "F_FULLFSYNC:", hasattr(fcntl, "F_FULLFSYNC"))
    print("all asserts passed")
```

**Test run**

```text
fdatasync: False F_FULLFSYNC: True
all asserts passed
```

### 6b. Links, permissions and directories (OSTEP 39.12 to 39.17)

| Thing | What it is | Limits |
|---|---|---|
| Hard link | another name for the same inode (`link`) | not for directories (it could make a cycle), not across file systems (inode numbers are only unique inside one file system) |
| Symbolic link | a small file whose data is a path (`symlink`) | can **dangle** (target gone), works across file systems, its size is the length of the path |
| Permission bits | 9 bits: read, write, execute for owner, group, everyone (`chmod`) | coarse. Some file systems, like AFS, add per-directory ACLs (lesson [12-afs](12-afs.md)) |
| `umask` | bits removed from the mode you ask for in `open` and `mkdir` | set per process |
| `rmdir` | removes a directory, but only an **empty** one | so one command cannot delete a big tree by accident |
| `os.scandir` | reads a directory (C: `opendir`, `readdir`) | order is not sorted |
| mount | pastes a second file system onto a directory (the mount point) | the tool that makes the empty file system is `mkfs`, then `mount` joins it to the tree |

**Brute force:** to delete a tree, call `rmdir` and ignore the error. It fails on a non-empty directory.
**Thought process:** walk the tree bottom up. Delete files, then each empty directory. A symlink must be removed, never followed, or you delete something outside the tree.
**Better approach:** the small `remove_tree` below, with a check that a symlink to an outside folder is not followed.

Complexity: O(entries) time, O(depth) stack space.

```python
import os
import stat
import tempfile


def remove_tree(path):
    # bottom up: children first, then the empty directory
    with os.scandir(path) as it:
        entries = list(it)
    for e in entries:
        # a symlink to a directory is removed as a link, never followed
        if e.is_dir(follow_symlinks=False):
            remove_tree(e.path)
        else:
            os.unlink(e.path)
    os.rmdir(path)


if __name__ == "__main__":
    with tempfile.TemporaryDirectory() as root:
        # --- symlink versus hard link ---
        target = os.path.join(root, "target.txt")
        with open(target, "w") as f:
            f.write("hello")
        sym = os.path.join(root, "sym")
        hard = os.path.join(root, "hard")
        os.symlink(target, sym)
        os.link(target, hard)
        assert os.readlink(sym) == target
        # a symlink is a small file that holds the path
        assert os.lstat(sym).st_size == len(target.encode())
        assert stat.S_ISLNK(os.lstat(sym).st_mode)
        # a hard link shares the inode; a symlink has its own
        assert os.stat(hard).st_ino == os.stat(target).st_ino
        assert os.lstat(sym).st_ino != os.stat(target).st_ino
        assert os.stat(target).st_nlink == 2
        # remove the target: the hard link still has the data, the symlink dangles
        os.unlink(target)
        assert open(hard).read() == "hello"
        assert os.path.islink(sym) and not os.path.exists(sym)
        try:
            open(sym)
            raise SystemExit("a dangling link must not open")
        except FileNotFoundError:
            pass

        # --- permission bits and umask ---
        p = os.path.join(root, "perm.txt")
        old = os.umask(0o077)
        try:
            fd = os.open(p, os.O_CREAT | os.O_WRONLY, 0o666)
            os.close(fd)
        finally:
            # umask is per process: always put it back
            os.umask(old)
        # asked for 666, umask 077 removes group and other bits
        assert stat.S_IMODE(os.stat(p).st_mode) == 0o600
        os.chmod(p, 0o640)
        assert stat.S_IMODE(os.stat(p).st_mode) == 0o640

        # --- directories: scandir, rmdir needs an empty directory ---
        d = os.path.join(root, "tree")
        os.makedirs(os.path.join(d, "a", "b"))
        for name in ("x", os.path.join("a", "y"), os.path.join("a", "b", "z")):
            open(os.path.join(d, name), "w").close()
        assert sorted(e.name for e in os.scandir(d)) == ["a", "x"]
        try:
            os.rmdir(d)
            raise SystemExit("rmdir must fail on a non-empty directory")
        except OSError:
            pass

        # a symlink inside the tree points outside: it must survive remove_tree
        outside = os.path.join(root, "outside")
        os.mkdir(outside)
        keep = os.path.join(outside, "keep.txt")
        open(keep, "w").close()
        os.symlink(outside, os.path.join(d, "a", "link-out"))
        remove_tree(d)
        assert not os.path.exists(d)
        assert os.path.exists(keep)
    print("all asserts passed")
```

**Test run**

```text
all asserts passed
```

## 7. Common mistakes

- Thinking `write` means "on disk". It means "in the OS cache". Use `fsync` when durability matters.
- Confusing `lseek` with a disk seek. `lseek` only changes a number in the kernel.
- Using `rename` across file systems (it fails or is not atomic). Put the temp file in the same directory.
- Not `fsync`-ing the file before `rename`. You can end with a renamed but empty file after a crash.
- Sharing one fd across threads and using `lseek` + `read`. Another thread can move the offset in between. Use `pread`/`pwrite` (lesson [09](09-python-file-io-pread-pwrite-mmap.md)).
- Forgetting that `O_APPEND` writes go to the end atomically, but `lseek` + `write` is two steps.
- Thinking `unlink` always frees the space. An open fd keeps the file alive.

## 8. How it shows up in the interview

Linked questions: [A12-file-read-write-at-offset](../../example-questions/A12-file-read-write-at-offset.md), [A11-parallel-file-copy-pread-pwrite](../../example-questions/A11-parallel-file-copy-pread-pwrite.md), [D02-in-memory-file-system](../../example-questions/D02-in-memory-file-system.md). For D02, the inode/directory model here is the data model.

**MCQs**

1. Process A and process B each call `open` on the same file. Do they share an offset? a) yes b) no c) only after fork d) only for writes. **Answer: b.** Each open makes a new open-file entry.
2. After `fork`, parent and child read from an inherited fd. What happens? a) separate offsets b) shared offset c) error d) the child gets a copy of the file. **Answer: b.**
3. What makes `rename` good for config updates? a) it is fast b) it is atomic c) it syncs the disk d) it copies. **Answer: b.**
4. A file has 2 hard links; you `unlink` one. What happens? a) data deleted b) link count becomes 1, data stays c) error d) the other link breaks. **Answer: b.**
5. Which call forces the file's data to disk? a) `close` b) `lseek` c) `fsync` d) `stat`. **Answer: c.**

**Likely follow-ups, with spoken answers**

- **Hard link versus symbolic link?** "A hard link is another name for the same inode. It cannot point to a directory and cannot cross file systems. A symbolic link is a small file that holds a path. It can cross file systems, and it can dangle if the target is gone."
- **What does `fsync` on a directory do?** "After `rename` or `create`, the new directory entry is in the OS cache. `fsync` on the directory pushes that entry to disk. Without it a crash can lose the name even if the file data is safe."
- **Why does `mv` inside one file system take no time for a big file?** "It is a `rename`. Only the directory entry changes. The data blocks do not move. Across file systems it must copy the data."
- **What if I delete a file that a process still has open?** "`unlink` removes the name and lowers the link count. The file data stays until the last open fd is closed. Then the OS frees the inode and blocks."
- **Why is `rename` atomic and why does that matter?** "The file system changes one directory entry in one step. A reader sees the old file or the new file. So I write a temp file, `fsync`, then `rename`, and nobody sees a half-written file."
- **What is `umask`?** "It removes permission bits from the mode a program asks for when it creates a file or directory. A `umask` of 077 turns a request for 666 into 600."

## 9. Say it like this

> "A file descriptor is an index into my process's table. It points to an open-file entry that holds the offset. Two `open` calls give two offsets. `dup` and `fork` share one. `write` goes to the OS cache, so I call `fsync` when I need it durable. To update a file safely, I write a temp file in the same directory, `fsync` it, then `rename`. Rename is atomic, so readers see the old or the new file, never half. For thread-safe reads at a position I use `pread` and `pwrite`, because they do not touch the shared offset."
