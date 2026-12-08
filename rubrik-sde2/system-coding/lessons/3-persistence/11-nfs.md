# 11. NFS: a stateless file protocol

**OSTEP chapter:** 49 (Sun's Network File System, NFS).
Source I opened: [dist-nfs.pdf](https://pages.cs.wisc.edu/~remzi/OSTEP/dist-nfs.pdf). Simulator folder I looked at: [ostep-homework/dist-nfs](https://github.com/remzi-arpacidusseau/ostep-homework/tree/master/dist-nfs) (its README says it holds one sample trace from the Berkeley Auspex NFS traces; there is no simulator script to run there).
Previous: [10-distributed-systems-basics](10-distributed-systems-basics.md). Next: [12-afs](12-afs.md). Index: [00-index](00-index.md).

## 1. The idea in plain words

NFS lets many client machines use files that live on one server. The chapter studies **NFSv2**. Its main goal was **simple and fast server crash recovery**. Why? One server, many clients. When the server is down, everyone waits.

The trick is a **stateless protocol**. The server keeps **no memory of which client has which file open**. Each request carries everything the server needs. So after a crash the server just restarts and answers the next request. Nothing to rebuild.

What this looks like:

- A **file handle** names a file. It has three parts: a **volume identifier** (which file system), an **inode number** (which file), and a **generation number** (bumped when an inode number is reused, so an old handle cannot reach a new file).
- Protocol messages: `GETATTR`, `SETATTR`, `LOOKUP`, `READ`, `WRITE`, `CREATE`, `REMOVE`, `MKDIR`, `RMDIR` (the chapter lists more fields; these are the ones I read).
- `READ` carries: file handle, **offset**, count. `WRITE` carries: file handle, **offset**, count, data. There is no "current position" on the server.
- The **client** keeps the file descriptor, the file handle it maps to, and the current file offset. The client fills the offset into every request.

Why not keep state on the server? The chapter's example: the server crashes after a first read but before the second. The server's open-file info was in memory and is lost. And a client that opens a file and then crashes leaves a file descriptor open on the server that nobody will ever close. Shared state makes crash handling hard.

**Idempotent operations make retries safe.** A client sends a request. If no reply comes (lost request, lost reply, or server down), the client just **sends it again**. This works because `READ` and `WRITE` are **idempotent**:

- `READ`, `GETATTR`, `LOOKUP`: only read, so repeating changes nothing.
- `WRITE`: "put these bytes at this offset". Doing it twice leaves the same file. The client treats a lost message and a crashed server the same way.

Not everything is idempotent. The chapter's example: `MKDIR`. The server makes the directory, the reply is lost, the client retries, and now the server says "already exists". The operation worked but the client sees a failure. The chapter calls this "Voltaire's Law": perfect is the enemy of the good. Accept the rare odd case.

**Client caching** makes NFS fast, and it makes a **cache consistency problem**. The chapter splits it in two:

| Subproblem | Question | NFSv2 answer |
|---|---|---|
| **Update visibility** | When do my writes become visible to other clients? | **Flush-on-close** (also called close-to-open): on `close()` the client sends all dirty data to the server. A later `open()` on another client sees the latest version. |
| **Stale cache** | I cached a file. Someone else changed it. Do I read old data? | Before using cached data, the client sends `GETATTR` and compares the **modification time**. If newer, drop the cached copy. |

That check floods the server with `GETATTR`. So clients added an **attribute cache**: attributes are kept for a short time (the chapter says "say 3 seconds"). For those seconds the client trusts its cache and sends nothing. Cost: for up to that long, you may read an **old version**. The chapter says this made it "very hard to understand or reason about exactly what version of a file one was getting."

Last rule, **server-side write buffering**: the server **must not** reply "success" to a `WRITE` until the data is on stable storage. The chapter's example: three block writes a, b, c. The server acks the second from memory only, then crashes. The client believes all three worked. The file ends up with a, old data, c. Fix: commit to disk before the ack. This is why vendors used battery-backed memory to make writes fast (the chapter names Network Appliance as an example).

## 2. Real-life analogy

A hotel front desk that **never remembers guests**.

- Every request is written on a full slip: "Room 12 (handle), page 3 (offset), put this text".
- The clerk can go on a break (crash) and a new clerk takes over. Slips are self-contained, so nothing is lost.
- If you are not sure a slip arrived, hand in the same slip again. Writing "page 3 = this text" twice gives the same page.
- A slip that says "add one more line" is dangerous to repeat. That is a non-idempotent call.

| Story | Real part |
|---|---|
| Full slip | One stateless request |
| Room number | File handle |
| Page number | Offset |
| Handing the slip in again | Retry |
| Your photocopy of the register | Client cache |
| Copy is "good for 3 seconds" | Attribute cache |
| Clerk signs only after filing | Server commits before ack |

## 3. Diagram

```mermaid
sequenceDiagram
    participant C1 as Client 1
    participant S as Server
    participant C2 as Client 2
    C2->>S: GETATTR (mtime = t0)
    C2->>C2: cache file, attrs good for 3 s
    C1->>C1: write (buffered locally)
    C1->>S: close() -> WRITE (flush-on-close)
    Note over C2: within 3 s: trusts attr cache, reads OLD data
    C2->>S: after 3 s: GETATTR (mtime = t1, newer)
    C2->>S: READ (fresh data)
```

```
client:  fd -> (file handle, offset)        server: (nothing per client)
READ  = [fh, offset, count]                  repeating it is harmless
WRITE = [fh, offset, count, data]            repeating it is harmless
```

## 4. The OSTEP C idea in a few lines

The chapter shows how a system call turns into protocol messages (shape of its Figure 49.4; my paraphrase):

```c
// open("foo.txt") on the client becomes LOOKUP messages walking the path
fh = LOOKUP(root_fh, "foo.txt");       // server returns a file handle + attributes
// the client now keeps: fd -> (fh, offset 0)
read(fd, buf, 4096);                   // becomes READ(fh, offset=0, count=4096)
// the client advances its own offset to 4096
read(fd, buf, 4096);                   // becomes READ(fh, offset=4096, count=4096)
close(fd);                             // client-only cleanup; no server message for plain reads
```

Key point: the server never sees `open` or `close`. That is what "stateless" means in code.

## 5. Worked numbers

Attribute cache of 3 seconds. A file is read once per second by Client 2.

| Time | Event | Server messages |
|---|---|---|
| t=0 | Client 2 opens: `GETATTR`, then `READ` | 2 |
| t=1, t=2 | Reads from cache, attrs still fresh | 0 |
| t=1 | Client 1 closes: `WRITE` + attr refresh | server gets the new data |
| t=2 | Client 2 reads: **old data** (stale window) | 0 |
| t=3 or later | Client 2 attr cache expired: `GETATTR` sees newer mtime, then `READ` | 2 |

Without the attribute cache, every read would cost one `GETATTR`. With 100 reads in 3 seconds, that is 100 messages versus 1. The price: up to 3 seconds of staleness.

Idempotent write retry: `WRITE(fh, offset 0, "hello")` sent 5 times leaves the file as "hello". `append "!"` sent twice leaves "hello!!" (one "!" was wanted).

## 6. Runnable demo: stateless server, idempotent WRITE, flush-on-close, attribute cache

**Brute force.** A server that remembers open files and a "current position" per client. After a crash the position is gone, so a retried `read` gives the wrong bytes. Every client must re-open. That is the stateful design the chapter rejects.

**Thought process.**

- Put the offset in every request. Then the server needs no per-client memory.
- Make `WRITE` mean "bytes at offset". Then a retry is safe.
- Clients buffer writes and send them at `close()`.
- Clients cache data, and trust cached attributes for a short time to avoid asking the server on every read.

**Better approach.** The code below uses a fake clock so results are exact. It models my reading of the chapter: `open` always asks the server (so a later open sees the latest version), and reads between open and close use the 3-second attribute cache. The chapter (49.9) promises that "a subsequent open from another node will see the latest file version". Real clients differ in how they check on open, so treat the demo as a model, not as the real client.

**Complexity.** Server operations are O(size of data moved). Cache lookups are O(1). The point of the design is fewer **messages**, not fewer CPU steps.

**Thread note.** This demo is single-threaded. A real server handles requests on many threads. The in-memory file table would need a lock around each read-modify-write of a file buffer (the GIL does not make `extend` plus slice-assign atomic as a pair).

```python
# Lesson 11 demo: a stateless NFS-like server, idempotent WRITE, and the
# two client-cache rules: flush-on-close and a 3-second attribute cache.
# A fake clock replaces real time so the test is exact.


class Clock:
    def __init__(self):
        self.now = 0.0

    def advance(self, seconds):
        self.now += seconds


class NfsServer:
    """Stateless: no open-file table. Every request carries everything it needs."""

    def __init__(self):
        # file handle -> bytearray. A handle is (inode, generation) here.
        self.files = {}
        self.mtime = {}
        self.clock = None
        self.next_inode = 1
        self.requests = 0

    def create(self):
        self.requests += 1
        fh = (self.next_inode, 0)
        self.next_inode += 1
        self.files[fh] = bytearray()
        self.mtime[fh] = self.clock.now
        return fh

    def read(self, fh, offset, count):
        self.requests += 1
        return bytes(self.files[fh][offset:offset + count])

    def write(self, fh, offset, data):
        # Idempotent: "put these bytes at this offset". Doing it twice = once.
        self.requests += 1
        buf = self.files[fh]
        if len(buf) < offset + len(data):
            buf.extend(b"\0" * (offset + len(data) - len(buf)))
        buf[offset:offset + len(data)] = data
        self.mtime[fh] = self.clock.now

    def append_not_idempotent(self, fh, data):
        # Counter-example: "add at the end" changes the result if repeated.
        self.requests += 1
        self.files[fh].extend(data)

    def getattr(self, fh):
        self.requests += 1
        return {"size": len(self.files[fh]), "mtime": self.mtime[fh]}


class NfsClient:
    ATTR_TTL = 3.0   # seconds. The chapter says "say 3 seconds".

    def __init__(self, server, clock):
        self.server = server
        self.clock = clock
        self.data_cache = {}    # fh -> (bytes, mtime when cached)
        self.attr_cache = {}    # fh -> (attrs, time fetched)
        self.dirty = {}         # fh -> bytearray of local writes not yet sent

    def _attrs(self, fh):
        cached = self.attr_cache.get(fh)
        if cached and self.clock.now - cached[1] < self.ATTR_TTL:
            return cached[0]            # no server trip: may be stale!
        attrs = self.server.getattr(fh)
        self.attr_cache[fh] = (attrs, self.clock.now)
        return attrs

    def open(self, fh):
        # Close-to-open: on open, force a fresh GETATTR (skip the attr cache).
        attrs = self.server.getattr(fh)
        self.attr_cache[fh] = (attrs, self.clock.now)
        cached = self.data_cache.get(fh)
        if cached and cached[1] != attrs["mtime"]:
            del self.data_cache[fh]     # file changed: drop stale data

    def read(self, fh):
        # Between open and close, only the attribute cache is consulted.
        attrs = self._attrs(fh)
        cached = self.data_cache.get(fh)
        if cached and cached[1] == attrs["mtime"]:
            return cached[0]
        data = self.server.read(fh, 0, attrs["size"])
        self.data_cache[fh] = (data, attrs["mtime"])
        return data

    def write(self, fh, data):
        # Buffered locally. The server does not know yet.
        self.dirty.setdefault(fh, bytearray()).extend(data)

    def close(self, fh):
        # Flush-on-close: updates become visible at the server now.
        if fh in self.dirty:
            self.server.write(fh, 0, bytes(self.dirty.pop(fh)))
            attrs = self.server.getattr(fh)
            self.attr_cache[fh] = (attrs, self.clock.now)
            self.data_cache[fh] = (self.server.read(fh, 0, attrs["size"]), attrs["mtime"])


if __name__ == "__main__":
    clock = Clock()
    server = NfsServer()
    server.clock = clock
    c1, c2 = NfsClient(server, clock), NfsClient(server, clock)
    fh = server.create()

    # 1. Idempotent WRITE: replaying the same request leaves the same file.
    server.write(fh, 0, b"hello")
    server.write(fh, 0, b"hello")      # a retry after a lost reply
    assert server.read(fh, 0, 100) == b"hello"

    # 2. A non-idempotent op breaks under replay.
    server.append_not_idempotent(fh, b"!")
    server.append_not_idempotent(fh, b"!")   # retry
    assert server.read(fh, 0, 100) == b"hello!!"   # wrong: one "!" was meant
    server.write(fh, 0, b"hello")
    server.files[fh][:] = b"hello"

    # 3. Server "crash and restart": nothing to recover, state lives in the request.
    server_after = server           # same disk, no open-file table to rebuild
    assert server_after.read(fh, 1, 3) == b"ell"

    # 4. Flush-on-close: C1 writes, C2 sees nothing until C1 closes.
    c2.open(fh)
    assert c2.read(fh) == b"hello"
    c1.open(fh)
    clock.advance(1)
    c1.write(fh, b"HELLO WORLD")
    assert server.read(fh, 0, 100) == b"hello"      # not visible yet
    c1.close(fh)
    assert server.read(fh, 0, 100) == b"HELLO WORLD"

    # 5. Stale window: C2 is still inside its 3-second attribute cache.
    clock.advance(1)                                 # 1 s since c2 fetched attrs... c1 close at t=1
    assert c2.read(fh) == b"hello"                   # stale: attr cache says "unchanged"
    clock.advance(3)
    assert c2.read(fh) == b"HELLO WORLD"             # TTL expired: GETATTR, new data

    # 6. Re-open always checks the server (close-to-open).
    c3 = NfsClient(server, clock)
    c3.open(fh)
    assert c3.read(fh) == b"HELLO WORLD"
    before = server.requests
    for _ in range(10):
        c3.read(fh)                                  # all served from caches
    assert server.requests == before
    print("requests to server:", server.requests)
    print("all asserts passed")
```

**Test run:**

```
requests to server: 21
all asserts passed
```

## 7. Common mistakes

| Mistake | Fix or fact |
|---|---|
| "NFS has no state at all" | The **protocol** is stateless. The server still has files and disks. The client keeps fd, offset and caches. |
| Calling `append` idempotent | It is not. `WRITE at offset` is. |
| Saying flush-on-close means instant visibility | Visible after the writer calls `close()` and another client **opens**. |
| Forgetting the attribute cache | A client can read stale data for a few seconds even after the writer closed. |
| Server acks a write from memory | A crash then loses an acked write. The ack must follow stable storage. |
| Thinking `MKDIR` retry is safe | It can fail on a retry even though the first one worked. |

## 8. How it shows up in the interview

NFS itself is rarely asked. The ideas are: **idempotent retries**, **stateless request design**, **cache invalidation with a time window**, and **commit before ack**. These appear in HLD follow-ups (retries, idempotency) listed in the research pack, and in any "design a file sync / file server" prompt.

Links (manifest names):

- [A12-file-read-write-at-offset](../../example-questions/A12-file-read-write-at-offset.md): the `pread`/`pwrite` style "offset in every call" is exactly the NFS request shape.
- [D02-in-memory-file-system](../../example-questions/D02-in-memory-file-system.md): a handle-plus-offset API.
- [A11-parallel-file-copy-pread-pwrite](../../example-questions/A11-parallel-file-copy-pread-pwrite.md): idempotent positional writes make retries and parallel workers safe.
- Lesson [09-python-file-io-pread-pwrite-mmap](09-python-file-io-pread-pwrite-mmap.md) and [12-afs](12-afs.md) (the comparison).

**MCQs**

1. Why does an NFSv2 `WRITE` carry an offset?
   (a) To save bandwidth (b) So the server needs no per-client position, and a retry is safe (c) For security (d) Because disks need it
   **Answer: (b).**
2. Which is NOT idempotent?
   (a) `READ` (b) `GETATTR` (c) `WRITE` at offset (d) `MKDIR` of a new name
   **Answer: (d).** A repeat fails with "exists".
3. Flush-on-close means:
   (a) Each `write()` goes to the server at once (b) On `close()`, dirty data goes to the server (c) Cache is cleared on open (d) The server flushes its disk on boot
   **Answer: (b).**
4. A client reads old data for two seconds after another client closed the file. Most likely cause?
   (a) Server bug (b) Attribute cache not yet expired (c) Lost packet (d) Wrong file handle
   **Answer: (b).**
5. Why must the server write to stable storage before replying to `WRITE`?
   (a) Clients retry only on error; an early ack plus a crash loses data silently (b) It is faster (c) For ordering of reads (d) For the generation number
   **Answer: (a).**

**Likely follow-ups**

- "Why not keep open-file state on the server for speed?" Crash recovery gets hard (chapter section 49.4). NFSv4 later added server state (this is said at the end of the AFS chapter).
- "How would you make `MKDIR` retry-safe?" Give the request a unique id and let the server remember it (see [10](10-distributed-systems-basics.md)). The chapter says why bother: rare case.
- "What is the generation number for?" Inode reuse: an old handle must not open a new file.
- "How would you bound the staleness?" Shorter attribute timeout (more messages) or callbacks (see [12-afs](12-afs.md)).

## 9. Say it like this

> "NFS is stateless on purpose. Every request has the file handle and the offset, so the server keeps nothing per client. If the server crashes, it restarts and just answers the next request. Reads and writes at an offset are idempotent, so on a timeout the client sends the same request again. For speed, clients cache. They flush dirty data when the file is closed, and they check the modification time with GETATTR before using cached data. To avoid too many GETATTRs they cache attributes for about three seconds, so a client can read a slightly old version in that window. And the server must put a write on stable storage before it says success, or a crash can silently lose it."

## 10. Sources

- OSTEP ch. 49 (opened, extracted, read sections 49.1 to 49.12).
- ostep-homework `dist-nfs` README (opened).
- Reminder: in the chapter the 3-second value is introduced as "say 3 seconds", an example, not a fixed rule.
