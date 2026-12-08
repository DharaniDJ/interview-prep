# 02. Hard disks and RAID

**OSTEP chapters:** 37 (Hard Disk Drives) and 38 (Redundant Arrays of Inexpensive Disks, RAIDs). Source: [file-disks.pdf](https://pages.cs.wisc.edu/~remzi/OSTEP/file-disks.pdf), [file-raid.pdf](https://pages.cs.wisc.edu/~remzi/OSTEP/file-raid.pdf). Simulators (I read the start of the `file-disks` README; I did not open `raid.py` or run any simulator): `file-disks/disk.py`, `disk-precise.py`, `file-raid/raid.py`, `raid-graphics.py` in [ostep-homework](https://github.com/remzi-arpacidusseau/ostep-homework). Previous: [01-io-devices](01-io-devices.md). Next: [03-files-and-directories-syscalls](03-files-and-directories-syscalls.md).

## 1. The idea in plain words

A hard disk is a stack of spinning plates (platters). A moving arm with a head reads one track at a time. To read a sector, the disk must:

1. **Seek**: move the arm to the right track.
2. **Rotate**: wait for the sector to spin under the head.
3. **Transfer**: read the bytes.

`T_IO = T_seek + T_rotation + T_transfer`. Seek and rotation are slow (milliseconds). Transfer is fast. So **sequential** reads are far faster than **random** reads. This one fact shapes every file system in the next lessons.

A single disk fails and is slow. **RAID** joins many disks to look like one faster, bigger, safer disk.

## 2. Real-life analogy

A record player. The arm moves to the right groove (seek). You wait for the song to come around (rotation). Then the song plays (transfer). Playing a whole album in order is quick. Jumping between songs all day is slow.

RAID: you keep your photos in several drawers. RAID 1 keeps two copies in two drawers. RAID 5 keeps a "sum" note so one lost drawer can be rebuilt from the others.

## 3. Diagram

```
 Disk (top view)                 One request
   track  ___                    [ seek ][ rotate ][ transfer ]
  /  o---(   )  <- spin          4 ms     2 ms      0.03 ms   (Cheetah)
  \_ arm   ---                   seek+rotate dominate

 RAID-0 (stripe)  RAID-1 (mirror)  RAID-4 (parity disk)  RAID-5, 4 disks (rotating parity,
 D0 D1 D2 D3      D0 D1 D2 D3       D0 D1 D2 D3 D4          same as Raid5.parity_disk below)
  0  1  2  3       0  0  1  1        0  1  2  3  P0          D0 D1 D2 D3
  4  5  6  7       2  2  3  3        4  5  6  7  P1           0  1  2 P0   (stripe 0: parity on disk 3)
                                                              3  4 P1  5   (stripe 1: parity on disk 2)
                                                              6 P2  7  8   (stripe 2: parity on disk 1)
 (RAID-1: disks 0 and 1 hold the same data, disks 2 and 3 hold the same data.)
```

(The mirror layout above is the pairing idea: disk 0 and 1 hold the same data.)

## 4. The OSTEP ideas (disk scheduling, in a few lines of pseudo code)

- **FIFO**: serve in arrival order. Simple, many long seeks.
- **SSTF** (shortest seek time first): pick the nearest track. Can **starve** far requests.
- **Elevator / SCAN**: sweep the arm from one end to the other, serve on the way. Fair. C-SCAN sweeps one way only. The demo below stops at the last request in each direction, which is the LOOK variant. Going to the track end would add extra travel.
- **SPTF/SATF** (shortest positioning time first): the best choice includes rotation, and the drive knows that, so modern drives schedule inside the drive. The chapter says the OS issues a batch and the drive reorders it.
- Also **I/O merging** (join adjacent requests) and **work-conserving** versus **anticipatory** scheduling (wait a short time for a nearby request).

RAID math (chapter 38): the **subtractive parity** update is

```
P_new = (C_old XOR C_new) XOR P_old
```

A small write in RAID 4 or 5 costs 4 I/Os: read old data, read old parity, write new data, write new parity.

## 5. Worked numbers

### 5a. One disk, from the chapter's Cheetah and Barracuda table

| | Cheetah 15K.5 | Barracuda |
|---|---|---|
| RPM | 15,000 | 7,200 |
| Average seek | 4 ms | 9 ms |
| Max transfer | 125 MB/s | 105 MB/s |

Cheetah: one rotation = 60,000 ms / 15,000 = 4 ms. Average rotation is half = 2 ms. A 4 KB transfer at 125 MB/s is about 30 microseconds. Total about 6 ms. Random rate about 4 KB / 6 ms = 0.66 MB/s (the book says 0.66).

Barracuda: 60,000 / 7,200 = 8.33 ms per rotation, half = 4.17 ms. Total about 9 + 4.17 + 0.04 = 13.2 ms. Rate about 0.31 MB/s.

Sequential, 100 MB: Cheetah about 800 ms of transfer plus one 6 ms seek and rotation; the book says about 800 ms and 950 ms (Barracuda). Rate is near the peak, 125 and 105 MB/s.

Sequential versus random is a factor of about 200 (Cheetah) and over 300 (Barracuda), as the chapter says.

### 5b. RAID table (OSTEP Figure 38.8)

N = number of disks. B = blocks per disk. S = sequential speed of one disk. R = random speed of one disk. (The book's table also has a latency row: reads take T for all levels, and writes take T for RAID 0 and 1 and 2T for RAID 4 and 5.)

| | RAID 0 | RAID 1 | RAID 4 | RAID 5 |
|---|---|---|---|---|
| Capacity | N*B | N*B/2 | (N-1)*B | (N-1)*B |
| Failures survived | 0 | 1 for sure, up to N/2 if lucky | 1 | 1 |
| Seq read | N*S | (N/2)*S | (N-1)*S | (N-1)*S |
| Seq write | N*S | (N/2)*S | (N-1)*S | (N-1)*S |
| Random read | N*R | N*R | (N-1)*R | N*R |
| Random write | N*R | (N/2)*R | R/2 | (N/4)*R |

Example with N = 4 disks of 1 TB: RAID 0 = 4 TB, RAID 1 = 2 TB, RAID 4 and 5 = 3 TB. The book says RAID 4 small writes are limited by the single parity disk (it does a read and a write for each small write, so R/2). RAID 5 spreads the parity, so the 4 I/Os per write are shared across all disks: N/4 * R.

## 6. Runnable demo

**Brute force:** compute each disk time by hand every time.
**Thought process:** write a small function `t_io(...)`. Then build a scheduler that compares FIFO, SSTF and LOOK (a SCAN variant) by total head travel. Then build RAID 5 with real XOR, to see why one lost disk can be rebuilt.
**Better approach:** the formulas become code with asserts that match the book.

Complexity: scheduling comparison is O(n^2) for SSTF as written (pick the nearest each time), O(n log n) for LOOK with a sort. Rebuild is O(blocks * disks).

```python
# ---------- part 1: disk time ----------
def t_io(avg_seek_ms, rpm, transfer_bytes, rate_mb_s):
    # one full rotation in ms
    rot_ms = 60000.0 / rpm
    # average rotation is half a turn
    avg_rot_ms = rot_ms / 2
    # transfer time in ms (1 MB = 1,000,000 bytes here)
    xfer_ms = transfer_bytes / (rate_mb_s * 1_000_000) * 1000
    return avg_seek_ms + avg_rot_ms + xfer_ms


def rate_mb_s(transfer_bytes, t_ms):
    return transfer_bytes / 1_000_000 / (t_ms / 1000)


# ---------- part 2: scheduling ----------
def travel_fifo(start, reqs):
    pos, total = start, 0
    for r in reqs:
        total += abs(r - pos)
        pos = r
    return total


def travel_sstf(start, reqs):
    pos, total = start, 0
    left = list(reqs)
    while left:
        # pick the nearest track (can starve far ones)
        nxt = min(left, key=lambda r: abs(r - pos))
        left.remove(nxt)
        total += abs(nxt - pos)
        pos = nxt
    return total


def travel_look(start, reqs):
    # go up first, then come back down (elevator)
    up = sorted(r for r in reqs if r >= start)
    down = sorted((r for r in reqs if r < start), reverse=True)
    pos, total = start, 0
    for r in up + down:
        total += abs(r - pos)
        pos = r
    return total


# ---------- part 3: RAID 5 with real XOR ----------
def xor_blocks(blocks):
    out = bytearray(len(blocks[0]))
    for b in blocks:
        for i, x in enumerate(b):
            out[i] ^= x
    return bytes(out)


class Raid5:
    def __init__(self, ndisks, nstripes, bsize=4):
        self.n = ndisks
        self.bsize = bsize
        # disks[d][s] is the block on disk d, stripe s
        self.disks = [[bytes(bsize)] * nstripes for _ in range(ndisks)]
        self.io = 0

    def parity_disk(self, stripe):
        # rotating parity: last disk for stripe 0, then moves left
        return (self.n - 1 - stripe) % self.n

    def data_disks(self, stripe):
        p = self.parity_disk(stripe)
        return [d for d in range(self.n) if d != p]

    def write_stripe(self, stripe, blocks):
        # full-stripe write: compute parity from all data blocks
        dd = self.data_disks(stripe)
        assert len(blocks) == len(dd)
        for d, b in zip(dd, blocks):
            self.disks[d][stripe] = b
        self.disks[self.parity_disk(stripe)][stripe] = xor_blocks(blocks)

    def small_write(self, stripe, data_index, new):
        # subtractive parity: P_new = (old ^ new) ^ P_old  -> 4 I/Os
        d = self.data_disks(stripe)[data_index]
        p = self.parity_disk(stripe)
        old = self.disks[d][stripe]
        old_p = self.disks[p][stripe]
        self.io += 2                       # read old data, read old parity
        new_p = xor_blocks([xor_blocks([old, new]), old_p])
        self.disks[d][stripe] = new
        self.disks[p][stripe] = new_p
        self.io += 2                       # write new data, write new parity

    def rebuild(self, lost, stripe):
        # XOR of all surviving blocks gives the lost block
        return xor_blocks([self.disks[d][stripe] for d in range(self.n) if d != lost])


if __name__ == "__main__":
    # --- Cheetah numbers from OSTEP ---
    cheetah = t_io(4, 15000, 4096, 125)
    barracuda = t_io(9, 7200, 4096, 105)
    print("cheetah ms", round(cheetah, 3), "rate MB/s (1 MB = 1,000,000 B here; the book's 0.66 uses 1 MB = 1024 KB)", round(rate_mb_s(4096, cheetah), 2))
    print("barracuda ms", round(barracuda, 3), "rate MB/s", round(rate_mb_s(4096, barracuda), 2))
    assert abs(cheetah - 6.0) < 0.1
    assert abs(barracuda - 13.2) < 0.1
    # book says about 0.66 and 0.31 MB/s (it uses 1 MB = 1024 KB); ours is within 0.05
    assert abs(rate_mb_s(4096, cheetah) - 0.66) < 0.05
    assert abs(rate_mb_s(4096, barracuda) - 0.31) < 0.05
    # sequential 100 MB on the Cheetah is about 800 ms of transfer
    assert abs(100 / 125 * 1000 - 800) < 1

    # --- scheduling ---
    reqs = [98, 183, 37, 122, 14, 124, 65, 67]
    start = 53
    f, s, c = travel_fifo(start, reqs), travel_sstf(start, reqs), travel_look(start, reqs)
    print("head travel  FIFO", f, " SSTF", s, " LOOK", c)
    assert s < f
    assert c < f
    assert (f, s, c) == (640, 236, 299)

    # --- RAID capacity table, N=4 disks of 1000 GB ---
    N, B = 4, 1000
    cap = {"raid0": N * B, "raid1": N * B // 2, "raid4": (N - 1) * B, "raid5": (N - 1) * B}
    print(cap)
    assert cap == {"raid0": 4000, "raid1": 2000, "raid4": 3000, "raid5": 3000}

    # --- RAID 5 ---
    r = Raid5(4, 4)
    r.write_stripe(0, [b"AAAA", b"BBBB", b"CCCC"])
    # parity on disk 3 for stripe 0, on disk 2 for stripe 1
    assert r.parity_disk(0) == 3 and r.parity_disk(1) == 2
    r.write_stripe(1, [b"1111", b"2222", b"3333"])
    # small write costs 4 I/Os
    r.small_write(0, 1, b"ZZZZ")
    assert r.io == 4
    # parity still equals XOR of data after the small write
    assert r.disks[3][0] == xor_blocks([b"AAAA", b"ZZZZ", b"CCCC"])
    # lose disk 1: rebuild every stripe
    for st in (0, 1):
        # losing any one disk is survivable, so try every disk
        for lost in range(4):
            assert r.rebuild(lost, st) == r.disks[lost][st]
    print("all asserts passed")
```

**Test run**

```text
cheetah ms 6.033 rate MB/s (1 MB = 1,000,000 B here; the book's 0.66 uses 1 MB = 1024 KB) 0.68
barracuda ms 13.206 rate MB/s 0.31
head travel  FIFO 640  SSTF 236  LOOK 299
{'raid0': 4000, 'raid1': 2000, 'raid4': 3000, 'raid5': 3000}
all asserts passed
```

The head-travel numbers (FIFO 640, SSTF 236, LOOK 299) are the common textbook queue 98, 183, 37, 122, 14, 124, 65, 67 with the head at 53; I computed them with this script, I did not copy them from OSTEP.

## 7. Common mistakes

- Treating RAID as a backup. RAID does not protect against deleting a file, a bug or fire.
- Forgetting that RAID 1 write speed is the slower of the two disks, and capacity is half.
- Counting RAID 5 small writes as 1 I/O. It is 4 I/Os (2 reads, 2 writes).
- Forgetting a second failure during a rebuild. The chapter (and chapter 45) talk about latent sector errors that show up during reconstruction.
- Using SSTF and ignoring starvation.
- Mixing average rotation (half a turn) with a full turn.

## 8. How it shows up in the interview

Expect an OS MCQ on RAID capacity or on seek versus rotation. See [M01-os-and-threading-mcqs](../../example-questions/M01-os-and-threading-mcqs.md). The scheduling idea (sort then sweep) is a normal interval/sort coding task; compare [AQ-2 B16-interval-merge-line-sweep](../../../algorithm-coding/example-questions/B16-interval-merge-line-sweep.md).

**MCQs**

1. A 10,000 RPM disk: how long is one rotation? a) 3 ms b) 6 ms c) 10 ms d) 60 ms. **Answer: b.** 60,000 ms / 10,000 = 6 ms.
2. Which part usually dominates random 4 KB reads? a) transfer b) seek + rotation c) the bus d) the CPU. **Answer: b.**
3. 5 disks of 2 TB in RAID 5: usable space? a) 10 TB b) 8 TB c) 6 TB d) 5 TB. **Answer: b.** (N-1)*B = 4*2.
4. How many disk I/Os for one small write in RAID 5? a) 1 b) 2 c) 4 d) 5. **Answer: c.**
5. Why did RAID 5 replace RAID 4 for small random writes? a) more capacity b) parity is spread, so no single parity-disk bottleneck c) cheaper d) faster reads only. **Answer: b.**

**Likely follow-ups, with spoken answers**

- **Additive versus subtractive parity: when is each cheaper?** "Additive reads the other data blocks of the stripe, which is N-2 reads for N disks, then writes the new data and the new parity. That is N I/Os in total. Subtractive always costs 4: read old data, read old parity, write both. They tie at N = 4. For fewer disks additive is cheaper, for more disks subtractive wins. OSTEP leaves the cross-over as a question, so this is my own count."
- **What is the RAID 1 consistent-update problem?** "A mirrored write goes to two disks. If power fails after disk 0 but before disk 1, the two copies differ. We want both or neither. OSTEP's fix is a write-ahead log of what the RAID is about to do, replayed after a crash. Hardware keeps that log in a small battery-backed RAM, because logging to disk on every write is too slow."
- **Why do drives reorder requests themselves?** "Only the drive knows where the head is and how the platter is turning. So it can pick the request with the shortest seek plus rotation, not just the shortest seek. The OS sends a batch and the drive orders it."
- **Why is RAID not a backup?** "RAID protects against a disk failing. It copies a deleted file or a bad write to every disk too."

## 9. Say it like this

> "A disk read is seek plus rotation plus transfer. For a 15K RPM disk, a rotation is 4 ms, so average rotation is 2 ms. Add a 4 ms seek and one random 4 KB read costs about 6 ms. That is why random I/O gets under 1 MB per second while sequential gets over 100. RAID 0 stripes, RAID 1 mirrors, RAID 5 stores parity. Parity is the XOR of the blocks, so any one lost block can be rebuilt. A small write in RAID 5 is four I/Os."
