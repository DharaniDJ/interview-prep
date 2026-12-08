# RV-3 review: persistence, distribution and security lessons (3-persistence, 00 to 16)

Reviewer: RV-3. Date: 2026-12-07. Python 3.12.9 on macOS. Report only: no prep file, index or log was edited, nothing committed, no subagents.
R = `/Users/nvchinta/.kiro/crew/workspace/interview-prep/rubrik-sde2`. Lesson folder L = `R/system-coding/lessons/3-persistence/`. Author logs read: `R/_review/logs/sc-l3a.md`, `sc-l3b.md`.
Scratch (mine, not the authors'): `/Users/nvchinta/.kiro/crew/scratch/0a2c900a/rv3/` (blocks in `blk/`, outputs `out_*`, extra tests `t15.py`, `t_rand.py`, `t_ftl2.py`, OSTEP text in `pdf/`). No large test files were made.

## 1. Verdict

1. The material is sound and well sourced: all 18 code blocks pass 10 of 10 runs, the disk, RAID, vsfs, FFS, LFS, flash and journaling arithmetic matches OSTEP when I redo it by hand, and no demo prints or stores a real secret.
2. Three things must be fixed before Dharini relies on it: the retention demo in lesson 15 deletes the parent of a locked backup (confirmed, 222 of 2000 random trials leave an unrestorable backup; this is the A02 question); the LogFTL in lesson 07 crashes on any non-cyclic workload; and the nine L3a lessons list follow-ups with no spoken answers.
3. Coverage is complete for OSTEP ch. 35 to 57 and App. E to H at survey level, but the pack's storage HLD prompts (large file transfer and sync, sync two 32 GB versioned maps, most-frequent-word on crash-prone VMs, fault-tolerant log pipeline) have no lesson. Add the files in section 6.

## 2. Run table

Method: every ```python block extracted by my own script, run with `perl -e 'alarm shift; exec @ARGV' 60 python3 file.py`, 10 runs each, in a scratch cwd. Pass = exit 0 (asserts are the judge). Blocks 01, 09-B and 10 use threads; all others are single-threaded.

| File | Blocks | Runs | Passes | Note |
|---|---|---|---|---|
| 00-index.md | 0 | 0 | n/a | no code |
| 01-io-devices.md | 1 (threads) | 10 | 10 | spins 178k to 190k against assert `> 100`: not flaky (see 01 finding) |
| 02-hard-disks-and-raid.md | 1 | 10 | 10 | 300 random RAID 5 trials (3 to 6 disks, 30 small writes each): parity and rebuild always correct |
| 03-files-and-directories-syscalls.md | 1 | 10 | 10 | |
| 04-file-system-implementation.md | 1 | 10 | 10 | |
| 05-ffs-locality.md | 1 | 10 | 10 | hang found outside the demo path (finding 05-1) |
| 06-crash-consistency-fsck-journaling.md | 1 | 10 | 10 | |
| 07-log-structured-fs-and-ssds.md | 1 | 10 | 10 | LogFTL fails on random workloads (finding 07-1) |
| 08-data-integrity-checksums.md | 1 | 10 | 10 | 500 random single-copy corruptions: always detected and repaired |
| 09-python-file-io-pread-pwrite-mmap.md | 3 (A, B threads, C) | 10 each | 10 each | |
| 10-distributed-systems-basics.md | 1 (threads) | 10 | 10 | |
| 11-nfs.md | 1 | 10 | 10 | fake clock |
| 12-afs.md | 1 | 10 | 10 | |
| 13-security-authentication-access-control.md | 1 | 10 | 10 | prints only "all asserts passed" |
| 14-cryptography-and-distributed-security.md | 1 | 10 | 10 | prints only "all asserts passed" |
| 15-storage-snapshots-backups-retention.md | 1 | 10 | 10 | passes, but my random model test fails (finding 15-1) |
| 16-labs-and-xv6-appendices.md | 1 | 10 | 10 | |

Total 18 blocks, 180 runs, 180 passes. Banned names (`queue`, `concurrent.futures`, `multiprocessing`, `Semaphore`, `BoundedSemaphore`, `Event`, `Barrier`, `Timer`): none in any code block (grep also found none in prose except the word "barriers" in 06:193). Thread blocks: every wait is `wait_for` (01); locks are released by `with`; 09-B and 10 join every thread; no check-then-act race found. Em-dash count is 0 in all 17 files. No buzzwords from the banned list. Inclusive terms: no hits. All 43 relative links resolve to existing files.

## 3. Findings per file

Severity: high = wrong or missing in a way an interviewer would catch, or a rule broken in many files; medium = real gap or weak proof; low = polish.

### 00-index.md
- low, 00-index.md:19-28: the L3b table lists lessons with no "OSTEP chapters" or "what you can do" column, unlike L3a. Fix: add the two columns (see section 7).
- low, 00-index.md:67: "Guesses are marked [GUESS]" is true for L3b but 06:198 and 14:350 state unmarked guesses (see below).

### 01-io-devices.md
- high (systemic, all of 01 to 09), 01:214: "Likely follow-ups" are bare questions with no spoken answer. The rules ask for follow-ups with spoken answers (L3b files 10 to 16 do it). Fix: add a one-to-three sentence spoken answer after each question. For 01: coalescing = batch several completions into one interrupt; driver = OS code that talks to one device behind a common interface, big because devices vary; MMIO = registers appear as memory addresses, port I/O = special `in`/`out` instructions; hybrid = poll briefly then sleep.
- low, 01:169-170: `assert waits == 1` is true by construction (the code increments once). Fix: assert the wait returned only after `dev.done` is True, or drop it. The timing assert `spins > 100` passed 10 of 10 with 178k to 190k spins (20 ms sleep), so it is not flaky in practice; to be safe make it `spins >= 1` and print the count.
- low, 01:77-80 (Section 5 numbers): the 20 us switch cost is "assumed", fine, but add [GUESS] on it.

### 02-hard-disks-and-raid.md
- medium, 02:31-35: the RAID 5 diagram has a header of 4 disks plus a "P" column and the rows `0 1 2 P0 3` do not line up with it. OSTEP Figure 38.x draws RAID 5 with 5 disks and the parity rotating left: row 0 `0 1 2 3 P0`, row 1 `5 6 7 P1 4`. Fix: redraw with N = 4 and consistent columns, matching `Raid5.parity_disk` (stripe 0 on disk 3, stripe 1 on disk 2).
- high (systemic), 02:273: follow-ups unanswered. Needed answers: additive parity reads the other N-2 data blocks and XORs them with the new block; subtractive reads old data and old parity (2 reads); equal at N = 4, additive cheaper for N < 4, subtractive for N > 4. RAID 1 consistent-update problem: the two mirror writes can be torn by a crash, so the copies differ; fix with a write-ahead log (NVRAM or journal). Drives reorder because only the drive knows the head position and rotation.
- low, 02:129-131: `travel_scan` is LOOK (stops at the last request), but section 4 says SCAN sweeps "from one end to the other". Fix: rename the function `travel_look` or add a line saying SCAN to the track end would add the extra travel.
- low, 02:Test run: the printed Cheetah rate is 0.68 MB/s while the text says "the book says 0.66". Add "(1 MB = 1024 KB in the book; 0.66)" next to the printed number.
- low: the rebuild assert only tests disk 1 (`r.rebuild(1, st)`). Fix: loop over all disks.
- Facts checked and correct: 6 ms and 13.2 ms access times, 0.66 and 0.31 MB/s, FIFO 640, SSTF 236, SCAN(LOOK) 299 (recomputed by hand), Fig. 38.8 capacity and throughput rows, the 4-I/O small write, MCQ 1 to 5.

### 03-files-and-directories-syscalls.md
- medium, section 4/5 (03:49-95): chapter 39 topics missing: symbolic links (only a follow-up question at 03:226, no answer), permission bits and `chmod`/`umask`, reading a directory (`os.scandir`), `rmdir`, and making and mounting a file system. A strict interviewer asks "hard link versus symlink" first. Fix: add a short "links" table (hard link = another name for the inode, same file system only, cannot point to a directory; symlink = a small file holding a path, can dangle, crosses file systems) and a 5-line demo block with `os.symlink`, `os.readlink`, a dangling check.
- high (systemic), 03:226: follow-ups unanswered (see 01).
- low, 03:84: the `fdatasync` sentence carries [GUESS]. Python docs (opened, `os.fdatasync`: "Does not force update of metadata", not available on macOS) settle the main point; keep [GUESS] only for "metadata needed to read it back" or cite fdatasync(2).
- Facts checked: `os.pread`, `os.pwrite`, `os.fsync`, `os.replace` (atomic, may fail across file systems), `os.fdatasync` (not on macOS) all match the Python 3.12 `os` docs I opened. `pread`/`pwrite` are "Availability: Unix", which supports 09's Windows claim.

### 04-file-system-implementation.md
- low, 04:50: the 10-I/O create breakdown differs from Figure 40.4 and its footnote. The book's figure has a read-modify-write of the NEW inode (read bar inode, write bar inode) and only a write of the directory inode (already read in the walk); the lesson has no read of the new inode and an extra read of the directory inode. The total (10) is right. Fix: use the figure's order and add the footnote answer (an inode is smaller than a 4 KB block, so the block is read, modified, written back). A strict interviewer asks "why is there a read for a new inode?"
- low: MCQ and numbers verified: 16 inodes per block, 80 inodes, inode 32 at 20 KB, (12+1024)*4 KB = 4144 KB, double indirect +4 GB, open of `/a/b/c` = 7 reads.
- medium, section 4: no mention of free-space allocation policy beyond bitmaps, of the page-cache dirty-write delay (5 to 30 s) and what a crash then loses, or of triple indirect. Optional one-line each.
- high (systemic), 04:260: follow-ups unanswered.

### 05-ffs-locality.md
- low, 05:110-125 (`make_large_file`): on a disk with no free data blocks the `while left > 0` loop never ends (`_put` returns 0 forever). Repro in `t_rand.py`: `FFS(2)`, 1000 blocks, hang. With one group `max()` of an empty list raises ValueError. Fix: stop when no group has space and raise `OSError("no space")`; add an assert for it. The demo path is not affected.
- low, 05:90-100: the placement of later chunks ("most free blocks") is the author's rule, not the chapter's 48 KB direct plus 4 MB per indirect rule that section 4 describes. Say so in a comment, or use the chapter's sizes.
- high (systemic), 05:202: follow-ups unanswered.
- Facts checked: chunk = R*P*F/(1-F) gives 409.6 KB, 3.6 MB, 39.6 MB; SEER "nearly 40%" and "another 25%" match ch. 41.5 text.

### 06-crash-consistency-fsck-journaling.md
- medium, section 1 and 4: the chapter's list of what fsck checks is missing (superblock sanity, free-block bitmaps against inodes, inode state, link counts, duplicate pointers, bad pointers, directory checks, `lost+found`). Interview question "what does fsck check?" has no answer here. Fix: add a 7-row table.
- low, 06:198: "Rubrik is a data-protection company" is a public fact but no Rubrik page was opened by this author. The Rubrik doc I opened (`/Users/nvchinta/Downloads/Rubrik_Interview Preparation Document - SWE (1) (1).pdf`, first lines) says the mission is to "secure the world's data" and "uphold data integrity". Fix: cite that doc and keep the "my reading" tag.
- medium, section 5 (06:70-135): the simulator only crashes at prefixes of a fixed order. It does not model the disk reordering the journal writes, except in `unordered_commit_bad_cases`. The claim "both correct protocols survive a crash at every point" is true only under the barrier assumption. Fix: add one sentence saying so, and one assert that `ordered` with the D write moved after TxE fails (already shown by `bad-ordered`).
- high (systemic), 06:208: follow-ups unanswered (journal checksum, metadata vs data journaling, CoW, revoke).
- Facts checked: 8 crash cases, 8 data-journaling writes, 7 ordered writes, bad subsets 5 of 32 (recomputed by hand), TxE alone in a 512-byte sector.

### 07-log-structured-fs-and-ssds.md
- medium, 07:165-215 (`LogFTL`): raises `IndexError` (`free[0]` on an empty list) on random workloads. Repro: `t_ftl2.py`: seed 0, `rng.randrange(6)`, fails at write 100 with `next_free [4,1,4,4,1,4,4,4]`; 100 of 100 seeds fail for working sets 6 to 24 pages. The demo passes only because `i % 6` is cyclic. A partly filled block is abandoned when `cur` moves during GC, so free blocks leak. Fix: when `cur` is replaced, treat a partly filled block as the next `cur` only after it fills, or keep a free list; add an assert with `random.Random(1)` over a 6-page and a 16-page working set. Until fixed, say in the text that the sim only supports a hot cyclic workload.
- medium, 07:303 and 07:289: crash recovery for LFS (ch. 43.12) is named only as "read it again". The author log says it was not read. Missing: checkpoint region written at both ends alternately with timestamps, roll-forward from the last checkpoint, and the "recursive update problem" (the wandering tree) that the imap solves. Fix: add a short section with these three points and a 3-line demo using `MiniLFS.crash` plus a roll-forward that replays `log[cr["end"]:]`.
- medium, section 4: ch. 44 items not taught: SSD versus HDD numbers (Fig. 44.4: random write beats random read because of the log), cost per GB, flash reliability (disturbance, wear). Add a 4-row table. Data in the lesson that is right: latencies match Fig. 44.2 (SLC 25/200-300/1500-2000, MLC 50/600-900/~3000, TLC ~75/~900-1350/~4500 us), 10,000 and 100,000 P/E cycles, 1 GB mapping table for 1 TB, 44.55 ms vs 0.6 ms (74 times), write amplification 64.
- low, 07:276-278: "log WA 1.0" is the best case; the text says so. Add a hot/cold mixed run that shows WA above 1 once the sim is fixed.
- high (systemic), 07:303: follow-ups unanswered (TRIM, overprovisioning, WA, crash consistency of a log).

### 08-data-integrity-checksums.md
- low, section 5 code: `Store.write(..., lose_on=0)` updates `parent` even when the write is lost, which is the intended model. Add that comment on the line above.
- low: follow-up "end-to-end checking" at 08:262 has no answer (see systemic finding); answer is in 10 section 1 (end-to-end argument) so link it.
- Facts checked: failure rates 9.40/1.40 (LSE) and 0.50/0.05 (corruption); Fletcher mod 255; 8 bytes per 4 KB is 0.19% (book) and 0.195% (computed); RAID-DP second parity. Random test: 500 single-copy corruptions always detected and repaired.

### 09-python-file-io-pread-pwrite-mmap.md
- medium, 09:360-383 (Demo C `PersistentStack`): the comment says "item first, then the count: a crash in between keeps the old stack", but `push` writes both stores and calls `flush()` once at the end (09:373). Pages can reach the file in any order, so the ordering claim is false; `pop` has the same shape. Fix: call `self.m.flush()` after the item write and again after the count write, and say in one line that `msync` ordering is the only guarantee (macOS also needs `F_FULLFSYNC`). The Python mmap docs (opened) say only that `flush()` writes changes back to the file.
- medium, section 6 (09:~330): the "Common mistakes" bullet about `ftruncate` is confusing ("Writes at a far offset still work, but if the thread for the last range fails... the file is shorter"). Fix: say "set the size first so a failed worker leaves a file of the right size with holes, and `pread` of the dest works".
- low: add the Linux caveat that `pwrite` on a file opened with `O_APPEND` appends and ignores the offset (known Linux behavior; not in the Python docs; mark [GUESS] or cite pwrite(2)). It is a good A12 follow-up.
- low, 09:321-324: the error test copies from a directory. `fstat(dir).st_size` is not guaranteed nonzero on every file system; if it is 0 the copy "succeeds" and the demo prints `expected an OSError`. Use a missing source path (`FileNotFoundError`) for a portable test.
- low, 09:19: "Python releases the GIL during blocking I/O (from my memory)". Python glossary and `threading` docs cover this; cite the glossary entry "global interpreter lock".
- low, 09:~104: "you cannot map an empty file" is stated for all systems; the Python mmap docs say only Windows raises for an empty file. The code raising `ValueError` on macOS is CPython's own check. Keep, and mark "checked on macOS".
- medium, missing: no 45-minute talk track for the lesson most likely to become code (A11/A12 hold the full answers, so only a pointer is needed). Add a 6-line talk track here (clarify, single thread, split ranges, pread/pwrite loops, errors and join, fsync and verify).
- high (systemic), 09:459: follow-ups unanswered (choose N, huge file, network file system, verify the copy, crash in the middle, mmap, Windows).
- Facts checked against the Python 3.12 `os` docs: `os.pread(fd, n, offset)` leaves the offset unchanged, returns `b""` at EOF, "Availability: Unix"; `os.pwrite` returns bytes written (so short writes must loop, as the lesson does); `os.fsync` docs say flush the Python buffer first (lesson does); `os.fdatasync` "not available on MacOS". `fcntl.F_FULLFSYNC` is not in the fcntl page I searched; the claim rests on `hasattr` on this Mac plus memory (see section 5).

### 10-distributed-systems-basics.md
- medium, section 6: the key table is in memory. A crash between "apply" and "save reply" repeats the effect. Interview follow-up: "persist the key and the effect in one atomic write" (ties to lessons 03 and 06). Add 3 lines.
- medium: no case for "same key, different payload". The server should return an error (Stripe-style conflict), not the saved reply. Add one assert.
- low, section 1: ch. 48.4 "communication abstractions" (distributed shared memory versus message passing, why DSM faded) is not mentioned. Add 2 lines.
- low, 10:274 and 10:299: see GUESS table.
- Facts checked: 0.49 success per try, about 2.04 tries, 0.21 work-done-reply-lost; 20 duplicates expected (I computed 21.4 for 50 calls); backoff 100+200+400+800 = 1.5 s after 5 tries.

### 11-nfs.md
- low, 11:124: the [GUESS] on `open` is settled by dist-nfs 49.9: "a subsequent open from another node will see the latest file version". Remove the GUESS, keep "real clients differ".
- low: the table at section 5 and MCQ 4 are consistent. No problem found in the file handle (volume, inode, generation), MKDIR example, Voltaire's Law, battery-backed write buffering (all match ch. 49).

### 12-afs.md
- low, section 5/6: the chapter's Figure 50.4 workload comparison (8 workloads, large-file re-read AFS faster by Lnet/Ldisk, large-file single read and overwrite slower) is summarized in four bullets (12:42-48) but has no table. Add a 4-row table: re-read large file, sequential overwrite, append, small file read.
- low: 20 versus 50 clients per server, Venus/Vice, FID with uniquifier, last closer wins, callbacks in memory lost on crash: all match ch. 50. The `afs.py` simulator README exists (I fetched `dist-afs/README.md`); the author did not run it; running it is optional.

### 13-security-authentication-access-control.md
- medium, 13:263-267 (demo asserts): the TOTP check never tests a code. `assert int(1000 // 30) != int(1030 // 30)` tests Python division, and `sha256(b"pw") == sha256(b"pw")` tests nothing. Fix: use the RFC 4226 test vector: secret `b"12345678901234567890"`, counters 0, 1, 2 give `755224`, `287082`, `359152` (I ran the lesson's `hotp` on it and it matches), then assert `totp` differs across a 30 s boundary for that secret.
- low: no wrong-guess limit or lockout demo, but section 1.4 step 5 teaches it. Add a 6-line counter to `PasswordStore.check` (lock after 5 failures) with an assert.
- low, section 1.4: ch. 54.6 biometrics and 54.7 non-human authentication get one table row each and a pointer. Add 3 lines on biometrics' main limit (cannot be revoked) and on machine authentication using keys (links to 14).
- low, section 1.5: `sudo`, RBAC role switching and `chmod`/`umask` appear in ch. 55.6 but only RBAC and setuid are covered.
- Facts checked: Saltzer and Schroeder list, 9-bit Unix ACL, salt 32 or 64 bits, MAC vs DAC, ACL vs capability table. The demo prints no secret; all secrets come from `secrets.token_bytes` and are never printed. The literal "correct horse battery staple" is a public example string, not a real credential.

### 14-cryptography-and-distributed-security.md
- medium, 14:350: "Security is a side topic at Rubrik" has no source. The SDE2 pack text I extracted has no line on security, encryption or authentication; the Rubrik doc says the mission is "Zero Trust Data Security" and lists "malicious insiders" and "cyberattacks". The pack does list C7 "Immutable, retention-locked storage that survives a compromised admin" (secondary source). Fix: replace with "[GUESS] security is a follow-up topic: the pack has one prompt (C7) and the Rubrik doc describes the business in security terms."
- medium, 14:~274 (demo): the same `key` is used for the HMAC check, the toy cipher and the channel. Key reuse across purposes is a classic mistake that a reviewer may flag. Fix: derive `enc_key` and `mac_key` with `hmac.new(key, b"enc"|b"mac", sha256)`, and say so.
- medium, `SecureChannel` is called "TLS-shaped" but only MACs; it does not encrypt. Fix: encrypt with the toy cipher then MAC (encrypt-then-MAC) or rename.
- low, section 1.4/1.5: `ssh`, key rotation by re-wrapping and envelope encryption are in follow-ups but have no demo. Add a 10-line envelope-encryption block (data key wrapped by a key-encryption key) because backup encryption is the likely Rubrik question.
- low: ch. 56.5 (cracking cryptography) and 56.8 (cryptographic capabilities) get one line each. Lesson 13's capability demo uses an HMAC ticket, which is the 56.8 idea; link it.
- Facts checked by hand: DH with p = 23, g = 5, private 6 and 15 gives 8, 19, shared 2; AES-128 brute force about 2^127; HOTP code path matches RFC 4226.

### 15-storage-snapshots-backups-retention.md
- high, 15:232-250 (`BackupStore.expire`): a locked backup is skipped for deletion, but it is not added to `keep`, so its parents are deleted. Repro (`t15.py`): full `f` at t=1, incremental `i` at t=2 with `lock_for=100`; `expire(now=60, keep_days=5)` returns `['f']`; `restore('i')` then raises `KeyError: 'f'`. Random model: 2000 trials with up to 8 backups, parents and locks: 222 leave a backup that cannot be restored. The lesson's own rule (section 1.3) says "no kept backup needs it", and a locked backup is kept. Fix: `keep = {b for b, r in backups.items() if r["time"] >= cutoff or r["locked_until"] > now}`. Add an assert for the repro and a randomized check "every survivor restores". This is the A02 question, so the demo should be right.
- medium, 15:~321-324: the replication check builds `replica` and `primary` from the same dict, so the assert cannot fail. Fix: build the replica from a separate copy, flip one byte in it, and assert that the checksum comparison finds exactly that block.
- low, section 1.6 and the pack: the pack's HLD prompts for sync (see add list 17) are not covered; lesson 15 says "compare copies with checksums" in one line.
- low, 15:~45 (S3 Object Lock facts): author says it opened the AWS page. My fetch of `docs.aws.amazon.com/AmazonS3/latest/userguide/object-lock.html` returned only a JavaScript shell, so I could not re-check the "403 on permanent delete" detail; the rest (WORM, retain-until date, compliance versus governance, legal hold, versioned buckets only) agrees with what I know of the page. Mark the 403 sentence [GUESS] or re-verify.
- Facts checked: 30,000 GB versus 1,580 GB (19 times), 5,500 GB weekly full plan, day 1 full kept to day 37 (6 extra days), scrub 100 TB at 1 GB/s is 28 hours, 0.2% checksum overhead. Every Rubrik product sentence is marked [GUESS] (15:7, 15:82, 15:394), as asked.

### 16-labs-and-xv6-appendices.md
- low, 16:141 [GUESS] on the `wzip` file format is settled: `initial-utilities/README.md` in ostep-projects says "write out a 4-byte integer in binary format followed by the single character" and "5-byte entries". Endianness is not stated there. Update the text and keep "little-endian (x86)" as your choice.
- low, 16:56: `INSTALL-xv6.md` is openable (I fetched it: it starts with cloning `mit-pdos/xv6-public`). The text says "not opened". Open it and summarize the setup in 5 lines, or keep it optional.
- low, 16:107: hours are marked [GUESS]; fine.
- Facts checked: Appendix section lists match the PDFs: F.1 to F.9, G.1 to G.8, H.1 to H.11; "six or seven projects in a 15-week semester". Week plan links resolve.

## 4. Coverage matrix

Status: full = taught with a demo or table and MCQs; merged = taught inside a lesson that also covers other chapters; survey = named and summarized only; missing = no lesson.

| OSTEP chapter or Rubrik topic | File | Status | Gap |
|---|---|---|---|
| 35 Dialogue on persistence | 01-io-devices | merged | one paragraph, fine |
| 36 I/O devices | 01-io-devices | full | follow-up answers |
| 37 Hard disk drives | 02-hard-disks-and-raid | full | track skew, multi-zone, drive cache, SPTF detail not taught |
| 38 RAID | 02-hard-disks-and-raid | full | additive parity and RAID 1 consistent update unanswered |
| 39 Files and directories | 03-files-and-directories-syscalls, 09 | merged | symlinks, permission bits, readdir, mount missing |
| 40 File system implementation | 04-file-system-implementation | full | create breakdown vs figure, no allocation policy |
| 41 FFS | 05-ffs-locality | full | none beyond the hang |
| 42 FSCK and journaling | 06-crash-consistency-fsck-journaling | full | fsck checks list missing |
| 43 LFS | 07-log-structured-fs-and-ssds | merged | crash recovery, wandering tree missing |
| 44 Flash SSDs | 07-log-structured-fs-and-ssds | merged | SSD vs HDD table, reliability, LogFTL bug |
| 45 Data integrity | 08-data-integrity-checksums | full | none |
| 46 Dialogue (summary) | 08-data-integrity-checksums | merged | one paragraph, fine |
| 47 Dialogue on distribution | 10-distributed-systems-basics | merged | fine |
| 48 Distributed systems | 10-distributed-systems-basics | full | DSM aside missing; persisted keys |
| 49 NFS | 11-nfs | full | none |
| 50 AFS | 12-afs | full | Fig. 50.4 table |
| 51 Dialogue (summary) | 10-distributed-systems-basics | merged | fine |
| 52 Dialogue on security | 13-security-authentication-access-control | merged | one paragraph, fine |
| 53 Intro security | 13-security-authentication-access-control | full | TCB, hardware support only touched |
| 54 Authentication | 13-security-authentication-access-control | full | biometrics, non-humans survey |
| 55 Access control | 13-security-authentication-access-control | full | sudo, umask missing |
| 56 Cryptography | 14-cryptography-and-distributed-security | full | cracking (56.5) and capabilities (56.8) survey |
| 57 Distributed system security | 14-cryptography-and-distributed-security | full | SSH, session cookies survey |
| App. E Dialogue on labs | 16-labs-and-xv6-appendices | survey | fine |
| App. F Lab tutorial | 16-labs-and-xv6-appendices | survey | gdb, Makefile survey only; author skimmed F.1 to F.6, F.8 |
| App. G Systems labs | 16-labs-and-xv6-appendices | full | table of 8 projects, plan |
| App. H xv6 labs | 16-labs-and-xv6-appendices | full | table of 11 projects; INSTALL-xv6 unread |
| Rubrik doc: I/O | 01-io-devices, 09 | full | |
| Rubrik doc: memory management (heap, stack, paging, VM, caching) | not in 3-persistence | n/a | owned by 1-virtualization |
| Rubrik doc: scheduling, time-keeping | not in 3-persistence | n/a | time-keeping has no lesson in this folder; check 2-concurrency |
| Rubrik doc: "thread-safe data structures with only basic thread constructs" | 09-B, 10 | partial | files use only Thread, Lock, Condition |
| Pack Tier 1.8: parallel file I/O at an offset, copy and sync | 09 + A11/A12 | full | large-file transfer design not taught |
| Pack Tier 2 HLD: large file transfer and sync | none | missing | add 17 |
| Pack HLD: sync two 32 GB versioned maps, at most 5% differ | none | missing | add 17 |
| Pack HLD: most-frequent-word on crash-prone VMs | none | missing | add 18 |
| Pack HLD: fault-tolerant log pipeline, message queue | none | missing | add 18 |
| Pack HLD C7: immutable retention-locked storage vs compromised admin | 15 (section 1.4) | merged | add a worked design answer (add 19) |
| Pack HLD: retries, idempotency, exactly or at-least once | 10 | full | |
| Pack D2: in-memory file system, multi-part | 03, 04 + D02 | full | |
| Pack D8: key-value store with snapshot and rollback | 15 + A17 | merged | CoW demo present |
| Pack D4/D5: leaderboard, directory-tree sizes | none (secondary) | out of scope | |
| Handoff Q12: atomic file mutations, lock granularity, consistency vs performance | 03, 04 | merged | add a thread-safe VSFS note with a per-inode lock |

## 5. [GUESS] and [CONFIRM] table

No [CONFIRM] tags exist in 3-persistence. Rows are every [GUESS] (grep `GUESS` returned 20 lines in 9 files) plus unmarked claims I found.

| file:line | Claim | Settled by a source? |
|---|---|---|
| 03:84 | `fdatasync` flushes data and only needed metadata; `fsync` flushes all metadata | Partly. Python `os.fdatasync` docs (opened): "Does not force update of metadata", not on macOS. Exact semantics need fdatasync(2) man page (not opened). |
| 08:252 | Link of checksums and scrubbing to Rubrik questions | Yes. Rubrik doc says "uphold data integrity"; pack says "storage-flavoured framing" is strong. |
| 10:98 | Many APIs keep idempotency keys about a day | Yes. Stripe API reference "Idempotent requests" (docs.stripe.com/api/idempotent_requests) says keys are pruned after at least 24 hours; one glossary says Adyen keeps 7 days (secondary, unverified). |
| 10:299 | Same, in the follow-ups | Same source as 10:98. |
| 10:274 | A15 ticket booking is a retry-safe booking question | Not settled. Open `A15-ticket-booking.md` and confirm; link exists. |
| 11:124 | Real NFS clients differ in how `open` revalidates | Yes. ch. 49.9 text (opened) promises only "a subsequent open from another node will see the latest file version". Remove the GUESS, keep the caveat. |
| 13:160, 13:185 | scrypt cost for real use | No source. Cite OWASP Password Storage Cheat Sheet (not opened by me; check before use). |
| 13:326 | A10 link is an access-control question | Not settled. Open `A10-resource-allocation-facility.md`. |
| 14:350 | "Security is a side topic at Rubrik"; marketing mentions encryption | Not settled. Pack has no security line (grep of extracted text: none). Rubrik doc (opened) describes the business in security terms ("Zero Trust Data Security"). Tag the first sentence [GUESS]. |
| 15:59 | Strong answer to the compromised-admin prompt | Opinion, labelled. Pack C7 settles only that the prompt exists. |
| 15:7, 15:82, 15:394 | How Rubrik's product works | Not settled and not claimed. Fine. |
| 15:~45 | S3 Object Lock facts, "403" | Page opened by the author. My fetch got only a JavaScript shell; "403" unverified. |
| 16:56 | xv6 setup needs Linux or VM and an emulator | Open: `INSTALL-xv6.md` (ostep-projects) is fetchable; it begins with cloning `mit-pdos/xv6-public`. |
| 16:107 | Hours in the plan | Own estimate; fine. |
| 16:141 | `wzip` format is a 4-byte count plus one byte | Yes. ostep-projects `initial-utilities/README.md` lines 236 to 241 and 279. |
| Unmarked: 06:198 | Rubrik is a data-protection company | Settled by the Rubrik doc (opened), add the cite. |
| Unmarked: 09:19 | CPython releases the GIL on blocking I/O | Python glossary entry on the GIL; not cited. |
| Unmarked: 09:~104 | Truncating a mapped file can crash a reader | No source; mark [GUESS]. |
| Unmarked: 03:86 | `F_FULLFSYNC` flushes the drive cache on macOS | `hasattr` only; the Python fcntl page I fetched does not mention it. Source: Apple `fsync(2)` man page (not opened). Mark [GUESS]. |
| Unmarked: 01:77-80 | 20 us interrupt cost | Labelled "assumed". Add [GUESS]. |

## 6. Add list

Manifest-style names, under `R/system-coding/lessons/3-persistence/` unless noted. Owner is the author of the nearest file.

| File | Scope (one line) | Source that needs it | Owner |
|---|---|---|---|
| 17-large-file-transfer-and-sync | Chunking, resumable transfer, per-chunk checksums, end-to-end check, rsync-style delta, Merkle-tree diff to sync two 32 GB versioned maps when at most 5% differ, with a Python Merkle diff demo | Pack Tier 2 HLD "large file transfer and sync" and the "sync two 32 GB maps, higher version wins" prompt; Tier 1.8 "large-file transfer design" | SC-L3b |
| 18-crash-prone-workers-and-log-pipelines | Most-frequent-word on VMs that can crash (checkpoint, idempotent partial results, retry), fault-tolerant log pipeline, at-least-once plus dedupe | Pack HLD list (most-frequent-word, fault-tolerant log pipeline, message queue) and "plan for a node dying mid-task" design stance | SC-L3b |
| 19-immutable-storage-design-answer | A spoken 45-minute design answer for pack C7 (WORM, separate credentials, two-person retention change, audit logs outside admin reach) built from lessons 14 and 15 | Pack C7; Rubrik doc mission text | SC-L3b |
| 03 (new section, same file) "Links, permissions, directories" | Hard vs symbolic links, `chmod`/`umask`, `os.scandir`, `rmdir`, mount | OSTEP ch. 39 | SC-L3a |
| 06 (new section) "What fsck checks" | 7-row table of fsck checks | OSTEP ch. 42.1 | SC-L3a |
| 07 (new section) "LFS crash recovery and the wandering tree" | Alternating checkpoints, roll-forward, recursive update problem, with a 3-line demo | OSTEP ch. 43 | SC-L3a |
| 07 (new table) "SSD versus HDD" | Fig. 44.4 numbers, cost, reliability | OSTEP ch. 44 | SC-L3a |
| 14 (new demo) "Envelope encryption" | Data key wrapped by a key-encryption key, rotate by re-wrapping | Pack C7, backup-at-rest follow-ups | SC-L3b |
| 09 (new section) "45-minute talk track" | Six-step script for A11/A12 | Author rules | SC-L3a |
| `R/system-coding/example-questions/` practice question "P3-01 persist-idempotency-key-store" | Make the lesson-10 key table crash-safe with one atomic write (rename or journal) | Pack "retries and idempotency", lessons 03, 06 | SQ owner of A11 |
| `R/system-coding/example-questions/` practice question "P3-02 backup-chain-expiry-with-locks" | Fix `expire` so locks, chains and retention agree; randomized check | Pack Tier 1.1 (A02), lesson 15 | SQ owner of A02 |
| `R/system-coding/example-questions/` practice question "P3-03 file-system-checker" | Write a checker for a toy inode table (link counts, bitmaps) | Appendix G.6, handoff Q12 | SQ owner of D02 |

## 7. Index rows the index owner must add or change

Owner of `L/00-index.md` is SC-L3a (I did not edit it).

1. `L/00-index.md` section "Lessons by SC-L3b": add the columns "OSTEP chapters" and "What you can do after it" and fill them: 10 = 47, 48, 51; 11 = 49; 12 = 50; 13 = 52, 53, 54, 55; 14 = 56, 57; 15 = framing over 43, 45, 56.7; 16 = Appendices E, F, G, H.
2. `L/00-index.md`: add rows for 17, 18, 19 (section 6) under SC-L3b and change "Suggested order and time" to put 10, 15, 17 in an "HLD storage" block after 06, 02, 08.
3. `L/00-index.md` "Which question files to practice with": add A02-dependency-graph-with-retention (after 15), D02 (also lesson 06 for atomic updates), A15-ticket-booking and A10-resource-allocation-facility only after confirming the links (GUESS rows in 10:274 and 13:326), and the three new practice questions P3-01 to P3-03.
4. `L/00-index.md` intro: change "chapters 35 to 46" to say "35 to 46 (L3a), 47 to 57 (L3b)" and add "Appendices E to H" so the range reads as the full OSTEP part III to the end.
5. `R/system-coding/lessons/00-index.md` (owner SC-L2) line 11: replace "I/O, disks, file systems, crash safety, file I/O at an offset, distributed basics" with "I/O, disks and RAID, file systems, crash safety, SSDs, integrity, file I/O at an offset, distributed file systems, security, storage framing, labs". Add rows to its topic table: "Disks, RAID" to 02, "Crash safety" to 06, "Distributed file systems" to 11 and 12, "Security basics" to 13 and 14, "Backup, retention, snapshots" to 15, "Large-file transfer and sync" to 17.
6. `R/00-start-here.md` (owner BEH) line 73: the description of `3-persistence` ("files, disks, crash safety") should add "distribution, security, backups".

## Not checked / limits

- I did not run the OSTEP homework simulators (`disk.py`, `raid.py`, `vsfs.py`, `ffs.py`, `fsck.py`, `lfs.py`, `ssd.py`, `checksum.py`, `afs.py`) and did not compare lesson numbers with their output.
- The candidate-report links in the handoff file: a test fetch of the LeetCode post in line 536 returned HTTP 403, so I could not read prompt wording from it; the handoff text itself has little on persistence (Q12 file system, A5).
- I read L3a lessons 01 to 09 closely and L3b lessons 10 to 16 by section with focus on numbers, demos and MCQs; MCQ answers in 10, 13 and 14 were spot-checked, not all 80 recomputed.
- S3 Object Lock page could not be re-read (JavaScript shell). Risk: the "403" sentence in lesson 15 stays unverified.
