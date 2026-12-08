# G05. Quick Sort and Merge Sort From Scratch (and Quickselect)

> Source: Rubrik interview doc, topic "Sorting and searching (QuickSort, MergeSort, Binary Search)". LeetCode shapes, number and title checked in the doocs/leetcode GitHub folder listing (I did not open the LeetCode pages): LC 912 "Sort an Array", LC 215 "Kth Largest Element in an Array". Difficulty: not rated in the pack [GUESS: medium].
> Theory: [lesson 09](../lessons/09-sorting.md), [lesson 10](../lessons/10-binary-search.md), [lesson 12](../lessons/12-math-and-randomness.md) (random numbers). Related: [B17](B17-smallest-difference-pair.md). Back to [index](00-index.md).

## 1. The prompt (my words)

Write these without calling `sorted()` or `list.sort()`:

1. `merge_sort(a)`: return a sorted copy. Equal items must keep their old order (stable).
2. `quick_sort(a)`: sort a copy. Avoid the slow worst case.
3. `quickselect_kth_largest(a, k)`: return the k-th largest value without sorting everything.

Then explain stability, the worst case, and why a random pivot helps.

## 2. What the interviewer tests

- Can you write both sorts with no off-by-one errors?
- Do you know stable vs not stable, and why it matters?
- Do you know quick sort's worst case is O(n^2) and how a random pivot makes it unlikely?
- Can you get the k-th largest in O(n) average?
- Do you know why Python's `sorted()` is a different algorithm (Timsort)? I know it is stable and mixes merge and insertion ideas. I did not read the CPython source for this file.

## 3. Clarifying questions

| Question | Default answer I assume |
|---|---|
| In place or a copy? | Return a new list. Quick sort is still in place on its copy. |
| Duplicates? | Yes, many. |
| Types? | Ints, or anything comparable. |
| Stable? | Merge sort yes. For quick sort I say it is not. |
| k range? | 1 <= k <= n. Duplicates count: [3, 3] with k = 2 gives 3. |
| Extra memory allowed? | Merge sort uses O(n). Quick sort uses O(log n). |

## 4. Assumptions

- Single thread, list fits in memory.
- `random.randint` is fine for pivots.
- Only `<`, `<=`, `>`, `==` on items.

## 5. Brute force

Insertion sort: grow a sorted left part and shift bigger items right. For the k-th largest, sort everything and read from the end.

```python
def insertion_sort(a):
    # Brute force: grow a sorted prefix, shift bigger items right. O(n^2).
    a = list(a)
    for i in range(1, len(a)):
        x = a[i]
        j = i - 1
        # Strict > keeps equal items in their old order (stable).
        while j >= 0 and a[j] > x:
            a[j + 1] = a[j]
            j -= 1
        a[j + 1] = x
    return a


def kth_largest_brute(a, k):
    # Sort everything, then read from the end. O(n log n).
    return sorted(a)[len(a) - k]


if __name__ == "__main__":
    assert insertion_sort([5, 2, 4, 6, 1, 3]) == [1, 2, 3, 4, 5, 6]
    assert insertion_sort([]) == [] and insertion_sort([1]) == [1]
    assert insertion_sort([2, 2, 1]) == [1, 2, 2]
    assert kth_largest_brute([3, 2, 1, 5, 6, 4], 2) == 5
    print("insertion", insertion_sort([5, 2, 4, 6, 1, 3]), "2nd largest", kth_largest_brute([3, 2, 1, 5, 6, 4], 2))
```

Test run:

```text
insertion [1, 2, 3, 4, 5, 6] 2nd largest 5
```

Complexity: insertion sort O(n^2) time, O(1) extra space, stable. Sort-then-read is O(n log n).

## 6. Thought process

| Step | Thought |
|---|---|
| 1 | Insertion sort moves items one place at a time. Far items travel far. |
| 2 | **Divide and conquer.** Cut the list in half, sort each half, then merge two sorted lists in one pass. That is merge sort. |
| 3 | **Other split.** Pick a pivot. Put smaller items left and bigger items right. Then sort each side. That is quick sort. |
| 4 | Quick sort is fast when the pivot lands near the middle. If the pivot is always the smallest or largest, one side is empty and the work is n + (n-1) + ... = n^2 / 2. |
| 5 | A random pivot makes the bad case very unlikely, whatever the input. |
| 6 | For the k-th largest, I only need the side that holds the answer. Sorting both sides is wasted work. That is quickselect. |

Picture: sorting a stack of exam papers. Merge sort: split into two piles, sort each, then merge by always taking the smaller top paper. Quick sort: pick one paper, put lower scores on the left table and higher on the right, repeat.

**Stability.** Stable means two items with equal keys keep their old order. Think of a table sorted by name, then sorted by grade: with a stable sort, students with the same grade stay in name order. Merge sort is stable if, on a tie, it takes from the left half first (`<=`). Standard quick sort is not stable, because swaps move equal items across each other.

**Three-way partition.** Items equal to the pivot go in the middle and are never touched again. This avoids bad behavior when many items are equal.

## 7. Optimal code

```python
import random


def merge_sort(a, key=lambda x: x):
    # Stable: on a tie we take from the LEFT half first.
    if len(a) <= 1:
        return list(a)
    mid = len(a) // 2
    left = merge_sort(a[:mid], key)
    right = merge_sort(a[mid:], key)
    out = []
    i = j = 0
    while i < len(left) and j < len(right):
        # <= is what makes it stable.
        if key(left[i]) <= key(right[j]):
            out.append(left[i])
            i += 1
        else:
            out.append(right[j])
            j += 1
    out.extend(left[i:])
    out.extend(right[j:])
    return out


def quick_sort(a, rng=random, counter=None):
    # In place, iterative on the smaller side so the stack stays O(log n).
    a = list(a)
    stack = [(0, len(a) - 1)]
    while stack:
        lo, hi = stack.pop()
        while lo < hi:
            p = rng.randint(lo, hi)
            pv = a[p]
            # Three-way partition: < pv, == pv, > pv. Many equal keys are safe.
            lt, i, gt = lo, lo, hi
            while i <= gt:
                if counter is not None:
                    counter[0] += 1
                if a[i] < pv:
                    a[lt], a[i] = a[i], a[lt]
                    lt += 1
                    i += 1
                elif a[i] > pv:
                    a[i], a[gt] = a[gt], a[i]
                    gt -= 1
                else:
                    i += 1
            # Push the bigger side, loop on the smaller side.
            if lt - lo < hi - gt:
                stack.append((gt + 1, hi))
                hi = lt - 1
            else:
                stack.append((lo, lt - 1))
                lo = gt + 1
    return a


def count_compares_first_pivot(a):
    # Naive version for the demo only: pivot is always the first item.
    # Counts one comparison per item per partition. Sorted input is the worst case.
    total = 0
    stack = [list(a)]
    while stack:
        part = stack.pop()
        if len(part) <= 1:
            continue
        pv = part[0]
        total += len(part) - 1
        stack.append([x for x in part[1:] if x < pv])
        stack.append([x for x in part[1:] if x >= pv])
    return total


def quickselect_kth_largest(a, k, rng=random):
    # Average O(n): keep only the side that holds the answer.
    cur = list(a)
    # Index of the answer if cur were sorted ascending.
    target = len(cur) - k
    while True:
        pv = cur[rng.randrange(len(cur))]
        less = [x for x in cur if x < pv]
        equal = [x for x in cur if x == pv]
        greater = [x for x in cur if x > pv]
        if target < len(less):
            cur = less
        elif target < len(less) + len(equal):
            return pv
        else:
            target -= len(less) + len(equal)
            cur = greater


if __name__ == "__main__":
    data = [5, 2, 4, 6, 1, 3, 2]
    assert merge_sort(data) == sorted(data)
    assert quick_sort(data) == sorted(data)
    assert merge_sort([]) == [] and quick_sort([]) == []
    assert quick_sort([1]) == [1]
    print("merge", merge_sort(data), "quick", quick_sort(data))
    assert quickselect_kth_largest([3, 2, 1, 5, 6, 4], 2) == 5
    assert quickselect_kth_largest([3, 2, 3, 1, 2, 4, 5, 5, 6], 4) == 4
    assert quickselect_kth_largest([7], 1) == 7
    print("2nd largest", quickselect_kth_largest([3, 2, 1, 5, 6, 4], 2))
    # Stability: sort pairs by the first value only.
    pairs = [(1, "a"), (0, "b"), (1, "c"), (0, "d"), (1, "e")]
    got = merge_sort(pairs, key=lambda p: p[0])
    assert got == sorted(pairs, key=lambda p: p[0])
    print("stable merge:", got)
    # Worst case: first element as pivot on sorted input of 1,500 items.
    n = 1500
    worst = count_compares_first_pivot(range(n))
    rand = [0]
    quick_sort(list(range(n)), counter=rand, rng=random.Random(1))
    print("comparisons n=1500 sorted input: first pivot", worst, "random pivot", rand[0])
    assert worst == n * (n - 1) // 2 and worst > 20 * rand[0]
    # Random tests against sorted().
    rng = random.Random(9)
    for _ in range(500):
        arr = [rng.randint(-5, 5) for _ in range(rng.randint(0, 30))]
        assert merge_sort(arr) == sorted(arr)
        assert quick_sort(arr, rng=rng) == sorted(arr)
        if arr:
            k = rng.randint(1, len(arr))
            assert quickselect_kth_largest(arr, k, rng=rng) == sorted(arr)[len(arr) - k]
    print("500 random arrays match sorted(); quickselect matches too")
```

## 8. Dry run

Merge sort on [5, 2, 4, 6]:

| Step | Left | Right | Result |
|---|---|---|---|
| split | [5, 2] | [4, 6] | |
| split | [5] [2] | [4] [6] | |
| merge | [5] [2] | | [2, 5] |
| merge | [4] [6] | | [4, 6] |
| merge | [2, 5] | [4, 6] | 2 vs 4 take 2; 5 vs 4 take 4; 5 vs 6 take 5; then 6. Result [2, 4, 5, 6] |

Quickselect, `[3, 2, 1, 5, 6, 4]`, k = 2, target index 4 (in sorted order). Say the pivot is 4: less = [3, 2, 1] (3 items), equal = [4] (1 item), greater = [5, 6]. Target 4 is not below 3 and not below 4, so go right: target becomes 4 - 4 = 0, list [5, 6]. Say the pivot is 6: less = [5], equal = [6]. Target 0 is below 1, so go left: [5]. Pivot 5, equal. Answer 5. (The real run uses random pivots, but any pivot gives 5.)

## 9. Tests and real output

In the script: an array with a duplicate, empty and one-item lists, quickselect examples (k = 2 gives 5; k = 4 on 9 items with duplicates gives 4; one item), a stability check with pairs sorted by the first value only, a worst-case count, and 500 random arrays (values -5 to 5, length 0 to 30, seed 9) compared with `sorted()` for both sorts and with `sorted(arr)[n - k]` for quickselect.

Test run:

```text
merge [1, 2, 2, 3, 4, 5, 6] quick [1, 2, 2, 3, 4, 5, 6]
2nd largest 5
stable merge: [(0, 'b'), (0, 'd'), (1, 'a'), (1, 'c'), (1, 'e')]
comparisons n=1500 sorted input: first pivot 1124250 random pivot 18464
500 random arrays match sorted(); quickselect matches too
```

The worst-case line counts comparisons for n = 1500 already-sorted numbers. The naive first-item pivot used 1,124,250, which is exactly n * (n-1) / 2. The random pivot with the 3-way partition used 18,464 on the same input. The first number comes from a simple list-based partition written for the demo only, so the two numbers compare the pivot rule and my two partition styles together. I make the point as "first pivot goes quadratic on sorted input", not as a precise ratio.

## 10. Complexity

| | Time | Extra space | Stable |
|---|---|---|---|
| Insertion sort | O(n^2) | O(1) | yes |
| Merge sort | O(n log n) always | O(n) | yes |
| Quick sort, random pivot | O(n log n) expected, O(n^2) worst case (very unlikely) | O(log n) with the smaller-side-first loop | no |
| Quickselect | O(n) expected, O(n^2) worst case | O(n) in my list version (an in-place version uses O(1)) | not applicable |

My quickselect builds new lists for less, equal and greater. That is simple and short. The in-place Lomuto or Hoare version saves memory but has more pointer bugs. I say that and offer to write it if asked.

## 11. How to present it in 45 minutes

| Minutes | What I do and say |
|---|---|
| 0-5 | Ask section 3 questions. Ask which sort first. |
| 5-10 | Insertion sort, O(n^2). |
| 10-15 | Explain divide and conquer. Pick merge sort first because it has no bad case. |
| 15-25 | Write `merge_sort`. |
| 25-35 | Write quick sort (3-way, random pivot). Explain the smaller-side loop. |
| 35-40 | Write quickselect (6 lines). |
| 40-45 | Test with duplicates and empty list. Follow-ups. |

If the interviewer asks for only one sort, I write merge sort, then talk about quick sort.

## 12. Follow-ups with spoken answers

**Why is quick sort often faster than merge sort in practice?**
"Quick sort works in place and touches memory in order, so it uses the CPU cache well. Merge sort copies into new lists. I know this as common teaching. I did not measure it here, and in Python the difference is small next to the interpreter cost."

**Sort 100 GB with 4 GB of RAM?**
"External merge sort. Sort chunks that fit in memory (say 2 GB), write each to disk, then merge them with a k-way merge using a heap that holds one item per chunk. That is also how disk-based databases sort."

**Why is quick sort not stable? Can I make it stable?**
"The swaps jump over equal items. I can add the original index as a tie-breaker, which costs O(n) extra memory. Or use merge sort."

**What is the worst case and how do I avoid it?**
"A bad pivot each time gives n squared. Sorted input with a first-item pivot does it, and my demo shows 1,124,250 comparisons for n = 1500. A random pivot makes it very unlikely. Median-of-three helps in practice. A median-of-medians pivot gives O(n) worst-case select, but it is complex and I have not coded it."

**When do I choose which?**
"If I need stable, or guaranteed O(n log n), merge sort. If memory is tight and average time is enough, quick sort. For small ranges, insertion sort is often faster, and real libraries switch to it. I know this as general practice."

**k-th largest with a heap instead?**
"A min-heap of size k: O(n log k) time, O(k) space. It also works on a stream. Quickselect is O(n) average but needs all data in memory. See [lesson 08](../lessons/08-heaps-and-priority-queues.md)."

**Count inversions?**
"Add a counter in the merge step: when I take from the right half, all remaining left items are inversions. It is O(n log n). I have not coded it in this file."

## 13. Common mistakes

- `mid` off by one, or a base case `len <= 1` missing: infinite recursion.
- `<` instead of `<=` in the merge. The sort works but is not stable.
- A two-way partition with many equal items: O(n^2).
- Recursing on the larger side first: deep stack on bad input.
- `k` mixed up with the index: the k-th largest is index `n - k` in ascending order.
- Mutating the input list when the caller expects a copy.
- Using `random` once at import and forgetting seeds in tests, so a failure cannot be repeated. My tests pass a seeded `Random`.

## 14. Say it like this

"My slow idea is insertion sort, O of n squared. Better: divide and conquer.

Merge sort splits the list in half, sorts each half and merges. When two keys are equal I take the left one, so it is stable. It is O of n log n in every case and uses O of n memory.

Quick sort picks a random pivot and splits into smaller, equal and bigger. Equal items stay in the middle, so duplicates are safe. A bad pivot gives O of n squared, and the random pivot makes that very unlikely. I loop on the smaller side and push the bigger side, so the stack is O of log n.

For the k-th largest, I do the same split but go into only one side. That is O of n on average.

I tested 500 random arrays against sorted, and checked stability with pairs."
