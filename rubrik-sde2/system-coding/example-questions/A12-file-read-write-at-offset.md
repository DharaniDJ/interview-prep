# A12. File read and write at an offset, then multithreading

Source: System Coding bank, item A12 in the SDE2 research pack (section 4). Related: [A11](A11-parallel-file-copy-pread-pwrite.md), [lesson 09](../lessons/3-persistence/09-python-file-io-pread-pwrite-mmap.md), [index](00-index.md).

## 1. The prompt

"Write a class with `read_at(offset, n)` and `write_at(offset, data)` on a file. Now make it work with many threads."

## 2. What the interviewer tests

- You know the file position is one shared number per open file, so `lseek` + `read` is two steps and can be split by another thread.
- You know `pread`/`pwrite` fix this.
- You handle EOF, holes, short reads, bad input.
- In the follow-up: you can say what is still unsafe. Two writers on **overlapping** ranges can mix their bytes. You propose a byte-range lock.

## 3. Clarifying questions (with default answers)

| Question | Default |
|---|---|
| Can writes go past the end? | Yes. The gap reads as zero bytes (a "hole"). |
| What does a read past EOF return? | Fewer bytes, or empty bytes. Like `read()`. |
| Must a reader never see half of a write? | In the thread-safe version, yes. |
| Same process only, or many processes? | Same process. (Many processes need file locks like `fcntl`. Out of scope.) |
| Allowed classes? | `threading.Lock` and `Condition` only. Ask. |

## 4. Assumptions

Regular local file, POSIX. Offsets are non-negative ints.

## 5. API

```
read_at(off, n) -> bytes
write_at(off, data) -> int          # bytes written
safe_read_at / safe_write_at        # same, with a byte-range lock (readers share, writers are exclusive)
sync(), close()
```

## 6. Single-threaded version

**Brute force:** `os.lseek(fd, off)` then `os.read` / `os.write` (class `SeekFile` in the code). Fine for one thread.

**Better:** `os.pread(fd, n, off)` and `os.pwrite(fd, data, off)`. One call. Offset in the call. Loop on short reads and short writes. This is class `OffsetFile`.

## 7. Thought process to make it thread-safe

1. With `SeekFile`, thread A seeks to 100, thread B seeks to 500, thread A reads and gets bytes from 500. That is the race. The GIL does not help: each call is separate, and "seek then read" is two calls. **I measured it:** 8 threads, each reading only its own block of one shared fd, got 3,721 wrong reads out of 16,000 in the run below (1,485 in an earlier run of mine; the review measured 958 to 2,616; the number changes every run). The same test with `pread` gives 0.
2. `pread`/`pwrite` remove that race. Two threads on **different** ranges are safe with no lock.
3. Two threads on the **same** range: one `pwrite` of a big buffer may be split by the kernel into several steps (short writes, my loop). A reader in between can see half old, half new. [GUESS: POSIX does not promise whole-write visibility for large writes, but I did not read the text.] **On this Mac I saw no torn read without the lock** (a review run: 4 writers and 4 readers on 64 KiB, 3 runs, 0 torn). So my lock test passes with or without the lock. The lock is for safety, not proven by that test. Lock check 1 below proves the lock itself works.
4. Fix: a byte-range lock. A thread may enter only if its range overlaps no range now in use. Wait on a `Condition`, in a `while` loop.
5. Readers do not change bytes, so two readers may share a range. A writer must be alone. Each held range is `(lo, hi, shared)`. Two ranges conflict if they overlap and at least one is not shared.
6. An empty range (`n = 0`) overlaps nothing. It returns at once and registers nothing.

Real-life picture: a shared whiteboard. You may write in different corners together. If two people want the same corner, one waits.

## 8. Code (thread-safe Python)

```python
import os
import tempfile
import threading
import time


class SeekFile:
    # Brute force: lseek then read/write. The file offset is ONE shared number per open fd.
    # Two threads can interleave seek and read, so this is NOT thread-safe without a lock.
    def __init__(self, path):
        self.fd = os.open(path, os.O_RDWR | os.O_CREAT, 0o644)

    def read_at(self, off, n):
        os.lseek(self.fd, off, os.SEEK_SET)
        return os.read(self.fd, n)

    def write_at(self, off, data):
        os.lseek(self.fd, off, os.SEEK_SET)
        os.write(self.fd, data)

    def close(self):
        os.close(self.fd)


class RangeLocks:
    # Guards: the list `held` of (lo, hi, shared) ranges in use. One Condition (with its Lock).
    # A caller waits while its range overlaps a held range, unless both sides are shared (readers).
    def __init__(self):
        self.cond = threading.Condition(threading.Lock())
        self.held = []

    def hold(self, lo, hi, shared=False):
        return _Hold(self, lo, hi, shared)


class _Hold:
    def __init__(self, rl, lo, hi, shared):
        self.rl = rl
        self.r = (lo, hi, shared)

    def __enter__(self):
        rl = self.rl
        lo, hi, shared = self.r
        # An empty range overlaps nothing. Return at once and register nothing.
        if lo >= hi:
            return
        with rl.cond:
            # Wait in a loop: another thread may take the range between notify and wake-up.
            while any(lo < h and l < hi and not (shared and s) for (l, h, s) in rl.held):
                rl.cond.wait()
            rl.held.append(self.r)

    def __exit__(self, *exc):
        if self.r[0] >= self.r[1]:
            return
        with self.rl.cond:
            self.rl.held.remove(self.r)
            # notify_all: waiters wait for different ranges, so wake all and let them re-check.
            self.rl.cond.notify_all()


class OffsetFile:
    # Better: pread/pwrite carry the offset in the call. No shared offset, no seek race.
    def __init__(self, path):
        self.fd = os.open(path, os.O_RDWR | os.O_CREAT, 0o644)
        self.ranges = RangeLocks()

    def read_at(self, off, n):
        if off < 0 or n < 0:
            raise ValueError("negative offset or size")
        parts = []
        got = 0
        while got < n:
            b = os.pread(self.fd, n - got, off + got)
            if not b:
                # EOF: return fewer bytes, like read().
                break
            parts.append(b)
            got += len(b)
        return b"".join(parts)

    def write_at(self, off, data):
        if off < 0:
            raise ValueError("negative offset")
        view = memoryview(data)
        done = 0
        while done < len(view):
            done += os.pwrite(self.fd, view[done:], off + done)
        return done

    # Thread-safe versions: hold a byte-range lock so overlapping calls do not mix.
    # Readers share a range with other readers. Writers are exclusive.
    def safe_read_at(self, off, n):
        with self.ranges.hold(off, off + n, shared=True):
            return self.read_at(off, n)

    def safe_write_at(self, off, data):
        with self.ranges.hold(off, off + len(data)):
            return self.write_at(off, data)

    def sync(self):
        os.fsync(self.fd)

    def close(self):
        os.close(self.fd)


if __name__ == "__main__":
    d = tempfile.mkdtemp(dir=os.environ.get("KIROCREW_SCRATCH"))
    p = os.path.join(d, "f.bin")
    N, B = 8, 4096
    # Race demo: lseek + read on ONE shared fd. Each thread reads only its own block.
    # Block i holds the byte i+1, so any wrong byte means another thread moved the offset.
    sf = SeekFile(p)
    for i in range(N):
        sf.write_at(i * B, bytes([i + 1]) * B)
    wrong = []
    # wrong_lock guards: wrong
    wrong_lock = threading.Lock()

    def seek_reader(i):
        bad = 0
        for _ in range(2000):
            if sf.read_at(i * B, B) != bytes([i + 1]) * B:
                bad += 1
        with wrong_lock:
            wrong.append(bad)

    ts = [threading.Thread(target=seek_reader, args=(i,)) for i in range(N)]
    [t.start() for t in ts]
    [t.join() for t in ts]
    # Not asserted: the count changes from run to run. A correct class would give 0.
    print("SeekFile (lseek + read), 8 threads, own blocks only: wrong reads =", sum(wrong), "of", N * 2000)
    sf.close()
    os.remove(p)
    # Same test with pread: no shared offset, so no wrong reads and no lock needed.
    f = OffsetFile(p)
    for i in range(N):
        f.write_at(i * B, bytes([i + 1]) * B)
    wrong = []
    ts = [threading.Thread(target=lambda i=i: wrong.append(sum(
        f.read_at(i * B, B) != bytes([i + 1]) * B for _ in range(2000)))) for i in range(N)]
    [t.start() for t in ts]
    [t.join() for t in ts]
    assert sum(wrong) == 0
    print("OffsetFile (pread), same test: wrong reads = 0")
    f.close()
    os.remove(p)
    f = OffsetFile(p)
    # Ordering / basics.
    f.write_at(10, b"hello")
    assert f.read_at(10, 5) == b"hello"
    # A hole reads as zeros.
    assert f.read_at(0, 10) == b"\x00" * 10
    # Short read at EOF.
    assert f.read_at(12, 100) == b"llo"
    # Past EOF.
    assert f.read_at(1000, 4) == b""
    f.write_at(12, b"LP")
    assert f.read_at(10, 5) == b"heLPo"
    # Zero-size calls.
    assert f.read_at(3, 0) == b"" and f.write_at(3, b"") == 0
    try:
        f.read_at(-1, 1)
        raise SystemExit("expected ValueError")
    except ValueError:
        pass
    print("basic offset read/write: ok")
    # Lock check 1: an overlapping writer must wait. A flag list shows when B got in.
    entered = []
    rl = f.ranges
    done = []

    def second():
        with rl.hold(5, 15):
            entered.append(1)

    with rl.hold(0, 10):
        t = threading.Thread(target=second)
        t.start()
        time.sleep(0.05)
        assert entered == [], "B entered while A held an overlapping range"
        # A disjoint range does not wait. Empty range returns at once.
        with rl.hold(20, 30):
            with rl.hold(7, 7):
                pass
    t.join()
    assert entered == [1] and rl.held == []
    # Lock check 2: two readers share a range. A writer on it must wait for both.
    with rl.hold(0, 10, shared=True):
        with rl.hold(5, 15, shared=True):
            entered.clear()
            t = threading.Thread(target=second)
            t.start()
            time.sleep(0.05)
            assert entered == []
    t.join()
    assert entered == [1] and rl.held == []
    print("range lock: overlap waits, disjoint and empty do not, readers share: ok")
    # Concurrency 1: N threads write their own disjoint blocks. pwrite needs no lock here.

    def w(i):
        f.write_at(i * B, bytes([i + 1]) * B)

    ts = [threading.Thread(target=w, args=(i,)) for i in range(N)]
    [t.start() for t in ts]
    [t.join() for t in ts]
    for i in range(N):
        assert f.read_at(i * B, B) == bytes([i + 1]) * B
    print("8 threads, disjoint blocks: ok")
    # Concurrency 2: overlapping writers + readers on the SAME block with the range lock.
    # Every read must see one writer's bytes only (never a mix).
    bad = []
    # bad_lock guards: bad
    bad_lock = threading.Lock()
    BLK = 1 << 16
    f.write_at(0, b"\x01" * BLK)

    def writer(v):
        for _ in range(200):
            f.safe_write_at(0, bytes([v]) * BLK)

    def reader():
        for _ in range(200):
            b = f.safe_read_at(0, BLK)
            if len(set(b)) != 1:
                with bad_lock:
                    bad.append(1)

    ts = [threading.Thread(target=writer, args=(v,)) for v in (1, 2, 3, 4)]
    ts += [threading.Thread(target=reader) for _ in range(4)]
    [t.start() for t in ts]
    [t.join() for t in ts]
    assert not bad, len(bad)
    assert f.ranges.held == []
    print("4 writers + 4 readers, overlapping, torn reads:", len(bad))
    f.sync()
    f.close()
    os.remove(p)
    os.rmdir(d)
    print("done")
```

## 9. What each lock guards, and why no deadlock or starvation

| Lock | Guards | Notes |
|---|---|---|
| `RangeLocks.cond` (a `Condition` on a `Lock`) | the list `held` of `(lo, hi, shared)` ranges in use | held only for the check and the add/remove, **not** during I/O |

- Each call takes **one** range. A thread never holds one range and waits for another. No hold-and-wait, so **no deadlock**.
- Release is in `__exit__`, so an exception in the I/O still frees the range.
- **Starvation:** `notify_all` plus re-check is not fair. A steady stream of readers could keep a writer waiting forever (shared readers make this worse). Fix if asked: a ticket queue, so older waiters go first. I did not build it and I did not test the starvation: **untested**.

## 10. Dry run

```
held = []
A: hold(0,10)   -> no overlap -> held=[(0,10)]
B: hold(5,15)   -> overlaps (0,10) -> wait
C: hold(20,30)  -> no overlap -> held=[(0,10),(20,30)]
A: release      -> held=[(20,30)], notify_all
B: wakes, re-check, no overlap -> held=[(20,30),(5,15)]
```

Overlap test: `lo < h and l < hi` (half-open ranges, so (0,10) and (10,20) do not overlap).

## 11. Tests

- Race demo: `SeekFile` (lseek + read) on 8 threads, each on its own block. The count of wrong reads is printed, not asserted, because it changes each run. `OffsetFile` (pread) on the same test: 0, asserted.
- Ordering: write at 10, read it back; hole reads as zeros; read past EOF is short or empty; overwrite inside; negative offset raises; `read_at(3, 0)` and `write_at(3, b"")` do nothing.
- Lock check 1: while thread A holds `hold(0, 10)`, thread B `hold(5, 15)` must not enter (a flag list, a 0.05 s wait). A disjoint range and an empty range do not wait. After A leaves, B enters.
- Lock check 2: two readers hold overlapping shared ranges at the same time. A writer on that range waits for both.
- Concurrency 1: 8 threads, each writes its own 4 KiB block. All blocks correct.
- Concurrency 2 (stress): 4 writers and 4 readers hit the **same** 64 KiB block, 200 times each. Every read must be one writer's byte only. Count of torn reads must be 0.

### Test run

```
SeekFile (lseek + read), 8 threads, own blocks only: wrong reads = 3721 of 16000
OffsetFile (pread), same test: wrong reads = 0
basic offset read/write: ok
range lock: overlap waits, disjoint and empty do not, readers share: ok
8 threads, disjoint blocks: ok
4 writers + 4 readers, overlapping, torn reads: 0
done
```

The seek race is shown above with a count. The torn-read race on one block is **not** shown: on this Mac it did not appear, so I do not claim my test proves the lock is needed there.

## 12. Time and space complexity

- Compute: O(n) bytes per call. Range check: O(H) where H is the number of ranges held now (small: at most the number of threads).
- Waiting: a thread waits only if it overlaps. Wait time = time the other holder spends in I/O.
- Space: O(n) for the buffer, O(H) for the lock list.

## 13. 45-minute plan

| Minutes | Do |
|---|---|
| 0-5 | Clarify. |
| 5-12 | `lseek` version. Say why it races. |
| 12-20 | `pread`/`pwrite` version with loops. |
| 20-35 | Follow-up: byte-range lock with Condition. |
| 35-42 | Tests. |
| 42-45 | Follow-ups. |

## 14. Follow-ups with spoken answers

- **Readers in parallel?** "Yes, and the code does it: readers are shared, writers are exclusive. See also [A04](A04-reader-writer-lock.md) for a full reader-writer lock."
- **Scale?** "Many ranges means the O(H) scan costs more. Use a sorted structure by start. For many files, one lock table per file."
- **Memory limits?** "Do not read huge ranges in one call. Read in chunks, as in A11."
- **Exceptions?** "`with` frees the range even on error."
- **Timeouts?** "`cond.wait(timeout)` in a loop with a deadline from `time.monotonic()`."
- **Shutdown?** "Close sets a flag, wakes all, new calls raise. Join the threads. Close the fd last."
- **Fairness?** "Ticket queue as said above."
- **Many processes?** "Then Python locks are not enough. Use OS file locks. [GUESS: `fcntl` on POSIX; I did not test it.]"
- **mmap instead?** "Possible. It hides the I/O but a failed read becomes a signal, not an error. I would stay with `pread`."

## 15. Common mistakes

- Using one fd with `lseek` from many threads.
- Not looping on short reads/writes.
- Holding the range lock condition during I/O (blocks everyone). Here the Condition lock is held only for bookkeeping.
- `if` instead of `while` around `wait`.
- Half-open vs closed range off-by-one.
- Treating `n = 0` as a real range (it would wait for nothing, or block others).

## 16. Say it like this

"The file position is one shared number. If I seek and then read, another thread can move it between my two calls. So I use `pread` and `pwrite`. They take the offset in the call. I loop in case the system returns fewer bytes. Threads on different ranges are now safe with no lock. Two threads on the same range could still mix bytes. So I add a byte-range lock: a list of ranges in use, and a Condition. Readers share a range, writers are alone. A thread waits in a loop while its range overlaps one in the list. It does the I/O outside the lock, then removes its range and wakes the others. I measured the seek race: thousands of wrong reads in one run. My test with four writers and four readers on one block saw no torn read, but on my Mac it also saw none without the lock, so I only claim the lock is safe, not that this test proves it."

## Sources

- OSTEP `file-intro.pdf`, opened: https://pages.cs.wisc.edu/~remzi/OSTEP/file-intro.pdf (lseek only changes an OS variable; it is not a disk seek).
- Rules: `/Users/nvchinta/.kiro/crew/workspace/interview-prep/00-ai-rules.md`.
