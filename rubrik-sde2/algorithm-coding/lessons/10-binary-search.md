# 10. Binary search

The Rubrik doc names Binary Search under Sorting & Searching. The pack lists "hash map plus binary search" as a DSA pattern, and "Version list + binary search" appears in its system-coding bank (for snapshot-style questions).

Previous: [09](09-sorting.md). Next: [11](11-bit-manipulation.md). [Index](00-index.md).

## 1. The idea in plain words

Binary search finds a spot in a sorted list in O(log n). Look at the middle. It tells you to throw away half. Repeat.

The deeper idea is more general. You have a yes/no test over positions or numbers. The test is `False False False True True True`. Binary search finds the first `True`. This works on any "monotone" test, not only on sorted arrays. That is **search on the answer**.

Use one rule for everything: **find the first index where `pred(i)` is true**. Then:

| Question | pred(i) |
|---|---|
| lower bound of x (first a[i] >= x) | `a[i] >= x` |
| upper bound of x (first a[i] > x) | `a[i] > x` |
| exact match | lower bound, then check equality |
| count of x | upper bound minus lower bound |

## 2. Real-life analogy

Guess a number between 1 and 100. Your friend says "higher" or "lower". You always guess 50, then 25 or 75, and so on. 7 guesses are enough (2^7 = 128).

Search on the answer: "What is the smallest truck size that can carry all boxes in 5 trips?" You do not scan sizes one by one. You try 100, "too small"; try 200, "ok"; try 150 and so on.

## 3. Diagram

```text
a = [1, 3, 3, 3, 7]    x = 3
index:  0  1  2  3  4  5(end)
a[i]>=3: F  T  T  T  T
lower_bound = 1 (first True)
a[i]>3 : F  F  F  F  T
upper_bound = 4
count of 3 = 4 - 1 = 3
```

```mermaid
flowchart LR
    A["lo, hi"] --> B{"lo < hi"}
    B -- no --> R["answer = lo"]
    B -- yes --> C["mid = (lo+hi)//2"]
    C --> D{"pred(mid)"}
    D -- true --> E["hi = mid"]
    D -- false --> F["lo = mid + 1"]
    E --> B
    F --> B
```

## 4. Signals in a problem

- Sorted array, or "sorted after some change" (rotated).
- "Minimum X such that...", "maximum X such that..." and you can check a given X quickly (search on the answer). Examples: capacity, speed, time, distance.
- "O(log n)" is written in the problem.
- Prefix sums or a version list sorted by time: find the last version at or before time t (bisect).
- Large range (up to 1e9 or 1e18) and a quick check: binary search over values.

## 5. Template code

Contents: linear scan (brute force), `lower_bound`, `upper_bound`, `find`, a generic `first_true`, ship packages in D days, Koko-style eating speed, rotated search, rotated minimum, integer square root, and the `bisect` module (including `key=` from Python 3.10).

```python
import bisect
import random


# Brute force: scan left to right. O(n).
def linear_find(a, x):
    for i, v in enumerate(a):
        if v == x:
            return i
    return -1


# lower_bound: first index i with a[i] >= x. Range is [lo, hi): hi is exclusive.
def lower_bound(a, x):
    lo, hi = 0, len(a)
    while lo < hi:
        mid = (lo + hi) // 2
        if a[mid] < x:
            lo = mid + 1
        else:
            hi = mid
    return lo


# upper_bound: first index i with a[i] > x.
def upper_bound(a, x):
    lo, hi = 0, len(a)
    while lo < hi:
        mid = (lo + hi) // 2
        if a[mid] <= x:
            lo = mid + 1
        else:
            hi = mid
    return lo


# Exact match built on lower_bound.
def find(a, x):
    i = lower_bound(a, x)
    return i if i < len(a) and a[i] == x else -1


# Generic "first True" search. pred must be False...False True...True.
def first_true(lo, hi, pred):
    # answer is in [lo, hi]; hi means "none found"
    while lo < hi:
        mid = (lo + hi) // 2
        if pred(mid):
            hi = mid
        else:
            lo = mid + 1
    return lo


# Search on the answer: smallest ship capacity to move all packages in `days` days.
def ship_within_days(weights, days):
    def ok(cap):
        used, cur = 1, 0
        for w in weights:
            if cur + w > cap:
                used += 1
                cur = 0
            cur += w
        return used <= days

    return first_true(max(weights), sum(weights), ok)


# Search on the answer: smallest eating speed so that all piles finish in h hours.
def min_eating_speed(piles, h):
    return first_true(1, max(piles), lambda k: sum(-(-p // k) for p in piles) <= h)


# Rotated sorted array (distinct values): find index of x.
def search_rotated(a, x):
    lo, hi = 0, len(a) - 1
    while lo <= hi:
        mid = (lo + hi) // 2
        if a[mid] == x:
            return mid
        # left half is sorted
        if a[lo] <= a[mid]:
            if a[lo] <= x < a[mid]:
                hi = mid - 1
            else:
                lo = mid + 1
        # right half is sorted
        else:
            if a[mid] < x <= a[hi]:
                lo = mid + 1
            else:
                hi = mid - 1
    return -1


# Minimum of a rotated sorted array (distinct values).
def rotated_min(a):
    lo, hi = 0, len(a) - 1
    while lo < hi:
        mid = (lo + hi) // 2
        if a[mid] > a[hi]:
            lo = mid + 1
        else:
            hi = mid
    return a[lo]


# Floor of the square root without float errors.
def isqrt(n):
    return first_true(0, n + 1, lambda m: m * m > n) - 1


if __name__ == "__main__":
    random.seed(3)
    for _ in range(500):
        a = sorted(random.randint(0, 15) for _ in range(random.randint(0, 20)))
        for x in range(-1, 17):
            assert lower_bound(a, x) == bisect.bisect_left(a, x)
            assert upper_bound(a, x) == bisect.bisect_right(a, x)
            assert (find(a, x) == -1) == (x not in a)
            if x in a:
                assert a[find(a, x)] == x
    assert ship_within_days([1, 2, 3, 4, 5, 6, 7, 8, 9, 10], 5) == 15
    assert min_eating_speed([3, 6, 7, 11], 8) == 4
    base = list(range(1, 12))
    for r in range(len(base)):
        rot = base[r:] + base[:r]
        assert rotated_min(rot) == 1
        for x in range(0, 13):
            got = search_rotated(rot, x)
            assert (got == -1) == (x not in rot)
            if got != -1:
                assert rot[got] == x
    for n in range(0, 200):
        assert isqrt(n) ** 2 <= n < (isqrt(n) + 1) ** 2
    # bisect with key= (Python 3.10+): search records by their id field
    recs = [(1, "a"), (4, "b"), (9, "c")]
    assert bisect.bisect_left(recs, 4, key=lambda r: r[0]) == 1
    # insort keeps a list sorted
    s = [1, 3, 5]
    bisect.insort(s, 4)
    assert s == [1, 3, 4, 5]
    a = [1, 3, 3, 3, 7]
    print("lower/upper bound of 3 in", a, "=", lower_bound(a, 3), upper_bound(a, 3))
    print("ship [1..10] in 5 days:", ship_within_days(list(range(1, 11)), 5), "| rotated search 0 in [4,5,6,7,0,1,2]:", search_rotated([4, 5, 6, 7, 0, 1, 2], 0))
    print("all binary search checks passed")
```

Test run:

```text
lower/upper bound of 3 in [1, 3, 3, 3, 7] = 1 4
ship [1..10] in 5 days: 15 | rotated search 0 in [4,5,6,7,0,1,2]: 4
all binary search checks passed
```

## 6. Thought process

1. **Brute force.** Scan the list, O(n). For search on the answer, try every value from the minimum up, O(range * check).
2. **Notice the order.** If x works then every bigger x works too? Then the answer line is `F F F T T T`.
3. **Write the loop with the one rule.** Range `[lo, hi)`. `hi` is one past the last candidate. `while lo < hi`. If `pred(mid)` then `hi = mid` else `lo = mid + 1`. When the loop ends, `lo == hi` is the first true (or "end" if none).

Off-by-one rules that never fail:

| Rule | Why |
|---|---|
| Use `lo < hi` with `hi = mid`, or `lo <= hi` with `hi = mid - 1`. Never mix. | Mixing loops forever. |
| `mid = (lo + hi) // 2` rounds down, so `lo = mid + 1` is required. | Else `lo` stays and it loops. |
| Python has no overflow, so `(lo + hi) // 2` is safe. In Java or C++ use `lo + (hi - lo) / 2`. | Say it to show you know. |
| The answer range includes the case "none found" (`hi = len(a)`). | Handle it after. |
| Check the answer range edges: smallest possible and largest possible answer. | Ship example: max(weights) to sum(weights). |

Complexity: O(log n) time, O(1) space. Search on the answer: O(log(range) * cost of check).

## 7. Worked examples with dry runs

**Lower bound, `a = [1, 3, 3, 3, 7]`, x = 3.** `lo=0, hi=5`.
- mid=2, a=3, not less than 3, so `hi=2`.
- mid=1, a=3, `hi=1`.
- mid=0, a=1 < 3, `lo=1`.
- `lo == hi == 1`. Answer 1.

**Upper bound, same list.** `lo=0, hi=5`.
- mid=2, 3 <= 3, `lo=3`.
- mid=4, 7 > 3, `hi=4`.
- mid=3, 3 <= 3, `lo=4`.
- Answer 4. So 3 appears 4 - 1 = 3 times.

**Ship packages, weights 1..10, 5 days.** Answer range is 10 (the heaviest box) to 55 (all in one day).
- Try 15: days are [1,2,3,4,5], [6,7], [8], [9], [10]. 5 days, ok.
- Try 14: [1,2,3,4], [5,6], [7], [8], [9], [10]. 6 days, too many.
- So the answer is 15. The check is O(n), and about log2(45) is 6 checks.

**Rotated search, `[4,5,6,7,0,1,2]`, x = 0.**
- lo=0, hi=6, mid=3 (7). Left half 4..7 is sorted. Is 0 in [4, 7)? No. `lo=4`.
- mid=5 (1). Left half 0..1 is sorted. Is 0 in [0, 1)? Yes. `hi=4`.
- mid=4 (0). Found at index 4.

**Rotated minimum.** Compare `a[mid]` with `a[hi]`. If `a[mid] > a[hi]` the minimum is to the right. Else it is at mid or left.

**The bisect module.** `bisect_left(a, x)` is our lower bound. `bisect_right(a, x)` is our upper bound. `insort(a, x)` inserts and keeps order, O(n) because of the shift. From Python 3.10 you can pass `key=` to search records. The key is applied to list items, not to `x`.

## 8. Common mistakes

- Infinite loop: `lo = mid` with `mid` rounded down.
- Using `lo <= hi` but `hi = mid`.
- Wrong answer range: forgetting the answer can be `len(a)` (insert at the end).
- Search on the answer when the test is not monotone. Check with a small example first.
- Binary search on a rotated array with duplicates. Worst case becomes O(n) [this is a known fact for the duplicate case; say it to the interviewer].
- Floating point search: loop a fixed 100 times instead of `while lo < hi`.
- Calling `bisect` on an unsorted list: no error, wrong answer.
- `list.insert` or `insort` is O(n). Do not call it "O(log n)".

## 9. How it shows up in the interview

- B02 min absolute difference among the last K stream items: keep a sorted window with `bisect`, check neighbours. [B02-min-abs-difference-last-k-stream](../example-questions/B02-min-abs-difference-last-k-stream.md).
- B18 snapshot array: store (snap_id, value) per index, `bisect` for the last snap at or before. [B18-snapshot-array](../example-questions/B18-snapshot-array.md), which links to the system-coding version [A17-snapshot-map](../../system-coding/example-questions/A17-snapshot-map.md).
- B03 range module: ranges kept sorted, found by binary search (or a segment tree). [B03-range-module-segment-tree](../example-questions/B03-range-module-segment-tree.md).
- T03 random pick with weight: prefix sums plus binary search. [T03-random-pick-with-weight](../example-questions/T03-random-pick-with-weight.md). See lesson [12](12-math-and-randomness.md).
- B17 smallest-difference pair: [B17-smallest-difference-pair](../example-questions/B17-smallest-difference-pair.md).
- Pack pattern "hash map plus binary search" (key to a sorted list of versions).

## 10. Practice problems

1. First and last position of a value in a sorted array (lower and upper bound).
2. Search insert position.
3. Find the minimum in a rotated sorted array.
4. Search in a rotated sorted array.
5. Split an array into k parts to minimise the largest sum (search on the answer).
6. Koko eating bananas style: smallest speed to finish in h hours.
7. Square root of an integer without `math.isqrt`.
8. Peak element in an array (compare `a[mid]` and `a[mid+1]`).

## 11. Say it like this

> Brute force is a linear scan, O(n). The array is sorted, so I use binary search, O(log n).
>
> I think of it as finding the first index where a test turns true. I keep `lo` and `hi` with `hi` one past the end. While `lo < hi` I take the middle. If the test is true I set `hi = mid`. If not, `lo = mid + 1`. At the end `lo` is the answer.
>
> For "smallest value that works" problems I binary search the answer. I write a check function that is O(n). Total is O(n log range).

## 12. Follow-ups

**Q1. Search in a rotated array with duplicates.**

> With duplicates, `a[lo] == a[mid] == a[hi]` tells me nothing about which half is sorted. In that case I move `lo` up by one and `hi` down by one. All other cases work as before. The worst case is O(n), for example an array of all equal numbers with one different. Without duplicates it is O(log n). (I did not write code for this case in the lesson. Try it as a practice item.)

**Q2. Search in a sorted 2D matrix, rows and columns both sorted.**

> If each row starts bigger than the last row ends, I treat the matrix as one sorted list of m times n items and binary search with `row = mid // n` and `col = mid % n`. That is O(log(m n)). If it is only sorted by row and by column, I start at the top-right corner. If the target is smaller I move left. If it is bigger I move down. That is O(m + n).

**Q3. Why `lo + (hi - lo) // 2` in some code?**

> In Java or C++ `lo + hi` can overflow a 32-bit int. Python ints do not overflow, so `(lo + hi) // 2` is safe. I still mention it to show I know.

**Q4. How do you know that search on the answer is allowed?**

> The check must be monotone: once it is true, it stays true for all bigger values (or the reverse). I test it on a small example first. If the check can flip back and forth, binary search gives wrong answers.
