# B04: Random numbers 1..N with no repeat until all are used

Source: pack question bank B4: "Random numbers 1..N without repeating until all are exhausted; array-based solution wanted, not a hash set." Pack difficulty: Medium (matched by counting: the pack prints 17 ratings for B2 to B18, so the order is reliable).
Back to the [questions index](00-index.md). Related: [12-math-and-randomness](../lessons/12-math-and-randomness.md), [B05-random-range-custom-shuffle](B05-random-range-custom-shuffle.md), [T03-random-pick-with-weight](T03-random-pick-with-weight.md).

## 1. The prompt in my own words

Write `next()`. Each call returns a number from 1 to N. No number repeats until all N were returned once. After that, a new round starts. Use an array, not a hash set.

Think of a bag of N numbered tickets. You pull one out and keep it aside. When the bag is empty, you put all tickets back.

## 2. What the interviewer tests

- Do you know why "random, retry if seen" is slow at the end?
- Do you know the swap-to-the-end trick (the core step of Fisher-Yates)?
- O(1) per call, and what "start a new round" costs.
- Is each order equally likely? Can you show it?

## 3. Clarifying questions, with default answers

| Question | Default answer |
|---|---|
| Must every order be equally likely? | Yes (uniform). |
| After a round, can the first number of the new round equal the last of the old round? | Yes. I mention it and ask. |
| How large is N? | Up to about 1e6 [GUESS]. Array of N ints is fine. |
| Need a seed for tests? | Yes, I take a `random.Random` object. |
| Thread-safe? | Not now. Follow-up. |

## 4. Assumptions

- N is at least 1.
- `random.Random.randrange` is uniform.
- One array of N ints is allowed (O(N) space).

## 5. Brute force, with code and cost

Keep a set of used numbers. Draw `randint(1, N)`. If it is in the set, draw again. Cost: the chance to hit a new number falls as the set grows. When only `k` numbers are left, the expected number of draws is N/k. A full round costs about N × (1 + 1/2 + ... + 1/N), which is O(N log N) draws in total, and the last single call alone costs about N draws. This is the coupon collector problem. The code has `SetPicker`. It also needs O(N) memory for the set, so it is worse in every way.

## 6. Thought process to the better approach

We want to pick a random item from the unused ones in O(1), and mark it used in O(1).

1. Put all numbers in an array: `arr = [1..N]`.
2. Keep a pointer `remaining`. The first `remaining` slots hold unused numbers. The slots after hold used numbers.
3. To draw: pick a random slot `i` in `[0, remaining)`. The value is `arr[i]`. Swap `arr[i]` with the last unused slot, `arr[remaining-1]`. Then `remaining -= 1`. The drawn number now sits in the used zone.
4. When `remaining` is 0, set it back to N. The array still contains every number (just in a different order), so there is nothing to rebuild.

```text
arr = [1 2 3 4 5], remaining = 5
draw i=1 -> value 2; swap arr[1] with arr[4] -> [1 5 3 4 | 2], remaining = 4
draw i=0 -> value 1; swap arr[0] with arr[3] -> [4 5 3 | 1 2], remaining = 3
```

Why uniform? At each step each unused number has the same chance, 1/remaining. So each order has chance 1/N!. This is the Fisher-Yates shuffle, done lazily one step per call.

Cost: O(1) time per call, O(N) space once.

## 7. Optimal Python code

```python
import random
from collections import Counter


# Brute force: keep a set of used numbers and retry until we hit a new one.
# Expected tries per call grow to N at the end of a round (coupon collector). Bad.
class SetPicker:
    def __init__(self, n, rng=None):
        self.n = n
        self.rng = rng or random.Random()
        self.used = set()

    def next(self):
        if len(self.used) == self.n:
            self.used.clear()
        while True:
            v = self.rng.randint(1, self.n)
            if v not in self.used:
                self.used.add(v)
                return v


class NoRepeatPicker:
    # arr[0:remaining] holds the numbers not yet used. arr[remaining:] holds the used ones.
    def __init__(self, n, rng=None):
        if n < 1:
            raise ValueError("n must be at least 1")
        self.n = n
        self.rng = rng or random.Random()
        self.arr = list(range(1, n + 1))
        self.remaining = n

    # O(1) time per call, O(N) space once.
    def next(self):
        # start a new round: the array already holds every number, so nothing else is needed
        if self.remaining == 0:
            self.remaining = self.n
        # pick a random slot among the unused ones
        i = self.rng.randrange(self.remaining)
        value = self.arr[i]
        # move the last unused number into the hole, and park the picked number at the end
        last = self.remaining - 1
        self.arr[i], self.arr[last] = self.arr[last], self.arr[i]
        self.remaining -= 1
        return value


if __name__ == "__main__":
    # every round of N calls is a permutation of 1..N
    p = NoRepeatPicker(10, random.Random(1))
    for _ in range(5):
        rnd_out = [p.next() for _ in range(10)]
        assert sorted(rnd_out) == list(range(1, 11))
    # N = 1 always returns 1
    p = NoRepeatPicker(1)
    assert [p.next() for _ in range(3)] == [1, 1, 1]
    # invalid N
    try:
        NoRepeatPicker(0)
        assert False
    except ValueError:
        pass
    # fairness for N = 3: each of the 6 orders should show up about 1/6 of the time
    p = NoRepeatPicker(3, random.Random(42))
    c = Counter(tuple(p.next() for _ in range(3)) for _ in range(60000))
    print("orders of 3, 60000 rounds:", dict(sorted(c.items())))
    assert len(c) == 6 and all(9000 < v < 11000 for v in c.values())
    # the set version gives the same answers but does many retries at the end of a round
    s = SetPicker(5, random.Random(3))
    assert sorted(s.next() for _ in range(5)) == [1, 2, 3, 4, 5]
    p = NoRepeatPicker(10, random.Random(9))
    print("sample round of 10:", [p.next() for _ in range(10)])
    print("all asserts passed")
```

## 8. Dry run on a small input

N = 3. Say the random slots chosen are 2, 0, 0.

| Call | arr before | remaining | i | Return | arr after | remaining after |
|---|---|---|---|---|---|---|
| 1 | [1,2,3] | 3 | 2 | 3 | [1,2,3] (swap slot 2 with slot 2) | 2 |
| 2 | [1,2,3] | 2 | 0 | 1 | [2,1,3] (swap slot 0 with slot 1) | 1 |
| 3 | [2,1,3] | 1 | 0 | 2 | [2,1,3] | 0 |
| 4 | [2,1,3] | 0 → reset to 3 | new round | | | |

Round 1 gave 3, 1, 2: each number once.

## 9. Tests and edge cases

Every round of N calls is a permutation, N = 1, invalid N, fairness over 60,000 rounds for N = 3 (six orders, each about 10,000 times), and the set version for comparison.

### Test run

```text
$ python3 b04.py
orders of 3, 60000 rounds: {(1, 2, 3): 9970, (1, 3, 2): 10015, (2, 1, 3): 10044, (2, 3, 1): 9984, (3, 1, 2): 9906, (3, 2, 1): 10081}
sample round of 10: [8, 6, 5, 2, 7, 1, 3, 4, 9, 10]
all asserts passed
(exit code 0)
```

The six counts are all close to 10,000 (the expected value is 60000 / 6), so the orders look uniform.

## 10. Complexity

| | Time per call | Space |
|---|---|---|
| Set + retry | O(1) average at the start, about N at the end of a round | O(N) |
| Array swap-to-the-end | O(1) | O(N) |

## 11. How to present it in a 45-minute round

| Minutes | What I do |
|---|---|
| 0-4 | Restate. Ask uniform? Seed? Round boundary? |
| 4-8 | Set + retry. Explain the slow end. |
| 8-15 | Explain the array split: unused zone, used zone. Draw the 5-number example. |
| 15-25 | Write the class. |
| 25-32 | Dry run with N = 3. |
| 32-40 | Test: permutation each round, N = 1, fairness count. |
| 40-45 | Follow-ups: huge N, thread safety, no repeat across rounds. |

## 12. Follow-ups, with spoken answers

**Q: What if N is 1e12?**
"I cannot allocate the array. I keep a dict that stores only the slots I have swapped. A missing slot means `arr[i] = i + 1`. Memory is O(calls). See `SparseRangeGenerator` in [B05](B05-random-range-custom-shuffle.md)."

**Q: What if the same number must not appear at the end of one round and at the start of the next?**
"After a reset, if the first draw equals the last number of the old round, I draw again from the other slots. I would ask first if the rule is needed."

**Q: Thread-safe?**
"One lock around `next`. It does several steps (read, swap, decrement), so the GIL alone is not enough. I would ask which classes are allowed."

**Q: Prove it is uniform.**
"First draw: each of N numbers has chance 1/N. After it, the others are in the first N-1 slots, and the same argument holds for N-1 numbers. So each order has chance 1/N × 1/(N-1) × ... = 1/N!."

**Q: Why not `random.shuffle` once and then walk?**
"That also works and is simpler. The interviewer asked for the swap method, so I show the lazy one. The walk needs a reshuffle each round, which costs O(N) at once. The lazy one spreads the cost."

## 13. Common mistakes

- Swapping with a random slot in the whole array (not just the unused zone). That makes a bias (see [B05](B05-random-range-custom-shuffle.md)).
- Forgetting to lower `remaining`, so numbers repeat.
- Resetting the array to `1..N` at a new round. It is not needed, and it costs O(N).
- Using `randint(0, remaining)`. This includes `remaining` and is off by one. Use `randrange(remaining)`.
- Returning the value after the swap, which gives the wrong number.

## 14. Say it like this

"I want a number from the unused ones, in O(1). With a set, I would retry when I hit a used number, and that gets slow at the end of a round.

So I use an array of all numbers, and a count called remaining. The first remaining slots are unused. The rest are used. To draw, I pick a random slot among the unused ones. I read its value. Then I swap it with the last unused slot, and I lower remaining by one. The drawn number is now in the used part.

When remaining is zero, I set it back to N. The array already holds every number, so I do not rebuild anything.

Each draw is O(1) time. The space is O(N). Each order has the same chance, because at each step every unused number has chance one over remaining. I will test that with a count on N equal to 3."
