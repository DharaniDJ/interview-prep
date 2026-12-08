# T03. Random Pick with Weight

> Tier 3 breadth question. LeetCode 528, "Random Pick with Weight". Number and title checked against the doocs/leetcode GitHub folder `0528.Random Pick with Weight`.
> Related lessons: [math and randomness](../lessons/12-math-and-randomness.md), [binary search](../lessons/10-binary-search.md). See also [B04](B04-random-1-to-n-no-repeat.md) and [B05](B05-random-range-custom-shuffle.md). Back to [index](00-index.md).

## 1. The prompt (my words)

You get a list of positive weights `w`. Build a class with `pickIndex()`. It returns index `i` with probability `w[i] / sum(w)`.

Example: `w = [1, 3]`. Index 0 should come about 25% of the time, index 1 about 75%.

## 2. What the interviewer tests

- Do you know prefix sums plus binary search?
- Can you get the boundaries right (off-by-one)?
- Can you test a random function?

## 3. Clarifying questions

| Question | Default answer I assume |
|---|---|
| Are weights positive integers? | Yes. |
| Many calls to `pickIndex`? | Yes. So setup can cost more than one pick. |
| Is the weight list changing? | No. [GUESS: if it changes, use a Fenwick tree.] |
| Can I use `random.randint`? | Yes. |

## 4. Assumptions

- `len(w) >= 1`, all `w[i] >= 1`.
- `random.randint(a, b)` is uniform on `a..b` (both ends included).

## 5. Brute force

Write index `i` exactly `w[i]` times in a big list. Pick a random spot in that list.

```python
import random


class SolutionBrute:
    def __init__(self, w: list[int]):
        # Write index i exactly w[i] times. Memory is O(sum of weights).
        self.pool = [i for i, x in enumerate(w) for _ in range(x)]

    def pick_index(self) -> int:
        return random.choice(self.pool)


if __name__ == "__main__":
    random.seed(0)
    s = SolutionBrute([1, 3])
    picks = [s.pick_index() for _ in range(4000)]
    assert set(picks) == {0, 1}
    assert 0.70 < picks.count(1) / 4000 < 0.80
    print("brute ok, share of index 1 =", round(picks.count(1) / 4000, 3))
```

Test run:

```text
brute ok, share of index 1 = 0.751
```

Complexity: setup `O(sum(w))` time and space, pick `O(1)`. If `w = [10**9]` this uses a billion slots. Not OK.

## 6. Thought process

1. The big list is just a line cut into pieces. Index 0 owns the first `w[0]` numbers, index 1 the next `w[1]`, and so on.
2. I do not need the list. I only need where each piece **ends**. That is the prefix sum.
3. Draw a random number `r` from `1..total`. Find the piece that owns it: the first prefix value `>= r`. That is `bisect_left`.
4. Each pick is `O(log n)`.

Picture: a dart board with slices. A wider slice is hit more often. The prefix sums are the places where each slice ends.

| `w` | prefix | numbers owned |
|---|---|---|
| 2 | 2 | 1-2 → index 0 |
| 5 | 7 | 3-7 → index 1 |
| 3 | 10 | 8-10 → index 2 |

## 7. Optimal code

```python
import random
from bisect import bisect_left
from itertools import accumulate


class Solution:
    def __init__(self, w: list[int]):
        # prefix[i] = w[0] + ... + w[i]. Index i owns the numbers (prefix[i-1], prefix[i]].
        self.prefix = list(accumulate(w))
        self.total = self.prefix[-1]

    def pick_from(self, r: int) -> int:
        # r is in 1..total. Find the first prefix value that is >= r.
        return bisect_left(self.prefix, r)

    def pick_index(self) -> int:
        # Draw a uniform number in 1..total, then map it to an index.
        return self.pick_from(random.randint(1, self.total))


if __name__ == "__main__":
    s = Solution([1, 3])
    # Deterministic mapping: 1 -> index 0, 2..4 -> index 1.
    assert [s.pick_from(r) for r in range(1, 5)] == [0, 1, 1, 1]
    one = Solution([5])
    assert all(one.pick_index() == 0 for _ in range(50))
    s2 = Solution([2, 5, 3])
    assert [s2.pick_from(r) for r in range(1, 11)] == [0, 0, 1, 1, 1, 1, 1, 2, 2, 2]
    random.seed(7)
    n = 20000
    counts = [0, 0, 0]
    for _ in range(n):
        counts[s2.pick_index()] += 1
    shares = [round(c / n, 3) for c in counts]
    # Expected shares are 0.2, 0.5, 0.3. Allow 3 points of noise.
    for got, want in zip(shares, [0.2, 0.5, 0.3]):
        assert abs(got - want) < 0.03, shares
    print("best ok, shares", shares, "expected [0.2, 0.5, 0.3]")
```

`pick_from(r)` is split out so I can test the mapping without randomness.

## 8. Dry run

`w = [2, 5, 3]`, prefix `[2, 7, 10]`, total 10.

| `r` | `bisect_left([2,7,10], r)` | Index |
|---|---|---|
| 1 | 0 | 0 |
| 2 | 0 | 0 |
| 3 | 1 | 1 |
| 7 | 1 | 1 |
| 8 | 2 | 2 |
| 10 | 2 | 2 |

Index 0 owns 2 numbers, index 1 owns 5, index 2 owns 3. That matches the weights.

## 9. Tests

I test the mapping with fixed `r`, then 20000 random picks and compare shares to `[0.2, 0.5, 0.3]` with a 0.03 margin. With a fixed seed it is repeatable. The margin is 0.03. With a different seed a margin this small could fail about 1 time in 100 [GUESS: rough estimate, not computed]. The exact mapping test above is the real proof. This one is a smoke test.

Test run:

```text
best ok, shares [0.199, 0.506, 0.295] expected [0.2, 0.5, 0.3]
```

## 10. Complexity

| | Time | Space |
|---|---|---|
| Brute force | setup `O(sum w)`, pick `O(1)` | `O(sum w)` |
| Prefix + binary search | setup `O(n)`, pick `O(log n)` | `O(n)` |

## 11. 45-minute plan

| Minute | What I do |
|---|---|
| 0-3 | Prompt, clarifying questions. |
| 3-8 | Brute force: repeat each index `w[i]` times. Say why it is bad. |
| 8-14 | Prefix sums and the dart-board picture. |
| 14-24 | Code. Be careful with `1..total` and `bisect_left`. |
| 24-32 | Dry run on `[2, 5, 3]`. |
| 32-40 | Test mapping and a statistical test. |
| 40-45 | Follow-ups. |

## 12. Follow-ups

| Question | Spoken answer |
|---|---|
| Why `randint(1, total)` and `bisect_left`? | Numbers `1..total` match prefix sums that end each slice. `bisect_left` finds the first end that is `>= r`. With `0..total-1` I would use `bisect_right`. Both work. I pick one pair and keep it. |
| Weights change over time? | Use a Fenwick tree. Update is `O(log n)`. Pick finds the slice by walking down the tree in `O(log n)`. |
| Pick without replacement? | Remove the picked weight from the Fenwick tree after each pick. |
| Weights are floats? | Use `random.random() * total` and `bisect_right`. Float rounding at the edges needs care. [GUESS] |
| Can you get `O(1)` per pick? | Yes, with the alias method. It costs `O(n)` setup and is harder to explain. I would say it and not code it. |

## 13. Common mistakes

- `randint(0, total)` (off by one: total + 1 outcomes).
- Using `bisect_right` with `1..total`: index 0 gets the wrong share.
- Building the big list.
- Testing randomness with too few samples.

## 14. Say it like this

"Think of a number line cut into pieces. Index `i` owns a piece as long as `w[i]`. I do not store every number. I store where each piece ends, which is the prefix sum. For a pick, I draw a random integer from 1 to the total. Then I binary search for the first prefix value that is at least that number. That is the owner. Setup is `O(n)`. Each pick is `O(log n)`. Space is `O(n)`. To test it I check the mapping with fixed numbers, and then I check the shares over many picks with a fixed seed."
