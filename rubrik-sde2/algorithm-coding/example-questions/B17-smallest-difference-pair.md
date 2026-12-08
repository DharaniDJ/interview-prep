# B17. Smallest-difference pair from two arrays

> Secondary question in the pack, so this file is shorter. Pack ID: B17, "Smallest-difference pair from two arrays, sort + two pointers". I did not check a LeetCode number, so I print none.
> Related lessons: [two pointers](../lessons/03-arrays-strings-two-pointers-sliding-window.md), [sorting](../lessons/09-sorting.md). Back to [index](00-index.md).

## 1. The prompt (my words)

Two integer arrays `a` and `b`. Pick one number from each so that their absolute difference is the smallest. Return the two numbers.

Example: `a = [1, 3, 15, 11, 2]`, `b = [23, 127, 235, 19, 8]` returns `(11, 8)`. The difference is 3.

## 2. What the interviewer tests

- Sorting, then two pointers.
- Why moving the smaller pointer is safe.
- Edge cases: duplicates, negatives, difference zero.

## 3. Clarifying questions

| Question | Default answer I assume |
|---|---|
| Can I change the input arrays? | No. I sort copies. |
| Several pairs with the same difference? | Return any. |
| Empty arrays? | Not allowed (each has at least 1 item). |
| Return the numbers or indexes? | The numbers. |
| Order in the answer? | `(from a, from b)`. |

## 4. Assumptions

- Integers, sizes up to 1e5. [GUESS]

## 5. Brute force

Try every pair.

```python
def smallest_diff_brute(a, b):
    best = None
    # Try every pair: O(n*m).
    for x in a:
        for y in b:
            d = abs(x - y)
            if best is None or d < best[0]:
                best = (d, x, y)
    return best[1], best[2]


if __name__ == "__main__":
    assert smallest_diff_brute([1, 3, 15, 11, 2], [23, 127, 235, 19, 8]) == (11, 8)
    assert smallest_diff_brute([5], [5]) == (5, 5)
    print("brute ok", smallest_diff_brute([1, 3, 15, 11, 2], [23, 127, 235, 19, 8]))
```

Test run:

```text
brute ok (11, 8)
```

Complexity: O(n * m) time, O(1) space.

## 6. Thought process

Sort both arrays. Put one pointer at the start of each. At each step:

- Compute the gap. Keep the best.
- If `a[i] < b[j]`, the only way to shrink the gap is to make `a[i]` larger. Move `i`. Moving `j` would make `b[j]` larger and widen the gap. Do the reverse if `b[j]` is smaller.
- If the gap is 0, stop. Nothing can beat it.

Real-life picture: two people walk along two sorted rows of houses. Whoever stands at the lower number steps forward, to get closer to the other.

## 7. Optimal code

```python
def smallest_diff(a, b):
    # Sort both arrays (copies, so the caller's lists stay unchanged).
    a, b = sorted(a), sorted(b)
    i = j = 0
    best = (float("inf"), None, None)
    while i < len(a) and j < len(b):
        d = abs(a[i] - b[j])
        if d < best[0]:
            best = (d, a[i], b[j])
        if d == 0:
            break
        # Move the pointer at the smaller value: only that can shrink the gap.
        if a[i] < b[j]:
            i += 1
        else:
            j += 1
    return best[1], best[2]


if __name__ == "__main__":
    assert smallest_diff([1, 3, 15, 11, 2], [23, 127, 235, 19, 8]) == (11, 8)
    assert smallest_diff([5], [5]) == (5, 5)
    assert smallest_diff([-5, 4], [-4, 100]) == (-5, -4)
    assert smallest_diff([1, 1], [1, 1]) == (1, 1)
    import random
    random.seed(9)
    for _ in range(500):
        a = [random.randint(-20, 20) for _ in range(random.randint(1, 8))]
        b = [random.randint(-20, 20) for _ in range(random.randint(1, 8))]
        x, y = smallest_diff(a, b)
        assert abs(x - y) == min(abs(p - q) for p in a for q in b)
    print("opt ok", smallest_diff([1, 3, 15, 11, 2], [23, 127, 235, 19, 8]))
```

## 8. Dry run

Sorted `a = [1, 2, 3, 11, 15]`, `b = [8, 19, 23, 127, 235]`.

| i | j | a[i] | b[j] | gap | best so far | move |
|---|---|---|---|---|---|---|
| 0 | 0 | 1 | 8 | 7 | 7 | i |
| 1 | 0 | 2 | 8 | 6 | 6 | i |
| 2 | 0 | 3 | 8 | 5 | 5 | i |
| 3 | 0 | 11 | 8 | 3 | 3 (11, 8) | j (8 is smaller) |
| 3 | 1 | 11 | 19 | 8 | 3 | i |
| 4 | 1 | 15 | 19 | 4 | 3 | i, loop ends |

Answer `(11, 8)`.

## 9. Tests and real output

Test run:

```text
opt ok (11, 8)
```

Edge cases covered: single items, negatives, all equal items, and 500 random pairs of arrays against the brute-force minimum.

## 10. Complexity

| | Time | Space |
|---|---|---|
| Brute force | O(n * m) | O(1) |
| Sort + two pointers | O(n log n + m log m) | O(n + m) for the sorted copies |

## 11. 45-minute plan

This is a short question. Use the time to be clean.

| Minutes | Do |
|---|---|
| 0-3 | Prompt and clarify. |
| 3-7 | Brute force. |
| 7-13 | Two pointers idea and why it is safe. |
| 13-22 | Code. |
| 22-30 | Dry run and tests. |
| 30-45 | Follow-ups (usually several). |

## 12. Follow-ups (spoken)

- **Arrays already sorted?** Skip the sort. Time becomes O(n + m).
- **Do it with binary search instead?** Sort `b`. For each `x` in `a`, binary search the nearest value. O(n log m). Good when `a` is small and `b` is huge.
- **Find the smallest difference in one array?** Sort and compare neighbours.
- **Return all pairs with the minimum gap?** Collect pairs when the gap equals the best. Then duplicates need care.
- **Stream arrives?** Keep `b` in a sorted list and use `bisect` for each new item of `a`.

## 13. Common mistakes

- Moving the larger pointer.
- Not stopping or not handling the case where one array ends first (the loop condition handles it).
- Sorting the caller's lists in place when the interviewer said not to.
- Returning the gap instead of the pair.

## 14. Say it like this

"The simple way checks every pair, which is O of n times m. Better: I sort both arrays and put a pointer at the start of each. I compute the gap and keep the best pair. The smaller number is the one holding the gap open, so I move that pointer forward. Moving the other pointer could only make the gap bigger. If the gap is zero I stop. The cost is the sorting, O of n log n plus m log m. If the arrays come sorted, it is linear."
