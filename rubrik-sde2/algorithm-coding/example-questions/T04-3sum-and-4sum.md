# T04. 3Sum and 4Sum

> Tier 3 breadth question. LeetCode 15, "3Sum", and LeetCode 18, "4Sum". Numbers and titles checked against the doocs/leetcode GitHub folders `0015.3Sum` and `0018.4Sum`.
> Related lesson: [arrays, strings, two pointers](../lessons/03-arrays-strings-two-pointers-sliding-window.md). Back to [index](00-index.md).

## 1. The prompt (my words)

- **3Sum**: from an integer list, return all **unique** triples (by value) that add to 0.
- **4Sum**: same, but four numbers add to a given `target`.

Example: `[-1, 0, 1, 2, -1, -4]` gives `[[-1, -1, 2], [-1, 0, 1]]`.

## 2. What the interviewer tests

- Sort plus two pointers.
- Skipping duplicates without a set.
- Can you go from 3 to 4 (to `k`) with one idea?

## 3. Clarifying questions

| Question | Default answer I assume |
|---|---|
| Unique by value or by index? | By value. `[-1, -1, 2]` is allowed, but it is listed once. |
| Order of answers? | Any. My script sorts, so tests are easy. |
| Can I sort (change) the input? | I sort a copy. |
| Size limit? | Small enough for `O(n^2)` / `O(n^3)`. [GUESS: LeetCode says about 3000 for 3Sum and 200 for 4Sum; I did not copy exact limits.] |

## 4. Assumptions

- Values can be negative, and big. Python has no overflow. In Java, 4Sum needs `long` for the sum.

## 5. Brute force

Try every triple (or quadruple). Sort each one and store it in a set to remove duplicates.

```python
def three_sum_brute(nums: list[int]) -> list[list[int]]:
    seen = set()
    n = len(nums)
    # Try every triple. Sort each triple so duplicates collapse in the set.
    for i in range(n):
        for j in range(i + 1, n):
            for k in range(j + 1, n):
                if nums[i] + nums[j] + nums[k] == 0:
                    seen.add(tuple(sorted((nums[i], nums[j], nums[k]))))
    return sorted(list(t) for t in seen)


def four_sum_brute(nums: list[int], target: int) -> list[list[int]]:
    seen = set()
    n = len(nums)
    for i in range(n):
        for j in range(i + 1, n):
            for k in range(j + 1, n):
                for l in range(k + 1, n):
                    if nums[i] + nums[j] + nums[k] + nums[l] == target:
                        seen.add(tuple(sorted((nums[i], nums[j], nums[k], nums[l]))))
    return sorted(list(t) for t in seen)


if __name__ == "__main__":
    assert three_sum_brute([-1, 0, 1, 2, -1, -4]) == [[-1, -1, 2], [-1, 0, 1]]
    assert three_sum_brute([0, 0, 0, 0]) == [[0, 0, 0]]
    assert three_sum_brute([1, 2]) == []
    assert four_sum_brute([1, 0, -1, 0, -2, 2], 0) == [[-2, -1, 1, 2], [-2, 0, 0, 2], [-1, 0, 0, 1]]
    print("brute ok", three_sum_brute([-1, 0, 1, 2, -1, -4]))
```

Test run:

```text
brute ok [[-1, -1, 2], [-1, 0, 1]]
```

Complexity: 3Sum `O(n^3)`, 4Sum `O(n^4)`. Space: the set of answers.

## 6. Thought process

1. Sort the list. Now equal numbers sit together.
2. Fix the first number `a`. I now need two numbers that add to `-a` (for 3Sum). In a sorted list, **two pointers** find a pair in `O(n)`: if the sum is too small, move the left pointer right. If too big, move the right pointer left.
3. Duplicates: at each level, skip a number equal to the one before it. After a hit, move both pointers and skip equal values.
4. 4Sum is "fix one more number". So write one function `k_sum(k)`: for `k > 2` fix one number and recurse with `k - 1`. At `k == 2` run two pointers.
5. Prune: if the smallest `k` numbers are already bigger than the target, stop. If the biggest `k` are too small, stop.

Picture: two people walk toward each other along a sorted ruler. Too small a sum: the left person steps right. Too big: the right person steps left.

## 7. Optimal code

```python
import random
from itertools import combinations


def k_sum(nums: list[int], target: int, k: int) -> list[list[int]]:
    # Sort once. Sorting lets us skip duplicates and use two pointers.
    nums = sorted(nums)
    res: list[list[int]] = []

    def rec(start: int, target: int, k: int, path: list[int]) -> None:
        n = len(nums)
        # Not enough numbers left.
        if n - start < k:
            return
        # Prune: even the smallest k numbers are too big, or the largest k too small.
        if k * nums[start] > target or k * nums[-1] < target:
            return
        if k == 2:
            lo, hi = start, n - 1
            while lo < hi:
                s = nums[lo] + nums[hi]
                if s < target:
                    lo += 1
                elif s > target:
                    hi -= 1
                else:
                    res.append(path + [nums[lo], nums[hi]])
                    lo += 1
                    hi -= 1
                    # Skip equal values on both sides to avoid duplicate answers.
                    while lo < hi and nums[lo] == nums[lo - 1]:
                        lo += 1
                    while lo < hi and nums[hi] == nums[hi + 1]:
                        hi -= 1
            return
        for i in range(start, n - k + 1):
            # Skip a repeated first number at this depth.
            if i > start and nums[i] == nums[i - 1]:
                continue
            rec(i + 1, target - nums[i], k - 1, path + [nums[i]])

    rec(0, target, k, [])
    return res


def three_sum(nums: list[int]) -> list[list[int]]:
    return k_sum(nums, 0, 3)


def four_sum(nums: list[int], target: int) -> list[list[int]]:
    return k_sum(nums, target, 4)


def ref(nums, target, k):
    return sorted({tuple(sorted(c)) for c in combinations(nums, k) if sum(c) == target})


if __name__ == "__main__":
    assert three_sum([-1, 0, 1, 2, -1, -4]) == [[-1, -1, 2], [-1, 0, 1]]
    assert three_sum([0, 0, 0, 0]) == [[0, 0, 0]]
    assert three_sum([1, 2]) == []
    assert three_sum([]) == []
    assert four_sum([1, 0, -1, 0, -2, 2], 0) == [[-2, -1, 1, 2], [-2, 0, 0, 2], [-1, 0, 0, 1]]
    assert four_sum([2, 2, 2, 2, 2], 8) == [[2, 2, 2, 2]]
    # Big values: Python ints do not overflow. In Java use long here.
    assert four_sum([10**9] * 4, 4 * 10**9) == [[10**9] * 4]
    random.seed(3)
    for _ in range(300):
        a = [random.randint(-4, 4) for _ in range(random.randint(0, 9))]
        assert [tuple(x) for x in three_sum(a)] == ref(a, 0, 3), a
        t = random.randint(-5, 5)
        assert [tuple(x) for x in four_sum(a, t)] == ref(a, t, 4), (a, t)
    print("best ok", three_sum([-1, 0, 1, 2, -1, -4]), "300 random cases match brute")
```

## 8. Dry run (3Sum)

`[-1, 0, 1, 2, -1, -4]` sorted: `[-4, -1, -1, 0, 1, 2]`.

| First number | Need pair sum | What happens |
|---|---|---|
| -4 (index 0) | 4 | Largest pair is 1 + 2 = 3, too small. No answer. |
| -1 (index 1) | 1 | Pointers on -1 and 2: sum 1, hit `[-1, -1, 2]`. Then 0 and 1: sum 1, hit `[-1, 0, 1]`. |
| -1 (index 2) | | Same as the one before. Skipped. |
| 0 (index 3) | 0 | Two numbers left are both positive. Pruned. |

Answer: `[[-1, -1, 2], [-1, 0, 1]]`.

## 9. Tests

The script checks the examples, all zeros, too few numbers, empty list, repeated values for 4Sum, huge values, and 300 random lists for both functions against `itertools.combinations`.

Test run:

```text
best ok [[-1, -1, 2], [-1, 0, 1]] 300 random cases match brute
```

## 10. Complexity

| | Time | Space |
|---|---|---|
| 3Sum brute / 4Sum brute | `O(n^3)` / `O(n^4)` | answers set |
| `k_sum` with sort + two pointers | `O(n^(k-1))`: 3Sum `O(n^2)`, 4Sum `O(n^3)` | `O(k)` extra besides the output and the sort copy |

## 11. 45-minute plan

| Minute | What I do |
|---|---|
| 0-3 | Prompt. Ask about duplicates. |
| 3-8 | Brute force with a set. |
| 8-15 | Sort + two pointers. Explain duplicate skipping. |
| 15-28 | Code 3Sum first. |
| 28-33 | Dry run. |
| 33-40 | Extend to 4Sum (generic `k_sum`). |
| 40-45 | Tests and follow-ups. |

## 12. Follow-ups

| Question | Spoken answer |
|---|---|
| Can you do 3Sum with a hash set instead? | Yes, but duplicates are harder to remove. Sorting makes them easy and uses no extra memory. |
| 4Sum in `O(n^2)` average? | For counting (not listing) use a hash map of pair sums. For listing unique quadruples it is harder because of duplicates. |
| What if the list has millions of numbers? | `O(n^2)` is too slow. I would ask for constraints before changing the idea. |
| 3Sum closest? | Same sort and two pointers. Keep the sum with the smallest distance to the target. |

## 13. Common mistakes

- Skipping duplicates **before** using them (this loses `[-1, -1, 2]`).
- Moving only one pointer after a hit, which repeats answers.
- Skipping with `nums[i] == nums[i + 1]` instead of `nums[i - 1]`.
- Forgetting `long` in Java for 4Sum.

## 14. Say it like this

"First I sort. Then I fix one number and look for the rest with two pointers, one at each end of what is left. If the sum is too small, the left pointer moves right. If it is too big, the right pointer moves left. When I find a hit, I record it, move both pointers, and skip equal values so I do not repeat answers. At the fixed-number level I skip a value equal to the previous one. For 4Sum I write one function that takes `k`. If `k` is 2, it runs two pointers. If not, it fixes one number and calls itself with `k - 1`. That gives `O(n^2)` for 3Sum and `O(n^3)` for 4Sum. I added two quick prunes with the smallest and largest numbers."
