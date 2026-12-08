# 15. Python memory: heap, stack, reference counting and the garbage collector

**OSTEP chapters connected:** 13 (address spaces: stack and heap), 14 (memory API: malloc, free, leaks), 17 (free-space management). OSTEP has no Python chapter. This lesson applies those chapters to CPython 3.12.
**Sources opened for this lesson:** the Python 3.12 docs for [`sys`](https://docs.python.org/3.12/library/sys.html) (`getsizeof`, `getrefcount`, `getrecursionlimit`) [`gc`](https://docs.python.org/3.12/library/gc.html), [What's New in 3.12](https://docs.python.org/3.12/whatsnew/3.12.html), [What's New in 3.11](https://docs.python.org/3.11/whatsnew/3.11.html) and the [C API memory page](https://docs.python.org/3.12/c-api/memory.html) (pymalloc); everything else below I ran on this machine (Python 3.12.9). The JVM part is general knowledge and is marked.
**Level:** from zero to interview.
**Back:** [14](./14-complete-vm-systems.md) | **Next:** [16 CPU caches](./16-cpu-caches-locality-false-sharing.md)

---

## 1. The idea in plain words

In Python you never call `malloc` or `free`. But the same ideas from lesson 08 still work underneath.

- **All objects live on the heap.** Ints, strings, lists, functions, classes: all heap objects. A variable name is a **reference** to an object.
- **Function calls live on the stack.** Each call makes a **frame** with local names (references). When the function returns, the frame goes away, and the references in it are dropped.
- **CPython frees an object when its reference count reaches 0.** A **cycle collector** finds objects that only refer to each other.

## 2. Real-life analogy

Library books (objects) and library cards (references). A book goes back to the shelf the moment the last card for it is returned (**reference counting**). Two books that only mention each other but are not on any card still sit in the back room. A librarian does a sweep now and then and removes them (**cycle collector**).

| Analogy | Real part |
|---|---|
| Book | heap object |
| Library card | reference (name, list slot, attribute) |
| Return the last card, book shelved at once | refcount = 0, freed |
| Two books lent to each other, no card | reference cycle |
| Periodic sweep | `gc.collect()` / generational GC |
| One desk with the notes for the call you are in | stack frame |

## 3. Diagram

```
 STACK (one frame per call)            HEAP (all objects)
 +--------------------------+         +-----------------------------+
 | frame: main              |         | list  [ 0 | 1 | 2 ... ]     |<--+
 |   a  -----------------------------+  refcount = 2                   |
 |   b  -----------------------------+                                |
 +--------------------------+         | Node "a" <----> Node "b"      |  cycle: each
 | frame: depth_of(3)       |         |   (refcount 1 each, no name)  |  holds the other
 |   n = 3   -------------------------> int 3                         |
 +--------------------------+         +-----------------------------+
   grows with each call; limit
   sys.getrecursionlimit() = 1000
```

```mermaid
flowchart TD
  A[Drop a reference] --> B{refcount == 0?}
  B -->|yes| C[Free the object now; drop its references too]
  B -->|no| D[Keep it]
  D --> E{Is it only in a cycle?}
  E -->|yes| F[Cycle collector finds it later, frees it]
  E -->|no| G[Still reachable: stays]
```

## 4. The details

### 4.1 Reference counting

- `sys.getrefcount(x)` returns the count. It is **one higher** than you expect because the call itself holds a reference. In 3.12 some objects are **immortal** and show a huge number, so only trust the values 0 and 1 (docs).
- Freed at once when the count hits 0. No pause. Cost: every assignment changes a counter.
- Because the counter is updated in many steps, the **GIL** protects it. The GIL does not make your own multi-step updates (like `x += 1` on shared data) atomic. See [concurrency lessons](../2-concurrency/00-index.md).

### 4.2 The cycle collector

- A reference cycle (`a.other = b`, `b.other = a`) never reaches 0.
- The `gc` module runs a **generational** collector: young objects (generation 0) are scanned often, survivors move to older generations (the docs say generations 0 to 2). `gc.collect()` forces a full run. `gc.get_threshold()` gives three thresholds.
- Objects with `__del__` are handled safely in modern Python (3.4 and later) [general knowledge].
- Fix cycles by design: use `weakref` for back-pointers (parent links, observers, caches).

### 4.3 The stack and the recursion limit

- Each Python call needs a frame. **`sys.getrecursionlimit()` is 1000** by default. The `sys` docs say it protects the C stack from overflow. When you exceed it you get `RecursionError`.
- Since 3.11, a Python-to-Python call does not use C stack space: the interpreter sets up a new frame and jumps into it (3.11 What's New, "Inlined Python function calls"). That is why recursion can go deeper if you raise the limit. In 3.12 the limit applies only to Python code. Built-in (C) functions do not use it, and a different mechanism protects the VM from a crash (3.12 What's New). So the 1000 is a Python-frame count, not a C stack size.
- `sys.setrecursionlimit(n)` raises it, but a very high value can crash the process (the real C stack is limited). Safer: turn deep recursion into a loop with an explicit stack (a list).
- Python has **no tail-call optimization**.

### 4.4 `sys.getsizeof`

- Returns the size of **that object only**. It does **not** add the objects it refers to (docs). For a total, walk the references (see `deep_size` in the demo, or the recipe linked from the docs).
- It adds GC header overhead for GC-tracked objects (docs).
- Measured here (CPython 3.12.9, 64-bit macOS): `int 0` = 28 bytes, empty `str` = 41, `float` = 24, empty `dict` = 64, empty `tuple` = 40, empty `list` = 56. These are implementation details. They can differ on another build.

### 4.5 List over-allocation (why `append` is O(1) amortized)

A list holds an array of pointers. When it is full, it allocates a larger array and copies, with **extra room** so the next appends are free. I measured the size jumps on 3.12.9:

| Length when size jumped | `getsizeof` | Slots | Math |
|---|---|---|---|
| 0 | 56 | 0 | empty |
| 1 | 88 | 4 | 56 + 4 x 8 |
| 5 | 120 | 8 | 56 + 8 x 8 |
| 9 | 184 | 16 | 56 + 16 x 8 |
| 17 | 248 | 24 | 56 + 24 x 8 |
| 25 | 312 | 32 | 56 + 32 x 8 |
| 33 | 376 | 40 | 56 + 40 x 8 |

The numbers fit `new_capacity = (n + (n >> 3) + 6) & ~3`, about 1.125 times growth. This formula is what I **observed**, so treat it as a CPython 3.12 detail, not a promise. The idea (grow by a factor, not by a constant) gives **amortized O(1)** append. Growth by a fixed amount would give O(n) amortized.

### 4.6 Other memory facts

- Small objects (512 bytes or less, short lifetime) use the `pymalloc` allocator. It uses memory mappings called "arenas" of 1 MiB on 64-bit platforms, and larger requests fall back to the system `malloc` (C API memory docs, section "The pymalloc allocator"). Freed memory is often **not returned to the OS**, so the process size may stay high [GUESS: common behaviour, I did not measure it].
- `__slots__` removes the per-instance dict and saves memory for many small objects.
- `tracemalloc` shows where allocations come from.
- Leaks still happen in Python. The usual cause is a global dict or list that only grows, or a closure holding a big object. Fix with a bounded cache or `weakref.WeakValueDictionary`.

## 5. JVM comparison (general knowledge, not from a source I opened)

| Topic | CPython | JVM (Java) |
|---|---|---|
| Object placement | all on heap | objects on heap (escape analysis may keep some in registers or on the stack) |
| Locals | frame on a call stack | frame on a per-thread stack |
| Freeing | refcount, plus cycle collector | tracing, generational garbage collector, no refcount |
| Cycles | need the collector | not special: unreachable means collectable |
| When it frees | immediately at refcount 0 | at a GC run, you cannot predict it |
| Stack overflow | `RecursionError` at 1000 frames (default) | `StackOverflowError`, depth depends on the thread stack size (`-Xss`) [general knowledge, not from a source I opened] |
| Heap limit | process memory | `-Xmx` flag |
| Threads | GIL: one thread runs Python code at a time | real parallel threads |

## 6. Worked numbers

- **Append cost.** 100 appends make only a few resizes. In the demo, fewer than 15 different sizes appear for 100 appends.
- **List memory.** A list of 1,000,000 ints: the list itself needs about 8 MB for the pointers (8 bytes x 1,000,000) plus each int object (28 bytes for most). So about 8 + 28 = 36 MB, not 8 MB. That is why `array.array` or NumPy is used for big numeric data [my arithmetic; small ints from -5 to 256 are shared, so the real total is a little less].
- **Recursion.** Depth 1000 default. A recursive DFS on a path graph with 10^5 nodes will fail. Use a stack list.
- **Leak math.** A cache entry of 100 bytes added per request at 1,000 requests per second adds 100,000 bytes per second, or 360 MB per hour (the arithmetic from lesson 08).

## 7. Runnable Python demo

Brute force: count references by hand and free things yourself (what C does). The thought process: let the runtime count references, and let a collector handle cycles. The demo turns the garbage collector off while it builds a cycle, so the result is not random. `deep_size` is O(number of reachable objects).

No threads. In multi-threaded code, remember: the GIL protects the interpreter's own counters, not your own invariants.

```python
"""Lesson 15 demo: Python memory. Heap objects, frames, refcounts, cycle GC, recursion limit,
sys.getsizeof, list over-allocation, tracemalloc.

CPython 3.12 details are marked as implementation details. Single-threaded.
"""
import gc
import sys
import tracemalloc
import weakref


class Node:
    """A plain object. Its attributes live in a per-instance dict on the heap."""

    def __init__(self, name):
        self.name = name
        self.other = None


class SlimNode:
    """Same data with __slots__: no per-instance dict, so it is smaller."""

    __slots__ = ("name", "other")

    def __init__(self, name):
        self.name = name
        self.other = None


def deep_size(obj, seen=None):
    """Shallow getsizeof plus what the object refers to. O(number of reachable objects)."""
    seen = set() if seen is None else seen
    if id(obj) in seen:
        return 0
    seen.add(id(obj))
    size = sys.getsizeof(obj)
    if isinstance(obj, dict):
        size += sum(deep_size(k, seen) + deep_size(v, seen) for k, v in obj.items())
    elif isinstance(obj, (list, tuple, set, frozenset)):
        size += sum(deep_size(x, seen) for x in obj)
    return size


def depth_of(n):
    """Recursive count to n. Each call adds one frame to the call stack."""
    return 0 if n == 0 else 1 + depth_of(n - 1)


def main():
    # ----- Everything is an object on the heap; names are references -----
    a = [1, 2, 3]
    b = a                      # a second name for the same list, no copy
    assert a is b and id(a) == id(b)
    c = list(a)                # a copy: new object
    assert c == a and c is not a

    # ----- Reference counting -----
    before = sys.getrefcount(a)          # includes the temporary argument reference
    d = a
    assert sys.getrefcount(a) == before + 1
    del d
    assert sys.getrefcount(a) == before

    class Box:
        pass

    x = Box()
    ref = weakref.ref(x)
    assert ref() is x
    del x                      # refcount drops to 0: freed at once, no GC needed
    assert ref() is None

    # ----- Cycle: refcount alone cannot free it, the cycle collector can -----
    gc.collect()
    gc.disable()               # so the result is deterministic
    try:
        n1, n2 = Node("a"), Node("b")
        n1.other, n2.other = n2, n1       # a cycle
        w1 = weakref.ref(n1)
        del n1, n2
        assert w1() is not None           # still alive: each holds the other
        found = gc.collect()              # the cycle collector finds and frees it
        assert found >= 2
        assert w1() is None
    finally:
        gc.enable()
    # Three generations, default thresholds are a tuple of 3 numbers.
    assert len(gc.get_threshold()) == 3

    # ----- Stack frames: recursion uses one frame per call and has a limit -----
    assert sys.getrecursionlimit() == 1000   # default in CPython 3.12
    assert depth_of(100) == 100
    try:
        depth_of(1_000_000)
        raise AssertionError("must hit the recursion limit")
    except RecursionError:
        pass
    old = sys.getrecursionlimit()
    sys.setrecursionlimit(50)
    try:
        try:
            depth_of(200)
            raise AssertionError("must hit the lowered limit")
        except RecursionError:
            pass
    finally:
        sys.setrecursionlimit(old)
    assert depth_of(500) == 500              # fine again under 1000

    # ----- sys.getsizeof is SHALLOW -----
    # Distinct strings (a constant like "x" * 1000 would be one shared object).
    inner = [chr(65 + i) * 1000 for i in range(10)]
    shallow = sys.getsizeof(inner)
    deep = deep_size(inner)
    assert deep > shallow + 10 * 1000        # the strings dominate
    assert sys.getsizeof([]) < sys.getsizeof([0])  # an empty list is smaller than one with an item

    # ----- List over-allocation: capacity grows in jumps, append is amortized O(1) -----
    lst = []
    sizes = {}
    for i in range(100):
        sizes.setdefault(sys.getsizeof(lst), i)
        lst.append(i)
    # Only a handful of different sizes for 100 appends: resizes are rare.
    assert len(sizes) < 15
    # Observed on CPython 3.12: new capacity = (n + (n >> 3) + 6) & ~3 when it must grow.
    def grow(n):
        return (n + (n >> 3) + 6) & ~3
    assert [grow(n) for n in (1, 5, 9, 17, 25, 33)] == [4, 8, 16, 24, 32, 40]
    slot_bytes = 8  # one pointer per slot on a 64-bit build
    base = sys.getsizeof([])
    for n, cap in ((1, 4), (5, 8), (9, 16), (17, 24)):
        probe = list(range(0))
        for i in range(n):
            probe.append(i)
        assert sys.getsizeof(probe) == base + cap * slot_bytes, (n, cap)
    # A list built with list(range(n)) or a comprehension may be tighter than append.
    assert sys.getsizeof(list(range(5))) <= sys.getsizeof(lst)

    # ----- Tuple vs list, slots vs dict -----
    assert sys.getsizeof((1, 2, 3)) < sys.getsizeof([1, 2, 3])
    s = SlimNode("n")
    assert not hasattr(s, "__dict__")
    assert hasattr(Node("n"), "__dict__")
    # Cost of the per-instance dict, as the sum of object and dict sizes.
    assert deep_size(Node("n").__dict__) + sys.getsizeof(Node("n")) > sys.getsizeof(s)

    # ----- tracemalloc: see where memory goes -----
    tracemalloc.start()
    big = [object() for _ in range(10_000)]
    current, peak = tracemalloc.get_traced_memory()
    tracemalloc.stop()
    assert current > 10_000 * 8          # at least one pointer per element
    del big

    # ----- A leak in a garbage-collected language: a cache that only grows -----
    cache = {}
    for i in range(1000):
        cache[i] = bytearray(100)         # nothing ever removes entries
    assert len(cache) == 1000
    # Fix: a bounded cache, or weak references so entries die with their owners.
    wcache = weakref.WeakValueDictionary()
    holder = Node("k")
    wcache["k"] = holder
    assert "k" in wcache
    del holder
    assert "k" not in wcache

    print("all asserts passed")


if __name__ == "__main__":
    main()
```

**Test run** (real output):

```text
all asserts passed
[exit code 0]
```

## 8. Common mistakes

- Thinking `b = a` copies a list. It copies the **reference**.
- Trusting `sys.getsizeof` for a container's total size. It is shallow.
- Thinking `del x` frees the object. It removes one reference.
- Calling `gc.collect()` all the time. It is only needed for cycles, and it costs time.
- Using `__del__` for cleanup logic. Use `with` blocks or `try/finally`.
- Raising the recursion limit to a huge number instead of using a loop.
- Saying "Python has no memory leaks". A global cache that only grows is one.
- Saying the GIL makes `x += 1` thread-safe. It does not.

## 9. How it shows up in the interview

**Question files:**

- [A18 thread-safe memory allocator](../../example-questions/A18-thread-safe-memory-allocator.md): in Python you simulate `malloc` over a `bytearray`. This lesson explains why Python itself hides it.
- [T09 design memory allocator](../../../algorithm-coding/example-questions/T09-design-memory-allocator.md).
- [B10 LRU cache](../../../algorithm-coding/example-questions/B10-lru-cache.md): a bounded cache is the cure for the "cache that only grows" leak.
- [M01 OS and threading MCQs](../../example-questions/M01-os-and-threading-mcqs.md).

**OA-style MCQs**

1. Two objects reference each other and nothing else references them. What frees them in CPython?
   a) refcount alone  b) the cycle collector  c) the OS at once  d) nothing, ever.
   **Answer: b.**
2. `sys.getsizeof([[1]*1000])` returns about:
   a) 8 KB  b) the size of one list holding one pointer  c) 1 MB  d) 4 KB.
   **Answer: b.** Shallow: it counts the outer list only.
3. What happens at recursion depth 1001 with default settings?
   a) segmentation fault  b) `RecursionError`  c) silent success  d) memory error.
   **Answer: b.**
4. Why is `list.append` amortized O(1)?
   a) it never copies  b) capacity grows by a factor, so copies are rare  c) it uses a linked list  d) it uses a hash.
   **Answer: b.**
5. Where do local variable names live, and where do the objects they refer to live?
   a) both on the heap  b) names in the frame (stack), objects on the heap  c) both on the stack  d) names on the heap.
   **Answer: b.**

**Likely follow-ups**

- "Does Python have memory leaks?" (yes: growing caches, cycles with `__del__` in old versions, C extensions.)
- "How would you find one?" (`tracemalloc` snapshots, `gc.get_objects()`, `objgraph`-like walks.)
- "Python vs Java GC?" (see section 5.)
- "Why does a recursive DFS fail on a big graph?" (the 1000 limit, so use an explicit stack.)
- "Is `x += 1` atomic on a shared int?" (no; load, add, store are separate steps.)

## 10. Say it like this

> "In Python every value is an object on the heap, and a variable is a reference. Each function call gets a frame on the stack with its local names. CPython frees an object the moment its reference count reaches zero. For reference cycles it has a generational cycle collector. `sys.getsizeof` is shallow, so I add up the referenced objects to get a total. Lists over-allocate: capacity grows by about 12.5% plus a small constant, so append is amortized O(1). The recursion limit is 1000 by default, so for deep recursion I use an explicit stack. Memory leaks in Python mean something still holds a reference, like a cache that only grows. In Java there is no reference count, and a tracing collector decides when to free."
