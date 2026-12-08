# 11. CAS, lock-free stacks and the ABA problem

**OSTEP chapters:** 28 [Locks](https://pages.cs.wisc.edu/~remzi/OSTEP/threads-locks.pdf) (sections on compare-and-swap, load-linked/store-conditional and fetch-and-add; code: [compare-and-swap.c](https://github.com/remzi-arpacidusseau/ostep-code/tree/master/threads-locks)), 26 [Concurrency and Threads](https://pages.cs.wisc.edu/~remzi/OSTEP/threads-intro.pdf) (the tip "use atomic operations"), 32 [Common Concurrency Problems](https://pages.cs.wisc.edu/~remzi/OSTEP/threads-bugs.pdf) (the deadlock-prevention section on "no mutual exclusion", which is where OSTEP shows lock-free list insertion with compare-and-swap).
**Prev:** [10-building-primitives-from-scratch](10-building-primitives-from-scratch.md) | **Next:** [12-thread-pools-and-shutdown](12-thread-pools-and-shutdown.md)

## 1. The idea in plain words

**Compare-and-swap (CAS)** is one atomic CPU instruction:

```text
CAS(address, expected, new):
    if *address == expected:
        *address = new
        return success
    else:
        return failure          # somebody else changed it
```

With CAS you can update shared data **without a lock**: read the value, compute the new value, try CAS. If it fails, someone else won the race, so read again and retry. This is a **retry loop**. The structure is called **lock-free** when some thread always makes progress (no thread can block all others by holding a lock). It is not the same as **wait-free** (every thread finishes in a bounded number of steps). [Standard definitions; not from the OSTEP pages I read.]

### Python has no user-level CAS

**Be clear about this in the interview.** CPython does not give you a compare-and-swap on a variable. Everything in this lesson uses a **stand-in**: a tiny `Lock` makes the compare and the swap one step. The algorithm (retry loop, publish with CAS) is the real lock-free algorithm. The result is **not** lock-free in Python. It exists to show the idea and to answer "how would you do an atomic stack with CAS?" ([A14-atomic-stack-cas](../../example-questions/A14-atomic-stack-cas.md)).

## 2. Real-life analogy

A **shared whiteboard** with the number 7. You want to write 8. Instead of locking the room, you look at the board (7), compute 8, then say "if the board still says 7, change it to 8". If someone changed it to 9 meanwhile, you see that, and read again. The "if still 7 then change" is done in one blink that nobody can interrupt. That is CAS.

**ABA:** while you were thinking, someone changed 7 -> 9 -> 7. The board says 7 again, so your "if still 7" succeeds, but the world is not the same.

## 3. Diagram

```text
Treiber stack (lock-free push)            Pop with CAS

 head -> [A] -> [B] -> [C]                 old = head              (read)
 new node N:  N.next = head (read)         new = old.next
              CAS(head, expected=A, new=N) CAS(head, old, new)  success -> return old.val
              fails -> read head again     failure -> retry
```

ABA on that stack (nodes are reused, like a free list in C):

```text
 start      : head -> A -> B -> C
 T1 reads   : old = A, next = B            (T1 is paused)
 T2 pops A  : head -> B -> C
 T2 pops B  : head -> C                    (B is freed)
 T2 pushes A back (same address): A.next = C ;  head -> A -> C
 T1 resumes : CAS(head, A, B) SUCCEEDS      head -> B   (B is freed memory!)  C is lost
```

## 4. The OSTEP C idea in a few lines

```c
char CompareAndSwap(int *ptr, int expected, int new) {
    int actual = *ptr;
    if (actual == expected)
        *ptr = new;
    return actual;
}
// spin lock with CAS: while (CompareAndSwap(&lock->flag, 0, 1) == 1) ;
```

OSTEP says compare-and-swap is more powerful than test-and-set, but a simple spin lock built with it behaves the same. Its power shows in **lock-free** code. The book's example (deadlock chapter, "no mutual exclusion") makes an increment and a list insert lock-free with CAS: retry until CAS succeeds. The chapter's tip in the thread intro: **use atomic operations** where you can.

## 5. Worked numbers

CAS counter, 4 threads x 500 increments each, target 2,000. Each `cas_increment` retries until its CAS works. Every success adds exactly 1, so the final value is exactly 2,000. The number of **failed** attempts is not fixed (it depends on the schedule), which is why the script does not assert it.

ABA numbers: stack A, B, C. After T2's three steps the real stack is A -> C (2 nodes). After T1's wrong CAS, `head` is B and the stack looks like B -> C -> ... but B was already popped and may be freed or reused. One element is "lost" (A is gone, the chain is corrupt).

The fix: pair the pointer with a **version stamp** (a counter) that grows on every change. CAS compares both. In the example the stamp goes 0 -> 1 -> 2 -> 3, so T1's CAS(A, stamp 0) fails because the stamp is now 3.

## 6. Python demos

### Single-threaded first: a plain stack

`push`: new node points to the old head, head becomes the new node. `pop`: take head, head becomes `head.next`. Time O(1), space O(n). Make it thread-safe in one of two ways:

| Version | How | Notes |
|---|---|---|
| **Lock** | One `Lock` around each method | Simple. This is the answer to give first. |
| CAS | Retry loop with `compare_and_set` | Shows you know the idea. In Python the CAS stand-in uses a lock anyway. |

### CAS stack and CAS counter

File: `cas_stack.py`

```python
import threading


# Python has NO user-level compare-and-swap. This class is a STAND-IN: a tiny Lock makes the
# compare + swap one atomic step, like the CPU instruction cmpxchg would.
# So the code below shows the lock-free ALGORITHM, but it is not truly lock-free in Python.
class AtomicRef:
    def __init__(self, value=None):
        # _g guards _v (this is the "hardware")
        self._g = threading.Lock()
        self._v = value

    def get(self):
        with self._g:
            return self._v

    # if the current value IS expected (same object), set new and return True; else return False
    def compare_and_set(self, expected, new):
        with self._g:
            if self._v is expected:
                self._v = new
                return True
            return False


# Same idea for numbers: compare by VALUE (==), because small ints are not unique objects.
class AtomicInt:
    def __init__(self, value=0):
        # _g guards _v
        self._g = threading.Lock()
        self._v = value

    def get(self):
        with self._g:
            return self._v

    def compare_and_set(self, expected, new):
        with self._g:
            if self._v == expected:
                self._v = new
                return True
            return False


class Node:
    __slots__ = ("val", "next")

    def __init__(self, val, nxt=None):
        self.val = val
        self.next = nxt


# Treiber stack. Single-threaded idea first: push = new node points at old head; head = new node.
# Lock-free version: do that, but publish with CAS and retry if somebody changed head meanwhile.
class CasStack:
    def __init__(self):
        self._head = AtomicRef(None)
        # counts failed CAS attempts (only for the demo; guarded by its own lock)
        self._retries = 0
        self._rl = threading.Lock()

    def _count_retry(self):
        with self._rl:
            self._retries += 1

    def push(self, v):
        node = Node(v)
        while True:
            old = self._head.get()
            node.next = old
            if self._head.compare_and_set(old, node):
                return
            self._count_retry()

    # returns (True, value) or (False, None) when empty
    def pop(self):
        while True:
            old = self._head.get()
            if old is None:
                return False, None
            if self._head.compare_and_set(old, old.next):
                return True, old.val
            self._count_retry()

    def retries(self):
        with self._rl:
            return self._retries


# CAS retry loop on a plain counter: read, compute, CAS; if it fails, read again.
def cas_increment(ref):
    while True:
        old = ref.get()
        if ref.compare_and_set(old, old + 1):
            return


if __name__ == "__main__":
    s = CasStack()
    assert s.pop() == (False, None)
    for i in range(3):
        s.push(i)
    assert [s.pop()[1] for _ in range(3)] == [2, 1, 0]

    # many threads push and pop: nothing lost, nothing twice
    s = CasStack()
    out, g = [], threading.Lock()

    def pusher(k):
        for i in range(500):
            s.push((k, i))

    def popper():
        mine = []
        for _ in range(500):
            while True:
                ok, v = s.pop()
                if ok:
                    mine.append(v)
                    break
        with g:
            out.extend(mine)

    ps = [threading.Thread(target=pusher, args=(k,)) for k in range(4)]
    cs = [threading.Thread(target=popper) for _ in range(4)]
    for t in ps + cs: t.start()
    for t in ps + cs: t.join()
    assert len(out) == 2000 and len(set(out)) == 2000 and s.pop() == (False, None)

    # CAS on a number: compare by value, retry on failure
    cell = AtomicInt(0)
    ts = [threading.Thread(target=lambda: [cas_increment(cell) for _ in range(500)]) for _ in range(4)]
    for t in ts: t.start()
    for t in ts: t.join()
    assert cell.get() == 2000
    print("ok")
```

Test run (`python3 cas_stack.py`, Python 3.12.9, exit code 0):

```text
ok
```

Why `AtomicRef` compares with `is` and `AtomicInt` with `==`: a pointer CAS compares **identity** (same node), a number CAS compares **value**. Small ints are shared objects in CPython, so identity checks on numbers are fragile.

### ABA, replayed step by step

One thread plays both parts in the bad order, so the bug appears every time.

File: `aba.py`

```python
import threading


# The ABA problem, replayed step by step in ONE thread so it happens every time.
# Stand-in CAS again (a lock makes compare+swap one step). Nodes are REUSED, like a free list in C.
class AtomicRef:
    def __init__(self, value=None):
        self._g = threading.Lock()
        self._v = value

    def get(self):
        with self._g:
            return self._v

    def compare_and_set(self, expected, new):
        with self._g:
            if self._v is expected:
                self._v = new
                return True
            return False


class Node:
    def __init__(self, val, nxt=None):
        self.val = val
        self.next = nxt


# Fix: pair the pointer with a version number. A CAS must match BOTH, so A(v1) != A(v3).
class StampedRef:
    def __init__(self, value=None):
        self._g = threading.Lock()
        self._v = value
        self._stamp = 0

    def get(self):
        with self._g:
            return self._v, self._stamp

    def compare_and_set(self, expected, new, expected_stamp):
        with self._g:
            if self._v is expected and self._stamp == expected_stamp:
                self._v = new
                self._stamp += 1
                return True
            return False


def naive_aba():
    # stack: A -> B -> C
    c = Node("C"); b = Node("B", c); a = Node("A", b)
    head = AtomicRef(a)

    # T1 starts a pop: reads head=A and A.next=B, then is paused
    t1_old = head.get()
    t1_next = t1_old.next

    # T2 runs: pop A, pop B, push A back (the SAME node object reused). Stack is now A -> C.
    # pop A
    assert head.compare_and_set(a, b)
    # pop B (B is freed)
    assert head.compare_and_set(b, c)
    a.next = c
    # push A again
    assert head.compare_and_set(c, a)

    # T1 resumes: head is A, same as it remembers, so CAS succeeds ...
    ok = head.compare_and_set(t1_old, t1_next)
    # ... but head is now B, a node that was already popped. C is lost.
    return ok, head.get().val


def stamped_aba():
    c = Node("C"); b = Node("B", c); a = Node("A", b)
    head = StampedRef(a)

    t1_old, t1_stamp = head.get()
    t1_next = t1_old.next

    # pop A
    h, s = head.get(); assert head.compare_and_set(h, b, s)
    # pop B
    h, s = head.get(); assert head.compare_and_set(h, c, s)
    a.next = c
    # push A
    h, s = head.get(); assert head.compare_and_set(h, a, s)

    # same pointer A, but the stamp moved from 0 to 3, so T1's CAS fails and it must retry
    ok = head.compare_and_set(t1_old, t1_next, t1_stamp)
    return ok, head.get()[0].val


if __name__ == "__main__":
    ok, top = naive_aba()
    print("naive  : CAS ok =", ok, "| top of stack =", top)
    # the bug: CAS "worked" and the stack now points at B, a node that is gone
    assert ok is True and top == "B"
    ok, top = stamped_aba()
    print("stamped: CAS ok =", ok, "| top of stack =", top)
    assert ok is False and top == "A"
    print("ok")
```

Test run (`python3 aba.py`, Python 3.12.9, exit code 0):

```text
naive  : CAS ok = True | top of stack = B
stamped: CAS ok = False | top of stack = A
ok
```

The naive CAS "worked" and left `head` pointing at B. The stamped CAS failed, so T1 would retry.

### In garbage-collected languages

In Python (and Java), the garbage collector will not free a node while any reference to it exists. So the **memory-reuse** form of ABA is rarer. It can still happen if **your code reuses node objects** (a free list, an object pool), as the script does. In C and C++, ABA also comes with the problem of **safe memory reclamation** (when is it safe to `free` a popped node?). Name both when asked.

## 7. Why CAS is not a magic replacement for a mutex

| Point | Detail |
|---|---|
| Only one word | CAS updates one memory word. Changing two fields together (size and head) needs tricks. |
| Retry cost | Under high contention many threads fail and retry: wasted work. |
| ABA | Needs a stamp or hazard pointers [GUESS: hazard pointers are general knowledge; not in OSTEP and not in the Python docs]. |
| Memory reclamation | Hard in C and C++. |
| Fairness | A thread can retry forever (lock-free, not wait-free). |
| Hard to prove | Subtle bugs. OSTEP's closing dialogue (ch 34) says: keep it simple, use well-known paradigms. |

## 8. Common mistakes

| Mistake | Fix |
|---|---|
| Saying "Python has `compareAndSet` like Java" | Java has `AtomicReference`*; Python does not. Say you are using a stand-in. |
| Reading `head` twice in `pop` (once to check, once to CAS) | Read once into `old`, use `old` in both. |
| Setting `node.next` **after** publishing the node | Set `next` first, then CAS. Otherwise another thread sees a half-built node. |
| Retry loop with a side effect (print, counter) inside | Each retry repeats it. Keep the loop pure. |
| Claiming the stand-in is lock-free | It is not. Say so. |
| Ignoring ABA | Mention stamps. |

\* Java general knowledge, not from my sources. Check before quoting.

## 9. How it shows up in the interview

**Question files:** [A14-atomic-stack-cas](../../example-questions/A14-atomic-stack-cas.md) (stack, then CAS follow-up), [A17-snapshot-map](../../example-questions/A17-snapshot-map.md), [M01-os-and-threading-mcqs](../../example-questions/M01-os-and-threading-mcqs.md). The Python handoff lists "stack with linked-list head, then CAS and ABA at a conceptual level" as a follow-up family. Treat that list as a lead, not a fact: the pack's own wording is "Atomic stack using a linked-list node; compare-and-swap follow-up".

### OA-style MCQs

**Q1.** A CAS fails. What should the caller do?
A) give up  B) re-read the current value and retry  C) call `sleep` once  D) take a global lock forever
**Answer: B.**

**Q2.** ABA means:
A) the value changed A -> B and stayed B  B) the value changed A -> B -> A, so CAS sees "no change" even though things happened  C) two threads wrote A  D) a CAS returns twice
**Answer: B.**

**Q3.** Which fixes ABA?
A) a bigger stack  B) pair the pointer with a version counter  C) `notify_all`  D) a longer timeout
**Answer: B.**

**Q4.** In CPython, which statement is true?
A) `threading.Thread` has a `cas` method  B) there is no user-level CAS; a lock-based stand-in is needed  C) the GIL gives CAS  D) `+=` is a CAS
**Answer: B.**

**Q5.** Lock-free means:
A) no locks in the source code  B) some thread always makes progress, even if others are stalled  C) every thread finishes in bounded steps  D) no retries
**Answer: B.** (C is wait-free.)

### Likely follow-ups

- "Is your CAS stack lock-free?" No. In Python the stand-in has a lock. The algorithm is lock-free. Say this first.
- "What is the ABA problem and how do you fix it?" Use the three-line trace above. Fix: version stamp.
- "Why not use CAS everywhere?" See section 7.
- "How would you pop safely in C?" Mention memory reclamation (hazard pointers or epochs) as the hard part. [GUESS: names from general knowledge; not in OSTEP or the Python docs.]

## 10. Say it like this

> "CAS is one atomic step: if the value is what I expected, set the new value, else tell me it failed. A lock-free stack reads the head, builds the new node, and tries CAS on the head. If it fails, it reads again. Python has no user-level CAS, so I use a small lock inside `compare_and_set` as a stand-in. The algorithm is lock-free; my code is not. The risk is ABA: head goes A, then B, then back to A, and my CAS thinks nothing changed. I fix it with a version number next to the pointer. In an interview I would first give the simple version with one lock around push and pop, and then show the CAS version if asked."
