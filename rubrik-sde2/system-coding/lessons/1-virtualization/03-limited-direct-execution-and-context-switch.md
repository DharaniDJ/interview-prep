# 03 Limited direct execution and the context switch

**OSTEP chapter covered:** Ch 6 (Mechanism: Limited Direct Execution).
Source opened: [cpu-mechanisms.pdf](https://pages.cs.wisc.edu/~remzi/OSTEP/cpu-mechanisms.pdf). Related ending: [cpu-dialogue.pdf](https://pages.cs.wisc.edu/~remzi/OSTEP/cpu-dialogue.pdf) (Ch 11, used in [06-multi-cpu-scheduling](06-multi-cpu-scheduling.md)). Homework idea in the chapter: measure system call and context switch cost (see the "Measurement Homeworks" aside).

Previous: [02-processes-and-process-api](02-processes-and-process-api.md). Next: [04-cpu-scheduling-basics](04-cpu-scheduling-basics.md).

---

## 1. The idea in plain words

We want two things at once:

1. **Speed.** A program should run straight on the CPU, with no slow middleman. This is **direct execution**.
2. **Control.** The OS must stop a program that does something bad, and must get the CPU back from a program that never gives it up.

**Limited** direct execution gives both. The program runs directly, but with limits set by the hardware and the OS.

Two problems and their answers:

| Problem | Answer |
|---|---|
| A program must not do privileged things (raw disk access, change the clock...) | **User mode** and **kernel mode**. Privileged instructions fail in user mode. To ask the OS for help, the program makes a **system call**, which runs a `trap` instruction. |
| The OS must get the CPU back | **Timer interrupt.** A hardware timer fires every few milliseconds. The CPU stops the program and jumps to an OS handler. |

Key words:

- **Trap**: jump into the kernel, and raise privilege to kernel mode.
- **Return-from-trap**: go back to the program and drop to user mode.
- **Trap table**: a table of handler addresses the OS sets up **at boot**. A user program cannot choose where to jump; it gives a system-call **number**. That is the "protected control transfer" tip in the chapter.
- **Context switch**: the OS saves the registers of the process that stops and restores the registers of the next one.

## 2. Real-life analogy

A bank vault (the hardware) with a front desk (the OS). Customers (processes) can walk around the lobby (user mode) freely and fast. To open a safe-deposit box (privileged action) they ask the clerk (system call), and only the clerk goes into the vault (kernel mode) through a door the bank built in advance (the trap table). A wall clock with a bell (timer interrupt) rings every few minutes, and the clerk takes the customer's place at the counter back, so nobody holds it for ever.

The chapter has its own picture: the OS "baby proofs" the CPU. At boot it sets up the trap handlers and starts the timer, and then only runs processes in restricted mode.

## 3. Diagram

```mermaid
sequenceDiagram
    participant OS as OS (kernel mode)
    participant HW as Hardware
    participant A as Process A (user mode)
    participant B as Process B (user mode)
    OS->>HW: at boot: set trap table, start timer
    OS->>HW: return-from-trap into A
    HW->>A: run A directly
    A-->>HW: timer interrupt fires
    HW->>OS: save A regs to A kernel stack, go to kernel mode, jump to handler
    OS->>OS: switch(): save A kernel regs in A's proc struct, load B's
    OS->>HW: return-from-trap into B
    HW->>B: run B directly
```

## 4. The OSTEP idea, in a few lines

There are **two** kinds of register save in a timer-driven switch (the chapter spells this out):

1. The **hardware** saves A's user registers onto A's **kernel stack** when the interrupt fires.
2. The **OS** (in the `switch` routine) saves A's **kernel** registers into A's process structure, and loads B's. Now it looks as if B had just trapped into the kernel, so `return-from-trap` resumes B.

Cooperative alternative: the OS waits for a system call (for example an explicit `yield`). If a program loops forever, the book says the only fix in that style is to reboot.

The chapter also asks: what if another interrupt arrives while the OS is handling one? One answer it gives is to disable interrupts during interrupt processing, but only for a short time, because disabling them too long can lose interrupts. Locks inside the kernel are the other tool, covered in the concurrency part ([../2-concurrency/03-locks](../2-concurrency/03-locks.md)).

## 5. Worked numbers

**A. How much does switching cost?** OSTEP Ch 6 (aside "How long do context switches take"): in 1996, a system call took about 4 microseconds and a context switch about 6 microseconds on a 200 MHz CPU running Linux 1.3.37. Modern systems are "sub-microsecond" on 2-3 GHz CPUs. The book adds that not all OS work tracks CPU speed, because much of it is memory-bound.

**B. Switch cost vs time slice.** Say a switch wastes 1 unit of time. A time slice of q units has waste of 1 / (q + 1):

| Slice q | Waste |
|---|---|
| 1 | 50.0% |
| 10 | 9.1% |
| 100 | 1.0% |

That is the **amortization** idea from Ch 7 ([04-cpu-scheduling-basics](04-cpu-scheduling-basics.md)): longer slices hide the switch cost, but hurt response time.

**C. My measurement on this Mac.** Two processes bounce one byte through two pipes. One round trip needs 2 context switches and 4 pipe system calls. Measured: 12.7 microseconds per round trip in the run pasted below (an earlier run gave 8.0; 5000 rounds, Python 3.12.9). The spread between runs shows why I only claim an order of magnitude. That is an **upper bound** on the switch cost, because it includes the pipe calls and Python's own overhead. I do not claim a per-switch number.

**D. The toy machine run** below: process A has 7 instructions, the timer fires every 3 instructions. A runs 3 + 3 + 1 instructions, so the timer interrupts A twice. Total switches = 6 (A, B, C, D, A, A).

## 6. Runnable demos

### Demo 1: a toy machine with user/kernel mode, a trap table, a timer and context switches

Brute force: just run each program to the end, one after the other. Then a bad program (an endless loop or a privileged instruction) breaks everything. Thought process: add (1) a mode flag so privileged instructions are refused, (2) a trap table so user code can only enter the kernel through listed handlers, (3) a timer that forces a switch every `TIMER_TICKS` instructions, (4) a saved register set per process. Better approach: the `Kernel.run` loop below. Complexity: O(total instructions) time, O(processes) space.

```python
"""A toy machine that shows Limited Direct Execution (OSTEP ch 6):
user mode / kernel mode, a trap table, a timer interrupt, and a context switch.
Programs are lists of instructions. The 'CPU' runs one instruction at a time."""

TIMER_TICKS = 3  # the timer interrupt fires after this many instructions


class Process:
    def __init__(self, name, program):
        self.name = name
        self.program = program
        # saved context (what the context switch stores and restores)
        self.regs = {"pc": 0, "acc": 0}
        self.state = "READY"
        self.syscalls = 0


class Kernel:
    def __init__(self, processes):
        self.procs = list(processes)
        # trap table: filled at "boot"; user code can only jump to these handlers
        self.trap_table = {"getpid": self.sys_getpid, "double": self.sys_double}
        self.mode = "kernel"
        self.log = []          # (event, process name)
        self.switches = 0
        self.cpu = None        # the hardware registers live here while a process runs

    # --- system call handlers: they run in kernel mode ---
    def sys_getpid(self, p):
        p.regs["acc"] = self.procs.index(p) + 1

    def sys_double(self, p):
        p.regs["acc"] *= 2

    # --- context switch: save old regs, load new regs ---
    def context_switch(self, old, new):
        if old is not None:
            # save hardware regs into the old process's control block
            old.regs = dict(self.cpu)
        self.cpu = dict(new.regs)           # restore the next process's regs
        self.switches += 1

    def run(self):
        ready = list(self.procs)
        old = None
        while ready:
            current = ready.pop(0)
            # context switch: save the old process's regs (if any), load the new one's
            self.context_switch(old, current)
            current.state = "RUNNING"
            # return-from-trap: the hardware drops to user mode
            self.mode = "user"
            ticks = 0
            while True:
                if self.cpu["pc"] >= len(current.program):
                    current.state = "DONE"
                    self.log.append(("exit", current.name))
                    break
                op = current.program[self.cpu["pc"]]
                self.cpu["pc"] += 1
                ticks += 1
                if op[0] == "add":
                    self.cpu["acc"] += op[1]
                elif op[0] == "syscall":
                    # trap: raise privilege, save regs, jump to the handler from the trap table
                    self.mode = "kernel"
                    current.regs = dict(self.cpu)
                    self.trap_table[op[1]](current)
                    self.cpu = dict(current.regs)
                    current.syscalls += 1
                    self.mode = "user"
                elif op[0] == "priv":
                    # a privileged instruction in user mode: the kernel kills the process
                    current.state = "KILLED"
                    self.log.append(("killed", current.name))
                    break
                if ticks >= TIMER_TICKS and self.cpu["pc"] < len(current.program):
                    # timer interrupt: the OS takes the CPU back and re-queues the process
                    self.log.append(("timer", current.name))
                    current.state = "READY"
                    ready.append(current)
                    break
            # the next switch saves these regs into the process that just stopped
            old = current
        # the last process to stop also gets its registers saved
        old.regs = dict(self.cpu)
        return self.log


if __name__ == "__main__":
    a = Process("A", [("add", 1)] * 7)                       # 7 adds, needs 3 time slices
    b = Process("B", [("add", 5), ("syscall", "double"), ("add", 1)])
    c = Process("C", [("add", 1), ("priv",), ("add", 99)])   # misbehaves
    d = Process("D", [("syscall", "getpid")])
    k = Kernel([a, b, c, d])
    log = k.run()
    for e in log:
        print(e)
    # each process kept its own registers across switches
    assert a.regs["acc"] == 7
    assert b.regs["acc"] == 11            # (5 * 2) + 1
    assert d.regs["acc"] == 4             # getpid handler wrote the pid (index 3 + 1)
    # the bad process was stopped, the others were not hurt
    assert c.state == "KILLED" and c.regs["acc"] == 1
    assert ("killed", "C") in log
    # the timer forced A off the CPU at least twice (7 instructions, 3 per slice)
    assert log.count(("timer", "A")) == 2
    # every process ended in a final state and the machine is back in kernel-controlled flow
    assert {p.state for p in (a, b, c, d)} == {"DONE", "KILLED"}
    assert k.switches >= 6
    print("switches:", k.switches)
    print("OK")
```

Test run:

```text
('timer', 'A')
('exit', 'B')
('killed', 'C')
('exit', 'D')
('timer', 'A')
('exit', 'A')
switches: 6
OK
```

### Demo 2: measure a context switch round trip

Same idea as the `lmbench` tool the chapter names. The demo asserts only that the number is a real measurement, not a value, because the value changes between machines.

```python
"""Measure a round trip between two processes over two pipes (lmbench-style idea).
Each round trip forces the OS to switch away and back. The number includes the pipe calls,
so it is an UPPER BOUND on the switch cost, not the cost itself."""
import os
import time

ROUNDS = 5000


def ping_pong(rounds):
    p2c_r, p2c_w = os.pipe()
    c2p_r, c2p_w = os.pipe()
    pid = os.fork()
    if pid == 0:
        # child: echo each byte back until the parent closes its pipe
        os.close(p2c_w)
        os.close(c2p_r)
        while True:
            b = os.read(p2c_r, 1)
            if not b:
                break
            os.write(c2p_w, b)
        os._exit(0)
    os.close(p2c_r)
    os.close(c2p_w)
    t0 = time.perf_counter()
    for _ in range(rounds):
        os.write(p2c_w, b"x")
        assert os.read(c2p_r, 1) == b"x"
    elapsed = time.perf_counter() - t0
    # closing my write end makes the child see end-of-file and exit
    os.close(p2c_w)
    os.close(c2p_r)
    os.waitpid(pid, 0)
    return elapsed / rounds


if __name__ == "__main__":
    per_round = ping_pong(ROUNDS)
    print(f"one round trip ~ {per_round * 1e6:.1f} microseconds (2 switches + 4 pipe calls)")
    # only check it is a real, finite measurement; the value depends on the machine
    assert 0 < per_round < 1.0
    print("OK")
```

Test run:

```text
one round trip ~ 6.7 microseconds (2 switches + 4 pipe calls)
OK
```

## 7. Common mistakes

- Saying "the timer interrupt is a system call." A system call is made by the program on purpose. An interrupt comes from hardware.
- Mixing up the two register saves. Hardware saves **user** registers to the kernel stack. The OS `switch` saves **kernel** registers into the process structure.
- Saying a context switch is free. It costs time directly (save and restore) and indirectly (the CPU caches get cold for the next process).
- Asserting exact timing in tests. Use only "greater than 0" or "at least" checks.
- Believing a user program can set its own trap table. Only kernel mode can. That is why it is safe.
- Forgetting that blocking I/O also causes a switch, not only the timer.

## 8. How it shows up in the interview

Typical questions: "What happens when you make a system call?", "What is a context switch and what is saved?", "Why does the OS need a timer?", "Why are threads cheaper to switch than processes?" (for the last one: [../2-concurrency/01-processes-vs-threads](../2-concurrency/01-processes-vs-threads.md)).

Question files: [M01-os-and-threading-mcqs](../../example-questions/M01-os-and-threading-mcqs.md).

### Practice MCQs

**Q1.** Why does a system call use a trap table instead of letting the program jump to any kernel address?
A) Speed. B) So user code can only enter the kernel at addresses the OS chose at boot. C) To save memory. D) Because the CPU has few registers.
**Answer: B.**

**Q2.** With a cooperative scheduler and **no timer interrupt**, a process enters an infinite loop with no system calls. What can the OS do?
A) Nothing from inside the system; the book says reboot. B) Preempt it with the timer. C) Kill it on the next system call. D) Lower its priority.
**Answer: A.** Option B is the modern answer, but it needs a timer interrupt, and this question says there is none. That is exactly why modern systems add one.

**Q3.** What does the hardware do when the timer interrupt fires?
A) Saves the user registers to the process's kernel stack, switches to kernel mode, jumps to the handler. B) Kills the process. C) Writes the registers to disk. D) Nothing; software does it all.
**Answer: A.**

**Q4.** Process A and B each run in a tight CPU loop on one CPU. Which statement is true?
A) B cannot run until A exits. B) The timer lets the OS switch between them. C) They run at the same time on one core. D) The OS must be told by each process when to switch.
**Answer: B.**

**Q5.** A context switch costs 2 ms. You want the waste to be at most 5 percent. What is the smallest time slice? (waste = s / (q + s))
A) 20 ms. B) 38 ms. C) 10 ms. D) 2 ms.
**Answer: B.** 2 / (q + 2) <= 0.05 gives q + 2 >= 40, so q >= 38 ms.

### Likely follow-ups

- "What is saved in a context switch?" (registers including PC and stack pointer; the memory map / page table pointer is changed too, covered in lesson [11-paging-and-tlbs](11-paging-and-tlbs.md).)
- "Why is switching between processes costlier than between threads?" (different address space; the TLB and caches are affected. Details in [16-cpu-caches-locality-false-sharing](16-cpu-caches-locality-false-sharing.md).)
- "How does Python `time.sleep` relate to this?" ([07-time-keeping-and-clocks](07-time-keeping-and-clocks.md).)

## 9. Say it like this

> The OS wants programs to run fast, so it lets them run directly on the CPU. But it also needs control. So the hardware gives two modes, user and kernel. A program that needs the OS makes a system call. This runs a trap, which jumps through a trap table that the OS filled at boot. When the OS is done, it does a return-from-trap. To get the CPU back from a program that never gives it up, the OS starts a timer at boot. When it fires, the hardware saves the user registers on the kernel stack and jumps into the OS. The OS can then switch. The switch saves one process's kernel registers and loads another's. That is a context switch. It is cheap, but not free, so the time slice must be much longer than the switch time.
