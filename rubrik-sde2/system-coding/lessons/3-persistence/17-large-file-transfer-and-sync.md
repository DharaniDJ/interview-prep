# 17. Large-file transfer and sync: chunks, resume, checksums, rsync deltas, Merkle diff

**OSTEP chapters used:** ch. 48 (Distributed Systems: timeout/retry, checksums, the end-to-end argument), ch. 45 (Data Integrity and Protection: checksums, scrubbing), ch. 49 and 50 (NFS and AFS: block versus whole-file transfer). This lesson is **framing** for two prompts in the research pack, not one chapter.
Sources I opened: [dist-intro.pdf](https://pages.cs.wisc.edu/~remzi/OSTEP/dist-intro.pdf), [file-integrity.pdf](https://pages.cs.wisc.edu/~remzi/OSTEP/file-integrity.pdf), [dist-nfs.pdf](https://pages.cs.wisc.edu/~remzi/OSTEP/dist-nfs.pdf), [dist-afs.pdf](https://pages.cs.wisc.edu/~remzi/OSTEP/dist-afs.pdf), the research pack (rows C1 and C6, Tier 1 item 8, Tier 2 HLD line) and one public page: [the rsync technical report, rolling checksum section](https://rsync.samba.org/tech_report/node3.html).
Previous: [16-labs-and-xv6-appendices](16-labs-and-xv6-appendices.md). Index: [00-index](00-index.md).

## 1. The idea in plain words

The pack lists two prompts that belong here (pack, opened):

- **C1:** "Transfer a very large binary file between systems; extend to synchronising updates."
- **C6:** "Sync two roughly 32 GB in-memory versioned hash maps across regions; at most 5% differ; minimise transfer; higher version wins."
- Tier 1, item 8: "Parallel file I/O at an offset (pread / pwrite), file copy and sync, large-file transfer design." So the **coding** half is [A11-parallel-file-copy-pread-pwrite](../../example-questions/A11-parallel-file-copy-pread-pwrite.md) and [A12-file-read-write-at-offset](../../example-questions/A12-file-read-write-at-offset.md), and the **design** half is this lesson.

Whether Dharini gets a design round is not certain. The Rubrik interview document I opened has a System Design section marked "for senior engineers only" (its lines 28 to 35), so treat the design half of this lesson as a short read, and the coding half (A11, A12) as the priority.

### 1.1 Moving one huge file

Start with the failure list (lesson [10](10-distributed-systems-basics.md)): the link drops, a packet flips a bit, the sender or receiver crashes, the disk lies. A 100 GB copy that restarts from zero after every failure never finishes. The design:

| Step | What | Why |
|---|---|---|
| 1. **Chunk** | Cut the file into fixed-size chunks (for example 8 MiB) | A failure costs one chunk, not the whole file. Chunks can go in parallel. |
| 2. **Manifest** | Sender makes a list: file size, hash of each chunk, hash of the whole file | The receiver knows what "correct" means for each chunk |
| 3. **Per-chunk check** | Receiver hashes each chunk it gets and compares | Catches network corruption early, retry only that chunk |
| 4. **Write at an offset** | Receiver `pwrite`s the chunk at `index * chunk_size` | Chunks can arrive in any order, in parallel (lesson [09](09-python-file-io-pread-pwrite-mmap.md)) |
| 5. **Durable progress** | After `fsync` of the data, record "chunk i is done" in a small file, replaced atomically (`os.replace`) | A crash resumes from the done list. Write data first, then the note |
| 6. **Retry with backoff** | Timeout, then ask again for the **same** chunk | Idempotent: a chunk write at a fixed offset can be repeated safely |
| 7. **End-to-end check** | At the end, re-read the whole file **from the receiver's disk** and compare with the sender's whole-file hash | The chapter's end-to-end argument: per-chunk checks cannot see a bad disk write or a bug in your own code |

Why the last step, in the chapter's words: bytes can be corrupted in memory before they are sent, or when the receiver writes to disk. The fix is to read the file back on the receiver, compute a checksum and compare it with the sender's (ch. 48, aside on the end-to-end argument).

**Chunk size** is a trade-off. Small chunks mean cheap retries and fine resume, but a long manifest and more requests. Large chunks mean few requests but costly retries. With 100 GB: 8 MiB chunks give 12,800 hashes (a 400 KB manifest, 32 bytes each). 4 KiB chunks would give about 26 million hashes (about 800 MB of manifest), which is silly.

### 1.2 Syncing a file that changed (rsync-style delta)

The receiver already has an **old version**. Resending 100 GB for a 5-byte edit is waste. The rsync idea (public technical report, opened, for the checksum part):

1. The receiver splits its old file into **fixed blocks** and sends, for each block, a **weak rolling checksum** and a **strong hash**. The report says the weak checksum is inspired by Adler-32 and is chosen so the checksum of the next window can be computed from the previous one and two bytes. The strong hash is expensive, so it is computed only where the weak sum matches.
2. The sender **slides a window one byte at a time** over the new file. At each offset it looks up the weak sum. If it matches a block, it confirms with the strong hash. A match means "use your block number k". No match means "send this byte as a literal".
3. The receiver rebuilds the new file from copies of its own blocks and the literals.

The window slides by one byte, not one block, so an **insert** that shifts the rest of the file still finds the shifted blocks. That is the whole trick, and the point to say out loud.

### 1.3 Syncing two big versioned maps (Merkle diff)

C6: two replicas of a key-value map, each about 32 GB, in different regions. Each key has a **version**. At most 5% of keys differ. The higher version wins. Goal: send as little as possible.

- **Naive:** send all 32 GB. Too much.
- **Per-key list:** each side sends `(key, version)` for every key. For about 33 million keys at roughly 16 bytes each, that is about 540 MB [my estimate, math in section 5]. Better, but it grows with the size of the data even when nothing changed.
- **Merkle tree** [general knowledge, not from the OSTEP chapters or a page I opened]: put keys into **buckets** by hash of the key. Hash each bucket. Hash pairs of hashes upward until one **root hash**. Two replicas compare roots. If equal, done after **one** comparison. If different, compare the two children, and only go down the branches that differ. At the bottom you have the list of buckets that differ. Exchange only those, and keep the higher version of each key.

Two warnings an interviewer will test:

1. **Bucket size matters a lot.** If a bucket holds 32 keys and 5% of keys differ, then about 1 - 0.95^32 = 81% of buckets contain at least one difference. You ship most of the data, and the tree saved almost nothing. With 1 key per bucket you ship only the differing keys, but the tree has one leaf per key. The demo prints this.
2. **Version ties.** "Higher version wins" says nothing about equal versions with different values. Ask. [GUESS: a common answer is a tie-break rule such as the lower replica id wins, or a flagged conflict.]

Also say: the tree must be **updated as writes arrive** (update the leaf and its path to the root, O(log n) per write), or rebuilt from a snapshot. A live map needs a lock around "update map and update path". Lesson [15](15-storage-snapshots-backups-retention.md) covers snapshots, which give you a stable view to hash.

## 2. Real-life analogy

**Moving house with numbered boxes.**

- Each box has a number and a list of what is inside (**per-chunk hash**).
- If the van breaks down, you do not start the move again. You check which box numbers arrived (**resume**).
- At the end the owner walks through with the full inventory sheet (**end-to-end check**).
- Redecorating one room: you do not repack the house. You carry only the changed things (**delta**).
- Two houses should hold the same furniture: compare one summary sheet for the whole house, then only the rooms whose sheet differs, then the shelves (**Merkle tree**).

| Story | Real part |
|---|---|
| Numbered box | Chunk at an offset |
| Contents list on the box | Chunk hash |
| Which boxes arrived | Done list (resume) |
| Final walk-through | End-to-end check |
| Room summary sheets | Merkle tree nodes |

## 3. Diagram

```mermaid
sequenceDiagram
    participant S as Sender
    participant R as Receiver
    S->>R: manifest (size, chunk hashes, whole-file hash)
    loop each missing chunk
        R->>S: get chunk i
        S->>R: bytes (may time out or arrive damaged)
        R->>R: hash ok? pwrite at i*chunk, fsync, mark done
    end
    R->>R: re-read file from disk, compare whole-file hash
```

```
Merkle diff (depth 3, 8 leaf buckets)            only walk nodes whose hashes differ
            root*                                 * = differs
         /        \
      n1*          n2                             n2 equal -> skip its whole subtree
     /   \        /   \
   n3     n4*   n5    n6
   .. b2* b3 ..                                   result: buckets 2 and 3 are exchanged
```

## 4. The OSTEP C idea in a few lines

The chapter's reliable-message recipe is the base: send, keep a copy, set a timer, retry on timeout, number the messages so duplicates are detected. For files, "the message" is a chunk and the number is its index. A short C picture of the receiver's chunk write (my paraphrase of the `pwrite` idea in lesson [09](09-python-file-io-pread-pwrite-mmap.md)):

```c
// write chunk i at its own offset; safe to repeat, safe from many threads
ssize_t n = pwrite(fd, buf, len, (off_t)i * CHUNK);   // may be short: loop until len bytes
fsync(fd);                                            // data on disk BEFORE we note progress
```

And the chapter's checksum tip: compute a checksum over the bytes at the sender, send it along, recompute at the receiver, compare. A stronger checksum catches more but costs more to compute (ch. 48).

## 5. Worked numbers

All numbers here are **my arithmetic** with the assumptions stated.

**Large file.** 100 GB over a 1 Gbit/s link (about 125 MB/s).

| Quantity | Math | Value |
|---|---|---|
| Time, no failure | 100,000 MB / 125 MB/s | 800 s (about 13 minutes) |
| Chunks at 8 MiB | 100 x 1024 / 8 | 12,800 |
| Manifest size | 12,800 x 32 B | 400 KB |
| Work lost to one failure at 90%, restart from zero | 0.9 x 800 s | 720 s |
| Work lost with chunks | at most one chunk, 8 MiB / 125 MB/s | about 0.07 s |
| 4 parallel connections, if the disk and link allow | 800 / 4 | about 200 s [only if the link is not already full] |

**Two 32 GB maps.** Assume 1 KB per entry, so about 33.5 million entries (2^25).

| Quantity | Math | Value |
|---|---|---|
| Entries that differ (5%) | 0.05 x 33.5 M | about 1.68 M |
| Data that must move | 1.68 M x 1 KB | about 1.7 GB (versus 32 GB) |
| Per-key `(key, version)` list, one side | 33.5 M x about 16 B | about 540 MB |
| Merkle tree, 1 key per leaf, 32 B hashes | about 2 x 33.5 M x 32 B | about 2 GB of hashes held per side |
| Node hashes compared (upper levels all differ) | about 2^21 + 5 x 1.68 M | about 10.5 M, about 340 MB |
| Share of buckets with a difference, 32 keys per bucket | 1 - 0.95^32 | 81% |
| Share of buckets with a difference, 4 keys per bucket | 1 - 0.95^4 | 19% |

Reading the table: at 5% difference the tree does **not** win by much over a flat per-key list, because the upper levels all differ. It wins when **few** keys differ (the demo: one key differs, 13 of 127 node hashes compared). That is the honest answer to give, and it is why the pack says "at most 5%": say what size of difference the design is tuned for.

## 6. Runnable demos

Three scripts. Each ends in asserts and ran with `perl -e 'alarm shift; exec @ARGV' 60 python3 file.py`.

### 6a. Chunked, resumable transfer with per-chunk and end-to-end checks

**Brute force.** Copy the file in one `read` and one `write`. One failure means start over, and a single flipped bit goes unnoticed.

**Thought process.**

- Chunk the file. Get a manifest of chunk hashes and a whole-file hash from the sender.
- Fetch each chunk. On timeout, retry the same chunk. On a hash mismatch, fetch it again.
- `pwrite` at the chunk's offset, `fsync`, then record the chunk as done in a sidecar file written to a temp file and renamed.
- On restart, read the sidecar and skip the done chunks.
- At the end, re-read from disk and compare the whole-file hash. This also catches damage that happens **after** the chunk checks.

**Better approach.** The code below. The "network" is a flaky local reader that times out and flips bytes. A 30-seed random check shuffles the chunk order, "crashes" the receiver at random points, restarts it, and demands a file identical to the source.

**Complexity.** Time O(file size) for hashing and copying, plus retries. Space O(number of chunks) for the manifest and the done set, and O(chunk size) for the buffer.

**Thread note.** The demo is single-threaded. To run workers in parallel, give each worker its own chunk indexes, so writes never overlap. The shared `done` set and the sidecar write need **one `threading.Lock`** (the GIL does not make "add to set, then save file" atomic). Join every worker. Ask the interviewer which classes you may use.

```python
# Lesson 17 demo A: chunked, resumable file transfer with per-chunk checksums
# and an end-to-end check. Local files stand in for two machines.
# Single-threaded. A parallel version gives each worker its own chunk numbers;
# the "done" set then needs one Lock (the GIL does not make set updates plus
# a sidecar write atomic together).
import hashlib
import json
import os
import random
import tempfile

CHUNK = 64 * 1024


def sha(data):
    return hashlib.sha256(data).hexdigest()


def manifest(path):
    """Sender side: size, one hash per chunk, and one hash for the whole file."""
    size = os.path.getsize(path)
    fd = os.open(path, os.O_RDONLY)
    try:
        sums = []
        whole = hashlib.sha256()
        for off in range(0, size, CHUNK):
            data = os.pread(fd, CHUNK, off)
            sums.append(sha(data))
            whole.update(data)
    finally:
        os.close(fd)
    return {"size": size, "chunks": sums, "whole": whole.hexdigest()}


class FlakyLink:
    """Fetch a chunk from the sender. Sometimes times out, sometimes flips a byte."""

    def __init__(self, path, rng, p_timeout=0.2, p_corrupt=0.2):
        self.fd = os.open(path, os.O_RDONLY)
        self.rng, self.p_timeout, self.p_corrupt = rng, p_timeout, p_corrupt
        self.fetches = 0

    def fetch(self, index):
        self.fetches += 1
        r = self.rng.random()
        if r < self.p_timeout:
            raise TimeoutError("lost")
        data = os.pread(self.fd, CHUNK, index * CHUNK)
        if r < self.p_timeout + self.p_corrupt:
            data = bytes([data[0] ^ 0xFF]) + data[1:]      # silent corruption
        return data

    def close(self):
        os.close(self.fd)


class Receiver:
    def __init__(self, dest, man):
        self.dest, self.man = dest, man
        self.side = dest + ".done"                 # sidecar: which chunks are verified
        self.done = set(json.load(open(self.side))) if os.path.exists(self.side) else set()
        self.fd = os.open(dest, os.O_RDWR | os.O_CREAT, 0o600)
        # Set the final size first, so every chunk can be written at its own offset.
        os.ftruncate(self.fd, man["size"])

    def _save_done(self):
        # Write the sidecar to a temp file, then rename: a crash leaves old or new, never half.
        tmp = self.side + ".tmp"
        with open(tmp, "w") as f:
            json.dump(sorted(self.done), f)
            f.flush()
            os.fsync(f.fileno())
        os.replace(tmp, self.side)

    def run(self, link, order, max_chunks=None, max_tries=50):
        """Fetch every missing chunk. Stop early (a crash) after max_chunks successes."""
        got = 0
        for i in order:
            if i in self.done:
                continue                           # resume: skip chunks already verified
            for _ in range(max_tries):
                try:
                    data = link.fetch(i)
                except TimeoutError:
                    continue                       # retry the SAME chunk
                if sha(data) != self.man["chunks"][i]:
                    continue                       # per-chunk check failed: fetch again
                os.pwrite(self.fd, data, i * CHUNK)
                os.fsync(self.fd)                  # data first, THEN record it as done
                self.done.add(i)
                self._save_done()
                break
            else:
                raise RuntimeError("gave up on chunk %d" % i)
            got += 1
            if max_chunks is not None and got >= max_chunks:
                return False
        return True

    def end_to_end_ok(self):
        """Re-read the file from disk and compare with the sender's whole-file hash."""
        h = hashlib.sha256()
        for off in range(0, self.man["size"], CHUNK):
            h.update(os.pread(self.fd, CHUNK, off))
        return h.hexdigest() == self.man["whole"]

    def close(self):
        os.close(self.fd)


if __name__ == "__main__":
    d = tempfile.mkdtemp()
    src = os.path.join(d, "src.bin")
    rng = random.Random(5)
    with open(src, "wb") as f:
        f.write(bytes(rng.getrandbits(8) for _ in range(CHUNK * 10 + 1234)))   # 10 chunks + a short tail
    man = manifest(src)
    n = len(man["chunks"])
    assert n == 11 and man["size"] == CHUNK * 10 + 1234

    # Transfer with a crash in the middle, then resume with a NEW receiver object.
    dest = os.path.join(d, "dest.bin")
    link = FlakyLink(src, random.Random(1))
    r = Receiver(dest, man)
    assert r.run(link, range(n), max_chunks=4) is False          # "crash" after 4 chunks
    r.close()
    first_fetches = link.fetches
    r = Receiver(dest, man)                                      # restart
    assert len(r.done) == 4                                      # remembered across the crash
    assert r.run(link, range(n)) is True
    assert r.end_to_end_ok()
    assert open(dest, "rb").read() == open(src, "rb").read()
    print("fetches before crash:", first_fetches, " total:", link.fetches, " chunks:", n)
    r.close()
    link.close()

    # The end-to-end check catches damage AFTER the chunk checks (disk rot, bad copy).
    r = Receiver(dest, man)
    os.pwrite(r.fd, b"X", 5)
    assert not r.end_to_end_ok()
    r.done.discard(0)                                            # re-verify the damaged chunk
    r._save_done()
    link = FlakyLink(src, random.Random(2), 0.0, 0.0)
    assert r.run(link, range(n)) and r.end_to_end_ok()
    r.close()
    link.close()

    # Random check: many seeds, random crash points; the result always equals the source.
    for seed in range(30):
        rg = random.Random(seed)
        dest = os.path.join(d, f"d{seed}.bin")
        link = FlakyLink(src, rg, 0.3, 0.3)
        order = list(range(n))
        rg.shuffle(order)
        while True:
            r = Receiver(dest, man)
            finished = r.run(link, order, max_chunks=rg.randint(1, 5))
            r.close()
            if finished:
                break
        r = Receiver(dest, man)
        assert r.end_to_end_ok()
        r.close()
        link.close()
    print("all asserts passed")
```

**Test run:**

```
fetches before crash: 6  total: 16  chunks: 11
all asserts passed
```

### 6b. rsync-style delta

**Brute force.** Resend the whole new file.

**Thought process.** The receiver sends per-block weak and strong checksums of the old file. The sender slides a window one byte at a time, using a **rolling** weak sum so each step is O(1). On a weak match it confirms with the strong hash and emits a `copy`. Otherwise it emits the byte as a literal.

**Better approach.** The code below (teaching sizes: 16-byte blocks; real tools use KB-sized blocks). It checks that the rolling update equals a fresh sum at every offset, and 200 random edits (insert, delete, overwrite) always rebuild the new file exactly.

**Complexity.** Sender: O(n) window steps for a file of n bytes, each O(1) for the weak sum, plus a strong hash only on weak matches. Receiver table: O(old size / block size).

**Thread note.** Single-threaded. The sender's scan can be split by ranges, with the seam between ranges handled by overlapping the windows by one block.

```python
# Lesson 17 demo B: rsync-style delta. The receiver has an OLD file, the sender has
# a NEW file. Send only what the receiver does not already have.
# Idea: split the old file into blocks; the receiver sends a weak rolling checksum
# plus a strong hash per block; the sender slides over the new file one byte at a time.
# Single-threaded. Teaching sizes only (block = 16 bytes); real tools use KB-sized blocks.
import hashlib
import random

BLOCK = 16
MOD = 1 << 16


def weak(data):
    """Adler-like checksum: a = sum of bytes, b = sum of running sums. Both mod 65536."""
    a = b = 0
    for x in data:
        a = (a + x) % MOD
        b = (b + a) % MOD
    return (b << 16) | a


def roll(sum_, out_byte, in_byte, n):
    """Slide the window one byte: remove out_byte at the left, add in_byte at the right. O(1)."""
    a, b = sum_ & 0xFFFF, sum_ >> 16
    a = (a - out_byte + in_byte) % MOD
    b = (b - n * out_byte + a) % MOD
    return (b << 16) | a


def signature(old):
    """Receiver: for each whole block of OLD, (weak, strong). Index by weak sum."""
    table = {}
    for i in range(0, len(old) - BLOCK + 1, BLOCK):
        blk = old[i:i + BLOCK]
        table.setdefault(weak(blk), []).append((hashlib.sha256(blk).digest(), i // BLOCK))
    return table


def delta(new, table):
    """Sender: instructions ('copy', block_no) or ('lit', bytes). Slides one byte at a time."""
    ops, lit = [], bytearray()
    i, w = 0, None
    while i < len(new):
        if i + BLOCK > len(new):                       # tail shorter than a block
            lit += new[i:]
            break
        if w is None:
            w = weak(new[i:i + BLOCK])                 # first window, or just after a copy
        hit = None
        for strong, idx in table.get(w, []):           # weak match: confirm with the strong hash
            if hashlib.sha256(new[i:i + BLOCK]).digest() == strong:
                hit = idx
                break
        if hit is not None:
            if lit:
                ops.append(("lit", bytes(lit)))
                lit = bytearray()
            ops.append(("copy", hit))
            i += BLOCK
            w = None
        else:
            lit.append(new[i])
            if i + BLOCK < len(new):
                w = roll(w, new[i], new[i + BLOCK], BLOCK)   # slide by one byte
            i += 1
    if lit:
        ops.append(("lit", bytes(lit)))
    return ops


def apply_delta(old, ops):
    out = bytearray()
    for kind, v in ops:
        out += old[v * BLOCK:(v + 1) * BLOCK] if kind == "copy" else v
    return bytes(out)


def sent_bytes(ops):
    # A copy instruction costs about 4 bytes (a block number); a literal costs its bytes.
    return sum(4 if k == "copy" else len(v) for k, v in ops)


if __name__ == "__main__":
    # The rolling sum must equal a fresh sum at every offset.
    rng = random.Random(3)
    data = bytes(rng.getrandbits(8) for _ in range(200))
    w = weak(data[:BLOCK])
    for i in range(1, len(data) - BLOCK + 1):
        w = roll(w, data[i - 1], data[i + BLOCK - 1], BLOCK)
        assert w == weak(data[i:i + BLOCK])

    old = bytes(rng.getrandbits(8) for _ in range(4096))
    table = signature(old)

    # Insert 5 bytes in the middle: blocks after the insert are shifted, yet still found.
    new = old[:2000] + b"HELLO" + old[2000:]
    ops = delta(new, table)
    assert apply_delta(old, ops) == new
    print("insert case: new =", len(new), "bytes, sent about", sent_bytes(ops), "bytes")
    literal = sum(len(v) for k, v in ops if k == "lit")
    # Only the 5 new bytes (and at most the one block they landed in) travel as data.
    assert literal <= 5 + BLOCK
    # The 4-byte block numbers are the rest. With 16-byte blocks that is 25 percent;
    # with real 4 KB blocks it would be about 0.1 percent.
    assert sent_bytes(ops) < len(new) // 3

    # Identical file: nothing but copies.
    assert all(k == "copy" for k, _ in delta(old, table))
    # Totally different file: all literal, and still correct.
    other = bytes(rng.getrandbits(8) for _ in range(500))
    assert apply_delta(old, delta(other, table)) == other

    # Random check: random edits (insert, delete, overwrite); the rebuilt file always matches.
    for seed in range(200):
        g = random.Random(seed)
        o = bytes(g.getrandbits(8) for _ in range(g.randint(0, 600)))
        n = bytearray(o)
        for _ in range(g.randint(0, 4)):
            pos = g.randint(0, len(n))
            kind = g.choice(["ins", "del", "set"])
            if kind == "ins":
                n[pos:pos] = bytes(g.getrandbits(8) for _ in range(g.randint(1, 20)))
            elif kind == "del":
                del n[pos:pos + g.randint(1, 20)]
            elif pos < len(n):
                n[pos] ^= 0xFF
        assert apply_delta(o, delta(bytes(n), signature(o))) == bytes(n)
    print("all asserts passed")
```

**Test run:**

```
insert case: new = 4101 bytes, sent about 1029 bytes
all asserts passed
```

### 6c. Merkle-tree diff for two versioned maps

**Brute force.** Exchange every `(key, version)`; compare them one by one.

**Thought process.** Bucket the keys by a hash of the key. Hash each bucket. Build the tree upward. Compare the roots, then walk down only where hashes differ. Exchange the differing buckets and keep the higher version per key.

**Better approach.** The code below. The random check uses 300 random replica pairs and compares the synced result with a simple per-key "highest version" model. The last part prints how bucket size changes the cost when 5% of 4,096 keys differ.

**Complexity.** Build O(n). Diff O(d log n) node comparisons for d differing leaves (at most O(n) when most differ). Space O(n) for the leaf hashes.

**Thread note.** Single-threaded. In a live system, `put` must update the map and the leaf-to-root hashes **under one lock**, or a diff can read a half-updated path. Hash a **snapshot** (lesson [15](15-storage-snapshots-backups-retention.md)) so writes during the diff do not move the target. Ask the interviewer which classes you may use.

```python
# Lesson 17 demo C: sync two versioned maps with a Merkle tree. Higher version wins.
# Keys go into buckets by hash. A tree of hashes over the buckets lets two replicas find
# the buckets that differ by comparing only a few hashes when few keys differ.
# Single-threaded. A live map needs one Lock around "update map + update path to root".
import hashlib
import random

DEPTH = 6                       # 2**6 = 64 leaf buckets in the teaching demo


def bucket_of(key, depth=DEPTH):
    h = hashlib.sha256(key.encode()).digest()
    return int.from_bytes(h[:4], "big") >> (32 - depth)


class VersionedMap:
    def __init__(self, depth=DEPTH):
        self.depth = depth
        self.data = {}                     # key -> (version, value)
        self.compares = 0                  # how many node hashes a diff looked at

    def put(self, key, version, value):
        cur = self.data.get(key)
        if cur is None or version > cur[0]:        # higher version wins
            self.data[key] = (version, value)

    def _leaf_hash(self, items):
        h = hashlib.sha256()
        for k, (v, val) in sorted(items):
            h.update(f"{k}|{v}|{val};".encode())
        return h.digest()

    def build(self):
        """Return levels[0] = root ... levels[depth] = leaves (a list of hashes per level)."""
        buckets = [[] for _ in range(1 << self.depth)]
        for k, vv in self.data.items():
            buckets[bucket_of(k, self.depth)].append((k, vv))
        level = [self._leaf_hash(b) for b in buckets]
        levels = [level]
        while len(level) > 1:
            level = [hashlib.sha256(level[i] + level[i + 1]).digest() for i in range(0, len(level), 2)]
            levels.append(level)
        levels.reverse()
        self.buckets = buckets
        return levels


def diff_buckets(a_levels, b_levels, counter):
    """Walk down from the root; only descend into nodes whose hashes differ."""
    out, stack = [], [(0, 0)]
    while stack:
        lvl, i = stack.pop()
        counter[0] += 1
        if a_levels[lvl][i] == b_levels[lvl][i]:
            continue
        if lvl == len(a_levels) - 1:
            out.append(i)
        else:
            stack += [(lvl + 1, 2 * i), (lvl + 1, 2 * i + 1)]
    return sorted(out)


def sync(a, b):
    """Make both maps equal. Returns (buckets exchanged, node hashes compared)."""
    la, lb = a.build(), b.build()
    counter = [0]
    diff = diff_buckets(la, lb, counter)
    for i in diff:
        for k, (v, val) in list(a.buckets[i]):
            b.put(k, v, val)
        for k, (v, val) in list(b.buckets[i]):
            a.put(k, v, val)
    return len(diff), counter[0]


if __name__ == "__main__":
    # Equal maps: one comparison (the root) and nothing to send.
    a, b = VersionedMap(), VersionedMap()
    for i in range(500):
        a.put(f"k{i}", 1, f"v{i}")
        b.put(f"k{i}", 1, f"v{i}")
    assert sync(a, b) == (0, 1)

    # One key differs: the walk touches about 2 * depth + 1 nodes, not 127.
    b.put("k7", 2, "new")
    moved, looked = sync(a, b)
    assert moved == 1 and looked <= 2 * DEPTH + 1
    assert a.data["k7"] == (2, "new")
    print("one key differs: buckets moved", moved, " node hashes compared", looked, "of 127")

    # Random check against a simple model: merge by higher version, per key.
    # The value is a function of (key, version), so equal versions never conflict.
    for seed in range(300):
        g = random.Random(seed)
        a, b = VersionedMap(), VersionedMap()
        model = {}
        for _ in range(g.randint(0, 300)):
            k, v = f"k{g.randint(0, 200)}", g.randint(1, 5)
            val = f"{k}@{v}"
            for m in (a, b):
                if g.random() < 0.8:                   # most writes reach both replicas
                    m.put(k, v, val)
        # Model: for every key, the entry with the highest version across both replicas.
        for m in (a, b):
            for k, (v, val) in m.data.items():
                if k not in model or v > model[k][0]:
                    model[k] = (v, val)
        sync(a, b)
        assert a.data == b.data == model

    # How bucket size changes the cost when 5% of keys differ (4096 keys).
    g = random.Random(9)
    keys = [f"key{i}" for i in range(4096)]
    for depth in (12, 10, 7):                     # 1, 4 and 32 keys per bucket on average
        a, b = VersionedMap(depth), VersionedMap(depth)
        for k in keys:
            a.put(k, 1, "x")
            b.put(k, 1, "x")
        for k in g.sample(keys, 205):             # about 5 percent
            b.put(k, 2, "y")
        la, lb = a.build(), b.build()
        counter = [0]
        diff = diff_buckets(la, lb, counter)
        sent_keys = sum(len(a.buckets[i]) + len(b.buckets[i]) for i in diff)
        print(f"keys per bucket ~{4096 >> depth:>2}: differing buckets {len(diff):>4}"
              f" of {1 << depth:>4}, keys exchanged {sent_keys:>5}, node hashes {counter[0]:>5}")
        sync(a, b)
        assert a.data == b.data
    print("all asserts passed")
```

**Test run:**

```
one key differs: buckets moved 1  node hashes compared 13 of 127
keys per bucket ~ 1: differing buckets  202 of 4096, keys exchanged   824, node hashes  1889
keys per bucket ~ 4: differing buckets  182 of 1024, keys exchanged  1828, node hashes  1055
keys per bucket ~32: differing buckets   99 of  128, keys exchanged  6460, node hashes   245
all asserts passed
```

## 7. Common mistakes

| Mistake | Why it hurts |
|---|---|
| One giant read and write | No resume, no parallelism, huge memory |
| Trusting per-chunk hashes only | A bad disk write or a bug after the check goes unseen. Do the whole-file end-to-end check |
| Marking a chunk done **before** `fsync` | A crash leaves a "done" chunk that is not on disk |
| Writing the done list in place | A crash can leave half a file. Write a temp file, then `os.replace` |
| Treating a short `pwrite` as complete | Loop until all bytes are written (lesson [09](09-python-file-io-pread-pwrite-mmap.md)) |
| Comparing chunks by bytes across the network | Compare hashes instead. Bytes are what you are trying to save |
| Using a weak checksum alone to decide a match | Confirm with a strong hash (rsync does) |
| Block-aligned delta only | An insert shifts everything and nothing matches. Slide by one byte |
| Big Merkle buckets | At 5% difference, most big buckets differ and the tree saves nothing |
| Ignoring version ties | "Higher wins" is silent on equal versions. Ask |
| Hashing a live map | The map moves while you hash. Use a snapshot or a lock |
| Same timeout for all chunks | Use backoff with jitter, and measure the tail (P99) latency |

## 8. How it shows up in the interview

Two places. A **coding round** may ask the file-copy question (pack Tier 1 item 8): the code is in [A11-parallel-file-copy-pread-pwrite](../../example-questions/A11-parallel-file-copy-pread-pwrite.md) and [A12-file-read-write-at-offset](../../example-questions/A12-file-read-write-at-offset.md). A **design round** (if there is one) may ask C1 and C6. A follow-up to the coding answer is often "now make it resumable" or "how do you know the copy is correct": you have the answers here.

Other links: [08-data-integrity-checksums](08-data-integrity-checksums.md), [10-distributed-systems-basics](10-distributed-systems-basics.md) (retries, idempotency, end-to-end), [11-nfs](11-nfs.md) and [12-afs](12-afs.md) (block versus whole-file transfer), [15-storage-snapshots-backups-retention](15-storage-snapshots-backups-retention.md) (snapshots and checksums), [A17-snapshot-map](../../example-questions/A17-snapshot-map.md) (a versioned map).

**MCQs**

1. A 100 GB transfer fails at 90%. With 8 MiB chunks and a done list you resend:
   (a) 100 GB (b) 90 GB (c) At most the chunk in flight (d) 10 GB
   **Answer: (c).** Done chunks are skipped.
2. Why re-read the file at the end if every chunk was checked?
   (a) Speed (b) The chunk checks cannot see damage done by the disk write or by your own code, only the end-to-end check can (c) The sender asks for it (d) For retries
   **Answer: (b).** (Ch. 48, end-to-end argument.)
3. Why does rsync slide its window one byte at a time?
   (a) Simplicity (b) So blocks that moved because of an insert are still found (c) To save memory (d) To avoid hashing
   **Answer: (b).**
4. Two maps of 32 GB, one key differs. A Merkle diff compares roughly:
   (a) All 33 million leaves (b) About 2 x depth + 1 node hashes (c) Zero (d) Only the roots, then done
   **Answer: (b).** (Roots differ, so walk one path down, comparing both children at each level.)
5. 5% of keys differ and each bucket holds 32 keys. Share of buckets that contain a difference?
   (a) 5% (b) About 19% (c) About 81% (d) 100%
   **Answer: (c).** 1 - 0.95^32 = 0.806.

**Likely follow-ups** (with spoken answers)

- **"How do you pick the chunk size?"** From the failure cost and the manifest size. About 4 to 16 MiB is a normal range for 100 GB [general practice, my estimate]. Small enough that a retry is cheap, large enough that the manifest and request count stay small.
- **"What if the sender's file changes during the transfer?"** Take a snapshot first, or put the file's version or modification time in the manifest and check it again at the end. If it changed, start a new transfer.
- **"How do you scale it?"** Parallel connections, each with its own chunk numbers. One writer per offset range. Cap the number of open connections.
- **"How do you secure it?"** TLS on the link (lesson [14](14-cryptography-and-distributed-security.md)). A signed manifest, so the chunk hashes can be trusted. Encrypt at rest with envelope keys.
- **"Why not just use TCP?"** TCP already checks and retries packets. It does not know about your files, cannot resume after a process crash, and cannot see a bad disk write. The end-to-end argument.
- **"What if both sides edit?"** You need a rule: higher version wins, or detect a conflict (equal versions with different data) and flag it.
- **"Can the diff be done in one round trip?"** The tree walk takes up to depth round trips. Send several levels at once, or send the top k levels in one message, to cut round trips at the cost of more bytes.

## 9. Say it like this

> "For a very large file I cut it into chunks, for example 8 megabytes, and the sender gives me a manifest: a hash for each chunk and one for the whole file. I fetch chunks in any order, even in parallel. I check each chunk's hash, write it at its own offset with pwrite, call fsync, and only then record that chunk as done, in a file I replace atomically. After a crash I skip the done chunks. A timeout means I ask for the same chunk again, which is safe because writing a chunk at a fixed offset can be repeated. At the end I read the file back from my disk and compare the whole-file hash, because only an end-to-end check catches a bad disk write. To sync an updated file I use the rsync idea: a rolling checksum, a strong hash to confirm, and a window that slides one byte at a time so an insert does not break the matches. To sync two big versioned maps I hash keys into small buckets, build a Merkle tree, compare roots, walk down only where hashes differ, and keep the higher version for each key. If most keys differ, the tree does not help, so I say what size of difference I am designing for."

## 10. Sources

- Research pack (opened): rows C1, C6; Tier 1 item 8; Tier 2 HLD line.
- OSTEP ch. 48 (opened; timeout and retry, checksum tip, end-to-end argument), ch. 45 (opened earlier), ch. 49 and 50 (opened earlier).
- [rsync technical report, the weak rolling checksum page](https://rsync.samba.org/tech_report/node3.html): opened this round. It supports: weak checksum inspired by Adler-32, rolling update from the previous window, a strong checksum computed only where the weak one matches.
- Not from a source I opened: the Merkle-tree description, chunk-size ranges, the three-step rsync outline beyond the checksum page, all numbers in section 5 (my arithmetic). Marked [general knowledge], [GUESS] or "my estimate" where used.
- Rubrik interview document (opened, text extracted): the System Design section and its "for senior engineers only" marker.
