# 16. Labs and appendices: what they teach, and a 2-week hands-on plan

**OSTEP chapters and appendices:** Appendix E (A Dialogue on Labs), Appendix F (Laboratory: Tutorial), Appendix G (Laboratory: Systems Projects), Appendix H (Laboratory: xv6 Projects). Also the **ostep-projects** repo and the **ostep-homework** simulators.
Sources I opened: [dialogue-labs.pdf](https://pages.cs.wisc.edu/~remzi/OSTEP/dialogue-labs.pdf), [lab-tutorial.pdf](https://pages.cs.wisc.edu/~remzi/OSTEP/lab-tutorial.pdf), [lab-projects-systems.pdf](https://pages.cs.wisc.edu/~remzi/OSTEP/lab-projects-systems.pdf), [lab-projects-xv6.pdf](https://pages.cs.wisc.edu/~remzi/OSTEP/lab-projects-xv6.pdf), the [ostep-projects README](https://github.com/remzi-arpacidusseau/ostep-projects), [ostep-homework folder list](https://github.com/remzi-arpacidusseau/ostep-homework).
Previous: [15-storage-snapshots-backups-retention](15-storage-snapshots-backups-retention.md). Index: [00-index](00-index.md).

## 1. The idea in plain words

Reading about operating systems is not enough. You learn by **building small pieces**. OSTEP gives you three kinds of practice:

| Kind | Where | Language | What you do |
|---|---|---|---|
| **Homework simulators** | [ostep-homework](https://github.com/remzi-arpacidusseau/ostep-homework), one folder per chapter | Python scripts (I confirmed this for `dist-afs/afs.py` only; see section 5) | Run a simulator, **predict** the answer, then check it with a flag |
| **Systems projects** (Appendix G) | [ostep-projects](https://github.com/remzi-arpacidusseau/ostep-projects), C/Linux | C | Build real utilities, a shell, an allocator, thread-safe code, a web server, a checker |
| **xv6 projects** (Appendix H) | ostep-projects, kernel hacking | C inside the xv6 teaching kernel | Change a real (small) kernel |

The dialogue (App. E) says the first kind (systems programming on Linux in C) "is quite useful to know", and the second kind lets you rewrite parts of a kernel (MIT's xv6, "a port of an old version of UNIX to Intel x86"). It also says a class may do all one, all the other, or a mix, and it is up to the professor.

Honest note for this interview: the projects are in **C**. Dharini's loop is in **Python** (rule from the prep notes). So the plan below keeps the **ideas** and does them in Python where Python can express them, and marks the parts that only make sense in C or in a kernel.

### 1.1 What each appendix and lab teaches

**Appendix E, Dialogue on Labs.** Motivation: do real programming, not just reading.

**Appendix F, Lab Tutorial (C environment on UNIX).** Sections: F.1 a simple C program; F.2 compilation and execution; F.3 useful flags; F.4 linking with libraries; F.5 separate compilation; F.6 Makefiles; F.7 debugging (it teaches `gdb`, with a null-pointer program as the example); F.8 documentation (man pages); F.9 suggested readings. Takeaway: know your tools (gcc, gdb), your libraries, and your docs. Python version of this skill: `python3 -X dev`, `pdb`, `help()`, and reading the docs.

**Appendix G, Systems Projects.** The chapter says a class does about six or seven projects in a 15-week term, about one every two weeks.

| # | Project | What it teaches |
|---|---|---|
| G.1 | Intro (a `sort` variant) | System calls, their error codes, simple data structures |
| G.2 | UNIX shell | Process management; how pipes and redirects work |
| G.3 | Memory-allocation library | `mmap()` for anonymous memory, pointers, a free list; best/worst fit, buddy variants |
| G.4 | Intro to concurrency | POSIX threads; thread-safe list and hash table; coarse-grained versus fine-grained locks, measured |
| G.5 | Concurrent web server | A **fixed-size thread pool** and a **bounded buffer** (producer/consumer) with locks and condition variables |
| G.6 | File system checker | On-disk structures and consistency; pointers, link counts, indirect blocks |
| G.7 | File system defragmenter | On-disk layout and performance |
| G.8 | Concurrent file server | Concurrency + file systems + a bit of networking; a protocol "something like NFS": lookups, reads, writes, stats |

**Appendix H, xv6 Projects.**

| # | Project | What it teaches |
|---|---|---|
| H.1 | Add a system call | How a system call actually happens (e.g. count system calls) |
| H.2 | Processes and scheduling | A lottery or MLFQ scheduler; context switch; exit codes through `wait()` |
| H.3 | Intro to virtual memory | A call that translates a virtual address; null-pointer faults |
| H.4 | Copy-on-write mappings | A light `vfork()` that shares pages until written (this is the **same CoW idea** as lesson [15](15-storage-snapshots-backups-retention.md)) |
| H.5 | Memory mappings | Lazy page-in; an `mmap()` call |
| H.6 | Kernel threads | `clone()`, a small thread library with locks |
| H.7 | Advanced kernel threads | Spin locks, sleeping locks, condition variables |
| H.8 | Extent-based file system | Inodes with (pointer, length) extents |
| H.9 | Fast File System | Block groups, allocation policy, the large-file exception |
| H.10 | Journaling file system | Log dirty blocks first, then update in place; crash points prove recovery |
| H.11 | File system checker | What "consistent" means |

**The ostep-projects repo** (README opened) lists these folders: `initial-utilities`, `initial-reverse`, `initial-kv`, `initial-memcached`, `processes-shell`, `concurrency-webserver`, `concurrency-pzip`, `concurrency-mapreduce`, `concurrency-sort`, `filesystems-checker`, `filesystems-distributed`, `filesystems-distributed-ufs`, `initial-xv6`, `initial-xv6-tracer`, `scheduling-xv6-lottery`, `vm-xv6-intro`, `concurrency-xv6-threads`, plus a `tester` folder with a simple test framework and an `INSTALL-xv6.md`. Several projects come with a `test-*.sh` script. I opened the READMEs of: initial-utilities, processes-shell, concurrency-webserver, concurrency-pzip, concurrency-mapreduce, initial-kv, filesystems-checker, filesystems-distributed, initial-xv6, vm-xv6-intro (first lines only for most). I opened `INSTALL-xv6.md` in this round. Setup in short: (1) `git clone` the `mit-pdos/xv6-public` repo; (2) install the `qemu` x86 emulator (the notes use MacPorts on a Mac: `sudo port install qemu`); (3) install a cross compiler and debugger (`i386-elf-gcc` and `gdb`); (4) from the xv6 folder run `make TOOLPREFIX=i386-elf- qemu-nox`; (5) you see the xv6 shell prompt `$`; quit with `C-a x`. Optional: set `TOOLPREFIX` in the Makefile, and edit it to use one CPU. I did not run any of it.

A few details from those READMEs:

- `initial-utilities`: build `wcat`, `wgrep`, `wzip`, `wunzip` (the README says "wisconsin" versions). Test with `./test-wcat.sh`.
- `initial-kv`: a simple **persistent key-value store** (the README compares it to RocksDB and LevelDB).
- `concurrency-pzip`: a parallel version of the RLE `zip`, to learn pthreads and high performance.
- `concurrency-webserver`: make a working single-threaded web server multi-threaded.
- `filesystems-distributed`: a **UDP-based distributed file server** with a client library; "we provide you with only the bare minimal UDP communication code"; the on-disk image is a **log-structured file system** accessed with `open, read, write, lseek, close, fsync`. This ties lessons 10 to 12 to lessons 07 and 09.
- `filesystems-checker`: read a file system image, check it is consistent.

## 2. Real-life analogy

A **driving class**. The textbook explains the engine (the chapters). The **simulators** are the driving simulator: safe, fast, and you can crash. The **systems projects** are driving on real roads with an instructor. The **xv6 projects** are taking the engine apart on the garage floor.

| Story | Real part |
|---|---|
| Driving simulator | ostep-homework simulators |
| Driving on real roads | Systems projects (C on Linux) |
| Taking the engine apart | xv6 kernel projects |
| Instructor's test drive | `test-*.sh` scripts |

## 3. Diagram

```mermaid
flowchart LR
    R[Read the lesson] --> H[Run the homework simulator: predict first]
    H --> P[Build the small project in Python]
    P --> Q[Solve the matching question file]
    Q --> S[Say it out loud: Say it like this]
```

```
Week 1: tools + processes + memory + threads
Week 2: concurrency in a server + file systems + distributed + mock round
```

## 4. The OSTEP C idea in a few lines

The tutorial's debugging example is a null-pointer dereference (its program takes `p->x` with `p = NULL`). The same bug in the xv6 VM project (H.3) is: "dereferencing null does not fault, because code is loaded at address 0". A short C picture:

```c
struct Data { int x; };
struct Data *p = NULL;
printf("%d\n", p->x);      // crash: you must debug with gdb: run, bt, print p
```

Python version of the lesson: a `None` attribute access gives `AttributeError` with a traceback. Use `python3 -X faulthandler` and `pdb` for the same habit.

## 5. Worked numbers: a 2-week plan with hours

All hours are **my estimate** [GUESS]. Adjust to your own pace. Assume 1.5 to 2 hours per weekday and 3 hours per weekend day, so about 16 hours per week.

**Rule for every day:** run or write something, **predict before you run**, and say the "Say it like this" box out loud once.

### Week 1: tools, processes, memory, threads

| Day | Do | Lesson / question file | Hours |
|---|---|---|---|
| 1 | Skim App. F. Run the demo below (`wzip`/`wunzip` in Python). Do the C `wcat` from `initial-utilities` only if you want C practice | this lesson | 2 |
| 2 | `initial-reverse` and `initial-kv` ideas in Python: a file-backed key-value store with `os.open`, `os.pwrite`, `os.fsync` | [09-python-file-io-pread-pwrite-mmap](09-python-file-io-pread-pwrite-mmap.md), [A12-file-read-write-at-offset](../../example-questions/A12-file-read-write-at-offset.md) | 2 |
| 3 | Shell in Python: `os.fork`, `os.execvp`, `os.waitpid`, `os.dup2`, a pipe. Ideas from `processes-shell` | [02-processes-and-process-api](../1-virtualization/02-processes-and-process-api.md) | 2 |
| 4 | Scheduling simulators: run `cpu-sched` and `cpu-sched-mlfq` from ostep-homework (predict, then `-c`) | [04-cpu-scheduling-basics](../1-virtualization/04-cpu-scheduling-basics.md), [05-mlfq-lottery-stride](../1-virtualization/05-mlfq-lottery-stride.md) | 2 |
| 5 | Allocator: build a free-list allocator over a `bytearray`. Run `vm-freespace` | [10-free-space-management](../1-virtualization/10-free-space-management.md), [A18-thread-safe-memory-allocator](../../example-questions/A18-thread-safe-memory-allocator.md) | 2 |
| 6 | Threads: a thread-safe counter and list with `Thread` and `Lock`; measure coarse vs fine locks. (`pzip` idea: split data, merge results) | [03-locks](../2-concurrency/03-locks.md), [04-lock-based-data-structures](../2-concurrency/04-lock-based-data-structures.md) | 3 |
| 7 | Review and redo any failed day | | 3 |

### Week 2: a server, file systems, distribution, mock round

| Day | Do | Lesson / question file | Hours |
|---|---|---|---|
| 8 | Bounded buffer + fixed thread pool using only `Thread`, `Lock`, `Condition` (the web-server project's core) | [05-condition-variables](../2-concurrency/05-condition-variables.md), [A05-bounded-queue-and-thread-pool](../../example-questions/A05-bounded-queue-and-thread-pool.md) | 2 |
| 9 | Clean shutdown and join every thread | [12-thread-pools-and-shutdown](../2-concurrency/12-thread-pools-and-shutdown.md), [A08-submit-work-block-until-complete](../../example-questions/A08-submit-work-block-until-complete.md) | 2 |
| 10 | File system checker idea: write a small consistency checker for a toy inode table (link counts, bitmaps). Run `file-implementation` and `file-journaling` simulators | [04-file-system-implementation](04-file-system-implementation.md), [06-crash-consistency-fsck-journaling](06-crash-consistency-fsck-journaling.md), [D02-in-memory-file-system](../../example-questions/D02-in-memory-file-system.md) | 2 |
| 11 | Checksums: run `file-integrity` simulators; add checksums to your kv store from day 2 | [08-data-integrity-checksums](08-data-integrity-checksums.md), [15](15-storage-snapshots-backups-retention.md) | 2 |
| 12 | Distributed: run `dist-afs` (`afs.py`), then read `filesystems-distributed`; code the retry + idempotency demo from lesson 10 as a UDP client and server with Python `socket` | [10](10-distributed-systems-basics.md), [11](11-nfs.md), [12](12-afs.md) | 3 |
| 13 | Storage question: do A02 and A17 under a timer (single-threaded first, then thread-safe). Then read [17-large-file-transfer-and-sync](17-large-file-transfer-and-sync.md) | [A02-dependency-graph-with-retention](../../example-questions/A02-dependency-graph-with-retention.md), [A17-snapshot-map](../../example-questions/A17-snapshot-map.md) | 3 |
| 14 | Mock round: pick 2 question files, 45 min each, talk aloud, then read the MCQs in each lesson | [M01-os-and-threading-mcqs](../../example-questions/M01-os-and-threading-mcqs.md), [E01-debug-barber-shop](../../example-questions/E01-debug-barber-shop.md) | 3 |

**xv6 projects.** Optional and last. They need setup (not verified, see section 1.1) and C. If you have time after week 2, the best value for an interview is **H.4 (copy-on-write)** because it matches lesson 15, then **H.10 (journaling)**, then **H.2 (scheduler)**.

**Which simulators exist.** I listed the folders in ostep-homework: `cpu-api, cpu-intro, cpu-sched, cpu-sched-lottery, cpu-sched-mlfq, cpu-sched-multi, dist-afs, dist-nfs, file-devices, file-disks, file-ffs, file-implementation, file-integrity, file-journaling, file-lfs, file-raid, file-ssd, threads-api, threads-bugs, threads-cv, threads-intro, threads-locks, threads-sema, vm-beyondphys, vm-beyondphys-policy, vm-freespace, vm-mechanism, vm-paging, vm-segmentation, vm-smalltables`. I opened the READMEs of `dist-afs` and `dist-nfs` only. `dist-nfs` has just a sample trace and no simulator. I did **not** run `afs.py`.

## 6. Runnable demo: `wzip` and `wunzip` (the warm-up project, in Python)

**What the project asks.** `wzip` does **run-length encoding (RLE)**: `aaaaaaaaaabbbb` becomes (10, a) (4, b). `wunzip` reverses it. (Format, from the `initial-utilities` README in ostep-projects, which I opened: for each run, write a **4-byte integer in binary** followed by the **single character**, so entries are 5 bytes. The README I read does not say which byte order; my demo uses little-endian, my own choice for x86.)

**Brute force.** Read everything into memory, loop, and build a string with `+=`. Fine for small inputs; slow for large ones.

**Thought process.**

- Walk the bytes with two indexes: `i` marks the start of a run, `j` moves right while the byte repeats.
- Write one record per run.
- Decompression is the reverse: read 5 bytes, repeat the byte `count` times.
- Edge cases: empty input, one byte, no repeats (output is **5x bigger**, say this out loud).

**Better approach.** Use a `bytearray` for output (amortized O(1) appends) and `struct` for the count. Time O(n). Space O(n) for the output.

**Thread note.** `pzip` splits the input into chunks and compresses them in parallel. In C that gives a real speed-up. In Python, threads do not run pure-Python code in parallel (the GIL), so the lesson is the **design**: split the data, give each thread its own output slot (no sharing, no lock needed), join, then **merge** neighbouring chunks. Watch the seam: a run can span two chunks, so merge the last run of chunk k with the first run of chunk k+1 if the byte is the same. Ask the interviewer which classes you may use.

```python
# Lesson 16 demo: the ostep-projects "initial-utilities" warm-up (wzip / wunzip)
# in Python. Run-length encoding: "aaabb" -> (3,'a'),(2,'b').
# This is MY Python version for practice, not the project's C starter code.
import struct


def wzip(data):
    """Return bytes: for each run, a 4-byte little-endian count + 1 byte char."""
    out = bytearray()
    i = 0
    while i < len(data):
        j = i
        while j < len(data) and data[j] == data[i]:
            j += 1
        out += struct.pack("<I", j - i) + bytes([data[i]])
        i = j
    return bytes(out)


def wunzip(blob):
    out = bytearray()
    for i in range(0, len(blob), 5):
        count = struct.unpack("<I", blob[i:i + 4])[0]
        out += bytes([blob[i + 4]]) * count
    return bytes(out)


if __name__ == "__main__":
    assert wzip(b"") == b""
    assert wzip(b"aaabb") == struct.pack("<I", 3) + b"a" + struct.pack("<I", 2) + b"b"
    for sample in (b"", b"a", b"aaabb", b"abc", b"\n\nxx\n", bytes(range(256)) * 3):
        assert wunzip(wzip(sample)) == sample
    # Worst case: no repeats, output is 5x bigger. Say this out loud in the interview.
    assert len(wzip(b"abcd")) == 20
    print("all asserts passed")
```

**Test run:**

```
all asserts passed
```

## 7. Common mistakes

| Mistake | Fix |
|---|---|
| Reading the lesson only, never running anything | Predict, run, compare |
| Starting with xv6 | Do the small user-level projects first; xv6 needs setup and C |
| Doing the C projects when the interview is in Python | Keep the idea, redo it in Python |
| Peeking at a simulator's answer flag (`-c`) first | Predict first, then check |
| Copying a lab solution from the web | Defeats the purpose; also the repo authors check for sharing (App. G mentions plagiarism checks) |
| Counting only the happy path in `wzip` | Test empty, one byte, no repeats |
| Chunking `pzip` and forgetting the seam | Merge the boundary runs |
| Skipping the tests | Write asserts like the `test-*.sh` scripts |

## 8. How it shows up in the interview

The labs are not asked about by name. They are **practice for the question types the pack lists**: bounded queue and thread pool (G.5), thread-safe lists and counters (G.4), allocators (G.3, question A18), file systems (G.6, G.8 and D02), parallel file copy with `pread`/`pwrite` (A11), snapshots (A17). The research pack says buggy-concurrency debugging rounds exist (E1, E2), and the labs train the "read someone else's code and fix it" habit (the web-server project starts from working single-threaded code).

Links:

- [A05-bounded-queue-and-thread-pool](../../example-questions/A05-bounded-queue-and-thread-pool.md), [A11-parallel-file-copy-pread-pwrite](../../example-questions/A11-parallel-file-copy-pread-pwrite.md), [A18-thread-safe-memory-allocator](../../example-questions/A18-thread-safe-memory-allocator.md), [D02-in-memory-file-system](../../example-questions/D02-in-memory-file-system.md), [E02-debug-buggy-concurrent-code](../../example-questions/E02-debug-buggy-concurrent-code.md).

**MCQs**

1. What does `wzip` do with `abcd` (no repeats) in the 5-byte-per-run format?
   (a) 4 bytes (b) 20 bytes (c) 5 bytes (d) 9 bytes
   **Answer: (b).** Four runs, 5 bytes each. RLE can **grow** data.
2. In a shell, which order creates a child that runs a new program?
   (a) `exec`, then `fork` (b) `fork`, then in the child `exec`, and the parent `wait`s (c) `wait`, then `fork` (d) `exec` only
   **Answer: (b).**
3. The web-server project's thread pool passes work through:
   (a) A bounded buffer with a lock and condition variables (b) A global variable with no lock (c) A signal handler (d) `mmap`
   **Answer: (a).** (Appendix G.5.)
4. Which xv6 project is the **same idea** as a CoW snapshot?
   (a) H.1 (b) H.4 (c) H.6 (d) H.11
   **Answer: (b).**
5. In `pzip`, why must you merge runs across chunk boundaries?
   (a) Speed (b) A run can span two chunks, and you would emit two records for one run (c) Memory (d) Locks
   **Answer: (b).**

**Likely follow-ups**

- "How would you test your shell / allocator / thread pool?" Asserts for the happy path, then edge cases, then a stress test with a time limit so a deadlock cannot hang.
- "What did you learn from building X?" Use the "Say it like this" box. Only claim projects you really did (prep rule: never state a guess as fact).
- "Python or C?" Ask the interviewer. In Python, threads give concurrency but not CPU parallelism for pure-Python code.

## 9. Say it like this

> "To learn operating systems I do small projects, not only reading. I run the homework simulators and predict the answer before I check it. Then I build the idea in code: a small file-backed key-value store with `pwrite` and `fsync`, a shell with fork, exec and wait, an allocator with a free list, and a bounded buffer with a thread pool. For distributed systems I wrote a retry client with an idempotency key. In each project I test the edge cases, like an empty input or a run that crosses a chunk boundary, and I make sure every thread is joined at the end."

(Do not say you built a project you did not build. Say "I practised" or "I am practising".)

## 10. Sources

- OSTEP Appendices E, F, G, H (opened, extracted; E, G, H read in full; F read at section level and the debugging part).
- ostep-projects README and project READMEs listed in section 1.1 (opened, partly).
- ostep-homework folder list; READMEs of `dist-afs` and `dist-nfs` (opened).
- Opened in the fix round: `INSTALL-xv6.md` and the `initial-utilities` README in ostep-projects (for the xv6 setup and the `wzip` entry format).
- Not opened: other homework READMEs, any simulator code other than what lesson 12 describes.
- The hours and the day-by-day plan are my own estimate.
