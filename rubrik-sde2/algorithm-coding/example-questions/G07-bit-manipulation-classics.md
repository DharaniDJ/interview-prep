# G07. Bit manipulation classics

> Added after review RV-8. The Rubrik doc lists "Bit Manipulation & Mathematical Problems", and no other question file practises bits directly. This file has five small problems in one place. Numbers and titles checked in the doocs/leetcode GitHub mirror (not leetcode.com): LeetCode 136 "Single Number", 231 "Power of Two", 338 "Counting Bits", 190 "Reverse Bits", 191 "Number of 1 Bits", 78 "Subsets".
> Related: lesson [bit manipulation](../lessons/11-bit-manipulation.md), question [F05, bitmask subset selection](F05-bitmask-subset-selection.md). Back to [index](00-index.md).

## 1. The prompt (my words)

Five short tasks:

1. **Single number (LC 136).** Every value appears twice, except one. Find the one.
2. **Power of two (LC 231).** Is `n` a power of two?
3. **Counting bits (LC 338) and number of 1 bits (LC 191).** For `0..n`, give the count of 1-bits of each number.
4. **Reverse bits (LC 190).** Reverse the 32 bits of a number.
5. **Subsets as bitmasks (LC 78).** List all subsets of a list of distinct numbers.

Example: `count_bits(5)` is `[0, 1, 1, 2, 1, 2]`.

## 2. What the interviewer tests

- Do you know `&`, `|`, `^`, `<<`, `>>` and what each does to a bit?
- Do you know the two tricks: `x ^ x = 0` and `n & (n - 1)` removes the lowest 1-bit?
- Do you know how Python ints differ from 32-bit ints in Java or C++?

## 3. Clarifying questions

| Question | Default answer I assume |
|---|---|
| Signed or unsigned, and how wide? | Ask. Reverse bits uses a fixed width (32). Python ints have no width. |
| Negative inputs? | For single number: fine. For popcount and reverse: I mask to the width first. |
| Elements in a subset list distinct? | Yes (as in LC 78). |
| Size limit for subsets? | Small. The output has `2^n` lists, so `n` is about 20 at most. |

## 4. Assumptions

- Width is 32 where a width matters.
- I use only `int` and plain lists. No `bin().count` in the final code (I use it only in the tests, as a checker).

## 5. Brute force

Each problem has a slow but clear first answer: a dict of counts, repeated halving, a bit-by-bit loop for every number, reverse a text of 0s and 1s, `itertools.combinations` for every size.

```python
from itertools import combinations


def single_number_brute(nums: list[int]) -> int:
    # Count every value in a dict. The one with count 1 is the answer.
    seen: dict[int, int] = {}
    for x in nums:
        seen[x] = seen.get(x, 0) + 1
    return next(k for k, c in seen.items() if c == 1)


def is_power_of_two_brute(n: int) -> bool:
    # Keep halving while the number is even. A power of two ends at exactly 1.
    if n <= 0:
        return False
    while n % 2 == 0:
        n //= 2
    return n == 1


def count_bits_brute(n: int) -> list[int]:
    # For each number from 0 to n, look at every bit one by one.
    out = []
    for i in range(n + 1):
        c, x = 0, i
        while x:
            c += x & 1
            x >>= 1
        out.append(c)
    return out


def reverse_bits_brute(x: int, width: int = 32) -> int:
    # Turn the number into a text of `width` bits, reverse the text, read it back.
    return int(format(x, f"0{width}b")[::-1], 2)


def subsets_brute(nums: list[int]) -> list[list[int]]:
    # Build subsets by picking every size with itertools.
    out = []
    for k in range(len(nums) + 1):
        out.extend([list(c) for c in combinations(nums, k)])
    return out


if __name__ == "__main__":
    assert single_number_brute([4, 1, 2, 1, 2]) == 4
    assert is_power_of_two_brute(16) and not is_power_of_two_brute(18)
    assert not is_power_of_two_brute(0) and not is_power_of_two_brute(-8)
    assert count_bits_brute(5) == [0, 1, 1, 2, 1, 2]
    assert reverse_bits_brute(0b1011, 4) == 0b1101
    assert len(subsets_brute([1, 2, 3])) == 8
    print("brute ok", count_bits_brute(5), reverse_bits_brute(43261596), len(subsets_brute([1, 2, 3])))
```

Test run:

```text
brute ok [0, 1, 1, 2, 1, 2] 964176192 8
```

Complexity:

| Problem | Brute force |
|---|---|
| Single number | time `O(n)`, space `O(n)` (dict) |
| Power of two | time `O(log n)` |
| Counting bits | time `O(n log n)` |
| Reverse bits | time `O(w)`, plus a text copy |
| Subsets | time `O(n * 2^n)` (any method, the output has `2^n` lists) |

## 6. Thought process

**Python ints first.** Python ints are unbounded. There is no overflow and no fixed width. A negative number acts as if it has infinite 1-bits on the left (`-1` is `...1111`). So:

| Fact | Example |
|---|---|
| `~x` equals `-x - 1` | `~5 == -6` |
| `x & mask` gives the low bits only | `-1 & 0xFF == 255` |
| Right shift of a negative keeps the sign | `-8 >> 1 == -4` |
| For a fixed width `w`, mask with `(1 << w) - 1` | `to_unsigned(-1) == 2**32 - 1` |
| To go back to signed, subtract `2**w` if the top bit is set | `to_signed(2**32 - 1) == -1` |

Picture: a very long row of light switches. In Java the row has 32 switches. In Python the row never ends, so you cut it to `w` switches yourself.

**1. Single number.** XOR has two rules: `x ^ x = 0`, `x ^ 0 = x`. It does not care about order. XOR all the numbers. Pairs cancel. The single value is left. `O(n)` time, `O(1)` space.

**2. Power of two.** A power of two has exactly one 1-bit: `1000`. Then `n - 1` is `0111`. So `n & (n - 1) == 0`. Also check `n > 0`.

**3. Counting bits.** Kernighan: `n & (n - 1)` clears the lowest 1-bit. Count how many loops until 0. That is the number of 1-bits. For a whole range, use a DP: `bits(i) = bits(i >> 1) + (i & 1)`. Shifting right drops the last bit, which is already counted for a smaller number.

| `i` | binary | `i >> 1` | `bits(i >> 1)` | last bit | `bits(i)` |
|---|---|---|---|---|---|
| 5 | 101 | 2 | 1 | 1 | 2 |
| 4 | 100 | 2 | 1 | 0 | 1 |

**4. Reverse bits.** Loop `w` times. Shift `out` left by one. Copy the lowest bit of `x` into it. Shift `x` right. After `w` rounds, the bits are reversed. The loop is fixed at `w`, so leading zeros are kept.

**5. Subsets.** A subset of `n` items is a choice of in or out for each item. That is an `n`-bit number. Count `mask` from `0` to `2^n - 1`. If bit `i` is set, `nums[i]` is in the subset.

## 7. Optimal code

```python
import random
from functools import reduce
from itertools import combinations


def single_number(nums: list[int]) -> int:
    # x ^ x = 0 and x ^ 0 = x, so pairs cancel and only the single value is left.
    return reduce(lambda a, b: a ^ b, nums, 0)


def is_power_of_two(n: int) -> bool:
    # A power of two has one 1-bit. n & (n - 1) removes the lowest 1-bit.
    return n > 0 and n & (n - 1) == 0


def count_ones(n: int) -> int:
    # Kernighan: each loop removes the lowest 1-bit. The loop runs once per 1-bit.
    c = 0
    while n:
        n &= n - 1
        c += 1
    return c


def count_bits(n: int) -> list[int]:
    # DP over bits: bits(i) = bits(i >> 1) + (i & 1). i >> 1 is already computed.
    dp = [0] * (n + 1)
    for i in range(1, n + 1):
        dp[i] = dp[i >> 1] + (i & 1)
    return dp


def reverse_bits(x: int, width: int = 32) -> int:
    out = 0
    for _ in range(width):
        # Shift the answer left, then copy the lowest bit of x into it.
        out = (out << 1) | (x & 1)
        x >>= 1
    return out


def subsets(nums: list[int]) -> list[list[int]]:
    n = len(nums)
    res = []
    # Each number mask from 0 to 2^n - 1 is one subset: bit i set means nums[i] is in.
    for mask in range(1 << n):
        res.append([nums[i] for i in range(n) if mask >> i & 1])
    return res


def to_unsigned(x: int, width: int = 32) -> int:
    # Python ints are unbounded. Mask to `width` bits to get the two's complement view.
    return x & ((1 << width) - 1)


def to_signed(x: int, width: int = 32) -> int:
    # If the top bit is set, subtract 2^width to get the negative value.
    x &= (1 << width) - 1
    return x - (1 << width) if x >> (width - 1) else x


def ref_reverse(x, width):
    return int(format(x, f"0{width}b")[::-1], 2)


if __name__ == "__main__":
    assert single_number([4, 1, 2, 1, 2]) == 4
    assert single_number([7]) == 7
    assert single_number([-3, 5, 5]) == -3
    assert is_power_of_two(1) and is_power_of_two(1024) and is_power_of_two(2 ** 100)
    assert not is_power_of_two(0) and not is_power_of_two(-8) and not is_power_of_two(6)
    assert count_bits(5) == [0, 1, 1, 2, 1, 2]
    assert count_bits(0) == [0]
    assert count_ones(0b10110) == 3 and count_ones(0) == 0
    assert reverse_bits(0b00000010100101000001111010011100) == 0b00111001011110000010100101000000
    assert reverse_bits(43261596) == 964176192
    assert reverse_bits(0b1011, 4) == 0b1101
    assert sorted(subsets([1, 2, 3])) == sorted([[], [1], [2], [3], [1, 2], [1, 3], [2, 3], [1, 2, 3]])
    assert subsets([]) == [[]]
    # Negative numbers: Python has infinite sign bits, so -1 is ...1111 forever.
    assert -1 & 0xFF == 255
    assert to_unsigned(-1) == 2 ** 32 - 1 and to_signed(2 ** 32 - 1) == -1
    assert to_signed(2 ** 31) == -(2 ** 31) and to_signed(2 ** 31 - 1) == 2 ** 31 - 1
    # ~x is -x - 1 in Python, never a big positive number.
    assert ~5 == -6 and ~0 == -1
    # n & (n - 1) on a negative number does not stop at 0: do not use Kernighan on negatives.
    assert count_ones(to_unsigned(-1)) == 32
    random.seed(11)
    for _ in range(500):
        arr = random.sample(range(-50, 50), random.randint(1, 6))
        x = random.choice(arr)
        data = arr + arr
        data.remove(x)
        random.shuffle(data)
        assert single_number(data) == x
        n = random.randint(-5, 200)
        assert is_power_of_two(n) == (n > 0 and bin(n).count("1") == 1)
        m = random.randint(0, 300)
        assert count_bits(m) == [bin(i).count("1") for i in range(m + 1)]
        v = random.randint(0, 2 ** 32 - 1)
        assert reverse_bits(v) == ref_reverse(v, 32) and count_ones(v) == bin(v).count("1")
        s = random.sample(range(10), random.randint(0, 6))
        ref = [list(c) for k in range(len(s) + 1) for c in combinations(s, k)]
        assert sorted(subsets(s)) == sorted(ref)
    print("best ok", count_bits(5), reverse_bits(43261596), to_signed(2 ** 32 - 1), "500 random rounds match brute")
```

## 8. Dry run

`count_bits(5)`:

| `i` | `i >> 1` | `dp[i >> 1]` | `i & 1` | `dp[i]` |
|---|---|---|---|---|
| 0 | | | | 0 |
| 1 | 0 | 0 | 1 | 1 |
| 2 | 1 | 1 | 0 | 1 |
| 3 | 1 | 1 | 1 | 2 |
| 4 | 2 | 1 | 0 | 1 |
| 5 | 2 | 1 | 1 | 2 |

Result `[0, 1, 1, 2, 1, 2]`.

`single_number([4, 1, 2, 1, 2])`: `0 ^ 4 = 4`, `4 ^ 1 = 5`, `5 ^ 2 = 7`, `7 ^ 1 = 6`, `6 ^ 2 = 4`. The answer is 4.

`subsets([1, 2, 3])` with masks: `000 → []`, `001 → [1]`, `010 → [2]`, `011 → [1, 2]`, `100 → [3]`, `101 → [1, 3]`, `110 → [2, 3]`, `111 → [1, 2, 3]`.

## 9. Tests

The script checks the examples, the LC reverse-bits example value (`43261596` becomes `964176192`), negative numbers, masking to 32 bits, `~x`, and 500 random rounds that compare every function with a brute or built-in checker (`bin().count`, a text reverse, `itertools.combinations`).

Test run:

```text
best ok [0, 1, 1, 2, 1, 2] 964176192 -1 500 random rounds match brute
```

## 10. Complexity

| Problem | Time | Space |
|---|---|---|
| Single number | `O(n)` | `O(1)` |
| Power of two | `O(1)` | `O(1)` |
| Count ones in one number | `O(k)`, `k` = number of 1-bits | `O(1)` |
| Counting bits `0..n` | `O(n)` | `O(n)` for the answer |
| Reverse bits | `O(w)` | `O(1)` |
| Subsets | `O(n * 2^n)` | `O(n * 2^n)` for the output |

In Python the `O(1)` for a power-of-two check holds for ints that fit a machine word. For huge ints the operation costs `O(size in bits)`. [GUESS: I did not measure this.]

## 11. 45-minute plan

This file has five small problems, so in a real round you get one or two of them.

| Minute | What I do |
|---|---|
| 0-4 | Prompt. Ask: width, signed or unsigned. |
| 4-9 | Brute force (dict, halving, text reverse). |
| 9-15 | State the bit rule I will use: XOR cancel, or `n & (n - 1)`. |
| 15-27 | Code. |
| 27-33 | Dry run on a 4-bit example. |
| 33-40 | Test negative numbers and zero. |
| 40-45 | Follow-ups. |

## 12. Follow-ups

| Question | Spoken answer |
|---|---|
| Every value appears 3 times except one  | Count each bit position over all numbers, modulo 3. [GUESS: idea only. I did not open the problem, so I print no number.] |
| Two numbers appear once, the rest twice? | XOR all gives `a ^ b`. Take any 1-bit of it (`x & -x`). Split the numbers by that bit. XOR each group. [GUESS: standard idea, not checked against a source.] |
| Why `x & -x` gives the lowest 1-bit? | `-x` is `~x + 1`. Adding 1 flips the trailing 1s of `~x` and the first 0. Only the lowest 1-bit of `x` is 1 in both. |
| How to do this for a negative number in popcount? | Mask first: `x & 0xFFFFFFFF`. Otherwise `n &= n - 1` never reaches 0 for a negative Python int, so the loop never ends. |
| Reverse bits called many times? | Build a table for 8-bit chunks (256 entries). Reverse 4 chunks and swap their places. |
| Subsets with duplicates? | Sort first. Skip a mask if it takes a duplicate without taking the one before it. [GUESS: one common approach; I did not code it here.] |
| Where do bitmask subsets help in a DP? | When a state is "which of at most 16 to 20 items are taken". See [F05](F05-bitmask-subset-selection.md). |

## 13. Common mistakes

- Writing `~x` and expecting a 32-bit result.
- Using `>>` on a negative number and expecting zeros to come in from the left.
- Forgetting `n > 0` in the power-of-two check (`0 & -1 == 0`).
- Running `n &= n - 1` on a negative Python int (infinite loop).
- Reversing with `bin(x)[::-1]` and losing the leading zeros.
- Using `^` as power. In Python, `^` is XOR, `**` is power.

## 14. Say it like this

"First I ask the width and if it is signed. Python ints have no fixed width, so I mask when it matters. For the single number I XOR everything. A number XOR itself is zero, so pairs cancel and the single one stays. For a power of two, there is exactly one 1-bit. Subtracting 1 flips it and the zeros below it. So `n & (n - 1)` is zero, if `n` is positive. For counting bits from 0 to `n`, each number has the same bits as itself shifted right by one, plus its last bit. That is a simple DP in `O(n)`. For reverse bits I loop 32 times, shifting the answer left and taking the lowest bit of the input. For subsets, every number from 0 to `2^n - 1` is a mask, and a set bit means I take that item. I checked all five with random tests against slow versions."
