# 08. Address spaces and the memory API

**OSTEP chapters covered:** 12 (A Dialogue on Memory Virtualization), 13 (The Abstraction: Address Spaces), 14 (Interlude: Memory API).
**Python version:** 3.12. **Level:** from zero to interview.
**Back to:** [Virtualization index](./00-index.md) | **Next:** [09 Address translation and segmentation](./09-address-translation-and-segmentation.md)

---

## 1. The idea in plain words

Every address your program prints is a **virtual address**. It is a pretend address. The OS and the hardware turn it into a real (**physical**) address on every load, store and instruction fetch. (OSTEP ch. 12 puts it this way: every address a user program makes is virtual.)

Each process gets its own **address space**. This is the private memory the process thinks it owns. It holds three main parts:

| Part | What lives there | How it grows |
|---|---|---|
| Code (text) | the program instructions | does not grow |
| Heap | memory you ask for at run time (`malloc`) | grows up |
| Stack | local variables, function arguments, return addresses | grows down |

The OS has three goals for virtual memory (ch. 13):

| Goal | Plain meaning |
|---|---|
| Transparency | The program does not see the trick. It acts as if it owns all memory. |
| Efficiency | Do it fast (use hardware like the TLB) and do not waste space. |
| Protection | One process cannot read or write another process, or the OS. This gives **isolation**. |

## 2. Real-life analogy

A big apartment building. Each tenant has a flat number like "Flat 1" to "Flat 10" on their own mail. The post office (OS + hardware) keeps a secret table that says "Tenant A's Flat 1 is really room 407". Two tenants can both say "Flat 1". They never collide, because the table sends them to different real rooms. They also cannot walk into each other's rooms.

| Analogy | Real part |
|---|---|
| Flat number on the mail | virtual address |
| Real room number | physical address |
| Secret table at the post office | page table / base-bounds registers |
| Locked door | protection bits |

## 3. Diagram

```
 Virtual address space of one process (toy, 16 KB)

 0 KB    +--------------------+
         | code               |  program instructions (fixed size)
 1 KB    +--------------------+
         | heap               |  malloc() lives here
         |   (grows toward    |
 3 KB    |    higher addrs)   |
         +--------------------+
         |   unmapped hole    |  touching this = segmentation fault
         |        ...         |
 14 KB   +--------------------+
         | stack              |  locals, return addresses
         |   (grows toward    |
 16 KB   |    lower addrs)    |
         +--------------------+
```

```mermaid
flowchart LR
  P[Program uses virtual address 0x1000] --> H[Hardware MMU]
  H -->|translate with OS tables| M[Physical memory frame]
  H -->|bad address or no permission| F[Fault: OS kills or fixes]
```

## 4. Stack and heap memory (ch. 14)

Two kinds of memory in a C program:

- **Stack memory.** The compiler allocates and frees it for you. It lives as long as the function call.
- **Heap memory.** You ask for it with `malloc()` and you give it back with `free()`. It lives until you free it.

```c
// Stack: freed automatically when the function returns.
int x;
// Heap: you own the pointer, you must free it.
int *p = (int *) malloc(sizeof(int));
// ... use *p ...
free(p);
```

Key facts from the chapter:

- `malloc()` and `free()` are **library calls**, not system calls. They manage space inside your own address space.
- Underneath, the library asks the OS for more with the system calls `brk` / `sbrk` (move the end of the heap) or `mmap` (make an anonymous region). Never call `brk` or `sbrk` yourself.
- `calloc()` gives zeroed memory. `realloc()` makes a bigger block, copies the old data, and returns the new pointer.
- Use `sizeof` for sizes. Do not hard-code them.

### The seven common errors (ch. 14)

| Error | What happens | Python equivalent |
|---|---|---|
| Forgetting to allocate | segmentation fault | `None` access: `AttributeError` |
| Not enough memory (small buffer, long copy) | buffer overflow | lists raise `IndexError`; no overflow |
| Forgetting to initialize | read garbage | does not exist; names must be bound first |
| Forgetting to free | **memory leak** | leaks still happen: a cache that only grows |
| Freeing before done | **dangling pointer** | cannot happen with references |
| Freeing repeatedly | **double free**, undefined | cannot happen |
| Calling `free()` on a wrong pointer | **invalid free**, undefined | cannot happen |

Python hides most of these. Still, the interviewer may ask you to design an allocator (see [A18](../../example-questions/A18-thread-safe-memory-allocator.md)), and there you must catch them yourself. The demo below does that.

## 4b. The stack in more detail: guard page, size limit, thread stacks

Each thread has its own stack. The stack has a fixed maximum size. If a program calls itself too deep, it uses all of it. This is a **stack overflow**.

| Question | Answer |
|---|---|
| What stops a stack from running into the heap or other data? | A **guard page** just past the end: a page that is not mapped. Touching it is a fault, and the process is killed. [GUESS: standard OS behaviour. OSTEP ch. 13 and 23 only mention that page 0 is kept invalid for null pointers. I did not open another source.] |
| How big is the main stack? | A per-process limit. The shell shows it with `ulimit -s` (in KB). On this Mac `ulimit -s` printed 8176, which is 8 MB. Python's `resource.getrlimit(resource.RLIMIT_STACK)` printed (8372224, 67092480) bytes: soft limit about 8 MB, hard limit about 64 MB. Many Linux systems also use 8 MB [GUESS: from memory, not checked on this machine]. |
| How big is a new thread's stack? | The platform default, unless you change it. `threading.stack_size(size)` sets the size for threads created **after** the call. `0` means the default. The smallest allowed is 32 KiB. A smaller value raises `ValueError`. Some platforms need a multiple of the page size (Python 3.12 `threading` docs). |
| What does a Python call cost on the stack? | Since 3.11, Python-to-Python calls do not use C stack (see [15](./15-python-memory-heap-stack-gc.md)). C code you call from a thread still uses the thread's stack. |
| Why does deep recursion kill a thread first? | A thread's stack is usually smaller than the main stack. [GUESS: true on common systems; I did not measure it, because a real overflow would crash my demo script.] |

How many calls fit? Divide the stack size by the frame size. With an 8 MB stack and 100-byte frames: 8,388,608 / 100 = 83,886 calls. With a 256 KB thread stack: 262,144 / 100 = 2,621 calls. The frame size of 100 is my example number. The demo models this with a toy stack and a guard page.

## 5. Worked numbers

An address space is 16 KB. A virtual address is 14 bits (2^14 = 16384). The code is 1 KB, the heap starts at 1 KB, the stack ends at 16 KB.

| Virtual address | In which part? |
|---|---|
| 0 | code |
| 2000 | heap (1024 to 3071) |
| 8000 | hole, so a fault |
| 16383 | stack (14336 to 16383) |

A leak example. A server leaks 100 bytes per request. At 1,000 requests per second, that is 100,000 bytes per second, so 360 MB per hour (100,000 x 3,600 = 360,000,000 bytes). After about 11 hours, it uses 4 GB more. This is just the math, with made-up traffic.

## 6. Runnable Python demo

First the brute-force idea: keep a list of live blocks and scan it on each access. This is O(live blocks) per check. A real allocator uses headers and size classes, which come in [lesson 10](./10-free-space-management.md). The better approach for catching bugs is a table of live blocks plus a set of freed addresses. Then double free and invalid free are O(1) checks.

Space is O(blocks). We use plain dict and set. Parts 1 and 2 are single-threaded. Part 3 starts one thread with `threading.Thread` and joins it; it shares no data, so it needs no lock.

```python
"""Lesson 08 demo: address space layout and the memory API (toy model + real libc).

Part 1: a toy address space with regions and a toy malloc that catches
        leaks, double free and use-after-free.
Part 2: real malloc/free through ctypes, and real Python addresses with id().
Parts 1 and 2 are single-threaded. Part 3 runs one thread (threading.Thread, joined) that shares no data.
"""
import ctypes
import ctypes.util
import resource
import sys
import threading


# ---------- Part 1a: address space as a list of regions ----------
class AddressSpace:
    """A 16 KB toy address space like the OSTEP figure: code, heap, stack."""

    def __init__(self):
        # (name, start, end) with end exclusive. Heap grows up, stack grows down.
        self.regions = {
            "code": (0, 1024),
            "heap": (1024, 3072),
            "stack": (14336, 16384),
        }

    def region_of(self, vaddr):
        # Linear scan over 3 regions: O(R) where R is the number of regions.
        for name, (lo, hi) in self.regions.items():
            if lo <= vaddr < hi:
                return name
        # Anything else is a hole: touching it is a segmentation fault.
        return None


# ---------- Part 1b: toy malloc that detects the classic bugs ----------
class ToyHeap:
    """Bump allocator with a table of live blocks. Teaches the API, not speed."""

    def __init__(self, size):
        self.size = size
        self.next_free = 0
        # live maps start address -> size. freed keeps start addresses already freed.
        self.live = {}
        self.freed = set()

    def malloc(self, n):
        if n <= 0 or self.next_free + n > self.size:
            return None  # like malloc returning NULL
        addr = self.next_free
        self.next_free += n
        self.live[addr] = n
        self.freed.discard(addr)
        return addr

    def free(self, addr):
        if addr in self.freed:
            raise RuntimeError("double free")
        if addr not in self.live:
            raise RuntimeError("invalid free: not a pointer from malloc")
        del self.live[addr]
        self.freed.add(addr)

    def check_access(self, addr):
        # A read or write is legal only inside a live block.
        for start, n in self.live.items():
            if start <= addr < start + n:
                return True
        return False

    def leaks(self):
        # Whatever is still live at exit was never freed.
        return dict(self.live)


# ---------- Part 3: a stack with a guard page (toy) ----------
class ToyStack:
    """Stack of `pages` pages that grows down toward a guard page nobody may touch.

    Touching the guard page raises, like a real stack overflow becoming a fault
    instead of silently writing into the heap below it.
    """

    def __init__(self, pages, page_size=4096):
        self.page_size = page_size
        self.limit = pages * page_size   # usable bytes
        self.used = 0

    def push_frame(self, nbytes):
        if self.used + nbytes > self.limit:
            # The next byte would land in the guard page below the stack.
            raise MemoryError("stack overflow: touched the guard page")
        self.used += nbytes


def toy_recursion_depth(stack, frame_bytes):
    """How many nested calls fit: each call pushes one frame."""
    depth = 0
    try:
        while True:
            stack.push_frame(frame_bytes)
            depth += 1
    except MemoryError:
        return depth


def count_down(n):
    """Plain recursion, one Python frame per level."""
    return 0 if n == 0 else 1 + count_down(n - 1)


def run_in_thread(stack_bytes, depth):
    """Run count_down(depth) in a thread that has its own stack of `stack_bytes`."""
    out = {}
    # The new size applies to threads created after this call.
    old = threading.stack_size(stack_bytes)
    try:
        th = threading.Thread(target=lambda: out.update(result=count_down(depth)))
        th.start()
        th.join()
    finally:
        # Put the old value back.
        threading.stack_size(old)
    return out["result"]


def main():
    # ---------- Part 3 asserts ----------
    # 8 MB stack (a common default) and 100-byte frames: 83,886 calls fit.
    stack = ToyStack(pages=2048)              # 2048 x 4096 = 8 MB
    assert stack.limit == 8 * 1024 * 1024
    assert toy_recursion_depth(stack, 100) == 8 * 1024 * 1024 // 100 == 83886
    # A 256 KB stack fits 32 times fewer such frames.
    assert toy_recursion_depth(ToyStack(pages=64), 100) == 262144 // 100 == 2621

    # Real process stack limit (the shell's `ulimit -s`, shown in bytes here).
    soft, hard = resource.getrlimit(resource.RLIMIT_STACK)
    assert soft == resource.RLIM_INFINITY or soft >= 512 * 1024
    print("RLIMIT_STACK soft, hard:", soft, hard)

    # threading.stack_size: 0 means platform default; the minimum is 32 KiB (Python docs).
    assert threading.stack_size() == 0
    try:
        threading.stack_size(1024)
        raise AssertionError("below 32 KiB must be refused")
    except ValueError:
        pass
    # The failed call changed nothing.
    assert threading.stack_size() == 0
    # A thread with a 512 KB stack handles 200 levels of Python recursion easily.
    assert run_in_thread(512 * 1024, 200) == 200
    assert threading.stack_size() == 0

    # ---------- Part 1 asserts ----------
    asp = AddressSpace()
    assert asp.region_of(0) == "code"
    assert asp.region_of(2000) == "heap"
    assert asp.region_of(16383) == "stack"
    # The gap between heap and stack is unmapped.
    assert asp.region_of(8000) is None

    h = ToyHeap(100)
    p = h.malloc(10)
    q = h.malloc(20)
    assert p == 0 and q == 10
    assert h.check_access(5) and not h.check_access(35)
    h.free(p)
    # Use after free: the block is no longer live.
    assert not h.check_access(5)
    # Double free is caught.
    try:
        h.free(p)
        raise AssertionError("double free should raise")
    except RuntimeError as e:
        assert "double free" in str(e)
    # Freeing a pointer that malloc never gave out is caught.
    try:
        h.free(3)
        raise AssertionError("invalid free should raise")
    except RuntimeError as e:
        assert "invalid free" in str(e)
    # q was never freed, so it is a leak.
    assert h.leaks() == {10: 20}
    # Asking for too much returns None, like NULL.
    assert h.malloc(1000) is None

    # ---------- Part 2: real libc malloc and free ----------
    libc = ctypes.CDLL(ctypes.util.find_library("c"))
    libc.malloc.restype = ctypes.c_void_p
    libc.malloc.argtypes = [ctypes.c_size_t]
    libc.free.argtypes = [ctypes.c_void_p]
    ptr = libc.malloc(64)
    assert ptr is not None and ptr != 0
    # Write 64 bytes into the block, then read them back.
    ctypes.memset(ptr, 0x41, 64)
    assert ctypes.string_at(ptr, 4) == b"AAAA"
    libc.free(ptr)

    # In CPython, id() is the object's virtual address (an implementation detail).
    big_list = [0] * 1000
    on_stack = 3
    print("id(main) code-ish object :", hex(id(main)))
    print("id(big_list) heap object  :", hex(id(big_list)))
    print("id(small int 3)           :", hex(id(on_stack)))
    print("libc malloc pointer       :", hex(ptr))
    # Every one of these is a VIRTUAL address. We cannot see physical ones.
    assert id(big_list) != id(main)
    # A fresh process may print other numbers (address space randomization).
    assert sys.version_info[:2] == (3, 12)
    print("all asserts passed")


if __name__ == "__main__":
    main()
```

**Test run** (real output from this machine, Python 3.12.9):

```text
RLIMIT_STACK soft, hard: 8372224 67092480
id(main) code-ish object : 0x1011a6de0
id(big_list) heap object  : 0x1011a1280
id(small int 3)           : 0x102a43550
libc malloc pointer       : 0x100c414c0
all asserts passed
[exit code 0]
```

The addresses will differ on your machine, because the OS randomizes layouts. That is the point: the addresses are virtual.

## 7. Common mistakes

- Saying "the address printed is where the data really is". It is virtual.
- Mixing up library call (`malloc`) and system call (`brk`, `mmap`).
- Saying the heap and stack are different from the address space. They are parts of it.
- Forgetting that `free(NULL)` is allowed but `free(p)` twice is not.
- In Python: thinking `sys.getsizeof` or `id()` shows a physical address. `id()` is only a CPython detail and is a virtual address in CPython. It is not a promise of the language.

## 8. How it shows up in the interview

**Question files that use this lesson:**

- [A18 thread-safe memory allocator](../../example-questions/A18-thread-safe-memory-allocator.md): you build `malloc`/`free` with the checks from this lesson.
- [T09 design memory allocator](../../../algorithm-coding/example-questions/T09-design-memory-allocator.md): same idea as an array problem.
- [M01 OS and threading MCQs](../../example-questions/M01-os-and-threading-mcqs.md): MCQs on stack vs heap and virtual addresses.

**OA-style MCQs**

1. A C program prints `&x` for a local and gets `0x7ffe...`. What kind of address is it?
   a) physical  b) virtual  c) disk block  d) cache line.
   **Answer: b.** Every user-visible address is virtual.
2. Which one is a system call?
   a) malloc  b) free  c) brk  d) calloc.
   **Answer: c.** The others are library calls.
3. A function allocates with `malloc` and returns without `free` on one error path. What is it?
   a) dangling pointer  b) double free  c) memory leak  d) stack overflow.
   **Answer: c.**
4. Process A and process B both print the same virtual address for a variable. What is true?
   a) They must share the memory. b) They can map to different physical memory. c) It is a bug. d) Only on one CPU.
   **Answer: b.**
5. Which part of the address space grows as functions call each other?
   a) code  b) heap  c) stack  d) data.
   **Answer: c.**
6. A stack is 1 MB and each call uses 256 bytes. About how many nested calls fit?
   a) 256  b) 4,096  c) 1,048,576  d) 4,194,304.
   **Answer: b.** 1,048,576 / 256 = 4,096.
7. `threading.stack_size(1000)` does what?
   a) sets 1000 bytes  b) raises `ValueError`  c) sets 1000 KB  d) is ignored.
   **Answer: b.** The minimum is 32 KiB.

**Likely follow-ups**

- "Why does each process think it has all memory?" (isolation, ease of use.)
- "What does `malloc` do when the heap is full?" (asks the OS with `brk` or `mmap`, or returns NULL.)
- "How would you detect a double free in your allocator?" (a set of freed addresses, or a header with a magic value.)
- "What happens on stack overflow, and what is a guard page?" (the stack runs into an unmapped page, the access faults, and the process is stopped.)
- "Your thread recurses deeply and crashes. What do you check?" (the thread stack size: `threading.stack_size`, or use a loop with an explicit stack.)
- "What is the difference between a segmentation fault and a page fault?" (see [09](./09-address-translation-and-segmentation.md) and [13](./13-swapping-mechanisms-and-policies.md)).

## 9. Say it like this

> "Every address a program sees is virtual. The OS and the MMU translate it to a physical address on each access. Each process gets its own address space with code, heap and stack, so processes are isolated. The three goals are transparency, efficiency and protection. `malloc` is a library call that manages my heap. It gets more space from the OS with `brk` or `mmap`. The bugs I watch for are leaks, double free, invalid free and use after free. In my allocator I keep a table of live blocks, so each of those checks is O(1)."

**Ask the interviewer:** "Should the allocator return NULL or raise on a bad free?" (it changes the design).
