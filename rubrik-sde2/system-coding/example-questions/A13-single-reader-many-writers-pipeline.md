# A13: One reader, several writers: source to sink

Family: exclusion and reader-writer, but this one is a pipeline (producer and consumers). Language: Python 3.12. The pack lists it as A13: "Single reader, several writers, source to sink data movement." (section 4). It gives no more detail, so the design choices below are mine and I mark them. [GUESS]

Related files: [A05 bounded queue and thread pool](A05-bounded-queue-and-thread-pool.md) (the same bounded buffer, more complete), [A11 parallel file copy with pread/pwrite](A11-parallel-file-copy-pread-pwrite.md) (many threads read and write by offset), [A12](A12-file-read-write-at-offset.md). Lessons: [05-condition-variables](../lessons/2-concurrency/05-condition-variables.md) (producer/consumer), [12-thread-pools-and-shutdown](../lessons/2-concurrency/12-thread-pools-and-shutdown.md), [09-python-file-io-pread-pwrite-mmap](../lessons/3-persistence/09-python-file-io-pread-pwrite-mmap.md).

## 1. The prompt

> One thread reads data from a source. Several threads write that data to a sink. Move all of it. The reader must not run far ahead of the writers (backpressure). When the source ends, or when something fails, shut down cleanly.

My reading: the source is a file read in chunks. The sink is a file, and each chunk is written at its own offset with `os.pwrite`. That way the writers can work in any order and the output is still in the right order. If the sink were a socket or a log, order would matter, and I would need a sequence number and a reorder step. (Say this out loud to the interviewer.)

## 2. What the interviewer tests

| They watch for | Why |
|---|---|
| A bounded buffer between reader and writers | Backpressure. Without a limit, memory grows. |
| Waiting in `while`, `notify_all` | Basics. |
| Shutdown: normal end (drain) and error end (abort) are different | Maturity. |
| An error in one thread stops all threads and joins them | No leaked threads. |
| Partial writes: `os.pwrite` may write less than asked | Real file I/O knowledge. |
| Ordering: how is the output kept correct with many writers? | The design question. |

## 3. Clarifying questions to ask (with default answers)

| Question | Default |
|---|---|
| Which classes may I use? Is `queue.Queue` allowed? | No. `Thread`, `Lock`, `Condition`, `deque` only. I build the buffer. |
| What are the source and sink? | A file path to a file path. |
| Must output order match input order? | Yes. I write each chunk at its offset with `os.pwrite`. |
| What if the sink is a stream with no offset? | Then I need sequence numbers and a reorder buffer, or just one writer. |
| How many chunks may wait? | A fixed number (default 8). |
| Do the writers write different chunks of one stream, or do they update one shared value? | Different chunks of one stream (a producer and consumers pipeline). If they update one shared value, it is a reader-writer problem: see [A04](A04-reader-writer-lock.md). I would ask, because the pack line allows both readings. [GUESS] |
| What if a writer fails? | Stop everything, join all threads, raise the first error. Delete the partly written destination file. |
| What if the reader fails? | Same. |
| Can it be cancelled? | `abort` is the same path as an error. |

## 4. Assumptions

- Reading is sequential and fast compared with writing. The reader is one thread because one file read position is shared. `[GUESS]` This matches the prompt "single reader".
- `os.pwrite` is safe to call from many threads on the same file descriptor because each call carries its own offset and does not move a shared file position.
- The GIL does not make multi-step updates atomic. All buffer state is under one lock.

## 5. The API

```python
copy_pipeline(src_path, dst_path, writers=4, chunk=65536, buffer_size=8)
# raises the first error from any thread, after all threads are joined

buf = BoundedBuffer(capacity)
buf.put(item)     # blocks when full. Raises Closed after close() or abort().
buf.get()         # blocks when empty. None when closed and empty, or aborted.
buf.close()       # normal end: writers drain what is left
buf.abort()       # error end: drop the rest, wake everybody now
```

## 6. The single-threaded version

**Brute force.** Read a chunk, write it, repeat. Correct, and uses one thread. It is slow when the sink is slow, because the reader waits for each write.

**Better.** Split the work: one thread reads, others write, and a bounded buffer sits between them. Single-threaded first, so you know what "correct" means:

```python
import os
import tempfile


# Single-threaded version: read a chunk, write it at the same offset.
def copy_single(src_path, dst_path, chunk=65536):
    src = os.open(src_path, os.O_RDONLY)
    dst = os.open(dst_path, os.O_WRONLY | os.O_CREAT | os.O_TRUNC, 0o644)
    try:
        offset = 0
        while True:
            data = os.read(src, chunk)
            if not data:
                break
            os.pwrite(dst, data, offset)
            offset += len(data)
        os.fsync(dst)
    finally:
        os.close(src)
        os.close(dst)


if __name__ == "__main__":
    d = tempfile.mkdtemp()
    src, dst = os.path.join(d, "src.bin"), os.path.join(d, "dst.bin")
    payload = bytes(range(256)) * 1000 + b"tail"
    fd = os.open(src, os.O_WRONLY | os.O_CREAT | os.O_TRUNC, 0o644)
    os.write(fd, payload)
    os.close(fd)
    # Chunk size that does not divide the file size.
    copy_single(src, dst, chunk=1000)
    fd = os.open(dst, os.O_RDONLY)
    got = os.read(fd, len(payload) + 10)
    os.close(fd)
    assert got == payload
    os.remove(src)
    os.remove(dst)
    os.rmdir(d)
    print("single-threaded copy: all asserts passed")
```

Test run:

```text
single-threaded copy: all asserts passed
```

## 7. The thought process to make it thread-safe

1. Picture a kitchen. One cook chops (reader). Four cooks fry (writers). A small tray sits between them (buffer). If the tray is full, the chopper stops. If the tray is empty, the fryers wait.
2. The tray is a `deque` with a capacity, guarded by one Condition.
3. `put` waits while full. `get` waits while empty. Both are `while` loops.
4. **Backpressure** is just `put` blocking when the tray is full. The reader cannot get more than `capacity` chunks ahead.
5. **Two kinds of shutdown.**
   - Normal: the reader reaches the end and calls `close()`. Writers keep taking chunks until the tray is empty, then `get` returns `None` and they exit. (drain)
   - Error: any thread fails. It records the error and calls `abort()`. The tray is cleared and everyone is woken. `get` returns `None` at once, and `put` raises `Closed`. (stop now)
6. Join every thread in `finally`-safe order: start all, join all, then check for errors and raise the first one.
7. Close the file descriptors in `finally`.
8. Order: each item is `(offset, data)`. A writer calls `os.pwrite(fd, data, offset)`. No writer needs to wait for another.
9. Partial writes: `os.pwrite` returns how many bytes it wrote. I loop until the chunk is done.
10. Call `os.fsync` once at the end, after all writers joined, so the data is on disk.

```mermaid
flowchart LR
    S[(source file)] -->|os.read| R[Reader thread]
    R -->|put offset,data| B[[BoundedBuffer cap 8]]
    B -->|get| W1[Writer 1]
    B -->|get| W2[Writer 2]
    B -->|get| W3[Writer 3]
    W1 -->|os.pwrite at offset| K[(sink file)]
    W2 --> K
    W3 --> K
    R -. error .-> A{abort}
    W1 -. error .-> A
    A -.-> B
```

## 8. The thread-safe code

```python
import os
import tempfile
import threading
import time
from collections import deque


# ---------- Single-threaded version ----------
def copy_single(src_path, dst_path, chunk=65536):
    src = os.open(src_path, os.O_RDONLY)
    dst = os.open(dst_path, os.O_WRONLY | os.O_CREAT | os.O_TRUNC, 0o644)
    try:
        offset = 0
        while True:
            data = os.read(src, chunk)
            if not data:
                break
            os.pwrite(dst, data, offset)
            offset += len(data)
        os.fsync(dst)
    finally:
        os.close(src)
        os.close(dst)


# ---------- Thread-safe version ----------
class Closed(Exception):
    pass


class BoundedBuffer:
    """Fixed-size buffer between the reader and the writers.

    One Condition lock guards: _items, _closed, _aborted, high_water.
    put() blocks when full (this is the backpressure).
    get() blocks when empty; returns None when closed and drained, or aborted.
    """

    def __init__(self, capacity):
        self._cond = threading.Condition(threading.Lock())
        self._capacity = capacity
        self._items = deque()
        self._closed = False
        self._aborted = False
        # Most items ever waiting at once (to prove the limit holds).
        self.high_water = 0

    def put(self, item):
        with self._cond:
            while len(self._items) >= self._capacity and not self._closed and not self._aborted:
                self._cond.wait()
            if self._closed or self._aborted:
                raise Closed()
            self._items.append(item)
            self.high_water = max(self.high_water, len(self._items))
            self._cond.notify_all()

    def get(self):
        with self._cond:
            while not self._items and not self._closed and not self._aborted:
                self._cond.wait()
            if self._aborted or not self._items:
                return None
            item = self._items.popleft()
            self._cond.notify_all()
            return item

    # Normal end: no more puts; writers drain what is left.
    def close(self):
        with self._cond:
            self._closed = True
            self._cond.notify_all()

    # Error end: drop the queue, wake everyone now.
    def abort(self):
        with self._cond:
            self._aborted = True
            self._items.clear()
            self._cond.notify_all()


def _pwrite_all(fd, data, offset):
    # os.pwrite may write less than asked; loop until all bytes are written.
    view = memoryview(data)
    while len(view):
        n = os.pwrite(fd, view, offset)
        view = view[n:]
        offset += n


def copy_pipeline(src_path, dst_path, writers=4, chunk=65536, buffer_size=8,
                  write_fn=_pwrite_all, stats=None):
    src = os.open(src_path, os.O_RDONLY)
    dst = os.open(dst_path, os.O_WRONLY | os.O_CREAT | os.O_TRUNC, 0o644)
    buf = BoundedBuffer(buffer_size)
    # First error from any thread. Guarded by err_lock.
    err_lock = threading.Lock()
    errors = []

    def fail(ex):
        with err_lock:
            errors.append(ex)
        buf.abort()

    def reader():
        try:
            offset = 0
            while True:
                data = os.read(src, chunk)
                if not data:
                    break
                buf.put((offset, data))
                offset += len(data)
            buf.close()
        except Closed:
            pass
        except Exception as ex:
            fail(ex)

    def writer():
        try:
            while True:
                item = buf.get()
                if item is None:
                    return
                write_fn(dst, item[1], item[0])
        except Exception as ex:
            fail(ex)

    failed = False
    threads = [threading.Thread(target=reader)]
    threads += [threading.Thread(target=writer) for _ in range(writers)]
    try:
        for t in threads:
            t.start()
        for t in threads:
            t.join()
        if errors:
            failed = True
            raise errors[0]
        os.fsync(dst)
    finally:
        os.close(src)
        os.close(dst)
        # A failed copy must not leave a partial file behind.
        if failed:
            os.unlink(dst_path)
        if stats is not None:
            stats["high_water"] = buf.high_water


# ---------------- tests ----------------
def make_file(path, size):
    # Repeatable pseudo-random bytes (no random module needed).
    data = bytearray(size)
    x = 12345
    for i in range(size):
        x = (x * 1103515245 + 12345) & 0x7FFFFFFF
        data[i] = (x >> 16) & 0xFF
    fd = os.open(path, os.O_WRONLY | os.O_CREAT | os.O_TRUNC, 0o644)
    try:
        os.write(fd, bytes(data))
    finally:
        os.close(fd)


def read_all(path):
    fd = os.open(path, os.O_RDONLY)
    try:
        out = b""
        while True:
            d = os.read(fd, 1 << 20)
            if not d:
                return out
            out += d
    finally:
        os.close(fd)


def main_tests():
    d = tempfile.mkdtemp()
    names = []

    def p(n):
        names.append(os.path.join(d, n))
        return names[-1]
    try:
        # Single-threaded copy matches.
        src = p("src.bin")
        make_file(src, 1000003)
        a = p("a.bin")
        copy_single(src, a)
        assert read_all(a) == read_all(src)
        # Pipeline copy matches, odd size, small chunks.
        b = p("b.bin")
        stats = {}
        copy_pipeline(src, b, writers=4, chunk=4096, buffer_size=8, stats=stats)
        assert read_all(b) == read_all(src)
        assert stats["high_water"] <= 8
        print("copy ok: 1000003 bytes, 4 writers, buffer high-water =", stats["high_water"])
        # Empty file.
        e, e2 = p("e.bin"), p("e2.bin")
        make_file(e, 0)
        copy_pipeline(e, e2)
        assert read_all(e2) == b""
        # Size exactly one chunk, and smaller than a chunk.
        for size in (65536, 10):
            s, t = p("s%d" % size), p("t%d" % size)
            make_file(s, size)
            copy_pipeline(s, t)
            assert read_all(t) == read_all(s)
        # Backpressure: slow writers, buffer of 2, many chunks. Buffer never above 2.
        slow = {"n": 0}
        slow_lock = threading.Lock()

        def slow_write(fd, data, off):
            time.sleep(0.002)
            with slow_lock:
                slow["n"] += 1
            _pwrite_all(fd, data, off)
        c = p("c.bin")
        stats = {}
        copy_pipeline(src, c, writers=2, chunk=8192, buffer_size=2, write_fn=slow_write, stats=stats)
        assert read_all(c) == read_all(src)
        assert stats["high_water"] == 2, stats
        assert slow["n"] == (1000003 + 8191) // 8192
        print("backpressure ok: buffer capacity 2, high-water", stats["high_water"],
              ", chunks written", slow["n"])
        # A writer fails: everything stops, error comes back, no thread left.
        before = threading.active_count()
        calls = {"n": 0}
        lk = threading.Lock()

        def bad_write(fd, data, off):
            with lk:
                calls["n"] += 1
                n = calls["n"]
            if n == 5:
                raise OSError("disk full (simulated)")
            _pwrite_all(fd, data, off)
        f = p("f.bin")
        try:
            copy_pipeline(src, f, writers=3, chunk=4096, buffer_size=4, write_fn=bad_write)
            raise AssertionError("expected OSError")
        except OSError as ex:
            assert "disk full" in str(ex)
        assert threading.active_count() == before, "leaked thread"
        assert not os.path.exists(f), "partial destination file was left behind"
        assert calls["n"] < (1000003 + 4095) // 4096, "kept going after error"
        print("error ok: stopped after", calls["n"], "writes; threads before/after:",
              before, threading.active_count())
        # Missing source file: error, nothing leaked.
        try:
            copy_pipeline(os.path.join(d, "nope"), p("z.bin"))
            raise AssertionError("expected FileNotFoundError")
        except FileNotFoundError:
            pass
        # BoundedBuffer rules.
        bb = BoundedBuffer(1)
        bb.put(1)
        bb.close()
        assert bb.get() == 1 and bb.get() is None
        try:
            bb.put(2)
            raise AssertionError("expected Closed")
        except Closed:
            pass
    finally:
        for n in names:
            if os.path.exists(n):
                os.remove(n)
        os.rmdir(d)


if __name__ == "__main__":
    main_tests()
    print("all asserts passed")
```

## 9. What each lock guards, and why no deadlock or starvation

| Thing | Guarded by | Why |
|---|---|---|
| `_items`, `_closed`, `_aborted`, `high_water` | the buffer's `_cond` | One decision uses them together. |
| `errors` list | `err_lock` | Many threads may fail at the same time. |
| The sink file bytes | nobody (not needed) | Each chunk has its own offset, and chunks never overlap. |
| The source file position | only the reader touches it | One reader. |

**No deadlock.**
- The buffer lock is held for a few lines and never while reading or writing a file.
- `fail()` takes `err_lock` first, releases it, and only then calls `abort()` (which takes the buffer lock). Two locks, but never held together, so there is no lock order problem.
- The reader waits in `put` only for writers to take items. Writers wait in `get` only for the reader to put items or close. If the reader ends, it calls `close()`, which wakes the writers. If the reader fails, `abort()` wakes everyone. So no thread waits forever.

**No starvation.** All writers wait on the same buffer. Any writer may take the next chunk. A slow writer only delays its own chunk. This is not strict FIFO among writers. That does not matter because the output goes to offsets.

## 10. Dry run

Capacity 2, one reader R, writers W1 and W2, a file of 4 chunks (c0..c3).

| Step | Event | Buffer |
|---|---|---|
| 1 | R puts c0 | [c0] |
| 2 | R puts c1 | [c0, c1] (full) |
| 3 | R tries c2: buffer full, R waits (backpressure) | [c0, c1] |
| 4 | W1 gets c0, `notify_all` | [c1] |
| 5 | R wakes, puts c2 | [c1, c2] |
| 6 | W2 gets c1 | [c2] |
| 7 | R puts c3, reaches end of file, calls `close()` | [c2, c3] |
| 8 | W1 writes c0 at offset 0 and gets c2. W2 writes c1 at its offset and gets c3. | [] |
| 9 | Buffer empty and closed: `get` returns `None`. W1, W2 exit. | [] |
| 10 | Main joins R, W1, W2, calls `fsync`, closes files | |

Error path: W2 raises in step 8. `fail()` stores the error and calls `abort()`. R's `put` raises `Closed` and R exits. W1's `get` returns `None` and W1 exits. Main joins all three and raises the stored error.

## 11. Tests

| Test | What it proves |
|---|---|
| Copy 1,000,003 bytes with 4 writers, chunk 4096 | Content is identical (odd size, many chunks, out-of-order writes). |
| Empty file; file smaller than one chunk; file exactly one chunk | Edge cases. |
| Buffer high-water | The buffer never holds more than `buffer_size` chunks. |
| Backpressure: 2 slow writers, capacity 2 | High-water is exactly 2 (the reader did reach the limit and was held back). All 123 chunks written. |
| Writer fails on its 5th write | The error comes out, the copy stops early, `threading.active_count()` is the same before and after (no leaked thread). |
| Missing source file | `FileNotFoundError`, nothing left running. |
| `BoundedBuffer` after `close()` | `get` drains the item, then returns `None`; `put` raises `Closed`. |

The stress part is the 1 MB copy with 4 writers: 245 chunks of 4096 bytes written in parallel, then a byte-for-byte compare.

Test run (real output, Python 3.12.9, 60 second limit, 10 of 10 runs passed):

```text
copy ok: 1000003 bytes, 4 writers, buffer high-water = 8
backpressure ok: buffer capacity 2, high-water 2 , chunks written 123
error ok: stopped after 5 writes; threads before/after: 1 1
all asserts passed
```

- **Partial file:** after the failed copy the destination file does not exist (`os.unlink` in the error path).

Honest limits:
- The test files live in a temporary folder and are removed with `os.remove` and `os.rmdir`.
- `os.read` on a regular file cannot be interrupted. If the source were a socket that blocks, `abort()` could not wake the reader. I would then use a read timeout.
- I did not test a full disk. The failure is simulated by raising `OSError` in the write function.

## 12. Time and space complexity

Let N be the file size and C the chunk size, so there are N/C chunks, and W writers.

| Part | Compute | Waiting |
|---|---|---|
| Reader | O(N) bytes read, O(N/C) buffer calls | Blocks when the buffer is full. |
| Writers | O(N) bytes written in total, split over W threads | Block when the buffer is empty. |
| Buffer ops | O(1) each, plus `notify_all` waking up to W + 1 threads | |
| Space | O(capacity x C) bytes in the buffer, plus O(1) per thread | |

Python note: the Python `threading` docs say that in CPython only one thread runs Python code at a time because of the GIL, and that threads are still a good fit for I/O-bound tasks such as file operations ([threading docs](https://docs.python.org/3/library/threading.html)). The page I opened does not say "the GIL is released during a file write" in those words, so I do not claim that sentence. [GUESS] the writers overlap their waits on the disk. I did not measure any speed up.

## 13. How to present it in a 45-minute round

| Minute | What to do |
|---|---|
| 0-5 | Clarify: source and sink, ordering, which classes are allowed. Say your reading (file to file with offsets). |
| 5-10 | Brute force (read, write, repeat). Say why it is slow. Draw the kitchen picture. |
| 10-22 | Write `BoundedBuffer` with `put`, `get`, `close`, `abort`. |
| 22-32 | Write reader, writers, `copy_pipeline` with error handling and joins. |
| 32-36 | Dry run, including the error path. |
| 36-43 | Tests: content equal, backpressure, writer failure, no leaked threads. Run. |
| 43-45 | Complexity. Offer: ordered sink with sequence numbers, timeouts. |

## 14. Follow-ups, with spoken answers

**Q: What is backpressure and how do you get it?**
"The buffer has a fixed size. When it is full, `put` blocks, so the reader stops. Memory use is bounded by capacity times chunk size."

**Q: What if the sink must be written in order (a socket or a log)?**
"I give each chunk a sequence number. Writers cannot write in parallel then. Either one writer writes in order, or I keep a small reorder map: a writer waits until the next number is its own. I would say the buffer must also be bounded by number."

**Q: What if the sink is a stream, and I need a real ordered sink?** (code: section 14A)
"Each chunk gets a sequence number from the reader. The writers still take chunks from the same bounded buffer. A writer calls `sink.write(seq, data)`. It waits in a `while` loop until `seq` equals `next`. Then it writes, adds one to `next` and calls `notify_all`."

**Q: What if a writer throws?**
"It records the error and calls `abort()`. The buffer is cleared and everyone wakes. The reader's `put` raises, the other writers get `None`. Main joins everyone and raises the first error."

**Q: Normal shutdown versus abort?**
"Close lets writers finish the queued chunks. Abort drops the queued chunks. I need both."

**Q: Timeouts?**
"`Condition.wait(remaining)` with a deadline from `time.monotonic()`. On timeout, `put` or `get` return a failure, and the caller decides. If the sink is stuck, main can call `abort()` after a deadline. I cannot kill a thread stuck inside a system call. I would use timeouts on the file or socket."

**Q: Memory limits?**
"The buffer holds at most `buffer_size` chunks, so at most about 8 x 64 KB = 512 KB here. Plus one chunk in each thread."

**Q: How many writers?**
"It depends on the sink. For a local disk, a few. For a network sink, more. I would measure. I do not have numbers for this exercise." [GUESS]

**Q: Scale to many files?**
"Use a pool of these pipelines, or share a pool of writers with a buffer per file. See [A05](A05-bounded-queue-and-thread-pool.md)."

**Q: Fairness among writers?**
"Not needed here. Any writer may take any chunk."

**Q: Why not many readers too?**
"That is [A11](A11-parallel-file-copy-pread-pwrite.md): each thread owns a byte range and uses `os.pread` and `os.pwrite`. The prompt here says one reader."

## 14A. The ordered sink (a stream, a socket or a log)

When the sink has no offsets, chunks must be written in order. The pipeline keeps the same shape: one reader, a bounded buffer, several writers. Two things change.

1. The reader gives every chunk a sequence number 0, 1, 2, and so on.
2. `OrderedSink.write(seq, data)` makes a writer wait until `seq` is the next number. Then the writer does the real write, adds one to `next`, and wakes the others.

```mermaid
flowchart LR
    R[Reader] -->|seq 0,1,2...| B[[BoundedBuffer]]
    B --> W1[Writer 1]
    B --> W2[Writer 2]
    W1 -->|write seq 3| G[OrderedSink: next=2]
    W2 -->|write seq 2| G
    G -->|in order only| S[(stream)]
```

What each lock guards: the buffer's Condition guards the buffer. The sink's Condition guards `_next`, `_aborted` and the wait counter. The real write runs **outside** the lock. That is safe because only the writer whose `seq` equals `_next` can reach it, and `_next` moves only after that write is done. The two locks are never held together.

Why there is no deadlock: the buffer gives chunks out oldest first. So the smallest unwritten number is always held by a writer that is running (not waiting). That writer writes, advances `_next`, and wakes the one that waits for it. The buffer limit counts chunks, so a writer holding chunk N+1 cannot block the writer that holds N.

Costs: the real writes happen one at a time, so more writers help only when the work before the write is slow (for example, compressing the chunk). A slow chunk N holds back every later chunk, and the buffer fills up. That is backpressure working as intended.

Errors: if the real write raises, `abort()` wakes every writer that waits for its turn. They raise `Closed` and exit. Main joins all threads and raises the first error.

```python
import threading
import time
from collections import deque


class Closed(Exception):
    pass


# ---------- Single-threaded version: read in order, write in order ----------
def move_single(source, sink_write, chunk):
    for off in range(0, len(source), chunk):
        sink_write(source[off:off + chunk])


# ---------- Thread-safe version ----------
class BoundedBuffer:
    """Fixed-size buffer. One Condition lock guards: _items, _closed, _aborted, high_water.
    put blocks when full (backpressure). get blocks when empty.
    """

    def __init__(self, capacity):
        self._cond = threading.Condition(threading.Lock())
        self._capacity = capacity
        self._items = deque()
        self._closed = False
        self._aborted = False
        # Most items ever waiting at once.
        self.high_water = 0

    def put(self, item):
        with self._cond:
            while len(self._items) >= self._capacity and not self._closed and not self._aborted:
                self._cond.wait()
            if self._closed or self._aborted:
                raise Closed()
            self._items.append(item)
            self.high_water = max(self.high_water, len(self._items))
            self._cond.notify_all()

    # Oldest item first. This FIFO order is what makes the ordered sink safe.
    def get(self):
        with self._cond:
            while not self._items and not self._closed and not self._aborted:
                self._cond.wait()
            if self._aborted or not self._items:
                return None
            item = self._items.popleft()
            self._cond.notify_all()
            return item

    def close(self):
        with self._cond:
            self._closed = True
            self._cond.notify_all()

    def abort(self):
        with self._cond:
            self._aborted = True
            self._items.clear()
            self._cond.notify_all()


class OrderedSink:
    """Lets many writers call write(seq, data) in any order.
    The real write function runs strictly in order: 0, 1, 2, ...

    One Condition lock guards: _next, _aborted, waits.
    The real write runs OUTSIDE the lock. It is safe because only the writer
    whose seq equals _next may run it, and _next moves only after it is done.
    """

    def __init__(self, write_fn):
        self._cond = threading.Condition(threading.Lock())
        self._write_fn = write_fn
        # The sequence number that may be written now.
        self._next = 0
        self._aborted = False
        # How many times a writer had to wait for its turn (to show the rule is used).
        self.waits = 0

    def write(self, seq, data):
        with self._cond:
            while seq != self._next and not self._aborted:
                self.waits += 1
                self._cond.wait()
            if self._aborted:
                raise Closed()
        # It is our turn. Nobody else can pass, so no lock is needed here.
        try:
            self._write_fn(data)
        except BaseException:
            self.abort()
            raise
        with self._cond:
            self._next += 1
            self._cond.notify_all()

    def abort(self):
        with self._cond:
            self._aborted = True
            self._cond.notify_all()

    def next_seq(self):
        with self._cond:
            return self._next


def move_ordered(source, sink_write, writers=4, chunk=100, buffer_size=4, stats=None,
                 before_write=None):
    """Move `source` (bytes) to `sink_write(data)` with several writers, in order.
    before_write(seq) is a test hook: it runs in the writer before it asks for its turn.
    """
    buf = BoundedBuffer(buffer_size)
    sink = OrderedSink(sink_write)
    err_lock = threading.Lock()
    errors = []

    def fail(ex):
        with err_lock:
            errors.append(ex)
        # Wake everybody: buffer waiters and writers waiting for their turn.
        buf.abort()
        sink.abort()

    def reader():
        try:
            seq = 0
            for off in range(0, len(source), chunk):
                buf.put((seq, source[off:off + chunk]))
                seq += 1
            buf.close()
        except Closed:
            pass
        except Exception as ex:
            fail(ex)

    def writer():
        try:
            while True:
                item = buf.get()
                if item is None:
                    return
                if before_write is not None:
                    before_write(item[0])
                sink.write(item[0], item[1])
        except Closed:
            pass
        except Exception as ex:
            fail(ex)

    threads = [threading.Thread(target=reader)]
    threads += [threading.Thread(target=writer) for _ in range(writers)]
    for t in threads:
        t.start()
    for t in threads:
        t.join()
    if stats is not None:
        stats["high_water"] = buf.high_water
        stats["waits"] = sink.waits
    if errors:
        raise errors[0]


# ---------------- tests ----------------
def make_data(size):
    # Repeatable bytes that differ at every position (no random module).
    out = bytearray(size)
    x = 7
    for i in range(size):
        x = (x * 1103515245 + 12345) & 0x7FFFFFFF
        out[i] = (x >> 16) & 0xFF
    return bytes(out)


def main_tests():
    # Single-threaded version.
    data = make_data(1003)
    got = []
    move_single(data, got.append, 100)
    assert b"".join(got) == data and len(got) == 11

    # Many writers. Early chunks are slow, so later chunks reach the gate first.
    out = []

    def write_one(data):
        out.append(data)

    def delay(seq):
        time.sleep(0.002 * max(0, 6 - seq % 7))
    stats = {}
    data = make_data(7001)
    move_ordered(data, write_one, writers=4, chunk=100, buffer_size=4, stats=stats,
                 before_write=delay)
    assert b"".join(out) == data, "bytes differ or are out of order"
    assert len(out) == 71
    assert stats["high_water"] <= 4, stats
    assert stats["waits"] > 0, "no writer ever waited for its turn: the test proves nothing"
    print("ordered ok: 71 chunks, 4 writers, buffer high-water=%d, writer waits for turn=%d"
          % (stats["high_water"], stats["waits"]))

    # Edge cases: empty source, one chunk, one writer.
    for size, w in ((0, 4), (50, 4), (1000, 1)):
        d = make_data(size)
        out = []
        move_ordered(d, out.append, writers=w, chunk=100)
        assert b"".join(out) == d

    # The sink fails on chunk 5: all threads stop, error comes out, none leaked.
    before = threading.active_count()
    seen = []

    def bad(data):
        seen.append(data)
        if len(seen) == 5:
            raise OSError("sink broke (simulated)")
    try:
        move_ordered(make_data(5000), bad, writers=4, chunk=50, buffer_size=4)
        raise AssertionError("expected OSError")
    except OSError as ex:
        assert "sink broke" in str(ex)
    assert threading.active_count() == before, "leaked thread"
    assert len(seen) == 5, len(seen)
    print("error ok: sink stopped after", len(seen), "writes, no thread left")

    # OrderedSink alone: seq 2 must wait for seq 0 and 1.
    order = []
    s = OrderedSink(order.append)
    t = threading.Thread(target=lambda: s.write(2, "c"))
    t.start()
    end = time.monotonic() + 5
    while s.waits == 0:
        assert time.monotonic() < end
        time.sleep(0.001)
    assert order == []
    s.write(0, "a")
    s.write(1, "b")
    t.join(5)
    assert not t.is_alive() and order == ["a", "b", "c"] and s.next_seq() == 3


if __name__ == "__main__":
    main_tests()
    print("all asserts passed")
```

Test run:

```text
ordered ok: 71 chunks, 4 writers, buffer high-water=4, writer waits for turn=76
error ok: sink stopped after 5 writes, no thread left
all asserts passed
```

What the tests guard:

| Test | Rule it guards |
|---|---|
| 71 chunks, 4 writers, early chunks slow | Bytes come out equal to the source, so the order is right. `waits > 0` proves writers really had to wait for their turn. Buffer high-water is at most 4. |
| Empty source, one chunk, one writer | Edge cases. |
| Sink raises on write 5 | The error comes out, the sink stops at 5 writes, no thread leaks. |
| `OrderedSink` alone | `seq` 2 waits until 0 and 1 are written. |

Break test: I changed the wait loop in `OrderedSink.write` to `while False:` (no waiting for the turn). The test failed with "bytes differ or are out of order".

## 15. Common mistakes

| Mistake | What goes wrong |
|---|---|
| Unbounded buffer | The reader outruns the writers. Memory grows. |
| Using `if` before `wait` | A woken thread takes from an empty buffer. |
| Only `close()` on error | Writers keep draining queued chunks after a failure, and the reader may still wait in `put`. |
| Not joining threads before raising | Leaked threads. |
| Reader dies without closing the buffer | Writers wait forever. |
| Assuming `os.pwrite` writes everything | Short writes lose data. Loop. |
| Leaving the half-copied destination file after an error | The next program reads garbage. Delete it in the error path. |
| Writing with `os.write` from many threads | They share one file position. Chunks overwrite each other. Use `pwrite`. |
| No `fsync` and no mention of it | Data may not be on disk when the function returns. |
| Closing file descriptors while writers still run | Writes fail or hit another file. |
| Taking the error lock inside the buffer lock | A lock-order trap. Take one, release, take the other. |

## 16. "Say it like this"

"I read the prompt like this: one thread reads a file in chunks, several threads write the chunks to another file, and the memory stays bounded.

I ask which classes I may use. I will build my own buffer from a deque, a Lock and a Condition.

The single-threaded version is a loop: read a chunk, write it at its offset. It is correct but the reader waits for every write.

For the threaded version I put a bounded buffer between them. Put waits while the buffer is full. That is the backpressure. Get waits while the buffer is empty. Each chunk carries its offset, and writers use pwrite, so they can work in any order and the file is still right. pwrite can write less than I asked, so I loop.

There are two ways to stop. When the source ends, the reader calls close. Writers drain what is left and exit. When anything fails, the thread stores the error and calls abort. That clears the buffer and wakes everybody. Then main joins every thread, closes the files, and raises the first error.

The buffer lock is held for a few lines and never while doing file I/O. The error lock and the buffer lock are never held together. So there is no deadlock.

I will test with a one-megabyte file and four writers, compare the bytes, test the backpressure limit, and test a writer that fails."

---

Sources used: the pack (section 4 row A13); the Python handoff (a lead for producer-consumer drills; I did not copy code from it); OSTEP chapter 30 (threads-cv.pdf: producer/consumer, `while` loops, Mesa semantics). For `os.pread`, `os.pwrite` and `os.fsync` I relied on my own run of the code on Python 3.12.9, not on the Python docs page (I did not open it).
