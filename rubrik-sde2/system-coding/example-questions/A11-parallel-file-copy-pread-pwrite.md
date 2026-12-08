# A11. Parallel file copy with pread and pwrite

Source: System Coding bank, item A11 in the SDE2 research pack (section 4). Pack notes it as a candidate-report topic; Dharini's loop is not guaranteed to ask it. Related: [A12](A12-file-read-write-at-offset.md), [lesson 09 on Python file I/O](../lessons/3-persistence/09-python-file-io-pread-pwrite-mmap.md), [index](00-index.md).

## 1. The prompt

"Copy a big file from `src` to `dst` using N threads. Use `pread` and `pwrite` at offsets."

## 2. What the interviewer tests

- You know why `pread`/`pwrite` exist: they take the offset as an argument. No shared "current position", so threads do not fight over `lseek`.
- You cut the file into chunks with no gaps and no overlap.
- You handle **short reads** and **short writes**. A call may move fewer bytes than you asked for.
- You know `fsync` is what makes data durable.
- Errors in a worker thread are not lost, and every thread is joined.

## 3. Clarifying questions (with default answers)

| Question | Default I assume |
|---|---|
| Is `dst` new or existing? | Create or truncate it. |
| Can the source change while copying? | No. |
| Which classes are allowed? | Only `threading` and `os`. Ask the interviewer. |
| Must the copy survive a crash? | Yes: `fsync` before returning. Partial `dst` on error is allowed. |
| Sparse files, permissions? | Ignore. Plain bytes. |
| How big? | Bigger than RAM is possible, so use a chunk size, never read it all. |

## 4. Assumptions

Local disk, POSIX (`os.pread` and `os.pwrite` exist on Linux and macOS, not on Windows). Python 3.12. Chunk size 1 MiB.

## 5. API

```
copy_single(src, dst)                 # brute force
copy_parallel(src, dst, nthreads=4)   # raises the first worker error, never leaves a half-written dst
```

## 6. Single-threaded version

**Brute force:** open both files, loop: read a chunk, write it, move on. Works. It uses one core and has one I/O in flight.

**Why that is the baseline:** it is the right answer for small files. Say so. Then say why you go parallel: on a network disk or fast SSD, many requests in flight give more throughput.

## 7. Thought process to make it parallel and safe

1. Each thread needs its own part of the file. Cut `[0, size)` into N ranges.
2. Threads must not share a file position. `pread(fd, n, off)` and `pwrite(fd, data, off)` take the offset in the call. Sharing one fd is then safe.
3. Set the output size first with `ftruncate`, so any offset is valid to write.
4. A worker that fails must not die silently. It saves the error in a list and sets a `stop` flag. Both are shared, so a lock guards them. Every worker checks `stop` between chunks, so one failure ends the whole copy early.
5. Write into `dst.tmp`, not `dst`. After `join` on all threads, call `fsync` once, close, then `os.rename` to `dst`. If anything failed, delete the temp file. A failed copy never leaves a half-written `dst`.
6. Refuse `src == dst` (`os.path.samefile`). `O_TRUNC` would empty the source before the first read.

The GIL does not make a multi-step update atomic. `errors.append` alone is one step, but "check then act" patterns are not. I use a lock anyway, because it costs nothing and is easy to explain.

Real-life picture: N people photocopy different page ranges of one book. Each person knows their page numbers (the offset). Nobody shares a bookmark.

## 8. Code (thread-safe Python)

```python
import hashlib
import os
import tempfile
import threading
import time

# Default chunk for one pread/pwrite call. Big enough to be fast, small enough to bound memory.
IO_SIZE = 1 << 20


def pread_full(fd, n, off):
    # pread may return fewer bytes than asked (short read). Loop until n bytes or EOF.
    parts = []
    got = 0
    while got < n:
        b = os.pread(fd, n - got, off + got)
        if not b:
            # EOF: the file is shorter than expected.
            break
        parts.append(b)
        got += len(b)
    return b"".join(parts)


def pwrite_full(fd, data, off):
    # pwrite may write fewer bytes than asked (short write). Loop until all is written.
    view = memoryview(data)
    done = 0
    while done < len(view):
        done += os.pwrite(fd, view[done:], off + done)


def copy_single(src, dst):
    # Brute force: one thread, one loop. Correct, but uses one core and one in-flight I/O.
    sfd = os.open(src, os.O_RDONLY)
    dfd = os.open(dst, os.O_WRONLY | os.O_CREAT | os.O_TRUNC, 0o644)
    try:
        off = 0
        while True:
            b = pread_full(sfd, IO_SIZE, off)
            if not b:
                break
            pwrite_full(dfd, b, off)
            off += len(b)
        os.fsync(dfd)
    finally:
        os.close(sfd)
        os.close(dfd)


def split_ranges(size, n):
    # Cut [0,size) into at most n contiguous ranges. The last range takes the remainder.
    n = max(1, min(n, size)) if size > 0 else 0
    base = size // n if n else 0
    out = []
    for i in range(n):
        lo = i * base
        hi = size if i == n - 1 else lo + base
        out.append((lo, hi))
    return out


def copy_parallel(src, dst, nthreads=4):
    # Refuse src == dst: O_TRUNC on dst would destroy the source before we read it.
    if os.path.exists(dst) and os.path.samefile(src, dst):
        raise ValueError("src and dst are the same file")
    # Write to a temp file, then rename. A failed copy never leaves a half-written dst.
    tmp = dst + ".tmp"
    sfd = os.open(src, os.O_RDONLY)
    dfd = os.open(tmp, os.O_WRONLY | os.O_CREAT | os.O_TRUNC, 0o644)
    # err_lock guards: errors (list) and stop (list used as a flag).
    errors = []
    stop = []
    err_lock = threading.Lock()
    ok = False
    try:
        size = os.fstat(sfd).st_size
        # Set the final size first so every worker can write at any offset.
        os.ftruncate(dfd, size)

        def worker(lo, hi):
            try:
                off = lo
                while off < hi:
                    # Check the stop flag between chunks. Another worker may have failed.
                    with err_lock:
                        if stop:
                            return
                    want = min(IO_SIZE, hi - off)
                    b = pread_full(sfd, want, off)
                    if len(b) != want:
                        raise IOError("short file: wanted %d at %d, got %d" % (want, off, len(b)))
                    pwrite_full(dfd, b, off)
                    off += want
            except BaseException as e:
                # Keep the error (a dead thread would lose it) and tell the others to stop.
                with err_lock:
                    errors.append(e)
                    stop.append(1)

        threads = [threading.Thread(target=worker, args=r) for r in split_ranges(size, nthreads)]
        for t in threads:
            t.start()
        for t in threads:
            t.join()
        if errors:
            raise errors[0]
        # Data is only durable after fsync. Do it once, after all workers are done.
        os.fsync(dfd)
        ok = True
    finally:
        os.close(sfd)
        os.close(dfd)
        if ok:
            # rename is atomic on the same file system: readers see the old dst or the new dst.
            os.rename(tmp, dst)
        elif os.path.exists(tmp):
            os.remove(tmp)


def sha(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for blk in iter(lambda: f.read(1 << 20), b""):
            h.update(blk)
    return h.hexdigest()


if __name__ == "__main__":
    d = tempfile.mkdtemp(dir=os.environ.get("KIROCREW_SCRATCH"))
    src, dst, dst1 = (os.path.join(d, x) for x in ("src.bin", "dst.bin", "dst1.bin"))
    # 50 MB of random bytes, plus 123 so the size is not round.
    size = 50 * 1024 * 1024 + 123
    with open(src, "wb") as f:
        f.write(os.urandom(size))
    t0 = time.monotonic()
    copy_single(src, dst1)
    t1 = time.monotonic()
    copy_parallel(src, dst, 4)
    t2 = time.monotonic()
    assert os.path.getsize(dst) == size
    assert sha(src) == sha(dst) == sha(dst1)
    assert not os.path.exists(dst + ".tmp")
    print("size", size, "sha256", sha(src)[:16], "match=True")
    print("single %.3fs, 4 threads %.3fs" % (t1 - t0, t2 - t1))
    # Edge: empty file, 1 byte, more threads than bytes.
    for n in (0, 1, 7):
        with open(src, "wb") as f:
            f.write(os.urandom(n))
        copy_parallel(src, dst, 16)
        assert sha(src) == sha(dst), n
    print("edge sizes 0, 1, 7 with 16 threads: ok")
    # Error: missing source must raise, not hang. dst stays as it was.
    before = sha(dst)
    try:
        copy_parallel(os.path.join(d, "nope"), dst, 4)
        raise SystemExit("expected error")
    except FileNotFoundError:
        assert sha(dst) == before and not os.path.exists(dst + ".tmp")
        print("missing source -> FileNotFoundError, dst untouched: ok")
    # Error: src == dst is refused and the source is still intact.
    with open(src, "wb") as f:
        f.write(b"keep me")
    try:
        copy_parallel(src, src, 2)
        raise SystemExit("expected ValueError")
    except ValueError:
        assert open(src, "rb").read() == b"keep me"
        print("src == dst refused, source intact: ok")
    # Short reads and short writes: each call moves at most 3 bytes. The checksum must still match.
    real_pread, real_pwrite = os.pread, os.pwrite
    os.pread = lambda fd, n, off: real_pread(fd, min(n, 3), off)
    os.pwrite = lambda fd, data, off: real_pwrite(fd, bytes(data[:3]), off)
    try:
        with open(src, "wb") as f:
            f.write(os.urandom(1000))
        copy_parallel(src, dst, 4)
        assert sha(src) == sha(dst)
    finally:
        os.pread, os.pwrite = real_pread, real_pwrite
    print("3-byte short reads and writes: checksum match")
    # Worker error: a source that ends early is reported. No tmp file, dst untouched.
    before = sha(dst)
    with open(src, "wb") as f:
        f.write(b"x" * 100)
    os.pread = lambda fd, n, off: b""
    try:
        copy_parallel(src, dst, 3)
        raise SystemExit("expected error")
    except IOError as e:
        print("worker error surfaced:", e)
    finally:
        os.pread = real_pread
    assert sha(dst) == before and not os.path.exists(dst + ".tmp")
    # Cancel: range 0 fails at once. The other workers must stop early, not copy to the end.
    old_io = IO_SIZE
    IO_SIZE = 1024
    calls = []
    calls_lock = threading.Lock()

    def flaky(fd, n, off):
        if off < 100 * 1024:
            # Fail after 20 ms, so the healthy workers are already busy.
            time.sleep(0.02)
            raise IOError("disk error at %d" % off)
        # Slow the healthy workers a little so the stop flag has time to arrive.
        time.sleep(0.002)
        with calls_lock:
            calls.append(off)
        return real_pread(fd, n, off)

    with open(src, "wb") as f:
        f.write(os.urandom(400 * 1024))
    os.pread = flaky
    try:
        copy_parallel(src, dst, 4)
        raise SystemExit("expected error")
    except IOError as e:
        print("failing worker:", e)
    finally:
        os.pread = real_pread
        IO_SIZE = old_io
    # Healthy workers had 300 chunks in total. With cancel they do far fewer.
    assert len(calls) < 150, len(calls)
    assert not os.path.exists(dst + ".tmp")
    print("cancel: healthy workers did %d of 300 chunks" % len(calls))
    assert split_ranges(10, 3) == [(0, 3), (3, 6), (6, 10)]
    # Clean up the test files (plain remove, one file at a time).
    for p in (src, dst, dst1):
        os.remove(p)
    os.rmdir(d)
    assert not os.path.exists(d)
    print("test files deleted")
```

## 9. What each lock guards, and why no deadlock or starvation

| Lock | Guards | Held while |
|---|---|---|
| `err_lock` | the `errors` list and the `stop` flag | one `append`, or one read of `stop` between chunks |

- There is only one lock and it is never held while doing I/O or waiting for another lock. So no lock cycle: **no deadlock**.
- Workers never wait for each other. Each has its own range. **No starvation.**
- The file bytes need no lock: ranges are disjoint, and `pread`/`pwrite` do not move a shared position.

## 10. Dry run

File of 10 bytes, 3 threads. `split_ranges(10, 3)` gives `(0,3) (3,6) (6,10)`. Thread 3 takes the remainder.

```
t1: pread 3 @0 -> pwrite 3 @0
t2: pread 3 @3 -> pwrite 3 @3
t3: pread 4 @6 -> pwrite 4 @6
main: join x3 -> fsync -> close
```

If `pread` returns 2 bytes of 3 (short read), `pread_full` asks again for 1 byte at offset +2.

## 11. Tests

Test file: 50 MB (+123 bytes so it is not a round number) of random bytes, made in the scratch dir, deleted at the end.

- Ordering/checksum: `sha256(src) == sha256(dst)` for single and 4-thread copy. No `.tmp` file is left.
- Edge: sizes 0, 1, 7 with 16 threads (more threads than bytes).
- Short reads and short writes: `os.pread` and `os.pwrite` are patched to move at most 3 bytes per call. The checksum must still match. This proves the loops in `pread_full` and `pwrite_full`.
- Error: missing source raises `FileNotFoundError` and the old `dst` is untouched. A worker that sees a source ending early raises `IOError`, the main thread still joins, and no `.tmp` is left.
- `src == dst` raises `ValueError` and the source is intact.
- Cancel: range 0 fails after 20 ms. The healthy workers must stop early. The test counts their chunks: 27 of 300 in the run below (it changes from run to run; the assert is below 150).
- The concurrent stress test **is** the 4-thread copy of 50 MB with a checksum.

### Test run

```
size 52428923 sha256 8749d96cb721bffa match=True
single 0.019s, 4 threads 0.027s
edge sizes 0, 1, 7 with 16 threads: ok
missing source -> FileNotFoundError, dst untouched: ok
src == dst refused, source intact: ok
3-byte short reads and writes: checksum match
worker error surfaced: short file: wanted 33 at 0, got 0
failing worker: disk error at 0
cancel: healthy workers did 27 of 300 chunks
test files deleted
```

Note the honest result: the 4-thread copy is not faster here. The file sits in the OS page cache and Python's GIL is released only inside the system calls. Do not promise speed-up. Say: "it helps when the disk or network is the slow part; I would measure."

## 12. Time and space complexity

- Compute: O(size) bytes moved in total, split over N threads. Python overhead per chunk: O(size / chunk).
- Waiting: time is spent in I/O (disk, network). More threads help only up to the device's parallelism.
- Space: O(N × chunk) memory, since each thread holds one chunk. 4 × 1 MiB here. The file is never loaded whole.

## 13. 45-minute plan

| Minutes | Do |
|---|---|
| 0-5 | Repeat the prompt, ask the clarifying questions. |
| 5-10 | Say brute force. Write `copy_single`. |
| 10-15 | Explain `pread`/`pwrite` vs `lseek`. Say short reads. |
| 15-30 | Write `split_ranges`, workers, join, error list. |
| 30-37 | Run the test, show checksum. |
| 37-45 | Follow-ups: fsync, scale, errors, shutdown. |

## 14. Follow-ups with spoken answers

- **Scale (100 GB, network)?** "I keep the chunk size fixed, so memory stays flat. I use more, smaller ranges than threads, so a slow range does not hold the others. I would also skip the copy of ranges already done, using a small progress file."
- **Memory limit?** "Memory is threads × chunk. I lower either one."
- **Exceptions?** "Each worker catches everything and stores it. Main joins all, then raises the first. I do not leave half-done threads running."
- **Timeouts?** "A plain `pread` cannot be timed out from Python. I would use a deadline check between chunks and stop early."
- **Shutdown / cancel?** "A shared `stop` flag that workers check between chunks. Join all." This is in the code and has a test (see Tests).
- **Fairness?** "Not a concern: ranges are fixed. For uneven speed, use a shared 'next chunk' counter behind a lock, so fast threads take more."
- **Crash safety?** "The code writes to `dst.tmp`, does `fsync`, then `os.rename` to `dst`. The rename is atomic on the same file system, so readers see the old file or the new one. For a power cut I would also `fsync` the directory." [GUESS about the exact directory-fsync need on every file system; ask or check.]
- **How does the real `cp` do it?** "It can ask the kernel to copy, so the bytes never enter user space. Linux has `copy_file_range`, and `sendfile` is the older call." On this Mac `hasattr(os, 'sendfile')` is `True` and `hasattr(os, 'copy_file_range')` is `False` (I checked). [GUESS: the Linux-only claim and which kernel version added it; I did not read the Python `os` docs.]

## 15. Common mistakes

- Using `lseek` + `read` on a shared fd.
- Ignoring short reads and short writes.
- Forgetting the last range's remainder (file size not divisible by N).
- Opening `dst` with `O_TRUNC` when `src` is the same file: the source is gone.
- Writing straight into `dst`: after an error the user has a half-written file under the real name.
- Letting the other workers copy to the end after one has failed.
- Calling `fsync` per chunk (slow) or never.
- Starting threads but not joining. Or losing worker exceptions.
- Reading the whole file into memory.

## 16. Say it like this

"First I do the simple version: a loop that reads a chunk and writes it. It is correct, but it uses one thread. To go parallel, I cut the file into N ranges. Each thread copies its own range with `pread` and `pwrite`. These calls take the offset, so threads share no file position. A call can return fewer bytes than I asked, so I loop until the chunk is done. If a worker fails, it saves the error under a lock and sets a stop flag, so the others stop at the next chunk. I write into a temp file. The main thread joins every thread, then calls `fsync` once, then renames the temp file to `dst`. If there was an error, it deletes the temp file and raises the error. I tested it with a 50 MB file and a checksum. On my machine it was not faster, because the file was in the page cache. It helps when the disk or network is the slow part."

## Sources

- OSTEP, file API chapter, `file-intro.pdf`, opened: https://pages.cs.wisc.edu/~remzi/OSTEP/file-intro.pdf (the `lseek` aside: it changes a variable in the OS, it does not do a disk seek; each open file has its own offset).
- Python `os.pread`/`os.pwrite` behaviour: tested on this Mac; short-read handling is standard POSIX behaviour [GUESS: not checked against the POSIX text].
