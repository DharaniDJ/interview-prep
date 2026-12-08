# 03. Arrays, strings, two pointers, sliding window

Previous: [02](02-big-o-time-and-space.md). Next: [04](04-prefix-sums-and-difference-arrays.md). [Index](00-index.md).

## 1. The idea in plain words

An array is a row of boxes with numbers, and you can jump to any box by its index in O(1). A string is a row of characters. In Python a string cannot be changed (immutable), so "changing" it means building a new one.

Two pointers: use two indexes instead of a nested loop. Each pointer only moves in one direction, so the total work is O(n).

Sliding window: keep a range `[left, right]` of the array. Move `right` to add an item. Move `left` to remove an item. Keep a running value (sum, count, set) for the window, so you never re-scan it.

## 2. Real-life analogy

- Opposite-end pointers: two people walk toward each other from both ends of a hallway to find a pair that matches a target.
- Sliding window: a camera frame moving over a long film strip. You do not rewatch the old frames. You drop the frame leaving on the left and add the frame entering on the right.

## 3. Diagrams

Opposite pointers on a sorted array, looking for sum = 9:

```text
index:   0  1  2   3   4
value:   1  3  4   7  11
         L              R     1+11=12 > 9  -> move R left
         L          R         1+7 = 8  < 9  -> move L right
            L       R         3+7 = 10 > 9  -> move R left
            L    R            3+4 = 7  < 9 ... (no pair) 
```

Variable sliding window (longest without repeat), string `abcabcbb`:

```mermaid
flowchart LR
    A["right adds char"] --> B{"window valid?"}
    B -- yes --> C["update best answer"]
    B -- no --> D["left moves right,\nremove char, until valid"]
    D --> B
    C --> E["right + 1"]
    E --> A
```

## 4. Signals in the problem

| You see | Think |
|---|---|
| "sorted array", "find a pair/triple with sum" | Opposite pointers |
| "in place", "remove duplicates", "move zeros" | Fast and slow pointers (write index and read index) |
| "longest / shortest substring or subarray with a rule" | Sliding window |
| "contiguous", "window of size k", "last k items" | Sliding window |
| "palindrome" | Pointers from both ends, or expand from the centre |
| Array has negative numbers and the rule is a sum | Sliding window may fail. Try prefix sums + hash map ([04](04-prefix-sums-and-difference-arrays.md)) |

Why negatives break the window: for "sum >= target" the window works only if adding items never lowers the sum. With negatives, moving `right` can lower the sum, so you cannot decide when to move `left`.

## 5. Template 1: opposite pointers

Steps: sort (if needed), put `lo` at the start and `hi` at the end, compare, move one.

Brute force: all pairs, O(n^2). Better: sorted + pointers, O(n) after an O(n log n) sort.

## 6. Template 2: fast and slow pointers (in place)

`write` is where the next kept item goes. `read` scans. Keep an item if it passes the rule.

## 7. Template 3: sliding window (variable size)

```text
left = 0
for right in range(n):
    add a[right] to window
    while window is bad:
        remove a[left] from window
        left += 1
    update answer using the window [left, right]
```

Each index enters once and leaves once, so the work is 2n, which is O(n).

Fixed size k: same loop, but drop `a[right - k]` when `right >= k`.

## 8. Code

```python
import random
from collections import defaultdict


# ---------- 1. Opposite pointers: pair with sum in a sorted list ----------

# Brute force: every pair, O(n^2).
def pair_sum_sorted_brute(a, target):
    for i in range(len(a)):
        for j in range(i + 1, len(a)):
            if a[i] + a[j] == target:
                return (i, j)
    return None


# Better: two pointers, O(n) time, O(1) space.
def pair_sum_sorted(a, target):
    lo, hi = 0, len(a) - 1
    while lo < hi:
        s = a[lo] + a[hi]
        if s == target:
            return (lo, hi)
        # Sum too small: the only way to grow it is a bigger left value.
        if s < target:
            lo += 1
        else:
            hi -= 1
    return None


# Container with most water (LeetCode 11): always move the shorter wall.
def max_area(height):
    lo, hi = 0, len(height) - 1
    best = 0
    while lo < hi:
        area = (hi - lo) * min(height[lo], height[hi])
        best = max(best, area)
        # The shorter wall limits the area, so moving the taller one cannot help.
        if height[lo] < height[hi]:
            lo += 1
        else:
            hi -= 1
    return best


def max_area_brute(height):
    best = 0
    for i in range(len(height)):
        for j in range(i + 1, len(height)):
            best = max(best, (j - i) * min(height[i], height[j]))
    return best


# ---------- 2. Fast and slow: remove duplicates from a sorted list in place ----------

# Returns the new length. The first part of the list holds the unique values.
def remove_duplicates_sorted(a):
    if not a:
        return 0
    write = 1
    for read in range(1, len(a)):
        # A new value: keep it at the write position.
        if a[read] != a[write - 1]:
            a[write] = a[read]
            write += 1
    return write


# ---------- 3. Sliding window, variable size ----------

# Longest substring without repeating characters (LeetCode 3).
def longest_unique_substring(s):
    # last_seen maps a character to the index where we last saw it.
    last_seen = {}
    left = 0
    best = 0
    for right, ch in enumerate(s):
        # If ch is inside the current window, jump left past its old place.
        if ch in last_seen and last_seen[ch] >= left:
            left = last_seen[ch] + 1
        last_seen[ch] = right
        best = max(best, right - left + 1)
    return best


def longest_unique_brute(s):
    best = 0
    for i in range(len(s)):
        seen = set()
        for j in range(i, len(s)):
            if s[j] in seen:
                break
            seen.add(s[j])
            best = max(best, j - i + 1)
    return best


# Shortest subarray with sum >= target, all numbers positive (LeetCode 209).
def min_subarray_len(target, nums):
    left = 0
    total = 0
    best = len(nums) + 1
    for right, x in enumerate(nums):
        total += x
        # Shrink while the window is still good, to find the shortest.
        while total >= target:
            best = min(best, right - left + 1)
            total -= nums[left]
            left += 1
    return 0 if best == len(nums) + 1 else best


def min_subarray_len_brute(target, nums):
    best = len(nums) + 1
    for i in range(len(nums)):
        total = 0
        for j in range(i, len(nums)):
            total += nums[j]
            if total >= target:
                best = min(best, j - i + 1)
                break
    return 0 if best == len(nums) + 1 else best


# ---------- 4. Sliding window, fixed size: max sum of k items ----------

def max_sum_k(nums, k):
    if k > len(nums) or k <= 0:
        return None
    window = sum(nums[:k])
    best = window
    for right in range(k, len(nums)):
        # Add the entering item, drop the leaving item.
        window += nums[right] - nums[right - k]
        best = max(best, window)
    return best


# ---------- 5. Window with counts: longest run with at most k distinct chars ----------

def longest_k_distinct(s, k):
    if k == 0:
        return 0
    count = defaultdict(int)
    left = 0
    best = 0
    for right, ch in enumerate(s):
        count[ch] += 1
        # Too many distinct letters: shrink from the left.
        while len(count) > k:
            count[s[left]] -= 1
            if count[s[left]] == 0:
                del count[s[left]]
            left += 1
        best = max(best, right - left + 1)
    return best


if __name__ == "__main__":
    assert pair_sum_sorted([1, 3, 4, 7, 11], 11) == (2, 3)
    assert pair_sum_sorted([1, 3, 4, 7, 11], 9) is None
    assert pair_sum_sorted([], 1) is None
    assert max_area([1, 8, 6, 2, 5, 4, 8, 3, 7]) == 49
    assert max_area([1, 1]) == 1
    arr = [1, 1, 2, 2, 2, 3]
    k = remove_duplicates_sorted(arr)
    assert k == 3 and arr[:k] == [1, 2, 3]
    assert remove_duplicates_sorted([]) == 0
    assert longest_unique_substring("abcabcbb") == 3
    assert longest_unique_substring("bbbbb") == 1
    assert longest_unique_substring("pwwkew") == 3
    assert longest_unique_substring("") == 0
    assert min_subarray_len(7, [2, 3, 1, 2, 4, 3]) == 2
    assert min_subarray_len(100, [1, 2, 3]) == 0
    assert max_sum_k([1, 4, 2, 10, 2, 3, 1, 0, 20], 4) == 24
    assert max_sum_k([1], 2) is None
    assert longest_k_distinct("eceba", 2) == 3
    assert longest_k_distinct("aa", 1) == 2
    assert longest_k_distinct("abc", 0) == 0

    # Stress tests against brute force on small random inputs.
    random.seed(7)
    for _ in range(1500):
        a = sorted(random.randint(-6, 6) for _ in range(random.randint(0, 8)))
        t = random.randint(-10, 10)
        p, q = pair_sum_sorted(a, t), pair_sum_sorted_brute(a, t)
        assert (p is None) == (q is None), (a, t)
        if p:
            assert a[p[0]] + a[p[1]] == t and p[0] < p[1]
        h = [random.randint(0, 9) for _ in range(random.randint(2, 8))]
        assert max_area(h) == max_area_brute(h), h
        s = "".join(random.choice("abc") for _ in range(random.randint(0, 10)))
        assert longest_unique_substring(s) == longest_unique_brute(s), s
        nums = [random.randint(1, 5) for _ in range(random.randint(0, 9))]
        tg = random.randint(1, 20)
        assert min_subarray_len(tg, nums) == min_subarray_len_brute(tg, nums), (tg, nums)
    print("pair in [1, 3, 4, 7, 11] for 11:", pair_sum_sorted([1, 3, 4, 7, 11], 11))
    print("max area:", max_area([1, 8, 6, 2, 5, 4, 8, 3, 7]))
    print("longest unique in abcabcbb:", longest_unique_substring("abcabcbb"))
    print("shortest subarray for 7:", min_subarray_len(7, [2, 3, 1, 2, 4, 3]))
    print("max sum of 4:", max_sum_k([1, 4, 2, 10, 2, 3, 1, 0, 20], 4))
    print("all ok")
```
Test run (pass):

```text
pair in [1, 3, 4, 7, 11] for 11: (2, 3)
max area: 49
longest unique in abcabcbb: 3
shortest subarray for 7: 2
max sum of 4: 24
all ok
```


Complexity summary:

| Function | Time | Space |
|---|---|---|
| `pair_sum_sorted` | O(n) | O(1) |
| `max_area` | O(n) | O(1) |
| `remove_duplicates_sorted` | O(n) | O(1) |
| `longest_unique_substring` | O(n) | O(min(n, alphabet)) |
| `min_subarray_len` | O(n) (each index enters once, leaves once) | O(1) |
| `max_sum_k` | O(n) | O(1) |
| `longest_k_distinct` | O(n) | O(k) |

## 9. Worked example: dry run of `longest_unique_substring("abcabcbb")`

| right | ch | last_seen[ch] before | left after | window | best |
|---|---|---|---|---|---|
| 0 | a | none | 0 | a | 1 |
| 1 | b | none | 0 | ab | 2 |
| 2 | c | none | 0 | abc | 3 |
| 3 | a | 0 (>= left 0) | 1 | bca | 3 |
| 4 | b | 1 (>= 1) | 2 | cab | 3 |
| 5 | c | 2 (>= 2) | 3 | abc | 3 |
| 6 | b | 4 (>= 3) | 5 | cb | 3 |
| 7 | b | 6 (>= 5) | 7 | b | 3 |

Answer 3. Note the check `last_seen[ch] >= left`: an old index that is left of the window must be ignored. Dropping that check is the most common bug here (try `"abba"`).

## 10. Worked example: container with most water

Heights `[1, 8, 6, 2, 5, 4, 8, 3, 7]`. Start `lo=0, hi=8`: area = 8 * min(1,7) = 8. The left wall (1) is shorter, so `lo=1`. Now area = 7 * min(8,7) = 49. This is the best. The rest of the run cannot beat it. Why is it safe to move the short wall? Any pair that keeps the short wall and moves the other side inward has a smaller width and cannot have a taller limit, so it is never better. We lose no answer.

## 11. Common mistakes

1. Window: forgetting to remove the left item when `left` moves (the running sum or count goes wrong).
2. Using `if` instead of `while` when shrinking. One removal may not be enough.
3. Sliding window with negative numbers for a sum rule (see Signals).
4. Off-by-one in the window length: it is `right - left + 1`.
5. Two pointers on an unsorted array.
6. In Python, slicing `s[i:j]` inside a loop. Each slice copies, so the cost becomes O(n^2).
7. Building strings with `+=` in a loop. Use a list and `"".join`.
8. Forgetting the empty input and `k > n` cases.

## 12. How it shows up in the interview

| Question file | Connection |
|---|---|
| [B02 min absolute difference, last k of a stream](../example-questions/B02-min-abs-difference-last-k-stream.md) | The pack lists it as Tier 2: a window over the last k items. Needs a sorted structure for the window as well (see [08](08-heaps-and-priority-queues.md) and lesson 10) |
| [B17 smallest difference pair](../example-questions/B17-smallest-difference-pair.md) | The pack says: sort + two pointers on two arrays |
| [T04 3Sum and 4Sum](../example-questions/T04-3sum-and-4sum.md) | Sort, fix one or two items, then opposite pointers. Its file's own list says "Sort plus two pointers" |
| [T02 candy crush](../example-questions/T02-candy-crush.md) | A 2D grid simulation: scan rows and columns for runs of 3 or more, crush, drop, repeat (read from the T02 file) |
| [B08 min moves to make palindrome](../example-questions/B08-min-moves-make-palindrome.md) | Pointers from both ends of a string |
| [F03 distribute elements into two arrays II](../example-questions/F03-distribute-elements-two-arrays-ii.md) | Array handling with counting queries (see also [22](22-segment-tree-and-fenwick-tree.md)) |
| [T08 smallest string with swaps](../example-questions/T08-smallest-string-with-swaps.md) | String rebuilt from groups (see [18](18-topological-sort-and-union-find.md)) |

## 13. Practice problems

All numbers below were checked against the doocs/leetcode folder list.

1. LeetCode 11 Container With Most Water.
2. LeetCode 15 3Sum (sort, then pointers, skip duplicates).
3. LeetCode 3 Longest Substring Without Repeating Characters.
4. LeetCode 209 Minimum Size Subarray Sum.
5. LeetCode 76 Minimum Window Substring (window with a need-count).
6. LeetCode 238 Product of Array Except Self (left and right passes).
7. LeetCode 239 Sliding Window Maximum (needs a deque, see [07](07-stacks-queues-deques-monotonic.md)).
8. LeetCode 49 Group Anagrams (hash key, see [05](05-hash-tables-and-hash-functions.md)).

## 14. Follow-ups with spoken answers

| Question | Say it like this |
|---|---|
| Why is a sliding window O(n) when it has a `while` inside a `for`? | "Each index enters the window once and leaves once. `left` and `right` only move forward, so together they move at most 2n steps. The inner loop is not n steps every time." |
| Does the window work with negative numbers? | "Not for a sum rule like 'at least k'. Adding a number can lower the sum, so I cannot tell when to move `left`. I switch to prefix sums with a hash map of seen prefix values." |
| What if the data is a stream and I cannot index back? | "I keep only the window in a deque and the running value. The memory is the window size, not the stream size. For a max over the window I use a monotonic deque (lesson 07)." |
| Why sort for two pointers, and what does it cost? | "Sorting gives order, so one pointer moves up to grow the sum and the other moves down to shrink it. The sort is O(n log n). The scan is O(n). If I must keep the original indexes, I sort pairs of (value, index)." |
| How do you avoid copies when slicing strings? | "A slice like `s[i:j]` copies, so doing it in a loop makes O(n^2). I keep two indexes and work on the original string." |

## 15. Say it like this

> "The array is sorted, so I can use two pointers. One starts at the left, one at the right.
> If the sum is too small I move the left pointer, because only a bigger left value can raise it. If it is too big I move the right pointer.
> Each pointer moves one way only, so time is O(n) and space is O(1).
> For the window version: I grow the window with `right`. When the rule breaks, I shrink with `left` in a `while`. Each index goes in once and out once, so it is O(n), even though there is a loop inside a loop.
> Edge cases: empty input, k bigger than n, all same values."

## Sources

- Rubrik doc and SDE2 pack (Dharini's files), for the interview links.
- Pattern names and problems: standard interview content. LeetCode numbers checked in [doocs/leetcode](https://github.com/doocs/leetcode) folder names (0003, 0011, 0015, 0049, 0076, 0209, 0238, 0239).
