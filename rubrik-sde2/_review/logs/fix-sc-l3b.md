# Fix log: SC-L3b (apply RV-3 to lessons 10-16, add lesson 17)

Date: 2026-12-07. Python 3.12.9. No git commands, no subagents, no 00-index.md edited. Review read in full: `R/_review/review-rv-3.md`.

## Findings for my files

| Finding (review) | Severity | Result |
|---|---|---|
| 15-1: `expire()` deletes the parent of a locked backup | high | **Fixed first.** `keep` now includes locked backups, so their chains stay. Added a regression assert (the review's repro) and a 2,000-trial random check against a simple model (survivors = recent or locked backups plus ancestors; every survivor restores). I also ran the OLD `expire` against the new test: it fails on the regression assert, so the test catches the bug. Lesson text updated (thought process, "better approach") |
| 15: replication check cannot fail | medium | **Fixed.** New `diff_blocks`; builds a separate replica, flips a byte, asserts the checksum comparison finds exactly that block |
| 15: S3 "403" sentence unverified | low | **Kept as [GUESS]** inside the sentence (I could not re-open the page as rendered text either; the review said the same) |
| 10: key table in memory, crash between apply and save | medium | **Fixed** with practice exercise P3-01 as section 6b: append-only journal with CRC, torn-tail recovery, fsync before reply, atomic-rename alternative explained. Runnable `d10b_keystore.py` with a 200-trial random crash check against a sum model |
| 10: same key, different payload | medium | **Fixed.** Server saves the amount and raises on a mismatch; assert added |
| 10: ch. 48.4 DSM aside | low | **Fixed** (short paragraph, from the chapter text I read) |
| 10: [GUESS] at lines 98 and 299 (key lifetime) | low | **Settled** with the Stripe idempotency page, which I opened (24 hours at least; params compared) |
| 10: [GUESS] A15 link | low | **Settled.** Opened A15: it is about seat holds; I kept the link and said only the retry part applies |
| 11: [GUESS] on `open` | low | **Fixed.** Replaced with the chapter 49.9 sentence; kept "real clients differ" as a caveat |
| 12: Fig. 50.4 table | low | **Fixed.** 4-row table (first read, large re-read, overwrite, small part of a big file) |
| 13: TOTP assert tests nothing | medium | **Fixed.** Asserts the three RFC 4226 test codes (755224, 287082, 359152) from the review note; my run matches. I did not open the RFC |
| 13: no lockout | low | **Fixed.** Lock after 5 failures, assert added |
| 13: biometrics, non-humans, sudo/umask | low | **Fixed** (a few lines each, from ch. 54.6 and 55.6 text I read) |
| 13: [GUESS] scrypt cost | review named OWASP | **Settled.** Opened the OWASP Password Storage Cheat Sheet; text and code comment now give its numbers |
| 13: [GUESS] A10 link | low | **Fixed.** Opened A10: it is queued exclusion, not security. Removed the link and said so |
| 14: "security is a side topic" unsourced | medium | **Fixed.** Now marked [GUESS] with the evidence: one pack prompt (C7) and the Rubrik doc's wording (opened) |
| 14: one key for HMAC, cipher and channel | medium | **Fixed.** `derive()` makes separate enc and MAC keys |
| 14: channel called TLS-shaped but only MACs | medium | **Fixed.** Encrypt-then-MAC, MAC checked before decrypt; test confirms the payload is encrypted and a flipped bit fails |
| 14: envelope encryption demo (also conductor decision) | low | **Added.** `KeyVault`, `seal`, `unseal`, `rotate`; rotation keeps the ciphertext bytes unchanged; no secret printed. Text in section 6b |
| 14: 56.5 and 56.8 survey | low | **Partly.** Added a link from lesson 13's capability demo to ch. 56.8. Did not expand 56.5 (cracking): skipped, one line already present |
| 16: [GUESS] on wzip format | low | **Settled.** Opened the `initial-utilities` README: 4-byte binary integer plus the character, 5-byte entries. Byte order is not stated; I say little-endian is my choice |
| 16: INSTALL-xv6 not opened | low | **Fixed.** Opened it; 5-step summary added; marked not run |
| 16: add lesson 17 link | n/a | Added to day 13 of the plan |
| New lesson 17 (conductor decision) | n/a | **Written.** Chunking, resume, per-chunk checksums, end-to-end check, rsync delta, Merkle diff, A11 and A12 links; three runnable demos |

Not touched (not mine): findings for lessons 01 to 09 and 00-index.md; lessons 18 and 19 (parked by the conductor); the new practice questions P3-02 and P3-03 (other owners).

Skipped or limited, with reasons:

- Review item "14: 56.5 cracking cryptography" expanded: skipped, low value for the interview.
- Review item "13: TCB and hardware support" not asked for in the findings list for my files beyond the table; skipped.
- Review item "10: case for chapter 48.4" done; item "15: section 1.6 sync pointer" is now covered by lesson 17, and I did not add more text to 15 beyond the replication demo.
- I did not re-verify the S3 Object Lock page.
- RFC 4226 and the Merkle-tree description were not opened (marked [general knowledge] or credited to the review note).

## Run results

Command: `perl -e 'alarm shift; exec @ARGV' 60 python3 <file>.py`, three full passes after the final edits (exit codes all 0 in all three passes).

| Script (embedded in lesson) | Result | Random check |
|---|---|---|
| d10_retry_idem.py (10) | PASS x3 | 8-thread same-key test; conflict assert |
| d10b_keystore.py (10) | PASS x3 | 200 random-crash trials vs sum model |
| d11_nfs.py (11) | PASS x3 | fixed fake clock (no timing flake) |
| d12_afs.py (12) | PASS x3 | none |
| d13_auth_acl.py (13) | PASS x3 | RFC test vectors, lockout |
| d14_crypto.py (14) | PASS x3 | tamper, replay, envelope rotate |
| d15_snapshots.py (15) | PASS x3 | 2,000 random chains vs model; old buggy `expire` confirmed to fail |
| d16_wzip.py (16) | PASS x3 | round trip on 6 samples |
| d17a_transfer.py (17) | PASS x3 | 30 seeds, shuffled order, random crash points |
| d17b_rsync.py (17) | PASS x3 | rolling sum vs fresh sum at every offset; 200 random edits |
| d17c_merkle.py (17) | PASS x3 | 300 random replica pairs vs highest-version model |

First-run failures I fixed along the way (my own code): d17b asserted sent bytes below one tenth, but 16-byte blocks make copy instructions 25 percent of the file. I now assert the literal bytes and explain the 4-bytes-per-16-byte-block overhead. d17c: my first random check used values that could tie on equal versions; the value is now a function of key and version, and the check compares full state with the model.

Real output is pasted under "Test run" in each lesson (the build script replaced the code and output blocks from the files that ran).

Thread use: only `threading.Thread` and `threading.Lock` (d10 retry demo). Every other script is single-threaded, and each lesson has a "Thread note" that says what a lock would guard. None use queue, concurrent.futures, Semaphore, Event, Barrier, Timer or pools (grep over the files found none).

## Checks

- **Link check:** all relative links in lessons 10 to 17 resolve to files on disk (script run; 0 missing). The three earlier-missing links (E01, E02, M01) exist now.
- **Em dashes:** 0 in lessons 10 to 17.
- **[GUESS] markers:** kept for the S3 detail, my hours estimate, rsync-tie-break idea, all Rubrik product statements, and the "security is a follow-up topic" claim.
- **No real secret printed:** all keys come from `secrets` and are never printed; the only literals are public test strings (RFC test key, example password phrase).

Files changed: `10-distributed-systems-basics.md`, `11-nfs.md`, `12-afs.md`, `13-security-authentication-access-control.md`, `14-cryptography-and-distributed-security.md`, `15-storage-snapshots-backups-retention.md`, `16-labs-and-xv6-appendices.md`, new `17-large-file-transfer-and-sync.md` (all under `R/system-coding/lessons/3-persistence/`).

Note for the index owner (SC-L3a): add a row for 17 with chapters "48, 45, 49/50 (framing)" and "what you can do after it": explain chunked resumable transfer, an rsync delta and a Merkle diff.
