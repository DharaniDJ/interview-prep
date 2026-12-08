# T10. Design Circular Queue

> Tier 3 breadth question. LeetCode 622, "Design Circular Queue". Number and title checked against the doocs/leetcode GitHub folder `0622.Design Circular Queue` and its problem text.
> The pack's system-coding version (two queues in one array) is [A16](../../system-coding/example-questions/A16-two-queues-one-array.md). Related lesson: [stacks, queues, deques](../lessons/07-stacks-queues-deques-monotonic.md). Back to [index](00-index.md).

## 1. The prompt (my words)

Build a queue with a fixed size `k`, using your own array (not the built-in queue). Methods: `enQueue(v)`, `deQueue()`, `Front()`, `Rear()`, `isEmpty()`, `isFull()`. `enQueue` and `deQueue` return true or false. `Front` and `Rear` return `-1` when the queue is empty. In my Python code the names are `en_queue`, `de_queue`, `front`, `rear`.

## 2. What the interviewer tests

- Do you wrap indexes with `%`?
- Do you tell "empty" from "full"?
- Do you avoid `O(n)` shifting?

## 3. Clarifying questions

| Question | Default answer I assume |
|---|---|
| What happens when full? | `en_queue` returns False. It does not overwrite. |
| Overwrite-on-full version? | Not here. See the follow-ups and A16. |
| Can values be negative? | In LeetCode 622 values are `0 <= value <= 1000`, so `-1` is a safe empty signal. If values could be negative, I would raise an error or return a tuple. |
| Thread-safe? | No. |

## 4. Assumptions

- `k >= 1`.

## 5. Brute force

Use a Python list, append at the back, `pop(0)` at the front.

```python
class CircularQueueList:
    def __init__(self, k: int):
        self.k = k
        self.items: list[int] = []

    def en_queue(self, v: int) -> bool:
        if len(self.items) == self.k:
            return False
        self.items.append(v)
        return True

    def de_queue(self) -> bool:
        if not self.items:
            return False
        # pop(0) shifts every item left: O(n). This is the cost we want to remove.
        self.items.pop(0)
        return True

    def front(self) -> int:
        return self.items[0] if self.items else -1

    def rear(self) -> int:
        return self.items[-1] if self.items else -1

    def is_empty(self) -> bool:
        return not self.items

    def is_full(self) -> bool:
        return len(self.items) == self.k


if __name__ == "__main__":
    q = CircularQueueList(3)
    assert [q.en_queue(1), q.en_queue(2), q.en_queue(3), q.en_queue(4)] == [True, True, True, False]
    assert q.rear() == 3 and q.is_full()
    assert q.de_queue() and q.en_queue(4) and q.rear() == 4
    print("list ok", q.items)
```

Test run:

```text
list ok [2, 3, 4]
```

Complexity: `en_queue` `O(1)`, `de_queue` `O(n)` because `pop(0)` shifts every item. Space `O(k)`.

## 6. Thought process

1. Never move items. Move two numbers instead: `head` (index of the front) and `size` (how many items).
2. The back slot is `(head + size) % k`.
3. `de_queue`: `head = (head + 1) % k` and `size -= 1`.
4. Empty means `size == 0`. Full means `size == k`. Keeping `size` removes the old problem where `head == tail` could mean both.
5. `rear` is at `(head + size - 1) % k`.

Picture: a round clock with `k` hours. A hand points at the front. Items fill the hours clockwise. When the hand moves, the old hour is free for the back to reuse.

```text
k = 3, after enQueue(1,2,3), deQueue, enQueue(4):

 index:   0   1   2
 buf  : [ 4 | 2 | 3 ]      head = 1, size = 3
 order:   queue is 2, 3, 4 (front first)
```

## 7. Optimal code

```python
import random
from collections import deque


class MyCircularQueue:
    def __init__(self, k: int):
        # Fixed array of k slots. No resizing, ever.
        self.buf = [0] * k
        self.k = k
        # head = index of the front item. size = number of items stored.
        self.head = 0
        self.size = 0

    def en_queue(self, v: int) -> bool:
        if self.size == self.k:
            return False
        # Tail slot = head + size, wrapped with modulo.
        self.buf[(self.head + self.size) % self.k] = v
        self.size += 1
        return True

    def de_queue(self) -> bool:
        if self.size == 0:
            return False
        # Move head forward; the old slot is simply reused later.
        self.head = (self.head + 1) % self.k
        self.size -= 1
        return True

    def front(self) -> int:
        return -1 if self.size == 0 else self.buf[self.head]

    def rear(self) -> int:
        return -1 if self.size == 0 else self.buf[(self.head + self.size - 1) % self.k]

    def is_empty(self) -> bool:
        return self.size == 0

    def is_full(self) -> bool:
        return self.size == self.k


if __name__ == "__main__":
    q = MyCircularQueue(3)
    assert [q.en_queue(1), q.en_queue(2), q.en_queue(3), q.en_queue(4)] == [True, True, True, False]
    assert q.rear() == 3 and q.is_full()
    assert q.de_queue() and q.en_queue(4) and q.rear() == 4 and q.front() == 2
    e = MyCircularQueue(1)
    assert e.front() == -1 and e.rear() == -1 and not e.de_queue() and e.is_empty()
    assert e.en_queue(9) and e.is_full() and not e.en_queue(8) and e.de_queue() and e.is_empty()
    random.seed(10)
    for _ in range(200):
        k = random.randint(1, 5)
        a, d = MyCircularQueue(k), deque()
        for _ in range(60):
            r = random.random()
            if r < 0.5:
                v = random.randint(0, 9)
                ok = len(d) < k
                if ok:
                    d.append(v)
                assert a.en_queue(v) == ok
            else:
                ok = bool(d)
                if ok:
                    d.popleft()
                assert a.de_queue() == ok
            assert a.front() == (d[0] if d else -1) and a.rear() == (d[-1] if d else -1)
            assert a.is_empty() == (not d) and a.is_full() == (len(d) == k)
    print("best ok, 200 random runs match deque; wrapped rear =", q.rear())
```

## 8. Dry run

`k = 3`.

| Call | `buf` | `head` | `size` | Return |
|---|---|---|---|---|
| `en_queue(1)` | `[1,_,_]` | 0 | 1 | True |
| `en_queue(2)` | `[1,2,_]` | 0 | 2 | True |
| `en_queue(3)` | `[1,2,3]` | 0 | 3 | True |
| `en_queue(4)` | same | 0 | 3 | False (full) |
| `de_queue()` | same | 1 | 2 | True |
| `en_queue(4)` | `[4,2,3]`, slot `(1+2)%3 = 0` | 1 | 3 | True |
| `rear()` | | | | `buf[(1+3-1)%3] = buf[0]` = 4 |
| `front()` | | | | `buf[1]` = 2 |

## 9. Tests

The script checks the fill, full, dequeue, wrap-around, a queue of size 1, empty `front`/`rear`, and 200 random runs against `collections.deque` (used only in the test, never in the class).

Test run:

```text
best ok, 200 random runs match deque; wrapped rear = 4
```

## 10. Complexity

| | `en_queue` | `de_queue` | Space |
|---|---|---|---|
| List with `pop(0)` | `O(1)` | `O(n)` | `O(k)` |
| Circular array | `O(1)` | `O(1)` | `O(k)` |

## 11. 45-minute plan

| Minute | What I do |
|---|---|
| 0-3 | Prompt. Ask about full behaviour. |
| 3-8 | List version, say `pop(0)` is `O(n)`. |
| 8-14 | Explain head, size, and `%`. Draw the clock. |
| 14-25 | Code. |
| 25-30 | Dry run. |
| 30-38 | Tests, edge cases. |
| 38-45 | Follow-ups: overwrite, threads. |

## 12. Follow-ups

| Question | Spoken answer |
|---|---|
| Overwrite the oldest when full? | In `en_queue`, if full, advance `head` by one and write at the back slot. `size` stays `k`. |
| Without a `size` field? | Keep one slot empty: full is `(tail + 1) % k == head`, empty is `head == tail`. You use `k + 1` slots. |
| Thread-safe? | Put one lock around each method, because the check and the update are two steps. A blocking producer and consumer version needs conditions. The GIL does not make this atomic. The pack's system-coding problems build on this, see [A16](../../system-coding/example-questions/A16-two-queues-one-array.md) and [A05](../../system-coding/example-questions/A05-bounded-queue-and-thread-pool.md). Ask which classes are allowed. |
| Resizable? | When full, allocate an array twice as large and copy items in order from `head`. Amortized `O(1)`. |

## 13. Common mistakes

- Using `head == tail` for both empty and full.
- A negative index when computing `rear`.
- Forgetting `% k` after incrementing.
- Using the built-in queue, which the problem forbids.

## 14. Say it like this

"A list with `pop(0)` shifts every item, so dequeue is `O(n)`. Instead I keep a fixed array, a `head` index and a `size`. The back slot is `(head + size) % k`. To dequeue I move `head` one step, with the modulo, and reduce `size`. Empty means `size` is 0. Full means `size` is `k`. Keeping `size` avoids the old trap where equal head and tail can mean both. Every method is `O(1)`, space is `O(k)`. I checked it with 200 random runs against a deque."
