# 02. Big-O: time, space, amortized cost, recursion

The Rubrik doc says: "Focus on time & space complexity analysis (Big-O notation)". You must say the cost of every answer, and you must be able to pick an approach from the input size.

Previous: [01](01-how-to-solve-in-the-interview.md). Next: [03](03-arrays-strings-two-pointers-sliding-window.md). [Index](00-index.md).

## 1. The idea in plain words

Big-O tells how the work grows when the input grows. It ignores small details like "2n" or "n + 5". It keeps the part that wins when n is huge.

- O(1): same work for any n.
- O(log n): the work grows by one step each time n doubles.
- O(n): work grows in line with n.
- O(n log n): sorting-like work.
- O(n^2): a loop inside a loop.
- O(2^n): try every subset.

Space complexity is the same idea, for extra memory. It includes the call stack of recursion.

## 2. Real-life analogy

Find a name in a phone book.

| Method | Big-O | Feels like |
|---|---|---|
| Read every page | O(n) | 1,000 pages = 1,000 looks |
| Open in the middle, then half again | O(log n) | 1,000 pages = about 10 looks |
| Compare every person with every other person | O(n^2) | 1,000 people = 1,000,000 pairs |
| Know the exact page (an index) | O(1) | one look |

## 3. Diagram: how fast each one grows

```text
n =        10      100      1,000     1,000,000
O(1)        1        1         1          1
O(log n)    3        7        10         20
O(n)       10      100      1,000     1,000,000
O(n log n) 33      664     9,966    19,931,569
O(n^2)    100   10,000 1,000,000    10^12   <- too slow
O(2^n)  1,024    10^30     --          --   <- only for tiny n
```

(log is base 2. Numbers are rounded.)

## 4. How to read the cost from code

| Code shape | Cost |
|---|---|
| Single statement | O(1) |
| One loop to n | O(n) |
| Loop inside loop, both to n | O(n^2) |
| Loop where the counter doubles (`i *= 2`) | O(log n) |
| Loop to n, with a binary search inside | O(n log n) |
| Two loops one after another | O(n) + O(n) = O(n) |
| Loop over n with `x in list` inside | O(n^2), because `in` on a list is O(n) |
| Loop over n with `x in set` inside | O(n) on average |

Drop constants and lower terms: `3n^2 + 5n + 7` is O(n^2).

When two inputs exist, keep both: O(n + m), O(n * m). Do not call both "n".

## 5. Best, average, worst

A hash lookup is O(1) on average and O(n) in the worst case (many collisions, see [05](05-hash-tables-and-hash-functions.md)). Quicksort is O(n log n) on average and O(n^2) worst (lesson 09). In the interview say which one you mean.

## 6. Amortized cost

Amortized means: the average cost per operation over a long run of operations, even if one operation is sometimes expensive.

Analogy: you pay rent once a month (big payment), but per day it is a small cost. A Python `list.append` is usually O(1). Now and then it must copy everything to a bigger array. That copy is rare, so the average per append is O(1).

Why doubling works: if the array grows by a factor (like 2) each time it is full, the copies cost 1 + 2 + 4 + ... + n, which is less than 2n. So n appends cost less than 3n steps in total, which is O(1) per append.

If instead it grew by a fixed +10 each time, the copies would cost about n^2/20 in total, which is O(n) per append. That is why growth must be by a factor.

Other amortized cases:

| Structure | Amortized |
|---|---|
| `list.append` | O(1) |
| `dict` insert (with resize) | O(1) |
| Monotonic stack (each item pushed and popped once) | O(1) per item, see [07](07-stacks-queues-deques-monotonic.md) |
| Sliding window (each pointer moves forward only) | O(1) per step, see [03](03-arrays-strings-two-pointers-sliding-window.md) |

A nested loop is not always O(n^2). If the inner `while` pointer never goes back, total inner work is O(n).

## 7. Recursion cost

Two questions:

1. How many calls? (time)
2. How deep does it go at once? (space, the call stack)

| Recursion | Calls | Depth (stack space) |
|---|---|---|
| Walk a list of n nodes | n | n, so O(n) space |
| Binary search recursive | log n | log n |
| Balanced tree DFS | n | log n |
| Skewed tree DFS (a chain) | n | n |
| Naive Fibonacci | about 2^n | n |
| Fibonacci with memo | n | n |
| Merge sort | n log n total work | log n |

Python specifics:

- Python's default recursion limit is 1000 (`sys.getrecursionlimit()`). A chain of 10^5 nodes will crash with `RecursionError`. Say this out loud and offer an iterative version with your own stack.
- Python does not do tail-call optimization.
- Space of a recursive solution is never O(1). The stack counts.

Master-theorem shortcut for `T(n) = a T(n/b) + O(n^d)`: compare `a` with `b^d`. If `a < b^d` it is O(n^d). If equal it is O(n^d log n). If `a > b^d` it is O(n^(log_b a)). Merge sort: a=2, b=2, d=1, equal, so O(n log n). (This is the standard result in CLRS chapter 4; I have not re-opened the book, treat as textbook knowledge.)

## 8. Input size to the complexity that fits

Rule of thumb: a judge or interviewer expects about 10^7 to 10^8 simple steps for a compiled language, and fewer for Python. These numbers are rough estimates, not exact. [GUESS] For Python I plan around 10^7 simple steps per second of budget.

| Max n | Complexity that usually fits | Typical idea |
|---|---|---|
| n <= 10-12 | O(n!) | Permutations, brute force |
| n <= 20-25 | O(2^n), O(2^n * n) | Subsets, bitmask ([11](11-bit-manipulation.md)), backtracking |
| n <= 100 | O(n^3) | Floyd-Warshall, 3 loops |
| n <= 1,000 - 5,000 | O(n^2) | 2D DP, all pairs |
| n <= 10^5 | O(n log n) | Sort, heap, binary search, segment tree |
| n <= 10^6 | O(n), O(n log n) with small constant | Hash map, two pointers, prefix sums |
| n <= 10^9 | O(log n), O(sqrt n) | Binary search on answer, math |
| n up to 10^18 | O(log n) | Fast power, bit tricks |

Use it like this: the interviewer says "n is 10^5". Then O(n^2) = 10^10 is too slow. You need O(n log n) or better. This is the first thing to say after reading the limits. The SDE2 pack says Rubrik DSA problems have "stricter limits than the public version", so a brute force that passes on LeetCode may fail here (pack, section 5, "How to practise DSA here").

## 9. Space complexity

| Space | Meaning |
|---|---|
| O(1) | A few variables ("in place") |
| O(n) | A hash map, a copy, a stack of depth n |
| O(log n) | Recursion stack of a balanced split |
| O(n^2) | A 2D DP table |

Trade-off to say: "I can trade O(n) memory for O(n) time instead of O(n^2) time." Also: a 2D DP that only reads the previous row can keep two rows, so O(m) space instead of O(n*m).

Output space: say if you count it. Many people say "O(1) extra space, not counting the output".

## 10. Template code: measure growth, amortized appends, recursion calls

This script counts steps instead of timing, so it is the same on every machine.

```python
import sys


# Count steps of a simple double loop and a single loop.
def count_steps_quadratic(n):
    steps = 0
    for i in range(n):
        for j in range(n):
            steps += 1
    return steps


def count_steps_linear(n):
    steps = 0
    for i in range(n):
        steps += 1
    return steps


# A dynamic array that doubles. We count every element copy.
class DoublingArray:
    def __init__(self):
        self.cap = 1
        self.size = 0
        self.data = [None] * self.cap
        self.copies = 0

    def append(self, x):
        # Full: allocate double and copy everything over.
        if self.size == self.cap:
            new_data = [None] * (self.cap * 2)
            for i in range(self.size):
                new_data[i] = self.data[i]
                self.copies += 1
            self.data = new_data
            self.cap *= 2
        self.data[self.size] = x
        self.size += 1


# Same idea but grows by a fixed +10. Copies add up much faster.
class FixedGrowthArray:
    def __init__(self):
        self.cap = 10
        self.size = 0
        self.data = [None] * self.cap
        self.copies = 0

    def append(self, x):
        if self.size == self.cap:
            new_data = [None] * (self.cap + 10)
            for i in range(self.size):
                new_data[i] = self.data[i]
                self.copies += 1
            self.data = new_data
            self.cap += 10
        self.data[self.size] = x
        self.size += 1


# Naive fib: count the calls. About 2^n growth.
def fib_naive(n, counter):
    counter[0] += 1
    if n < 2:
        return n
    return fib_naive(n - 1, counter) + fib_naive(n - 2, counter)


# Memo fib: each n is computed once.
def fib_memo(n, memo, counter):
    counter[0] += 1
    if n < 2:
        return n
    if n in memo:
        return memo[n]
    memo[n] = fib_memo(n - 1, memo, counter) + fib_memo(n - 2, memo, counter)
    return memo[n]


# Recursion depth: a chain of n calls needs n stack frames.
def depth(n):
    if n == 0:
        return 0
    return 1 + depth(n - 1)


# Iterative version: O(1) call stack, same answer.
def depth_iter(n):
    total = 0
    while n > 0:
        total += 1
        n -= 1
    return total


if __name__ == "__main__":
    # Doubling n multiplies the quadratic cost by 4, the linear cost by 2.
    assert count_steps_quadratic(200) == 4 * count_steps_quadratic(100)
    assert count_steps_linear(200) == 2 * count_steps_linear(100)

    # Amortized: copies for n appends stay below 2n when doubling.
    d = DoublingArray()
    f = FixedGrowthArray()
    n = 5000
    for i in range(n):
        d.append(i)
        f.append(i)
    assert d.copies < 2 * n
    # Grows like n^2 / 20
    assert f.copies > 20 * n
    print("n =", n, "doubling copies =", d.copies, "fixed +10 copies =", f.copies)

    # Recursion call counts.
    c1, c2 = [0], [0]
    assert fib_naive(20, c1) == 6765
    assert fib_memo(20, {}, c2) == 6765
    assert c1[0] == 21891 and c2[0] == 39
    print("fib(20) calls: naive =", c1[0], "memo =", c2[0])

    # Stack depth: 500 is fine, 100000 hits Python's limit.
    assert depth(500) == 500
    try:
        depth(10 ** 5)
        raise AssertionError("expected RecursionError")
    except RecursionError:
        print("RecursionError at depth 100000, limit =", sys.getrecursionlimit())
    assert depth_iter(10 ** 5) == 10 ** 5
    print("all ok")
```
Test run (pass):

```text
n = 5000 doubling copies = 8191 fixed +10 copies = 1247500
fib(20) calls: naive = 21891 memo = 39
RecursionError at depth 100000, limit = 1000
all ok
```


## 11. Worked example: cost of finding duplicates

Problem: does a list have a duplicate?

| Version | Idea | Time | Space |
|---|---|---|---|
| A | Two nested loops over pairs | O(n^2) | O(1) |
| B | Sort, then look at neighbours | O(n log n) | O(1) or O(n) (depends on sort) |
| C | Set: add each, stop if seen | O(n) average | O(n) |

Dry run for C on `[4, 1, 4]`: seen={} -> 4 not in, add -> 1 not in, add -> 4 is in, return True. Three steps, which is O(n).

What you say: "If n is 10^5, A is 10^10 steps, too slow. B and C both fit. C is faster but uses memory. If memory is tight I pick B."

(This is LeetCode 217 Contains Duplicate, number checked.)

## 12. Worked example: a hidden O(n^2)

```text
result = ""
# n times
for ch in text:
    # A string is immutable
    result += ch
```

In Python each `+=` can copy the string. [GUESS] CPython sometimes optimizes this in place, but you must not rely on it. The safe way is to collect parts in a list and call `"".join(parts)` once, which is O(n). Say this. It is a very common hidden cost, along with `list.insert(0, x)` (O(n)), `x in list` (O(n)) and slicing `a[i:]` (O(n) copy).

## 13. Common mistakes

1. Saying O(n) when a slice or `in list` hides another O(n).
2. Forgetting the recursion stack in space.
3. Calling a two-pointer loop O(n^2) because it has a `while` inside a `for`.
4. Saying hash lookup is always O(1). It is O(1) on average.
5. Mixing n and m. Name each input.
6. Forgetting that sorting costs O(n log n) when you "just sort first".
7. Ignoring the size limits, then coding an O(n^2) answer for n = 10^5.

## 14. How it shows up in the interview

| Question file | Why the cost matters |
|---|---|
| [S00 insert in left-complete binary tree](../example-questions/S00-insert-left-complete-binary-tree.md) | The Rubrik doc's sample: linear first, then ask for a better time and space |
| [B01 count lattice points in circles](../example-questions/B01-count-lattice-points-in-circles.md) | The pack says "large limits", so the naive scan must be replaced |
| [B03 range module (segment tree)](../example-questions/B03-range-module-segment-tree.md) | Many updates and queries, so O(n) per call is too slow |
| [B04 random 1 to N no repeat](../example-questions/B04-random-1-to-n-no-repeat.md) | Memory: O(N) array is wanted, not an ever-growing hash set |
| [B07 overlapping intervals and memory](../example-questions/B07-overlapping-intervals-memory.md) | Space discussion |
| [T06 scramble string](../example-questions/T06-scramble-string.md) | Exponential brute force vs memoized cost |

## 15. Practice problems

1. Count the steps of each snippet in section 4 for n = 1000 by hand, then check with code.
2. LeetCode 217 Contains Duplicate: give three solutions with their costs.
3. LeetCode 242 Valid Anagram: sort (O(n log n)) vs counting (O(n)).
4. LeetCode 128 Longest Consecutive Sequence: O(n) with a set. Why is it not O(n^2)? (Each run is started only at its first number.)
5. LeetCode 3 Longest Substring Without Repeating Characters: show why it is O(n) even with a `while` inside a `for`.
6. Write the recurrence and cost of merge sort and of binary search.
7. For n = 10^5, pick the best approach for "find two numbers that sum to k" and say why.

## 16. Follow-ups with spoken answers

| Question | Say it like this |
|---|---|
| Is O(n) always faster than O(n log n)? | "Not for small n. Big-O hides constants. A hash lookup has a bigger constant than a plain array scan. For n of 10 a scan can win. I use Big-O to choose when n is large, and I measure when it is close." |
| What is the difference between amortized and average cost? | "Average cost is over random inputs. Amortized cost is over a sequence of operations, and it holds for any input. A list append is O(1) amortized: a rare O(n) copy is paid for by many cheap appends. A hash lookup is O(1) on average, and that depends on a good hash function." |
| What is the space of a recursive DFS? | "The depth of the call stack, not the count of calls. For a balanced tree that is O(log n). For a chain it is O(n). In Python the limit is 1000 frames by default, so I would write it with my own stack if the depth can be large." |
| Why do we drop constants? | "Because as n grows the biggest term wins. 3n^2 + 5n is about 3n^2 for large n, and the shape is what matters. I still say the constant when two answers have the same Big-O and the interviewer asks which is faster." |
| How do you choose an approach from n? | "I read the limit first. For n up to 10^5 I need O(n log n) or better. For n up to 20 a subset search with 2^n is fine. That tells me what to try before I write code." |

## 17. Say it like this

> "Let me think about the cost. n can be 10^5, so O(n^2) is 10^10 steps, which is too slow. I need O(n log n) or O(n).
> My approach does one pass, and each step is an O(1) hash lookup on average. So time is O(n).
> Space is O(n) for the map. If the interviewer wants O(1) space I can sort first, and then time is O(n log n).
> The recursion goes at most h deep, where h is the tree height. So the call stack is O(h). For a skewed tree that is O(n), and in Python I would switch to an iterative version to avoid RecursionError."

## Sources

- Rubrik interview preparation doc (Dharini's file): "Focus on time & space complexity analysis", Algo Coding topic list.
- SDE2 research pack (Dharini's file): section 5, "How to practise DSA here" (stricter limits).
- Growth rates and the master theorem: standard textbook content (CLRS). I did not re-open the book while writing.
- [doocs/leetcode](https://github.com/doocs/leetcode) folder names used to check numbers 217, 242, 128, 3.
- Per-second step estimates are my estimates, marked [GUESS].
