# 01. I/O devices

**OSTEP chapters:** 35 (A Dialogue on Persistence) and 36 (I/O Devices). Source: [dialogue-persistence.pdf](https://pages.cs.wisc.edu/~remzi/OSTEP/dialogue-persistence.pdf), [file-devices.pdf](https://pages.cs.wisc.edu/~remzi/OSTEP/file-devices.pdf). Simulator: `file-devices/process-run.py` in [ostep-homework](https://github.com/remzi-arpacidusseau/ostep-homework) (I listed the folder only; I did not open or run it). Next lesson: [02-hard-disks-and-raid](02-hard-disks-and-raid.md). Index: [00-index](00-index.md).

## 1. The idea in plain words

Memory forgets when power goes off. Persistence means data stays. To keep data, a computer needs I/O devices (disk, SSD, network card).

Chapter 35 is a short talk between a professor and a student. Its point: keeping data for a long time is harder than keeping it in memory. You must think about crashes.

Chapter 36 asks: how does the OS talk to a device without wasting the CPU? Three tricks:

| Problem | Trick |
|---|---|
| CPU keeps asking "are you done?" (polling) | **Interrupt**: device taps the CPU when done |
| CPU copies every byte itself (programmed I/O, PIO) | **DMA**: a helper engine copies memory <-> device |
| Every device is different | **Device driver**: OS code that hides the details behind one interface |

## 2. Real-life analogy

You order food at a counter.

- Polling: you stand at the counter and ask every second "is it ready?". You do nothing else.
- Interrupt: you take a buzzer, sit down, and read. The buzzer rings when the food is ready.
- DMA: a waiter carries the tray to your table. You do not carry each plate yourself.
- Driver: every restaurant has a different menu, but the waiter speaks to you in one language.

## 3. Diagram

```
 Canonical device (OSTEP 36.3)
 +--------------------------------------------+
 |  Interface:  STATUS | COMMAND | DATA regs   |   <- what the OS sees
 +--------------------------------------------+
 |  Internals:  tiny CPU, memory, chips        |   <- hidden
 +--------------------------------------------+

 Protocol:
   1. OS polls STATUS until not BUSY
   2. OS writes data to DATA        (PIO: CPU does the copy)
   3. OS writes COMMAND             (starts the work)
   4. OS polls STATUS until done

 Time line, one process, one disk request
   Polling :  CPU |#### spin spin spin spin ####|
   Interrupt: CPU |# ask #| other process runs |# ISR #|
   DMA      : CPU |# setup #| other work ... | ISR |   device moves data alone
```

## 4. The OSTEP idea in a few lines of C

The chapter shows the driver loop in this shape (my short paraphrase, not OSTEP's exact code):

```c
// wait until the device is not busy
while (read_reg(STATUS) == BUSY) ;
// PIO: the CPU copies data into the DATA register
write_reg(DATA, buf);
// tell the device what to do
write_reg(COMMAND, START);
// wait until the device finishes
while (read_reg(STATUS) == BUSY) ;
```

The OS reaches the registers in two ways (chapter 36): special I/O instructions (`in`/`out` on x86) or memory-mapped I/O (the registers look like memory addresses).

## 5. Worked numbers

The chapter says a slow device is best used with interrupts, and a fast device may be best with polling, because an interrupt costs a context switch. It also shows **coalescing**: wait a little so many completions share one interrupt.

My own example (made-up numbers, for practice):

- A disk read takes 6 ms. The CPU does 1 billion simple steps per second.
- Polling: the CPU wastes 6 ms = 6,000,000 steps.
- Interrupt: the CPU wastes about 20 microseconds for the switch both ways [GUESS: my assumed number, not from OSTEP]. It gets back about 5.98 ms.
- PIO of a 4 KB block, if the CPU copies 4 bytes per step: 1024 steps. DMA: a few setup steps.

Rule of thumb: slow device -> interrupt. Very fast device or flood of interrupts -> poll. A mix is a **hybrid**: poll a short time, then sleep until the interrupt (the chapter calls this a two-phased approach).

A flood of interrupts can cause **livelock**: the CPU only handles interrupts and never runs user code. A network card is the classic example in the chapter.

## 6. Runnable demo

**Brute force:** the caller spins on a status flag. It works, but it burns the CPU.
**Thought process:** the caller should sleep and the device should wake it. In Python this is `threading.Condition`: the "device" thread is the hardware, `notify` is the interrupt, `wait_for` is sleeping.
**Better approach:** wait in a `while`/`wait_for` loop (never a bare `if`), because wake-ups can be spurious and the state must be re-checked.

The GIL does not make a multi-step update atomic, so the lock guards `done` and `result` together. Ask the interviewer which classes are allowed. This demo uses only `threading.Thread`, `threading.Lock`, `threading.Condition` and `time.monotonic`.

Complexity: polling is O(spins) CPU time. Interrupt style is O(1) CPU time, O(1) space.

```python
import threading
import time


class FakeDevice:
    """A device that finishes a request after `latency` seconds."""

    def __init__(self):
        # lock guards: done, result (both are updated together)
        self.lock = threading.Lock()
        self.cond = threading.Condition(self.lock)
        self.done = False
        self.result = None

    def start(self, latency, value):
        # the "hardware" runs in its own thread
        def work():
            end = time.monotonic() + latency
            # the device does its job by sleeping in small steps
            while time.monotonic() < end:
                time.sleep(0.001)
            with self.cond:
                self.result = value
                self.done = True
                # this notify plays the role of the interrupt
                self.cond.notify_all()
        t = threading.Thread(target=work)
        t.start()
        return t

    def is_done(self):
        # this is the STATUS register read
        with self.lock:
            return self.done


def poll_read(latency):
    dev = FakeDevice()
    t = dev.start(latency, "block-A")
    spins = 0
    # brute force: spin until the status says done
    while not dev.is_done():
        spins += 1
    t.join()
    return dev.result, spins


def interrupt_read(latency):
    dev = FakeDevice()
    t = dev.start(latency, "block-A")
    waits = 0
    with dev.cond:
        # sleep until the "interrupt"; wait_for re-checks the predicate
        dev.cond.wait_for(lambda: dev.done)
        waits += 1
    t.join()
    return dev.result, waits


# model: CPU time wasted for one request, in microseconds
def cpu_wasted_us(mode, io_us, switch_us=20):
    if mode == "poll":
        return io_us
    if mode == "interrupt":
        return switch_us
    raise ValueError(mode)


if __name__ == "__main__":
    r1, spins = poll_read(0.02)
    r2, waits = interrupt_read(0.02)
    print("poll result", r1, "spins", spins)
    print("interrupt result", r2, "wake-ups", waits)
    # both give the same answer
    assert r1 == r2 == "block-A"
    # polling spun at least once; the count is printed, not asserted (it depends on the machine)
    assert spins >= 1
    # the interrupt-style wait only returned after the device finished
    assert waits == 1
    # model numbers: 6 ms disk read
    assert cpu_wasted_us("poll", 6000) == 6000
    assert cpu_wasted_us("interrupt", 6000) == 20
    # PIO steps for a 4 KB block at 4 bytes per step
    assert 4096 // 4 == 1024
    print("all asserts passed")
```

**Test run**

```text
poll result block-A spins 157477
interrupt result block-A wake-ups 1
all asserts passed
```

(The `spins` number changes from run to run. It is printed, not asserted, except that it is at least 1.)

## 7. Common mistakes

- Saying "interrupts are always better". For a very fast device, the switch cost is bigger than the wait.
- Using `if not done: cond.wait()`. Use `while` or `wait_for`.
- Forgetting that DMA still needs an interrupt at the end to say "copy finished".
- Mixing up PIO (CPU copies) and DMA (engine copies).
- Mixing up memory-mapped I/O (device registers as addresses) with the `mmap` call for files (lesson [09](09-python-file-io-pread-pwrite-mmap.md)). They are different things.

## 8. How it shows up in the interview

Rubrik's system-coding round is OS-flavoured (see the research pack tiers in [00-index](../00-index.md)). Expect a short OS question, then a coding task. Linked questions: [M01-os-and-threading-mcqs](../../example-questions/M01-os-and-threading-mcqs.md). The thread idea (wait on a condition, wake on a signal) is the core of [A08-submit-work-block-until-complete](../../example-questions/A08-submit-work-block-until-complete.md).

**MCQs**

1. A process waits for a slow disk. Which approach lets the CPU run other work?
   a) polling b) interrupt c) busy loop d) PIO only. **Answer: b.** The process sleeps; the interrupt wakes it.
2. What does DMA remove from the CPU?
   a) the interrupt b) the data copy between memory and device c) the driver d) the status register. **Answer: b.**
3. When can polling beat interrupts?
   a) slow device b) very fast device or interrupt flood c) never d) only with DMA. **Answer: b.**
4. What is livelock from interrupts?
   a) deadlock on a lock b) the CPU only serves interrupts, no user work runs c) disk failure d) a lost write. **Answer: b.**
5. Why does a `Condition` wait use `while`/`wait_for`?
   a) speed b) wake-ups can be spurious or the state can change before you run c) style d) GIL. **Answer: b.**

**Likely follow-ups, with spoken answers**

- **What is interrupt coalescing?** "The device waits a little before it raises the interrupt. Other requests may finish in that time, so one interrupt covers many. The CPU does less switching. The cost is a small extra delay for the first request."
- **What is a device driver, and why is it so much of the OS?** "A driver is OS code that talks to one kind of device and hides it behind a common interface. There are very many devices, and each one is different. OSTEP (ch. 36.7) says studies of Linux find over 70% of the OS code is in drivers, and drivers cause many kernel crashes."
- **Memory-mapped I/O versus port I/O?** "With port I/O the OS uses special instructions, like `in` and `out` on x86. With memory-mapped I/O the device registers look like memory addresses, and the OS uses normal loads and stores. Both reach the same registers."
- **Why a hybrid?** "Polling wastes the CPU if the wait is long. An interrupt costs a context switch if the wait is short. So I poll for a short time first, and if the device is not done I sleep and wait for the interrupt."
- **What is livelock here?** "A flood of interrupts, for example from a network card, keeps the CPU busy in the handler. User code never runs. Switching to polling gives the OS control again."

## 9. Say it like this

> "A device has a small interface: status, command and data registers. The OS can poll the status, but that burns the CPU. So for slow devices it sleeps and the device sends an interrupt. For big copies we use DMA, so the CPU does not move each byte. A driver hides the device details. For a very fast device, polling can be cheaper, because an interrupt costs a context switch. In code, this is a condition variable: wait in a while loop, and the device thread notifies."
