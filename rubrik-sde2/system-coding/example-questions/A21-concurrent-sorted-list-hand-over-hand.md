# A21: Concurrent sorted linked list, hand-over-hand locking

Family: concurrent data structures. Source: `_review/review-rv-4b.md` (section 6, row "concurrent linked list, hand-over-hand") marks this as a lead from a secondary source: the Python handoff file mentions "concurrent linked lists", and the research pack has no bank row for it. So **the prompt wording below is `[GUESS]`** and I did not open a first-hand report. Level: not rated. Tier: not tiered.

Back to the [questions index](00-index.md). Related: [A03 search, insert, delete exclusion](A03-search-insert-delete-exclusion.md) (a gate with a Condition, instead of per-node locks), [D02 in-memory file system](D02-in-memory-file-system.md) (it uses a two-parent lock order, the same idea as the lock order here), [A04 reader-writer lock](A04-reader-writer-lock.md), lessons [locks](../lessons/2-concurrency/03-locks.md), [lock-based data structures](../lessons/2-concurrency/04-lock-based-data-structures.md), [concurrency bugs and deadlock](../lessons/2-concurrency/07-concurrency-bugs-and-deadlock.md).

## 1. The prompt

> `[GUESS]` Implement a sorted singly linked list of integers with `search(v)`, `insert(v)` and `delete(v)`, safe for many threads. First make it correct with one lock. Then allow several threads to work in different parts of the list at the same time, using one lock per node.

Ask which classes are allowed. I use only `threading.Thread` and `threading.Lock` here. There is no Condition, because nothing waits for a state: threads only wait for a lock.

## 2. What the interviewer tests

| They look at | What a good answer shows |
|---|---|
| Correct baseline | One global lock first, and you say it is correct |
| Lock coupling | Lock the next node **before** you unlock the current one. You can say why |
| Delete | Delete needs two locks (the node before and the node itself) |
| Deadlock | A fixed order: always front to back. You can prove there is no cycle |
| Release | Locks are released in `finally`, even when the code raises |
| Honest speed talk | You say that hand-over-hand is often not faster than one lock |
| Testing | A test that proves two threads work in parallel, and a stress test with an exact answer |

## 3. Clarifying questions to ask (with default answers)

| Question | Default answer I assume |
|---|---|
| Duplicates allowed? | No. It is a set. `insert` returns False if the value exists |
| What do the methods return? | `search`: bool. `insert`: True if added. `delete`: True if removed |
| Sorted ascending? | Yes |
| Many readers and few writers? | Not assumed. Every call takes locks |
| Is a sentinel (dummy first node) allowed? | Yes. It removes the special case for the head |
| Should `to_list` or `size` exist? | `to_list` for tests only |
| Which classes are allowed? | Only Thread and Lock |

## 4. Assumptions (say them out loud)

- Values can be compared with `<` and `==`.
- A node is changed only while its own lock is held. `node.lock` guards `node.next`.
- `[GUESS]` In CPython, setting one attribute is one step. I still keep all writes under the lock, and I do not depend on this.
- No iterator is handed to the caller. A caller could not keep a node pointer safely.

## 5. The API

```python
class HandOverHandList:
    def search(self, v) -> bool
    def insert(self, v) -> bool    # False if already there
    def delete(self, v) -> bool    # False if not found
    def to_list(self) -> list      # for tests
```

## 6. The single-threaded version

**Brute force.** A Python list. For `insert`, append and sort. For `search` and `delete`, use `in` and `remove`. Correct, simple, O(n log n) for insert. It has no nodes, so it cannot be locked per node. It is only a first answer.

**Better.** A sorted singly linked list. Walk until the first node whose value is not smaller than `v`. Remember the node before it (`pred`). Insert links `pred -> new -> curr`. Delete links `pred -> curr.next`. Keep `pred` and `curr` in the walk. This is the shape the locked version needs.

```python
class Node:
    def __init__(self, value, next=None):
        self.value = value
        self.next = next


# Brute force: a plain Python list, sorted again after every insert.
# insert is O(n log n). It is correct, and it is a fine answer to "write it first".
class BruteList:
    def __init__(self):
        self.items = []

    def search(self, v):
        return v in self.items

    def insert(self, v):
        if v in self.items:
            return False
        self.items.append(v)
        self.items.sort()
        return True

    def delete(self, v):
        if v not in self.items:
            return False
        self.items.remove(v)
        return True


# Better: a sorted singly linked list. Walk until the first node >= v.
# insert and delete are one walk, O(n), and one pointer change.
class SortedList:
    def __init__(self):
        self.head = None

    def search(self, v):
        curr = self.head
        while curr is not None and curr.value < v:
            curr = curr.next
        return curr is not None and curr.value == v

    def insert(self, v):
        pred, curr = None, self.head
        while curr is not None and curr.value < v:
            pred, curr = curr, curr.next
        if curr is not None and curr.value == v:
            return False
        node = Node(v, curr)
        if pred is None:
            self.head = node
        else:
            pred.next = node
        return True

    def delete(self, v):
        pred, curr = None, self.head
        while curr is not None and curr.value < v:
            pred, curr = curr, curr.next
        if curr is None or curr.value != v:
            return False
        if pred is None:
            self.head = curr.next
        else:
            pred.next = curr.next
        return True

    def to_list(self):
        out, curr = [], self.head
        while curr is not None:
            out.append(curr.value)
            curr = curr.next
        return out


if __name__ == "__main__":
    for cls in (BruteList, SortedList):
        lst = cls()
        assert [lst.insert(v) for v in [5, 1, 9, 5, 3]] == [True, True, True, False, True]
        assert lst.search(3) and not lst.search(4)
        # Delete the head, the tail, the middle, and a missing value.
        assert lst.delete(1) and lst.delete(9) and lst.delete(3) and not lst.delete(42)
        assert lst.delete(5) and not lst.delete(5)
        assert not lst.search(5)
        print(cls.__name__, "ok")
    s = SortedList()
    for v in [4, 2, 8, 6, 2]:
        s.insert(v)
    print("list:", s.to_list())
    assert s.to_list() == [2, 4, 6, 8]
    print("single-threaded asserts passed")
```

Test run (real output, Python 3.12.9):

```text
BruteList ok
SortedList ok
list: [2, 4, 6, 8]
single-threaded asserts passed
```

## 7. The thought process to make it thread-safe

1. **Level 1: one global lock.** Take the lock at the start of every method, release it at the end. Correct for all cases. Only one thread works at a time. This is the answer to give first, and it is `CoarseList` in the code.
2. **Why one lock may be wasteful.** A thread working at the front of the list blocks a thread working at the back, although they touch different nodes.
3. **Level 2: a lock per node.** `node.lock` guards `node.next`. A first idea is "lock a node, look at it, unlock it, go to the next". That is **wrong**: between the unlock and the next lock, another thread can delete the next node, and you hold a pointer to a node that is not in the list any more.
4. **Hand-over-hand (lock coupling).** Lock the next node first, then unlock the current one. You always hold at least one lock of the path. Like climbing a rope with two hands: one hand always holds before the other lets go.
5. **Insert** needs `pred.next` to change, and it needs to know `curr` does not change. So it holds `pred` and `curr`. **Delete** changes `pred.next` and removes `curr`, so it holds both too. Nobody else can reach `curr` because they would need to pass through `pred` first, and we hold `pred`.
6. **Sentinel.** A dummy first node (`_head`) that is never removed. Every operation starts by locking it. Then even the first real node has a `pred` with a lock, and insert and delete at the front are not special.
7. **Lock order.** Locks are always taken front to back. A thread holds at most two locks, always neighbours, and asks for the later one while it holds the earlier one. No thread asks for an earlier node while it holds a later one. So no cycle can form.
8. **Release.** Both locks are released in `finally`. If `search` raises in the middle of the walk (for example a bad comparison), the walk code releases what it holds and re-raises. The test checks that no lock leaks.
9. The GIL does not make "read `next`, then change `next`" atomic. This is why we lock.

Why there is no overtaking: a thread behind another thread must lock the node that the first thread holds. It waits. Threads move through the list like cars in one lane. Fast ones cannot pass a slow one, and that is a downside (a slow thread at the front blocks all that follow).

```mermaid
sequenceDiagram
    participant T as Thread
    participant P as pred (locked)
    participant C as curr
    T->>P: hold lock
    T->>C: lock curr (while holding pred)
    Note over T: step: curr.value < v
    T->>P: unlock pred
    Note over T: pred = curr, curr = curr.next
    T->>C: lock new curr (while holding new pred)
```

## 8. The thread-safe code

```python
import random
import threading
import time


class Node:
    def __init__(self, value, next=None):
        self.value = value
        self.next = next
        # Used only by HandOverHandList. It guards `next` of this node (and `value` for a moment).
        self.lock = threading.Lock()


# Version 1: one global lock. _lock guards the whole chain: head, every next pointer.
class CoarseList:
    def __init__(self):
        self.head = None
        self._lock = threading.Lock()
        # Test hook, called while the lock is held, once per visited node.
        self.hook = None

    def _walk(self, v):
        pred, curr = None, self.head
        while curr is not None and curr.value < v:
            if self.hook:
                self.hook(curr.value)
            pred, curr = curr, curr.next
        return pred, curr

    def search(self, v):
        with self._lock:
            _, curr = self._walk(v)
            return curr is not None and curr.value == v

    def insert(self, v):
        with self._lock:
            pred, curr = self._walk(v)
            if curr is not None and curr.value == v:
                return False
            node = Node(v, curr)
            if pred is None:
                self.head = node
            else:
                pred.next = node
            return True

    def delete(self, v):
        with self._lock:
            pred, curr = self._walk(v)
            if curr is None or curr.value != v:
                return False
            if pred is None:
                self.head = curr.next
            else:
                pred.next = curr.next
            return True

    def to_list(self):
        with self._lock:
            out, curr = [], self.head
            while curr is not None:
                out.append(curr.value)
                curr = curr.next
            return out


# Version 2: hand-over-hand (lock coupling).
# A sentinel node `_head` is always there and never removed, so "the first real node" has a
# predecessor, and every operation can start by locking _head.
# Lock rule: node.lock guards node.next. To read or change node.next you hold node.lock.
# Walk rule: lock the NEXT node first, and only then unlock the CURRENT one.
# Order rule: locks are always taken from the front of the list to the back, never backwards.
class HandOverHandList:
    def __init__(self):
        self._head = Node(None)
        # Test hook, called while two locks are held, once per step of the walk.
        self.hook = None

    def _find(self, v):
        # Returns (pred, curr) with BOTH locked (curr may be None, then only pred is locked).
        # pred is the last node with value < v (or the sentinel). curr is the first node with value >= v.
        pred = self._head
        pred.lock.acquire()
        curr = pred.next
        if curr is not None:
            curr.lock.acquire()
        try:
            while curr is not None and curr.value < v:
                if self.hook:
                    self.hook(curr.value)
                # Hand over: we hold pred and curr. Free pred, step on, lock the new curr.
                pred.lock.release()
                pred = curr
                curr = curr.next
                if curr is not None:
                    curr.lock.acquire()
        except BaseException:
            # A hook or a comparison failed. Do not leave locks held.
            self._unlock(pred, curr)
            raise
        return pred, curr

    @staticmethod
    def _unlock(pred, curr):
        if curr is not None:
            curr.lock.release()
        pred.lock.release()

    def search(self, v):
        pred, curr = self._find(v)
        try:
            return curr is not None and curr.value == v
        finally:
            self._unlock(pred, curr)

    def insert(self, v):
        pred, curr = self._find(v)
        try:
            if curr is not None and curr.value == v:
                return False
            # We hold pred.lock, which guards pred.next. Build the node fully, then link it.
            pred.next = Node(v, curr)
            return True
        finally:
            self._unlock(pred, curr)

    def delete(self, v):
        pred, curr = self._find(v)
        try:
            if curr is None or curr.value != v:
                return False
            # We hold pred and curr. Nobody else can reach curr, because they would have to pass pred.
            pred.next = curr.next
            return True
        finally:
            self._unlock(pred, curr)

    def to_list(self):
        # Walk with hand-over-hand too, so it is safe while others write.
        out = []
        pred = self._head
        pred.lock.acquire()
        try:
            while True:
                curr = pred.next
                if curr is None:
                    return out
                curr.lock.acquire()
                pred.lock.release()
                pred = curr
                out.append(curr.value)
        finally:
            pred.lock.release()


# ---------------- tests ----------------

def run_threads(fns):
    threads = [threading.Thread(target=f) for f in fns]
    for t in threads:
        t.start()
    for t in threads:
        t.join()


def test_basic(cls):
    lst = cls()
    assert [lst.insert(v) for v in [5, 1, 9, 5, 3]] == [True, True, True, False, True]
    assert lst.to_list() == [1, 3, 5, 9]
    assert lst.search(3) and not lst.search(4) and not lst.search(100)
    assert lst.delete(1) and lst.delete(9) and lst.delete(3) and not lst.delete(42)
    assert lst.to_list() == [5]
    assert lst.delete(5) and lst.to_list() == []
    assert not lst.delete(5) and not lst.search(5)
    print(cls.__name__, "basic ok")


def test_parallel_ordering(cls, expect_parallel):
    # Thread A walks to value 50 and then PAUSES, still holding its locks.
    # Thread B inserts 1 (near the front). Thread C inserts 70 (behind A).
    lst = cls()
    for v in range(0, 100, 10):
        lst.insert(v)
    paused = threading.Lock()
    paused.acquire()
    reached = threading.Lock()
    reached.acquire()
    done = {}

    def hook_a(value):
        if value == 40 and threading.current_thread().name == "A":
            reached.release()
            # Wait here while holding the list's locks.
            with paused:
                pass

    lst.hook = hook_a

    def a():
        done["A"] = lst.search(50)

    def b():
        done["B"] = lst.insert(1)

    def c():
        done["C"] = lst.insert(70 + 1)

    ta = threading.Thread(target=a, name="A")
    ta.start()
    # Wait until A is paused inside the walk.
    reached.acquire()
    tb = threading.Thread(target=b, name="B")
    tc = threading.Thread(target=c, name="C")
    tb.start()
    tc.start()
    tb.join(0.3)
    tc.join(0.3)
    b_finished = not tb.is_alive()
    c_finished = not tc.is_alive()
    paused.release()
    for t in (ta, tb, tc):
        t.join()
    assert done == {"A": True, "B": True, "C": True}
    assert lst.to_list() == sorted(list(range(0, 100, 10)) + [1, 71])
    print(cls.__name__, ": while A is paused at 40, B (front) finished =", b_finished,
          ", C (behind A) finished =", c_finished)
    assert b_finished == expect_parallel
    # C is behind A in the list, so it can never pass A. It must wait in both versions.
    assert not c_finished


def test_stress_disjoint(cls):
    # Thread i only touches keys k with k % 8 == i, so each thread knows the exact right answer
    # for its own keys. The nodes of different threads sit next to each other in the list.
    lst = cls()
    models = [set() for _ in range(8)]
    bad = []

    def worker(i):
        rng = random.Random(i)
        mine = models[i]
        for _ in range(1500):
            k = rng.randrange(0, 60) * 8 + i
            op = rng.choice("ids")
            if op == "i":
                if lst.insert(k) != (k not in mine):
                    bad.append(("insert", k))
                mine.add(k)
            elif op == "d":
                if lst.delete(k) != (k in mine):
                    bad.append(("delete", k))
                mine.discard(k)
            else:
                if lst.search(k) != (k in mine):
                    bad.append(("search", k))

    run_threads([lambda i=i: worker(i) for i in range(8)])
    expected = sorted(set().union(*models))
    got = lst.to_list()
    assert not bad, bad[:5]
    assert got == expected
    assert got == sorted(set(got))
    print(cls.__name__, "stress disjoint ok: final size", len(got))


def test_stress_shared(cls):
    # Every thread inserts the same 100 keys. Exactly one insert per key may win. Same for delete.
    lst = cls()
    wins = [0] * 8

    def ins(i):
        for k in range(100):
            if lst.insert(k):
                wins[i] += 1

    run_threads([lambda i=i: ins(i) for i in range(8)])
    assert sum(wins) == 100
    assert lst.to_list() == list(range(100))
    wins = [0] * 8

    def dele(i):
        for k in range(100):
            if lst.delete(k):
                wins[i] += 1

    run_threads([lambda i=i: dele(i) for i in range(8)])
    assert sum(wins) == 100
    assert lst.to_list() == []
    print(cls.__name__, "stress shared ok: 100 inserts won, 100 deletes won")


def test_exception_releases_locks():
    lst = HandOverHandList()
    for v in range(5):
        lst.insert(v)

    def boom(value):
        raise RuntimeError("hook failed")

    lst.hook = boom
    try:
        lst.search(3)
        assert False
    except RuntimeError:
        pass
    lst.hook = None
    # If a lock had leaked, this would hang. The alarm in the run command would catch that.
    assert lst.search(3)
    assert lst.to_list() == [0, 1, 2, 3, 4]
    print("exception inside the walk leaves no lock held")


def bench(cls, n_threads=4, size=500, ops=500):
    lst = cls()
    for v in range(0, size * 2, 2):
        lst.insert(v)

    def worker(i):
        rng = random.Random(i)
        for _ in range(ops):
            lst.search(rng.randrange(size * 2))

    start = time.monotonic()
    run_threads([lambda i=i: worker(i) for i in range(n_threads)])
    return time.monotonic() - start


def test_no_leaked_threads():
    assert threading.active_count() == 1
    print("no leaked threads")


if __name__ == "__main__":
    for c in (CoarseList, HandOverHandList):
        test_basic(c)
    test_parallel_ordering(CoarseList, expect_parallel=False)
    test_parallel_ordering(HandOverHandList, expect_parallel=True)
    for c in (CoarseList, HandOverHandList):
        test_stress_disjoint(c)
        test_stress_shared(c)
    test_exception_releases_locks()
    t1 = bench(CoarseList)
    t2 = bench(HandOverHandList)
    print("search benchmark, 4 threads x 500 searches, 500 nodes: coarse %.3f s, hand-over-hand %.3f s" % (t1, t2))
    test_no_leaked_threads()
    print("A21 all asserts passed")
```

## 9. What each lock guards, and why no deadlock or starvation

| Thing | Guarded by | Why |
|---|---|---|
| `CoarseList.head` and every `next` | `CoarseList._lock` | One lock for the whole chain |
| `node.next` of one node (`HandOverHandList`) | `node.lock` | Changing the link of a node needs that node's lock |
| `value` of a node | Not changed after creation | It is written once in the constructor |
| The sentinel `_head` | Its own lock, never removed | Gives the first real node a `pred` |

**No deadlock.** Locks are taken in list order only. Insert and delete never reorder nodes, so "later in the list" is a fixed order for the life of a node. A thread holds a lock `L` and waits for a lock `M` only when `M` is the next node after `L`. A cycle would need a thread to wait for an earlier node, and that never happens. This is the same idea as the lock order in [D02](D02-in-memory-file-system.md) (a fixed order for two parents).

**Could a node be deleted while another thread waits for its lock?** The waiting thread must hold `pred` of that node to be waiting for it. The deleter holds `pred` too. Two threads cannot both hold `pred`. So no.

**Starvation.** `threading.Lock` is not FIFO, so a thread may wait a long time in theory. Each critical section is short (one step of the walk), so in practice the wait is short. If the interviewer asks for strict fairness, I would add a ticket lock per node, and I would say it costs more.

**Compare with [A03](A03-search-insert-delete-exclusion.md).** A03 uses one gate (a Lock with a Condition) that lets searches and inserts run together, and a delete runs alone. This file uses a lock per node instead. A03 needs waiting rules and has the starvation question. A21 has no waiting rules, but lock overhead on every node.

## 10. Dry run

List: sentinel -> 10 -> 20 -> 30. Thread A runs `search(30)`. Thread B runs `delete(10)`.

| Step | Event | Locks held |
|---|---|---|
| 1 | A locks sentinel, locks 10 | A: sentinel, 10 |
| 2 | B wants the sentinel, waits | B: none |
| 3 | A: 10 < 30, so unlock sentinel, step to 10 -> lock 20 | A: 10, 20 |
| 4 | B takes the sentinel, then wants 10, waits (A holds it) | B: sentinel |
| 5 | A: 20 < 30, unlock 10, step to 20 -> lock 30 | A: 20, 30 |
| 6 | B takes 10 (now free) | B: sentinel, 10 |
| 7 | A: 30 is not < 30, stops. Answer True. Unlocks 30 and 20 | A: none |
| 8 | B: value is 10, `sentinel.next = 10.next` (so it points to 20). Unlocks 10 and the sentinel | B: none |

B was one step behind A the whole time and did not pass it. The list is now sentinel -> 20 -> 30.

## 11. Tests

What the tests do:
- **Basic:** the same asserts for both lists: insert order, duplicates, search, delete head, tail, middle and a missing value.
- **Parallel proof (ordering):** thread A walks to value 40 and pauses there, holding its locks. Thread B inserts 1 (front). Thread C inserts 71 (behind A). With the global lock B cannot finish. With hand-over-hand B finishes while A is paused. In both lists C cannot finish, because it is behind A. Then A resumes and all three finish.
- **Stress, disjoint keys:** 8 threads, 1500 random operations each. Thread `i` only touches keys with `k % 8 == i`, so it knows the exact right answer for every call. The nodes of different threads are neighbours in the list. At the end the list must equal the union of all models, sorted, with no duplicates.
- **Stress, shared keys:** all 8 threads insert the same 100 keys. Exactly 100 inserts must win in total. Then all 8 delete the same 100 keys. Exactly 100 deletes must win.
- **Exception:** a hook raises in the middle of the walk. Afterwards the list must still work (no lock is left held). A leaked lock would hang the test, and the run's time limit would stop it.
- **Benchmark (printed, not asserted):** 4 threads, 500 searches each, 500 nodes.

Test run (real output, Python 3.12.9, run with a 90 second limit; I ran it 10 times, all 10 passed):

```text
CoarseList basic ok
HandOverHandList basic ok
CoarseList : while A is paused at 40, B (front) finished = False , C (behind A) finished = False
HandOverHandList : while A is paused at 40, B (front) finished = True , C (behind A) finished = False
CoarseList stress disjoint ok: final size 258
CoarseList stress shared ok: 100 inserts won, 100 deletes won
HandOverHandList stress disjoint ok: final size 258
HandOverHandList stress shared ok: 100 inserts won, 100 deletes won
exception inside the walk leaves no lock held
search benchmark, 4 threads x 500 searches, 500 nodes: coarse 0.013 s, hand-over-hand 0.042 s
no leaked threads
A21 all asserts passed
```

Over my 10 runs, the benchmark printed `coarse` between 0.012 and 0.013 s and `hand-over-hand` between 0.039 and 0.057 s. The hand-over-hand list was 3 to 4 times slower in every run.

## 12. Time and space complexity

| Part | Compute | Waiting |
|---|---|---|
| `search`, `insert`, `delete` (both lists) | O(n) steps to walk, O(1) to change a link | Coarse: waits for every other call. Hand-over-hand: waits only for a thread ahead of it in the same part of the list |
| Locks taken, coarse | 1 per call | |
| Locks taken, hand-over-hand | about n + 1 acquire and release pairs per call (two lock operations per step) | |
| Space | O(n) nodes. Hand-over-hand adds one Lock object per node | |

Compute and waiting are separate. Hand-over-hand cuts waiting in theory but adds compute (2 lock operations per node). The benchmark above shows the extra compute wins in Python.

## 13. How to present it in a 45-minute round

| Minute | What to do |
|---|---|
| 0-5 | Read the prompt back. Ask the clarifying questions. Ask which classes are allowed |
| 5-12 | Write the single-threaded sorted list (with `pred` and `curr`) |
| 12-17 | Add one global lock. Say "correct, but one thread at a time". Run a quick test |
| 17-22 | Say why "lock, look, unlock, next" is wrong. Say hand-over-hand. Draw the sentinel |
| 22-33 | Write `_find`, then `search`, `insert`, `delete` with `finally` |
| 33-37 | Dry run the 8 steps above. Say the lock order argument |
| 37-43 | Tests: the pause test, the disjoint-key stress test, the shared-key stress test |
| 43-45 | State complexity. Say honestly that one lock is often as fast, and cite OSTEP |

If time is short, stop after the global lock and describe hand-over-hand in words with the dry run. That is better than a half-finished lock-per-node version.

## 14. Follow-ups, with spoken answers

**Q: Is hand-over-hand faster than one lock?**
"Often not. OSTEP, in the chapter on lock-based data structures, says that in practice it is hard to make this faster than one simple lock, because taking and releasing a lock for every node on the walk costs a lot, even with big lists and many threads. It suggests a hybrid, where you take a new lock only every few nodes. My own benchmark agrees: the version with one lock was 3 to 4 times faster here, and Python threads do not run Python code in parallel anyway, so there is even less to win. It can help when each step is slow, for example when a node is on disk or when the work at a node is long." (Source: OSTEP chapter 29, `threads-locks-usage.pdf`, which I opened and read. The "slow work at a node" case is my own reasoning `[GUESS]`.)

**Q: What would be better than hand-over-hand?**
"If most calls are searches, a reader-writer lock on the whole list, as in [A04](A04-reader-writer-lock.md). Or a different structure: a hash table with a lock per bucket, or a skip list. Or an optimistic list: walk without locks, lock the two nodes, check that they are still linked, and retry if not. I know the optimistic idea from general reading and did not code it here `[GUESS]`."

**Q: Why does hand-over-hand not deadlock?**
"Every thread takes locks in list order, front to back, and holds at most two neighbours. A cycle would need a thread that waits for an earlier node while holding a later one. That never happens."

**Q: Scale?**
"The walk is O(n). For a big set I would use a balanced tree or a hash table with striped locks. A sorted linked list is the right tool for a few hundred items or for teaching."

**Q: Memory limits?**
"One `Lock` per node costs memory, around tens of bytes in CPython `[GUESS]`, more than the value itself. A shared lock per group of 16 nodes is the hybrid, with a bit less parallelism."

**Q: Exceptions?**
"Every method releases its locks in `finally`. The walk itself catches any error, releases what it holds, and re-raises. My test raises inside the walk and then uses the list again."

**Q: Timeouts?**
"`Lock.acquire(timeout=...)` returns False on timeout. Then the thread must release what it holds and report failure or retry from the start. I would add it only if asked."

**Q: Shutdown?**
"There are no threads in the list itself. The caller owns its threads and joins them. If the list were closed, I would set a flag under the sentinel lock and make each call check it first."

**Q: Fairness?**
"A slow thread at the front makes all threads behind it wait, and nobody passes. That is fair in order, but it makes a convoy. Python's `Lock` does not promise FIFO among waiters on the same node. I would say this and not claim more."

## 15. Common mistakes

| Mistake | What goes wrong |
|---|---|
| Unlock the current node before locking the next | Another thread can delete the next node. You hold a stale pointer |
| Delete with only `curr` locked | Another thread can insert after `pred` or change `pred.next` while you unlink |
| No sentinel, special cases for the head | Races on the `head` pointer, which no node lock guards |
| Locks not released on an exception | The list hangs forever |
| Locking nodes in a different order in `delete` | Possible deadlock. Use one order: front to back |
| Claiming hand-over-hand is always faster | OSTEP says it often is not. Interviewers know this |
| Iterating without locks in `to_list` or `size` | Torn view, or a crash on a removed node |
| "The GIL makes it safe" | Walk and relink are many steps |
| Forgetting that `delete` can remove the last node (`curr.next` is None) | `pred.next = None` is right. A crash means you forgot the None case |

## 16. "Say it like this"

"First I ask: no duplicates, return True or False, only Thread and Lock allowed?

I start simple. A sorted singly linked list, with a walk that keeps pred and curr. Then the safe version with one global lock. It is correct, but one thread works at a time, even if two threads work at opposite ends of the list.

To allow more, I put a lock in each node. The lock guards the node's next pointer. If I lock a node, read next, and unlock, another thread can delete the next node before I lock it. So I use hand-over-hand: I lock the next node first, and only then unlock the current one. Like climbing a rope. I always hold at least one lock of my path.

I use a dummy first node that is never removed, so every call starts by locking it, and the front of the list is not a special case. Insert and delete hold pred and curr. Nobody can reach curr without passing pred, and I hold pred, so the unlink is safe.

There is no deadlock because every thread takes locks front to back, and holds only two neighbours. A cycle would need someone to wait for an earlier node while holding a later one. I release in finally.

I want to be honest about speed. OSTEP says that in practice this is hard to make faster than one simple lock, because every node costs two lock operations. In my own test the one-lock list was about three times faster. I would use it when the work at each node is slow, or I would choose a different structure.

For tests, I pause one thread in the middle of the list, and show that another thread at the front finishes, and one behind it does not. Then I run eight threads, where each owns its own keys, so I know the exact answer."

---

Sources used: OSTEP chapter 29, "Lock-based Concurrent Data Structures" (`threads-locks-usage.pdf`, downloaded from pages.cs.wisc.edu and read): the section on scaling linked lists (hand-over-hand, the remark that it is hard to make it faster than one lock, and the hybrid idea) and homework question 4 ("when does a hand-over-hand list work better"); `_review/review-rv-4b.md` section 6 (the lead). The optimistic list and the "slow work at a node" case are from general knowledge and reasoning `[GUESS]`.
