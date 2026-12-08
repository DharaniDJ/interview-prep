# A14: Atomic stack on linked nodes, compare-and-swap and ABA

Family: lock-free. Source: pack System Coding bank, row A14. Difficulty in the pack: Medium-hard `[CONFIRM against the PDF page: the pack table is scrambled in the text export]`. Tier: not tiered.

Back to the [questions index](00-index.md). Related: [lesson: CAS, lock-free and ABA](../lessons/2-concurrency/11-cas-lock-free-and-aba.md), [lesson: locks](../lessons/2-concurrency/03-locks.md), [lesson: lock-based data structures](../lessons/2-concurrency/04-lock-based-data-structures.md), [A16 two queues in one array](A16-two-queues-one-array.md).

Source: pack bank A14: "Atomic stack using a linked-list node; compare-and-swap follow-up." The handoff (lesson on stacks) lists the same follow-ups: head not tail, why lock `peek` and `size`, what two threads popping one element do, what CAS means, why lock-free is harder (ABA, memory reclamation). Those are leads from the handoff, not facts I verified. For CAS itself I opened [OSTEP threads-locks](https://pages.cs.wisc.edu/~remzi/OSTEP/threads-locks.pdf), which has a section "Compare-And-Swap" with the idea: test whether a value is what you expect, and only then update it.

## IMPORTANT: Python has no CAS

CPython gives you no user-level compare-and-swap instruction. So in this file `AtomicRef.compare_and_set` is a **stand-in**. It uses a `Lock` inside. It is **not lock-free**. It only lets us show the *shape* of a CAS retry loop, and the ABA problem. Say this to the interviewer first, so no one thinks you claim it is truly lock-free. In C, C++ or Java you would use a real atomic instruction.

## 1. The prompt

"Write a stack with linked nodes. `push` and `pop` must be safe with many threads. Then: do it with compare-and-swap instead of a lock. What goes wrong?"

## 2. What the interviewer tests

| They watch for | Why |
|---|---|
| Push at the head, not the tail | O(1) with one pointer to change. |
| One lock around read-and-update of `head` | The basic safe answer. |
| CAS retry loop | Read, build, try, retry on failure. |
| ABA | The famous trap of CAS. |
| Honest about lock-free in Python | No real CAS here. |

## 3. Clarifying questions (with defaults)

| Question | Default |
|---|---|
| What does `pop` return when empty? | `None`. (Other choice: raise. Ask.) |
| Can values be `None`? | No, since `None` means empty. `push(None)` raises `ValueError`. |
| What if the interviewer later says "empty pop should raise" or "should wait"? | I do not change the agreed API in the middle of the round. I add a new method (`pop_wait`) and say what changes. See follow-ups. |
| Do I need `peek` and `size`? | Not required. If asked, they need the lock too. |
| Lock-based or lock-free? | Lock-based first. Then the CAS version. |
| Must I free nodes? | Python has a garbage collector. Ask about reuse. |

## 4. Assumptions

- Python 3.12. The GIL does not make "read head, then set head" atomic. Two threads can both read the same head.
- Nodes are normal objects. The garbage collector frees them.
- `compare_and_set` compares by identity (`is`), like comparing pointers.

## 5. The API

```text
PlainStack            push(v), pop() -> v or None            (one thread)
LockStack             same API, one lock
BlockingStack         adds pop_wait(timeout): waits until an item exists
CasStack              same API, CAS retry loop (stand-in CAS)
AtomicRef             get(), compare_and_set(expected, new) -> bool
AtomicStampedRef      get() -> (value, stamp); compare_and_set(expected, new, stamp)
```

## 6. The single-threaded version

### Brute force

A Python list with `append` and `pop`. It works, but it hides the linked nodes the question asks for.

### Better

Linked nodes. `head` points to the top node. Each node has `value` and `next`.

```mermaid
flowchart LR
  head --> A["A"] --> B["B"] --> C["C"] --> none["None"]
```

- `push(v)`: make a node whose `next` is the old head, then set `head` to it.
- `pop()`: if head is `None`, return `None`. Else take the head's value and set `head = head.next`.

Both are O(1). At the tail it would be O(N) to find the end. That is why the top is the head.

## 7. Thought process: make it thread-safe

1. Shared: `head`.
2. Race on push: two threads read the same `head` H. Both build a node pointing to H. Both set `head`. One push is lost.
3. Race on pop: two threads read head A. Both return A's value. One value is returned twice and one node is skipped.
4. Fix 1, a lock: one lock guards `head`. Each push and pop is one locked step. Simple and correct. This is the answer to give first.
5. Fix 2, CAS: "set head to NEW only if head is still OLD." If it fails, someone else changed it. Read again and retry.
6. CAS is not magic. It can still be fooled: **ABA**. `head` is A when I read it. Meanwhile others pop A, pop B, push A back. Head is A again. My CAS sees A and succeeds. But the stack below A changed. I just wrote `head = B`, and B was already popped.

```text
Thread 1 reads head = A, plans head = B (A.next).      stack: A -> B -> C
Thread 2: pop A, pop B, push A back.                    stack: A -> C
Thread 1: CAS(A -> B) succeeds!                         stack: B -> C   (A lost, B back from the dead)
```

7. In Python with the garbage collector, a node that someone still holds is never reused. So plain ABA does not show up. It does show up when nodes are **reused** (a free list, like many C implementations) or when you push the same node object again, as in my demo.
8. Fixes for ABA: a version stamp next to the pointer (compare both), or hazard pointers, or never reuse a node while someone may still hold it.

## 8. The thread-safe Python code

```python
import threading
import time


# Python has no user-level compare-and-swap instruction.
# This stand-in uses a Lock, so it is NOT lock-free. It only shows the
# retry-loop shape. The lock guards one field: _value.
class AtomicRef:
    def __init__(self, value=None):
        self._lock = threading.Lock()
        self._value = value

    def get(self):
        with self._lock:
            return self._value

    # If the current value IS `expected` (identity, like a pointer), store `new`.
    def compare_and_set(self, expected, new):
        with self._lock:
            if self._value is expected:
                self._value = new
                return True
            return False


# Same idea, but the value carries a version number. This is the ABA fix.
class AtomicStampedRef:
    def __init__(self, value=None):
        self._lock = threading.Lock()
        self._value = value
        self._stamp = 0

    def get(self):
        with self._lock:
            return self._value, self._stamp

    def compare_and_set(self, expected, new, expected_stamp):
        with self._lock:
            if self._value is expected and self._stamp == expected_stamp:
                self._value = new
                self._stamp += 1
                return True
            return False


class Node:
    __slots__ = ("value", "next")

    def __init__(self, value, nxt=None):
        self.value = value
        self.next = nxt


# Single-threaded stack on linked nodes.
class PlainStack:
    def __init__(self):
        self._head = None

    def push(self, v):
        if v is None:
            raise ValueError("None means empty; it cannot be stored")
        self._head = Node(v, self._head)

    def pop(self):
        node = self._head
        if node is None:
            return None
        self._head = node.next
        return node.value


# Lock-based thread-safe stack: one lock guards _head. Simple and correct.
class LockStack:
    def __init__(self):
        self._lock = threading.Lock()
        self._head = None

    def push(self, v):
        if v is None:
            raise ValueError("None means empty; it cannot be stored")
        with self._lock:
            self._head = Node(v, self._head)

    def pop(self):
        with self._lock:
            node = self._head
            if node is None:
                return None
            self._head = node.next
            return node.value


# CAS retry loop (Treiber stack). Read head, build the change, try CAS, retry.
class CasStack:
    def __init__(self):
        self._head = AtomicRef(None)
        # Count failed CAS attempts to see contention.
        self._retries_lock = threading.Lock()
        self.retries = 0

    def push(self, v):
        if v is None:
            raise ValueError("None means empty; it cannot be stored")
        while True:
            old = self._head.get()
            if self._head.compare_and_set(old, Node(v, old)):
                return
            with self._retries_lock:
                self.retries += 1

    def pop(self):
        while True:
            old = self._head.get()
            if old is None:
                return None
            if self._head.compare_and_set(old, old.next):
                return old.value
            with self._retries_lock:
                self.retries += 1


# ---- ABA demo: a stack that REUSES nodes (like a C free list) ----
# pop is split in two steps so a test can pause between them.
class ReusingStack:
    def __init__(self):
        self._head = AtomicRef(None)

    def push_node(self, node):
        while True:
            old = self._head.get()
            node.next = old
            if self._head.compare_and_set(old, node):
                return

    def pop_begin(self):
        old = self._head.get()
        return old, (old.next if old else None)

    def pop_commit(self, old, new):
        return self._head.compare_and_set(old, new)

    def items(self):
        out, n = [], self._head.get()
        while n:
            out.append(n.value)
            n = n.next
        return out


# Same demo with a version stamp: the stale CAS fails.
class StampedStack:
    def __init__(self):
        self._head = AtomicStampedRef(None)

    def push_node(self, node):
        while True:
            old, stamp = self._head.get()
            node.next = old
            if self._head.compare_and_set(old, node, stamp):
                return

    def pop_begin(self):
        old, stamp = self._head.get()
        return old, (old.next if old else None), stamp

    def pop_commit(self, old, new, stamp):
        return self._head.compare_and_set(old, new, stamp)

    def pop_now(self):
        while True:
            old, new, stamp = self.pop_begin()
            if old is None:
                return None
            if self.pop_commit(old, new, stamp):
                return old

    def items(self):
        out, n = [], self._head.get()[0]
        while n:
            out.append(n.value)
            n = n.next
        return out


# Follow-up: pop that WAITS for an item. One Lock + one Condition.
# The API of the first version is not changed: pop() still returns None when
# empty. The waiting call is a NEW method, pop_wait(timeout).
class BlockingStack:
    def __init__(self):
        self._cond = threading.Condition(threading.Lock())
        self._head = None

    def push(self, v):
        if v is None:
            raise ValueError("None means empty; it cannot be stored")
        with self._cond:
            self._head = Node(v, self._head)
            # One new item can satisfy only one waiter.
            self._cond.notify()

    def pop(self):
        with self._cond:
            node = self._head
            if node is None:
                return None
            self._head = node.next
            return node.value

    # Waits in a while loop until an item exists. None if the time runs out.
    def pop_wait(self, timeout=None):
        deadline = None if timeout is None else time.monotonic() + timeout
        with self._cond:
            while self._head is None:
                if deadline is None:
                    self._cond.wait()
                else:
                    remaining = deadline - time.monotonic()
                    if remaining <= 0:
                        return None
                    self._cond.wait(remaining)
            node = self._head
            self._head = node.next
            return node.value


def stress(stack, threads=8, per_thread=2000):
    popped, plock = [], threading.Lock()

    def work(base):
        mine = []
        for i in range(per_thread):
            stack.push(base + i)
            if i % 2:
                v = stack.pop()
                if v is not None:
                    mine.append(v)
        with plock:
            popped.extend(mine)

    ts = [threading.Thread(target=work, args=(k * 100000,)) for k in range(threads)]
    for t in ts:
        t.start()
    for t in ts:
        t.join(60)
    assert not any(t.is_alive() for t in ts), "a thread is stuck"
    while True:
        v = stack.pop()
        if v is None:
            break
        popped.append(v)
    expected = sorted(k * 100000 + i for k in range(threads) for i in range(per_thread))
    assert sorted(popped) == expected, "lost or duplicated items"


if __name__ == "__main__":
    # Single-threaded: LIFO.
    s = PlainStack()
    for i in range(3):
        s.push(i)
    assert [s.pop(), s.pop(), s.pop(), s.pop()] == [2, 1, 0, None]

    # CAS stand-in basics.
    r = AtomicRef("a")
    assert r.compare_and_set("a", "b") and not r.compare_and_set("a", "c")

    # None is the "empty" signal, so it cannot be stored.
    for cls in (PlainStack, LockStack, CasStack, BlockingStack):
        try:
            cls().push(None)
            assert False
        except ValueError:
            pass

    # Blocking pop: waits for a push; times out when nothing comes.
    bs = BlockingStack()
    assert bs.pop() is None and bs.pop_wait(timeout=0.1) is None
    got = []
    waiters = [threading.Thread(target=lambda: got.append(bs.pop_wait(timeout=5))) for _ in range(3)]
    for w in waiters:
        w.start()
    time.sleep(0.2)
    assert got == []
    for v in (1, 2, 3):
        bs.push(v)
    for w in waiters:
        w.join(5)
    assert not any(w.is_alive() for w in waiters)
    assert sorted(got) == [1, 2, 3]

    # LIFO and no loss for both thread-safe stacks.
    for cls in (LockStack, CasStack):
        s = cls()
        for i in range(5):
            s.push(i)
        assert [s.pop() for _ in range(6)] == [4, 3, 2, 1, 0, None]
        stress(cls())
    print("stress ok for LockStack and CasStack")

    # ABA with node reuse: thread 1 is paused after reading, thread 2 does
    # pop A, pop B, push A back. Thread 1's CAS still succeeds. It corrupts the stack.
    st = ReusingStack()
    a, b, c = Node("A"), Node("B"), Node("C")
    for n in (c, b, a):
        # Build the stack: A -> B -> C.
        st.push_node(n)
    # Thread 1 reads A and plans head = B, then is paused.
    old, new = st.pop_begin()
    # Thread 2 pops A.
    x1, n1 = st.pop_begin()
    assert st.pop_commit(x1, n1)
    # Thread 2 pops B.
    x2, n2 = st.pop_begin()
    assert st.pop_commit(x2, n2)
    # Thread 2 pushes A back, so the stack is A -> C.
    st.push_node(a)
    assert st.items() == ["A", "C"]
    # Thread 1 resumes. Its CAS succeeds although the stack changed: ABA.
    assert st.pop_commit(old, new) is True
    assert st.items() == ["B", "C"], st.items()
    print("ABA corrupts the stack:", st.items(), "(B was already popped; A was lost)")

    # With a version stamp the same story fails safely.
    st = StampedStack()
    a, b, c = Node("A"), Node("B"), Node("C")
    for n in (c, b, a):
        st.push_node(n)
    old, new, stamp = st.pop_begin()
    assert st.pop_now() is a
    assert st.pop_now() is b
    st.push_node(a)
    assert st.items() == ["A", "C"]
    assert st.pop_commit(old, new, stamp) is False
    assert st.items() == ["A", "C"]
    print("stamped CAS rejects the stale pop:", st.items())
    print("A14 all tests passed")
```

## 8b. Follow-up code: a pop that waits

`BlockingStack` is in the same script (above). It uses one Lock and one Condition. `pop()` keeps its old meaning (`None` when empty). `pop_wait(timeout)` waits in a `while` loop until an item exists, or returns `None` when the time runs out. `push` calls `notify()`, since one new item can feed only one waiter.

## 9. What each lock guards, and why no deadlock or starvation

| Lock | Guards |
|---|---|
| `LockStack._lock` | `_head` and the whole chain reached from it |
| `AtomicRef._lock` | `_value` (the CAS stand-in) |
| `AtomicStampedRef._lock` | `_value` and `_stamp` together |
| `CasStack._retries_lock` | the `retries` counter (test only) |
| `BlockingStack._cond` | `_head`; waiters sleep on it |

**No deadlock.** Each operation takes one lock at a time. `CasStack` calls `get()` and `compare_and_set()` as two separate locked steps, never nested.

**Starvation.** `LockStack`: Python's `Lock` does not promise a fair order, so a thread can wait long. `CasStack`: a thread can retry again and again if others keep winning. This is a real property of CAS loops. A real lock-free stack is "lock-free" (some thread always makes progress), not "wait-free" (every thread finishes in bounded steps). My stand-in has a lock inside, so it has neither guarantee. I state that plainly.

## 10. Dry run

CAS push on an empty stack, two threads T1 and T2 pushing 1 and 2.

| Step | head | What happens |
|---|---|---|
| 1 | None | T1 reads old=None. T2 reads old=None. |
| 2 | N1 | T1 CAS(None -> N1(1)) succeeds. |
| 3 | N1 | T2 CAS(None -> N2(2)) fails: head is N1 now. |
| 4 | N1 | T2 reads old=N1 and builds N2 with next=N1. |
| 5 | N2 | T2 CAS(N1 -> N2) succeeds. Stack: 2 -> 1. |

No push is lost. The failed CAS is what protects us.

## 11. Tests (real output)

The script checks:

1. Single-threaded LIFO, and `pop` on empty gives `None`.
2. `compare_and_set` works: first call wins, second fails.
3. `LockStack` and `CasStack`: LIFO order, then a stress test with 8 threads. Each thread pushes 2000 numbers and pops after every second push. At the end the stack is emptied. Every pushed number is found once, none lost or doubled.
4. `push(None)` raises `ValueError` on all four stacks. `BlockingStack`: three threads wait in `pop_wait`, three pushes wake them, each gets one value; `pop_wait(timeout=0.1)` on an empty stack returns `None`. The stress test also asserts that no thread is still alive after `join`.
5. The ABA demo, step by step, with the stack that reuses nodes. The stale CAS succeeds and the stack ends as `B -> C`.
6. The same story with a version stamp. The stale CAS fails and the stack stays `A -> C`.

Test run:

```text
stress ok for LockStack and CasStack
ABA corrupts the stack: ['B', 'C'] (B was already popped; A was lost)
stamped CAS rejects the stale pop: ['A', 'C']
A14 all tests passed
```

## 12. Complexity

| Operation | Compute | Waiting |
|---|---|---|
| `push`, `pop` (lock) | O(1) | waits for the lock |
| `push`, `pop` (CAS loop) | O(1) per try, O(k) for k failed tries | retries instead of sleeping; in real lock-free code the thread keeps spinning |
| Space | O(N) nodes | |

Keep apart: lock-based waits by sleeping. CAS loops waste CPU by retrying. Under heavy contention, a CAS loop can be slower than a lock.

## 13. How to present in a 45-minute round

| Minutes | What you do |
|---|---|
| 0-4 | Clarify empty-pop result. Say upfront: Python has no real CAS. |
| 4-12 | Linked-node stack, head at the top, O(1). |
| 12-20 | Show the push race and the pop race. |
| 20-26 | `LockStack`. Say what the lock guards. |
| 26-36 | `AtomicRef`, then the CAS loop for push and pop. |
| 36-42 | ABA: draw the three-line story. Show the version stamp fix. |
| 42-45 | Tests and follow-ups. |

## 14. Follow-ups with spoken answers

**Why the head, not the tail?** "At the head, one pointer changes. At the tail I would have to walk the whole list, or keep a second pointer."

**Do `peek` and `size` need the lock?** "Yes. Without it, `peek` can read a node that a `pop` is removing, and a size counter can be stale. Each is a read of shared state that others change."

**Two threads pop the last element. What happens?** "With the lock, one gets it and the other gets `None`. Without it, both can return the same value."

**What is CAS?** "Compare and swap. In one atomic step: if the value is what I expect, replace it and say true. Else do nothing and say false. OSTEP describes it as testing the value first and only then updating."

**Why not use CAS everywhere?** "It is not magic. It has ABA, it can retry forever under contention, and it only fixes one memory word at a time. Many operations need several changes together, and a lock handles that more simply."

**What is ABA?** "The value looks unchanged, but it changed and changed back. CAS cannot tell. For the stack, head is A, then A is popped and pushed again with a different `next`. My CAS puts in the old `next`. That gives a corrupt stack."

**How do I fix ABA?** "A version number next to the pointer. Compare both. Every successful CAS adds one. My demo shows the stale CAS failing. Other fixes: hazard pointers, or do not reuse nodes while a thread may still hold them."

**Memory reclamation.** "In C, when can I free a popped node? Another thread may still read its `next`. That is hard, and ABA is one result. Python's garbage collector removes the worst of it, because a node in use stays alive."

**Memory limits.** "The stack can grow without limit. Add a capacity and return a failure on push, or block, as in [A05](A05-bounded-queue-and-thread-pool.md)."

**Exceptions.** "With `with lock`, the lock is released even if an exception occurs. In the CAS loop, nothing is held between tries."

**The interviewer changes the API: empty pop should raise, or wait.** "I fixed `None` for empty at the start. I do not change that in the middle of the round. For waiting, I add `pop_wait(timeout)` next to `pop`. It uses a Condition and a `while` loop. For raising, I add `pop_or_raise`, or a flag set once at construction. A change of the meaning of an existing method breaks every caller, so I say that first."

**Scale.** "One head is a hot spot. Under high contention use backoff, or a stack per thread plus stealing. `[GUESS]` the interviewer mostly wants ABA and the lock trade-off."

**Shutdown.** "A stack has no worker threads. Join the threads that use it."

## 15. Common mistakes

- Saying the Python CAS here is lock-free.
- Reading `head` twice in the retry loop (once to build, once to compare) so the two reads differ.
- Not retrying after a failed CAS.
- Forgetting to lock `peek` and `size`.
- Letting `None` be a stored value, so a pop cannot tell "empty" from "stored None".
- A stress test that does not check `is_alive()` after `join`. A stuck thread would pass silently.
- `if head:` checks outside the lock, then `pop` inside.
- Thinking the GIL fixes it.
- Describing ABA without the three-step story.

## 16. Say it like this

"First I say that Python has no user-level compare-and-swap. My CAS is a small class with a lock inside, so it is not lock-free. I use it to show the shape of the algorithm.

The stack is linked nodes. The head is the top. Push makes a node that points to the old head and moves the head to it. Pop moves the head to its next. Both are O of 1.

With threads, two pushes can read the same head and one is lost. Two pops can return the same value. The simple fix is one lock around head. I would give that first.

For the CAS version, I read the head, build the change, and try compare-and-set. If it fails, someone else changed it, so I read again and retry.

CAS has a trap called ABA. Head is A. Another thread pops A, pops B, and pushes A back. Head is A again, so my CAS succeeds, but it sets head to B, which was already removed. My test shows this. A version stamp next to the pointer fixes it. The stale CAS then fails."

## 17. Sources and notes

- [OSTEP threads-locks](https://pages.cs.wisc.edu/~remzi/OSTEP/threads-locks.pdf): section "Compare-And-Swap". Opened; I used only the basic idea.
- Pack: bank A14. Handoff: follow-up list (leads only).
- The ABA claims in this file are shown by the demo script above. The sentence about hazard pointers is from general knowledge, not from a source I opened `[GUESS-level: standard technique, not checked here]`.
- Run on Python 3.12.9.
