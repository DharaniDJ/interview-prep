# 15. Storage framing: snapshots, incremental backups, copy-on-write, retention, immutability, checksums, replication, recovery chains

**OSTEP chapters used:** this lesson is **framing**, not one chapter. It ties together ch. 43 (Log-structured File Systems, for "never overwrite in place" and garbage), ch. 45 (Data Integrity and Protection, for checksums and scrubbing), ch. 48 and 49/50 (retries, caching) and ch. 56 (at-rest encryption).
Sources I opened: [file-lfs.pdf](https://pages.cs.wisc.edu/~remzi/OSTEP/file-lfs.pdf), [file-integrity.pdf](https://pages.cs.wisc.edu/~remzi/OSTEP/file-integrity.pdf), [security-crypto.pdf](https://pages.cs.wisc.edu/~remzi/OSTEP/security-crypto.pdf), and one public vendor page: [Amazon S3 Object Lock docs](https://docs.aws.amazon.com/AmazonS3/latest/userguide/object-lock.html) (read the overview, retention periods, retention modes, legal holds and delete behavior).
Previous: [14-cryptography-and-distributed-security](14-cryptography-and-distributed-security.md). Next: [16-labs-and-xv6-appendices](16-labs-and-xv6-appendices.md). Index: [00-index](00-index.md).

> What I did **not** do: I did not open any Rubrik product page. Anything about how Rubrik's product works is marked [GUESS] and I make no claim about it. The ideas below are generic storage ideas. The interview questions that use them are in [A02-dependency-graph-with-retention](../../example-questions/A02-dependency-graph-with-retention.md) and [A17-snapshot-map](../../example-questions/A17-snapshot-map.md).

## 1. The idea in plain words

A backup system keeps **old versions of data** so you can go back in time. Each idea below answers one question.

| Word | Plain meaning | Question it answers |
|---|---|---|
| **Snapshot** | A frozen view of data at one moment | "What did it look like at 10:00?" |
| **Full backup** | A complete copy | "Can I restore from just this?" |
| **Incremental backup** | Only what changed since the **previous** backup | "How do I save space and time?" |
| **Recovery chain** | The full backup plus every incremental after it, up to the point you want | "What do I need to restore day N?" |
| **Copy-on-write (CoW)** | On a write, put the new bytes in a **new place**. Leave the old bytes alone. | "How do I take a snapshot fast?" |
| **Retention** | How long to keep each backup | "When may I delete?" |
| **Expiry** | Deleting backups past their retention, **safely** | "What do I delete, and what must stay?" |
| **Immutability** | Cannot be changed or deleted before a date, even by an admin | "What if someone tries to destroy the backups?" |
| **Checksum** | A small fingerprint stored with the data | "Is the data still what I wrote?" |
| **Replication** | A copy in another place | "What if this site is lost?" |

### 1.1 Snapshots and copy-on-write

Idea from OSTEP's LFS chapter: LFS "never overwrites in place". A new version of a block goes to a **new location**, and the inode map points to the new one. The old version stays on disk until it is cleaned up. The chapter calls the old versions **garbage**, and the cleaner **garbage collection**. It adds a note: a system that kept the old versions could let a user go back to old file versions, but LFS keeps only the latest live version. (A file system that keeps old versions is called a **versioning** file system. The chapter's summary says writing to unused space instead of overwriting is called **shadow paging** in databases and sometimes **copy-on-write** in file-system talk.)

A **CoW snapshot** is that idea on purpose: a snapshot is a **list of pointers** to blocks. Taking one copies the pointers (cheap), not the data (expensive). Later writes go to new blocks. The snapshot still points at the old blocks. Blocks that did not change are **shared** between the snapshot and the live data.

### 1.2 Incremental backups and the recovery chain

Day 1: full backup. Day 2: only blocks changed since day 1. Day 3: only blocks changed since day 2. To restore day 3, you need **day 1 + day 2 + day 3**, applied oldest first so newer blocks overwrite older ones. That list is the **recovery chain**.

Two consequences, both interview gold:

1. **One bad link breaks everything after it.** If day 2's data is corrupt, days 2 and 3 cannot be restored. So you want checksums, and you take new full backups now and then (or build a new full from the chain, a "synthetic full" [general knowledge]).
2. **You cannot delete a backup that a kept backup depends on.** If you keep day 3, you must keep day 2 and day 1, even if they are "past retention".

### 1.3 Retention and expiry

Retention rule: "keep for N days". Expiry rule (safe version):

> A backup may be deleted only if it is past retention **and** no kept backup needs it **and** it is not locked.

Which means the effective lifetime of a base backup is longer than its stated retention. Worked in section 5.

### 1.4 Immutability

Public example I opened: **S3 Object Lock**. It uses a "write-once-read-many" (WORM) model. Facts from the page:

- A **retention period** protects an object version until a retain-until date. After that it can be changed or deleted.
- Two modes. **Compliance mode**: no user, including the root user, can overwrite or delete the version, and the retention cannot be shortened. **Governance mode**: most users cannot, but users with a special permission can override it.
- A **legal hold** protects until someone removes it, with no end date, and is independent from retention.
- It only works on **versioned** buckets. A permanent delete of a locked version is refused [GUESS: the page says it returns an access-denied error; a reviewer could not re-open the page to confirm the exact "403" detail]. A simple delete adds a delete marker and does not remove the locked version.
- You can **extend** a retention period but not shorten it in compliance mode.

How this answers "a compromised admin": the lock is enforced by the **storage layer**, not by the admin's role, so even a stolen admin credential cannot delete early. The pack lists a practice prompt, "Immutable, retention-locked storage that survives a compromised admin" (secondary source, not a verbatim report). My reading of what a strong answer includes [GUESS, a design opinion]: write-once with a time lock the admin cannot shorten; **separate** credentials for writing and for deleting; a second approver for any retention change; audit logs stored outside the admin's reach; and a plan for the one path that remains (deleting the whole account or cluster).

### 1.5 Checksums and scrubbing (ch. 45)

- A **checksum** is computed when data is written and stored with it. On read, recompute and compare. A mismatch means corruption. The chapter notes it only **detects**; you still need another copy (replica, RAID, backup) to fix it.
- The chapter's example sizes: a checksum of about **8 bytes** per block of **4 KB** or bigger.
- **Misdirected write**: the disk writes the block to the wrong place. Fix: store a **physical id** (disk and sector) with the checksum.
- **Lost write**: the device says "written" but it was not. The chapter says a plain checksum cannot catch it, since the old block still matches its old checksum.
- **Scrubbing**: periodically read **every** block and verify checksums, because most data is rarely read and bit rot could affect all copies. The chapter says systems typically scan nightly or weekly.
- **End-to-end** checks (from [10](10-distributed-systems-basics.md)): verify at the final destination, not only in the middle.

Checksums here are about **accidents**. Against an attacker, use a keyed hash or signature (see [14](14-cryptography-and-distributed-security.md)).

### 1.6 Replication

Keep a copy elsewhere. Compare copies with **checksums**, not by sending all the bytes. Questions to ask: synchronous or asynchronous? What if the copies differ (the pack's HLD prompt says: "higher version wins")? How do you know the replica is not silently corrupt (scrubbing and checksums)? And replication copies **mistakes and deletes** too, so it is not a backup by itself [general knowledge]; you want versions or immutability on top.

### 1.7 Encryption at rest (ch. 56.7)

Data on disk can be stored encrypted (per file, per block, or whole device, as in full disk encryption). The key must **not** sit next to the data, or the OS (or anyone on the box) can read both.

### 1.8 What about Rubrik itself?

[GUESS] A backup product built on these ideas would let you take versioned snapshots, keep a chain, expire by policy, and lock data. I did not read any Rubrik material for this lesson. The interview prompts (A02, A17) test whether **you** can model the ideas in code.

## 2. Real-life analogy

A **photo album with transparent overlays** for a house renovation.

- First photo of the empty house = **full backup**.
- Each week you add an overlay showing **only what changed** = **incremental**.
- To see week 3, stack the base photo and overlays 1, 2, 3 = **recovery chain**.
- If overlay 2 is smudged, weeks 2 and 3 are lost = **a broken link**.
- Throwing away the base photo while keeping week 3 makes week 3 unreadable = **expiry must respect dependencies**.
- Putting the album in a **locked glass cabinet** that only opens on a set date, even for the owner = **immutability**.
- A photocopy at your sister's house = **replication**. A tiny barcode on each photo to check it is not faded = **checksum**.

| Story | Real part |
|---|---|
| Base photo | Full backup |
| Overlay | Incremental |
| Stack of overlays | Recovery chain |
| Smudge | Corruption in one link |
| Cabinet with timer | Retention lock |
| Barcode | Checksum |

## 3. Diagram

```mermaid
flowchart LR
    F[full d1] --> I2[inc d2] --> I3[inc d3] --> I4[inc d4]
    F10[full d10] --> I11[inc d11]
    R3((restore d3)) -.needs.-> F
    R3 -.needs.-> I2
    R3 -.needs.-> I3
```

```
Copy-on-write snapshot
 live:  [A][B][C]         snapshot S1 -> pointers to A B C   (no data copied)
 write B -> B'
 live:  [A][B'][C]        S1 still -> A B C ; A and C are shared, B stays for S1
```

```
Expiry with dependencies (keep 5 days, today = day 12, cutoff = 7)
 full d1 -- inc d2 -- inc d3      all older than cutoff, nobody newer needs them -> delete chain
 full d10                         kept
 if inc d11 existed and depended on d10, d10 stays even if it were old
```

## 4. The OSTEP C idea in a few lines

From the LFS chapter, the **liveness check** the cleaner uses to decide whether an old block is garbage (my paraphrase of the chapter's idea, not its exact code):

```c
// block D lives at address A, and the segment summary says it belongs to inode N, offset T
(N, T) = SegmentSummary[A];
inode  = Read(imap[N]);               // find the CURRENT inode for N
if (inode.block[T] == A) { /* D is live: copy it forward */ }
else                     { /* D is garbage: reclaim the space */ }
```

This is the same question your expiry code asks: "does anything still point at this?"

## 5. Worked numbers

All numbers below are **my illustration** (labelled estimate), not measurements.

A 1 TB (1,000 GB) volume that changes 2% (20 GB) per day, kept 30 days:

| Plan | Math | Space | Restore chain length |
|---|---|---|---|
| 30 full backups | 30 x 1,000 | 30,000 GB | 1 |
| 1 full + 29 incrementals | 1,000 + 29 x 20 | 1,580 GB (about 19x less) | up to 30 |
| Weekly full, daily incremental (about 5 fulls, 25 incrementals) | 5 x 1,000 + 25 x 20 | 5,500 GB | up to 7 |

Chain length is the **risk** and the **restore time** (you apply up to 7 steps instead of 1). The 5,500 GB plan is the trade-off between space and risk.

Dependency overhang (why expiry is subtle): weekly full on day 1, incrementals on days 2 to 7, "keep 30 days". The day 7 incremental expires at day 37. It needs the day 1 full. So the day 1 full must stay until day 37, not day 31. Extra storage time for the base = 6 days (my arithmetic).

Checksum overhead: 8 bytes per 4,096 bytes = 0.2% (8 / 4096 = 0.00195).

Scrub time: 100 TB at 1 GB/s read = 100,000 s = about 28 hours. A weekly scrub is feasible; a nightly scrub of that size is not on one disk stream [my arithmetic]. The chapter says systems typically scan nightly or weekly.

## 6. Runnable demo: incremental backups, chain restore, checksum check, safe expiry, immutability, CoW snapshot

**Brute force.** Store a full copy at every time point. Restore is easy. Space is huge. Expiry is trivial (delete old files).

**Thought process.**

- Store **only changed blocks** and a pointer to the **parent** backup.
- Restore = walk parents back to the full backup, apply **oldest first**.
- Every block has a checksum. Verify while restoring.
- Expiry = compute the **kept set** (backups newer than the cutoff). Mark everything on their chains as **needed**. Delete only what is not needed and not locked. "Kept" means recent **or** locked.
- Lock = a `locked_until` time. A locked backup counts as **kept**, so its whole chain stays too. (The first version of this demo skipped the locked backup but deleted its parent, and the restore then failed. A random check found it: see the Test run.)
- Snapshot = copy the dict of block references, not the data.

**Better approach.** The code below, with a random check against a simple model: 2,000 random chains with random times and locks, then `expire`, then every survivor must restore, the survivors must be exactly the kept set plus its ancestors, and nothing extra may stay. This is the same shape as [A02](../../example-questions/A02-dependency-graph-with-retention.md) (`add_dependency`, `find_recovery_chain`, `expire_backups`) and the snapshot idea in [A17](../../example-questions/A17-snapshot-map.md).

**Complexity.** `chain(b)`: O(length of chain). `restore(b)`: O(total blocks in the chain). `expire`: O(backups x chain length) in this simple version. You can do it in O(backups) by processing newest to oldest and marking parents once. `snapshot`: O(blocks) pointer copies, O(0) data copied.

**Thread note.** This version is single-threaded. In a service, `take`, `restore` and `expire` run at the same time. Danger: `expire` can delete a parent **between** `chain()` and the restore read. Guard `backups` with one `threading.Lock`, or restore from a copy of the chain taken under the lock (the GIL does not make "compute chain, then read blocks" atomic). Say what the lock guards: the `backups` dict and each record. Ask the interviewer which classes you may use.

```python
# Lesson 15 demo: incremental backups, recovery chains, checksums,
# retention with expiry, immutability, and copy-on-write snapshots.
# Generic storage ideas only. Nothing here describes any vendor's product.
# Single-threaded first. In a real service, one Lock guards `backups`.
import hashlib
import random


def checksum(data):
    return hashlib.sha256(data).hexdigest()


class BackupStore:
    def __init__(self):
        # id -> {"parent": id or None, "blocks": {block_no: bytes},
        #        "sums": {block_no: hex}, "time": int, "locked_until": int}
        self.backups = {}

    def take(self, bid, time, changed_blocks, parent=None, lock_for=0):
        """Full backup if parent is None, else incremental (only changed blocks)."""
        if parent is not None and parent not in self.backups:
            raise KeyError(parent)
        self.backups[bid] = {
            "parent": parent,
            "blocks": dict(changed_blocks),
            "sums": {n: checksum(b) for n, b in changed_blocks.items()},
            "time": time,
            "locked_until": time + lock_for,     # immutability window
        }

    def chain(self, bid):
        """Recovery chain: newest back to the full backup."""
        out = []
        while bid is not None:
            out.append(bid)
            bid = self.backups[bid]["parent"]
        return out

    def restore(self, bid):
        merged = {}
        # Oldest first, so newer blocks overwrite older ones.
        for b in reversed(self.chain(bid)):
            rec = self.backups[b]
            for n, data in rec["blocks"].items():
                if checksum(data) != rec["sums"][n]:
                    raise ValueError(f"checksum mismatch in {b} block {n}")
                merged[n] = data
        return merged

    def expire(self, now, keep_days):
        """Delete backups older than keep_days, unless a kept backup needs them
        or they are locked. Returns the ids deleted."""
        cutoff = now - keep_days
        # A locked backup is KEPT too, so its whole chain must stay (review RV-3 fix).
        keep = {b for b, r in self.backups.items()
                if r["time"] >= cutoff or r["locked_until"] > now}
        needed = set()
        for b in keep:
            needed.update(self.chain(b))         # whole chain of every kept backup
        deleted = []
        for b in sorted(self.backups):
            rec = self.backups[b]
            if b in needed or rec["locked_until"] > now:
                continue
            deleted.append(b)
        for b in deleted:
            del self.backups[b]
        return deleted


def diff_blocks(primary, replica):
    """Compare by checksum (small) instead of by bytes. Returns differing block numbers."""
    pa = {n: checksum(b) for n, b in primary.items()}
    ra = {n: checksum(b) for n, b in replica.items()}
    return sorted(n for n in pa.keys() | ra.keys() if pa.get(n) != ra.get(n))


class CowVolume:
    """Copy-on-write snapshot: a snapshot is a frozen list of block references."""

    def __init__(self, blocks):
        self.current = dict(blocks)              # block_no -> bytes (shared, not copied)
        self.snapshots = []

    def snapshot(self):
        # O(blocks) pointer copy, zero data copy.
        self.snapshots.append(dict(self.current))
        return len(self.snapshots) - 1

    def write(self, n, data):
        # New bytes go to a new object. Old snapshots still point to the old one.
        self.current[n] = data

    def read_snapshot(self, sid, n):
        return self.snapshots[sid][n]


if __name__ == "__main__":
    s = BackupStore()
    s.take("full-d1", time=1, changed_blocks={0: b"AAAA", 1: b"BBBB", 2: b"CCCC"})
    s.take("inc-d2", time=2, changed_blocks={1: b"bbbb"}, parent="full-d1")
    s.take("inc-d3", time=3, changed_blocks={2: b"cccc"}, parent="inc-d2")
    s.take("full-d10", time=10, changed_blocks={0: b"XXXX", 1: b"YYYY", 2: b"ZZZZ"})

    # Recovery chain and restore: three backups needed for day 3.
    assert s.chain("inc-d3") == ["inc-d3", "inc-d2", "full-d1"]
    assert s.restore("inc-d3") == {0: b"AAAA", 1: b"bbbb", 2: b"cccc"}
    # Incremental stores less: 1 block versus 3.
    assert len(s.backups["inc-d2"]["blocks"]) == 1

    # Checksums catch silent corruption at restore time.
    s.backups["inc-d2"]["blocks"][1] = b"bXbb"
    try:
        s.restore("inc-d3")
        raise AssertionError("corruption must be detected")
    except ValueError:
        pass
    s.backups["inc-d2"]["blocks"][1] = b"bbbb"        # repair for the next test

    # Retention: keep 5 days at time 12. Cutoff = 7. Only full-d10 is "kept".
    # Nothing in its chain needs the old ones, so the old chain can go.
    assert s.expire(now=12, keep_days=5) == ["full-d1", "inc-d2", "inc-d3"]

    # Retention must not break a kept chain: keep inc-d3 and the base must stay.
    t = BackupStore()
    t.take("f", 1, {0: b"A"})
    t.take("i1", 5, {0: b"B"}, parent="f")
    assert t.expire(now=6, keep_days=2) == []         # i1 is kept, so f is needed
    assert t.restore("i1") == {0: b"B"}

    # Immutability: a locked backup survives expiry even if old.
    u = BackupStore()
    u.take("old", 1, {0: b"A"}, lock_for=100)
    u.take("new", 58, {0: b"Z"})
    assert u.expire(now=60, keep_days=5) == []        # "old" locked until 101
    assert u.expire(now=200, keep_days=5) == ["new", "old"]
    # Unlocked at 200 and nothing newer to keep: both go.
    assert u.backups == {}

    # Regression for the review bug: a locked incremental must keep its parent.
    v = BackupStore()
    v.take("f", 1, {0: b"A"})
    v.take("i", 2, {0: b"B"}, parent="f", lock_for=100)
    assert v.expire(now=60, keep_days=5) == []
    assert v.restore("i") == {0: b"B"}

    # Random check against a simple model: after any expire, every survivor restores,
    # every locked or recent backup survives, and nothing extra is kept.
    rng = random.Random(42)
    for _ in range(2000):
        w = BackupStore()
        ids = []
        for n in range(rng.randint(1, 8)):
            parent = rng.choice(ids) if ids and rng.random() < 0.7 else None
            w.take(f"b{n}", rng.randint(1, 50), {rng.randint(0, 3): bytes([n])},
                   parent=parent, lock_for=rng.choice([0, 0, 10, 80]))
            ids.append(f"b{n}")
        now, keep_days = 60, rng.randint(1, 30)
        before = {b: dict(r) for b, r in w.backups.items()}
        # Simple model: the must-keep set is recent or locked backups plus their ancestors.
        must = set()
        for b, r in before.items():
            if r["time"] >= now - keep_days or r["locked_until"] > now:
                while b is not None and b not in must:
                    must.add(b)
                    b = before[b]["parent"]
        w.expire(now, keep_days)
        assert set(w.backups) == must
        for b in w.backups:
            w.restore(b)               # must not raise

    # Copy-on-write snapshot: later writes do not change old snapshots.
    vol = CowVolume({0: b"one", 1: b"two"})  # block 1 = b"two" (3 bytes)
    sid = vol.snapshot()
    vol.write(0, b"ONE")
    assert vol.read_snapshot(sid, 0) == b"one"
    assert vol.current[0] == b"ONE"
    assert vol.read_snapshot(sid, 1) is vol.current[1]  # unchanged block is shared

    # Replication check: a SEPARATE replica, one byte flipped, found by checksums only.
    replica_blocks = {n: bytes(b) for n, b in vol.current.items()}
    assert diff_blocks(vol.current, replica_blocks) == []
    replica_blocks[1] = b"tXo"          # silent corruption on the replica
    assert diff_blocks(vol.current, replica_blocks) == [1]
    print("all asserts passed")
```

**Test run:**

```
all asserts passed
```

## 7. Common mistakes

| Mistake | Why it hurts |
|---|---|
| Deleting an old base while a kept incremental needs it | Kept backup becomes unrestorable. Always compute dependencies first |
| Counting retention from the wrong time | Define: from creation, from completion? Ask |
| Deep copy for a snapshot | Slow and large. Copy pointers (CoW) |
| Mutating a snapshot's data in place | Breaks CoW. New bytes must go to new objects |
| Trusting a backup you never restored or verified | Run restore tests and scrubs |
| No checksum, or checksum stored only next to the data it protects, with nothing else | Cannot detect corruption, or lost writes slip by |
| Believing replication is a backup | It copies deletes and corruption too |
| Immutability enforced only by a role | A stolen admin role removes it. Enforce in the storage layer |
| Keys stored with encrypted data | Encryption gives nothing |
| Expiry and restore without a lock | A delete can race a restore |

## 8. How it shows up in the interview

This is the **domain** of the company, and the pack calls it out directly:

- **A2, "Dependency graph with retention"**: `add_dependency`, `find_recovery_chain`, `expire_backups`; "single-threaded first, then thread-safe". Tier 1 in the pack. See [A02-dependency-graph-with-retention](../../example-questions/A02-dependency-graph-with-retention.md).
- **A17 / D8, "Snapshot map" and "key-value store with snapshot and rollback"** (pack marks them secondary). See [A17-snapshot-map](../../example-questions/A17-snapshot-map.md); the algorithm cousin is B18 (see [B18-snapshot-array](../../../algorithm-coding/example-questions/B18-snapshot-array.md)).
- **HLD prompts** from the pack: "Sync two roughly 32 GB in-memory versioned hash maps across regions; at most 5% differ; minimise transfer; higher version wins" (use checksums per range, send only differing ranges), "Large file transfer and sync" (chunk, checksum, resume, end-to-end verify), and "Immutable, retention-locked storage that survives a compromised admin" (section 1.4). These are in the pack, not in the manifest.
- Related lessons: [08-data-integrity-checksums](08-data-integrity-checksums.md) (L3a), [07-log-structured-fs-and-ssds](07-log-structured-fs-and-ssds.md) (L3a), [06-crash-consistency-fsck-journaling](06-crash-consistency-fsck-journaling.md), [14](14-cryptography-and-distributed-security.md), [10](10-distributed-systems-basics.md).

**MCQs**

1. You keep day 3 (incremental). Day 1 is the full backup and is past retention. What do you do?
   (a) Delete day 1 (b) Keep day 1 (and day 2), because day 3 needs them (c) Delete day 2 only (d) Delete day 3
   **Answer: (b).**
2. A copy-on-write snapshot of a 1 TB volume takes about:
   (a) The time to copy 1 TB (b) The time to copy the block pointers, not the data (c) Zero, nothing is recorded (d) Two copies
   **Answer: (b).**
3. A checksum stored with a block can detect:
   (a) Corruption of the block (b) That the block has been replicated (c) That an attacker with write access changed both block and checksum (d) Network latency
   **Answer: (a).** Not (c): use a keyed hash or signature for that.
4. In compliance mode of an object lock (public S3 docs), who can delete a locked version before its retain-until date?
   (a) The root user (b) Any admin (c) No user (d) Anyone with a bypass permission
   **Answer: (c).** Governance mode allows bypass with permission.
5. Why is replication not a backup?
   (a) It is slower (b) It copies accidental deletes and corruption too (c) It uses more disk (d) It needs checksums
   **Answer: (b).**

**Likely follow-ups**

- "How do you make `expire` O(n)?" Process backups from newest to oldest; mark a backup and its parent as needed; one pass.
- "What if two backups depend on the same parent?" A DAG, not a list. Keep a parent if **any** kept backup reaches it (that is why A02 says "graph").
- "What about cycles?" A backup cannot depend on a later one. Reject an edge that creates a cycle.
- "How do you verify a backup?" Checksums on write and read, a periodic scrub, and test restores.
- "Thread safety?" One lock over the graph; short critical sections; never hold it while doing slow I/O; copy the chain under the lock.
- "How to make snapshot cheap?" CoW, with per-key version lists and binary search (see A17).

## 9. Say it like this

> "A snapshot is a frozen view. I make it cheap with copy-on-write. I copy the list of block pointers, and later writes go to new blocks, so the snapshot keeps the old ones. An incremental backup stores only the blocks that changed since its parent. To restore, I walk the chain back to the full backup and apply it oldest first, verifying checksums as I go. For retention, a backup may be deleted only when it is past its retention, no kept backup needs it, and it is not locked. So a base backup often lives longer than its own retention. For safety against an attacker or a mistake, I make backups immutable until a retain-until date, with the lock enforced by the storage layer, not by an admin role. I scrub with checksums, replicate, and test restores."

## 10. Sources

- OSTEP ch. 43 and ch. 45 (opened, extracted, relevant sections read: LFS garbage and liveness; data integrity checksums, misdirected and lost writes, scrubbing, overheads). Ch. 56.7 (at-rest encryption).
- [Amazon S3 Object Lock](https://docs.aws.amazon.com/AmazonS3/latest/userguide/object-lock.html): opened and read for the retention and lock facts above.
- Research pack (opened): rows A2, A17, D8, and HLD prompts C1, C6, C7.
- Not opened: any Rubrik product page. All "how Rubrik works" sentences are [GUESS].
- Numbers in section 5 are my own estimates, with the math shown.
