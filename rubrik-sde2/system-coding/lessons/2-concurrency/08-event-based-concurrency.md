# 08. Event-based concurrency

**OSTEP chapter:** 33 [Event-based Concurrency (Advanced)](https://pages.cs.wisc.edu/~remzi/OSTEP/threads-events.pdf). The `ostep-code` repo has no folder for this chapter (I checked the `threads-events` path on GitHub's API and it returned nothing), and the homework section of the chapter asks you to build a small server yourself. See the chapter's questions.
**Prev:** [07-concurrency-bugs-and-deadlock](07-concurrency-bugs-and-deadlock.md) | **Next:** [09-monitors-and-python-mapping](09-monitors-and-python-mapping.md)

## 1. The idea in plain words

Threads are not the only way to serve many clients. The **event-based** style uses **one thread** and a loop:

```text
while True:
    events = wait_for_ready_events()      # select / poll
    for e in events:
        handle(e)                         # must be quick; never block
```

The OS call `select()` (or `poll()`) tells you which sockets or files are **ready** to read or write. You handle each one, then loop. This is the **event loop**. The code that handles an event is the **event handler**.

Why people like it:

- **No locks** for the handlers: only one handler runs at a time. No races between handlers, no deadlock.
- You decide the order of handling, so you have the scheduler's power.
- No thread stack per client.

Why it is hard:

| Problem (OSTEP) | Meaning |
|---|---|
| **Never block** | One blocking call (`recv` on an empty socket, a disk read, a page fault) freezes **all** clients. The chapter's tip: don't block in event-based servers. |
| **Asynchronous I/O** | Disk reads need special calls (the book discusses the `aio_*` family, `struct aiocb`) so you can start a read and be told when it ends. |
| **Manual stack management** | A thread keeps its progress on its **stack**. An event handler returns, so the stack is gone. You must save the state (the "continuation") in an object yourself. |
| **One CPU only** | One loop uses one CPU. To use more CPUs you run several loops, and the locking problems are back. |
| **Completion news** | When an async read ends you either poll for it (the `aio_error` call in the book) or get a **UNIX signal**. The book has an aside on signals: they interrupt a process, and they bring their own bugs. |
| **Hard to integrate** | Some calls block (page faults, a library call); an API change may turn a non-blocking handler into a blocking one. |

## 2. Real-life analogy

A **single waiter** with a pager on every table. He does not stand and watch one table. When a pager buzzes (an event), he does one short job (take an order, bring the bill) and goes back to listening. If he stops to chat for ten minutes at one table (a blocking call), every other table waits.

Threads are a **separate waiter per table**: easy to think about, but they bump into each other in the kitchen (shared state).

## 3. Diagram

```text
              +-------------------- one thread -------------------+
  clients     |   select([c1, c2, c3])  ->  "c2 and c3 are ready"  |
  c1 c2 c3 -->|        |                                           |
              |        +--> handle(c2) (short) --> handle(c3) ---+ |
              |                    ^                              | |
              +--------------------+------------- loop ------------+-+
```

Per-connection state (manual stack management):

```text
Conn:  sock | buf (half-read line) | out (bytes still to send)
```

## 4. The OSTEP C idea in a few lines

```c
fd_set readFDs;
FD_ZERO(&readFDs);
for (fd = minFD; fd < maxFD; fd++) FD_SET(fd, &readFDs);
int rc = select(maxFD+1, &readFDs, NULL, NULL, NULL);   // block until something is ready
for (fd = minFD; fd < maxFD; fd++)
    if (FD_ISSET(fd, &readFDs)) processFD(fd);
```

Three timeout choices: `NULL` blocks forever, a zero timeout returns at once (polling), a positive timeout waits at most that long.

## 5. Worked numbers

Three clients. Client 1 sends `hel`, then `lo\nbye\n`. With one `recv` per readiness you may get half a line, one line, or three lines. The handler must:

1. append the bytes to `conn.buf`,
2. split off every complete line (ends with `\n`),
3. keep the rest in `conn.buf`.

So `hel` yields 0 lines. Then `lo\nbye\n` makes `buf = "hello\nbye\n"`, which yields 2 lines. This is the "state on the stack" a thread would have kept in a local variable.

## 6. Python demo

Python's standard library has `select`, `selectors` and `asyncio`. (`select` and `socket` are outside the thread-only class list on purpose: this topic is about I/O, not about building thread tools.) This demo uses only `select.select` and `socket.socketpair()` (two connected sockets in one process), so it needs no network and no threads. It handles two clients, partial lines, a timer heap and a closing client, all in one thread.

File: `event_loop.py`

```python
import heapq
import select
import socket
import time


# OSTEP ch 33: one thread, one loop. Ask the OS "which sockets are ready?" (select), handle each,
# never block inside a handler. Because there is one thread, there are no locks.
# State that a thread would keep on its stack ("manual stack management") lives in a Conn object.
class Conn:
    def __init__(self, sock):
        self.sock = sock
        # bytes read so far that do not yet form a full line
        self.buf = b""
        # bytes we still owe the client (we never block on a full send buffer)
        self.out = b""


class Server:
    def __init__(self):
        # fd -> Conn
        self.conns = {}
        # heap of (due_time, seq, callback)
        self.timers = []
        self._seq = 0
        self.handled = 0

    def add(self, sock):
        sock.setblocking(False)
        self.conns[sock.fileno()] = Conn(sock)

    def call_later(self, delay, cb):
        self._seq += 1
        heapq.heappush(self.timers, (time.monotonic() + delay, self._seq, cb))

    # one turn of the loop; returns after timeout seconds at most
    def step(self, timeout=0.05):
        # wake up in time for the next timer
        if self.timers:
            timeout = max(0.0, min(timeout, self.timers[0][0] - time.monotonic()))
        rlist = [c.sock for c in self.conns.values()]
        wlist = [c.sock for c in self.conns.values() if c.out]
        readable, writable, _ = select.select(rlist, wlist, [], timeout)
        for s in readable:
            self._on_readable(self.conns[s.fileno()])
        for s in writable:
            self._on_writable(self.conns[s.fileno()])
        now = time.monotonic()
        while self.timers and self.timers[0][0] <= now:
            heapq.heappop(self.timers)[2]()

    def _on_readable(self, c):
        data = c.sock.recv(4096)
        if not data:
            del self.conns[c.sock.fileno()]
            c.sock.close()
            return
        c.buf += data
        # a read may hold half a line or three lines: handle every complete line, keep the rest
        while b"\n" in c.buf:
            line, c.buf = c.buf.split(b"\n", 1)
            c.out += line.upper() + b"\n"
            self.handled += 1

    def _on_writable(self, c):
        n = c.sock.send(c.out)
        c.out = c.out[n:]


def read_all(sock, want, srv, tries=100):
    got = b""
    sock.setblocking(False)
    for _ in range(tries):
        srv.step(0.01)
        try:
            got += sock.recv(4096)
        except BlockingIOError:
            pass
        if len(got) >= want:
            break
    return got


if __name__ == "__main__":
    srv = Server()
    (c1, s1), (c2, s2) = socket.socketpair(), socket.socketpair()
    srv.add(s1); srv.add(s2)

    # client 1 sends a line in TWO pieces; the server must keep the first half and wait
    c1.send(b"hel")
    srv.step(0.01)
    assert srv.handled == 0
    c1.send(b"lo\nbye\n")
    # client 2 sends at the same moment: one thread serves both
    c2.send(b"ping\n")
    assert read_all(c1, 10, srv) == b"HELLO\nBYE\n"
    assert read_all(c2, 5, srv) == b"PING\n"
    assert srv.handled == 3

    # timer fires without any thread
    fired = []
    srv.call_later(0.05, lambda: fired.append(1))
    t0 = time.monotonic()
    while not fired and time.monotonic() - t0 < 2:
        srv.step(0.01)
    assert fired == [1]

    # a closed client is removed from the loop
    c1.close()
    for _ in range(5):
        srv.step(0.01)
    assert s1.fileno() == -1 and len(srv.conns) == 1
    c2.close(); s2.close()
    print("ok")
```

Test run (`python3 event_loop.py`, Python 3.12.9, exit code 0):

```text
ok
```

`step()` is one turn of the loop. The timer heap uses `heapq` and `time.monotonic()`; the loop never waits longer than the next timer is due. This is the same idea as the delayed scheduler in lesson [12](12-thread-pools-and-shutdown.md), but the waiting is done by `select` and not by a Condition.

In the interview, "build a thread-safe X" means threads. Event loops come up as theory (MCQs, "why not threads?"). Python's `asyncio` is event-based; do not use it in a thread-based System Coding round unless the interviewer allows it.

## 7. Common mistakes

| Mistake | Effect |
|---|---|
| Blocking in a handler (`time.sleep`, blocking `recv`, a long loop) | Every client stalls. |
| Assuming one `recv` equals one message | TCP is a byte stream. Parse from a buffer. |
| Sending without checking how many bytes were sent | Partial sends lose data. Keep an output buffer. |
| Forgetting to remove closed connections | The loop sees "readable" forever (recv returns empty). |
| Mixing threads and a loop without locks | The no-lock advantage is gone. |
| "Event-based is always faster" | It saves thread cost; it does not give more CPUs. |

## 8. How it shows up in the interview

**Question files:** [M01-os-and-threading-mcqs](../../example-questions/M01-os-and-threading-mcqs.md), [A07-web-crawler-multithreaded](../../example-questions/A07-web-crawler-multithreaded.md) (thread-based crawling; compare the event style). Persistence side: [01-io-devices](../3-persistence/01-io-devices.md).

### OA-style MCQs

**Q1.** In a single-threaded event loop, why are locks usually not needed between handlers?
A) the GIL  B) only one handler runs at a time  C) handlers are atomic instructions  D) the kernel locks them
**Answer: B.**

**Q2.** What is the worst thing a handler can do?
A) return quickly  B) block on I/O  C) write to a buffer  D) set a timer
**Answer: B.** All clients wait.

**Q3.** "Manual stack management" means:
A) you malloc the stack  B) you save per-request state in objects because handlers return  C) you pin threads  D) you use `fork`
**Answer: B.**

**Q4.** `select()` with a zero timeout:
A) blocks forever  B) returns immediately (polling)  C) raises  D) closes sockets
**Answer: B.**

**Q5.** An event server on a 16-core machine. How do you use all cores?
A) you cannot  B) run several loops (processes or threads), which brings back some locking  C) raise the timeout  D) use `notify_all`
**Answer: B.**

### Likely follow-ups

- "Threads or events for 10,000 connections?" Events scale with less memory per client; threads are simpler to write. Say the trade-off, then ask the interviewer's constraint.
- "How do you do a long computation in an event server?" Hand it to a worker thread or process, and post the result back as an event.
- "What does `select` hide?" Per-call cost grows with the number of descriptors, so large servers use faster mechanisms (the book only names `select`/`poll`; I will not claim more [GUESS: `epoll`/`kqueue` exist for this, check before quoting]).

## 9. Say it like this

> "An event server uses one thread and a loop. It asks the OS which sockets are ready, handles each one quickly, and loops. Handlers do not run at the same time, so I need no locks between them. The rules are: never block, keep a buffer per connection because a read can hold half a message, and remember that one loop uses one CPU. For this interview I would use threads, a lock and conditions. I would mention events as the option when there are very many connections."
