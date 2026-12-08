# M01 - OS and threading MCQs (49 numbered questions; Q27 has two parts)

The pack (section 7, F4) lists an experienced-level online assessment of "ten MCQs on multithreading and OS plus one DSA problem", and section 8 says "revise OS/threading MCQs". This set is wider than ten so you can cover the topics: processes, memory, scheduling, locks, race conditions, deadlock, semaphores, condition variables, file I/O, time-keeping, and heap, stack and CPU caches. The Rubrik interview document lists time-keeping and memory management (heap, stack, caching) as topics. The questions are my own (invented); the topics follow the pack.

How to use it: cover the answer, choose A-D, then read the one-line reason. If you miss a question, open the lesson linked in the topic heading. **If you only have time for ten** (the pack's OA variant has ten): Q2, Q9, Q10, Q13, Q18, Q19, Q24, Q25, Q31, Q36. [GUESS: this is my pick of the most likely topics; no source says which ten are asked.]

Related: [E01-debug-barber-shop](E01-debug-barber-shop.md), [E02-debug-buggy-concurrent-code](E02-debug-buggy-concurrent-code.md), [E03-debug-deadlock-two-locks](E03-debug-deadlock-two-locks.md), [00-index](00-index.md).

Sources and honesty: the statements on convoy effect, SJF/STCF, round robin, Mesa semantics, spurious wakeups, negative semaphore values, priority inversion and the 97% bug figure come from OSTEP chapters I opened (cpu-sched, threads-locks, threads-cv, threads-sema, threads-bugs). Numbers (page faults, access time, turnaround) are checked by the script at the end. The facts on fork, exec, copy-on-write, TLBs, `O_APPEND`, `fsync` and `rename` are standard OS facts that I did **not** re-check in the OSTEP vm and file chapters. Python facts are checked by the scripts at the end. Q41-Q49 follow lessons 07, 15 and 16 (my own lessons, which cite the Python docs, RFC 5905 and the Linux man page); I did not re-open those sources here. The 125 ms step number in Q43 comes from the RFC as quoted in lesson 07.

## Processes and threads

Lessons: [01-what-an-os-does](../lessons/1-virtualization/01-what-an-os-does.md), [02-processes-and-process-api](../lessons/1-virtualization/02-processes-and-process-api.md), [03-limited-direct-execution-and-context-switch](../lessons/1-virtualization/03-limited-direct-execution-and-context-switch.md), [01-processes-vs-threads](../lessons/2-concurrency/01-processes-vs-threads.md)

**1. In `pid = fork()`, what does the call return?**
   - A. Parent gets 0, child gets the child PID
   - B. Parent gets the child PID, child gets 0
   - C. Both get 0
   - D. Both get the child PID

   **Answer: B.** The child needs a way to know it is the child (0). The parent needs the child's PID to `wait` for it.

**2. A program runs `fork(); fork(); print('hi')`. How many times is `hi` printed?**
   - A. 2
   - B. 3
   - C. 4
   - D. 8

   **Answer: C.** The first fork makes 2 processes. Each runs the second fork, so 4 processes print.

**3. What does `exec` do?**
   - A. Creates a new process with a new PID
   - B. Replaces the program in the current process, same PID
   - C. Copies the address space
   - D. Ends the process

   **Answer: B.** `exec` loads a new program into the calling process. `fork` makes the new process.

**4. A child exits, but the parent never calls `wait`. What is the child now?**
   - A. Orphan
   - B. Zombie
   - C. Daemon
   - D. Blocked

   **Answer: B.** The exit status is kept in the process table until the parent reads it. That entry is a zombie.

**5. Which is **not** shared by two threads of the same process?**
   - A. Heap
   - B. Global variables
   - C. Open file descriptors
   - D. Stack

   **Answer: D.** Each thread has its own stack and its own registers. Heap, globals and file descriptors are shared.

**6. Why is a thread switch usually cheaper than a process switch?**
   - A. Threads have no stack
   - B. Threads share the address space, so no page-table switch
   - C. Threads never use the CPU cache
   - D. Threads skip the scheduler

   **Answer: B.** Same address space means the OS keeps the page table, and the TLB entries stay useful.


## Memory and paging

Lessons: [08-address-spaces-and-memory-api](../lessons/1-virtualization/08-address-spaces-and-memory-api.md), [11-paging-and-tlbs](../lessons/1-virtualization/11-paging-and-tlbs.md), [13-swapping-mechanisms-and-policies](../lessons/1-virtualization/13-swapping-mechanisms-and-policies.md), [15-python-memory-heap-stack-gc](../lessons/1-virtualization/15-python-memory-heap-stack-gc.md)

**7. 32-bit virtual addresses, 4 KB pages. How many bits are the offset and how many are the page number?**
   - A. 10 and 22
   - B. 12 and 20
   - C. 16 and 16
   - D. 20 and 12

   **Answer: B.** 4 KB = 2^12, so 12 offset bits. The other 32 - 12 = 20 bits are the page number.

**8. Same system, single-level page table, 4 bytes per entry. Size of one process's table?**
   - A. 4 KB
   - B. 64 KB
   - C. 4 MB
   - D. 4 GB

   **Answer: C.** 2^20 entries x 4 bytes = 4 MB. This is why multi-level tables exist.

**9. TLB hit 90%. TLB lookup 1 ns, memory access 100 ns, one-level page table. Effective access time?**
   - A. 101 ns
   - B. 111 ns
   - C. 121 ns
   - D. 201 ns

   **Answer: B.** 0.9 x (1 + 100) + 0.1 x (1 + 100 + 100) = 90.9 + 20.1 = 111 ns.

**10. FIFO replacement, reference string 1 2 3 4 1 2 5 1 2 3 4 5. Faults with 3 frames, then 4 frames?**
   - A. 9 then 8
   - B. 9 then 10
   - C. 10 then 8
   - D. 10 then 9

   **Answer: B.** This is Belady's anomaly: more frames gave more faults with FIFO (checked by the script below).

**11. LRU, 3 frames, reference string 7 0 1 2 0 3 0 4 2 3 0 3 2. How many page faults?**
   - A. 7
   - B. 8
   - C. 9
   - D. 10

   **Answer: C.** Run the string by hand or with the script below: 9 faults.

**12. Why can `fork` be cheap even for a big process?**
   - A. It shares all pages and copies a page only when someone writes (copy-on-write)
   - B. It copies nothing, ever
   - C. It uses a thread
   - D. It swaps the parent out

   **Answer: A.** Pages are marked read-only and shared. A write causes a fault, and then the OS makes a private copy.


## CPU scheduling

Lessons: [04-cpu-scheduling-basics](../lessons/1-virtualization/04-cpu-scheduling-basics.md), [05-mlfq-lottery-stride](../lessons/1-virtualization/05-mlfq-lottery-stride.md), [06-multi-cpu-scheduling](../lessons/1-virtualization/06-multi-cpu-scheduling.md)

**13. Jobs of length 30, 20, 10 all arrive at time 0 in that order. Average turnaround with FIFO?**
   - A. 20
   - B. 33.3
   - C. 40
   - D. 46.7

   **Answer: D.** Finish at 30, 50, 60. Average = 140 / 3 = 46.7.

**14. Same jobs, but run shortest job first (SJF). Average turnaround?**
   - A. 20
   - B. 33.3
   - C. 40
   - D. 46.7

   **Answer: B.** Finish at 10, 30, 60. Average = 100 / 3 = 33.3. SJF is best when all jobs arrive together.

**15. Same jobs, round robin, quantum 10. Average **response** time?**
   - A. 0
   - B. 10
   - C. 20
   - D. 30

   **Answer: B.** First runs happen at 0, 10, 20. Average = 10.

**16. A long job runs first and short jobs wait behind it. What is this called?**
   - A. Starvation
   - B. Priority inversion
   - C. Convoy effect
   - D. Thrashing

   **Answer: C.** OSTEP names this the convoy effect (it opens the SJF discussion in the scheduling chapter).

**17. A long job is running. A short job arrives. Which policy lets the short job run now?**
   - A. FIFO
   - B. SJF (non-preemptive)
   - C. STCF (preemptive SJF)
   - D. None

   **Answer: C.** STCF can preempt and run the job with the least time left.


## Locks

Lessons: [03-locks](../lessons/2-concurrency/03-locks.md), [04-lock-based-data-structures](../lessons/2-concurrency/04-lock-based-data-structures.md), [09-monitors-and-python-mapping](../lessons/2-concurrency/09-monitors-and-python-mapping.md)

**18. A thread holds a Python `threading.Lock` and calls `acquire()` on it again. What happens?**
   - A. It succeeds
   - B. It raises an error
   - C. It blocks forever
   - D. It releases first

   **Answer: C.** `Lock` is not re-entrant. `RLock` lets the owner acquire again.

**19. Two threads each run `counter += 1` 1000 times, no lock. In CPython, the final value is:**
   - A. Always 2000, the GIL protects it
   - B. Never more than 2000, and can be less
   - C. Always less than 2000
   - D. Random, can exceed 2000

   **Answer: B.** `+=` is three steps: read, add, write. A switch between them loses an update, and no update can be counted twice. The language does not promise the answer is 2000. Warning: in my runs on CPython 3.12.9, plain `box.n += 1` did not lose any update (0 of 5 rounds of 300,000 each), because the interpreter only switches threads at certain points and there is none between those three steps. When I put a call between the read and the write, updates were lost in 5 of 5 rounds (see the script `incr.py` below). So do not rely on `+=` being safe: that is a detail of one CPython version [GUESS: other versions or builds may differ].

**20. What does `with lock:` do if the body raises an exception?**
   - A. Lock stays held
   - B. Lock is released
   - C. Lock is released only for RLock
   - D. Program exits

   **Answer: B.** `with` calls release on the way out, even on an exception. A bare `acquire()` does not.

**21. A low-priority thread holds a lock. A high-priority thread waits for it, and a medium-priority thread keeps the CPU. What is this?**
   - A. Deadlock
   - B. Priority inversion
   - C. Livelock
   - D. Convoy

   **Answer: B.** The high-priority thread is stuck behind the low one. OSTEP's lock chapter has an aside on it (Mars Pathfinder).


## Race conditions

Lessons: [07-concurrency-bugs-and-deadlock](../lessons/2-concurrency/07-concurrency-bugs-and-deadlock.md), [E01-debug-barber-shop](E01-debug-barber-shop.md)

**22. `if key not in d: d[key] = make()` runs in two threads. What is the problem?**
   - A. Syntax error
   - B. Check-then-act race: both may see it missing and both create
   - C. None, dict is atomic so the pair is atomic
   - D. Only a problem with lists

   **Answer: B.** Each dict operation is safe, but the two together are not one atomic step.

**23. In the OSTEP study of concurrency bugs, most non-deadlock bugs are of which two kinds?**
   - A. Atomicity and order violations
   - B. Syntax and type errors
   - C. Memory leaks and overflows
   - D. Priority and timing

   **Answer: A.** OSTEP reports that 97% of the non-deadlock bugs in that study are atomicity or order violations.


## Deadlock

Lessons: [07-concurrency-bugs-and-deadlock](../lessons/2-concurrency/07-concurrency-bugs-and-deadlock.md), [E02-debug-buggy-concurrent-code](E02-debug-buggy-concurrent-code.md)

**24. Which set lists the four conditions for deadlock?**
   - A. Mutual exclusion, hold-and-wait, no preemption, circular wait
   - B. Race, starvation, priority, timeout
   - C. Mutual exclusion, spin, preemption, ordering
   - D. Hold-and-wait, aging, circular wait, yield

   **Answer: A.** All four must hold. Break one and deadlock cannot happen.

**25. Thread 1 takes lock A then B. Thread 2 takes B then A. Simplest fix?**
   - A. Add `sleep`
   - B. Both take A then B (one global lock order)
   - C. Use more threads
   - D. Use `notify`

   **Answer: B.** A fixed order removes circular wait.

**26. Threads keep retrying, changing state, and make no progress, but they are not blocked. What is it?**
   - A. Deadlock
   - B. Livelock
   - C. Starvation
   - D. Convoy

   **Answer: B.** Livelock: active but stuck. Deadlock: blocked and waiting.

**27a. Which technique breaks **hold-and-wait**?**
   - A. Lock ordering
   - B. Take all the locks at once, atomically, under one extra lock (a prevention lock)
   - C. Lower the priority
   - D. Add a timer interrupt

   **Answer: B.** A thread then never holds one lock while it waits for another. OSTEP notes the price: you must know all locks ahead of time, and concurrency drops.

**27b. Two locks are needed. A thread takes L1, then calls a try-acquire (trylock) on L2. If it fails, what should it do to avoid deadlock?**
   - A. Wait forever on L2
   - B. Take L2 without checking
   - C. Release L1 and retry from the start, with a short random delay
   - D. Kill the other thread

   **Answer: C.** This breaks the no-preemption condition: the thread backs out of its own lock. OSTEP warns it can livelock, and a random delay lowers that risk.


## Semaphores

Lessons: [06-semaphores](../lessons/2-concurrency/06-semaphores.md), [10-building-primitives-from-scratch](../lessons/2-concurrency/10-building-primitives-from-scratch.md)

**28. A semaphore is initialized to 1. How can it be used?**
   - A. As a lock (mutex)
   - B. As a barrier of 1
   - C. As a queue
   - D. As a timer

   **Answer: A.** A value of 1 allows one holder at a time.

**29. Parent must wait until the child finishes. The semaphore starts at what value?**
   - A. 0
   - B. 1
   - C. 2
   - D. -1

   **Answer: A.** The parent calls wait and blocks at 0. The child posts when done.

**30. Bounded buffer with semaphores `empty`, `full`, `mutex`. A producer does `wait(mutex)` **before** `wait(empty)`. What can happen?**
   - A. Nothing
   - B. Deadlock when the buffer is full
   - C. Faster code
   - D. Lost items only

   **Answer: B.** It sleeps on `empty` while holding `mutex`, so the consumer cannot enter to free a slot.


## Condition variables

Lessons: [05-condition-variables](../lessons/2-concurrency/05-condition-variables.md), [09-monitors-and-python-mapping](../lessons/2-concurrency/09-monitors-and-python-mapping.md)

**31. Why is `wait()` put inside a `while` loop on the condition?**
   - A. Faster
   - B. The state may have changed before the woken thread runs (and wakeups can be spurious)
   - C. Python requires it
   - D. To avoid the GIL

   **Answer: B.** Mesa semantics: a signal is a hint. Recheck the condition. OSTEP also warns about spurious wakeups.

**32. What does `Condition.wait()` do with the lock?**
   - A. Keeps holding it
   - B. Releases it, sleeps, and re-acquires it before returning
   - C. Ignores it
   - D. Destroys it

   **Answer: B.** The lock is released and the thread is queued as waiting in a way that a notify cannot be missed in between. It then re-acquires the lock before `wait` returns.

**33. `notify()` is called when no thread is waiting. What happens?**
   - A. It is remembered for later
   - B. It is lost
   - C. It raises an error
   - D. It blocks

   **Answer: B.** Condition variables have no memory. That is why you need a flag or predicate that you check.

**34. In Python, what happens if you call `cond.notify()` without holding the condition's lock?**
   - A. Works
   - B. `RuntimeError`
   - C. Silent no-op
   - D. Deadlock

   **Answer: B.** Python raises `RuntimeError: cannot notify on un-acquired lock` (checked below).

**35. Many consumers wait on one condition for different reasons. A producer wants to wake the right one. Safe default?**
   - A. `notify()`
   - B. `notify_all()` and let each recheck its `while`
   - C. `sleep`
   - D. Use `if`

   **Answer: B.** `notify()` can wake the wrong thread and lose the wakeup. `notify_all` is slower but safe.


## File I/O

Lessons: [03-files-and-directories-syscalls](../lessons/3-persistence/03-files-and-directories-syscalls.md), [06-crash-consistency-fsck-journaling](../lessons/3-persistence/06-crash-consistency-fsck-journaling.md), [09-python-file-io-pread-pwrite-mmap](../lessons/3-persistence/09-python-file-io-pread-pwrite-mmap.md), [A11-parallel-file-copy-pread-pwrite](A11-parallel-file-copy-pread-pwrite.md)

**36. `write()` returned success. Is the data surely on disk?**
   - A. Yes
   - B. No, it may sit in the OS page cache until `fsync` or later
   - C. Only for small files
   - D. Only on Linux

   **Answer: B.** The OS buffers writes. `fsync` asks it to push the data (and the file's metadata) to the device.

**37. What is special about `os.pread(fd, n, offset)`?**
   - A. It reads at an offset and does not change the file offset
   - B. It is slower than read
   - C. It needs a lock
   - D. It works only on sockets

   **Answer: A.** Threads can share one fd and read different parts safely (checked below).

**38. Two processes write to a log file opened with `O_APPEND`. What does the OS guarantee?**
   - A. Nothing
   - B. Each write goes to the current end of file as one step
   - C. Writes are sorted by size
   - D. Only one process can open it

   **Answer: B.** With `O_APPEND` the seek-to-end and write are atomic, so writes do not overwrite each other.

**39. After `fork`, parent and child both write to an inherited file descriptor. What about the file offset?**
   - A. Each has its own copy
   - B. They share one offset
   - C. It resets to 0
   - D. It is undefined in Python

   **Answer: B.** They share the same open file description, so the offset is shared too.

**40. To replace a config file so a reader never sees a half-written file, which pattern is safest?**
   - A. Truncate and write in place
   - B. Write a temp file, `fsync`, then `os.rename` over the old one
   - C. Write twice
   - D. Hold a lock in Python

   **Answer: B.** A rename inside one file system is atomic, so readers see the old file or the new one.


## Time-keeping

Lessons: [07-time-keeping-and-clocks](../lessons/1-virtualization/07-time-keeping-and-clocks.md), [04-cpu-scheduling-basics](../lessons/1-virtualization/04-cpu-scheduling-basics.md), [12-thread-pools-and-shutdown](../lessons/2-concurrency/12-thread-pools-and-shutdown.md)

**41. You compute a 30 second deadline. Then someone sets the wall clock back by one hour. Which clock keeps the deadline correct?**
   - A. `time.time()`
   - B. `time.monotonic()`
   - C. Neither, use `sleep` only
   - D. The file modification time

   **Answer: B.** A monotonic clock cannot go backwards and ignores clock updates. Lesson 07's fake-machine demo: a wall-clock deadline waited 3630 s instead of 30 after a step back of one hour.

**42. `time.sleep(0.010)` returns. What can you rely on?**
   - A. Exactly 10 ms passed
   - B. At most 10 ms passed
   - C. At least about 10 ms passed, often a bit more
   - D. It may return early by a few ms

   **Answer: C.** The Python docs say the sleep may last longer than asked. In my run the median was about 12 to 13 ms (script `check2.py` below).

**43. A clock is 50 ms ahead. NTP rules from RFC 5905 say a step happens above 125 ms. What does NTP do here?**
   - A. Steps the clock back at once
   - B. Slews: it runs the clock a little slower until the error is gone
   - C. Reboots the machine
   - D. Does nothing until the error passes 1000 s

   **Answer: B.** Below the step threshold the offset is corrected by adjusting the clock rate. Lesson 07 quotes the numbers from the RFC (I did not re-open the RFC for this task).

**44. You need one million timers, and a firing time off by up to one tick (say 10 ms) is fine. Which structure fits best?**
   - A. A hashed timer wheel
   - B. A sorted list
   - C. A heap, because add is O(1)
   - D. A dict from time to timer, scanned each tick

   **Answer: A.** Adding to a wheel slot is O(1) and each tick touches one slot. A heap costs O(log n) per add and pop, but gives exact deadlines. Lesson 07, worked numbers E.

**45. A worker waits for an item with `cond.wait(5)` inside a `while` loop. Other threads often call `notify_all()` for other reasons. How do you keep the total wait near 5 s?**
   - A. Nothing is needed
   - B. Compute `deadline = time.monotonic() + 5` once, and call `wait(deadline - time.monotonic())` each time round the loop
   - C. Use `wait(5)` and count the loops
   - D. Use `time.time()` for the deadline

   **Answer: B.** `wait(5)` in a loop restarts the full 5 s after every useless wakeup. `check2.py` below: the deadline version took 0.36 s for a 0.35 s limit; the restarting version took 0.81 s.


## Heap, stack and CPU caches

Lessons: [15-python-memory-heap-stack-gc](../lessons/1-virtualization/15-python-memory-heap-stack-gc.md), [16-cpu-caches-locality-false-sharing](../lessons/1-virtualization/16-cpu-caches-locality-false-sharing.md), [08-address-spaces-and-memory-api](../lessons/1-virtualization/08-address-spaces-and-memory-api.md)

**46. In CPython, a function runs `x = [1, 2, 3]`. Where do the list and the name `x` live?**
   - A. Both on the stack
   - B. The list object is on the heap, the frame holds a reference to it
   - C. Both on the heap, nothing on a stack
   - D. The list is in the CPU cache only

   **Answer: B.** Python objects live on the heap. Each call has a frame that holds references to them (lesson 15, section 5 table). When the count of references reaches 0 the object is freed.

**47. A recursive DFS runs on a path graph with 100,000 nodes in default CPython. What happens, and what is the fix?**
   - A. It works, the stack grows without limit
   - B. It is slow but correct
   - C. `RecursionError` at depth about 1000; use a loop with your own stack (a list)
   - D. A segmentation fault always

   **Answer: C.** The default `sys.getrecursionlimit()` is 1000. `check2.py` below shows depth 500 works and depth 5000 raises `RecursionError`.

**48. A table is stored row by row. Walking it column by column is slower than row by row. Why?**
   - A. Neighbours in a row share a cache line; a column walk touches a new line on almost every read (poor spatial locality)
   - B. Python is slow at columns
   - C. Columns need a lock
   - D. The disk is slower

   **Answer: A.** A cache moves whole lines, not single values. In the simulated 32 KB cache with 64-byte lines in `check2.py`: 4096 misses by rows, 65,536 by columns (256 x 256 ints of 4 bytes). The line size is a typical value [GUESS: not true for every CPU; lesson 16 saw 128 bytes on this Mac].

**49. Two threads each update their own counter, but both counters sit in the same cache line, and performance drops. What is this and how do you fix it?**
   - A. True sharing; add a lock
   - B. A deadlock; reorder locks
   - C. A memory leak; call `gc.collect()`
   - D. False sharing; pad or align each counter to its own cache line, or keep per-thread counters and add them at the end

   **Answer: D.** The line bounces between cores although the variables are independent. Lesson 16: you cannot see this with Python threads (the GIL and boxed ints hide it), but it is real in C, Java or Go.


## Answer key (quick)

| Topic | Questions | Answers |
|---|---|---|
| Processes and threads | 1-6 | B C B B D B |
| Memory and paging | 7-12 | B C B B C A |
| CPU scheduling | 13-17 | D B B C C |
| Locks | 18-21 | C B B B |
| Race conditions | 22-23 | B A |
| Deadlock | 24, 25, 26, 27a, 27b | A B B B C |
| Semaphores | 28-30 | A A B |
| Condition variables | 31-35 | B B B B B |
| File I/O | 36-40 | B A B B B |
| Time-keeping | 41-45 | B C B A B |
| Heap, stack and CPU caches | 46-49 | B C A D |

## Check the numbers yourself

Three scripts. They need only the standard library. Run each with `perl -e 'alarm shift; exec @ARGV' 60 python3 <file>.py`.

### Script 1: paging, scheduling and Python facts

```python
"""Check the numbers used in M01 so you do not trust them blindly."""
import os
import sys
import tempfile
import threading


def fifo_faults(refs, frames):
    # keep pages in arrival order, evict the oldest
    held, faults = [], 0
    for page in refs:
        if page not in held:
            faults += 1
            if len(held) == frames:
                held.pop(0)
            held.append(page)
    return faults


def lru_faults(refs, frames):
    # keep pages in recency order, evict the least recently used
    held, faults = [], 0
    for page in refs:
        if page in held:
            held.remove(page)
        else:
            faults += 1
            if len(held) == frames:
                held.pop(0)
        held.append(page)
    return faults


def run_to_completion(bursts):
    # FIFO order, all jobs arrive at time 0; return completion times
    t, done = 0, []
    for b in bursts:
        t += b
        done.append(t)
    return done


def round_robin(bursts, quantum):
    # all jobs arrive at 0; return (completion times, first-run times)
    left = list(bursts)
    done = [0] * len(bursts)
    first = [None] * len(bursts)
    t = 0
    while any(left):
        for i, remaining in enumerate(left):
            if remaining == 0:
                continue
            if first[i] is None:
                first[i] = t
            run = min(quantum, remaining)
            t += run
            left[i] -= run
            if left[i] == 0:
                done[i] = t
    return done, first


if __name__ == "__main__":
    # Q: Belady
    refs = [1, 2, 3, 4, 1, 2, 5, 1, 2, 3, 4, 5]
    print("FIFO 3 frames:", fifo_faults(refs, 3), "FIFO 4 frames:", fifo_faults(refs, 4))
    assert fifo_faults(refs, 3) == 9 and fifo_faults(refs, 4) == 10
    refs2 = [7, 0, 1, 2, 0, 3, 0, 4, 2, 3, 0, 3, 2]
    print("LRU 3 frames on refs2:", lru_faults(refs2, 3))
    assert lru_faults(refs2, 3) == 9
    # Q: effective access time
    eat = 0.9 * (1 + 100) + 0.1 * (1 + 100 + 100)
    print("EAT ns:", eat)
    assert abs(eat - 111.0) < 1e-9
    # Q: page table size, 32-bit address, 4 KB pages, 4-byte entries
    entries = 2 ** (32 - 12)
    print("single-level table bytes:", entries * 4)
    assert entries * 4 == 4 * 1024 * 1024
    # Q: turnaround, bursts 30, 20, 10 (arrival order), all at time 0
    fifo = run_to_completion([30, 20, 10])
    sjf = run_to_completion([10, 20, 30])
    print("FIFO avg turnaround:", sum(fifo) / 3, "SJF:", sum(sjf) / 3)
    assert abs(sum(fifo) / 3 - 140 / 3) < 1e-9 and abs(sum(sjf) / 3 - 100 / 3) < 1e-9
    done, first = round_robin([30, 20, 10], 10)
    print("RR q=10 completion:", done, "avg turnaround:", sum(done) / 3,
          "avg response:", sum(first) / 3)
    assert done == [60, 50, 30] and sum(first) / 3 == 10
    # Q: Python facts used in the MCQs
    assert sys.getrecursionlimit() == 1000
    lock = threading.Lock()
    lock.acquire()
    helper = threading.Thread(target=lock.release)
    helper.start()
    helper.join()
    assert not lock.locked()
    cond = threading.Condition()
    try:
        cond.notify()
        raise AssertionError("notify without the lock must fail")
    except RuntimeError:
        pass
    path = tempfile.mktemp()
    fd = os.open(path, os.O_RDWR | os.O_CREAT)
    os.write(fd, b"hello world")
    assert os.pread(fd, 5, 6) == b"world"
    # pread does not move the file offset
    assert os.lseek(fd, 0, os.SEEK_CUR) == 11
    os.close(fd)
    os.remove(path)
    print("all checks passed")
```

#### Test run

```text
FIFO 3 frames: 9 FIFO 4 frames: 10
LRU 3 frames on refs2: 9
EAT ns: 111.0
single-level table bytes: 4194304
FIFO avg turnaround: 46.666666666666664 SJF: 33.333333333333336
RR q=10 completion: [60, 50, 30] avg turnaround: 46.666666666666664 avg response: 10.0
all checks passed
```

### Script 2: clocks, timeouts, recursion and cache misses (Q42, Q45, Q47, Q48)

```python
"""Check the time-keeping, recursion and cache numbers used in M01 Q41-Q49."""
import threading
import time
from collections import OrderedDict


def wait_until(cond, pred, seconds):
    """Wait for pred() at most `seconds` in total, even if wakeups are useless."""
    # one deadline for the whole wait, on the monotonic clock
    deadline = time.monotonic() + seconds
    with cond:
        while not pred():
            remaining = deadline - time.monotonic()
            if remaining <= 0:
                return False
            cond.wait(remaining)
        return True


def wait_restarting(cond, pred, seconds):
    """The common mistake: every wakeup restarts the full timeout."""
    with cond:
        while not pred():
            cond.wait(seconds)
        return True


def useless_notifier(cond, times, gap):
    # wake the waiter without making its predicate true
    for _ in range(times):
        time.sleep(gap)
        with cond:
            cond.notify_all()


def timed(fn, *args):
    start = time.monotonic()
    result = fn(*args)
    return result, time.monotonic() - start


def depth(n):
    return 0 if n == 0 else 1 + depth(n - 1)


def count_misses(order, rows=256, cols=256, elem=4, line=64, size=32 * 1024, ways=8):
    # set-associative cache with LRU inside each set
    sets = size // line // ways
    cache = [OrderedDict() for _ in range(sets)]
    misses = 0
    for r, c in order(rows, cols):
        addr = (r * cols + c) * elem
        block = addr // line
        s = cache[block % sets]
        if block in s:
            s.move_to_end(block)
        else:
            misses += 1
            if len(s) == ways:
                s.popitem(last=False)
            s[block] = True
    return misses


def by_rows(rows, cols):
    return ((r, c) for r in range(rows) for c in range(cols))


def by_cols(rows, cols):
    return ((r, c) for c in range(cols) for r in range(rows))


if __name__ == "__main__":
    # Q42: sleep is at least the asked time (small tolerance), often more
    gaps = []
    for _ in range(10):
        _, took = timed(time.sleep, 0.010)
        gaps.append(took)
    gaps.sort()
    print("sleep(0.010): min %.2f ms, median %.2f ms" % (gaps[0] * 1000, gaps[5] * 1000))
    assert gaps[0] >= 0.0099
    # Q45: a timeout in wait_for returns False after about the asked time
    cond = threading.Condition()
    with cond:
        ok, took = timed(lambda: cond.wait_for(lambda: False, timeout=0.2))
    print("wait_for timeout: result", ok, "took %.3f s" % took)
    assert ok is False and 0.19 <= took < 0.4
    # Q45: one deadline vs a timeout that restarts on every wakeup
    flag = []
    good_cond = threading.Condition()
    t = threading.Thread(target=useless_notifier, args=(good_cond, 5, 0.1))
    t.start()
    ok, took_good = timed(wait_until, good_cond, lambda: bool(flag), 0.35)
    t.join()
    assert ok is False
    print("deadline version took %.2f s (asked 0.35)" % took_good)
    assert 0.34 <= took_good < 0.5
    bad_cond = threading.Condition()
    done = []

    def finish_late():
        # real answer arrives only after the useless wakeups stop
        time.sleep(0.8)
        with bad_cond:
            done.append(1)
            bad_cond.notify_all()

    t1 = threading.Thread(target=useless_notifier, args=(bad_cond, 5, 0.1))
    t2 = threading.Thread(target=finish_late)
    t1.start()
    t2.start()
    _, took_bad = timed(wait_restarting, bad_cond, lambda: bool(done), 0.35)
    t1.join()
    t2.join()
    print("restarting version took %.2f s (asked 0.35, it ignores the limit)" % took_bad)
    assert took_bad >= 0.75
    # Q47: recursion limit
    assert depth(500) == 500
    try:
        depth(5000)
        raise AssertionError("expected RecursionError")
    except RecursionError:
        pass
    # Q48: row walk vs column walk on a 256 x 256 table of 4-byte ints
    rows_miss = count_misses(by_rows)
    cols_miss = count_misses(by_cols)
    print("misses by rows:", rows_miss, "by columns:", cols_miss, "of", 256 * 256, "reads")
    assert rows_miss == 256 * 256 // 16
    assert cols_miss == 256 * 256
    print("all checks passed")
```

#### Test run

```text
sleep(0.010): min 10.04 ms, median 12.08 ms
wait_for timeout: result False took 0.203 s
deadline version took 0.36 s (asked 0.35)
restarting version took 0.80 s (asked 0.35, it ignores the limit)
misses by rows: 4096 by columns: 65536 of 65536 reads
all checks passed
```

### Script 3: does `counter += 1` lose updates? (Q19)

```python
"""Q19: does `counter += 1` lose updates in CPython 3.12? Measure, do not guess."""
import sys
import threading


class Box:
    n = 0


def plain(box, times):
    # one statement: read, add, write with no call in between
    for _ in range(times):
        box.n += 1


def with_call(box, times):
    # a call between the read and the write gives the interpreter a chance to switch
    for _ in range(times):
        v = box.n
        abs(v)
        box.n = v + 1


def run(fn, times):
    box = Box()
    threads = [threading.Thread(target=fn, args=(box, times)) for _ in range(2)]
    for t in threads:
        t.start()
    for t in threads:
        t.join()
    return box.n


if __name__ == "__main__":
    print(sys.version.split()[0])
    times = 300000
    plain_lost = 0
    call_lost = 0
    for _ in range(5):
        total = run(plain, times)
        # the total can never be more than the number of increments
        assert total <= 2 * times
        plain_lost += total < 2 * times
        total = run(with_call, times)
        assert total <= 2 * times
        call_lost += total < 2 * times
    print("plain += rounds with a lost update:", plain_lost, "of 5")
    print("read, call, write rounds with a lost update:", call_lost, "of 5")
    # the version with a call in the middle must lose updates in at least one round
    assert call_lost >= 1
    print("all checks passed")
```

#### Test run

```text
3.12.9
plain += rounds with a lost update: 0 of 5
read, call, write rounds with a lost update: 3 of 5
all checks passed
```

## Say it like this (when a MCQ is a trap)

"I read the question twice. I look for the word that changes the answer, like 'always', 'never', 'non-preemptive', or 'before'. I cross out the options I know are wrong. If I am unsure about a number, I do the math on paper. For condition variables my default is: check the condition in a `while` loop, hold the lock, and use `notify_all` when in doubt."
