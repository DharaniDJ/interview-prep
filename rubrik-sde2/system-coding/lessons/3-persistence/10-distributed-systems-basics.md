# 10. Distributed systems basics

**OSTEP chapters:** 47 (A Dialogue on Distribution), 48 (Distributed Systems), 51 (Summary Dialogue on Distribution).
Sources I opened: [dialogue-distribution.pdf](https://pages.cs.wisc.edu/~remzi/OSTEP/dialogue-distribution.pdf), [dist-intro.pdf](https://pages.cs.wisc.edu/~remzi/OSTEP/dist-intro.pdf), [dist-dialogue.pdf](https://pages.cs.wisc.edu/~remzi/OSTEP/dist-dialogue.pdf).
Previous: [09-python-file-io-pread-pwrite-mmap](09-python-file-io-pread-pwrite-mmap.md). Next: [11-nfs](11-nfs.md). Index: [00-index](00-index.md).

## 1. The idea in plain words

Two machines talk over a network. The network can **lose**, **delay**, or **repeat** a message. A machine can **crash** at any time. The sender cannot tell "my message was lost" from "the receiver did the work but the reply was lost". Both look like silence.

The chapter's answer, in order:

1. Send the message and keep a copy. Start a **timer**.
2. The receiver sends an **ack** (a short "got it").
3. No ack before the timer? **Retry** the same message. (The chapter calls this timeout/retry.)
4. A retry can cause the receiver to see the **same message twice**. So give each message a unique identity, and let the receiver **detect duplicates**. A duplicate is acked but not given to the application again.

That is the whole chapter in four lines. Everything else (RPC, NFS) builds on it.

Delivery words you must know (the OSTEP chapter uses "exactly once" for the goal; the three-way split below is common industry vocabulary):

| Term | What the sender does | What can go wrong | Example |
|---|---|---|---|
| At-most-once | Send once, never retry | Message lost, work never done | UDP datagram with no retry |
| At-least-once | Retry until an ack arrives | Work done **more than once** | Timeout/retry with no dedupe |
| Exactly-once **effect** | Retry **and** the receiver dedupes | Needs memory for ids, or an idempotent operation | Idempotency key |

Honest note: delivering a message "exactly once" over a network that can lose replies is not possible by itself. What systems do is **at-least-once delivery + duplicate suppression = exactly-once effect**. The chapter reaches the same recipe (ack, retry, unique id or sequence counter). The sentence "true exactly-once delivery is impossible" is my general knowledge, not a line I read in the chapter.

**Idempotent** means: doing it many times has the same effect as doing it once. "Set balance to 500" is idempotent. "Add 10 to balance" is not. (NFS uses this idea heavily: see [11-nfs](11-nfs.md).)

**RPC (remote procedure call)** hides all this behind a normal function call. Pieces the chapter names: a **stub generator** (client stub and server stub), **marshaling** of arguments into a message, a **run-time library** that does timeout/retry and acks, and the server-side **dispatch**. It also covers: a server that sends an early "I got it" ack when a reply is slow; the client asking "still working?" now and then; splitting large arguments into packets; **byte order** (Sun's XDR format fixes one order); and **asynchronous** RPC (send, do other work, collect the result later). It names Sun RPC with rpcgen, and says gRPC and Apache Thrift are modern versions.

**The end-to-end argument** (chapter aside): the application at the end is the only place where some guarantees can really be made. The example in the chapter is a reliable file copy. The network can retry and ack every packet, but bytes can still be corrupted in the sender's memory or when the receiver writes to disk. The fix is an end-to-end check: after the transfer, read the file back on the receiver, compute a **checksum**, compare with the sender's. The chapter also says lower layers may still add help for speed. Do not rule that out.

**Which abstraction? (ch. 48.4).** One idea was **distributed shared memory (DSM)**: processes on different machines share one big virtual address space, and a page fault fetches the page from another machine. The chapter says it is not used today. Two reasons: failure (a lost machine takes pages with it, like a linked list whose `next` pointer points into missing memory) and speed (some memory accesses suddenly cost a network trip). **RPC** won because the call is visibly remote and failure is part of the interface.

## 2. Real-life analogy

Posting a cheque by mail and asking the bank to confirm.

- You post the cheque (**request**). The mail can lose it.
- The bank cashes it and posts a receipt (**reply**). The receipt can be lost.
- You see no receipt. You post the cheque again (**retry**). If the bank cashes both, you pay twice.
- Fix: each cheque has a **number** (idempotency key). The bank keeps a list of numbers it has cashed. A second cheque with the same number is not cashed again; the bank only sends the receipt again.

| Story | Real part |
|---|---|
| Cheque number | Idempotency key or sequence number |
| Bank's list of cashed numbers | Dedupe table on the server |
| Lost receipt | Lost reply |
| Posting it again | Retry after timeout |
| Phoning the bank to check the amounts at the end | End-to-end check |

## 3. Diagram

```mermaid
sequenceDiagram
    participant C as Client
    participant S as Server
    C->>S: charge(key=k1, 10)
    S->>S: apply, remember k1
    S--xC: reply lost
    Note over C: timer fires, no ack
    C->>S: charge(key=k1, 10)  (retry)
    S->>S: k1 seen, do NOT apply again
    S->>C: reply (saved answer)
```

Same flow as ASCII, with the failure cases:

```
case A: request lost    C --X--> S            retry is safe either way
case B: reply lost      C ----> S(done) <-X-- retry is a DUPLICATE
case C: server crashed  C --X--> S(down)      retry works after restart
```

The client cannot tell case A from case B. That is why the server must handle duplicates.

## 4. The OSTEP C idea in a few lines

The chapter builds on the UDP sockets API. UDP is an **unreliable** layer: it can lose and reorder packets. It does include a **checksum** to detect corruption, but corrupted packets are dropped, not repaired. The chapter's helper library wraps it (shape of Figures 48.1 and 48.2; I paraphrase the code, I do not copy it):

```c
int sd = UDP_Open(20000);                         // make a socket bound to a port
UDP_FillSockAddr(&addr, "host", 10000);           // name the server
UDP_Write(sd, &addr, message, BUFFER_SIZE);       // send one datagram
UDP_Read(sd, &addr, reply, BUFFER_SIZE);          // wait for one reply
```

Notice: nothing here retries. Retry, ack and duplicate detection are **your** job, or the RPC library's job. The chapter's tip on checksums: compute a checksum over the bytes at the sender, send it with the message, compute again at the receiver, and compare. A stronger checksum catches more changes but costs more to compute.

Duplicate detection, two ways from the chapter:

| Way | Memory | Problem |
|---|---|---|
| Remember every unique id ever seen | Grows without limit | Costly |
| **Sequence counter**: both sides count messages 1, 2, 3...; the receiver accepts only the next number | One number per peer | Works for a pair of peers in order |

My demo uses the first way (a table of keys). In real systems you **expire** old keys after a time window. Example from a public API: Stripe's docs say a key may be removed once it is at least 24 hours old, and that Stripe compares the new parameters with the first request and errors if they differ ([Stripe, idempotent requests](https://docs.stripe.com/api/idempotent_requests), opened). Other services may use other windows.

## 5. Worked numbers

Say each direction drops a message with probability 0.3.

| Quantity | Calculation | Value |
|---|---|---|
| One try fully succeeds (request and reply both arrive) | 0.7 x 0.7 | 0.49 |
| Expected tries per call | 1 / 0.49 | about 2.04 |
| Try where the **work is done but the reply is lost** | 0.7 x 0.3 | 0.21 |
| Try where the request is lost | 0.3 | 0.30 |

So per attempt, 21 in 100 attempts do the work and lose the reply. Each of those is a future duplicate. With 50 charges of 10 and **no** key, the demo below ended at balance **700**, not 500: 20 duplicate charges. With the key, it ended at **500**. In the run, 117 attempts were needed for 50 calls, about 2.34 per call (a random seed, so close to 2.04 but not equal).

Backoff arithmetic: wait 100 ms, then 200, 400, 800. After 5 tries you have waited 1.5 s. Add **jitter** (a random part) so a thousand clients do not all retry at the same instant. [General knowledge, not from the chapter.]

## 6. Runnable demo: retry with an idempotency key

**Brute force.** Retry until a reply comes. This is at-least-once, and it double-charges.

**Thought process.**

- The server cannot tell a retry from a new request. So the client must label the request.
- Give each logical request a key. The client reuses the **same key on every retry**.
- The server stores `key -> reply`. On a repeat, it returns the saved reply and does not apply the work.
- The server also saves the **request body** with the key. Same key with a different body is a client bug: refuse it (Stripe's docs describe the same rule). The demo asserts this.
- The check ("seen?") and the act ("apply and save") must be **one step**, or two threads with the same key both apply it.

**Better approach.** Idempotency key + saved reply, under one lock.

**Complexity.** Each call is O(1) average (dict lookup). Space is O(number of keys kept). That is why keys need an expiry.

**Thread note.** The GIL does **not** make a multi-step update atomic. `if key in seen` then `balance += ...` is several steps. The lock below guards both `seen` and `balance` together. Ask the interviewer which classes you may use (the only ones used here are `threading.Thread` and `threading.Lock`).

```python
# Lesson 10 demo: retry + idempotency key over a lossy "network".
# Single-threaded first. A thread-safe server follows at the end.
import random
import threading


class LossyNet:
    """Deterministic lossy link: each request or reply may be dropped."""

    def __init__(self, seed, drop_request=0.3, drop_reply=0.3):
        # A seeded generator makes every run repeat the same drops.
        self.rng = random.Random(seed)
        self.drop_request = drop_request
        self.drop_reply = drop_reply

    def call(self, server, request):
        # Lost request: the server never sees it. The client sees a timeout.
        if self.rng.random() < self.drop_request:
            raise TimeoutError("request lost")
        reply = server.handle(request)
        # Lost reply: the server DID the work. The client still sees a timeout.
        if self.rng.random() < self.drop_reply:
            raise TimeoutError("reply lost")
        return reply


class NaiveBank:
    """No duplicate check: a retried 'charge' is applied twice."""

    def __init__(self):
        self.balance = 0

    def handle(self, request):
        self.balance += request["amount"]
        return self.balance


class IdempotentBank:
    """Remembers the reply for each idempotency key."""

    def __init__(self):
        self.balance = 0
        # key -> (amount, saved reply). A real system must expire old keys.
        self.seen = {}
        # This lock guards BOTH `seen` and `balance`: check-then-act must be one step.
        self.lock = threading.Lock()

    def handle(self, request):
        key = request["key"]
        with self.lock:
            if key in self.seen:
                saved_amount, saved_reply = self.seen[key]
                # Same key but a different body is a client bug: refuse, do not guess.
                if saved_amount != request["amount"]:
                    raise ValueError("idempotency key reused with a different request")
                # Duplicate: answer again, do not apply again.
                return saved_reply
            self.balance += request["amount"]
            self.seen[key] = (request["amount"], self.balance)
            return self.balance


def call_with_retry(net, server, request, max_tries=20):
    """At-least-once delivery: keep sending until one reply comes back."""
    attempts = 0
    while attempts < max_tries:
        attempts += 1
        try:
            return net.call(server, request), attempts
        except TimeoutError:
            # Real code: wait with exponential backoff and jitter here.
            continue
    raise RuntimeError("gave up")


def run(server_cls, with_key, seed):
    net = LossyNet(seed)
    server = server_cls()
    total_attempts = 0
    for i in range(50):
        request = {"amount": 10}
        if with_key:
            request["key"] = f"charge-{i}"
        _, attempts = call_with_retry(net, server, request)
        total_attempts += attempts
    return server.balance, total_attempts


if __name__ == "__main__":
    # Brute force: retry with no key. 50 charges of 10 should be 500.
    naive_balance, naive_attempts = run(NaiveBank, with_key=False, seed=7)
    print("naive      balance:", naive_balance, "attempts:", naive_attempts)
    assert naive_balance > 500          # duplicates were applied

    # Better: same retries, plus an idempotency key.
    safe_balance, safe_attempts = run(IdempotentBank, with_key=True, seed=7)
    print("idempotent balance:", safe_balance, "attempts:", safe_attempts)
    assert safe_balance == 500          # exactly-once EFFECT
    assert safe_attempts > 50           # at-least-once DELIVERY (retries happened)

    # Same key sent twice by hand: one effect, same reply.
    bank = IdempotentBank()
    r1 = bank.handle({"key": "k1", "amount": 5})
    r2 = bank.handle({"key": "k1", "amount": 5})
    assert r1 == r2 == 5 and bank.balance == 5

    # Same key, different amount: refused, balance unchanged.
    try:
        bank.handle({"key": "k1", "amount": 99})
        raise AssertionError("conflict must be refused")
    except ValueError:
        pass
    assert bank.balance == 5

    # Threads: 8 threads send the SAME key at once. The lock keeps it to one effect.
    bank = IdempotentBank()
    threads = [threading.Thread(target=bank.handle, args=({"key": "same", "amount": 1},))
               for _ in range(8)]
    for t in threads:
        t.start()
    for t in threads:
        t.join()
    assert bank.balance == 1
    print("all asserts passed")
```

**Test run** (real output, `python3` 3.12, run with a 60 s time limit):

```
naive      balance: 700 attempts: 117
idempotent balance: 500 attempts: 117
all asserts passed
```

### 6b. Practice exercise P3-01: make the key store crash-safe

**Problem.** In the demo, `seen` lives in memory. Picture a crash **after** the balance changed and **before** the key was saved: on restart the key is unknown, the client retries, and the charge happens twice. Even with a durable table, writing the balance and the key as two separate writes has the same hole.

**Brute force.** Write the balance file, then write the key file. A crash between the two writes leaves one without the other.

**Thought process.**

- Make the key and the effect **one record**. One record is either fully on disk or not there.
- Use an **append-only journal**: one line per applied request, with a checksum (CRC) in front. State is the replay of the journal.
- A crash can leave a **torn last line**. On restart, replay up to the first bad checksum and cut the file there.
- Reply to the client only **after** `fsync`. Then "client saw success" implies "record is on disk".
- The other classic way is **write a new file, then `os.replace` it** (atomic rename, see lesson [03](03-files-and-directories-syscalls.md)). It is simple for a small table. A journal is cheaper when the table is large, because you append one line instead of rewriting everything.

**Better approach.** Journal with CRC and `fsync`. **Complexity:** `handle` is O(1) plus one `fsync`; restart is O(records in the journal). Space grows until you compact (rewrite the live keys to a new file and rename it; not shown). **Thread note:** two threads must not append two records that both compute `balance + amount` from the same old balance. One `threading.Lock` around "check key, build record, write, fsync, update memory" fixes that. The demo is single-threaded to stay short. Ask the interviewer which classes you may use.

```python
# Lesson 10 practice exercise P3-01: a CRASH-SAFE idempotency key store.
# Problem: if the key table is only in memory, a crash after "apply" and before
# "save key" makes the retry apply the effect twice.
# Fix: one append-only journal record holds the key AND the effect.
# State is rebuilt by replaying the journal. A torn last record is ignored.
import json
import os
import random
import tempfile
import zlib


class DurableBank:
    def __init__(self, path):
        self.path = path
        self.balance = 0
        # key -> (amount, reply). Rebuilt from the journal on start.
        self.seen = {}
        self._replay()
        self.fd = os.open(path, os.O_WRONLY | os.O_APPEND | os.O_CREAT, 0o600)

    def _replay(self):
        if not os.path.exists(self.path):
            return
        with open(self.path, "rb") as f:
            data = f.read()
        good_end = 0
        for line in data.split(b"\n")[:-1]:      # last piece has no newline: torn, drop it
            crc, _, body = line.partition(b" ")
            # A bad checksum means a torn or corrupt record: stop replay here.
            if not crc.isdigit() or int(crc) != zlib.crc32(body):
                break
            rec = json.loads(body)
            self.balance = rec["balance"]
            self.seen[rec["key"]] = (rec["amount"], rec["balance"])
            good_end += len(line) + 1
        if good_end != len(data):
            # Cut the torn tail so new records start on a clean line.
            with open(self.path, "r+b") as f:
                f.truncate(good_end)

    def handle(self, key, amount, crash_after_bytes=None):
        if key in self.seen:
            saved_amount, reply = self.seen[key]
            if saved_amount != amount:
                raise ValueError("key reused with a different request")
            return reply
        new_balance = self.balance + amount
        body = json.dumps({"key": key, "amount": amount, "balance": new_balance}).encode()
        line = str(zlib.crc32(body)).encode() + b" " + body + b"\n"
        if crash_after_bytes is not None:
            # Test hook: only part of the record reaches the disk, then "power loss".
            os.write(self.fd, line[:crash_after_bytes])
            os.fsync(self.fd)
            raise SystemExit("crash")
        os.write(self.fd, line)
        # The record is durable only after fsync. Reply to the client AFTER this.
        os.fsync(self.fd)
        self.balance = new_balance
        self.seen[key] = (amount, new_balance)
        return new_balance

    def close(self):
        os.close(self.fd)


if __name__ == "__main__":
    d = tempfile.mkdtemp()
    path = os.path.join(d, "journal")

    # Basic: apply, duplicate, reopen.
    b = DurableBank(path)
    assert b.handle("k1", 10) == 10
    assert b.handle("k1", 10) == 10 and b.balance == 10
    b.close()
    b = DurableBank(path)                    # restart: state comes from the journal
    assert b.balance == 10 and b.handle("k1", 10) == 10 and b.balance == 10
    b.close()

    # Crash in the middle of a record, then the client retries the same key.
    for cut in (0, 1, 5, 20):
        p2 = os.path.join(d, f"j{cut}")
        b = DurableBank(p2)
        b.handle("a", 5)
        try:
            b.handle("b", 7, crash_after_bytes=cut)
            raise AssertionError("must crash")
        except SystemExit:
            pass
        b.close()
        b = DurableBank(p2)                  # recovery drops the torn record
        assert b.balance == 5                # the half-written "b" did not count
        assert b.handle("b", 7) == 12        # retry applies it exactly once
        assert b.handle("b", 7) == 12
        b.close()

    # Random check against a simple model: random crashes, client retries until success.
    rng = random.Random(7)
    for trial in range(200):
        p3 = os.path.join(d, f"r{trial}")
        b = DurableBank(p3)
        expected = 0
        for i in range(rng.randint(1, 12)):
            amount = rng.randint(1, 9)
            expected += amount
            while True:
                try:
                    cut = rng.choice([None, None, rng.randint(0, 30)])
                    b.handle(f"k{i}", amount, crash_after_bytes=cut)
                    break
                except SystemExit:
                    b.close()
                    b = DurableBank(p3)      # restart after the crash, then retry
        assert b.balance == expected
        b.close()
    print("all asserts passed")
```

**Test run:**

```
all asserts passed
```

The random check crashes at random byte counts inside a record, restarts, retries the same key, and compares with a simple sum. It ran 200 trials with no mismatch.

## 7. Common mistakes

| Mistake | Why it hurts |
|---|---|
| Retrying a non-idempotent call with no key | Double charge, double booking |
| A new key on every retry | Defeats the key. The key belongs to the **logical request** |
| Check-then-act without a lock | Two threads with the same key both apply |
| No timeout | One lost message hangs the caller forever |
| Retrying at once, with no backoff | A retry storm makes an overloaded server worse |
| Same timeout for everything | Too short = needless duplicates; too long = slow failure detection |
| Trusting the network layer for correctness | The end-to-end argument says check at the ends |
| Keeping keys forever | Memory grows without limit |

## 8. How it shows up in the interview

Where it appears: the research pack lists "retries and idempotency, exactly/at-least-once, scale estimation, APIs" as follow-ups on HLD rounds, and says the design stance to take is "plan for a node dying mid-task, retries without double-counting, idempotency, and knowing when the result is complete." (Pack: [SDE2_Interview_Prep_Resources.pdf](/Users/nvchinta/.kiro/crew/uploads/4143434bf88644b7b11d2e7ddfc29444_SDE2_Interview_Prep_Resources.pdf), opened.) The pack's HLD prompts (large-file transfer and sync, message queue) are not question files in this manifest.

Question files that use these ideas (read the lesson, then solve the question there):

- [A15-ticket-booking](../../example-questions/A15-ticket-booking.md): a retried "book seat" must not book twice. (I opened it: it is about seat holds and expiry. The link here is only the retry part: a repeated "pay" call must not book a seat twice.)
- [A11-parallel-file-copy-pread-pwrite](../../example-questions/A11-parallel-file-copy-pread-pwrite.md): finish a copy with an end-to-end checksum.
- [A08-submit-work-block-until-complete](../../example-questions/A08-submit-work-block-until-complete.md): "know when the result is complete" is the same worry in one process.
- [A02-dependency-graph-with-retention](../../example-questions/A02-dependency-graph-with-retention.md): retries and expiry of saved state.

**MCQs**

1. A client times out. Which is true?
   (a) The server never got the request. (b) The server never replied. (c) The server may or may not have done the work. (d) The server crashed.
   **Answer: (c).** The client only knows it heard nothing.
2. Which operation is idempotent?
   (a) `balance += 10` (b) `balance = 500` (c) `append(file, x)` (d) `counter++`
   **Answer: (b).**
3. Retry on timeout alone gives which guarantee?
   (a) At-most-once (b) At-least-once (c) Exactly-once (d) None
   **Answer: (b).** Add dedupe to get exactly-once effect.
4. Why does the idempotency key stay the same across retries?
   (a) To save bytes. (b) So the server can match a retry to the first try. (c) Because TCP needs it. (d) For ordering.
   **Answer: (b).**
5. TCP/ack at every hop guarantees a file arrived intact on disk. True?
   **Answer: False.** Memory and disk errors at the ends are not covered. Verify end to end with a checksum.

**Likely follow-ups**

- "What if the server crashes after applying but before saving the key?" Save the key and the effect in **one atomic step** (one transaction, or one write). Otherwise a retry applies twice.
- "How long do you keep keys?" Longer than your longest retry window, then expire. Stripe's public docs say at least 24 hours (see section 4).
- "Two different requests, same key?" Reject if the body differs. [General practice.]
- "How do you pick a timeout?" From measured tail latency (P99), plus margin. Not from the average.
- "Why not exactly-once delivery?" See section 1.

## 9. Say it like this

> "A network can lose a request or a reply, and the sender cannot tell which. So I use a timer and retry. But a retry can run the work twice. So I give each request an idempotency key, and the server saves the reply under that key. If the key shows up again, it sends the saved reply and does not redo the work. That gives at-least-once delivery with an exactly-once effect. The check and the update happen under one lock, so two threads with the same key cannot both win. I still do an end-to-end check, like a checksum after a file copy, because lower layers cannot promise everything."

## 10. Sources

- OSTEP ch. 47, 48, 51 (links at the top; all opened and extracted).
- Research pack, sections on HLD follow-ups (opened).
- Delivery-semantics table and backoff/jitter notes: general knowledge, marked in the text.
