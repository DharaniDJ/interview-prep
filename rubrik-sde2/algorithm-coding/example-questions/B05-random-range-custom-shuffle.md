# B05: Random generator for a range (x, y) with a custom shuffle

Source: pack question bank B5: "Random generator for a range (x, y) using an array and a custom shuffle." Pack difficulty: "Not rated" (matched by counting: the pack prints 17 ratings for B2 to B18, so the order is reliable).
Back to the [questions index](00-index.md). Related: [12-math-and-randomness](../lessons/12-math-and-randomness.md), [B04-random-1-to-n-no-repeat](B04-random-1-to-n-no-repeat.md).

## 1. The prompt in my own words

Build a generator for the integers from `x` to `y`. It should give each number once, in random order. Do not call a library shuffle. Write the shuffle yourself. When all numbers were given, start a new round.

This is [B04](B04-random-1-to-n-no-repeat.md) with a start other than 1, and with the shuffle done up front.

## 2. What the interviewer tests

- Can you write Fisher-Yates from memory?
- Do you know the usual bug: swapping with a random index from the whole array? This gives a biased shuffle.
- Edge cases: `x == y`, `x > y`, negative numbers, a huge range.
- Can you say why the bias exists, with a number?

## 3. Clarifying questions, with default answers

| Question | Default answer |
|---|---|
| Is `y` included? | Yes: `[x, y]`. |
| `x > y`? | Raise `ValueError`. |
| Negative values? | Allowed. |
| Is the range big? | Up to about 1e6 for the array version [GUESS]. For 1e12, a sparse version. |
| Reshuffle when the round ends? | Yes. |
| Seedable for tests? | Yes, I take a `random.Random`. |

## 4. Assumptions

- `y - x + 1` fits in memory for the array version.
- Python's `random.Random.randint` is uniform.
- "Custom shuffle" means: I write the loop, but I may call `randint` for one index.

## 5. Brute force, with code and cost

The simple way: write each swap as "for each place `i`, swap with a random place `j` from the whole array". It looks right. It is wrong. For 3 items it makes 3 × 3 × 3 = 27 equally likely paths. There are 6 orders, and 27 does not divide by 6. So some orders get 5 paths and some get 4. The code has `biased_shuffle` and counts the result. Real run (below): the three orders `(1,3,2)`, `(2,1,3)`, `(2,3,1)` came about 11,000 times and the other three about 8,900 times, from 60,000 runs. The right answer is 10,000 each.

## 6. Thought process to the better approach

Fisher-Yates:

1. Go `i` from the last index down to 1.
2. Pick `j` at random in `[0, i]` (inclusive, and **only** up to `i`).
3. Swap `a[i]` and `a[j]`.

Why this is uniform: at step `i` the item put in place `i` is chosen from the `i + 1` items still unplaced, each with chance `1/(i+1)`. Multiply: `1/n × 1/(n-1) × ... × 1/2` = `1/n!`. So each order has the same chance. After step `i`, place `i` is never touched again.

Generator:

- Build `arr = [x..y]`, shuffle it.
- `next()` returns `arr[pos]` and moves `pos` forward.
- When `pos` reaches the end, shuffle again and set `pos = 0`.
- Cost: O(n) to build and to reshuffle, O(1) per `next` on average.

Compare with [B04](B04-random-1-to-n-no-repeat.md): that one shuffles lazily, one swap per call. This one shuffles all at once. The output has the same distribution.

Huge range: the `SparseRangeGenerator` keeps a dict of only the slots that moved. The same lazy swap, with a virtual array where `arr[i] = x + i` unless the dict says otherwise.

## 7. Optimal Python code

```python
import random
from collections import Counter


# Correct custom shuffle (Fisher-Yates): for i from the end, swap a[i] with a random a[j], j in [0, i].
# O(n) time, O(1) extra space, every order has the same chance.
def shuffle(a, rng):
    for i in range(len(a) - 1, 0, -1):
        # j must stay inside [0, i]. Using the whole array is the classic bias bug.
        j = rng.randint(0, i)
        a[i], a[j] = a[j], a[i]


# The common WRONG version: swap each place with a random place from the WHOLE array.
# It makes n**n equal paths, which cannot split evenly into n! orders.
def biased_shuffle(a, rng):
    for i in range(len(a)):
        j = rng.randint(0, len(a) - 1)
        a[i], a[j] = a[j], a[i]


class RangeGenerator:
    # Gives every integer in [x, y] once, in random order, then shuffles again for the next round.
    def __init__(self, x, y, rng=None):
        if x > y:
            raise ValueError("x must be <= y")
        self.rng = rng or random.Random()
        self.arr = list(range(x, y + 1))
        self.pos = 0
        shuffle(self.arr, self.rng)

    # O(1) per call; the reshuffle costs O(n) once per n calls, so O(1) amortised.
    def next(self):
        if self.pos == len(self.arr):
            shuffle(self.arr, self.rng)
            self.pos = 0
        v = self.arr[self.pos]
        self.pos += 1
        return v


# For a huge range, store only the swapped slots in a dict. O(1) memory per call, no big array.
class SparseRangeGenerator:
    def __init__(self, x, y, rng=None):
        if x > y:
            raise ValueError("x must be <= y")
        self.x, self.n = x, y - x + 1
        self.rng = rng or random.Random()
        # slot index -> value stored there (only where it differs from x + index)
        self.moved = {}
        self.remaining = self.n

    def next(self):
        if self.remaining == 0:
            self.moved.clear()
            self.remaining = self.n
        i = self.rng.randrange(self.remaining)
        last = self.remaining - 1
        value = self.moved.get(i, self.x + i)
        self.moved[i] = self.moved.get(last, self.x + last)
        # slot `last` leaves the live range
        self.moved.pop(last, None)
        self.remaining -= 1
        return value


if __name__ == "__main__":
    # one round gives every number once
    g = RangeGenerator(-3, 4, random.Random(1))
    r = [g.next() for _ in range(8)]
    assert sorted(r) == list(range(-3, 5))
    # second round is again a full set
    assert sorted(g.next() for _ in range(8)) == list(range(-3, 5))
    # x == y
    assert RangeGenerator(7, 7).next() == 7
    # x > y
    try:
        RangeGenerator(5, 4)
        assert False
    except ValueError:
        pass
    # fairness: correct shuffle vs the biased one, n = 3, 60000 runs each
    rng = random.Random(11)
    good, bad = Counter(), Counter()
    for _ in range(60000):
        a = [1, 2, 3]
        shuffle(a, rng)
        good[tuple(a)] += 1
        b = [1, 2, 3]
        biased_shuffle(b, rng)
        bad[tuple(b)] += 1
    print("correct :", dict(sorted(good.items())))
    print("biased  :", dict(sorted(bad.items())))
    assert all(9000 < v < 11000 for v in good.values())
    # the biased one is off by a lot: 3**3 = 27 paths over 6 orders; 27 paths cannot split evenly into 6 orders: some orders get 5 paths, some 4
    assert max(bad.values()) - min(bad.values()) > 1500
    # sparse version also gives full rounds, even for a huge range
    s = SparseRangeGenerator(10, 19, random.Random(2))
    for _ in range(3):
        assert sorted(s.next() for _ in range(10)) == list(range(10, 20))
    big = SparseRangeGenerator(0, 10**12, random.Random(2))
    vals = [big.next() for _ in range(1000)]
    assert len(set(vals)) == 1000
    print("sample round x=-3,y=4:", r)
    print("all asserts passed")
```

## 8. Dry run on a small input

Range `[1, 3]`, `arr = [1, 2, 3]`. Suppose the random picks are `i=2, j=0` and then `i=1, j=1`.

| Step | i | j | Swap | arr after |
|---|---|---|---|---|
| start | | | | [1, 2, 3] |
| 1 | 2 | 0 | a[2] ↔ a[0] | [3, 2, 1] |
| 2 | 1 | 1 | a[1] ↔ a[1] | [3, 2, 1] |

Loop ends (we stop at i = 1). `next()` returns 3, then 2, then 1. The fourth call reshuffles and starts again.

## 9. Tests and edge cases

One round of `[-3, 4]` gives every number once. A second round also does. `x == y` returns that number. `x > y` raises. Then 60,000 shuffles of `[1,2,3]` with the correct and the biased version, and the sparse version on a range of 1e12 + 1.

### Test run

```text
$ python3 b05.py
correct : {(1, 2, 3): 9994, (1, 3, 2): 9955, (2, 1, 3): 10045, (2, 3, 1): 9889, (3, 1, 2): 9998, (3, 2, 1): 10119}
biased  : {(1, 2, 3): 8930, (1, 3, 2): 11045, (2, 1, 3): 11060, (2, 3, 1): 11090, (3, 1, 2): 8960, (3, 2, 1): 8915}
sample round x=-3,y=4: [0, 3, -2, 2, 4, -3, 1, -1]
all asserts passed
(exit code 0)
```

## 10. Complexity

| | Time | Space |
|---|---|---|
| Build + shuffle | O(n) | O(n) |
| `next()` | O(1) amortised | |
| Sparse version | O(1) per call | O(calls in the current round) |

## 11. How to present it in a 45-minute round

| Minutes | What I do |
|---|---|
| 0-4 | Restate. Ask inclusive, `x > y`, size. |
| 4-9 | Write the naive shuffle. Say "I think this has a bias. Let me check with 3 items." |
| 9-15 | Count paths: 27 vs 6. Show the correct loop. |
| 15-27 | Write `shuffle` and `RangeGenerator`. |
| 27-35 | Dry run and tests. |
| 35-45 | Sparse version for a huge range. Thread safety. |

## 12. Follow-ups, with spoken answers

**Q: Can you do it without storing the whole range?**
"Yes. I keep a dict of swapped slots. It is the same lazy swap as in B04. Memory is the number of calls in the round."

**Q: How do you test that a shuffle is fair?**
"For 3 items I run it many times and count the six orders. Each should be near one sixth. For bigger n, I count how often each value lands in each place."

**Q: What does `random.shuffle` use?**
"I believe it is the same Fisher-Yates idea, but I did not open the source for this, so I do not state it as fact." [GUESS]

**Q: Thread-safe?**
"A lock around `next`, which does three steps. The GIL does not make them atomic."

## 13. Common mistakes

- `j = randint(0, n-1)` for every `i`. This is the biased version.
- `j = randint(0, i)` but looping forward with the wrong bound.
- An off-by-one on the range: `range(x, y)` leaves out `y`. Use `range(x, y + 1)`.
- Forgetting to reshuffle at the end of a round, so each round has the same order.
- Using `random.randint` (which includes both ends) like `randrange` (which excludes the end).

## 14. Say it like this

"I build an array of the numbers from x to y. I write the shuffle myself: I go from the last place down to the second. At place i, I choose j at random from zero to i, and I swap. It is important that j is limited to i.

Why? At each step, each item that is not placed yet has the same chance. The chances multiply to one over n factorial, so every order is equally likely.

A common bug is to pick j from the whole array each time. For three items that makes 27 paths for 6 orders, and 27 does not split evenly. I can show that with a count.

The generator returns the array one by one. When it reaches the end, it shuffles again. Next is O(1) on average. For a very large range, I keep only the swapped slots in a dict, so memory is small."
