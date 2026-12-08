# 08. Data integrity and protection: checksums

**OSTEP chapters:** 45 (Data Integrity and Protection) and 46 (Summary Dialogue on Persistence). Source: [file-integrity.pdf](https://pages.cs.wisc.edu/~remzi/OSTEP/file-integrity.pdf), [file-dialogue.pdf](https://pages.cs.wisc.edu/~remzi/OSTEP/file-dialogue.pdf). Simulator: `file-integrity/checksum.py` in [ostep-homework](https://github.com/remzi-arpacidusseau/ostep-homework) (I read its option list: `-s` seed, `-d` data size in bytes, default 4, `-D` your own data as comma list, `-c` compute the answers; I did not run it). Previous: [07-log-structured-fs-and-ssds](07-log-structured-fs-and-ssds.md). Next (other author): [10-distributed-systems-basics](10-distributed-systems-basics.md). Python file I/O: [09-python-file-io-pread-pwrite-mmap](09-python-file-io-pread-pwrite-mmap.md).

## 1. The idea in plain words

Disks are not perfect. Two kinds of faults (chapter 45):

- **Latent sector error (LSE):** a sector is damaged, and the disk **tells you** it cannot read it. Easy: use the redundancy (mirror or parity) to recover.
- **Block corruption:** the disk returns **wrong data and says nothing**. Hard: you must detect it. The tool is the **checksum**: a small value computed from the block, stored next to it. On read, recompute and compare.

Three more tricks:

- **Misdirected write:** the block was written correctly, at the wrong place. Fix: store the **physical identity** (disk number and block number) with the checksum.
- **Lost write:** the disk says "done" but did not write. The old block still has a valid checksum and a correct identity. Fix: write-verify (read back, doubles the I/O) or keep the checksum **somewhere else**, for example in the inode or parent block (ZFS does this).
- **Bit rot on cold data:** data nobody reads can rot until all copies are bad. Fix: **scrubbing**, a nightly or weekly scan that reads and verifies every block.

Chapter 46 is a short closing talk: managing data for a long time is harder than memory, crashes matter, and flash does not make these ideas obsolete (FTLs are log-structured).

## 2. Real-life analogy

A parcel with a sticker. The sticker has a number computed from the contents (checksum). The label also has the shelf address (physical ID). The warehouse worker recomputes the number on pickup. If the number is wrong, the content changed. If the address on the label is wrong, the parcel was put on the wrong shelf. A **lost write** is a parcel that was never replaced: the old parcel still has a correct sticker and the correct address, so only the delivery note (the checksum in the parent) can say "this is the old one".

## 3. Diagram

```
 on-disk record                        read path
 +-----------+------+-------+------+   1. read record from disk
 | checksum  | disk | block | data |   2. recompute checksum(data)   -> mismatch = corruption
 +-----------+------+-------+------+   3. compare disk/block to where I read -> mismatch = misdirected write
                                       4. compare to checksum kept in parent (inode) -> mismatch = lost write
                                       5. on any failure: read the mirror, repair

 Layouts (chapter 45.4):
   per sector: [data 512 B + 8 B checksum]   (special sector size)
   packed:     [C0 C1 ... Cn][D0 D1 ... Dn]  (overwrite D1 = read + write the checksum block too)
```

## 4. Worked numbers

- **Failure rates (Figure 45.1, a study over about 3 years):** drives with at least one LSE: 9.40% of cheap drives, 1.40% of costly ones. Drives with block corruption: 0.50% cheap, 0.05% costly. The chapter's lessons: more LSEs on bigger disks, LSEs cluster, scrubbing finds most LSEs, corruption varies a lot by model.
- **Checksum functions (chapter):**

| Name | How | Weakness |
|---|---|---|
| XOR | XOR all words | two flips at the same bit position in two words cancel out |
| Addition | add all words, ignore overflow | does not catch shifted or reordered data |
| Fletcher | `s1 = (s1 + d) mod 255`, `s2 = (s2 + s1) mod 255` | much stronger, catches all single and double bit errors |
| CRC | divide the data as a big binary number, keep the remainder | strong, common in networks |

- **Collisions** always exist, because a big block maps to a 4 or 8 byte value. Good functions make collisions rare.
- **Space overhead:** 8 bytes per 4 KB block = 0.195%, which the book writes as 0.19%.
- **Time overhead:** the CPU computes the checksum on every write and read. One trick in the chapter: do the **copy and the checksum together** in one pass.
- **RAID and LSEs:** if a disk fails and an LSE shows up on a surviving disk while you rebuild, RAID 5 cannot finish. The chapter says this has pushed RAID designs to keep a second parity block instead of one.

## 5. Runnable demo

**Brute force:** trust the disk. Silent corruption goes straight to the user.
**Thought process:** store a checksum with each block, and verify on every read. Add the identity. Keep a second copy to repair. Keep an independent record of the latest checksum to catch lost writes. Scrub on a schedule.
**Better approach:** `Store` below does all of it on two in-memory "disks", with the asserts as proof.

Complexity: checksum is O(block size) per read or write. Scrub is O(total blocks). Single-threaded; to make it thread-safe, hold one lock around each read-verify-repair step, because repair writes to two copies (the lock guards both disks and the `parent` map).

```python
import zlib


# ---------- checksum functions ----------
def words(data, n=4):
    return [int.from_bytes(data[i:i + n], "big") for i in range(0, len(data), n)]


def c_xor(data):
    out = 0
    for w in words(data):
        out ^= w
    return out


def c_add(data):
    out = 0
    for w in words(data):
        out = (out + w) & 0xFFFFFFFF
    return out


def c_fletcher(data):
    # OSTEP: s1 = (s1 + d) mod 255 ; s2 = (s2 + s1) mod 255
    s1 = s2 = 0
    for d in data:
        s1 = (s1 + d) % 255
        s2 = (s2 + s1) % 255
    return (s2 << 8) | s1


def c_crc(data):
    return zlib.crc32(data)


# ---------- a two-disk store with identity, repair, scrub ----------
class Corrupt(Exception):
    pass


class Store:
    def __init__(self, nblocks):
        # disks[d][b] = (checksum, disk, block, data)
        self.disks = [[None] * nblocks for _ in range(2)]
        # parent map plays the role of the inode: latest checksum of each block
        self.parent = {}

    def write(self, b, data, lose_on=None):
        # the parent record always gets the new checksum, even if a disk loses the write:
        # that is the model of a lost write (the disk says OK, the data never lands)
        self.parent[b] = c_crc(data)
        for d in (0, 1):
            if d == lose_on:
                continue                      # a lost write: disk says OK, does nothing
            self.disks[d][b] = (c_crc(data), d, b, data)

    def _verify(self, d, b):
        rec = self.disks[d][b]
        if rec is None:
            raise Corrupt("empty")
        csum, rd, rb, data = rec
        if c_crc(data) != csum:
            raise Corrupt("bad checksum")
        if (rd, rb) != (d, b):
            raise Corrupt("misdirected write")
        if csum != self.parent[b]:
            raise Corrupt("lost write (stale block)")
        return data

    def read(self, b):
        errors = []
        for d in (0, 1):
            try:
                data = self._verify(d, b)
                # repair the other copy if it was bad
                other = 1 - d
                if errors or self._bad(other, b):
                    self.disks[other][b] = (c_crc(data), other, b, data)
                return data, errors
            except Corrupt as e:
                errors.append((d, str(e)))
        raise Corrupt("both copies bad")

    def _bad(self, d, b):
        try:
            self._verify(d, b)
            return False
        except Corrupt:
            return True

    def scrub(self):
        """Read every block of both copies; repair what can be repaired."""
        fixed = 0
        self.lost = []
        for b in self.parent:
            for d in (0, 1):
                if self._bad(d, b):
                    try:
                        self.read(b)
                        fixed += 1
                    except Corrupt:
                        # both copies bad: report it, do not hide it
                        self.lost.append(b)
                        break
        return fixed


if __name__ == "__main__":
    # ---------- XOR weakness ----------
    a = b"\x01\x00\x00\x00" + b"\x01\x00\x00\x00" + b"\x07\x00\x00\x00"
    b_ = b"\x00\x00\x00\x00" + b"\x00\x00\x00\x00" + b"\x07\x00\x00\x00"   # same bit flipped in 2 words
    assert c_xor(a) == c_xor(b_)           # XOR cannot see it
    assert c_crc(a) != c_crc(b_) and c_fletcher(a) != c_fletcher(b_)

    # ---------- addition weakness: reordering ----------
    x = b"\x00\x00\x00\x01\x00\x00\x00\x02\x00\x00\x00\x03"
    y = b"\x00\x00\x00\x03\x00\x00\x00\x02\x00\x00\x00\x01"
    assert c_add(x) == c_add(y)
    assert c_fletcher(x) != c_fletcher(y) and c_crc(x) != c_crc(y)
    print("xor and add collide where fletcher and crc do not: ok")

    # ---------- store ----------
    st = Store(4)
    st.write(1, b"hello block 1")
    st.write(2, b"hello block 2")

    # 1. bit flip on disk 0 -> detected, served from disk 1, disk 0 repaired
    c, d, bb, data = st.disks[0][1]
    st.disks[0][1] = (c, d, bb, b"hellO block 1")
    got, errs = st.read(1)
    assert got == b"hello block 1" and errs == [(0, "bad checksum")]
    assert st.disks[0][1][3] == b"hello block 1"

    # 2. misdirected write: block 2's record landed in slot 1 of disk 0 (checksum is valid!)
    st.disks[0][1] = st.disks[0][2]
    got, errs = st.read(1)
    assert errs == [(0, "misdirected write")] and got == b"hello block 1"

    # 3. lost write: new value never reached disk 0
    st.write(1, b"version two", lose_on=0)
    old = st.disks[0][1]
    assert old[0] == c_crc(old[3])         # the old copy is self-consistent
    got, errs = st.read(1)
    # old record on disk 0 has a valid checksum and valid identity; only the parent notices
    assert errs == [(0, "lost write (stale block)")] and got == b"version two"

    # 4. both copies bad -> error, not silent garbage
    st.disks[0][2] = (0, 0, 2, b"zzz")
    st.disks[1][2] = (0, 1, 2, b"zzz")
    try:
        st.read(2)
        raise SystemExit("should have raised")
    except Corrupt:
        pass

    # 5. scrub finds rot on a block nobody reads
    st.write(3, b"cold data")
    st.disks[1][3] = (st.disks[1][3][0], 1, 3, b"cold dat?")
    assert st.scrub() == 1
    assert st.disks[1][3][3] == b"cold data"
    # block 2 had both copies bad, so scrub reports it as lost
    assert st.lost == [2]

    # overhead: 8-byte checksum per 4 KB block
    pct = 8 / 4096 * 100
    print("space overhead %:", round(pct, 3))
    assert 0.19 <= pct < 0.2
    print("all asserts passed")
```

**Test run**

```text
xor and add collide where fletcher and crc do not: ok
space overhead %: 0.195
all asserts passed
```

## 6. Common mistakes

- Saying a checksum **corrects** data. It only **detects**. You need a second copy or parity to fix.
- Saying a CRC or any checksum makes collisions impossible. They are rare, not impossible.
- Thinking a checksum next to the data catches a lost write. The old block is self-consistent. Put the checksum in the parent.
- Forgetting scrubbing. Cold data is never read, so it is never checked.
- Using a hash for security and a checksum for corruption interchangeably. A CRC is not a security tool (attackers can craft collisions); lesson [14 (other author)](14-cryptography-and-distributed-security.md) covers secure hashes.
- Forgetting that the RAID rebuild is itself the riskiest moment, because it reads every block of the other disks.

## 7. How it shows up in the interview

Linked questions: [A11-parallel-file-copy-pread-pwrite](../../example-questions/A11-parallel-file-copy-pread-pwrite.md) (a good answer to "how do you know the copy is correct?" is to compare checksums of source and target; see lesson [09](09-python-file-io-pread-pwrite-mmap.md)), [A17-snapshot-map](../../example-questions/A17-snapshot-map.md). For Rubrik-style data protection talk, "how do you verify a backup is not corrupt" is answered with checksums at write time and scrubbing or verify jobs later (the Rubrik interview document, which I opened, says Rubrik helps customers uphold data integrity, so this topic fits. [GUESS] That an interviewer asks it in your loop is my reading, not something the document says).

**MCQs**

1. A disk returns wrong bytes without any error. What is this? a) LSE b) block corruption c) lost write d) misdirected write. **Answer: b.**
2. Which fault needs the disk number and block number stored with the checksum? a) bit flip b) misdirected write c) lost write d) LSE. **Answer: b.**
3. Which fault is caught by a checksum stored in the inode, but not by one stored next to the block? a) bit flip b) lost write c) misdirected write d) LSE. **Answer: b.**
4. XOR checksum over 32-bit words: which change goes unseen? a) one bit flipped b) the same bit position flipped in two different words c) all bytes zeroed d) a byte appended. **Answer: b.**
5. Why scrub? a) to speed reads b) to find rot in data that nobody reads, while another good copy still exists c) to defragment d) to save space. **Answer: b.**

**Likely follow-ups, with spoken answers**

- **Checksum versus hash versus CRC?** "A checksum is any small value computed from the data, used to detect accidental changes. A CRC is one strong kind of checksum, common in networks and storage. A cryptographic hash is built so that nobody can craft a different input with the same value. For corruption a CRC is enough. For security I need a cryptographic hash, see lesson [14](14-cryptography-and-distributed-security.md)."
- **Where does ZFS store its checksums, and why?** "OSTEP says ZFS puts a checksum in each inode and indirect block for every block it points to. If a data write is lost, the old block still matches its own stored checksum, but not the one in the inode. Only if both the data write and the inode write are lost does it fail."
- **What is end-to-end checking, and why is a disk checksum not enough?** "Data can break in memory, on the network, or in a controller, after the disk checked it. So the final reader checks a checksum made by the original writer. For a file copy, I compare a checksum of the source with one of the copy after I read it back. Lesson [10](10-distributed-systems-basics.md) has the argument."
- **What does RAID do on a latent error during rebuild?** "If one disk has died and a sector on a surviving disk cannot be read, a single-parity RAID cannot rebuild that stripe. OSTEP says this has pushed designs to keep a second parity block."
- **How often do these faults happen?** "OSTEP's study, over about 3 years: 9.40% of cheap drives and 1.40% of costly drives had at least one latent sector error. For corruption it is 0.50% and 0.05%."

## 8. Say it like this

> "A disk can fail loudly, which is a latent sector error, or silently, which is corruption. For silent faults I store a checksum with every block and check it on every read. A checksum only detects. To repair I need another copy, like a mirror or parity. I also store the disk and block number, which catches misdirected writes. A lost write leaves an old, valid block, so I keep the latest checksum in the parent, like ZFS does in the inode. And I scrub on a schedule, so cold data does not rot until every copy is bad."
