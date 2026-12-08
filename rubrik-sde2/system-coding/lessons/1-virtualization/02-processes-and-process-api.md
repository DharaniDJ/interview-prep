# 02 Processes and the process API

**OSTEP chapters covered:** Ch 4 (The Abstraction: The Process), Ch 5 (Interlude: Process API).
Sources opened: [cpu-intro.pdf](https://pages.cs.wisc.edu/~remzi/OSTEP/cpu-intro.pdf), [cpu-api.pdf](https://pages.cs.wisc.edu/~remzi/OSTEP/cpu-api.pdf). Code read: `p1.c`-`p4.c` in the `cpu-api` folder of ostep-code. Simulator read and run: `process-run.py` from ostep-homework.

Previous: [01-what-an-os-does](01-what-an-os-does.md). Next: [03-limited-direct-execution-and-context-switch](03-limited-direct-execution-and-context-switch.md).

---

## 1. The idea in plain words

A **program** is a file on disk: instructions and static data. It does nothing by itself.

A **process** is a program that is running. The OS gives it:

- an **address space** (its private memory: code, heap, stack),
- **registers** (including the program counter, PC, and the stack pointer),
- **I/O information** (a list of open files; on UNIX the first three are 0 = stdin, 1 = stdout, 2 = stderr).

The OS keeps a record for each process, called a **process control block (PCB)**. The list of all PCBs is the **process list**. OSTEP shows the xv6 version (`struct proc`) in Figure 4.5.

**Process states** (OSTEP Ch 4):

| State | Meaning |
|---|---|
| Running | Using a CPU now |
| Ready | Could run, but the OS chose another process |
| Blocked | Waiting for something (for example disk I/O); cannot use the CPU |

The book also mentions an initial state while being created and a final state where it has exited but is not cleaned up yet (called **zombie** in UNIX). A parent calls `wait()` to clean it up.

**The process API** on UNIX has three key calls:

| Call | What it does |
|---|---|
| `fork()` | Make a new process that is a copy of the caller. Returns the child's PID to the parent, and 0 to the child |
| `wait()` / `waitpid()` | Parent waits for a child to finish |
| `exec()` | Replace the current program with another one. It does not return on success |

## 2. Real-life analogy

A **recipe** is a program. **Cooking from it right now**, with your ingredients on the counter and your place marked in the recipe, is a process.

- `fork()` = a photocopy of you, mid-cooking, with a copy of the kitchen. The copy knows it is the copy because you tell it "you are number 0".
- `exec()` = the copy throws away its recipe and starts a different one.
- `wait()` = you stand at the door until the copy is done.
- A zombie = the copy finished, but nobody has signed its "done" slip yet.

## 3. Diagram

```mermaid
stateDiagram-v2
    [*] --> Ready: created
    Ready --> Running: scheduled
    Running --> Ready: descheduled (timer)
    Running --> Blocked: I/O request
    Blocked --> Ready: I/O done
    Running --> Zombie: exit
    Zombie --> [*]: parent calls wait
```

```text
shell types:  prog > out.txt

 shell (parent)
    | fork()
    +---------------------> child (copy of shell)
    |                          | close stdout / dup2(file, 1)
    | wait()                   | exec("prog")  <- code replaced, fd 1 still points to out.txt
    |                          | ... runs, writes to fd 1 = file
    | <---- exit status -------+
```

## 4. The OSTEP C idea, in a few lines

```c
// p2.c idea: fork, then wait
int rc = fork();
if (rc < 0)       { exit(1); }                 // fork failed
else if (rc == 0) { /* child runs here */ }     // child sees rc == 0
else              { int wc = wait(NULL); }    // parent: rc is child's pid; wait for it
```

```c
// p4.c idea: redirect output, then exec
close(STDOUT_FILENO);                       // free fd 1
open("./p4.output", O_CREAT|O_WRONLY|O_TRUNC, S_IRWXU);  // lowest free fd = 1
execvp("wc", myargs);                       // run wc; its output goes to the file
```

Why this works: UNIX gives a new file the lowest free descriptor. The shell can set things up **between** `fork` and `exec`. That is why the book says the split into two calls is a good design (Lampson's law: "get it right"). `pipe()` works the same way: the output of one process goes into a kernel queue and the next process reads from it. `kill()` sends **signals**, for example Ctrl-C sends SIGINT and Ctrl-Z sends SIGTSTP.

OSTEP also says the output of `p1.c` is **not deterministic**: after `fork` either the parent or the child may print first. Adding `wait()` makes the order fixed.

## 5. Worked numbers

**A. Process states, traced by hand.** This is the idea of OSTEP Figure 4.4. I/O takes 5 ticks (the default of `process-run.py -L 5`). P0 does one I/O. P1 does 4 CPU steps.

| Tick | P0 | P1 | CPU used? |
|---|---|---|---|
| 1 | RUN:io | READY | yes (P0) |
| 2 | BLOCKED | RUN:cpu | yes |
| 3 | BLOCKED | RUN:cpu | yes |
| 4 | BLOCKED | RUN:cpu | yes |
| 5 | BLOCKED | RUN:cpu | yes |
| 6 | DONE | DONE | |

The CPU is busy in 5 of 5 ticks while work exists. If the OS had **not** switched to P1 while P0 waited, the CPU would sit idle for 5 ticks. This is the "overlap" idea. The Python script in demo 6 prints this exact trace.

**B. Real simulator run.** I ran the OSTEP simulator:
`python3 process-run.py -l 3:0,5:100 -c -p -S SWITCH_ON_IO`
(P0 = 3 instructions that are all I/O, P1 = 5 CPU instructions). Output summary:

| Setting | Total time | CPU busy | IO busy |
|---|---|---|---|
| SWITCH_ON_IO (run P1 while P0 waits) | 21 | 11 (52.38%) | 15 (71.43%) |
| SWITCH_ON_END (finish P0 first) | 26 | 11 (42.31%) | 15 (57.69%) |

Switching on I/O saves 5 ticks (26 to 21), because P1's 5 steps hide inside P0's waiting.

**C. Exit status.** `os.waitstatus_to_exitcode(status)` gives the exit code (0-255) if the child exited. If a signal killed it, the result is **minus the signal number**: SIGTERM is 15, so -15.

## 6. Runnable demos

All scripts are Python 3.12. Run on macOS. `os.fork()` is POSIX only. Python 3.12 prints a DeprecationWarning if you `fork` while other threads exist (I saw it on this machine), so do not mix the two in real code.

### Demo 1: fork and wait

Brute force: start a child and `sleep` until it is probably done. This is wrong: sleep is a guess. Thought process: `waitpid(pid)` blocks until that exact child exits and returns its status. Better approach: decode the status with `os.waitstatus_to_exitcode`. Complexity: O(1) time and space in the parent.

```python
"""fork + wait: the OSTEP p2.c idea in Python. Child exit code comes back to the parent."""
import os


def spawn_and_wait(exit_code):
    pid = os.fork()
    if pid == 0:
        # child: leave with a chosen code; _exit skips parent-side cleanup
        os._exit(exit_code)
    # parent: wait for that exact child, then decode the raw status
    got_pid, status = os.waitpid(pid, 0)
    assert got_pid == pid
    return os.waitstatus_to_exitcode(status)


if __name__ == "__main__":
    # fork returns 0 in the child and the child's pid in the parent
    print("exit code from child:", spawn_and_wait(7))
    assert spawn_and_wait(0) == 0
    assert spawn_and_wait(7) == 7
    # a second wait has no child left to wait for
    try:
        os.wait()
        raise AssertionError("expected ChildProcessError")
    except ChildProcessError:
        pass
    print("OK")
```

Test run:

```text
exit code from child: 7
OK
```

### Demo 2: redirect and exec (what a shell does for `prog > file`)

Brute force: run the program and capture output in the parent. Thought process: the child can point fd 1 at the file with `dup2` before `exec`, because open files survive `exec`. The `finally` makes sure a failed `exec` leaves with code 127, so the child never continues as a second copy of the parent.

```python
"""fork + redirect + exec: how a shell runs `prog > file`. (OSTEP p4.c, in Python.)"""
import os
import sys
import tempfile


def run_with_redirect(argv, path):
    pid = os.fork()
    if pid == 0:
        # child: open the file, point fd 1 (stdout) at it, then become the new program
        fd = os.open(path, os.O_CREAT | os.O_WRONLY | os.O_TRUNC, 0o600)
        os.dup2(fd, 1)
        os.close(fd)
        try:
            os.execvp(argv[0], argv)
        finally:
            # exec only returns on failure; leave with the shell's "not found" code
            os._exit(127)
    _, status = os.waitpid(pid, 0)
    return os.waitstatus_to_exitcode(status)


def read_text(path):
    with open(path) as f:
        return f.read()


if __name__ == "__main__":
    with tempfile.TemporaryDirectory() as d:
        out = os.path.join(d, "out.txt")
        code = run_with_redirect([sys.executable, "-c", "print('hello from exec')"], out)
        print("exit", code, "file has:", read_text(out).strip())
        assert code == 0
        assert read_text(out) == "hello from exec\n"
        # a missing program: exec fails, child exits 127
        assert run_with_redirect(["no-such-program-xyz"], out) == 127
    print("OK")
```

Test run:

```text
exit 0 file has: hello from exec
OK
```

### Demo 3: a pipe between two processes

Thought process: the parent must close its own copy of the write end. If it does not, `read` never returns end-of-file, because a writer still exists.

```python
"""Two processes joined by a pipe, like `producer | consumer` in a shell."""
import os


def pipeline(words):
    r, w = os.pipe()
    pid = os.fork()
    if pid == 0:
        # child = producer: write words into the pipe, then close it
        os.close(r)
        for word in words:
            os.write(w, (word + "\n").encode())
        os.close(w)
        os._exit(0)
    # parent = consumer: close my copy of the write end, or I never see end-of-file
    os.close(w)
    chunks = []
    while True:
        data = os.read(r, 4096)
        if data == b"":
            break
        chunks.append(data)
    os.close(r)
    os.waitpid(pid, 0)
    return b"".join(chunks).decode().split()


if __name__ == "__main__":
    got = pipeline(["a", "b", "c"])
    print(got)
    assert got == ["a", "b", "c"]
    print("OK")
```

Test run:

```text
['a', 'b', 'c']
OK
```

### Demo 4: signals and zombies

`ps` was blocked by my sandbox, so I check the zombie another way: `os.kill(pid, 0)` sends no signal and only tests that the pid still exists. After the child has exited but before `waitpid`, the pid still exists. That is the zombie. After `waitpid` it is gone. Note: I proved "pid still in the table", not the letter `Z` that `ps` would show.

```python
"""Signals and zombies: kill() sends a signal; a child that exited stays a zombie until waited on."""
import os
import signal
import time


def kill_sleeping_child():
    pid = os.fork()
    if pid == 0:
        # child: sleep a long time; the signal will end it first
        time.sleep(30)
        os._exit(0)
    os.kill(pid, signal.SIGTERM)
    _, status = os.waitpid(pid, 0)
    # a negative code means "ended by that signal"
    return os.waitstatus_to_exitcode(status)


def pid_exists(pid):
    # signal 0 sends nothing; it only checks that the pid is still in the process table
    try:
        os.kill(pid, 0)
        return True
    except ProcessLookupError:
        return False


def zombie_demo():
    r, w = os.pipe()
    pid = os.fork()
    if pid == 0:
        # child: exit at once; its copy of the write end closes on exit
        os.close(r)
        os._exit(0)
    # parent: close my write end, then read until end-of-file = the child is gone
    os.close(w)
    os.read(r, 1)
    os.close(r)
    # the child exited but I have not called wait: its pid is still in the table
    before = pid_exists(pid)
    os.waitpid(pid, 0)
    return before, pid_exists(pid)


if __name__ == "__main__":
    code = kill_sleeping_child()
    print("child exit code after SIGTERM:", code)
    assert code == -signal.SIGTERM
    before, after = zombie_demo()
    print("pid in table after exit, before wait:", before, "| after wait:", after)
    # exited but not reaped: the zombie still holds a table slot
    assert before is True
    # waitpid removed it
    assert after is False
    print("OK")
```

Test run:

```text
child exit code after SIGTERM: -15
pid in table after exit, before wait: True | after wait: False
OK
```

### Demo 5: subprocess, the everyday wrapper

In real code you usually use `subprocess`, which does fork, exec, pipes and wait for you. Pass a **list** of arguments (no shell) so user text cannot inject commands.

```python
"""subprocess is the everyday wrapper over fork + exec + pipe + wait."""
import subprocess
import sys


def run_python(code, stdin_text=""):
    p = subprocess.run([sys.executable, "-c", code], input=stdin_text,
                       capture_output=True, text=True, timeout=20)
    return p.returncode, p.stdout, p.stderr


if __name__ == "__main__":
    # a list of args, no shell: safe against injection from user text
    rc, out, _ = run_python("import sys; print(sys.stdin.read().upper())", "hello")
    print(rc, out.strip())
    assert rc == 0 and out.strip() == "HELLO"
    rc, _, _ = run_python("raise SystemExit(3)")
    assert rc == 3
    # a runaway child is stopped by the timeout (run() kills and reaps it)
    try:
        subprocess.run([sys.executable, "-c", "import time; time.sleep(30)"], timeout=0.3)
        raise AssertionError("expected timeout")
    except subprocess.TimeoutExpired:
        pass
    print("OK")
```

Test run:

```text
0 HELLO
OK
```

### Demo 6: a tiny process-state simulator

This is the same idea as `process-run.py`, in about 40 lines. Single-threaded, deterministic.

```python
"""A tiny process-state simulator (Figure 4.3 / 4.4 idea): RUN, READY, BLOCKED, DONE.
Each process is a list of 'cpu' or 'io' steps. An I/O blocks the process for IO_LEN ticks."""
IO_LEN = 5


def simulate(programs):
    n = len(programs)
    pc = [0] * n
    blocked_until = [0] * n
    done = [False] * n
    trace = []
    t = 0
    cur = 0
    while not all(done):
        t += 1
        # wake processes whose I/O is finished
        for p in range(n):
            if blocked_until[p] and blocked_until[p] <= t:
                blocked_until[p] = 0
                # an I/O that was the last step completes the process
                if pc[p] == len(programs[p]):
                    done[p] = True
        # prefer the current process; else the next ready one (switch on I/O)
        order = [(cur + k) % n for k in range(n)]
        pick = next((p for p in order if not done[p] and not blocked_until[p]), None)
        row = []
        for p in range(n):
            if done[p]:
                row.append("DONE")
            elif p == pick:
                row.append("RUN:" + programs[p][pc[p]])
            elif blocked_until[p]:
                row.append("BLOCKED")
            else:
                row.append("READY")
        if pick is not None:
            cur = pick
            ins = programs[pick][pc[pick]]
            pc[pick] += 1
            if ins == "io":
                blocked_until[pick] = t + IO_LEN
            # finished: no steps left and no I/O pending
            if pc[pick] == len(programs[pick]) and ins != "io":
                done[pick] = True
        trace.append(row)
    return trace


if __name__ == "__main__":
    # P0 does one I/O; P1 does 4 CPU steps while P0 waits
    trace = simulate([["io"], ["cpu"] * 4])
    for i, row in enumerate(trace, 1):
        print(i, row)
    # tick 2: P0 is blocked while P1 uses the CPU. That is the overlap.
    assert trace[1] == ["BLOCKED", "RUN:cpu"]
    # the CPU was never idle in ticks 1-5, because P1 always had work
    assert all(any(c.startswith("RUN") for c in row) for row in trace[:5])
    # P0 wakes at tick 6 (1 + IO_LEN) and is DONE; the run has 5 busy ticks
    assert trace[-1] == ["DONE", "DONE"] and len(trace) == 6
    print("OK")
```

Test run:

```text
1 ['RUN:io', 'READY']
2 ['BLOCKED', 'RUN:cpu']
3 ['BLOCKED', 'RUN:cpu']
4 ['BLOCKED', 'RUN:cpu']
5 ['BLOCKED', 'RUN:cpu']
6 ['DONE', 'DONE']
OK
```

### Demo 7: what `exec` keeps (the pid and open descriptors)

Brute force: read the man page and trust it. Thought process: prove it. The child runs `exec` into a fresh Python program that writes to a descriptor number it was given. If the descriptor survived `exec`, the write works, and the new program reports the **same pid** that `fork` gave us. The Linux man page for `execve` says descriptors stay open across `execve` unless they are marked close-on-exec (`FD_CLOEXEC`) ([man7 execve(2)](https://man7.org/linux/man-pages/man2/execve.2.html), opened for this lesson). Python adds a twist: since Python 3.4 files you open are **non-inheritable** by default, which means Python sets close-on-exec for you. The second run shows the new program failing to write. Call `os.set_inheritable(fd, True)` when you want a descriptor to pass through. Complexity: O(1).

```python
"""What exec keeps: the process id and open file descriptors (unless marked close-on-exec).
Python adds a twist: files you open with os.open are NON-inheritable by default (PEP 446),
which means Python sets close-on-exec for you."""
import os
import sys

CHILD_CODE = (
    "import os, sys\n"
    "fd = int(sys.argv[1])\n"
    "try:\n"
    "    os.write(fd, ('pid=%d ok' % os.getpid()).encode())\n"
    "except OSError:\n"
    "    os._exit(9)\n"
)


def run(inheritable):
    r, w = os.pipe()
    # os.pipe() gives non-inheritable ends; we choose for the write end
    os.set_inheritable(w, inheritable)
    pid = os.fork()
    if pid == 0:
        os.close(r)
        # replace this process with a new Python program; pid stays the same
        os.execv(sys.executable, [sys.executable, "-c", CHILD_CODE, str(w)])
        os._exit(127)
    os.close(w)
    data = os.read(r, 100)
    os.close(r)
    _, status = os.waitpid(pid, 0)
    return pid, data, os.waitstatus_to_exitcode(status)


if __name__ == "__main__":
    fd = os.open("/dev/null", os.O_RDONLY)
    # the default in Python 3.4 and later
    assert os.get_inheritable(fd) is False
    os.close(fd)
    pid, data, code = run(True)
    print("inheritable fd:", data.decode(), "| exit", code, "| pid I forked:", pid)
    # the exec'd program wrote through the descriptor it inherited, and its pid is the pid fork gave
    assert code == 0 and data == f"pid={pid} ok".encode()
    pid, data, code = run(False)
    print("non-inheritable fd: data", data, "| exit", code)
    # close-on-exec closed it at exec time, so the new program could not write (it exits with 9)
    assert code == 9 and data == b""
    print("OK")
```

Test run:

```text
inheritable fd: pid=11830 ok | exit 0 | pid I forked: 11830
non-inheritable fd: data b'' | exit 9
OK
```

## 7. Talking between processes (IPC) and the cost of a process

Two processes have separate memory (lesson [01-what-an-os-does](01-what-an-os-does.md), demo 1). To share data they need help from the OS. Three common ways:

| Way | Shape | Good for | Watch out |
|---|---|---|---|
| Pipe (`os.pipe`) | One-way byte stream through a kernel queue. OSTEP Ch 5 shows it as the `|` of a shell | Parent and child, a producer and a consumer | One direction only. Close the ends you do not use |
| Socket (`socket.socketpair`, or network sockets) | Two-way stream | A request and a reply. Sockets can also reach another machine | You must frame messages yourself (a stream has no message edges) |
| Shared memory (`mmap`) | Both processes see the same bytes | Large data, no copy per message | **You must lock it yourself.** The GIL does not help across processes, and a multi-step update is not atomic |

The table rows for sockets and shared memory are general knowledge, not from the OSTEP chapters I read. Only the pipe row is in Ch 5. [GUESS: when to prefer which; it is my judgment.]

Cost of making one: I measured 200 rounds of fork plus wait, and 200 rounds of thread start plus join, on this Mac. In the run pasted below a process cost about 1.1 ms and a thread about 0.05 ms, roughly 20 times less. A second run gave about 1.1 ms and 0.05 ms again, but treat both as one machine's numbers. A process costs far more than a thread because the OS must set up a new address space ([14-complete-vm-systems](14-complete-vm-systems.md) covers the copy-on-write trick that makes `fork` cheaper than a full copy). The numbers change with the machine, so the script prints them and never asserts them.

### Demo 8: pipe, socketpair and shared memory

Thought process: use each one for a tiny job (send bytes, request and reply, write a number into shared memory). An anonymous `mmap` made **before** `fork` is shared with the child. Plain Python data is copied at fork, so a change in the child is invisible to the parent. Wait for the child (`waitpid`) before you read the shared bytes, so you do not read half a write. The script forks processes first and starts threads afterward, because Python warns when you fork while other threads are alive. Complexity: O(1) per message.

```python
"""Three ways for two processes to talk: pipe, socketpair, shared memory (mmap).
Then a rough cost of making a process vs a thread (printed, not asserted)."""
import mmap
import os
import socket
import struct
import threading
import time


def via_pipe():
    r, w = os.pipe()
    pid = os.fork()
    if pid == 0:
        os.close(r)
        os.write(w, b"hello by pipe")
        os._exit(0)
    os.close(w)
    data = os.read(r, 100)
    os.close(r)
    os.waitpid(pid, 0)
    return data


def via_socketpair():
    # a socketpair is a two-way pipe: both ends can read and write
    a, b = socket.socketpair()
    pid = os.fork()
    if pid == 0:
        a.close()
        request = b.recv(100)
        b.sendall(request.upper())
        os._exit(0)
    b.close()
    a.sendall(b"ping")
    reply = a.recv(100)
    a.close()
    os.waitpid(pid, 0)
    return reply


def via_shared_memory():
    # an anonymous mmap made BEFORE fork is shared with the child (no copy on write for it)
    mem = mmap.mmap(-1, 16)
    pid = os.fork()
    if pid == 0:
        mem[0:8] = struct.pack("<q", 12345)
        os._exit(0)
    os.waitpid(pid, 0)
    # waitpid is the signal that the child is done, so reading now is safe
    value = struct.unpack("<q", mem[0:8])[0]
    mem.close()
    return value


def ordinary_memory_is_not_shared():
    box = [1]
    pid = os.fork()
    if pid == 0:
        box[0] = 99
        os._exit(0)
    os.waitpid(pid, 0)
    return box[0]


def cost_of_a_process(n):
    t0 = time.perf_counter()
    for _ in range(n):
        pid = os.fork()
        if pid == 0:
            os._exit(0)
        os.waitpid(pid, 0)
    return (time.perf_counter() - t0) / n


def cost_of_a_thread(n):
    t0 = time.perf_counter()
    for _ in range(n):
        t = threading.Thread(target=lambda: None)
        t.start()
        t.join()
    return (time.perf_counter() - t0) / n


if __name__ == "__main__":
    assert via_pipe() == b"hello by pipe"
    assert via_socketpair() == b"PING"
    assert via_shared_memory() == 12345
    # plain Python memory is copied at fork, so the child's change is invisible here
    assert ordinary_memory_is_not_shared() == 1
    # processes first, threads after: Python warns if you fork while other threads are alive
    per_proc = cost_of_a_process(200)
    per_thread = cost_of_a_thread(200)
    print(f"create + finish one process: {per_proc * 1e6:.0f} us | one thread: {per_thread * 1e6:.0f} us")
    # numbers depend on the machine, so only check they are real measurements
    assert per_proc > 0 and per_thread > 0
    print("OK")
```

Test run:

```text
create + finish one process: 1062 us | one thread: 49 us
OK
```

## 8. Common mistakes

- Forgetting `wait()`. The child stays a zombie and uses a slot in the process table. A long-running parent that spawns many children can run out.
- In the child after `fork` in Python, calling `sys.exit()` instead of `os._exit()`. `sys.exit` runs cleanup handlers twice (once in each process) and can flush buffers twice.
- Not closing unused pipe ends. The reader hangs forever.
- Assuming the parent prints before the child. The order is not fixed (OSTEP Ch 5).
- Using `shell=True` with user text. That is an injection risk.
- Calling `exec` and putting code after it, expecting it to run. On success `exec` never returns.
- Mixing `fork` and threads. Only the calling thread exists in the child. Locks held by other threads stay locked forever in the child.
- Using shared memory between processes with no lock. Two processes doing `x += 1` on the same bytes lose updates, the same as threads.
- Expecting a file you opened in Python to reach the program you `exec`. Python files are non-inheritable by default (demo 7).

## 9. How it shows up in the interview

Questions like "what happens on fork?", "what is a zombie?", "process vs thread?" are common concept checks. A coding task may ask you to run work in a child process or to explain a shell pipeline.

Question files: [M01-os-and-threading-mcqs](../../example-questions/M01-os-and-threading-mcqs.md). For process vs thread in depth: [../2-concurrency/01-processes-vs-threads](../2-concurrency/01-processes-vs-threads.md).

### Practice MCQs

**Q1.** After `rc = fork()`, what is `rc` in the child?
A) The parent's pid. B) The child's pid. C) 0. D) -1.
**Answer: C.** The parent gets the child's pid. -1 means fork failed.

**Q2.** A parent forks 1000 children and never calls wait. The children exit. What are they?
A) Orphans. B) Zombies. C) Daemons. D) Threads.
**Answer: B.** (Orphans are children whose parent died first.)

**Q3.** Why does a shell do `fork`, then set up redirection, then `exec`, instead of one call?
A) fork is faster. B) It lets the child change its own file descriptors before the new program starts. C) exec needs a parent. D) For security only.
**Answer: B.**

**Q4.** `os.waitstatus_to_exitcode(status)` returns -9. What happened?
A) Child exited with code 9. B) Child was killed by signal 9 (SIGKILL). C) Child is still running. D) Parent was killed.
**Answer: B.**

**Q5.** In a pipe between a producer and a consumer, the consumer never sees end-of-file. A likely cause?
A) The pipe is full. B) Some process still holds a write end open (for example the consumer itself). C) The OS buffers too much. D) Signals are blocked.
**Answer: B.**

### Likely follow-ups

- "What does `exec` keep from the old process?" It keeps the process id and the open file descriptors, except those marked close-on-exec (`FD_CLOEXEC`; in Python, `O_CLOEXEC` or a non-inheritable descriptor). That is from the Linux `execve(2)` man page, not from OSTEP. The code, heap and stack are replaced: the book says exec overwrites the code segment and static data and re-initializes the heap and stack.
- "What is copy-on-write?" Spoken answer: "`fork` does not copy the memory at once. The OS maps the same pages into both processes and marks them read-only. If both only read, nothing is copied. When one writes, the hardware traps, the OS copies that one page, and the writer gets a private copy." OSTEP Ch 23, section 23.1 ([vm-complete.pdf](https://pages.cs.wisc.edu/~remzi/OSTEP/vm-complete.pdf), opened for this review fix) says COW is especially important in UNIX because of `fork` and `exec`: the child usually calls `exec` right away, so a full copy would be wasted. Lesson [14-complete-vm-systems](14-complete-vm-systems.md) teaches it in full.
- "Pipe, socket or shared memory?" (pipe: one-way parent and child; socket: two-way, can cross machines; shared memory: fastest, but you lock it yourself. See section 7.)
- "Process or thread for CPU work in Python?" Threads share the GIL, so CPU-bound Python code does not run in parallel. Processes do. They cost more to start (demo 8) and need IPC to share results. [GUESS: stated from general knowledge, not opened here.]
- "How do you stop a runaway child?" (`subprocess.run(timeout=...)`, or `kill` then `wait`.)
- "Can the parent be sure the child finished?" (only after `wait` returns).

## 10. Say it like this

> A program is a file. A process is that program running, with its own memory, registers and open files. The OS keeps a process control block for each one. A process is running, ready, or blocked. When it blocks on I/O, the OS runs another process, so the CPU is not idle. On UNIX, fork makes a copy. The child gets zero and the parent gets the child's pid. The parent calls wait to collect the exit code. If it does not, the child stays a zombie. Exec replaces the program inside the same process. A shell uses fork, then redirects file descriptors, then exec. That is how `prog > file` and pipes work.
