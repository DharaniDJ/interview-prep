# Log: SC-L3b (OSTEP distribution and security, storage framing, labs)

Date: 2026-12-07. Python 3.12.9. No git commands. No subagents. Scripts run in `$KIROCREW_SCRATCH/demos` with `perl -e 'alarm shift; exec @ARGV' 60 python3 <file>.py`.

## Files written (all under `R/system-coding/lessons/3-persistence/`)

| File | OSTEP chapters | Demo script | Words (approx) |
|---|---|---|---|
| `10-distributed-systems-basics.md` | 47, 48, 51 | d10_retry_idem.py | 2,600 |
| `11-nfs.md` | 49 | d11_nfs.py | 2,800 |
| `12-afs.md` | 50 | d12_afs.py | 2,900 |
| `13-security-authentication-access-control.md` | 52, 53, 54, 55 | d13_auth_acl.py | 3,100 |
| `14-cryptography-and-distributed-security.md` | 56, 57 | d14_crypto.py | 3,400 |
| `15-storage-snapshots-backups-retention.md` | framing (43, 45, 56.7) | d15_snapshots.py | 3,850 |
| `16-labs-and-xv6-appendices.md` | App. E, F, G, H | d16_wzip.py | 2,900 |

I did not touch `00-index.md` (SC-L3a owns it). The demo scripts are embedded in each lesson; separate copies are in the scratch dir only.

## Script runs (real runs, all exit 0, asserts passed)

| Script | Result | Notes |
|---|---|---|
| d10_retry_idem.py | PASS | naive balance 700 vs 500; 117 attempts for 50 calls; 8-thread same-key test passes |
| d11_nfs.py | PASS | fake clock; 21 server requests |
| d12_afs.py | PASS | first run failed on my own wrong assert (TestAuth then Fetch is +2 messages); fixed. Second edit: renamed the comparison client to `UncachedBlockClient` and used 256-byte blocks (400 vs 1 messages) |
| d13_auth_acl.py | PASS | no secret printed |
| d14_crypto.py | PASS | first draft had two weak asserts (`or True`); made them exact after checking the results are fixed |
| d15_snapshots.py | PASS | first run failed (expiry test used a backup older than the cutoff); fixed the test data |
| d16_wzip.py | PASS | |

Thread use: only `threading.Thread` and `threading.Lock` (d10). No queue, concurrent.futures, Semaphore, Event, Barrier, Timer or pools. d11 to d16 are single-threaded, and each lesson has a "Thread note" saying what a lock would guard.

## Sources opened (every link)

OSTEP (all downloaded with curl, text extracted with PDFKit):

- https://pages.cs.wisc.edu/~remzi/OSTEP/dialogue-distribution.pdf (47)
- https://pages.cs.wisc.edu/~remzi/OSTEP/dist-intro.pdf (48)
- https://pages.cs.wisc.edu/~remzi/OSTEP/dist-nfs.pdf (49)
- https://pages.cs.wisc.edu/~remzi/OSTEP/dist-afs.pdf (50)
- https://pages.cs.wisc.edu/~remzi/OSTEP/dist-dialogue.pdf (51)
- https://pages.cs.wisc.edu/~remzi/OSTEP/dialogue-security.pdf (52)
- https://pages.cs.wisc.edu/~remzi/OSTEP/security-intro.pdf (53)
- https://pages.cs.wisc.edu/~remzi/OSTEP/security-authentication.pdf (54)
- https://pages.cs.wisc.edu/~remzi/OSTEP/security-access.pdf (55)
- https://pages.cs.wisc.edu/~remzi/OSTEP/security-crypto.pdf (56)
- https://pages.cs.wisc.edu/~remzi/OSTEP/security-distributed.pdf (57)
- https://pages.cs.wisc.edu/~remzi/OSTEP/dialogue-labs.pdf (App. E)
- https://pages.cs.wisc.edu/~remzi/OSTEP/lab-tutorial.pdf (App. F)
- https://pages.cs.wisc.edu/~remzi/OSTEP/lab-projects-systems.pdf (App. G)
- https://pages.cs.wisc.edu/~remzi/OSTEP/lab-projects-xv6.pdf (App. H)
- https://pages.cs.wisc.edu/~remzi/OSTEP/file-lfs.pdf (43, for lesson 15)
- https://pages.cs.wisc.edu/~remzi/OSTEP/file-integrity.pdf (45, for lesson 15)
- https://pages.cs.wisc.edu/~remzi/OSTEP/ (index page, link list; the page order gives 47 to 57 as numbered in the task)

GitHub:

- https://github.com/remzi-arpacidusseau/ostep-projects (README and folder list via API; READMEs of initial-utilities, processes-shell, concurrency-webserver, concurrency-pzip, concurrency-mapreduce, initial-kv, filesystems-checker, filesystems-distributed, initial-xv6, vm-xv6-intro)
- https://github.com/remzi-arpacidusseau/ostep-homework (folder list; READMEs of dist-afs and dist-nfs)

Other public page:

- https://docs.aws.amazon.com/AmazonS3/latest/userguide/object-lock.html (S3 Object Lock, for the immutability facts in lesson 15)

Local inputs: research pack PDF (text extracted; read the rows on A2, A17, D8, HLD C1, C6, C7, retries and idempotency follow-ups), `00-ai-rules.md`, the A02 and A17 question files (heads only, to link accurately), lesson 04 of L3a (for the format).

## Coverage of the requested content

- 10: unreliable networks, timeout, retry, idempotency, at-most/at-least/exactly-once, RPC, end-to-end argument, runnable retry demo. Done.
- 11: stateless protocol, idempotent operations, client caching, cache consistency, flush-on-close, attribute cache, server write buffering. Done.
- 12: whole-file caching, callbacks, consistency, crash recovery, scale, NFS vs AFS table. Done.
- 13 and 14: threat model (my framing, said so in the text), authentication (passwords, salt, hash, MFA), access control (ACL vs capability, least privilege), crypto (symmetric, public key, hashes, signatures), distributed security (TLS idea, key distribution, certificates, DH, MITM, replay). Demos use hashlib, hmac, secrets. No real secret printed.
- 15: snapshots, incremental backups, CoW, retention and expiry, immutability, checksums, replication, recovery chains; links A02 and A17.
- 16: what each lab and appendix teaches; 2-week plan with ostep-projects and homework simulators.

Each lesson has: chapters named at the top, plain-words idea, analogy, diagram (Mermaid and ASCII), the C idea, worked numbers, demo with brute force / thought process / better approach / complexity / thread note / real "Test run", common mistakes, "How it shows up in the interview" with question-file links, 5 MCQs with answers, follow-ups, a "Say it like this" box, and sources.

## What I skipped, did not check, or guessed

- **No Rubrik product page was opened.** Every claim about Rubrik's product is marked [GUESS] or avoided (lesson 15 says so).
- "Threat model" is not a heading in the OSTEP chapters; lesson 13 says it is my framing built from ch. 53.
- Delivery-semantics table (at-most/at-least/exactly), backoff and jitter, HMAC, certificate authority name, toy RSA and DH sizes, password-hash advice (scrypt, bcrypt, Argon2): general knowledge, marked in the text.
- Real NFS client behavior on `open` is simplified in my demo; the chapter only promises a later open sees the latest version. Marked [GUESS] in lesson 11.
- The NFS-style comparison in lesson 12's demo is an uncached worst case I made up. It is not an NFS measurement. The lesson says so.
- Lesson 16: only `dist-afs` and `dist-nfs` homework READMEs were opened. `afs.py` was **not run**. `INSTALL-xv6.md` was **not opened**, so xv6 setup steps are unknown. The `wzip` file format (4-byte count + 1 byte) is from my memory of the project and is marked [GUESS]; the project README must be checked.
- Hours in the 2-week plan are my estimate.
- OSTEP sections skimmed rather than read closely: ch. 54.5 to 54.7, 55.6, 56.5, 56.8, 57.6, 57.7, and the Lab Tutorial F.1 to F.6 and F.8 (I read headings and the debugging part).
- Links to files other owners write (E01, E02, M01 under example-questions; A10 and others) were not checked for content. A link check shows E01, E02 and M01 do not exist yet; all other links resolve. The links to A10 (lesson 13) and A15 (lesson 10) are my reading of the topic and are marked [GUESS] in the text.
- Sleep-based or timing-based tests: none. The NFS demo uses a fake clock, so it will not flake.
- The attribute-cache "3 seconds" is the chapter's "say 3 seconds" example, not a fixed rule.
