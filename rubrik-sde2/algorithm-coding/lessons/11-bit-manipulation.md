# 11. Bit manipulation

The Rubrik doc lists "Bit Manipulation & Mathematical Problems". The pack's F3 campus set mentions "bitmask subset selection", and its hard DSA list mentions bitmask.

Previous: [10](10-binary-search.md). Next: [12](12-math-and-randomness.md). [Index](00-index.md).

## 1. The idea in plain words

A number is a row of on/off switches (bits). Bit tricks use the CPU's fast operations on all switches at once.

| Op | Meaning | Example |
|---|---|---|
| `a & b` | 1 only if both 1 | `6 & 3 = 2` |
| `a \| b` | 1 if either is 1 | `6 \| 3 = 7` |
| `a ^ b` | 1 if they differ | `6 ^ 3 = 5` |
| `~a` | flip all bits | `~5 = -6` |
| `a << k` | multiply by 2^k | `3 << 2 = 12` |
| `a >> k` | divide by 2^k, rounds down | `13 >> 1 = 6` |

Key facts:

- `x ^ x = 0` and `x ^ 0 = x`. So XOR cancels pairs.
- `n & (n - 1)` clears the lowest set bit.
- `n & -n` keeps only the lowest set bit.
- A set of up to about 20 items fits in one int. Bit i says "item i is in the set". That is a **bitmask**. 2^20 is about a million states.

## 2. Real-life analogy

A row of light switches in a hall. A mask is a pattern, like "switches 1 and 3 on". `&` checks which switches are on in both patterns. XOR flips switches where patterns differ. A bitmask for a team of 5 people: bit i is on if person i joined the trip.

## 3. Diagram

```text
n       = 12 = 1100
n - 1   = 11 = 1011
n&(n-1) =  8 = 1000   (lowest 1 gone)

n       = 12 = 01100
-n      =    ...10100  (two's complement)
n & -n  =  4 = 00100   (lowest 1 only)
```

```mermaid
flowchart LR
    A["1100"] -->|"n & (n-1)"| B["1000"]
    B -->|"n & (n-1)"| C["0000"]
```

## 4. Signals in a problem

- "Appears twice except one" or "find the missing number": XOR.
- "n <= 20" or "n <= 15" with "choose a subset" or "assign": loop over all 2^n masks and check each. 2^20 is about a million, which is fine.
- "Power of two", "count set bits", "parity".
- "Subsets of n <= 20 items", "assign people to tasks", "visited set in a small graph": bitmask (and bitmask DP).
- "Without extra space" or "O(1) space" on integers.
- "32-bit integer" statements (shifts, reverse bits, overflow).
- Flags packed in one integer (permissions: read, write, execute).

## 5. Template code

Contents: popcount (slow, Kernighan, `int.bit_count`), power of two, lowbit, single number, two singles, all subsets with a mask, submask walk, 32-bit signed conversion, reverse 32 bits, count bits DP, swap with XOR, set/clear/toggle/test a bit.

```python
import itertools


# Brute force popcount: test each bit. O(bits).
def popcount_slow(n):
    c = 0
    while n:
        c += n & 1
        n >>= 1
    return c


# Kernighan: n & (n-1) clears the lowest set bit. O(number of set bits).
def popcount_kernighan(n):
    c = 0
    while n:
        n &= n - 1
        c += 1
    return c


# Power of two has exactly one set bit.
def is_power_of_two(n):
    return n > 0 and n & (n - 1) == 0


# Lowest set bit as a number: n & -n works on Python ints.
def lowbit(n):
    return n & -n


# Single Number: every item appears twice except one. XOR cancels pairs.
def single_number(a):
    x = 0
    for v in a:
        x ^= v
    return x


# Two singles: XOR gives s1^s2. Split the items by any bit where they differ.
def two_singles(a):
    x = 0
    for v in a:
        x ^= v
    bit = x & -x
    p = q = 0
    for v in a:
        if v & bit:
            p ^= v
        else:
            q ^= v
    return sorted((p, q))


# Every subset of a list, using a mask from 0 to 2^n - 1.
def all_subsets(a):
    n = len(a)
    return [[a[i] for i in range(n) if mask >> i & 1] for mask in range(1 << n)]


# Walk all submasks of a mask (used in bitmask DP). Includes 0.
def submasks(mask):
    sub = mask
    out = []
    while True:
        out.append(sub)
        if sub == 0:
            break
        sub = (sub - 1) & mask
    return out


# Python ints are unbounded. To act like a 32-bit signed int, mask and fix the sign.
def to_int32(n):
    n &= 0xFFFFFFFF
    return n - (1 << 32) if n & 0x80000000 else n


# Reverse the lowest 32 bits.
def reverse_bits32(n):
    r = 0
    for _ in range(32):
        r = (r << 1) | (n & 1)
        n >>= 1
    return r


# Count bits for 0..n with DP: bits[i] = bits[i >> 1] + (i & 1).
def count_bits_upto(n):
    b = [0] * (n + 1)
    for i in range(1, n + 1):
        b[i] = b[i >> 1] + (i & 1)
    return b


if __name__ == "__main__":
    for n in range(0, 2000):
        assert popcount_slow(n) == popcount_kernighan(n) == n.bit_count() == bin(n).count("1")
    assert is_power_of_two(1) and is_power_of_two(64) and not is_power_of_two(0) and not is_power_of_two(6)
    assert lowbit(12) == 4 and lowbit(8) == 8
    assert single_number([4, 1, 2, 1, 2]) == 4
    assert two_singles([1, 2, 1, 3, 2, 5]) == [3, 5]
    assert all_subsets([1, 2, 3]) == [[], [1], [2], [1, 2], [3], [1, 3], [2, 3], [1, 2, 3]]
    assert sorted(submasks(0b101)) == [0, 1, 4, 5]
    assert len(submasks(0b1111)) == 16
    # negative numbers: Python shows infinite 1s on the left
    assert -1 & 0xFF == 255
    # arithmetic shift floors toward minus infinity
    assert -5 >> 1 == -3
    assert ~5 == -6
    assert to_int32(0xFFFFFFFF) == -1
    assert to_int32(2**31) == -(2**31)
    assert to_int32(2**31 - 1 + 1) == -(2**31)
    assert reverse_bits32(0b1011) == 0b1101 << 28
    assert count_bits_upto(5) == [0, 1, 1, 2, 1, 2]
    # check all submasks sum to 3^n over every mask of n=4 bits
    assert sum(len(submasks(m)) for m in range(16)) == 3 ** 4
    # swap without temp
    a, b = 6, 9
    a ^= b
    b ^= a
    a ^= b
    assert (a, b) == (9, 6)
    # set, clear, toggle, test bit i
    x = 0b1000
    i = 1
    assert x | (1 << i) == 0b1010
    assert x & ~(1 << 3) == 0
    assert x ^ (1 << 3) == 0
    assert (0b1010 >> 1) & 1 == 1
    # subsets of size 2 via mask equals itertools.combinations
    assert sum(1 for m in range(1 << 5) if m.bit_count() == 2) == len(list(itertools.combinations(range(5), 2)))
    print("popcount(12):", popcount_kernighan(12), "| two_singles:", two_singles([1, 2, 1, 3, 2, 5]), "| to_int32(0xFFFFFFFF):", to_int32(0xFFFFFFFF))
    print("all bit checks passed")
```

Test run:

```text
popcount(12): 2 | two_singles: [3, 5] | to_int32(0xFFFFFFFF): -1
all bit checks passed
```

## 6. Thought process

1. **Brute force.** Loop over bits one by one, or use a `set` and `Counter`. O(n) space.
2. **Better.** XOR needs O(1) space. A mask replaces a `set` of small ints and is faster to copy and compare.
3. **Python care.** Ints are unbounded. There is no overflow and no fixed width. `~x` is `-x - 1`. Negative numbers act as if they have infinite 1s on the left. To model 32-bit, mask with `0xFFFFFFFF`, then convert to signed if bit 31 is set (see `to_int32`).

Complexity: bit ops on small ints are O(1). `bit_count()` on a big int is O(size in words). Subset enumeration is O(2^n * n). Walking all submasks of all masks is O(3^n).

## 7. Worked examples with dry runs

**Kernighan, n = 12 (1100).**
- `12 & 11 = 8` (1000). count 1.
- `8 & 7 = 0`. count 2.
- Answer 2. Loop ran 2 times, one per set bit.

**Two singles, `[1, 2, 1, 3, 2, 5]`.**
- XOR of all = `3 ^ 5 = 6` (110). The two answers differ in some bit.
- Lowest set bit of 6 is 2 (010). Split the numbers by "has bit 2".
- With bit 2: 2, 3, 2. XOR = 3.
- Without: 1, 1, 5. XOR = 5.
- Answer 3 and 5.

**Subsets of `[a, b, c]`.** Mask 0 to 7. Mask `101` means a and c. 2^3 = 8 subsets. Test bit i: `mask >> i & 1`.

**Negative numbers.** `-1 & 0xFF = 255`. `-5 >> 1 = -3`, because `>>` rounds toward minus infinity (arithmetic shift). In Java `>>>` does a logical shift. Python has no `>>>`; use `(n & 0xFFFFFFFF) >> k`.

**Set, clear, toggle, test bit i.** `x | (1 << i)`, `x & ~(1 << i)`, `x ^ (1 << i)`, `x >> i & 1`.

**Submask walk.** `sub = (sub - 1) & mask` goes through all subsets of `mask` in decreasing order. Used in DP over subsets.

## 8. Common mistakes

- Operator precedence: `x & 1 == 0` means `x & (1 == 0)` in Python. Write `(x & 1) == 0`.
- Using `~x` and expecting a 32-bit result.
- Using `>>` to divide a negative number and expecting truncation toward zero.
- Bitmask with n > 25 or so: 2^n states is too much.
- Using `1 << i` with a huge i in a loop: it builds a big int, slow.
- Forgetting that `n & (n - 1) == 0` is also true for `n = 0`. Check `n > 0`.
- Writing `a ^= b` swap when `a` and `b` are the same list slot: it zeroes the value.

## 9. How it shows up in the interview

- F5 bitmask subset selection (campus set): [F05-bitmask-subset-selection](../example-questions/F05-bitmask-subset-selection.md).
- F1 minimum swaps to make a binary string a palindrome (counts, parity): [F01-min-swaps-binary-palindrome](../example-questions/F01-min-swaps-binary-palindrome.md).
- B08 minimum moves to make a palindrome: [B08-min-moves-make-palindrome](../example-questions/B08-min-moves-make-palindrome.md) (uses counts and parity; XOR of character parities is a neat check).
- T04 and set-heavy problems: subsets as masks, see recursion in [13](13-recursion-and-backtracking.md).
- I opened [A18-thread-safe-memory-allocator](../../system-coding/example-questions/A18-thread-safe-memory-allocator.md) and searched it for bit, bitmap and mask: it does not use bit tricks. So I removed my earlier guess. Bitmasks stay an algorithm topic here.

## 10. Practice problems

1. Number of 1 bits (use Kernighan and `bit_count`).
2. Power of two, power of four.
3. Single number (XOR), and single number with others appearing three times (count bits mod 3).
4. Missing number from 0..n (XOR of indexes and values).
5. Counting bits for 0..n (DP on `i >> 1`).
6. Reverse bits of a 32-bit integer.
7. Subsets of a list using a mask. Then keep only those with a given sum.
8. Maximum XOR of two numbers in an array (trie of bits, lesson [16](16-tries.md)).

## 11. Say it like this

> A number is a row of bits. XOR cancels equal values, so for "everything appears twice except one" I XOR all numbers. That is O(n) time and O(1) space. The brute force is a hash map, O(n) space.
>
> To count set bits I use `n & (n - 1)`. It clears the lowest set bit, so the loop runs once per set bit.
>
> For subsets of up to about 20 items, I use a mask from 0 to 2^n - 1. Bit i tells whether item i is in the subset.
>
> In Python ints do not overflow. If the problem says 32-bit, I mask with 0xFFFFFFFF and fix the sign.

## 12. Follow-ups

**Q1. Find the missing number from 0..n in O(1) space.**

> XOR all the numbers 0 to n with all the items of the array. Pairs cancel, and the missing number is left. It is O(n) time, O(1) space. The sum formula also works, but in other languages the sum can overflow.

**Q2. Everything appears three times except one.**

> XOR does not work for three. I count bits instead. For each bit position I add up that bit across all numbers. The count mod 3 is the bit of the single number. It takes O(32 n) time and O(1) space. For negative numbers in Python I apply `to_int32` at the end.

**Q3. How do you do `>>>` (logical shift) in Python?**

> Python has only the arithmetic shift `>>`. For a 32-bit logical shift I write `(n & 0xFFFFFFFF) >> k`.

**Q4. Loop over all subsets of n = 20 items and check a rule. How fast is it?**

> There are 2^20, about one million, masks. For each mask I test up to 20 bits, so about 20 million steps. That is fine in a compiled language. In Python I would want a cheaper check per mask, or I would use DP over masks. See [F05-bitmask-subset-selection](../example-questions/F05-bitmask-subset-selection.md).
