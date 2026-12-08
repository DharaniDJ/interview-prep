# B09. Paint fence

> Secondary question in the pack, so this file is shorter. Pack ID: B9, LC 276 (number as written in the pack; I did not open LeetCode).
> Source: SDE2 research pack, section 5. Related lesson: [dynamic programming](../lessons/20-dynamic-programming.md). Back to [index](00-index.md).

## 1. The prompt (my words)

A fence has `n` posts. You have `k` colours. Paint every post. You may not paint **three or more neighbouring posts** the same colour. Count the valid ways.

Example: `n = 3, k = 2` gives 6.

## 2. What the interviewer tests

- Can you turn a counting rule into a small DP state?
- Do you see that you only need the last two posts?
- Do you handle `n = 1` and `k = 1`?

## 3. Clarifying questions

| Question | Default answer I assume |
|---|---|
| Can the answer be huge? | In Python, no overflow. In Java it would. I would ask about a modulus. |
| Is `n >= 1`? | Yes. |
| Is `k >= 1`? | Yes. |
| Two neighbours the same colour allowed? | Yes. Only three in a row are not. |

## 4. Assumptions

- Answer fits in Python int. No modulus.
- `n >= 1`. For safety my code returns 0 for `n = 0`.

## 5. Brute force

Try every colouring and reject those with three equal in a row.

```python
from itertools import product


def paint_brute(n: int, k: int) -> int:
    count = 0
    # Try every colouring of n posts with k colours.
    for colours in product(range(k), repeat=n):
        ok = True
        for i in range(2, n):
            # Three in a row of the same colour is not allowed.
            if colours[i] == colours[i - 1] == colours[i - 2]:
                ok = False
                break
        if ok:
            count += 1
    return count


if __name__ == "__main__":
    assert paint_brute(3, 2) == 6
    assert paint_brute(1, 5) == 5
    assert paint_brute(2, 1) == 1
    assert paint_brute(3, 1) == 0
    print("brute ok", paint_brute(3, 2), paint_brute(7, 2))
```

Test run:

```text
brute ok 6 42
```

Complexity: time O(n * k^n), space O(n).

## 6. Thought process

Look only at the last two posts. There are two kinds of endings:

| State | Meaning | Count name |
|---|---|---|
| same | last two posts have the same colour | `same` |
| diff | last two posts have different colours | `diff` |

For a new post:

- Copy the last colour. Allowed only if the last two were different. So `new_same = diff`.
- Pick another colour. Always allowed. `k - 1` choices. So `new_diff = (same + diff) * (k - 1)`.

Start at post 2: `same = k` (both posts same), `diff = k * (k - 1)`.

Real-life picture: you paint a row of doors. You only need to remember "did I just repeat a colour?".

## 7. Optimal code

```python
def num_ways(n: int, k: int) -> int:
    if n == 0:
        return 0
    if n == 1:
        return k
    # same = ways where the last two posts have the same colour.
    # diff = ways where the last two posts have different colours.
    same, diff = k, k * (k - 1)
    for _ in range(3, n + 1):
        # New post copies the last colour: allowed only if the last two differed.
        new_same = diff
        # New post picks any colour other than the last one.
        new_diff = (same + diff) * (k - 1)
        same, diff = new_same, new_diff
    return same + diff


if __name__ == "__main__":
    assert num_ways(0, 3) == 0
    assert num_ways(1, 5) == 5
    assert num_ways(2, 1) == 1
    assert num_ways(3, 1) == 0
    assert num_ways(3, 2) == 6
    assert num_ways(7, 2) == 42
    from itertools import product

    def paint_brute(n, k):
        return sum(
            all(not (c[i] == c[i - 1] == c[i - 2]) for i in range(2, n))
            for c in product(range(k), repeat=n)
        )

    for n in range(1, 8):
        for k in range(1, 4):
            assert num_ways(n, k) == paint_brute(n, k), (n, k)
    # Big n works because we keep only two numbers.
    print("opt ok", num_ways(3, 2), num_ways(7, 2), num_ways(1000, 3) % 1000007)
```

## 8. Dry run: `n = 3, k = 2`

| Post | same | diff | total |
|---|---|---|---|
| 2 | 2 | 2 | 4 |
| 3 | diff = 2 | (2 + 2) * 1 = 4 | 6 |

Answer 6. It matches the brute force.

## 9. Tests and real output

Test run:

```text
opt ok 6 42 495978
```

Edge cases: `n = 0` returns 0, `n = 1` returns `k`. `k = 1` with `n = 2` returns 1. `k = 1` with `n = 3` returns 0. Compared with brute force for `n` 1 to 7 and `k` 1 to 3. `n = 1000` runs at once.

## 10. Complexity

| | Time | Space |
|---|---|---|
| Brute force | O(n * k^n) | O(n) |
| DP with two numbers | O(n) | O(1) |

## 11. 45-minute plan

| Minutes | Do |
|---|---|
| 0-4 | Repeat prompt. Clarify. Do `n=3, k=2` by hand (6). |
| 4-10 | Brute force. Say its cost. |
| 10-18 | State `same` and `diff`. Write the two rules. |
| 18-28 | Code. |
| 28-36 | Dry run and edge cases. |
| 36-45 | Follow-ups. |

## 12. Follow-ups (spoken)

- **No three in a row means 'no more than 2'. What if the limit is `m`?** Keep the run length in the state. DP over (position, run length). O(n * m).
- **Can you do it in O(log n)?** Yes. The step is a 2x2 matrix. Use fast matrix power. Only mention it.
- **What if the answer must be modulo 1,000,000,007?** Take modulo after each multiply and add.

## 13. Common mistakes

- Using `k * (k-1)` for `n = 1`. For one post the answer is `k`.
- Counting `same` as `same * 1`. The new post can copy only when the last two **differ**.
- Forgetting `k = 1`.

## 14. Say it like this

"For each post I only care whether the last two posts have the same colour. I keep two counts, same and diff. A new post can copy the last colour only if the last two were different. So new same equals old diff. A new post can use any of the other k minus 1 colours after any ending. So new diff equals same plus diff, times k minus 1. I start at post two with same equal to k and diff equal to k times k minus 1. This is O(n) time and O(1) space."
