# Log: SC-L3a (OSTEP persistence lessons 01-09 and the persistence index)

Date: 2026-12-07. Python 3.12.9 on macOS (Darwin). No git add, commit or push. No subagents.

## Files written (all under R/system-coding/lessons/3-persistence/)

00-index.md, 01-io-devices.md, 02-hard-disks-and-raid.md, 03-files-and-directories-syscalls.md, 04-file-system-implementation.md, 05-ffs-locality.md, 06-crash-consistency-fsck-journaling.md, 07-log-structured-fs-and-ssds.md, 08-data-integrity-checksums.md, 09-python-file-io-pread-pwrite-mmap.md. Plus this log.

(10-distributed-systems-basics.md and 11-nfs.md already exist in that folder from SC-L3b; I did not touch them. 12 to 16 do not exist yet; the index links them by manifest name.)

## Sources opened (every OSTEP link)

PDFs downloaded with curl and extracted with PDFKit; chapter numbers checked against the OSTEP home page table:

- https://pages.cs.wisc.edu/~remzi/OSTEP/dialogue-persistence.pdf (ch 35, read in full, short)
- https://pages.cs.wisc.edu/~remzi/OSTEP/file-devices.pdf (ch 36, searched for the protocol, polling, interrupts, DMA, coalescing, livelock)
- https://pages.cs.wisc.edu/~remzi/OSTEP/file-disks.pdf (ch 37, read the RPM, Cheetah/Barracuda table and the worked numbers)
- https://pages.cs.wisc.edu/~remzi/OSTEP/file-raid.pdf (ch 38, read the parity update text and Figure 38.8)
- https://pages.cs.wisc.edu/~remzi/OSTEP/file-intro.pdf (ch 39, read the fsync, rename, lseek, link/unlink, mkdir, stat sections by search)
- https://pages.cs.wisc.edu/~remzi/OSTEP/file-implementation.pdf (ch 40, read the inode math, I/O counts and Figure 40.4 text)
- https://pages.cs.wisc.edu/~remzi/OSTEP/file-ffs.pdf (ch 41, read placement policy, amortization, large-file section, SEER locality)
- https://pages.cs.wisc.edu/~remzi/OSTEP/file-journaling.pdf (ch 42, read the crash cases, data and ordered journaling steps, other approaches by search)
- https://pages.cs.wisc.edu/~remzi/OSTEP/file-lfs.pdf (ch 43, read buffering formula, imap, CR, cleaner by search)
- https://pages.cs.wisc.edu/~remzi/OSTEP/file-ssd.pdf (ch 44, read flash operations, latency table, FTL, GC, mapping table size by search)
- https://pages.cs.wisc.edu/~remzi/OSTEP/file-integrity.pdf (ch 45, read failure rates, checksum functions, misdirected and lost writes, scrubbing, overheads)
- https://pages.cs.wisc.edu/~remzi/OSTEP/file-dialogue.pdf (ch 46, read in full)
- https://pages.cs.wisc.edu/~remzi/OSTEP/ (home page, for the link list and chapter numbers)
- https://github.com/remzi-arpacidusseau/ostep-code (cloned). Only `file-intro/pstack.c` exists for this part (header comment read). No code folders for chapters 36 to 45.
- https://github.com/remzi-arpacidusseau/ostep-homework (cloned). Folders found: file-devices (process-run.py), file-disks (README.md, disk.py, disk-precise.py), file-raid (raid.py, raid-graphics.py), file-implementation (vsfs.py), file-ffs (ffs.py and in.* inputs), file-journaling (fsck.py), file-lfs (lfs.py), file-ssd (ssd.py), file-integrity (checksum.py).
  - Actually read: file-disks README (first part), file-journaling README start and the `add_option` list of fsck.py, the `add_option` list of checksum.py.
  - Only listed, not read or run: process-run.py, raid.py, vsfs.py, ffs.py, lfs.py, ssd.py, disk.py. The lessons say so.

Other inputs: Rubrik PDFs, handoff file and rules file were not re-read for this item (the item text carried the content rules). I read the existing A11 and A12 question files (first lines) to align the links and avoid repeating the full solution.

## Scripts run (each with `perl -e 'alarm shift; exec @ARGV' 60 python3 <file>`, output pasted under "Test run")

| Lesson | Script | Result |
|---|---|---|
| 01-io-devices | demo 1 (poll vs condition wait) | PASS |
| 02-hard-disks-and-raid | disk time, scheduling, RAID 5 | PASS |
| 03-files-and-directories-syscalls | syscalls and atomic_write | PASS |
| 04-file-system-implementation | vsfs I/O counts | PASS |
| 05-ffs-locality | FFS placement and amortization | PASS |
| 06-crash-consistency-fsck-journaling | crash enumeration for 3 protocols | PASS (first run failed: my unordered-commit model did not replay D; fixed, rerun passed) |
| 07-log-structured-fs-and-ssds | mini LFS and two FTLs | PASS |
| 08-data-integrity-checksums | checksums and two-disk store | PASS |
| 09-python-file-io-pread-pwrite-mmap | demo A (flags, offsets, buffering) | PASS |
| 09-python-file-io-pread-pwrite-mmap | demo B (parallel copy, N threads) | PASS |
| 09-python-file-io-pread-pwrite-mmap | demo C (mmap persistent stack) | PASS |

11 of 11 scripts pass on the final rerun of all lessons. No `@@RUN@@` placeholder is left in any file. Link check: every relative `.md` link resolves except `12-afs`, `13-...`, `14-...`, `15-...`, `16-...` (SC-L3b, not written yet) and `../../example-questions/M01-os-and-threading-mcqs.md` (SQ-5, not written yet). These are by design.

Facts checked on this Mac in code: `os.fdatasync` absent, `os.O_DIRECT` absent, `os.O_DSYNC` present, `fcntl.F_FULLFSYNC` present, `io.DEFAULT_BUFFER_SIZE` is 8192, `os.pread`/`os.pwrite` present.

## Honesty notes

- Numbers I computed myself, not from OSTEP, are labelled: SSTF/SCAN head travel, the 1 TB fsck time, the 44.5 ms direct-mapped FTL write, the MLC example.
- Marked [GUESS]: the `fdatasync` versus `fsync` difference (memory of the Linux man page), the link of the persistence material to Rubrik questions.
- Stated from memory and labelled so: that CPython releases the GIL during blocking file calls, and that truncating an mmapped file can crash a reader. The macOS power-loss effect of `fsync` versus `F_FULLFSYNC` was not tested; only the existence of the constant was checked.
- The suggested study times in the index are my planning estimates.
- No LeetCode numbers and no invented URLs were printed. No invented names.

## Skipped or not checked

- Did not run any ostep-homework simulator (disk.py, raid.py, vsfs.py, ffs.py, fsck.py, lfs.py, ssd.py, checksum.py).
- Did not read the Rubrik interview PDFs or the research pack for this item; the MCQ and follow-up lists come from OSTEP content and common OS-interview topics, not from a known Rubrik question list.
- Did not read the LFS crash-recovery section in full (checkpoint timing and roll-forward are named from search hits only); lesson 07 tells the reader to reread 43.12.
- The disk-scheduling section of chapter 37 was only searched, not read line by line; the FIFO/SSTF/SCAN definitions are standard, with my own numbers.
- Threads: demos use only `threading.Thread`, `threading.Lock`, `threading.Condition`, `time.monotonic` and `os` calls. No timing assertions beyond "polling spun more than 100 times" in lesson 01 (could be flaky on a very slow machine).
- No critic pass or recursive review.
