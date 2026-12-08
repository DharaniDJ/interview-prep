# 07. Stacks, queues, deques, and the monotonic stack

Previous: [06](06-linked-lists.md). Next: [08](08-heaps-and-priority-queues.md). [Index](00-index.md).

## 1. The idea in plain words

| Structure | Rule | Python tool | Cost |
|---|---|---|---|
| Stack | Last in, first out (LIFO) | `list`: `append`, `pop` | O(1) each |
| Queue | First in, first out (FIFO) | `collections.deque`: `append`, `popleft` | O(1) each |
| Deque | Add or remove at both ends | `collections.deque` | O(1) at both ends |
| Monotonic stack | A stack whose items always stay in sorted order | `list` | O(1) amortized |

Do not use `list.pop(0)` as a queue. It is O(n), because every item shifts.

A monotonic stack answers "for each item, where is the next bigger (or smaller) item?" in O(n) instead of O(n^2). Each item is pushed once and popped once, so the total is O(n) (amortized, see [02](02-big-o-time-and-space.md)).

## 2. Real-life analogy

- Stack: a pile of plates. You take the top one first. Also the "undo" button and the browser back button.
- Queue: people in a line at a ticket counter. First come, first served.
- Deque: a line where people can also join or leave from the front.
- Monotonic stack: people standing in a line for a photo, who must be in order of height. A new, taller person comes in. Shorter people in front of them are hidden behind them for good, so they leave the "visible" list.

## 3. Diagrams

Matching brackets for `( [ ] )`:

```text
read '('  push        stack: (
read '['  push        stack: ( [
read ']'  top is '['  pop   -> stack: (
read ')'  top is '('  pop   -> stack: empty  => valid
```

Monotonic stack, "next warmer day" with temperatures `[73, 74, 75, 71, 69, 72, 76, 73]`. The stack holds indexes of days still waiting for a warmer day. Temperatures on the stack go down from bottom to top.

```text
day 0 (73): stack [0]
day 1 (74): 74 > 73  -> pop 0, answer[0] = 1.  stack [1]
day 2 (75): 75 > 74  -> pop 1, answer[1] = 1.  stack [2]
day 3 (71): stack [2, 3]
day 4 (69): stack [2, 3, 4]
day 5 (72): pop 4 (ans 1), pop 3 (ans 2). stack [2, 5]
day 6 (76): pop 5 (ans 1), pop 2 (ans 4). stack [6]
day 7 (73): stack [6, 7]   (never get a warmer day: answer 0)
```

```mermaid
flowchart TD
    A[new item x] --> B{stack not empty\nand top is worse than x?}
    B -- yes --> C[pop top: x is its answer]
    C --> B
    B -- no --> D[push x]
```

## 4. Signals in the problem

| You see | Think |
|---|---|
| Brackets, nested structure, "evaluate expression", "decode string" | Stack |
| "undo", "most recent first", DFS without recursion | Stack |
| "next greater / smaller element", "days until warmer", "stock span" | Monotonic stack |
| "largest rectangle", "trapping water" | Monotonic stack (or two pointers) |
| "max or min of every window of size k" | Monotonic deque |
| "process in arrival order", BFS, "level by level" | Queue |
| "implement a queue with stacks" or the reverse | Two-stack trick |
| "circular buffer", "design circular queue" | Array + head index + size |

## 5. Templates

Monotonic stack (next greater to the right), store indexes so you can compute distances:

```text
stack = []
for i, x in enumerate(a):
    while stack and a[stack[-1]] < x:
        j = stack.pop()
        answer for j is i
    stack.append(i)
# items left on the stack have no answer
```

Monotonic deque for window max: keep indexes whose values go down from front to back. Drop from the back while the new value is bigger. Drop from the front when the index leaves the window. The front is the max.

## 6. Code

```python
import random
from collections import deque


# ---------- 1. Valid parentheses (LeetCode 20) ----------

def is_valid(s):
    pairs = {")": "(", "]": "[", "}": "{"}
    stack = []
    for ch in s:
        if ch in pairs:
            # A closing bracket must match the latest opening bracket.
            if not stack or stack.pop() != pairs[ch]:
                return False
        else:
            stack.append(ch)
    return not stack


# ---------- 2. Min stack (LeetCode 155): get the minimum in O(1) ----------

class MinStack:
    def __init__(self):
        self.items = []
        # mins[i] is the minimum of items[0..i].
        self.mins = []

    def push(self, x):
        self.items.append(x)
        self.mins.append(x if not self.mins else min(x, self.mins[-1]))

    def pop(self):
        self.mins.pop()
        return self.items.pop()

    def top(self):
        return self.items[-1]

    def get_min(self):
        return self.mins[-1]


# ---------- 3. Queue from two stacks (LeetCode 232): amortized O(1) ----------

class QueueTwoStacks:
    def __init__(self):
        self.inbox = []
        self.outbox = []

    def push(self, x):
        self.inbox.append(x)

    def _fill(self):
        # Only refill when the outbox is empty, so order stays FIFO.
        if not self.outbox:
            while self.inbox:
                self.outbox.append(self.inbox.pop())

    def pop(self):
        self._fill()
        return self.outbox.pop()

    def peek(self):
        self._fill()
        return self.outbox[-1]

    def empty(self):
        return not self.inbox and not self.outbox


# ---------- 4. Monotonic stack: next warmer day (LeetCode 739) ----------

def days_until_warmer_brute(t):
    out = [0] * len(t)
    for i in range(len(t)):
        for j in range(i + 1, len(t)):
            if t[j] > t[i]:
                out[i] = j - i
                break
    return out


def days_until_warmer(t):
    out = [0] * len(t)
    # stack holds indexes whose answer is not known yet.
    stack = []
    for i, x in enumerate(t):
        while stack and t[stack[-1]] < x:
            j = stack.pop()
            out[j] = i - j
        stack.append(i)
    return out


# ---------- 5. Largest rectangle in a histogram (LeetCode 84) ----------

def largest_rectangle_brute(h):
    best = 0
    for i in range(len(h)):
        low = h[i]
        for j in range(i, len(h)):
            low = min(low, h[j])
            best = max(best, low * (j - i + 1))
    return best


def largest_rectangle(h):
    best = 0
    # Stack of indexes with increasing heights. A sentinel 0 at the end pops everything.
    stack = []
    for i, x in enumerate(h + [0]):
        while stack and h[stack[-1]] >= x:
            height = h[stack.pop()]
            # Left edge is the new stack top, right edge is i.
            left = stack[-1] if stack else -1
            best = max(best, height * (i - left - 1))
        stack.append(i)
    return best


# ---------- 6. Sliding window maximum with a deque (LeetCode 239) ----------

def sliding_max_brute(a, k):
    return [max(a[i:i + k]) for i in range(len(a) - k + 1)]


def sliding_max(a, k):
    out = []
    # dq holds indexes; their values decrease from front to back.
    dq = deque()
    for i, x in enumerate(a):
        # Drop smaller values from the back. They can never be a max again.
        while dq and a[dq[-1]] <= x:
            dq.pop()
        dq.append(i)
        # Drop the front if it left the window.
        if dq[0] <= i - k:
            dq.popleft()
        if i >= k - 1:
            out.append(a[dq[0]])
    return out


# ---------- 7. Circular queue in a fixed array ----------

class CircularQueue:
    def __init__(self, capacity):
        self.data = [None] * capacity
        self.head = 0
        self.size = 0

    def enqueue(self, x):
        if self.size == len(self.data):
            return False
        self.data[(self.head + self.size) % len(self.data)] = x
        self.size += 1
        return True

    def dequeue(self):
        if self.size == 0:
            return None
        x = self.data[self.head]
        self.data[self.head] = None
        self.head = (self.head + 1) % len(self.data)
        self.size -= 1
        return x


if __name__ == "__main__":
    assert is_valid("()[]{}") and is_valid("([{}])") and is_valid("")
    assert not is_valid("(]") and not is_valid("(") and not is_valid(")")

    ms = MinStack()
    for x in (5, 3, 7, 3, 1):
        ms.push(x)
    assert ms.get_min() == 1
    ms.pop()
    assert ms.get_min() == 3 and ms.top() == 3
    ms.pop()
    ms.pop()
    assert ms.get_min() == 3
    ms.pop()
    assert ms.get_min() == 5

    q = QueueTwoStacks()
    q.push(1)
    q.push(2)
    assert q.peek() == 1
    q.push(3)
    assert [q.pop(), q.pop()] == [1, 2]
    q.push(4)
    assert [q.pop(), q.pop()] == [3, 4] and q.empty()

    t = [73, 74, 75, 71, 69, 72, 76, 73]
    assert days_until_warmer(t) == [1, 1, 4, 2, 1, 1, 0, 0]
    assert days_until_warmer([]) == []

    assert largest_rectangle([2, 1, 5, 6, 2, 3]) == 10
    assert largest_rectangle([]) == 0
    assert largest_rectangle([4]) == 4

    assert sliding_max([1, 3, -1, -3, 5, 3, 6, 7], 3) == [3, 3, 5, 5, 6, 7]
    assert sliding_max([1], 1) == [1]

    cq = CircularQueue(3)
    assert cq.enqueue(1) and cq.enqueue(2) and cq.enqueue(3)
    assert cq.enqueue(4) is False
    assert cq.dequeue() == 1
    assert cq.enqueue(4) is True
    assert [cq.dequeue(), cq.dequeue(), cq.dequeue()] == [2, 3, 4]
    assert cq.dequeue() is None

    random.seed(11)
    for _ in range(1500):
        arr = [random.randint(0, 6) for _ in range(random.randint(0, 9))]
        assert days_until_warmer(arr) == days_until_warmer_brute(arr), arr
        assert largest_rectangle(arr) == largest_rectangle_brute(arr), arr
        if arr:
            k = random.randint(1, len(arr))
            assert sliding_max(arr, k) == sliding_max_brute(arr, k), (arr, k)
    print("days until warmer:", days_until_warmer(t))
    print("largest rectangle:", largest_rectangle([2, 1, 5, 6, 2, 3]))
    print("window max:", sliding_max([1, 3, -1, -3, 5, 3, 6, 7], 3))
    print("min stack min after pops:", ms.get_min())
    print("all ok")
```
Test run (pass):

```text
days until warmer: [1, 1, 4, 2, 1, 1, 0, 0]
largest rectangle: 10
window max: [3, 3, 5, 5, 6, 7]
min stack min after pops: 5
all ok
```


## Complexity

| Function | Time | Space |
|---|---|---|
| `is_valid` | O(n) | O(n) |
| `MinStack` ops | O(1) | O(n) |
| `QueueTwoStacks` ops | O(1) amortized | O(n) |
| `days_until_warmer` | O(n) | O(n) |
| `largest_rectangle` | O(n) | O(n) |
| `sliding_max` | O(n) | O(k) |
| `CircularQueue` ops | O(1) | O(capacity) |

## 7. Worked example: dry run of `sliding_max([1,3,-1,-3,5,3,6,7], 3)`

| i | x | deque (indexes) after push | front out? | output |
|---|---|---|---|---|
| 0 | 1 | [0] | | |
| 1 | 3 | [1] (1 popped, 3 is bigger) | | |
| 2 | -1 | [1, 2] | | 3 |
| 3 | -3 | [1, 2, 3] | | 3 |
| 4 | 5 | [4] (all smaller, popped) | | 5 |
| 5 | 3 | [4, 5] | | 5 |
| 6 | 6 | [6] | | 6 |
| 7 | 7 | [7] | | 7 |

Index 1 leaves the window at i = 4 (`dq[0] <= i - k`), but it was already popped by 5. Output `[3, 3, 5, 5, 6, 7]`.

## 8. Worked example: why the sentinel in `largest_rectangle`

We append a height 0 at the end. It is smaller than every real bar, so it pops everything left on the stack and calculates their rectangles. Without it, you need a second loop to finish the stack.

For `[2, 1, 5, 6, 2, 3]`: when i = 4 (height 2), bars 6 and 5 pop. Bar 6 gets width 1 (area 6). Bar 5 gets width 2 (area 10). The best is 10.

## 9. Common mistakes

1. `list.pop(0)` as a queue. Use `deque.popleft()`.
2. Popping from an empty stack. Check `if stack` first.
3. Storing values when you need indexes (distance and width problems need indexes).
4. Wrong comparison (`<` vs `<=`) with equal values. Run the test with duplicates.
5. Forgetting the items left on the stack at the end.
6. Refilling the outbox of a two-stack queue while it still has items. That breaks FIFO order.
7. Circular queue: confusing "empty" and "full" when you only use `head` and `tail`. Keeping a `size` field avoids it.
8. Thinking the monotonic stack is O(n^2) because of the `while` inside the `for`. Each index is popped at most once.

## 10. How it shows up in the interview

| Question file | Connection |
|---|---|
| [T10 design circular queue](../example-questions/T10-design-circular-queue.md) | `CircularQueue` above is the base. The system round has a harder version: [A16 two queues in one array](../../system-coding/example-questions/A16-two-queues-one-array.md) |
| [T02 candy crush](../example-questions/T02-candy-crush.md) | The T02 file is the 2D grid problem: find runs in rows and columns, crush, let candies fall, repeat. A stack of (value, count) fits only the 1D string version of Candy Crush. Its file links lessons 03 and 13 |
| [G04 BFS and DFS on grids and graphs](../example-questions/G04-bfs-dfs-grid-and-graph.md) | BFS uses a `deque` as its queue; iterative DFS uses a list as its stack |
| [B11 unnamed OA patterns](../example-questions/B11-unnamed-oa-patterns.md) | Its file links this lesson for the "Ping Log" window: a queue of timestamps, pop from the front while too old |
| [T07 remove invalid parentheses](../example-questions/T07-remove-invalid-parentheses.md) | Bracket counting, then search ([13](13-recursion-and-backtracking.md)) |
| [T05 task scheduler](../example-questions/T05-task-scheduler.md) | Queue of cooling tasks plus a heap ([08](08-heaps-and-priority-queues.md)) |
| [B02 min abs difference in last k of a stream](../example-questions/B02-min-abs-difference-last-k-stream.md) | A window of the last k items, moves like a queue |
| [A05 bounded queue and thread pool](../../system-coding/example-questions/A05-bounded-queue-and-thread-pool.md) | Same FIFO idea, made thread-safe |
| [A14 atomic stack with CAS](../../system-coding/example-questions/A14-atomic-stack-cas.md) | A stack made lock-free |

## 11. Practice problems

Numbers checked in doocs/leetcode.

1. LeetCode 20 Valid Parentheses.
2. LeetCode 155 Min Stack.
3. LeetCode 232 Implement Queue using Stacks.
4. LeetCode 739 Daily Temperatures.
5. LeetCode 84 Largest Rectangle in Histogram.
6. LeetCode 239 Sliding Window Maximum.
7. LeetCode 394 Decode String (stack of counts and partial strings).
8. LeetCode 503 Next Greater Element II (circular array: loop 2n).

## 12. Follow-ups with spoken answers

| Question | Say it like this |
|---|---|
| Why is the monotonic stack O(n) when it has a `while` inside a `for`? | "Each index is pushed once and popped at most once. So the total pops are at most n. The `while` loop does not run n times for every item." |
| How do you handle a circular array for next greater element? | "I loop over 2n positions, using `i % n`, and push indexes only in the first pass. The second pass lets the late items find a bigger value from the start." |
| Why a deque and not a list for a queue? | "`list.pop(0)` shifts every item, O(n). `deque.popleft()` is O(1). I use a deque for BFS, windows and any FIFO." |
| How do you make a queue from two stacks? | "I push to an inbox. To pop I move everything to an outbox only when the outbox is empty, which reverses the order once. Each item moves at most once, so a pop is O(1) amortized." |
| How do you tell full from empty in a circular queue? | "I keep a `size` field with `head`. With only `head` and `tail`, full and empty both look like head equals tail." |

## 13. Say it like this

> "I need the next bigger value for each item, so I will use a monotonic stack of indexes.
> I walk left to right. While the top of the stack is smaller than the current value, I pop it and the current index is its answer. Then I push the current index.
> It looks like a loop inside a loop, but each index is pushed once and popped once, so the time is O(n) and the space is O(n).
> For a window maximum, I use a deque instead. I pop smaller values from the back, and I pop the front when it leaves the window, so the front is always the max."

## Sources

- Rubrik doc and SDE2 pack (Dharini's files), for the question links.
- Stack, queue and monotonic patterns: standard interview and textbook knowledge. Python `deque` O(1) ends and `list.pop(0)` O(n) are standard documented behaviour [from memory, not re-opened].
- LeetCode numbers checked in [doocs/leetcode](https://github.com/doocs/leetcode) folder names (0020, 0084, 0155, 0232, 0239, 0394, 0503, 0739).
