# Persistence lessons (OSTEP part III) and Python file I/O

Part of the System Coding lessons. Up: [system-coding lessons index](../00-index.md). Earlier parts: [1-virtualization](../1-virtualization/00-index.md), [2-concurrency](../2-concurrency/00-index.md).

Persistence means data that survives a power loss. This part follows OSTEP part III to the end: chapters 35 to 46 (SC-L3a, lessons 01 to 09), chapters 47 to 57 (SC-L3b, lessons 10 to 14), and Appendices E to H (lesson 16). Lessons 15 and 17 are storage framing and large-file sync built from those chapters. Lesson 09 is Python file I/O, which is what a system-coding interview asks you to code. Python 3.12 only. Every lesson has a runnable demo with asserts and the real output pasted under "Test run".

OSTEP index page: [pages.cs.wisc.edu/~remzi/OSTEP](https://pages.cs.wisc.edu/~remzi/OSTEP/). Code: [ostep-code](https://github.com/remzi-arpacidusseau/ostep-code). Simulators: [ostep-homework](https://github.com/remzi-arpacidusseau/ostep-homework).

## Lessons by SC-L3a (OSTEP chapters 35 to 46, plus Python file I/O)

| # | Lesson | OSTEP chapters | What you can do after it |
|---|---|---|---|
| 01 | [I/O devices](01-io-devices.md) | 35, 36 | Explain polling, interrupts, DMA, drivers. Write a wait-for-device with a condition variable. |
| 02 | [Hard disks and RAID](02-hard-disks-and-raid.md) | 37, 38 | Compute seek + rotation + transfer. Fill the RAID 0/1/4/5 table. Rebuild a lost disk with XOR. |
| 03 | [Files and directories: system calls](03-files-and-directories-syscalls.md) | 39 | Use open, read, write, lseek, pread, pwrite, fsync, rename, link, unlink, stat, mkdir. Know fd, open file table, offset. Write atomic file updates. |
| 04 | [File system implementation (vsfs)](04-file-system-implementation.md) | 40 | Draw inode, bitmaps, directories. Count I/Os for open, create, write. |
| 05 | [FFS and locality](05-ffs-locality.md) | 41 | Explain block groups, placement rules, large-file spreading, amortization. |
| 06 | [Crash consistency: fsck and journaling](06-crash-consistency-fsck-journaling.md) | 42 | List the 8 crash cases. Count journaling writes. Show why commit goes last. |
| 07 | [Log-structured file systems and SSDs](07-log-structured-fs-and-ssds.md) | 43, 44 | Explain imap, checkpoint region, cleaner. Explain flash page/block, FTL, GC, wear leveling. |
| 08 | [Data integrity and checksums](08-data-integrity-checksums.md) | 45, 46 | Pick checksums, detect misdirected and lost writes, scrub, repair from a mirror. |
| 09 | [Python file I/O: pread, pwrite, mmap](09-python-file-io-pread-pwrite-mmap.md) | 39 (with 36, 40, 45) | Write a parallel copy with N threads at offsets. Explain buffering layers and mmap. |

## Lessons by SC-L3b (written by another author, linked by manifest name)

| # | Lesson | OSTEP chapters | What you can do after it |
|---|---|---|---|
| 10 | [10-distributed-systems-basics](10-distributed-systems-basics.md) | 47, 48, 51 | Explain lost messages, timeouts, retries and idempotency keys. Build a retry-safe request handler. Exercise P3-01 (crash-safe key store). |
| 11 | [11-nfs](11-nfs.md) | 49 | Explain a stateless server, file handles, idempotent writes, flush on close and attribute caching. |
| 12 | [12-afs](12-afs.md) | 50 | Compare whole-file caching and callbacks with NFS. |
| 13 | [13-security-authentication-access-control](13-security-authentication-access-control.md) | 52, 53, 54, 55 | Name a threat model, store passwords safely, explain access control lists and capabilities. |
| 14 | [14-cryptography-and-distributed-security](14-cryptography-and-distributed-security.md) | 56, 57 | Explain symmetric and public-key crypto, hashes and HMAC, certificates, replay protection and envelope encryption. |
| 15 | [15-storage-snapshots-backups-retention](15-storage-snapshots-backups-retention.md) | framing over 43, 45, 56.7 | Explain snapshots, incremental backups, retention, immutability and recovery chains. |
| 16 | [16-labs-and-xv6-appendices](16-labs-and-xv6-appendices.md) | Appendices E, F, G, H | Pick lab projects and follow a 2-week hands-on plan. |
| 17 | [17-large-file-transfer-and-sync](17-large-file-transfer-and-sync.md) | framing over 45, 48, 49, 50 | Design chunked, resumable transfer, rsync-style deltas and a Merkle diff to sync two versioned maps. |

## Which question files to practice with

| Question file | Practice after lesson |
|---|---|
| [A11-parallel-file-copy-pread-pwrite](../../example-questions/A11-parallel-file-copy-pread-pwrite.md) | 03, 09 |
| [A12-file-read-write-at-offset](../../example-questions/A12-file-read-write-at-offset.md) | 03, 09 |
| [D02-in-memory-file-system](../../example-questions/D02-in-memory-file-system.md) | 03, 04, 06 (atomic updates; exercise P3-03 is in lesson 06) |
| [A17-snapshot-map](../../example-questions/A17-snapshot-map.md) | 06, 07, 15 |
| [A18-thread-safe-memory-allocator](../../example-questions/A18-thread-safe-memory-allocator.md) | 05, 07 |
| [A02-dependency-graph-with-retention](../../example-questions/A02-dependency-graph-with-retention.md) | 15 (exercise P3-02 is inside A02, section 11a) |
| [A15-ticket-booking](../../example-questions/A15-ticket-booking.md) | 10 (its confirm step is an idempotent retry, as in the key store of lesson 10) |
| [M01-os-and-threading-mcqs](../../example-questions/M01-os-and-threading-mcqs.md) | all lessons (MCQ practice) |

## Suggested order and time

1. **Must do first (about 3 hours):** 03, 09, 04. These are the lessons most likely to turn into code in the interview.
2. **Then (about 3 hours):** 06, 02, 08. Crash safety, RAID math and checksums are common OS questions.
3. **Then (about 2 hours):** 01, 05, 07.
4. **HLD storage block (about 4 hours):** 10, 15, 17, after 06, 02 and 08. Read these if you expect a design round. The Rubrik interview document marks system design as for senior engineers only, so this block is lower priority than 1 to 3.
5. Finish with the question files above, and write the "Say it like this" boxes out loud once.

The time numbers are my planning estimates, not measured.

## The ideas that tie the part together

- **Seeks are slow, sequential is fast.** This drives FFS (keep related data close) and LFS (write sequentially).
- **One operation, many blocks, and a crash in between.** This drives journaling, copy-on-write and the `fsync` + `rename` pattern.
- **Redundancy gives detection and repair.** Mirrors, parity, checksums, scrubbing.
- **Indirection solves problems.** Inode numbers, the imap, the flash mapping table.
- **Everything is buffered.** Python buffer, OS page cache, drive cache. `flush`, `fsync` and `F_FULLFSYNC` each cross one layer.

## Rules used in all demos

- Python 3.12. Comments on the line above the code. Each script ends with an `if __name__ == "__main__":` block of asserts.
- Thread code uses only `threading.Thread`, `threading.Lock`, `threading.Condition`, plain containers and `os` file calls. The GIL does not make multi-step updates atomic. Ask the interviewer which classes are allowed.
- Guesses are marked [GUESS]. Numbers I computed myself are marked as my own. Numbers from OSTEP name the chapter.
