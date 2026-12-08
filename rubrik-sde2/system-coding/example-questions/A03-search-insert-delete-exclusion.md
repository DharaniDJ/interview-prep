# A03: Search, insert, delete with exclusion

Family: exclusion and reader-writer. Language: Python 3.12. Listed as A3 in the pack's System Coding bank (section 4). The difficulty column in the extracted pack text is out of order, so I do not state a difficulty.

Related files: [A04 reader-writer lock](A04-reader-writer-lock.md) is the same idea with two modes. [A09](A09-shared-playground-one-team.md) and [A10](A10-resource-allocation-facility.md) use the same "wait in a queue so nobody starves" trick. Lesson on locks and condition variables: [03-locks](../lessons/2-concurrency/03-locks.md), [05-condition-variables](../lessons/2-concurrency/05-condition-variables.md), [04-lock-based-data-structures](../lessons/2-concurrency/04-lock-based-data-structures.md).

## 1. The prompt

> You have a shared list. Three kinds of threads use it.
> - **Searchers** only read. Many searchers can run at the same time.
> - **Inserters** add an item at the end. Only one inserter can run at a time. Inserters can run while searchers run.
> - **Deleters** remove an item. Only one deleter can run at a time. A deleter blocks everyone: no searcher, no inserter, and no other deleter may run with it.
>
> Then: do it for a singly linked list. Then: make sure deleters do not starve.

This is how the pack describes A3: "searches concurrent; one insert at a time (searches allowed); one delete at a time, blocking both. Singly-linked-list variant." The pack says the prompts rotate, so learn the primitive, not the words. The "delete starvation" part is my reading of the usual follow-up, not a quote from a report. [GUESS]

The pack says in its notes that exact prompts are candidate-reported and may be reconstructed. I could not check the original reports.

## 2. What the interviewer tests

| They watch for | Why it matters |
|---|---|
| Can you write the rules as three yes/no checks? | Shows you turn words into a state machine. |
| One lock plus a Condition, wait in a `while` loop | The basic pattern. An `if` is a bug. |
| Release with `try/finally` | A crash must not freeze the list. |
| Do you notice the linked list needs a safe order of writes? | A searcher reads while an inserter writes. |
| Do you see delete can starve? | Shows you think about fairness. |
| Do you test with threads and not only by reading code? | They run your code. |

## 3. Clarifying questions to ask (with default answers)

| Question | Default I will use |
|---|---|
| Which classes may I use? (`threading.Lock`, `Condition`, `queue`, `Semaphore`?) | Only `Thread`, `Lock`, `Condition`. I will say it out loud. |
| Does `insert` add at the end or in sorted order? | At the end (tail). Duplicates are rejected, so it works as a set. |
| What do `search` and `delete` return? | `True` if found, else `False`. |
| Can a thread do search and then insert while holding the first lock? | No. Each call is one operation. |
| Is the GIL enough? | No. The GIL does not make multi-step updates atomic. I will still lock. |
| Must deleters be fair? | Yes at first answer: a waiting delete must not wait forever. I will ask what the interviewer prefers. |
| How big? | A few thousand items, tens of threads. |

## 4. Assumptions

- Values can be compared with `==`.
- Inserts are one at a time, so they never race with each other.
- Python objects: setting one attribute (`node.next = x`) is a single step. I rely on writing the new node's pointer last, after the node is complete.
- In CPython, one attribute store is one step under the GIL. The new node is complete before it is linked, so a reader sees either the old state or a full node. I would say in the interview: "in another language I would need a memory barrier here". (Checked by my stress runs, not by a source.)
- `insert` returns `False` for a duplicate. `delete` returns `False` for a missing value. The prompt does not say this; I chose it and I say so.

## 5. The API

```python
class ConcurrentList:
    def search(self, value) -> bool: ...   # many at once
    def insert(self, value) -> bool: ...   # one at a time, with searches. False if already there.
    def delete(self, value) -> bool: ...   # alone. False if not found.
```

Under it sits a small gate with six calls: `begin_search/end_search`, `begin_insert/end_insert`, `begin_delete/end_delete`.

## 6. The single-threaded version

**Brute force.** One list, one `for` loop for each operation. No locks. This is correct for one thread. Add one global lock around every call and it is also thread-safe. But then two searches cannot run together. That wastes the main point of the question.

**Better.** Keep the real data structure (a singly linked list with `head` and `tail`), and write the three operations first with no threads at all. Then add the gate.

```python
# Single-threaded version: a singly linked list used as a set.
class Node:
    # One list cell: a value and a pointer to the next cell.
    def __init__(self, value):
        self.value = value
        self.next = None


class SinglyList:
    def __init__(self):
        # head is the first node; tail is the last node (None when empty).
        self.head = None
        self.tail = None

    # search: walk from head until we find the value. O(n).
    def search(self, value):
        node = self.head
        while node is not None:
            if node.value == value:
                return True
            node = node.next
        return False

    # insert: add at the tail if the value is not there. O(n) for the check.
    def insert(self, value):
        if self.search(value):
            return False
        node = Node(value)
        if self.tail is None:
            self.head = node
        else:
            # Link the finished node last, so a reader never sees a half-built node.
            self.tail.next = node
        self.tail = node
        return True

    # delete: unlink the node. O(n) to find it.
    def delete(self, value):
        prev, node = None, self.head
        while node is not None:
            if node.value == value:
                if prev is None:
                    self.head = node.next
                else:
                    prev.next = node.next
                if node is self.tail:
                    self.tail = prev
                return True
            prev, node = node, node.next
        return False

    def to_list(self):
        out, node = [], self.head
        while node is not None:
            out.append(node.value)
            node = node.next
        return out


if __name__ == "__main__":
    lst = SinglyList()
    assert lst.insert(1) and lst.insert(2) and lst.insert(3)
    assert not lst.insert(2)
    assert lst.search(2) and not lst.search(9)
    assert lst.delete(2) and not lst.delete(2)
    assert lst.delete(3) and lst.insert(4)
    assert lst.delete(1)
    assert lst.to_list() == [4]
    assert lst.delete(4) and lst.to_list() == [] and lst.head is None and lst.tail is None
    print("single-threaded list: all asserts passed")
```

Test run:

```text
single-threaded list: all asserts passed
```

## 7. The thought process to make it thread-safe

1. Write the rules as a table. Which pairs may run together?

| | search | insert | delete |
|---|---|---|---|
| **search** | yes | yes | no |
| **insert** | yes | no | no |
| **delete** | no | no | no |

2. Turn the table into state: `searchers` (a count), `inserting` (a flag), `deleting` (a flag).
3. A new search may start if `deleting` is false. A new insert may start if `deleting` and `inserting` are both false. A delete may start if all three are idle (`searchers == 0`).
4. If a check is false, the thread waits on a Condition. When something ends, call `notify_all()`. Every waiter re-checks its own rule in a `while` loop.
5. Now the linked list. A searcher walks `node.next` while an inserter links a new node. Safe order: build the node fully, then do one write `tail.next = node`. A searcher sees either "no next" or a complete node.
6. A deleter changes pointers in the middle of the list. That is only safe if nobody else is walking. The gate gives the deleter the list alone.
7. Starvation. A steady stream of searches keeps `searchers > 0`, so a delete never starts. Fix: count `waiting_deleters`. While it is above 0, new searches and new inserts wait. The ones already inside finish. Then the delete runs.

```mermaid
stateDiagram-v2
    [*] --> Idle
    Idle --> Searching: begin_search (count+1)
    Searching --> Searching: more searches
    Searching --> Idle: last end_search
    Idle --> Inserting: begin_insert
    Searching --> SearchingAndInserting: begin_insert
    SearchingAndInserting --> Searching: end_insert
    Inserting --> Idle: end_insert
    Idle --> Deleting: begin_delete (only from Idle)
    Deleting --> Idle: end_delete
```

## 8. The thread-safe code

```python
import threading
import time


class Node:
    # One list cell: a value and a pointer to the next cell.
    def __init__(self, value):
        self.value = value
        self.next = None


class SearchInsertDeleteGate:
    """Three-mode gate.
    search: many at once.   insert: one at a time, with searches.
    delete: alone, blocks searches, inserts and other deletes.
    """

    def __init__(self, delete_first=True):
        # One lock guards every counter below. Condition waits on it.
        self._cond = threading.Condition(threading.Lock())
        # How many searches are running right now.
        self._searchers = 0
        # True while one insert is running.
        self._inserting = False
        # True while one delete is running.
        self._deleting = False
        # How many deletes are waiting (used for the starvation fix).
        self._waiting_deleters = 0
        # If True, a waiting delete stops new searches and inserts from starting.
        self._delete_first = delete_first

    # Can a new search start? Not while a delete runs, or (fix) waits.
    def _search_ok(self):
        if self._deleting:
            return False
        return not (self._delete_first and self._waiting_deleters > 0)

    # Can a new insert start? Only one insert at a time, and not during a delete.
    def _insert_ok(self):
        if self._deleting or self._inserting:
            return False
        return not (self._delete_first and self._waiting_deleters > 0)

    # A delete needs the list to itself.
    def _delete_ok(self):
        return not (self._deleting or self._inserting or self._searchers > 0)

    def begin_search(self):
        with self._cond:
            while not self._search_ok():
                self._cond.wait()
            self._searchers += 1

    def end_search(self):
        with self._cond:
            if self._searchers == 0:
                raise RuntimeError("end_search without begin_search")
            self._searchers -= 1
            if self._searchers == 0:
                self._cond.notify_all()

    def begin_insert(self):
        with self._cond:
            while not self._insert_ok():
                self._cond.wait()
            self._inserting = True

    def end_insert(self):
        with self._cond:
            if not self._inserting:
                raise RuntimeError("end_insert without begin_insert")
            self._inserting = False
            self._cond.notify_all()

    def begin_delete(self):
        with self._cond:
            self._waiting_deleters += 1
            try:
                while not self._delete_ok():
                    self._cond.wait()
            finally:
                self._waiting_deleters -= 1
            self._deleting = True

    def end_delete(self):
        with self._cond:
            if not self._deleting:
                raise RuntimeError("end_delete without begin_delete")
            self._deleting = False
            self._cond.notify_all()

    # Test helper: how many deletes are waiting right now.
    def waiting_deleters(self):
        with self._cond:
            return self._waiting_deleters


class ConcurrentList:
    def __init__(self, delete_first=True):
        self._gate = SearchInsertDeleteGate(delete_first)
        self._head = None
        self._tail = None

    # Walk the list. Safe while one insert runs: the new node is linked last.
    def _find(self, value):
        node = self._head
        while node is not None:
            if node.value == value:
                return True
            node = node.next
        return False

    def search(self, value):
        self._gate.begin_search()
        try:
            return self._find(value)
        finally:
            self._gate.end_search()

    def insert(self, value):
        self._gate.begin_insert()
        try:
            if self._find(value):
                return False
            node = Node(value)
            if self._tail is None:
                self._head = node
            else:
                # Publish the finished node with one pointer write.
                self._tail.next = node
            self._tail = node
            return True
        finally:
            self._gate.end_insert()

    def delete(self, value):
        self._gate.begin_delete()
        try:
            prev, node = None, self._head
            while node is not None:
                if node.value == value:
                    if prev is None:
                        self._head = node.next
                    else:
                        prev.next = node.next
                    if node is self._tail:
                        self._tail = prev
                    return True
                prev, node = node, node.next
            return False
        finally:
            self._gate.end_delete()

    # Only call when no other thread is using the list (tests).
    def to_list(self):
        out, node = [], self._head
        while node is not None:
            out.append(node.value)
            node = node.next
        return out


# ---------------- tests ----------------
def wait_until(pred, timeout=5.0):
    # Poll a real state (not a guess) until it is true.
    end = time.monotonic() + timeout
    while not pred():
        assert time.monotonic() < end, "timed out waiting for state"
        time.sleep(0.001)


def test_ordering_rules():
    g = SearchInsertDeleteGate()
    # Two searches can run together.
    g.begin_search(); g.begin_search()
    # An insert can join the searches.
    g.begin_insert()
    # A delete must wait: run it in a thread and check it has not started.
    started = []

    def deleter():
        g.begin_delete()
        started.append(1)
        g.end_delete()

    t = threading.Thread(target=deleter)
    t.start()
    wait_until(lambda: g.waiting_deleters() == 1)
    assert started == []
    # With a delete waiting, a NEW search must also wait (starvation fix).
    got = []

    def late_search():
        g.begin_search()
        got.append(1)
        g.end_search()

    t2 = threading.Thread(target=late_search)
    t2.start()
    time.sleep(0.05)
    assert got == [] and started == []
    g.end_search(); g.end_search(); g.end_insert()
    t.join(5); t2.join(5)
    assert started == [1] and got == [1]
    assert not t.is_alive() and not t2.is_alive()
    print("ordering rules ok")


def run_ordering_scenario(delete_first):
    """Same steps every time: 2 searches and 1 insert inside, a delete waits,
    then one NEW search arrives. Returns what the new search did while the
    delete was still waiting."""
    g = SearchInsertDeleteGate(delete_first=delete_first)
    g.begin_search(); g.begin_search(); g.begin_insert()
    started = []
    got = []

    def deleter():
        g.begin_delete()
        started.append(1)
        g.end_delete()

    def late_search():
        g.begin_search()
        got.append(1)
        g.end_search()

    t = threading.Thread(target=deleter)
    t.start()
    # Wait for the REAL state: the delete is registered as waiting.
    wait_until(lambda: g.waiting_deleters() == 1)
    t2 = threading.Thread(target=late_search)
    t2.start()
    if delete_first:
        # Rule on: the late search must stay out. Give it time to (wrongly) enter.
        time.sleep(0.05)
        late_entered = bool(got)
        assert started == []
    else:
        # Rule off: the late search enters at once (poll the real result).
        wait_until(lambda: got)
        late_entered = True
        assert started == []
    g.end_search(); g.end_search(); g.end_insert()
    t.join(5); t2.join(5)
    assert not t.is_alive() and not t2.is_alive()
    assert started == [1] and got == [1]
    return late_entered


def test_rule_matters():
    # Deterministic proof, same result in every run: the rule changes the outcome.
    with_rule = run_ordering_scenario(True)
    without_rule = run_ordering_scenario(False)
    assert with_rule is False, "rule on: a new search must wait behind the delete"
    assert without_rule is True, "rule off: a new search slips in ahead of the delete"
    print("delete_first=True : late search entered while delete waited ->", with_rule)
    print("delete_first=False: late search entered while delete waited ->", without_rule)


def test_errors():
    g = SearchInsertDeleteGate()
    for fn in (g.end_search, g.end_insert, g.end_delete):
        try:
            fn()
            raise AssertionError("expected RuntimeError")
        except RuntimeError:
            pass
    print("release-without-begin errors ok")


# Smoke test only: it does not prove the delete-first rule (see test_rule_matters).
def test_stress(delete_first):
    lst = ConcurrentList(delete_first)
    # The checker has its own lock. It records what is inside the gate now.
    chk = threading.Lock()
    state = {"s": 0, "i": 0, "d": 0, "max_s": 0, "bad": 0}
    gate = lst._gate

    def enter(kind):
        with chk:
            state[kind] += 1
            if kind == "s":
                state["max_s"] = max(state["max_s"], state["s"])
            # Rules: delete alone; at most one insert; no delete with others.
            if state["d"] > 1 or state["i"] > 1:
                state["bad"] += 1
            if state["d"] == 1 and (state["s"] or state["i"]):
                state["bad"] += 1

    def leave(kind):
        with chk:
            state[kind] -= 1

    # Wrap the gate calls so the checker sees the real critical section.
    def wrap(kind, begin_name, end_name):
        real_begin, real_end = getattr(gate, begin_name), getattr(gate, end_name)

        def begin():
            real_begin()
            enter(kind)
            # Stay inside a little, so other threads have time to overlap.
            time.sleep(0.002)

        def end():
            leave(kind)
            real_end()

        setattr(gate, begin_name, begin)
        setattr(gate, end_name, end)

    wrap("s", "begin_search", "end_search")
    wrap("i", "begin_insert", "end_insert")
    wrap("d", "begin_delete", "end_delete")

    N = 8
    keys = 40
    errors = []

    def worker(wid):
        try:
            for r in range(30):
                k = (wid * 7 + r) % keys
                lst.insert(k)
                for _ in range(3):
                    lst.search(k)
                if r % 3 == 0:
                    lst.delete(k)
        except Exception as ex:
            errors.append(ex)

    ts = [threading.Thread(target=worker, args=(i,)) for i in range(N)]
    for t in ts: t.start()
    for t in ts: t.join(60)
    assert all(not t.is_alive() for t in ts), "deadlock"
    assert not errors, errors
    assert state["bad"] == 0, state
    assert state["max_s"] > 1, "searches never ran together"
    vals = lst.to_list()
    assert len(vals) == len(set(vals)), "duplicate in list"
    print("stress ok (delete_first=%s): max parallel searches=%d, bad=%d, final size=%d"
          % (delete_first, state["max_s"], state["bad"], len(vals)))


# Smoke test only: it can pass by luck with the rule off. test_rule_matters is the proof.
def test_delete_not_starved():
    lst = ConcurrentList(delete_first=True)
    lst.insert(1)
    stop = []
    done = []

    def reader():
        while not stop:
            lst.search(1)

    rs = [threading.Thread(target=reader) for _ in range(6)]
    for t in rs: t.start()
    time.sleep(0.05)
    d = threading.Thread(target=lambda: (lst.delete(1), done.append(1)))
    d.start()
    d.join(5)
    stop.append(1)
    for t in rs: t.join(5)
    assert done == [1], "delete starved by a stream of searches"
    assert all(not t.is_alive() for t in rs)
    print("delete finished while 6 threads kept searching")


if __name__ == "__main__":
    test_errors()
    test_ordering_rules()
    test_rule_matters()
    test_stress(True)
    test_stress(False)
    test_delete_not_starved()
    # Basic single-thread behavior of ConcurrentList.
    c = ConcurrentList()
    assert c.insert("a") and c.insert("b") and not c.insert("a")
    assert c.search("b") and c.delete("a") and not c.search("a")
    assert c.to_list() == ["b"]
    print("all asserts passed")
```

## 9. What each lock guards, and why no deadlock or starvation

| Thing | Guarded by | Why |
|---|---|---|
| `_searchers`, `_inserting`, `_deleting`, `_waiting_deleters` | `_cond` (one Lock inside a Condition) | All four are read and changed together in short steps. |
| The list nodes (`head`, `tail`, `next`) | The gate rules, not a lock | Searchers only read. One inserter appends with one pointer write. A deleter is alone. |

**No deadlock.** There is one lock and a thread never takes it while holding another. The lock is held only for a few lines (never while searching the list). No thread waits for something that only a waiting thread can release: `begin_*` waits only for threads that are already inside, and those threads finish by themselves and call `end_*` in `finally`.

**Why `while` and not `if`.** A thread can wake up and the rule may be false again (another thread took the slot first). The `while` re-checks.

**Starvation.**
- Without the fix, a delete can wait forever if searches keep overlapping. This is the same problem as reader preference in a reader-writer lock (OSTEP section 31.5 says readers can starve writers in the simple lock).
- With `delete_first=True`, a waiting delete stops new searches and inserts. Searches already running finish, then the delete runs. The wait for a delete is limited by the work already inside.
- The price: a steady stream of deletes can now starve searches. If the interviewer asks for full fairness, use a FIFO ticket queue like the one in [A09](A09-shared-playground-one-team.md).

## 10. Dry run

Start: list is empty, gate idle. Threads: S1, S2 (searches), I1 (insert), D1 (delete).

| Step | Event | State after |
|---|---|---|
| 1 | S1 `begin_search` | searchers=1 |
| 2 | S2 `begin_search` | searchers=2 (two searches together) |
| 3 | I1 `begin_insert` | inserting=True (allowed, searches are running) |
| 4 | D1 `begin_delete` | waiting_deleters=1. `_delete_ok` is false, so D1 waits. |
| 5 | S3 `begin_search` arrives | `_search_ok` is false because a delete waits (the fix). S3 waits. |
| 6 | I1 `end_insert` | inserting=False, notify_all |
| 7 | S1, S2 `end_search` | searchers=0, notify_all |
| 8 | D1 wakes, rule true | deleting=True, waiting_deleters=0 |
| 9 | D1 `end_delete` | deleting=False, notify_all. S3 now starts. |

This is exactly what `test_ordering_rules` checks.

## 11. Tests

What the tests do:
- **Ordering:** two searches and an insert run together; a delete waits; a new search waits behind the waiting delete.
- **Errors:** `end_search` without `begin_search` raises `RuntimeError`.
- **Stress:** 8 threads run insert, 3 searches, and sometimes delete, for 30 rounds each. Each call stays inside for 2 ms so threads overlap. A separate checker lock counts who is inside and flags any bad overlap. I run it with the fix on and off.
- **Starvation:** 6 threads search in a loop. A delete must still finish.
- **Edge cases:** duplicate insert, delete missing value, delete the head, delete the tail.

I wait for a state with `wait_until` (polling a real state under the lock) and not with a bare `sleep`, because a sleep does not prove a thread has reached the wait.

Test run (real output, Python 3.12.9, 60 second limit, 10 of 10 runs passed):

```text
release-without-begin errors ok
ordering rules ok
delete_first=True : late search entered while delete waited -> False
delete_first=False: late search entered while delete waited -> True
stress ok (delete_first=True): max parallel searches=5, bad=0, final size=29
stress ok (delete_first=False): max parallel searches=3, bad=0, final size=27
delete finished while 6 threads kept searching
all asserts passed
```

The exact numbers (parallel searches, final size) change from run to run because thread timing changes. The asserts do not.

**Proof that the delete-first rule matters.** `test_rule_matters` runs the same steps twice: two searches and an insert inside, a delete waiting, then one new search arrives. With the rule on, the new search stays out. With the rule off, it gets in ahead of the delete. The two results are different in every run, because the test waits for the real state (the delete is registered as waiting) and does not depend on luck. The stress tests (`test_stress`, `test_delete_not_starved`) are smoke tests only: with the rule off, the starvation test can still pass by luck, so they do not prove the rule.

Break test: I changed `_search_ok` to ignore waiting deletes. `test_ordering_rules` failed at `assert got == [] and started == []` (the late search entered). See the fix log for the full list.

## 12. Time and space complexity

| Part | Compute | Waiting |
|---|---|---|
| `search` | O(n) walk | Waits while a delete runs or waits. |
| `insert` | O(n) (the duplicate check). O(1) if duplicates are allowed. | Waits for another insert or a delete. |
| `delete` | O(n) to find the node, O(1) to unlink | Waits for all running searches and inserts. Unbounded if they never stop (so the fix matters). |
| Gate calls | O(1) | Part of the waiting above. |
| Space | O(n) for the nodes, O(1) for the gate | |

Compute time and waiting time are separate. A delete's compute is short; its waiting can be long.

## 13. How to present it in a 45-minute round

| Minute | What to do |
|---|---|
| 0-5 | Read the prompt back. Ask the clarifying questions. Ask which classes are allowed. Write the 3x3 table. |
| 5-10 | Write the single-threaded linked list. Say "brute force is one global lock, but then searches cannot overlap". |
| 10-15 | Say the plan: one Lock + Condition, three states, `while` waits. |
| 15-30 | Write the gate and `ConcurrentList`. Say what each lock guards as you write. |
| 30-35 | Dry run the 9 steps above. |
| 35-42 | Write 2-3 tests: ordering, stress with N threads, edge cases. Run them. |
| 42-45 | State complexity. Offer the starvation fix and the hand-over-hand follow-up. |

If time is short, write the version with a delete counter first, then add `waiting_deleters` in the last 5 minutes and say so.

## 14. Follow-ups, with spoken answers

**Q: A delete never runs. Why?**
"Searches keep arriving, so the search count never reaches zero. I add a waiting-deleter count. While it is above zero, new searches and inserts wait. Then the delete gets its turn."

**Q: Now deletes starve searches. What next?**
"Use a FIFO queue of tickets. Each request gets a ticket when it arrives. A request can start only if it is allowed with the running ones and no earlier ticket of an incompatible kind is waiting. I do the same in the playground question." The code is the `FairGate` in section 14A below.

**Q: Can you allow more concurrency than one big gate?**
"Yes. Hand-over-hand locking: one lock per node. A thread locks the next node before it unlocks the current one. Many threads can work in different parts of the list. It is harder to write. I would only do it if the interviewer asks." The full code is in [A21](A21-concurrent-sorted-list-hand-over-hand.md). I do not copy it here.

**Q: Scale?**
"Search is O(n), so a long list is the first problem. I would use a hash table or a tree, and many shards, each with its own gate."

**Q: Memory limits?**
"The gate uses a few integers. The list uses memory per item. I would cap the list size and make `insert` return an error when full."

**Q: What if a thread throws inside search?**
"The `finally` calls `end_search`, so the count goes back down. If I forgot `finally`, the count stays above zero and every delete waits forever."

**Q: Timeouts?**
"I add a deadline with `time.monotonic()`. `Condition.wait(timeout)` returns when time is up. The thread must then remove itself from the waiting-deleter count and `notify_all`, because others may be waiting behind it. I show this in [A04](A04-reader-writer-lock.md)."

**Q: Shutdown?**
"I add a `closed` flag. `begin_*` raises when closed. `close()` sets it and `notify_all`. The caller joins its threads."

## 14A. The fair version: FairGate (no one starves)

The delete-first gate fixes delete starvation, but a steady stream of deletes can now starve searches. `FairGate` fixes both with a queue of tickets in arrival order.

Rule: a request may start only if it is compatible with everything that is running **and** with every earlier ticket that is still waiting.

| | search | insert | delete |
|---|---|---|---|
| **search** | together | together | no |
| **insert** | together | no | no |
| **delete** | no | no | no |

What each lock guards: one Condition lock guards `_running` (a count per kind) and `_queue`. No second lock, so no deadlock. Every wait is in a `while` loop. Tickets are objects, not lists, so `deque.remove` removes the right one (same trap as [A09](A09-shared-playground-one-team.md)).

Cost: a search that arrives behind a waiting delete waits, even if other searches are running. Throughput is lower than the delete-first gate for read-heavy loads. That is the price of fairness.

```python
import threading
import time
from collections import deque


class _Ticket:
    # One waiting request. A class, not a list: deque.remove uses ==, and two
    # equal lists would remove the wrong waiter. Objects compare by identity.
    def __init__(self, kind):
        # kind is "S" (search), "I" (insert) or "D" (delete).
        self.kind = kind


class FairGate:
    """Same rules as the 3-mode gate, but strictly in arrival order.

    search with search: yes.  search with insert: yes.  insert with insert: no.
    delete with anything: no.
    A request may start only if it is compatible with everything running AND
    with every earlier ticket still waiting. So nobody can be overtaken forever.

    One Condition lock guards: _running, _queue.
    """

    # Which pairs may run together.
    _OK = {("S", "S"), ("S", "I"), ("I", "S")}

    def __init__(self):
        self._cond = threading.Condition(threading.Lock())
        # How many of each kind are running now.
        self._running = {"S": 0, "I": 0, "D": 0}
        # Waiting tickets, oldest first.
        self._queue = deque()

    # Is kind `a` compatible with kind `b`?
    def _compatible(self, a, b):
        return (a, b) in self._OK

    def _can_start(self, t):
        # Compatible with everything running.
        for kind, n in self._running.items():
            if n and not self._compatible(t.kind, kind):
                return False
        # Compatible with every earlier waiting ticket.
        for e in self._queue:
            if e is t:
                return True
            if not self._compatible(t.kind, e.kind):
                return False
        return False

    def _begin(self, kind):
        with self._cond:
            t = _Ticket(kind)
            self._queue.append(t)
            try:
                while not self._can_start(t):
                    self._cond.wait()
                self._running[kind] += 1
            finally:
                self._queue.remove(t)
                # Leaving the queue may free the tickets behind us.
                self._cond.notify_all()

    def _end(self, kind):
        with self._cond:
            if self._running[kind] == 0:
                raise RuntimeError("end without begin")
            self._running[kind] -= 1
            self._cond.notify_all()

    def begin_search(self): self._begin("S")
    def end_search(self): self._end("S")
    def begin_insert(self): self._begin("I")
    def end_insert(self): self._end("I")
    def begin_delete(self): self._begin("D")
    def end_delete(self): self._end("D")

    # Test helper: number of waiting tickets.
    def waiting(self):
        with self._cond:
            return len(self._queue)

    def running(self):
        with self._cond:
            return dict(self._running)


# ---------------- tests ----------------
def wait_until(pred, timeout=5.0, msg="timed out waiting for state"):
    end = time.monotonic() + timeout
    while not pred():
        assert time.monotonic() < end, msg
        time.sleep(0.001)


def run(fn):
    t = threading.Thread(target=fn)
    t.start()
    return t


def queue_one(g, fn):
    # Start a thread and wait until its ticket is really in the queue.
    n = g.waiting()
    t = run(fn)
    wait_until(lambda: g.waiting() == n + 1, 1.0,
               "request never waited: it was let in ahead of the queue")
    return t


def test_order():
    g = FairGate()
    log = []
    # S1 runs. Then D waits. Then S2 arrives behind D. S2 must NOT pass D.
    g.begin_search()

    def deleter():
        g.begin_delete()
        log.append("D")
        g.end_delete()

    def searcher():
        g.begin_search()
        log.append("S2")
        g.end_search()
    td = queue_one(g, deleter)
    ts = queue_one(g, searcher)
    time.sleep(0.05)
    assert log == [], log
    g.end_search()
    td.join(5); ts.join(5)
    assert not td.is_alive() and not ts.is_alive()
    assert log == ["D", "S2"], log
    print("fair order (S1 running, D waits, S2 arrives):", log)


def test_searches_ahead_of_delete_run_together():
    g = FairGate()
    # Search and insert are compatible, so they run together.
    g.begin_insert()
    g.begin_search(); g.begin_search()
    assert g.running() == {"S": 2, "I": 1, "D": 0}
    # A second insert waits (inserts are one at a time).
    got = []
    t = queue_one(g, lambda: (g.begin_insert(), got.append(1), g.end_insert()))
    assert got == []
    g.end_search(); g.end_search(); g.end_insert()
    t.join(5)
    assert got == [1] and not t.is_alive()


def test_delete_stream_cannot_starve_search():
    # A delete runs; a search waits; MORE deletes queue up after the search.
    # The search must run before them (the delete-first gate would starve it).
    g = FairGate()
    log = []
    g.begin_delete()

    def search():
        g.begin_search()
        log.append("S")
        g.end_search()

    def delete(name):
        g.begin_delete()
        log.append(name)
        g.end_delete()
    ts = queue_one(g, search)
    tds = [queue_one(g, lambda i=i: delete("D%d" % i)) for i in (1, 2, 3)]
    g.end_delete()
    for t in [ts] + tds:
        t.join(5)
        assert not t.is_alive()
    assert log[0] == "S", log
    assert sorted(log[1:]) == ["D1", "D2", "D3"]
    print("search ran before the later deletes:", log)


def test_stress():
    g = FairGate()
    chk = threading.Lock()
    st = {"S": 0, "I": 0, "D": 0, "bad": 0, "max_s": 0}

    def work(kind, b, e):
        for _ in range(20):
            b()
            with chk:
                st[kind] += 1
                if kind == "S":
                    st["max_s"] = max(st["max_s"], st["S"])
                if st["I"] > 1 or st["D"] > 1 or (st["D"] and (st["S"] or st["I"])):
                    st["bad"] += 1
            time.sleep(0.001)
            with chk:
                st[kind] -= 1
            e()
    ts = []
    for i in range(12):
        kind = "SSID"[i % 4]
        b, e = {"S": (g.begin_search, g.end_search),
                "I": (g.begin_insert, g.end_insert),
                "D": (g.begin_delete, g.end_delete)}[kind]
        ts.append(run(lambda k=kind, b=b, e=e: work(k, b, e)))
    for t in ts:
        t.join(60)
    assert all(not t.is_alive() for t in ts), "deadlock"
    assert st["bad"] == 0 and st["max_s"] > 1, st
    assert g.running() == {"S": 0, "I": 0, "D": 0} and g.waiting() == 0
    print("fair stress ok: 12 threads, max parallel searches=%d, bad=%d" % (st["max_s"], st["bad"]))


def test_errors():
    g = FairGate()
    try:
        g.end_delete()
        raise AssertionError("expected RuntimeError")
    except RuntimeError:
        pass


if __name__ == "__main__":
    test_errors()
    test_order()
    test_searches_ahead_of_delete_run_together()
    test_delete_stream_cannot_starve_search()
    test_stress()
    print("all asserts passed")
```

Test run:

```text
fair order (S1 running, D waits, S2 arrives): ['D', 'S2']
search ran before the later deletes: ['S', 'D1', 'D2', 'D3']
fair stress ok: 12 threads, max parallel searches=2, bad=0
all asserts passed
```

What the tests guard:

| Test | Rule it guards |
|---|---|
| `test_order` | A search that arrives after a waiting delete cannot pass it. |
| `test_delete_stream_cannot_starve_search` | A search that waits before three deletes runs before them. |
| `test_searches_ahead_of_delete_run_together` | Search and insert still run together, and a second insert waits. |
| `test_stress` | 12 threads, a checker lock, no bad overlap. |

Break test: I deleted the "compatible with every earlier waiting ticket" loop in `_can_start`. `test_order` failed with "request never waited: it was let in ahead of the queue". With the loop back, 10 of 10 runs pass.

## 15. Common mistakes

| Mistake | What goes wrong |
|---|---|
| `if` instead of `while` around `wait` | A woken thread runs with a false rule. |
| `notify` instead of `notify_all` | Wakes one thread that may not be able to run. Others stay asleep. |
| Missing `finally` | One exception freezes the list. |
| Holding the gate lock while walking the list | No parallel searches. The gate becomes one big lock. |
| Linking the new node before it is complete | A searcher sees a half-built node. |
| Forgetting that delete changes `tail` | The next insert writes to a removed node. |
| Not decrementing `waiting_deleters` on error | Searches wait forever. |
| Saying "the GIL makes it safe" | Multi-step updates are not atomic. |
| Calling `search` inside a `search` with this gate | If a delete starts waiting between the two calls, the inner search waits for the delete, and the delete waits for the outer search. Deadlock. One call, one operation. |

## 16. "Say it like this"

"Let me say the rules. Many searches at once. One insert at a time, and inserts can run with searches. One delete at a time, and a delete runs alone.

First I ask which classes I may use. I will use a Lock and a Condition.

The simple solution is one global lock. It is correct, but two searches cannot overlap. So I keep three pieces of state: a search count, an insert flag and a delete flag. Each begin call waits in a while loop until its rule is true. Each end call updates the state and calls notify_all.

For the linked list, an insert builds the new node first and then links it with one pointer write. So a search never sees a half-built node. A delete changes pointers in the middle, so it needs the list alone. The gate gives it that.

A delete can starve if searches never stop. I count waiting deletes. If one is waiting, new searches and inserts wait. The running ones finish, and the delete runs.

There is one lock, I hold it for only a few lines, and I never take a second lock, so there is no deadlock. I release in finally.

The GIL does not make this safe, because each operation has many steps. Let me write the code, then test it with eight threads."

---

Sources used: the pack (SDE2 Interview Prep Resources, section 4 row A3 and section 11 practice specs); the Python handoff file (a lead only: it mentions "search and insertion concurrency while deletion is exclusive; coarse versus fine-grained locks"); OSTEP chapter 31 (threads-sema.pdf), section 31.5 on reader-writer locks and starvation; OSTEP chapter 30 (threads-cv.pdf) on the `while` loop around `wait`.
