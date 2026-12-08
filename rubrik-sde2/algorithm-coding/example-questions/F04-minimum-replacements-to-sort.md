# F04. Minimum Replacements to Sort the Array (LC 2366)

> Source: SDE2 research pack, section 7, item F3 ("named problems include LC 3072 and LC 2366"). Checked against the doocs/leetcode GitHub README_EN: "2366. Minimum Replacements to Sort the Array", Hard, 1 <= n <= 10^5, 1 <= nums[i] <= 10^9. I did not open leetcode.com.
> Related lessons: [greedy](../lessons/21-greedy-intervals-and-line-sweep.md), [math](../lessons/12-math-and-randomness.md). Back to [index](00-index.md).

## 1. The prompt (my words)

You get an array of positive integers. One move replaces one element by **two** positive numbers that add up to it. Return the fewest moves to make the array sorted in non-decreasing order.

Example: `[3,9,3]` needs 2 moves: `9 -> 3 + 6`, then `6 -> 3 + 3`, giving `[3,3,3,3,3]`.

**Timed-OA habit from the pack (section 7): write these three lines before you code.**

1. Input: array `nums`, 1 <= n <= 10^5, values up to 10^9.
2. Rule: one move splits one number into two positive numbers with the same sum. Goal: non-decreasing order.
3. Output: the minimum number of moves (can be near 10^9, so use a wide integer; Python ints are fine).

## 2. What the interviewer tests

- Do you see that you should go right to left, not left to right?
- Can you argue the greedy choice: split into the fewest pieces, and make the smallest piece as large as possible?
- Can you compute the pieces with one ceiling division instead of a loop?

## 3. Clarifying questions

| Question | Default answer I assume |
|---|---|
| Must both new numbers be positive? | Yes. Zero or negative parts are not allowed (positive integers). |
| Can I split the same number again? | Yes. Each split is one move, so k pieces cost k - 1 moves. |
| Is the answer large? | It can be close to 10^9 times n. Python ints do not overflow. |
| Do I return the final array? | No, only the move count. |

## 4. Assumptions

- Input values are positive integers.
- I can split a number into any count of pieces, so "k pieces" costs k - 1 moves.

## 5. Brute force

True brute force: BFS over arrays. One move replaces one element by every possible pair. The first sorted array is the answer. Only works for tiny inputs.

```python
from collections import deque


def min_replacements_brute(nums):
    # True brute force: BFS over arrays. One move replaces one element with two that sum to it.
    start = tuple(nums)

    def is_sorted(a):
        return all(a[i] <= a[i + 1] for i in range(len(a) - 1))

    seen = {start}
    q = deque([(start, 0)])
    while q:
        cur, d = q.popleft()
        if is_sorted(cur):
            return d
        for i, v in enumerate(cur):
            # Try every split v = a + b with a, b >= 1.
            for a in range(1, v):
                nxt = cur[:i] + (a, v - a) + cur[i + 1:]
                if nxt not in seen:
                    seen.add(nxt)
                    q.append((nxt, d + 1))
    return 0


if __name__ == "__main__":
    assert min_replacements_brute([3, 9, 3]) == 2
    assert min_replacements_brute([1, 2, 3, 4, 5]) == 0
    assert min_replacements_brute([4, 3]) == 1
    print("brute force: all asserts passed")
```

Test run of the brute force:

```text
brute force: all asserts passed
```

Time: exponential. It grows with the VALUES, not only with n, because one 9 can split in many ways. It only works when the sum of the values is below about 20 (my estimate from trying it), so the tests keep arrays short and values small. Space: all seen arrays.

## 6. Thought process to the better approach

1. The last element never needs to change. Everything on its left must be <= it. So work from the right.
2. Let `limit` be the largest value the element on the right is allowed to start with. At the start, `limit = nums[-1]`.
3. For the next element `v` to the left: if `v <= limit`, keep it. It becomes the new limit. A bigger limit is better for the elements further left.
4. If `v > limit`, we must split it into pieces that are all <= limit. The fewest pieces is `ceil(v / limit)`. Moves = pieces - 1.
5. Which piece sits next to the right neighbour? The **smallest** piece. We want it as large as possible, so the next limit is big. If we split v into `p` pieces as evenly as we can, the smallest piece is `v // p`. That is the best possible smallest piece for p pieces. So `limit = v // p`.
6. Why fewest pieces is also safe: more pieces make the smallest piece smaller, which hurts the left side. So fewest pieces is best on both counts.
7. One pass, no loops inside. O(n).
Real-life picture: cutting a long rope into pieces that must each be at most `limit` long, using the fewest cuts, while keeping the shortest piece as long as possible.

## 7. Optimal solution (Python 3.12)

Right-to-left greedy with ceiling division. The test block compares it with BFS on all arrays of length 2 and 3 with values 1..5, plus 40 random length-4 arrays.

```python
import itertools
import random
from collections import deque


def min_replacements(nums):
    # Walk from the right. limit = the largest value the element to the right may start with.
    limit = nums[-1]
    ops = 0
    for v in reversed(nums[:-1]):
        # Already small enough: keep it whole.
        if v <= limit:
            limit = v
            continue
        # Fewest pieces so that every piece is <= limit.
        pieces = (v + limit - 1) // limit
        ops += pieces - 1
        # Split as evenly as possible. The smallest piece is floor(v / pieces). Keep it as big as we can.
        limit = v // pieces
    return ops


def _slow(nums):
    # BFS copy, only for cross-checking on tiny inputs.
    start = tuple(nums)
    seen = {start}
    q = deque([(start, 0)])
    while q:
        cur, d = q.popleft()
        if all(cur[i] <= cur[i + 1] for i in range(len(cur) - 1)):
            return d
        for i, v in enumerate(cur):
            for a in range(1, v):
                nxt = cur[:i] + (a, v - a) + cur[i + 1:]
                if nxt not in seen:
                    seen.add(nxt)
                    q.append((nxt, d + 1))
    return 0


if __name__ == "__main__":
    # Examples from the problem statement.
    assert min_replacements([3, 9, 3]) == 2
    assert min_replacements([1, 2, 3, 4, 5]) == 0
    # Edge cases.
    assert min_replacements([1]) == 0
    assert min_replacements([5, 5, 5]) == 0
    assert min_replacements([4, 3]) == 1
    assert min_replacements([7, 1]) == 6
    # Large values: ops can be near 10^9 so Python ints are fine, no overflow.
    assert min_replacements([10**9, 1]) == 10**9 - 1
    # Check against BFS on every array of length 2..3 with values 1..5.
    for n in (2, 3):
        for arr in itertools.product(range(1, 6), repeat=n):
            assert min_replacements(list(arr)) == _slow(list(arr)), arr
    # A few random length-4 arrays.
    random.seed(3)
    for _ in range(40):
        arr = [random.randint(1, 5) for _ in range(4)]
        assert min_replacements(arr) == _slow(arr), arr
    print("edge cases ok; matches BFS on all length 2-3 arrays (values 1..5) and 40 random length-4 arrays")
    for arr in ([3, 9, 3], [1, 2, 3, 4, 5], [7, 1], [4, 3]):
        print(f"min_replacements({arr}) = {min_replacements(arr)}")
```

## 8. Dry run on a small input

`[3,9,3]`:

```text
limit = 3 (last element)
v = 9 > 3: pieces = ceil(9/3) = 3, moves += 2, limit = 9 // 3 = 3
v = 3 <= 3: keep, limit = 3
answer = 2
```

`[7,1]`: limit = 1. v = 7: pieces = 7, moves = 6, limit = 1. Answer 6 (seven ones).

## 9. Tests with edge cases

- One element: 0.
- Already sorted, or all equal: 0.
- `[4,3]`: 1 (split 4 into 2 + 2).
- `[7,1]`: 6.
- `[10^9, 1]`: 999999999 (no overflow in Python).
- BFS agrees on every length-2 and length-3 array with values 1..5, and on 40 random length-4 arrays.

Test run (real output of the code above):

```text
edge cases ok; matches BFS on all length 2-3 arrays (values 1..5) and 40 random length-4 arrays
min_replacements([3, 9, 3]) = 2
min_replacements([1, 2, 3, 4, 5]) = 0
min_replacements([7, 1]) = 6
min_replacements([4, 3]) = 1
```

## 10. Complexity

|  | Brute force | Optimal |
|---|---|---|
| Time | Exponential | O(n) |
| Space | Exponential | O(1) |



## 11. The 45-minute round, minute by minute

| Minutes | What I do |
|---|---|
| 0-4 | Read. Write the three summary lines. |
| 4-8 | Say the BFS and the left-to-right trap. |
| 8-18 | Explain right-to-left, `ceil(v / limit)` and `limit = v // pieces`. |
| 18-26 | Code it (about ten lines). |
| 26-36 | Dry run `[3,9,3]`. Run edge cases. Explain why the greedy is safe. |
| 36-45 | Follow-ups. |

## 12. Follow-ups with spoken answers

**What if the array is empty or has one item?**

Zero moves. A single number is already sorted. I would still guard the empty case, because `nums[-1]` fails on an empty list.

**Why not go left to right?**

The left number is only limited by the right number. If I start from the left I do not know how small the right side will be. From the right, the last element is fixed, so each decision has a clear limit.

**Why is `v // pieces` the right new limit?**

With `pieces` parts, the best I can do is make them as equal as possible. Then the smallest part is the floor of v divided by pieces. Any other split has a smaller smallest part.

**Can you prove the fewest pieces is best?**

Fewer pieces cost fewer moves. Also the smallest part is larger when there are fewer pieces. So it wins on both. That is the exchange argument. I would also point to my BFS check.

**What if parts can be zero?**

Then the problem changes. Splitting into many zeros would be free for the left side. I would ask the interviewer first.

## 13. Common mistakes

- Going left to right.
- Using `v // limit` instead of the ceiling (when v is not a multiple of limit).
- Setting the new limit to `limit` instead of `v // pieces`.
- Adding `pieces` instead of `pieces - 1` to the count.
- Looping to split one piece at a time (too slow for 10^9).

## 14. Say it like this

> The key idea is to go from right to left. The last number can stay. Each number on its left must be at most the number to its right.
> I keep a limit. If the current number is not above the limit, I keep it and it becomes the new limit.
> If it is above, I split it into the fewest pieces so that each piece is at most the limit. That is v divided by limit, rounded up. The moves are pieces minus one.
> Then the new limit is the smallest piece. I make the pieces as equal as possible, so the smallest piece is v divided by pieces, rounded down. That keeps the limit as high as I can for the numbers further left.
> It is one pass, O(n) time, O(1) space. I checked it against a BFS that tries every split on small arrays.
