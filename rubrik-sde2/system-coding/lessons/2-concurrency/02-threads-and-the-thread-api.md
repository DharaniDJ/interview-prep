# 02. Threads and the thread API

**OSTEP chapters:** 26 [Concurrency and Threads](https://pages.cs.wisc.edu/~remzi/OSTEP/threads-intro.pdf) (thread creation, why it gets worse, the need for atomicity), 27 [Interlude: Thread API](https://pages.cs.wisc.edu/~remzi/OSTEP/threads-api.pdf) (code: [threads-api](https://github.com/remzi-arpacidusseau/ostep-code/tree/master/threads-api), simulators: [threads-api homework](https://github.com/remzi-arpacidusseau/ostep-homework/tree/master/threads-api)).
**Prev:** [01-processes-vs-threads](01-processes-vs-threads.md) | **Next:** [03-locks](03-locks.md)

## 1. The idea in plain words

You need only five thread actions:

| Action | C (pthreads) | Python 3.12 |
|---|---|---|
| Create and start | `pthread_create` | `t = threading.Thread(target=f, args=(...)); t.start()` |
| Wait for it to finish | `pthread_join` | `t.join()` (or `t.join(timeout)`) |
| Lock / unlock | `pthread_mutex_lock/unlock` | `with lock:` |
| Wait for a condition | `pthread_cond_wait` | `cond.wait()` inside `while` |
| Wake waiters | `pthread_cond_signal/broadcast` | `cond.notify()` / `cond.notify_all()` |

Two facts decide most bugs:

1. After `start()`, the OS decides which thread runs first. The order is not under your control. OSTEP shows that printing "A" and "B" from two threads can come in either order.
2. `join()` is your only built-in way to know a thread is finished and its writes are visible.

## 2. Real-life analogy

Starting a thread is like sending a delivery driver out. You do not know the order in which drivers come back. `join` is "I stand at the door until driver 3 is back". A driver cannot hand you a parcel by shouting; he leaves it in a box he alone fills, and you open the box after he is back.

## 3. Diagram

```mermaid
sequenceDiagram
    participant Main
    participant T1
    participant T2
    Main->>T1: start()
    Main->>T2: start()
    Note over T1,T2: order of running is up to the OS
    T1-->>Main: finished
    T2-->>Main: finished
    Main->>Main: join(T1), join(T2), then read results
```

## 4. The OSTEP C idea in a few lines

```c
pthread_t p;
int rc = pthread_create(&p, NULL, mythread, "A");  // start
pthread_join(p, NULL);                              // wait
```

OSTEP ch 27 also shows how to pass arguments and get a return value. The book warns against returning a pointer to a variable on the thread's own stack: after the thread ends, that stack is gone. In Python you do not have that problem, but you still need a safe place for results (see below).

OSTEP's advice list for the thread API (my short version):

- Keep it simple. Keep thread interaction simple.
- Initialize locks and condition variables before use.
- Check return codes (in Python: exceptions).
- Be careful what you pass to threads and what you return.
- Each thread has its own stack, so share data through the heap or globals, with locking.
- Always use condition variables to signal between threads; do not spin on a flag.
- Read the manual pages.

## 5. Worked example: results and errors

A thread cannot `return` a value to `join()`. Two safe patterns:

| Pattern | Who writes | Who reads | Needs lock? |
|---|---|---|---|
| One slot per thread (`results[i]`) | thread `i` only | main, after `join` | No: each slot has one writer and the reader waits for `join`. |
| A `Future`-like box | the worker | any thread | Yes, built from `Condition` (see lesson [10](10-building-primitives-from-scratch.md)). |

If a thread raises an exception, Python prints a traceback and only that thread dies. The main thread keeps running and may not know. So catch and store errors yourself.

File: `create_join.py`

```python
import threading


# Python version of pthread_create / pthread_join with arguments and a return value.
# A thread cannot "return" a value to join(), so we give each thread its own slot.
def run_workers(inputs):
    # results[i] is written only by worker i, and read only after join(): no lock needed
    results = [None] * len(inputs)

    def work(i, x):
        results[i] = x * x

    threads = [threading.Thread(target=work, args=(i, x)) for i, x in enumerate(inputs)]
    for t in threads:
        t.start()
    # join = wait for me. Every thread we start, we join.
    for t in threads:
        t.join()
    return results


if __name__ == "__main__":
    assert run_workers([1, 2, 3, 4]) == [1, 4, 9, 16]
    assert run_workers([]) == []
    t = threading.Thread(target=lambda: None)
    assert not t.is_alive()
    t.start(); t.join()
    # after join the thread is finished
    assert not t.is_alive()
    print("ok")
```

Test run (`python3 create_join.py`, Python 3.12.9, exit code 0):

```text
ok
```

File: `thread_errors.py`

```python
import threading


# An uncaught exception in a thread does NOT stop the main thread.
# It prints a traceback and the thread dies. So capture errors yourself.
class Worker(threading.Thread):
    def __init__(self, fn):
        super().__init__()
        self._fn = fn
        # result and error are written by this thread, read by the caller after join()
        self.result = None
        self.error = None

    def run(self):
        try:
            self.result = self._fn()
        except BaseException as e:
            self.error = e

    def get(self):
        # call after join(); re-raise the worker's error in the caller
        if self.error is not None:
            raise self.error
        return self.result


def boom():
    raise ValueError("bad input")


if __name__ == "__main__":
    ok = Worker(lambda: 7)
    bad = Worker(boom)
    ok.start(); bad.start()
    ok.join(); bad.join()
    assert ok.get() == 7
    try:
        bad.get()
        raise AssertionError("should have raised")
    except ValueError as e:
        assert str(e) == "bad input"
    # join(timeout) returns after the timeout; check is_alive() to see if it finished
    slow = threading.Thread(target=lambda: None)
    slow.start()
    slow.join(timeout=5)
    assert not slow.is_alive()
    print("ok")
```

Test run (`python3 thread_errors.py`, Python 3.12.9, exit code 0):

```text
ok
```

### Join without `join`: a done flag with a Condition

OSTEP ch 30 (join with a condition variable) uses a `done` flag plus a lock and a condition. The flag matters: if the child finishes *before* the parent waits, the signal would be lost. The flag remembers it. Details in lesson [05](05-condition-variables.md).

File: `join_with_cv.py`

```python
import threading


# OSTEP ch 26/30 "wait for the child": the parent waits until a done flag is True.
# The Condition's lock guards "done". Wait in a while loop, never an if.
class Done:
    def __init__(self):
        self._cond = threading.Condition()
        self._done = False

    def set_done(self):
        with self._cond:
            self._done = True
            self._cond.notify_all()

    def wait_done(self):
        with self._cond:
            while not self._done:
                self._cond.wait()


if __name__ == "__main__":
    d = Done()
    log = []

    def child():
        log.append("child")
        d.set_done()

    t = threading.Thread(target=child)
    t.start()
    d.wait_done()
    log.append("parent")
    t.join()
    # the parent always logs after the child, even if the child ran first
    assert log == ["child", "parent"]
    # signal-before-wait still works because the flag remembers it
    d2 = Done(); d2.set_done(); d2.wait_done()
    print("ok")
```

Test run (`python3 join_with_cv.py`, Python 3.12.9, exit code 0):

```text
ok
```

## 6. Common mistakes

| Mistake | Fix |
|---|---|
| `t.run()` instead of `t.start()` | `run()` just calls the function in the current thread. |
| Forgetting `join` | Join every thread you start, also on error paths. |
| `Thread(target=f(3))` | That calls `f(3)` now. Use `target=f, args=(3,)`. |
| Late-binding lambda in a loop: `lambda: work(i)` | All threads see the final `i`. Use `args=(i,)` or `lambda i=i: ...`. |
| Letting a thread die silently | Catch exceptions inside the thread and store them. |
| Daemon threads for work that must finish | A daemon thread is killed when the main thread exits. Use normal threads and join. |
| `time.sleep(1)` to "wait for" a thread | Sleep is a guess. Use `join` or a condition. |

## 7. How it shows up in the interview

**Question files:** [A08-submit-work-block-until-complete](../../example-questions/A08-submit-work-block-until-complete.md), [A07-web-crawler-multithreaded](../../example-questions/A07-web-crawler-multithreaded.md), [E02-debug-buggy-concurrent-code](../../example-questions/E02-debug-buggy-concurrent-code.md). Behavioral: [22-your-multithreading-experience](../../../behavioral/22-your-multithreading-experience.md).

### OA-style MCQs

**Q1.** `t = Thread(target=work, args=(1,)); t.start(); t.start()` does what?
A) runs twice  B) raises `RuntimeError`  C) restarts the thread  D) nothing
**Answer: B.** A thread can be started only once.

**Q2.** Three threads each do `print("A")`, `print("B")`, `print("C")` after start. Which statement is true?
A) outputs of different threads always interleave in start order  B) the order is not guaranteed  C) the last started runs first  D) join fixes the order of printing
**Answer: B.**

**Q3.** An uncaught exception inside a worker thread:
A) crashes the program  B) is re-raised by `join()`  C) ends that thread, main continues  D) is ignored with no message
**Answer: C.** (A traceback is printed, but `join()` does not re-raise it.)

**Q4.** Which code starts the work in a new thread?
A) `Thread(target=f(1)).start()`  B) `Thread(target=f, args=(1,)).run()`  C) `Thread(target=f, args=(1,)).start()`  D) `Thread(f, 1).start()`
**Answer: C.**

**Q5.** Why is `results[i] = x` from thread `i` safe without a lock, if main reads only after `join`?
A) the GIL  B) one writer per slot, and `join` orders the read after the write  C) lists are immutable  D) it is not safe
**Answer: B.**

### Likely follow-ups

- "How do you get a return value from a thread?" (slot, or Future; then show lesson 10 Future)
- "How would you stop a thread?" Python has no safe kill. Use a shared flag guarded by a lock or condition and let the thread exit on its own. See lesson [12](12-thread-pools-and-shutdown.md).
- "What if the thread is blocked and never checks the flag?" Wait with a timeout, or wake it with `notify_all`.
- "Can you log uncaught thread errors in one place?" Yes: set `threading.excepthook`. The [threading docs](https://docs.python.org/3.12/library/threading.html) say it controls how uncaught exceptions from `Thread.run()` are handled. Catching and storing the error in the worker (above) is still the better way when the caller needs the result.
- "What happens to a daemon thread when main exits?" It is stopped at once, without finishing. Use normal threads and join them for work that must finish.
- "How do you wait with a limit?" `t.join(timeout)`, then check `t.is_alive()`. A timed-out join is not a success: the thread may still run.

## 8. Say it like this

> "I start each worker with `threading.Thread(target=..., args=...)` and keep the list. After starting all of them I join all of them, so I know they are done and their writes are visible. A thread cannot return a value, so each worker writes to its own slot, or to a Future I build with a Condition. Exceptions inside a thread do not reach main, so the worker catches them and stores them. I never use sleep to wait for a thread."
