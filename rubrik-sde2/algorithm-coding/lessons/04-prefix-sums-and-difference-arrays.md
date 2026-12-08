# 04. Prefix sums and difference arrays

Previous: [03](03-arrays-strings-two-pointers-sliding-window.md). Next: [05](05-hash-tables-and-hash-functions.md). [Index](00-index.md).

## 1. The idea in plain words

Prefix sum: build an array `P` where `P[i]` is the sum of the first `i` items. Then the sum of any range `[l, r]` is `P[r+1] - P[l]`. Build once in O(n), answer each query in O(1).

Difference array: the reverse. You want to add a value `v` to every item in a range `[l, r]`, many times. Instead of touching every item, do `D[l] += v` and `D[r+1] -= v`. At the end, a prefix sum of `D` gives the final array. Each update is O(1).

They are two sides of one idea: prefix sum = "add up", difference = "undo the add up".

## 2. Real-life analogy

- Prefix sum: a bank statement with a running balance. Money spent between two dates = balance at the start minus balance at the end. You do not add up each receipt again.
- Difference array: a school bell schedule. You do not tell each minute "you are in class". You only mark "class starts at 9:00" (+1) and "class ends at 9:45" (-1). Walking along the clock and adding the marks tells you who is in class at each minute.

## 3. Diagram

```text
a   :  3   1   4   1   5
P   :  0   3   4   8   9  14      (P[0] = 0, one longer than a)
                 ^       ^
sum of a[1..3] = P[4] - P[1] = 9 - 3 = 6   (1 + 4 + 1)

Difference: add +2 to a[1..3] in an array of 6 zeros
D   :  0  +2   0   0  -2   0      (D[1] += 2, D[4] -= 2)
sum :  0   2   2   2   0   0      (running sum of D)
```

## 4. Signals in the problem

| You see | Think |
|---|---|
| "sum of a range", many queries, no updates | Prefix sum |
| "number of subarrays with sum = k" | Prefix sum + hash map of counts |
| Negative numbers and "subarray sum" | Prefix sum + hash map (the window does not work) |
| "add v to range [l, r]" many times, read at the end | Difference array |
| "how many intervals cover point x", "bookings", "car pooling" | Difference array or sweep ([21](21-greedy-intervals-and-line-sweep.md)) |
| Grid, "sum of a rectangle", "is this block all empty?" | 2D prefix sum |
| Updates and queries mixed | Fenwick or segment tree ([22](22-segment-tree-and-fenwick-tree.md)) |
| 0/1 array, "equal number of 0 and 1" | Change 0 to -1, then prefix sum equal to a seen value |

## 5. The key trick for "subarray sum equals k"

If `P[j] - P[i] == k`, the subarray `(i, j]` has sum k. So at each `j`, count how many earlier prefix values equal `P[j] - k`. A dict from prefix value to count does that in O(1). Start with `{0: 1}` (the empty prefix), or you miss subarrays that start at index 0.

Brute force: every `(i, j)`, O(n^2) (or O(n^3) if you re-sum). Better: O(n) time, O(n) space.

## 6. Code

```python
import random
from collections import defaultdict


# ---------- 1. Prefix sums and range query ----------

class RangeSum:
    def __init__(self, nums):
        # P[i] = sum of nums[0..i-1]. Length n + 1.
        self.P = [0]
        for x in nums:
            self.P.append(self.P[-1] + x)

    # Sum of nums[l..r], both included. O(1).
    def query(self, l, r):
        return self.P[r + 1] - self.P[l]


# ---------- 2. Subarray sum equals k (LeetCode 560) ----------

# Brute force: O(n^2).
def count_subarrays_brute(nums, k):
    count = 0
    for i in range(len(nums)):
        total = 0
        for j in range(i, len(nums)):
            total += nums[j]
            if total == k:
                count += 1
    return count


# Better: prefix sum + counts of earlier prefix values. O(n).
def count_subarrays(nums, k):
    # seen[p] = how many times prefix value p appeared so far.
    seen = defaultdict(int)
    # The empty prefix has sum 0 and appears once.
    seen[0] = 1
    prefix = 0
    count = 0
    for x in nums:
        prefix += x
        # Any earlier prefix equal to prefix - k closes a subarray with sum k.
        count += seen[prefix - k]
        seen[prefix] += 1
    return count


# ---------- 3. Contiguous array (LeetCode 525): longest with equal 0s and 1s ----------

def longest_equal_01(nums):
    # first[p] = first index where the balance was p.
    first = {0: -1}
    balance = 0
    best = 0
    for i, x in enumerate(nums):
        # Treat 0 as -1 so "equal count" means balance 0.
        balance += 1 if x == 1 else -1
        if balance in first:
            best = max(best, i - first[balance])
        else:
            first[balance] = i
    return best


# ---------- 4. Difference array: many range additions ----------

def apply_range_adds(n, updates):
    # updates is a list of (l, r, v): add v to indexes l..r.
    D = [0] * (n + 1)
    for l, r, v in updates:
        D[l] += v
        D[r + 1] -= v
    out = []
    running = 0
    for i in range(n):
        running += D[i]
        out.append(running)
    return out


def apply_range_adds_brute(n, updates):
    a = [0] * n
    for l, r, v in updates:
        for i in range(l, r + 1):
            a[i] += v
    return a


# Car pooling (LeetCode 1094): trips are (passengers, start, end). Ride is [start, end).
def car_pooling(trips, capacity):
    last = max((end for _, _, end in trips), default=0)
    D = [0] * (last + 2)
    for people, start, end in trips:
        D[start] += people
        # People get off at "end", so they do not use the seat at "end".
        D[end] -= people
    load = 0
    for x in D:
        load += x
        if load > capacity:
            return False
    return True


# ---------- 5. 2D prefix sum ----------

class Matrix2D:
    def __init__(self, grid):
        rows, cols = len(grid), len(grid[0]) if grid else 0
        # P[i][j] = sum of the block grid[0..i-1][0..j-1].
        self.P = [[0] * (cols + 1) for _ in range(rows + 1)]
        for i in range(rows):
            for j in range(cols):
                self.P[i + 1][j + 1] = (
                    grid[i][j] + self.P[i][j + 1] + self.P[i + 1][j] - self.P[i][j]
                )

    # Sum of the block from (r1, c1) to (r2, c2), both corners included.
    def block(self, r1, c1, r2, c2):
        P = self.P
        return P[r2 + 1][c2 + 1] - P[r1][c2 + 1] - P[r2 + 1][c1] + P[r1][c1]


if __name__ == "__main__":
    rs = RangeSum([3, 1, 4, 1, 5])
    assert rs.query(1, 3) == 6
    assert rs.query(0, 4) == 14
    assert rs.query(2, 2) == 4

    assert count_subarrays([1, 1, 1], 2) == 2
    assert count_subarrays([1, 2, 3], 3) == 2
    assert count_subarrays([], 0) == 0
    assert count_subarrays([0, 0, 0], 0) == 6
    assert count_subarrays([1, -1, 0], 0) == 3

    assert longest_equal_01([0, 1]) == 2
    assert longest_equal_01([0, 1, 0]) == 2
    assert longest_equal_01([1, 1, 1]) == 0

    assert apply_range_adds(6, [(1, 3, 2)]) == [0, 2, 2, 2, 0, 0]

    assert car_pooling([(2, 1, 5), (3, 3, 7)], 4) is False
    assert car_pooling([(2, 1, 5), (3, 5, 7)], 3) is True

    g = [[1, 2, 3], [4, 5, 6], [7, 8, 9]]
    m = Matrix2D(g)
    assert m.block(0, 0, 2, 2) == 45
    assert m.block(1, 1, 2, 2) == 28
    assert m.block(1, 1, 1, 1) == 5

    random.seed(3)
    for _ in range(1500):
        nums = [random.randint(-3, 3) for _ in range(random.randint(0, 9))]
        k = random.randint(-4, 4)
        assert count_subarrays(nums, k) == count_subarrays_brute(nums, k), (nums, k)
        n = random.randint(1, 8)
        ups = []
        for _ in range(random.randint(0, 5)):
            l = random.randint(0, n - 1)
            r = random.randint(l, n - 1)
            ups.append((l, r, random.randint(-3, 3)))
        assert apply_range_adds(n, ups) == apply_range_adds_brute(n, ups), (n, ups)
    print("range 1..3 of [3, 1, 4, 1, 5]:", rs.query(1, 3))
    print("subarrays with sum 2 in [1, 1, 1]:", count_subarrays([1, 1, 1], 2))
    print("longest equal 0/1 in [0, 1, 0]:", longest_equal_01([0, 1, 0]))
    print("difference array result:", apply_range_adds(6, [(1, 3, 2)]))
    print("block sum (1,1)-(2,2):", m.block(1, 1, 2, 2))
    print("all ok")
```
Test run (pass):

```text
range 1..3 of [3, 1, 4, 1, 5]: 6
subarrays with sum 2 in [1, 1, 1]: 2
longest equal 0/1 in [0, 1, 0]: 2
difference array result: [0, 2, 2, 2, 0, 0]
block sum (1,1)-(2,2): 28
all ok
```


## Complexity

| Function | Time | Space |
|---|---|---|
| `RangeSum` build / query | O(n) / O(1) | O(n) |
| `count_subarrays` | O(n) | O(n) |
| `longest_equal_01` | O(n) | O(n) |
| `apply_range_adds` | O(n + u) for u updates | O(n) |
| `Matrix2D` build / block | O(rows*cols) / O(1) | O(rows*cols) |

## 7. Worked example: dry run of `count_subarrays([1, 2, 3], 3)`

| x | prefix | look for prefix - k | seen before | count | seen after |
|---|---|---|---|---|---|
| start | 0 | | | 0 | {0:1} |
| 1 | 1 | -2 | 0 | 0 | {0:1, 1:1} |
| 2 | 3 | 0 | 1 | 1 (subarray [1,2]) | {0:1, 1:1, 3:1} |
| 3 | 6 | 3 | 1 | 2 (subarray [3]) | {0:1, 1:1, 3:1, 6:1} |

Answer 2.

## 8. Worked example: why `D[r+1] -= v`

Add 5 to indexes 2..3 in an array of length 5: `D = [0, 0, +5, 0, -5]`. Running sum: `0, 0, 5, 5, 0`. The `-5` at index 4 stops the effect after index 3. If you forget it, indexes 4 and later also get +5.

The 2D formula is inclusion and exclusion: add the big block, subtract the top strip and the left strip, add back the corner that was subtracted twice.

## 9. Common mistakes

1. Forgetting the `{0: 1}` start in the hash map version.
2. Using a sliding window for "sum = k" when numbers can be negative.
3. Making `P` the same length as `nums`, then off-by-one errors. Use length n + 1 with `P[0] = 0`.
4. Difference array too short: it needs `n + 1` slots for `r + 1`.
5. Forgetting to build the final array from `D` (the running sum step).
6. Confusing half-open `[start, end)` with closed `[l, r]` (car pooling uses half-open).
7. In 2D, forgetting to add back the corner.
8. Using prefix sums when the array changes between queries. Then use a Fenwick tree (lesson 22).

## 10. How it shows up in the interview

| Question file | Connection |
|---|---|
| [B15 stamping the grid](../example-questions/B15-stamping-the-grid.md) | Its file uses a 2D prefix sum to check that a block is free, then a difference array to cover the stamps. The B15 file marks its own prompt form as [GUESS], because the pack says only "variant" |
| [B16 interval merge and line sweep](../example-questions/B16-interval-merge-line-sweep.md) | Counting overlaps is a difference array over time points |
| [B07 overlapping intervals and memory](../example-questions/B07-overlapping-intervals-memory.md) | Memory use at each time: +size at start, -size at end. Its file links lesson 21 for the sweep |
| [F02 OA trees and partition DP patterns](../example-questions/F02-oa-trees-and-partition-dp-patterns.md) | Prefix sums often speed up partition DP |

## 11. Practice problems

Numbers checked in doocs/leetcode.

1. LeetCode 303 Range Sum Query - Immutable.
2. LeetCode 560 Subarray Sum Equals K.
3. LeetCode 525 Contiguous Array.
4. LeetCode 238 Product of Array Except Self (prefix and suffix products).
5. LeetCode 1094 Car Pooling.
6. Prefix XOR: count subarrays with XOR k (same trick, XOR instead of sum). Combine with [11](11-bit-manipulation.md).
7. 2D version: write the sum of any rectangle for a grid and test with a brute force.
8. Write `RangeSum` for strings: count of vowels in a range.

## 12. Follow-ups with spoken answers

| Question | Say it like this |
|---|---|
| What if the array changes between queries? | "Then a prefix array is O(n) to update. I use a Fenwick tree or a segment tree. Both give update and range sum in O(log n). That is lesson 22." |
| How do you count subarrays whose sum is divisible by k? | "I keep a count of each prefix sum mod k. When I see the same remainder again, the part between the two places has a sum divisible by k. In Python `%` already gives a non-negative result for a positive k, so negatives are fine." |
| What if the sums are huge? | "Python ints do not overflow, so the code is the same. In Java or C++ I would use a 64-bit type and say so." |
| Prefix sum or difference array, which one when? | "Prefix sum answers many range questions on fixed data. A difference array applies many range updates and reads once at the end. If updates and reads are mixed, I use a Fenwick tree." |
| How do you extend it to a grid? | "I build `P[i][j]` as the sum of the block from the corner. A block sum is four lookups: big block, minus top strip, minus left strip, plus the corner added back. Build is O(rows*cols), each query O(1)." |

## 13. Say it like this

> "I will build a prefix sum array, where `P[i]` is the sum of the first `i` items. Then any range sum is `P[r+1] - P[l]`, O(1) per query after an O(n) build.
> For 'count subarrays with sum k', I keep a dict of prefix values I have seen. At each step I add the count of `prefix - k`. I start with `{0: 1}` so subarrays starting at index 0 are counted.
> This works with negative numbers, where a sliding window would not.
> Time is O(n), space is O(n)."

## Sources

- Rubrik doc and SDE2 pack (Dharini's files), for the question links (B15 note: "secondary source" in the pack).
- Technique is standard textbook / interview content. LeetCode numbers checked in [doocs/leetcode](https://github.com/doocs/leetcode) (0303, 0560, 0525, 0238, 1094 as `1094.Car Pooling`).
