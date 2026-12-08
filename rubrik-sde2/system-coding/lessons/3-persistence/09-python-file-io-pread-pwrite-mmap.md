# 09. Python file I/O: flags, pread/pwrite, buffering, mmap, parallel copy

**OSTEP chapters:** 39 (Files and Directories, the system-call side) with 36 (I/O Devices), 40 (File System Implementation, for the cache and write path) and 45 (for the checksum check at the end). Source: [file-intro.pdf](https://pages.cs.wisc.edu/~remzi/OSTEP/file-intro.pdf) and the [ostep-code file-intro folder](https://github.com/remzi-arpacidusseau/ostep-code) (`pstack.c`, an `mmap`-based persistent stack; I read its header comment). Python facts in this lesson I **ran on this Mac with Python 3.12.9**; where I rely on memory instead, I mark it. Previous: [08-data-integrity-checksums](08-data-integrity-checksums.md). Back: [03-files-and-directories-syscalls](03-files-and-directories-syscalls.md). Index: [00-index](00-index.md).

Full interview answers live in the question files. This lesson teaches the tools. **[A11-parallel-file-copy-pread-pwrite](../../example-questions/A11-parallel-file-copy-pread-pwrite.md)** is the parallel copy question. **[A12-file-read-write-at-offset](../../example-questions/A12-file-read-write-at-offset.md)** is the read/write at offset question.

## 1. The idea in plain words

Python has three levels of file I/O:

| Level | Calls | Buffers | When |
|---|---|---|---|
| High | `open()`, `f.read()`, `f.write()` | Python buffer, then the OS | normal scripts |
| Raw | `open(..., buffering=0)` (a `FileIO`) | OS only | one syscall per call |
| Low (the OS calls) | `os.open`, `os.read`, `os.write`, `os.pread`, `os.pwrite`, `os.fsync`, `os.lseek` | OS only | system coding, interviews |

The key trick of this lesson: `os.pread(fd, n, offset)` and `os.pwrite(fd, data, offset)` take the offset **in the call**. They neither use nor move the file's shared offset. So many threads can share **one fd** and each read or write its own part. With `os.lseek` + `os.read`, two steps share one offset, and another thread can change it between your two steps.

The GIL does **not** fix this. The GIL protects the interpreter, not a multi-step update such as "seek then read". The Python glossary entry for the global interpreter lock (opened) says the GIL is always released when doing I/O, so file I/O threads do overlap.

## 2. Real-life analogy

A shared notebook with one bookmark. Two readers share the bookmark: one moves it to page 10, the other to page 50, then the first reads page 50 by mistake. `pread` is writing "page 10" on a sticky note with each request. No bookmark, no fight.

## 3. Diagram

```
 your code           Python layer            OS                    drive
 f.write(b)  --->  BufferedWriter  --->  page cache  --->  drive write cache  ---> media
              (8 KiB buffer)          (write() lands here)
 f.flush()   ------------------------>  moves Python buffer into the OS cache
 os.fsync(fd) ----------------------------------------->  asks OS to push to the drive
 fcntl F_FULLFSYNC (macOS) ----------------------------------------> asks drive to flush its cache

 N threads, one src fd, one dst fd, offsets chosen by thread
   file:  [ 0 ........ 25% ][ 25% ...... 50% ][ 50% ..... 75% ][ 75% ..... 100% ]
            thread 0           thread 1           thread 2          thread 3
   each does:  data = os.pread(src, n, off) ; os.pwrite(dst, data, off)
```

## 4. Facts and flags (checked on this Mac)

`os.open` flags (the same ideas as `open(2)` in [03](03-files-and-directories-syscalls.md)):

| Flag | Meaning |
|---|---|
| `O_RDONLY`, `O_WRONLY`, `O_RDWR` | access mode (pick one) |
| `O_CREAT` | create if missing (give a mode like `0o600`) |
| `O_EXCL` | with `O_CREAT`: fail if it already exists (a safe "create only" lock file trick) |
| `O_TRUNC` | cut the file to length 0 |
| `O_APPEND` | each write goes to the end. [GUESS] On Linux, `pwrite` on an `O_APPEND` file appends and ignores the offset (from memory of `pwrite(2)`, which I did not open; I did not test it). It makes a good follow-up for A12 |
| `O_SYNC` / `O_DSYNC` | each `write` returns after data (and metadata for `O_SYNC`) reaches the device; `O_DSYNC` exists here |
| `O_CLOEXEC` | close the fd on exec (do not leak it into child processes) |
| `O_DIRECT` | bypass the page cache: **not available on this Mac** (`hasattr` is False), Linux only |

On this Mac: `os.pread` yes, `os.pwrite` yes, `os.fsync` yes, **`os.fdatasync` no**, `fcntl.F_FULLFSYNC` yes. Windows has no `os.pread`. Write portable code with `getattr`/`hasattr`.

`pread`/`pwrite` can return **fewer bytes than asked** (a short read or write). Always loop. A `pread` that returns `b""` means end of file.

**mmap:** `mmap.mmap(fd, length)` maps the file into memory. You read and write it like a `bytearray`. The OS pages data in and out. `m.flush()` is `msync`. This is what `pstack.c` does in C to build a persistent stack: the file is the stack, and it survives the program. Cautions: the mapping does not grow by itself. The Python mmap docs (opened) say only Windows raises for an empty file; on this Mac, `mmap.mmap` on an empty file raised `ValueError` (checked, see Demo C). The docs also say to `flush()` a buffered Python file before you map it. [GUESS] From memory: if another process truncates a mapped file, touching the lost pages can crash the process with a signal, not a Python exception, and an I/O error also shows up at access time and not as a return code.

## 5. Runnable demos

### Demo A. Flags, offsets, buffering layers

**Brute force:** `lseek` then `read`. Fine for one thread.
**Thought process:** show, step by step, why this is unsafe with a shared fd, then show the same work with `pread` where nothing is shared. Show the buffer layers with `flush` and `fsync`.
**Better approach:** `pread` and `pwrite` plus loops for short reads.

Complexity: each call is O(bytes). No extra space.

```python
import io
import os
import tempfile
import fcntl


def pread_full(fd, n, off):
    """Read up to n bytes at off; loops because pread may return less."""
    parts, got = [], 0
    while got < n:
        b = os.pread(fd, n - got, off + got)
        if not b:                       # end of file
            break
        parts.append(b)
        got += len(b)
    return b"".join(parts)


def pwrite_all(fd, data, off):
    """Write every byte at off; loops because pwrite may write less."""
    view = memoryview(data)
    done = 0
    while done < len(view):
        done += os.pwrite(fd, view[done:], off + done)
    return done


if __name__ == "__main__":
    with tempfile.TemporaryDirectory() as root:
        p = os.path.join(root, "f.bin")

        # ---- flags ----
        fd = os.open(p, os.O_CREAT | os.O_EXCL | os.O_WRONLY, 0o600)
        os.write(fd, b"0123456789")
        os.close(fd)
        try:
            os.open(p, os.O_CREAT | os.O_EXCL | os.O_WRONLY, 0o600)
            raise SystemExit("O_EXCL should fail on an existing file")
        except FileExistsError:
            pass
        # O_APPEND: lseek(0) does not stop a write from going to the end
        fd = os.open(p, os.O_WRONLY | os.O_APPEND)
        os.lseek(fd, 0, os.SEEK_SET)
        os.write(fd, b"AB")
        os.close(fd)
        assert open(p, "rb").read() == b"0123456789AB"
        # O_TRUNC empties the file
        os.close(os.open(p, os.O_WRONLY | os.O_TRUNC))
        assert os.stat(p).st_size == 0
        print("O_DSYNC:", hasattr(os, "O_DSYNC"), " O_DIRECT:", hasattr(os, "O_DIRECT"),
              " fdatasync:", hasattr(os, "fdatasync"))

        # ---- the shared offset hazard, replayed in a fixed order ----
        pfd = os.open(p, os.O_RDWR)
        pwrite_all(pfd, bytes(range(200)), 0)
        shared = os.open(p, os.O_RDONLY)          # ONE fd used by "two threads"
        # thread A: lseek to 10 ...
        os.lseek(shared, 10, os.SEEK_SET)
        # ... thread B runs now: lseek to 150
        os.lseek(shared, 150, os.SEEK_SET)
        # ... thread A continues: it wanted bytes from 10, but gets bytes from 150
        wrong = os.read(shared, 4)
        assert wrong == bytes([150, 151, 152, 153]) and wrong != bytes([10, 11, 12, 13])
        # pread: each call carries its own offset, so any order is fine
        a = pread_full(shared, 4, 10)
        b = pread_full(shared, 4, 150)
        assert a == bytes([10, 11, 12, 13]) and b == bytes([150, 151, 152, 153])
        # and the shared offset did not move
        assert os.lseek(shared, 0, os.SEEK_CUR) == 154

        # ---- short read at the end of file, hole from pwrite ----
        assert pread_full(shared, 50, 180) == bytes(range(180, 200))   # only 20 left
        assert pread_full(shared, 10, 500) == b""                       # past the end
        pwrite_all(pfd, b"Z", 300)                                     # leaves a hole
        assert os.fstat(pfd).st_size == 301
        assert pread_full(shared, 3, 250) == b"\x00\x00\x00"
        os.fsync(pfd)
        os.close(shared)
        os.close(pfd)

        # ---- buffering layers ----
        q = os.path.join(root, "buffered.txt")
        f = open(q, "wb")                           # Python BufferedWriter
        f.write(b"abc")
        # another reader sees nothing yet: the bytes sit in Python's buffer
        assert os.stat(q).st_size == 0
        f.flush()                                    # Python buffer -> OS
        assert os.stat(q).st_size == 3
        os.fsync(f.fileno())                         # OS cache -> drive
        if hasattr(fcntl, "F_FULLFSYNC"):
            fcntl.fcntl(f.fileno(), fcntl.F_FULLFSYNC)   # macOS: ask the drive to flush
        f.close()
        r = os.path.join(root, "raw.txt")
        g = open(r, "wb", buffering=0)               # raw FileIO: no Python buffer
        g.write(b"xyz")
        assert os.stat(r).st_size == 3               # visible at once
        g.close()
        print("default buffer size:", io.DEFAULT_BUFFER_SIZE)
        assert io.DEFAULT_BUFFER_SIZE == 8192
    print("all asserts passed")
```

**Test run**

```text
O_DSYNC: True  O_DIRECT: False  fdatasync: False
default buffer size: 8192
all asserts passed
```

### Demo B. Parallel copy with N threads at offsets

**Brute force:** one loop: `read` a chunk, `write` it. Correct, one I/O at a time.
**Thought process:** split `[0, size)` into N ranges with no gap and no overlap. Set the output size first. Each thread loops over its own range with `pread` and `pwrite` on shared fds. No lock is needed around the file calls, because no position is shared. A lock is needed only for the shared `errors` list. Collect errors, join every thread, then raise.
**Better approach:** N threads. Choose N by the device: a spinning disk gains little from many threads, a network disk or SSD gains more.

Complexity: O(size) time total, divided by about N when the device can serve parallel requests. Space O(N * chunk). The GIL does not make multi-step updates atomic, so I use a lock for the error list. This build uses only `threading.Thread`, `threading.Lock` and `os` calls. Ask the interviewer which classes are allowed. The full interview write-up (clarifying questions, follow-ups) is in [A11](../../example-questions/A11-parallel-file-copy-pread-pwrite.md).

```python
import os
import random
import tempfile
import threading

CHUNK = 64 * 1024


def pread_full(fd, n, off):
    parts, got = [], 0
    while got < n:
        b = os.pread(fd, n - got, off + got)
        if not b:
            break
        parts.append(b)
        got += len(b)
    return b"".join(parts)


def pwrite_all(fd, data, off):
    view = memoryview(data)
    done = 0
    while done < len(view):
        done += os.pwrite(fd, view[done:], off + done)


def copy_single(src, dst):
    # brute force: one chunk at a time, one shared offset per file
    s = os.open(src, os.O_RDONLY)
    d = os.open(dst, os.O_WRONLY | os.O_CREAT | os.O_TRUNC, 0o600)
    try:
        while True:
            b = os.read(s, CHUNK)
            if not b:
                break
            os.write(d, b)
        os.fsync(d)
    finally:
        os.close(s)
        os.close(d)


def split_ranges(size, n):
    # n ranges, no gap, no overlap, sizes differ by at most 1
    base, rem = divmod(size, n)
    out, start = [], 0
    for i in range(n):
        length = base + (1 if i < rem else 0)
        out.append((start, start + length))
        start += length
    return out


def copy_parallel(src, dst, nthreads=4):
    s = os.open(src, os.O_RDONLY)
    d = os.open(dst, os.O_WRONLY | os.O_CREAT | os.O_TRUNC, 0o600)
    # lock guards: errors (a plain list appended to by many threads)
    lock = threading.Lock()
    errors = []
    threads = []

    def worker(lo, hi):
        try:
            off = lo
            while off < hi:
                data = pread_full(s, min(CHUNK, hi - off), off)
                if not data:
                    raise OSError("source ended early at offset %d" % off)
                pwrite_all(d, data, off)
                off += len(data)
        except BaseException as e:           # never lose a worker error
            with lock:
                errors.append(e)

    try:
        size = os.fstat(s).st_size
        os.ftruncate(d, size)                # every offset is valid to write
        for lo, hi in split_ranges(size, nthreads):
            t = threading.Thread(target=worker, args=(lo, hi))
            threads.append(t)
            t.start()
    finally:
        # join every thread that started, even if starting another failed
        for t in threads:
            t.join()
        try:
            if not errors:
                os.fsync(d)                  # durable before we say "done"
        finally:
            os.close(s)
            os.close(d)
    if errors:
        raise errors[0]


if __name__ == "__main__":
    # ranges: complete, no overlap
    for size in (0, 1, 7, 100, 100003):
        for n in (1, 3, 8, 16):
            r = split_ranges(size, n)
            assert r[0][0] == 0 and r[-1][1] == size
            assert all(r[i][1] == r[i + 1][0] for i in range(n - 1))

    rng = random.Random(1)
    with tempfile.TemporaryDirectory() as root:
        for size in (0, 1, 100003, 1_000_000):
            src = os.path.join(root, "src%d" % size)
            payload = rng.randbytes(size)
            with open(src, "wb") as f:
                f.write(payload)
            for n in (1, 3, 8):
                dst = os.path.join(root, "dst")
                copy_parallel(src, dst, n)
                assert open(dst, "rb").read() == payload, (size, n)
            copy_single(src, dst)
            assert open(dst, "rb").read() == payload
        print("copied sizes 0, 1, 100003, 1000000 with 1, 3, 8 threads: equal")

        # more threads than bytes
        tiny = os.path.join(root, "tiny")
        with open(tiny, "wb") as f:
            f.write(b"hi")
        out = os.path.join(root, "tiny.out")
        copy_parallel(tiny, out, 16)
        assert open(out, "rb").read() == b"hi"

        # a missing source fails before any thread starts
        try:
            copy_parallel(os.path.join(root, "missing"), os.path.join(root, "bad"), 4)
            raise SystemExit("expected FileNotFoundError")
        except FileNotFoundError:
            pass

        # a worker error: make one range fail on purpose (swap the helper for a bad one)
        big = os.path.join(root, "big.bin")
        with open(big, "wb") as f:
            f.write(bytes(200_000))
        real = pread_full

        def flaky(fd, n, off):
            if off >= 100_000:
                raise OSError("disk error at offset %d" % off)
            return real(fd, n, off)

        pread_full = flaky
        try:
            copy_parallel(big, os.path.join(root, "bad"), 4)
            raise SystemExit("expected the worker error")
        except OSError as e:
            print("worker error surfaced:", e)
        finally:
            pread_full = real
        # every thread was joined, even though two of them failed
        assert threading.active_count() == 1
    print("all asserts passed")
```

**Test run**

```text
copied sizes 0, 1, 100003, 1000000 with 1, 3, 8 threads: equal
worker error surfaced: disk error at offset 100000
all asserts passed
```

### Demo C. mmap and a persistent stack (the idea of `pstack.c`)

**Brute force:** keep the stack in a Python list and write the whole list to a file at exit. A crash loses everything.
**Thought process:** let the file **be** the memory. A header holds the count; items follow. Each push writes the item first, then bumps the count, then flushes.
**Better approach:** `mmap`. The OS writes dirty pages back. `flush()` forces it. A crash between "write item" and "bump count" leaves the old, consistent stack (the same order rule as in [06](06-crash-consistency-fsck-journaling.md)).

Complexity: push and pop are O(1). Space is the fixed file size. Not thread-safe as written: two pushes would race on the count, so a real version needs one lock that guards the count and the slot together.

```python
import mmap
import os
import struct
import tempfile

HEADER = 8          # one 64-bit count
SLOT = 8            # one 64-bit item


class PersistentStack:
    def __init__(self, path, capacity=100):
        size = HEADER + capacity * SLOT
        self.fd = os.open(path, os.O_RDWR | os.O_CREAT, 0o600)
        if os.fstat(self.fd).st_size < size:
            os.ftruncate(self.fd, size)         # a mapping cannot cover an empty file
        self.m = mmap.mmap(self.fd, size)
        self.capacity = capacity

    def count(self):
        return struct.unpack_from("<q", self.m, 0)[0]

    def push(self, x):
        n = self.count()
        if n == self.capacity:
            raise OverflowError("full")
        # item first, flushed. Only then the count, flushed. One flush at the end
        # would let the OS write the two pages in any order, and the order is the point.
        # flush() is msync: it is the only ordering guarantee we have
        self._write_item(n, x)
        struct.pack_into("<q", self.m, 0, n + 1)
        self.m.flush()

    def _write_item(self, n, x):
        struct.pack_into("<q", self.m, HEADER + n * SLOT, x)
        self.m.flush()

    def pop(self):
        n = self.count()
        if n == 0:
            raise IndexError("empty")
        x = struct.unpack_from("<q", self.m, HEADER + (n - 1) * SLOT)[0]
        struct.pack_into("<q", self.m, 0, n - 1)
        self.m.flush()
        return x

    def close(self):
        self.m.close()
        os.close(self.fd)


if __name__ == "__main__":
    with tempfile.TemporaryDirectory() as root:
        p = os.path.join(root, "ps.img")
        s = PersistentStack(p)
        for v in (7, 13, 47):
            s.push(v)
        assert s.pop() == 47
        s.close()

        # "next run of the program": the stack is still there
        s = PersistentStack(p)
        assert s.count() == 2
        s.push(99)
        assert s.pop() == 99 and s.pop() == 13 and s.pop() == 7
        try:
            s.pop()
            raise SystemExit("expected IndexError")
        except IndexError:
            pass
        s.close()

        # a crash between "item written" and "count written": the old stack is intact
        s = PersistentStack(p)
        s.push(5)
        s._write_item(1, 77)                     # the item is there, the count is not bumped
        s.close()
        s = PersistentStack(p)
        assert s.count() == 1 and s.pop() == 5
        s.close()

        # random check against a plain list: random push and pop, reopening the file now and then
        import random
        rng = random.Random(2)
        q = os.path.join(root, "model.img")
        model = []
        st = PersistentStack(q, capacity=10)
        for _ in range(500):
            if model and rng.random() < 0.5:
                assert st.pop() == model.pop()
            elif len(model) < 10:
                v = rng.randrange(1000)
                st.push(v)
                model.append(v)
            if rng.random() < 0.1:
                st.close()
                st = PersistentStack(q, capacity=10)
            assert st.count() == len(model)
        st.close()

        # the bytes in the file match what the mapping showed
        fd = os.open(p, os.O_RDONLY)
        assert struct.unpack("<q", os.pread(fd, 8, 0))[0] == 0
        assert os.fstat(fd).st_size == HEADER + 100 * SLOT
        os.close(fd)

        # an empty file cannot be mapped
        e = os.path.join(root, "empty")
        efd = os.open(e, os.O_RDWR | os.O_CREAT)
        try:
            mmap.mmap(efd, 0)
            raise SystemExit("expected ValueError")
        except ValueError:
            pass
        os.close(efd)
    print("all asserts passed")
```

**Test run**

```text
all asserts passed
```

## 6. Common mistakes

- Using one shared fd with `lseek` + `read` in several threads. Use `pread`/`pwrite`.
- Assuming `pread` returns everything you asked for. Loop until you have it or reach EOF (`b""`).
- Skipping `os.ftruncate` before the threads start. Set the size first. Then the destination has the right size from the start, a failed worker leaves a file of the right size with holes (zeros) in its range, and `pread` on the destination works for any offset. Without it the size depends on which thread finishes last.
- Swallowing a worker exception. A thread's exception does not reach the main thread by itself. Store it and re-raise after `join`.
- Calling `f.write` and thinking data is safe. Python buffer -> OS cache -> drive cache. `flush`, then `fsync` (and `F_FULLFSYNC` on macOS; [GUESS] that it flushes the drive cache is from memory, only the existence of the constant was checked, and I did not test power loss).
- Using `os.fdatasync` or `O_DIRECT` in code that must also run on macOS. They are not there.
- Using `mmap` on an empty file, or expecting it to grow.
- Believing that "the GIL makes it safe". It protects interpreter state, not your two-step file update.
- Copying with `pwrite` from many threads into **overlapping** ranges. The last writer wins and the result depends on timing.
- Forgetting to close both fds on the error path. Use `try/finally`.

### 6b. The 45-minute talk track for A11 and A12

The full answers are in [A11-parallel-file-copy-pread-pwrite](../../example-questions/A11-parallel-file-copy-pread-pwrite.md) and [A12-file-read-write-at-offset](../../example-questions/A12-file-read-write-at-offset.md). This is the order to say it in. The minute marks are my own plan.

| Minutes | Step | What you say or do |
|---|---|---|
| 0 to 5 | Clarify | "Is the destination new? Can the source change? Which classes may I use, only `threading` and `os`? Must it survive a crash? How big is the file?" |
| 5 to 12 | Single thread first | `read` a chunk, `write` it, repeat, `fsync`. Say it is correct and the baseline. Run it. |
| 12 to 20 | Why offsets | "`lseek` plus `read` shares one position. `pread` and `pwrite` carry the offset, so threads share one fd with no lock around file calls." |
| 20 to 32 | Parallel version | Split `[0, size)` into N ranges with no gap and no overlap. `ftruncate` first. Each thread loops over its range and handles short reads and short writes. |
| 32 to 40 | Errors and shutdown | A lock guards the `errors` list. Join every thread. Re-raise the first error. Close fds in `finally`. |
| 40 to 45 | Verify and follow-ups | `fsync`, compare size, compare checksums (lesson [08](08-data-integrity-checksums.md)), say how you would pick N and what a crash leaves behind. |

## 7. How it shows up in the interview

Linked questions: **[A11-parallel-file-copy-pread-pwrite](../../example-questions/A11-parallel-file-copy-pread-pwrite.md)** (the full prompt, clarifying questions and follow-ups), **[A12-file-read-write-at-offset](../../example-questions/A12-file-read-write-at-offset.md)**. Related: [D02-in-memory-file-system](../../example-questions/D02-in-memory-file-system.md), [M01-os-and-threading-mcqs](../../example-questions/M01-os-and-threading-mcqs.md), and the thread-shutdown pattern in [A05-bounded-queue-and-thread-pool](../../example-questions/A05-bounded-queue-and-thread-pool.md).

**MCQs**

1. Why are `pread`/`pwrite` safe to call from many threads on one fd? a) the GIL locks them b) they do not use or change the shared file offset c) they are slower d) they copy the fd. **Answer: b.**
2. `os.pread(fd, 4096, 0)` returns 1000 bytes in the middle of a large file. What do you do? a) treat it as EOF b) it is a short read: loop for the remaining bytes c) raise an error d) call `fsync`. **Answer: b.** Only `b""` means EOF.
3. After `f.write(b"x")` on a buffered file, which call makes the bytes visible to another process? a) `f.flush()` b) `os.fsync` only c) nothing d) `os.lseek`. **Answer: a.** (`fsync` on a different fd does not flush Python's buffer.)
4. Two threads write overlapping byte ranges with `pwrite`. What is the result? a) an error b) the last write wins in the overlap, timing decides c) always the first d) interleaved bytes are impossible. **Answer: b.**
5. Which gives you "create only if it does not exist"? a) `O_TRUNC` b) `O_CREAT | O_EXCL` c) `O_APPEND` d) `O_SYNC`. **Answer: b.**

**Likely follow-ups, with spoken answers**

- **How do you pick N?** "I start with the number of requests the device can serve at once. A spinning disk gains little from many threads, because they fight for the arm. An SSD or a network disk gains more. I would measure with a few values, for example 1, 4, 8, 16, and keep the smallest one that stops improving. I would not guess a number."
- **What about a very large file and memory?** "Each thread holds one chunk at a time, so memory is N times the chunk size, for example 4 times 1 MiB. I never read the whole file."
- **What if the destination is a network file system?** "The network adds delay, so more requests in flight help. Offsets and short writes still apply. Durability depends on the server, and `fsync` may be slower."
- **How do you verify the copy?** "Compare sizes first, then a checksum of source and destination, read back from the destination. That is the end-to-end check from lesson [10](10-distributed-systems-basics.md)."
- **What happens if it crashes in the middle?** "The destination is partly written. So I copy to a temp file, `fsync` it, then `rename` it over the final name, as in lesson [03](03-files-and-directories-syscalls.md). Readers see the old file or the complete new one."
- **Could you do it with `mmap`?** "Yes, map both files and copy slices in threads. But a read error on a mapped file shows up as a crash at access time, and I need to size the destination first. `pread` and `pwrite` give me return codes and exceptions, so I prefer them."
- **What does Windows do?** "The Python docs say `os.pread` and `os.pwrite` are Unix only. On Windows I would use a lock around `seek` plus `read`, or another API. I would ask whether I need Windows."
- **Why does `lseek` plus `read` fail with threads?** "They are two steps on one shared offset. The GIL is released during the system call and can switch threads between the two steps, so another thread can move the offset in between."

## 8. Say it like this

> "I use `os.pread` and `os.pwrite` because they take the offset as an argument. They do not touch the shared file offset, so many threads can use one file descriptor without a lock around the file calls. I cut the file into N ranges with no gap and no overlap, set the output size with `ftruncate`, and each thread loops over its range. I loop on short reads and short writes. I keep worker errors in a list guarded by a lock, join every thread, then raise the first error. I `fsync` the destination at the end. The GIL does not make a two-step update safe, which is why `lseek` plus `read` is wrong with threads. I would ask the interviewer which thread classes are allowed."
