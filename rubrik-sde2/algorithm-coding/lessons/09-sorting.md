# 09. Sorting

The Rubrik doc lists "Sorting & Searching (QuickSort, MergeSort, Binary Search)" under Algo Coding. Interviewers ask you to write quick sort or merge sort from scratch, or to use sorting as a first step (sort, then two pointers or binary search). The pack's B17 (smallest-difference pair) is "sort + two pointers".

Previous: [08](08-heaps-and-priority-queues.md). Next: [10](10-binary-search.md). [Index](00-index.md).

## 1. The idea in plain words

Sorting puts items in order. A comparison sort can never beat O(n log n) in the worst case. Why: n items have n! orders, and each yes/no comparison halves the choices at best, so you need about log2(n!) which is about n log n comparisons.

Two big ideas:

- **Divide and conquer by value (quick sort).** Pick a pivot. Move smaller items to its left, bigger to its right. Now the pivot is in its final place. Repeat on both sides.
- **Divide and conquer by position (merge sort).** Cut the list in half. Sort each half. Merge the two sorted halves.

Other sorts skip comparisons: counting sort and radix sort use the key's digits. They are O(n + k) but need small integer keys.

**Stable** means equal keys keep their input order. This matters when you sort by one field after another.

| Sort | Best | Average | Worst | Extra space | Stable |
|---|---|---|---|---|---|
| Insertion | n | n^2 | n^2 | 1 | yes |
| Quick (random pivot) | n log n | n log n | n^2 (very rare) | log n stack | no |
| Merge | n log n | n log n | n log n | n | yes |
| Heap | n log n | n log n | n log n | 1 (in place) | no |
| Counting | n + k | n + k | n + k | k | yes (if written so) |
| Radix (LSD) | d(n + b) | same | same | n + b | yes |
| Timsort (Python) | n | n log n | n log n | n | yes |

## 2. Real-life analogy

Quick sort: you sort a pile of exam papers. You pick one paper, score 60. You make two piles: "below 60" and "60 or more". Then you sort each pile the same way.

Merge sort: two friends each sort half of the pile. Then you stand at a table with two sorted stacks. You always take the smaller top paper. That is the merge.

Stable: you sorted papers by name, then you sort by class. A stable sort keeps names in order inside each class.

## 3. Diagram

```text
Quick sort, pivot = last item
[3, 6, 2, 5, 1]   pivot 1
 -> [1 | 6, 2, 5, 3]      1 is final
        pivot 3
 -> [1 | 2 | 3 | 5, 6]    3 is final
```

```mermaid
flowchart TD
    A["5 2 4 1"] --> B["5 2"]
    A --> C["4 1"]
    B --> D["2 5"]
    C --> E["1 4"]
    D --> F["1 2 4 5"]
    E --> F
```

## 4. Signals in a problem

- "Find the k-th / median / top k": sort, or quick select, or a heap (lesson 08).
- "Smallest difference", "closest pair", "merge intervals", "meeting rooms": sort first.
- "Count pairs with sum": sort and use two pointers.
- "Values are small integers (0..100) or fixed-width numbers": counting or radix sort.
- "Sort by many fields": use a tuple key.
- "Stable", "keep the original order for ties": merge sort or Python `sorted`.
- "Millions of items, memory is small": merge sort fits external sorting (sort chunks on disk, merge them). Interviewer may ask for this.

## 5. Template code

This script has: insertion sort (brute force), Lomuto and Hoare partitions, quick sort (random pivot, small-side recursion), quick sort Hoare, 3-way quick sort, **quickselect**, top-down and bottom-up merge sort, heap sort, counting sort, radix sort, and tests for stability and Python sort keys. The same idea with a full question write-up is in [G05-quicksort-mergesort-from-scratch](../example-questions/G05-quicksort-mergesort-from-scratch.md).

```python
import random
import heapq


# Brute force: insertion sort. O(n^2) time, O(1) space, stable.
def insertion_sort(a):
    a = list(a)
    for i in range(1, len(a)):
        x = a[i]
        j = i - 1
        # shift bigger items one step right
        while j >= 0 and a[j] > x:
            a[j + 1] = a[j]
            j -= 1
        a[j + 1] = x
    return a


# Lomuto partition: last item is the pivot. Simple, but slow on many equal keys.
def lomuto(a, lo, hi):
    pivot = a[hi]
    i = lo
    for j in range(lo, hi):
        if a[j] < pivot:
            a[i], a[j] = a[j], a[i]
            i += 1
    a[i], a[hi] = a[hi], a[i]
    return i


# Hoare partition: two pointers walk toward each other. About 3x fewer swaps.
def hoare(a, lo, hi):
    pivot = a[(lo + hi) // 2]
    i, j = lo - 1, hi + 1
    while True:
        i += 1
        while a[i] < pivot:
            i += 1
        j -= 1
        while a[j] > pivot:
            j -= 1
        if i >= j:
            return j
        a[i], a[j] = a[j], a[i]


# Quick sort with random pivot (Lomuto). Recurse on the smaller side,
# loop on the larger side, so stack depth stays O(log n).
def quick_sort(a):
    a = list(a)

    def sort(lo, hi):
        while lo < hi:
            r = random.randint(lo, hi)
            a[r], a[hi] = a[hi], a[r]
            p = lomuto(a, lo, hi)
            if p - lo < hi - p:
                sort(lo, p - 1)
                lo = p + 1
            else:
                sort(p + 1, hi)
                hi = p - 1

    sort(0, len(a) - 1)
    return a


# Quick sort with Hoare partition.
def quick_sort_hoare(a):
    a = list(a)

    def sort(lo, hi):
        if lo < hi:
            p = hoare(a, lo, hi)
            sort(lo, p)
            sort(p + 1, hi)

    sort(0, len(a) - 1)
    return a


# 3-way quick sort (Dutch flag). Equal keys are never touched again.
def quick_sort_3way(a):
    a = list(a)

    def sort(lo, hi):
        while lo < hi:
            pivot = a[random.randint(lo, hi)]
            lt, i, gt = lo, lo, hi
            while i <= gt:
                if a[i] < pivot:
                    a[lt], a[i] = a[i], a[lt]
                    lt += 1
                    i += 1
                elif a[i] > pivot:
                    a[i], a[gt] = a[gt], a[i]
                    gt -= 1
                else:
                    i += 1
            # a[lt..gt] equals pivot; sort the two sides
            if lt - lo < hi - gt:
                sort(lo, lt - 1)
                lo = gt + 1
            else:
                sort(gt + 1, hi)
                hi = lt - 1

    sort(0, len(a) - 1)
    return a


# Quickselect: k-th smallest (k = 0 is the smallest). Average O(n), worst O(n^2).
# Same 3-way partition as quick sort, but we keep only the side that holds k.
def quickselect(a, k):
    a = list(a)
    lo, hi = 0, len(a) - 1
    while True:
        if lo == hi:
            return a[lo]
        pivot = a[random.randint(lo, hi)]
        lt, i, gt = lo, lo, hi
        while i <= gt:
            if a[i] < pivot:
                a[lt], a[i] = a[i], a[lt]
                lt += 1
                i += 1
            elif a[i] > pivot:
                a[i], a[gt] = a[gt], a[i]
                gt -= 1
            else:
                i += 1
        # a[lt..gt] equals pivot: if k is inside, we are done
        if k < lt:
            hi = lt - 1
        elif k > gt:
            lo = gt + 1
        else:
            return pivot


# Merge two sorted lists. "<=" takes the left item on ties, so it is stable.
def merge(left, right):
    out = []
    i = j = 0
    while i < len(left) and j < len(right):
        if left[i] <= right[j]:
            out.append(left[i])
            i += 1
        else:
            out.append(right[j])
            j += 1
    out.extend(left[i:])
    out.extend(right[j:])
    return out


# Top-down merge sort. O(n log n) time, O(n) extra space, stable.
def merge_sort(a):
    if len(a) <= 1:
        return list(a)
    mid = len(a) // 2
    return merge(merge_sort(a[:mid]), merge_sort(a[mid:]))


# Bottom-up merge sort: merge runs of 1, 2, 4, 8 ... No recursion.
def merge_sort_bottom_up(a):
    a = list(a)
    n = len(a)
    width = 1
    while width < n:
        for lo in range(0, n, 2 * width):
            mid = min(lo + width, n)
            hi = min(lo + 2 * width, n)
            a[lo:hi] = merge(a[lo:mid], a[mid:hi])
        width *= 2
    return a


# Heap sort with heapq: O(n log n), not stable. (In place needs a hand-made heap.)
def heap_sort(a):
    h = list(a)
    heapq.heapify(h)
    return [heapq.heappop(h) for _ in range(len(h))]


# Counting sort for small integer keys 0..k-1. O(n + k).
def counting_sort(a, k):
    count = [0] * k
    for x in a:
        count[x] += 1
    out = []
    for v in range(k):
        out.extend([v] * count[v])
    return out


# Radix sort (LSD, base 10) for non-negative ints. Each pass must be stable.
def radix_sort(a):
    a = list(a)
    if not a:
        return a
    exp = 1
    while max(a) // exp > 0:
        buckets = [[] for _ in range(10)]
        for x in a:
            buckets[(x // exp) % 10].append(x)
        a = [x for b in buckets for x in b]
        exp *= 10
    return a


if __name__ == "__main__":
    random.seed(7)
    cases = [[], [1], [2, 1], [3, 3, 3], [5, 4, 3, 2, 1], [1, 2, 3, 4, 5]]
    for _ in range(300):
        n = random.randint(0, 40)
        cases.append([random.randint(-20, 20) for _ in range(n)])
    for c in cases:
        want = sorted(c)
        assert insertion_sort(c) == want
        assert quick_sort(c) == want
        assert quick_sort_hoare(c) == want
        assert quick_sort_3way(c) == want
        assert merge_sort(c) == want
        assert merge_sort_bottom_up(c) == want
        assert heap_sort(c) == want
    nonneg = [x for x in range(30)] + [5, 5, 12, 99, 100, 1000]
    random.shuffle(nonneg)
    assert radix_sort(nonneg) == sorted(nonneg)
    assert counting_sort([3, 1, 2, 1, 0, 3], 4) == [0, 1, 1, 2, 3, 3]

    # stability: sort by first letter only; merge sort keeps input order on ties
    pairs = [("b", 1), ("a", 1), ("b", 2), ("a", 2)]
    assert sorted(pairs, key=lambda p: p[0]) == [("a", 1), ("a", 2), ("b", 1), ("b", 2)]

    # big input, many equal keys: 3-way quick sort stays fast, depth is safe
    big = [random.randint(0, 3) for _ in range(200000)]
    assert quick_sort_3way(big) == sorted(big)
    # already sorted input: random pivot avoids the O(n^2) trap
    srt = list(range(50000))
    assert quick_sort(srt) == srt

    # Python sort keys: tuple key = sort by length, then alphabetical
    words = ["pear", "fig", "apple", "kiwi", "date"]
    assert sorted(words, key=lambda w: (len(w), w)) == ["fig", "date", "kiwi", "pear", "apple"]
    # descending numbers, ascending letters
    assert sorted([("a", 2), ("b", 3), ("c", 3)], key=lambda p: (-p[1], p[0])) == [("b", 3), ("c", 3), ("a", 2)]
    # quickselect against sorted(): every k on random lists, with duplicates
    for _ in range(300):
        a = [random.randint(-10, 10) for _ in range(random.randint(1, 30))]
        s = sorted(a)
        for k in range(len(a)):
            assert quickselect(a, k) == s[k]
    # k-th largest = (n-1-k)-th smallest. Dry-run list from the lesson: 3 2 1 5 6 4, k = 2
    assert quickselect([3, 2, 1, 5, 6, 4], 6 - 2) == 5
    # sorted input is fine with a random pivot
    assert quickselect(list(range(100000)), 99999) == 99999
    demo = [3, 6, 2, 5, 1]
    print("quick_sort:", quick_sort(demo), "| merge_sort:", merge_sort(demo), "| 3way:", quick_sort_3way([2, 1, 2, 3, 2]))
    print("2nd largest of [3,2,1,5,6,4]:", quickselect([3, 2, 1, 5, 6, 4], 4))
    print("all sort checks passed")
```

Test run:

```text
quick_sort: [1, 2, 3, 5, 6] | merge_sort: [1, 2, 3, 5, 6] | 3way: [1, 2, 2, 2, 3]
2nd largest of [3,2,1,5,6,4]: 5
all sort checks passed
```

## 6. Thought process (brute force, then better)

1. **Brute force.** Insertion sort or selection sort: O(n^2). Fine for n up to a few thousand. Say it, then move on.
2. **Better.** Halve the problem: O(n log n).
3. **Choose.**
   - Need stable or guaranteed O(n log n)? Merge sort.
   - Need O(1) extra space? Quick sort (or heap sort).
   - Many equal keys? 3-way quick sort.
   - Already sorted input and a fixed pivot (first or last)? That is the O(n^2) trap. Use a random pivot or median of three.

Complexity (n items):

| Part | Time | Space |
|---|---|---|
| Quick sort | O(n log n) average, O(n^2) worst | O(log n) stack (we recurse on the smaller side) |
| Merge sort | O(n log n) | O(n) |
| Heap sort | O(n log n) | O(n) here (heapq copy), O(1) with a hand-made in-place heap |
| Quickselect | O(n) average, O(n^2) worst | O(1) |
| Counting sort | O(n + k) | O(k) |
| Radix sort | O(d * (n + 10)) | O(n) |

## 7. Worked examples with dry runs

**Quick sort, Lomuto, `[3, 6, 2, 5, 1]`.**

1. Pivot = 1 (last). No item is less than 1, so `i` stays at 0. Swap `a[0]` and the pivot: `[1, 6, 2, 5, 3]`. Pivot index 0.
2. Right part `[6, 2, 5, 3]`, pivot = 3. Scan: 6 is not less. 2 is less: swap with slot `i=1`, so `[1, 2, 6, 5, 3]`, `i=2`. 5 is not less. Put the pivot at `i=2`: `[1, 2, 3, 5, 6]`.
3. Right part `[5, 6]`: pivot 6, 5 is less, stays. Done: `[1, 2, 3, 5, 6]`.

**Merge, `[2, 5]` and `[1, 4]`.** Compare 2 and 1: take 1. Compare 2 and 4: take 2. Compare 5 and 4: take 4. Left over 5. Result `[1, 2, 4, 5]`.

**Why `<=` in merge.** On equal keys we take the left one first. The left one came first in the input. So the sort is stable. With `<` it would not be.

**3-way partition, pivot 2, `[2, 1, 2, 3, 2]`.** `lt=0, i=0, gt=4`.
- i=0: 2 equals pivot, i=1.
- i=1: 1 less. Swap with `a[lt=0]`: `[1, 2, 2, 3, 2]`, lt=1, i=2.
- i=2: equal, i=3.
- i=3: 3 greater. Swap with `a[gt=4]`: `[1, 2, 2, 2, 3]`, gt=3.
- i=3: equal, i=4. Stop since i > gt.
- The 2s sit at index 1 to 3 and are done. Only `[1]` and `[3]` need more work.

**Quickselect, k-th largest in `[3, 2, 1, 5, 6, 4]`, k = 2 (so the 5th smallest, 0-based index 4).**
1. Pick a pivot, say 4. After the 3-way partition: `[3, 2, 1 | 4 | 5, 6]`. Index of 4 is 3 (so `lt = gt = 3`).
2. k = 4 is bigger than `gt`, so the answer is on the right. Keep only `[5, 6]` (`lo = 4`). The left side is thrown away. This is why it is O(n) and not O(n log n): n + n/2 + n/4 + ... is about 2n.
3. Pivot 6: `[5 | 6]`. k = 4 is smaller than `lt = 5`, so `hi = 4`. Now `lo == hi`, return 5.
4. The 2nd largest is 5. Quick sort recurses on both sides. Quickselect goes into one side only.

**Python sort keys.** `sorted(words, key=lambda w: (len(w), w))` sorts by length, then alphabetically. For "descending number, ascending name" use `key=lambda p: (-p[1], p[0])`. For `reverse=True` Python still keeps stability. Python's `sort` is Timsort: it finds natural runs in the data and merges them. Nearly sorted data is close to O(n). `list.sort()` sorts in place and returns None. `sorted()` returns a new list. The key function runs once per item, not once per comparison.

## 8. Common mistakes

- Fixed pivot on sorted data gives O(n^2) and, in Python, `RecursionError` around depth 1000.
- Recursing on the larger side first (stack depth can reach n).
- Lomuto with many equal keys: all equal items go to one side, O(n^2). Use 3-way.
- Hoare: returning `j` and recursing on `(lo, j)` and `(j+1, hi)`. Mixing it with Lomuto's `(lo, p-1)`, `(p+1, hi)` loops forever or skips items.
- Merge with `<` and then saying "my sort is stable".
- Slicing in merge sort (`a[:mid]`) costs O(n) copies. That is fine, but say so.
- `list.sort()` returns None: `x = a.sort()` makes `x` None.
- Counting sort with negative numbers: shift by the minimum first.
- Comparing with `cmp_to_key` when a simple tuple key works.

## 9. How it shows up in the interview

- Pack B17 "smallest-difference pair from two arrays": [B17-smallest-difference-pair](../example-questions/B17-smallest-difference-pair.md) (sort both, two pointers).
- Pack B16 interval merge and line sweep: [B16-interval-merge-line-sweep](../example-questions/B16-interval-merge-line-sweep.md) (sort by start).
- B02 minimum absolute difference over the last K items: [B02-min-abs-difference-last-k-stream](../example-questions/B02-min-abs-difference-last-k-stream.md) (a sorted window and binary search, lesson [10](10-binary-search.md)).
- T04 3Sum and 4Sum: [T04-3sum-and-4sum](../example-questions/T04-3sum-and-4sum.md) (sort and two pointers).
- Related: heaps for top-k in [08](08-heaps-and-priority-queues.md). Interval ideas in [21](21-greedy-intervals-and-line-sweep.md).
- Follow-ups are in section 12. Quick sort and merge sort written from scratch: [G05-quicksort-mergesort-from-scratch](../example-questions/G05-quicksort-mergesort-from-scratch.md).
- K-th largest: quickselect here, or a heap of size k in lesson [08](08-heaps-and-priority-queues.md).

## 10. Practice problems

1. Sort an array of 0, 1, 2 in one pass (Dutch flag, the 3-way partition idea).
2. Kth largest element using quickselect (code in section 5). State average and worst time.
3. Merge k sorted lists (merge idea plus a heap, lesson [08](08-heaps-and-priority-queues.md)).
4. Count inversions with merge sort (count while merging).
5. Sort a list of logs by two fields with a tuple key.
6. Sort an array where each item is at most k places from its place (heap of size k+1).
7. Smallest difference between two arrays: [B17](../example-questions/B17-smallest-difference-pair.md).
8. Largest number from a list of numbers (custom comparison, `functools.cmp_to_key`).

## 11. Say it like this

> I would start with a brute force: insertion sort, O(n squared), fine for tiny input. For an interview answer I use merge sort or quick sort, both O(n log n) on average.
>
> Quick sort picks a pivot and splits items into smaller and bigger. I pick the pivot at random so sorted input is not a trap. I recurse on the smaller side so the stack stays O(log n). If there are many equal keys, I use a 3-way partition.
>
> Merge sort splits in half, sorts each half and merges. It always takes O(n log n), uses O(n) extra space, and it is stable, because on ties I take the left item first.
>
> If keys are small integers, counting or radix sort gives O(n + k).

## 12. Follow-ups

**Q1. Sort 100 GB with 4 GB of RAM.** [GUESS: standard idea, no source opened]

> I cannot load it all, so I use an external merge sort. I read about 3 GB at a time, sort it in memory, and write it to disk as a sorted run. That makes about 34 runs. Then I do a k-way merge: I keep one small buffer per run and a min-heap with the front item of each run. I pop the smallest, write it out, and refill from that run. The disk is read twice and written twice, and the work is O(n log n).

**Q2. Why is quick sort faster than merge sort in practice, if both are O(n log n)?** [GUESS: standard knowledge, no source opened]

> Quick sort works in place, so it does not copy into a second array. It walks the array in order, which is friendly to the CPU cache. Its inner loop is short. Merge sort needs O(n) extra memory and more copying. The price is the O(n squared) worst case, which a random pivot makes very unlikely. In Python, though, the built-in `sorted` (Timsort) beats both of my hand-written versions, because it is written in C.

**Q3. Find the k-th largest in O(n).**

> I use quickselect. It is quick sort, but after one partition I go into only the side that holds the k-th position. The average is O(n) because the sizes shrink like n, n/2, n/4. The worst case is O(n squared) with bad pivots, so I pick the pivot at random. If I need a guaranteed bound, I say median of medians gives O(n) worst case, but it is hard to code. A heap of size k is O(n log k) and is simple.

**Q4. Is your sort stable? How do you make quick sort stable?**

> Merge sort is stable because on a tie I take the left item first. Quick sort is not stable, because the partition swaps items far apart. To get a stable result, sort pairs `(key, original_index)`, or use merge sort. Python's `sorted` is stable.
