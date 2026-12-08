# Fix log: SC-L3a, apply review RV-3 to persistence lessons 01-09 and the index

Date: 2026-12-07. Python 3.12.9, macOS. No git add, commit or push. No subagents.
Review read in full: `R/_review/review-rv-3.md` (R = `/Users/nvchinta/.kiro/crew/workspace/interview-prep/rubrik-sde2`). Files changed: `R/system-coding/lessons/3-persistence/00-index.md` and `01` to `09` in that folder. Nothing else.

## Findings and what I did

Status: fixed, partly, or skipped (with the reason).

### 00-index.md
| Finding | Status |
|---|---|
| L3b table: add "OSTEP chapters" and "What you can do" columns (review 3 and 7.1) | Fixed. Chapter numbers as in the review. |
| Add row for lesson 17 only (conductor decision); no rows for 18, 19 | Fixed. Lesson 17 exists on disk; row has chapters "framing over 45, 48, 49, 50". |
| HLD storage block in "Suggested order" (7.2) | Fixed: 10, 15, 17 after 06, 02, 08, with a note that the Rubrik document marks system design "for senior engineers only" (I found this in the document text, lines 28 and 35). |
| Practice table: A02, D02 also 06, A15, A10, P3-01 to P3-03 (7.3) | Partly. Added A02 (lesson 15, exercise P3-02 is in A02 section 11a), D02 with 06 (exercise P3-03 is in lesson 06), A15 (lesson 10, its confirm step is an idempotent retry; I opened A15 and found that at its lines 35 and 469). P3-01 is listed as an exercise in lesson 10 (section 6b exists). **A10 skipped:** I opened it and it is a resource-allocation question, not an access-control one, so the review's GUESS link to lesson 13 is not supported. P3-01 to P3-03 are not listed as question files, as decided. |
| Intro range "35 to 46 (L3a), 47 to 57 (L3b), Appendices E to H" (7.4) | Fixed. |
| Line 67 "Guesses are marked [GUESS]" is not true everywhere (low) | Fixed by marking the guesses in my lessons (see below). Lessons 10 to 16 are not mine. |

### 01-io-devices
| Finding | Status |
|---|---|
| Follow-ups have no spoken answers (high, systemic) | Fixed: coalescing, driver, MMIO vs port I/O, hybrid, livelock. The "drivers are most of the OS" claim now cites OSTEP 36.7 (over 70% of Linux code, which I read). |
| `assert waits == 1` true by construction; `spins > 100` (low) | Fixed: spins is printed and asserted `>= 1`; `waits == 1` kept with a comment (it checks the wait returned once, after `done`). |
| 20 us needs [GUESS] (low) | Fixed. |

### 02-hard-disks-and-raid
| Finding | Status |
|---|---|
| RAID 5 diagram misaligned (medium) | Fixed: 4-disk diagram for stripes 0, 1, 2 that matches `Raid5.parity_disk`. |
| Follow-ups unanswered (high) | Fixed: additive vs subtractive (N I/Os vs 4, tie at N = 4, my own count, labelled), consistent-update problem (from OSTEP's aside, which I read), drive reordering, RAID is not a backup. |
| `travel_scan` is LOOK (low) | Fixed: renamed `travel_look`, text explains SCAN vs LOOK. |
| 0.68 vs 0.66 (low) | Fixed: print text says 1 MB = 1,000,000 B here and the book's 0.66 uses 1024 KB. |
| Rebuild assert only disk 1 (low) | Fixed: loops over all 4 disks. |

### 03-files-and-directories-syscalls
| Finding | Status |
|---|---|
| Links, permissions, directories missing (medium) | Fixed: new section 6b with a table (hard link, symlink, permission bits, umask, rmdir, scandir, mount) and a second runnable block (symlink vs hard link, dangling link, umask and chmod, rmdir on a non-empty directory, `remove_tree` that does not follow a symlink). The word for making a file system is in the table as `mkfs`, taken from OSTEP 39.17. |
| Follow-ups unanswered (high) | Fixed (6 answers). |
| `fdatasync` [GUESS] (low) | Partly. The Python `os.fdatasync` doc (opened by the reviewer; I rely on the review's quote and my own `hasattr` check) is now cited for "does not force a metadata update, not on macOS". The "metadata needed to read it back" part keeps [GUESS]; I did not open fdatasync(2). |
| `F_FULLFSYNC` unmarked (section 5) | Fixed: marked [GUESS]; only the constant's existence is checked. |

### 04-file-system-implementation
| Finding | Status |
|---|---|
| Create breakdown differs from Figure 40.4 and footnote 2 (low) | Fixed. I read footnote 2 (read-modify-write of the new inode). Code and text now use the figure order: 4 walk reads, inode bitmap read and write, new-inode read and write, directory data write, `/foo` inode write = 10. Text notes that the chapter body lists the other order with the same total. Added asserts: cost = 2 * levels + 6 (10 for `/foo/bar`, 8 for `/top`). |
| Missing allocation policy, 5 to 30 s delay, triple indirect (medium) | Fixed in new section 6b (free list, B-tree, 8-block preallocation from OSTEP 40.5; five to thirty seconds from 40.7; triple indirect about 4 TB, my own multiplication). |
| Follow-ups unanswered (high) | Fixed. |
| Thread-safe note (coverage matrix, handoff Q12) | Added a short note in 6b (per-inode locks, fixed lock order, GIL does not make check-then-insert atomic). |

### 05-ffs-locality
| Finding | Status |
|---|---|
| `make_large_file` hangs on a full disk, ValueError with one group (low) | Fixed: refuses first with `OSError("no space")` if free blocks are too few, stays in the same group if no other group has space. Asserts for both cases plus a random check of 300 trials against a model (all blocks placed exactly once, or refuse when space is too small). |
| Chunk rule is the author's, not the chapter's (low) | Fixed: comment says so and states OSTEP's 48 KB and 4 MB rule. |
| Follow-ups unanswered (high) | Fixed (5 answers; sub-blocks, parameterization and the 50% figure are from the chapter text I read). |

### 06-crash-consistency-fsck-journaling
| Finding | Status |
|---|---|
| "What fsck checks" missing (medium; section 6 add list) | Fixed: 7-row table from OSTEP 42.1 (I read the list). |
| P3-03 file-system checker (conductor decision: an exercise here) | Fixed: new section 5c with prompt, brute force, thought process, approach, spoken answer and a runnable toy fsck (`ToyFS`, `fsck`, a separate read-only `problems` checker, 11 corruption kinds). Test: hand-made case plus 400 random trials, then a second `fsck` must find nothing. |
| "Both correct protocols survive" only with barriers (medium) | Fixed: sentence added in 5b; OSTEP's remark about disks that ignore barriers is cited. The `bad-ordered` assert was already there. |
| Rubrik claim uncited (low) | Fixed: cites the Rubrik document I opened (mission "secure the world's data", helps customers "uphold data integrity", lines 2 and 6 of the extracted text). The part that an interviewer asks a persistence question stays [GUESS]. |
| Follow-ups unanswered (high) | Fixed (6 answers: journal checksum, metadata vs data journaling, COW, revoke, fsck, other approaches; all from chapter text I read). |

### 07-log-structured-fs-and-ssds
| Finding | Status |
|---|---|
| LogFTL `IndexError` on non-cyclic workloads (medium) | Fixed by rewriting `LogFTL`: one free block is always kept in reserve, GC copies live pages into it and it becomes the current block, and the old victim is erased. Raises `OSError` when the device is full of valid data. |
| My random check found a second bug the review did not name: a page being rewritten was still in the map when GC ran, so GC copied the stale copy (valid-page count off by one). Fixed by removing the old mapping before GC can run. | Fixed |
| Random check | 90 random workloads (working sets 6, 16, 20 pages; 50 to 400 writes), compared with a dict of the last value per page; valid pages == mapped pages; erase counts add up. Passes. |
| WA above 1 once fixed (low) | Fixed: mixed hot and cold run, prints 1.02 and asserts `> 1`. The text says why it is small. |
| LFS crash recovery and wandering tree missing (medium) | Fixed: section 5b (two alternating checkpoint regions with timestamps, roll forward, recursive update problem; all read in OSTEP 43.12 and 43.5). `MiniLFS.crash` no longer deletes flushed segments (that was wrong) and `roll_forward` is a new method. Asserts a roll-forward scenario and a 200-trial random check against a dict model. |
| SSD vs HDD table missing (medium) | Fixed: section 5c with the 4 rows of Figure 44.4, cost and reliability. The text extraction of the table was jumbled, so I matched rows by device-name order and checked against the text that random write beats random read. If the order is wrong the table would be wrong; open the PDF page to confirm. |
| Follow-ups unanswered (high) | Fixed (7 answers). My own divisions (20 to 140 times, 1.5 to 2 times) are labelled. |

### 08-data-integrity-checksums
| Finding | Status |
|---|---|
| Comment on `lose_on` (low) | Fixed. |
| Follow-ups unanswered; link end-to-end to lesson 10 (low and high) | Fixed (5 answers, link to lesson 10). |
| [GUESS] on Rubrik link (section 5 table) | Partly. Cites the Rubrik document (opened). The part about what an interviewer asks keeps [GUESS]. |

### 09-python-file-io-pread-pwrite-mmap
| Finding | Status |
|---|---|
| Demo C flush order wrong (medium) | Fixed: item write is flushed, then the count is written and flushed. `pop` writes only the count, so one flush is right. New assert simulates a crash between item and count and shows the old stack is intact. Added a 500-step random check against a list with random reopen. |
| Confusing `ftruncate` bullet (medium) | Fixed. |
| `O_APPEND` and `pwrite` on Linux (low) | Added as [GUESS] in the flags table (from memory, not opened, not tested). |
| Error test copies from a directory (low) | Fixed: a missing source gives `FileNotFoundError`; a real worker failure is tested by swapping `pread_full` for one that fails at offset 100,000, and the test asserts every thread was joined. |
| GIL claim (low) | Fixed: cites the Python glossary entry (opened): "the GIL is always released when doing I/O". |
| mmap on empty file (low) | Fixed: text says the docs (opened) name only Windows, and that macOS raised `ValueError` in my run. The truncation crash claim is now [GUESS]. I also added the docs' note to `flush()` a buffered file before mapping it. |
| 45-minute talk track (medium; section 6 add list) | Fixed: section 6b table with minutes (my own plan), pointing to A11 and A12 for the full answers. |
| Follow-ups unanswered (high) | Fixed (8 answers). |

### Not fixed or only noted
- Review 2 low note "hang in 05" and others: all fixed above.
- Rows in review section 6 for other owners (14 envelope encryption, P3-01, P3-02, 17 to 19) are not mine. Lesson 14 section 6b and lesson 10 section 6b exist on disk; I did not touch them.
- Review 7 items 5 and 6 (files `system-coding/lessons/00-index.md` and `00-start-here.md`) belong to SC-L2 and BEH. Not touched.
- Section 5 [GUESS] rows for files 10 to 16 are not mine.
- ostep-homework simulators were not run (same as round 1).

## Run results (each block: `perl -e 'alarm shift; exec @ARGV' 60 python3 <file>.py`, output pasted under "Test run")

| Lesson | Blocks | Result |
|---|---|---|
| 01 | 1 | PASS |
| 02 | 1 | PASS |
| 03 | 2 | PASS, PASS |
| 04 | 1 | PASS |
| 05 | 1 | PASS (first run failed on my own wrong assert for the one-group case, `[0]` vs `[0, 0]`; fixed) |
| 06 | 2 | PASS, PASS (the toy fsck passed 400 random trials on its first run) |
| 07 | 1 | PASS (first run failed on the valid-page count in my random check, which found the GC bug above; fixed) |
| 08 | 1 | PASS |
| 09 | 3 | PASS, PASS, PASS |

13 of 13 blocks pass on the final full rerun. Scratch outputs are in `/Users/nvchinta/.kiro/crew/scratch/8fe8a12c/run2/`. No timing value is asserted; the I/O spin count in lesson 01 is printed and only checked to be at least 1. Code blocks use only `threading.Thread`, `threading.Lock`, `threading.Condition` and `os` calls (checked by grep: no queue, concurrent.futures, multiprocessing, Semaphore, Event, Barrier or Timer in any code block).

## Link check

95 relative `.md` links in my 10 files; all resolve to files on disk (including `17-large-file-transfer-and-sync.md`, `M01-os-and-threading-mcqs.md`, A02, A15, D02, A11, A12). No em-dashes or en-dashes, no `@@RUN` placeholders, no inclusive-language hits in my files.

## Skipped or not checked
- The Samsung, Seagate and Intel row order of the SSD table (07 section 5c) rests on the jumbled PDF text plus the chapter's sentences.
- The `fdatasync(2)`, `pwrite(2)` (`O_APPEND`) and Apple `fsync(2)` details stay [GUESS]; I did not open those pages.
- The statement that P3-03 relates to Appendix G.6 and the handoff question comes from the review and stays [GUESS] in lesson 06.
- Windows behaviour was not tested.
