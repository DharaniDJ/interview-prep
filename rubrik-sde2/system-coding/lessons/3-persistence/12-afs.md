# 12. AFS: whole-file caching and callbacks

**OSTEP chapter:** 50 (The Andrew File System, AFS).
Sources I opened: [dist-afs.pdf](https://pages.cs.wisc.edu/~remzi/OSTEP/dist-afs.pdf). Simulator: [ostep-homework/dist-afs](https://github.com/remzi-arpacidusseau/ostep-homework/tree/master/dist-afs) (I read its README: `afs.py` generates random client traces of open, read, write and close, and you predict the values. I did **not** run it).
Previous: [11-nfs](11-nfs.md). Next: [13-security-authentication-access-control](13-security-authentication-access-control.md). Index: [00-index](00-index.md).

## 1. The idea in plain words

AFS is a file system built to **scale** to many clients. NFS asks the server often ("has this changed?"). AFS tries to ask almost never.

How:

1. **Whole-file caching.** On `open()`, the client fetches the **entire file** and stores it on its **local disk**. Then `read()` and `write()` are local, with no network. On `close()`, if the file changed, the client sends the **whole file** back (a `Store`). The chapter names the client code **Venus** and the server **Vice**.
2. **Callbacks** (AFSv2). When the client fetches a file, the server **promises** to tell the client if the file changes. Until the client hears that, it assumes its copy is good. The chapter says this is like **interrupts instead of polling**.
3. **File IDs (FIDs)** instead of pathnames. A FID has a volume id, a file id, and a "uniquifier" so ids can be reused. The **client** walks the path one directory at a time and caches each directory (with its own callback). The server no longer walks full paths.

Why a second version? The chapter says the designers **measured** AFSv1 and found two big problems:

- Path-traversal cost: the server spent much CPU walking paths for every `Fetch` and `Store`.
- Too many `TestAuth` messages ("is my copy still valid?"), most answered "yes, unchanged". Like NFS's `GETATTR` flood.

AFSv1 servers handled about 20 clients. After the redesign, about 50 clients per server (chapter numbers). The chapter calls the lesson **Patterson's Law: measure, then build.**

**Consistency rules** (easy to state, which is the point):

| Case | What happens |
|---|---|
| Different machines | Updates become visible at the server, and old cached copies are invalidated, **at the same moment: when the writer closes the file**. The server "breaks the callback" of every other client holding a copy. The next `open` there re-fetches. |
| Same machine | Writes are visible to other local processes **immediately** (normal Unix behavior). |
| Two machines write at once | **Last closer wins.** The whole file of whoever closes last stays. You never get a block-by-block mix (NFS can end up with a mix). |

**Crash recovery is harder than NFS**, because callbacks are **state kept in server memory**:

- **Client crash or reboot:** it may have missed callback messages. It treats **all cached files as suspect** and, on next use, sends `TestAuth` to ask the server if its copy is still valid.
- **Server crash:** callbacks live in memory, so the server forgets who caches what. Clients must learn the server restarted and treat all caches as suspect. Ways: the server tells every client "don't trust your cache" when it is back, or clients send periodic **heartbeats**.

The chapter's summary: a more scalable caching model costs more complex crash recovery. With NFS, clients hardly noticed a server crash.

**Performance in the chapter** (qualitative table, not measured numbers):

- First read of a file: about the same on both (both go to the network).
- Re-read of a file that fits in client memory: both fast (local memory).
- **Large file re-read** (bigger than client memory but fits on local disk): **AFS wins**, because the whole file sits on the local disk. NFS must go back to the server.
- Sequential write of a new file: about the same.
- **Overwrite** of an existing file: AFS is worse. It fetches the whole old file first and then overwrites it.
- **Small read or write inside a big file**: NFS is much better. AFS fetches the whole file on open, and writes the whole file back on close.

The chapter's "importance of workload" aside: AFS assumed most files are not shared often and are read **in full, sequentially**. An append-only log on a big file is a bad fit.

The chapter's Figure 50.4 compares 11 workloads. Four that matter (Lnet = network time per block, Lmem = memory, Ldisk = local disk, Lnet > Ldisk > Lmem):

| Workload | NFS | AFS | Winner |
|---|---|---|---|
| First read of a file (small, medium or large) | Lnet per block | Lnet per block (whole file fetched) | Tie |
| Re-read of a **large** file (too big for memory) | Lnet again | Ldisk, from the local disk copy | **AFS** |
| Sequential **overwrite** of an existing file | writes blocks only | fetches the old file first, then overwrites | **NFS** |
| Read or write a **small part** of a large file | proportional to the part | whole file fetched, and written back if changed | **NFS** |

Other AFS features the chapter lists: a **global namespace** (same names on every client), real **authentication**, flexible **access control lists**, and admin tools (volumes can move between servers to balance load). Also: the server uses **threads** in AFSv2, not one process per client.

Honest limit, from the chapter: cache consistency is **not a panacea**. Apps that really care about concurrent updates (for example a code repo) need explicit **file locking**. Also, AFS is "likely on the decline"; NFSv4 added server state (an "open" message) and looks more like AFS.

## 2. Real-life analogy

A **library with take-home books**.

- NFS: you read a book at the library desk and ask the clerk before each page if it changed.
- AFS: you **borrow the whole book** (fetch). You read and scribble at home. The library has your name on a slip (callback). If someone returns a **new edition**, the library phones you (callback break). When you return your annotated copy, it replaces the library's copy (close/store).

| Story | Real part |
|---|---|
| Borrowing the whole book | Whole-file fetch on open |
| Home copy | Local disk cache |
| Slip with your name | Callback registration |
| Phone call "new edition" | Callback break |
| Returning your copy | Store on close |
| Two people return copies | Last closer wins |
| Library loses its slips in a fire | Server crash loses callbacks; every client must re-check |

## 3. Diagram

```mermaid
sequenceDiagram
    participant A as Client A
    participant S as Server
    participant B as Client B
    A->>S: Fetch(F)  (callback set)
    B->>S: Fetch(F)  (callback set)
    A->>A: read/write local copy only
    A->>S: close() -> Store(F)
    S-->>B: break callback on F
    Note over B: B's copy is invalid
    B->>S: next open -> Fetch(F) (new version)
```

```
NFS (block, memory cache):   ask server often, small pieces, stateless server
AFS (whole file, disk cache): ask server rarely, big pieces, server remembers callbacks
```

## 4. NFS vs AFS

| Topic | NFS (v2, ch. 49) | AFS (v2, ch. 50) |
|---|---|---|
| Unit cached | Blocks | Whole files |
| Where cached | Client memory | Client local disk (and memory above it) |
| Server state | None (stateless) | Callbacks (in memory) |
| How staleness is handled | `GETATTR` check + 3 s attribute cache | Server callback break |
| When are updates visible? | After writer's `close()` and the reader's next `open`, plus attr-cache delay | At writer's `close()`; other copies invalid at once |
| Two writers | Mixed blocks possible | Last closer wins, whole file |
| Server crash | Client barely notices; retry works | Clients treat caches as suspect; must revalidate |
| Client crash | Nothing for the server to clean up | Client revalidates its cache with `TestAuth` |
| Best workload | Small reads or writes in big files | Whole-file, mostly-read, sequential access |
| Weak workload | Many `GETATTR`s; odd stale reads | Big file with small updates; appends; overwrites |
| Security / ACLs | "Quite primitive" for many years (chapter) | Authentication and ACLs built in |
| Names | Each client mounts as it likes | Global namespace |

## 5. Worked numbers

The demo below counts messages for 100 re-reads of a 1 KB file.

| System | Messages | Why |
|---|---|---|
| AFS-style | 1 | One `Fetch`. Then every open finds a valid callback. |
| Uncached block protocol with 256-byte blocks | 400 | 100 reads x 4 blocks |

That second row is a **worst case I made up**: real NFS clients **do** cache blocks, so a re-read of a small file is served from memory. The row only shows what callbacks buy over "ask every time", not a measured NFS number.

Whole-file cost: a 1 GB file, 1 byte changed.

| Step | Bytes moved |
|---|---|
| `open`: fetch whole file | 1,000,000,000 |
| `close`: store whole file | 1,000,000,000 |
| NFS-style block write | about one block (4,096) |

That is the "small update in a big file" weakness in numbers (my arithmetic).

## 6. Runnable demo: whole-file cache with callbacks

**Brute force.** Before every `open`, ask the server whether the file changed (AFSv1 `TestAuth`). Correct, but each open costs a server round trip.

**Thought process.**

- The server knows who fetched each file. Let it **remember** that (callback table).
- On a write-close, the server tells the other holders "your copy is invalid".
- A client with a valid copy opens it with **zero** server messages.
- After a client crash, callbacks may have been missed, so mark every cached file invalid and revalidate with a `TestAuth` before use.

**Better approach.** Callbacks. This is the code below.

**Complexity.** Open with a valid cache: O(1) messages and O(file size) local copy. Close after a change: O(clients holding the file) callback breaks, plus O(file size) transfer. Server state: O(files x clients).

**Thread note.** Single-threaded demo. A real server handles many clients at once. `store` does "write file, then break callbacks, then register writer". That sequence must be atomic with respect to `fetch`, or a client can fetch the old version after the break and keep a callback on stale data. One lock around the file and its callback set fixes that (the GIL does not make this multi-step update atomic). Ask the interviewer which classes you may use.

```python
# Lesson 12 demo: AFS-style whole-file caching with callbacks.
# Compares server message counts with a block-based NFS-style client.
# Single-threaded: the server's callback table would need a Lock in real life.


class AfsServer:
    def __init__(self):
        self.files = {}          # name -> bytes (whole file)
        self.callbacks = {}      # name -> set of clients holding a valid copy
        self.messages = 0

    def fetch(self, name, client):
        self.messages += 1
        # Register a callback: "I will tell you if this file changes."
        self.callbacks.setdefault(name, set()).add(client)
        return self.files.get(name, b"")

    def store(self, name, data, writer):
        self.messages += 1
        self.files[name] = data
        # Break callbacks: tell every OTHER client its copy is invalid.
        for client in list(self.callbacks.get(name, set())):
            if client is not writer:
                client.break_callback(name)
                self.callbacks[name].discard(client)
        self.callbacks.setdefault(name, set()).add(writer)

    def test_auth(self, name, version_hint):
        # Used after a crash: "is my cached copy still good?"
        self.messages += 1
        return self.files.get(name, b"") == version_hint


class AfsClient:
    def __init__(self, server):
        self.server = server
        self.cache = {}          # name -> bytes (whole file on local disk)
        self.valid = {}          # name -> bool, set false by a callback break
        self.open_buf = {}       # name -> working copy of an open file

    def break_callback(self, name):
        self.valid[name] = False

    def open(self, name):
        # Cache hit with a valid callback: ZERO server messages.
        if name in self.cache and self.valid.get(name):
            self.open_buf[name] = bytearray(self.cache[name])
            return
        data = self.server.fetch(name, self)
        self.cache[name] = data
        self.valid[name] = True
        self.open_buf[name] = bytearray(data)

    def read(self, name):
        return bytes(self.open_buf[name])          # local, no network

    def write(self, name, data):
        self.open_buf[name][:] = data              # local only until close

    def close(self, name):
        data = bytes(self.open_buf.pop(name))
        if data != self.cache.get(name):
            self.server.store(name, data, self)    # whole file goes back
            self.cache[name] = data
            self.valid[name] = True

    def crash_and_reboot(self):
        # Callback messages may have been missed: treat all cache as suspect.
        for name in self.valid:
            self.valid[name] = False

    def revalidate_and_open(self, name):
        # After a reboot: TestAuth first, refetch only if the copy is stale.
        if name in self.cache and self.server.test_auth(name, self.cache[name]):
            self.valid[name] = True
        self.open(name)


class UncachedBlockClient:
    """Worst case for a block protocol: no client cache at all, one READ per block.
    Real NFS clients DO cache blocks, so this only shows the cost of having no cache."""

    def __init__(self, server, block=4096):
        self.server, self.block = server, block

    def read(self, name):
        data = self.server.files[name]
        out = b""
        for i in range(0, len(data), self.block):
            self.server.messages += 1              # one READ per block
            out += data[i:i + self.block]
        return out


if __name__ == "__main__":
    s = AfsServer()
    a, b = AfsClient(s), AfsClient(s)
    s.files["F"] = b"v1v1v1v1v1v1"

    # Whole-file caching: first open fetches, later opens cost nothing.
    a.open("F"); assert a.read("F") == b"v1v1v1v1v1v1"; a.close("F")
    assert s.messages == 1
    for _ in range(5):
        a.open("F"); a.read("F"); a.close("F")
    assert s.messages == 1                         # five re-reads, zero messages

    # Callbacks: B writes and closes. A's copy is invalidated at that moment.
    b.open("F"); b.write("F", b"v2v2"); b.close("F")
    assert a.valid["F"] is False
    a.open("F")
    assert a.read("F") == b"v2v2"                  # refetched
    a.close("F")

    # Updates are NOT visible to others before close.
    a.open("F"); b.open("F")
    a.write("F", b"from-A")
    assert b.read("F") == b"v2v2"
    a.close("F")
    b.close("F")                                   # B wrote nothing: no store

    # Last closer wins, whole file (not a block mix).
    a.open("F"); b.open("F")
    a.write("F", b"AAAAAAAA"); b.write("F", b"BBBB")
    a.close("F"); b.close("F")
    assert s.files["F"] == b"BBBB"

    # Crash recovery: reboot, cache is suspect, TestAuth then maybe refetch.
    a.crash_and_reboot()
    assert a.valid["F"] is False
    before = s.messages
    a.revalidate_and_open("F")
    # A's cached copy was old (B won): TestAuth said no, so one more Fetch.
    assert s.messages == before + 2
    assert a.read("F") == b"BBBB"
    a.close("F")
    # Reboot again, copy is now current: TestAuth says yes, no refetch.
    a.crash_and_reboot()
    before = s.messages
    a.revalidate_and_open("F")
    assert s.messages == before + 1
    a.close("F")

    # Message count: 100 re-reads of a 1 KB file.
    s2 = AfsServer(); s2.files["big"] = b"x" * 1024
    c = AfsClient(s2)
    for _ in range(100):
        c.open("big"); c.read("big"); c.close("big")
    afs_msgs = s2.messages
    s3 = AfsServer(); s3.files["big"] = b"x" * 1024
    n = UncachedBlockClient(s3, block=256)   # small blocks to make the count visible
    for _ in range(100):
        n.read("big")
    print("AFS messages:", afs_msgs, " uncached 256-byte-block messages:", s3.messages)
    assert afs_msgs == 1 and s3.messages == 100 * 4
    print("all asserts passed")
```

**Test run:**

```
AFS messages: 1  uncached 256-byte-block messages: 400
all asserts passed
```

## 7. Common mistakes

| Mistake | Fact |
|---|---|
| "AFS caches blocks in memory like NFS" | AFS caches **whole files on local disk** (and then memory above that) |
| "Writes are visible right away everywhere" | Only to **local** processes. Other machines see them after `close()` |
| "Last writer wins" | Last **closer** wins, and the whole file |
| "AFS has no server state" | Callbacks are server state, kept in memory, lost on a crash |
| "Callbacks remove all consistency problems" | Not for concurrent updates. Use file locking |
| "AFS is always faster" | Not for small updates inside large files, appends, or overwrites |

## 8. How it shows up in the interview

This is a **concept** topic: "how do you keep client caches correct while keeping the server cheap?" The same shape appears in cache invalidation, "sync a large file between systems" (pack HLD prompt C1, not a manifest file), and CDN-style designs. Polling (NFS `GETATTR`) versus push (AFS callbacks) is a standard trade-off to state.

Links:

- [A17-snapshot-map](../../example-questions/A17-snapshot-map.md): a snapshot is a frozen version; "close makes a new version visible" is the same idea.
- [D02-in-memory-file-system](../../example-questions/D02-in-memory-file-system.md): open, read, write, close semantics.
- [11-nfs](11-nfs.md) for the comparison; [10-distributed-systems-basics](10-distributed-systems-basics.md) for retries.

**MCQs**

1. What does an AFS callback promise?
   (a) The client will poll (b) The server will tell the client if its cached file changes (c) Writes are instant (d) The server never crashes
   **Answer: (b).**
2. Two clients modify the same file and close at different times. Final file?
   (a) Block-by-block mix (b) The file of the client that closed **last** (c) The first closer's file (d) An error
   **Answer: (b).**
3. After a client reboots, what must AFS do with its cache?
   (a) Trust it (b) Treat it as suspect and revalidate (c) Delete everything (d) Nothing
   **Answer: (b).**
4. Which workload is worst for AFS?
   (a) Read a whole small file twice (b) Append a few bytes to a huge log (c) Read a large file repeatedly (d) Create a new file
   **Answer: (b).**
5. A server crash is harder in AFS than NFS because:
   (a) Callback state in memory is lost, and clients must learn that (b) It uses UDP (c) Files are small (d) It has no ACLs
   **Answer: (a).**

**Likely follow-ups**

- "Polling or push?" Callbacks are push. They cut traffic but add server state and recovery work.
- "How does a client know the server restarted?" Server message after boot, or client heartbeats (chapter).
- "Why did the server spend CPU in v1?" Full-path traversal on each request. Fix: FIDs and client-side path walking.
- "What if two writers matter?" Add explicit locking. Baseline consistency is for casual use.

## 9. Say it like this

> "AFS caches the whole file on the client's local disk. Open fetches the file, reads and writes are local, and close sends it back if it changed. The server gives each client a callback, a promise to tell it if the file changes. So a client does not ask the server whether its copy is still good. When someone closes a changed file, the server breaks the callbacks of other holders, and their next open fetches the new version. If two clients write at once, the last one to close wins, as a whole file. The price is state on the server: after a crash, clients must treat their caches as suspect and revalidate. It is great for whole-file, mostly-read access, and bad for small updates inside big files."

## 10. Sources

- OSTEP ch. 50 (opened, extracted, read in full except the references).
- ostep-homework `dist-afs` README (opened, not run).
- The "about 50 clients per server" and "20 clients" figures are the chapter's; I did not verify them elsewhere.
