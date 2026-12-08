# 12. Math and randomness

The Rubrik doc lists "Bit Manipulation & Mathematical Problems". The pack's DSA bank has four items that belong here: B1 (LC 2249, count lattice points inside circles, with strict limits: up to 1e3 circles and coordinates to 1e5), B4 (random 1..N without repeat), B5 (random generator for a range with a custom shuffle), and Random Pick with Weight (Tier 3).

Previous: [11](11-bit-manipulation.md). Next: [13](13-recursion-and-backtracking.md). [Index](00-index.md).

## 1. The idea in plain words

Two parts.

**Math tools.**
- gcd: the biggest number that divides both. Euclid: `gcd(a, b) = gcd(b, a % b)`.
- lcm: `a * b / gcd`.
- Modular arithmetic: keep numbers small by taking `% m` after each step. `(a + b) % m` and `(a * b) % m` are safe. Division needs a modular inverse.
- Fast power: square the base and halve the exponent. O(log e).
- Sieve: cross out multiples of each prime to list all primes up to n.
- Combinations: `C(n, r)` from Pascal's triangle, or from factorials and inverses mod a prime.

**Randomness tools.**
- Fisher-Yates shuffle: for i from the end down to 1, swap `a[i]` with `a[j]`, j random in `[0, i]`. Every order has probability 1/n!.
- Reservoir sampling: keep k items from a stream of unknown length. Item number i (0-based) replaces a random slot with probability k/(i+1).
- Weighted random: prefix sums, one random number, then binary search.

## 2. Real-life analogy

gcd: you have 12 red and 18 blue tiles. You want equal square groups with no leftovers. The largest group size is gcd(12, 18) = 6.

Modular arithmetic: a clock. 10 o'clock plus 5 hours is 3 o'clock. You only keep the remainder.

Shuffle: a deck of cards. You pick a random card from the unshuffled part and put it at the end, then shrink the unshuffled part.

Reservoir: a raffle where tickets arrive one by one and you do not know the total. You keep one ticket in hand. The 5th ticket replaces it with probability 1/5.

Weighted random: a dartboard where the slice for "6" is six times wider than for "1".

## 3. Diagram

```text
Weights [1, 3, 6]  -> prefix [1, 4, 10], total 10
r in 0..9
0        -> index 0
1,2,3    -> index 1
4..9     -> index 2
|0|1 2 3|4 5 6 7 8 9|
 w0  w1      w2
```

```text
Fisher-Yates on [A B C D], i = 3:
pick j in 0..3, swap a[3] and a[j]  -> a[3] is final
i = 2: pick j in 0..2 ...
```

```mermaid
flowchart LR
    A["r = random in 0..total-1"] --> B["bisect_right(prefix, r)"] --> C["index"]
```

## 4. Signals in a problem

- "Modulo 10^9 + 7": modular arithmetic, fast power, factorials.
- "Count primes up to n", "factorise": sieve or trial division up to sqrt(n).
- "Count ways to choose": combinations, Pascal.
- Geometry on a grid with limits like 1e5 and 1e3 shapes: loop over one axis only, use `isqrt` on the other.
- "Random", "uniform", "without repeat", "stream of unknown size", "weights": the randomness tools.
- "O(1) per random call" or "array-based, not a hash set" (B4).

## 5. Template code

Contents: gcd, lcm, slow and fast power, modular inverse (Fermat, and Python's `pow(a, -1, p)`), sieve, trial division, Pascal and factorial `nCr`, lattice points for circles (idea of B01), Fisher-Yates, no-repeat random (idea of B04), reservoir sampling, weighted picker (idea of T03). The random tests check counts with wide margins, so they are stable.

```python
import math
import random
from bisect import bisect_right
from collections import Counter


# Euclid: gcd(a, b) = gcd(b, a % b). O(log min(a, b)).
def gcd(a, b):
    while b:
        a, b = b, a % b
    return a


# lcm from gcd. Divide first to keep numbers small (matters in other languages).
def lcm(a, b):
    return a // gcd(a, b) * b


# Brute force power: multiply n times. O(n).
def power_slow(b, e, m):
    r = 1
    for _ in range(e):
        r = r * b % m
    return r


# Fast power: square the base, halve the exponent. O(log e).
def power_mod(b, e, m):
    r = 1
    b %= m
    while e:
        if e & 1:
            r = r * b % m
        b = b * b % m
        e >>= 1
    return r


# Modular inverse for a prime modulus (Fermat's little theorem).
def inv_mod_prime(a, p):
    return power_mod(a, p - 2, p)


# Sieve of Eratosthenes: all primes <= n. O(n log log n).
def sieve(n):
    if n < 2:
        return []
    is_p = bytearray([1]) * (n + 1)
    is_p[0] = is_p[1] = 0
    for i in range(2, int(n ** 0.5) + 1):
        if is_p[i]:
            # start at i*i: smaller multiples were crossed by smaller primes
            is_p[i * i::i] = bytearray(len(range(i * i, n + 1, i)))
    return [i for i in range(n + 1) if is_p[i]]


# Trial division prime test. O(sqrt n).
def is_prime(n):
    if n < 2:
        return False
    i = 2
    while i * i <= n:
        if n % i == 0:
            return False
        i += 1
    return True


# n choose r mod p using Pascal's triangle (small n) - no division needed.
def ncr_pascal(n, r):
    row = [1]
    for _ in range(n):
        row = [1] + [row[i] + row[i + 1] for i in range(len(row) - 1)] + [1]
    return row[r]


# n choose r mod prime p using factorials and inverse factorials.
def make_ncr(n_max, p):
    fact = [1] * (n_max + 1)
    for i in range(1, n_max + 1):
        fact[i] = fact[i - 1] * i % p
    inv = [1] * (n_max + 1)
    inv[n_max] = inv_mod_prime(fact[n_max], p)
    for i in range(n_max, 0, -1):
        inv[i - 1] = inv[i] * i % p

    def ncr(n, r):
        if r < 0 or r > n:
            return 0
        return fact[n] * inv[r] % p * inv[n - r] % p

    return ncr


# Lattice points inside circles (B01 idea): for each x, find y range with isqrt.
# Counts integer points (x, y) with (x-cx)^2 + (y-cy)^2 <= r^2 in ANY circle.
def lattice_points(circles):
    seen = set()
    for cx, cy, r in circles:
        for x in range(cx - r, cx + r + 1):
            dy = math.isqrt(r * r - (x - cx) ** 2)
            for y in range(cy - dy, cy + dy + 1):
                seen.add((x, y))
    return len(seen)


# Fisher-Yates shuffle: every permutation has probability 1/n!. O(n), in place.
def fisher_yates(a, rnd=random):
    a = list(a)
    for i in range(len(a) - 1, 0, -1):
        j = rnd.randint(0, i)
        a[i], a[j] = a[j], a[i]
    return a


# Random 1..N with no repeat until all used (B04 idea): shuffle lazily.
class NoRepeat:
    def __init__(self, n):
        self.a = list(range(1, n + 1))
        self.left = n

    def next(self):
        if self.left == 0:
            self.left = len(self.a)
        i = random.randrange(self.left)
        self.left -= 1
        # move the chosen value to the back, out of the live range
        self.a[i], self.a[self.left] = self.a[self.left], self.a[i]
        return self.a[self.left]


# Reservoir sampling: k items from a stream of unknown length, O(k) memory.
def reservoir(stream, k, rnd=random):
    res = []
    for i, x in enumerate(stream):
        if i < k:
            res.append(x)
        else:
            j = rnd.randint(0, i)
            if j < k:
                res[j] = x
    return res


# Weighted random (T03 idea): prefix sums + binary search.
class WeightedPicker:
    def __init__(self, w):
        self.prefix = []
        s = 0
        for x in w:
            s += x
            self.prefix.append(s)
        self.total = s

    def pick(self):
        # r in [0, total): index = first prefix greater than r
        r = random.randrange(self.total)
        return bisect_right(self.prefix, r)


if __name__ == "__main__":
    random.seed(11)
    for _ in range(300):
        a, b = random.randint(1, 500), random.randint(1, 500)
        assert gcd(a, b) == math.gcd(a, b)
        assert lcm(a, b) == math.lcm(a, b)
        assert gcd(a, b) * lcm(a, b) == a * b
    assert power_mod(3, 200, 1000007) == pow(3, 200, 1000007) == power_slow(3, 200, 1000007)
    P = 1_000_000_007
    assert inv_mod_prime(7, P) * 7 % P == 1
    # built-in inverse, Python 3.8+
    assert pow(7, -1, P) == inv_mod_prime(7, P)
    assert sieve(30) == [2, 3, 5, 7, 11, 13, 17, 19, 23, 29]
    assert sieve(10000) == [i for i in range(10001) if is_prime(i)]
    assert ncr_pascal(10, 3) == math.comb(10, 3) == 120
    ncr = make_ncr(1000, P)
    assert ncr(1000, 500) == math.comb(1000, 500) % P
    assert ncr(5, 7) == 0
    assert lattice_points([(2, 2, 1)]) == 5
    assert lattice_points([(2, 2, 2), (3, 4, 1)]) == 16
    # Fisher-Yates: same items, and each of 6 permutations about 1/6
    assert sorted(fisher_yates(range(10))) == list(range(10))
    cnt = Counter(tuple(fisher_yates([1, 2, 3])) for _ in range(12000))
    assert len(cnt) == 6 and all(1700 < v < 2300 for v in cnt.values()), cnt
    nr = NoRepeat(5)
    for _ in range(4):
        got = [nr.next() for _ in range(5)]
        assert sorted(got) == [1, 2, 3, 4, 5]
    # reservoir: every item is chosen with probability k/n
    cnt = Counter()
    for _ in range(20000):
        for v in reservoir(range(10), 3):
            cnt[v] += 1
    # each item should appear about 6000 times
    assert all(5500 < v < 6500 for v in cnt.values()), cnt
    wp = WeightedPicker([1, 3, 6])
    cnt = Counter(wp.pick() for _ in range(20000))
    assert 1500 < cnt[0] < 2500 and 4800 < cnt[1] < 7200 and 11000 < cnt[2] < 13000, cnt
    print("gcd(48,18):", gcd(48, 18), "| power_mod(3,5,7):", power_mod(3, 5, 7), "| lattice_points circle (2,2,1):", lattice_points([(2, 2, 1)]))
    print("all math checks passed")
```

Test run:

```text
gcd(48,18): 6 | power_mod(3,5,7): 5 | lattice_points circle (2,2,1): 5
all math checks passed
```

## 6. Thought process

1. **Brute force.**
   - Lattice points: loop over every (x, y) in a box: O(circles * r^2). With r up to 1e5, too slow.
   - Power: multiply e times. O(e).
   - Shuffle: pick random items into a new list and test "seen" in a list: O(n^2).
   - No repeat: keep a `set` of used values and retry. Slow near the end (coupon collector) and uses a hash set (B4 asks for an array).
2. **Better.**
   - For each x in the circle's range, `dy = isqrt(r*r - dx*dx)` gives the y range. O(r) per circle. A `set` of points handles overlap (for the very strict limits see [B01](../example-questions/B01-count-lattice-points-in-circles.md)).
   - Fast power: O(log e).
   - Fisher-Yates: O(n) in place.
   - No repeat: shuffle the array once, hand out one by one, reshuffle at the end. Or the lazy version in the code: pick a random index in the live part, swap it to the back, shrink the live part. O(1) per call, O(n) space.
3. **Check** with small cases and compare to `math.gcd`, `math.comb`, `pow`.

Complexity:

| Tool | Time | Space |
|---|---|---|
| gcd | O(log min(a,b)) | O(1) |
| fast power | O(log e) | O(1) |
| sieve to n | O(n log log n) | O(n) |
| nCr table setup | O(n) | O(n) |
| Fisher-Yates | O(n) | O(1) extra |
| no-repeat next() | O(1) | O(n) |
| reservoir | O(n) time over the stream | O(k) |
| weighted pick | O(log n) per pick, O(n) build | O(n) |

## 7. Worked examples with dry runs

**gcd(48, 18).** (48, 18) -> (18, 12) -> (12, 6) -> (6, 0). Answer 6. lcm = 48 // 6 * 18 = 144.

**power_mod(3, 5, 7).** e=5 (101). r=1, b=3.
- bit 1: r = 3, b = 9 % 7 = 2, e=2.
- bit 0: b = 4, e=1.
- bit 1: r = 3 * 4 % 7 = 5, b = 16 % 7 = 2, e=0.
- Answer 5. Check: 3^5 = 243 = 34 * 7 + 5. Yes.

**Sieve of 30.** Start with all True. For i=2, cross 4, 6, 8, ... For i=3, start at 9: 9, 12, 15... For i=5, start at 25: 25, 30. i=6 is past sqrt(30) so stop. The primes left: 2 3 5 7 11 13 17 19 23 29.

**Lattice points, circle (2, 2) with r = 1.** x from 1 to 3.
- x=1: dx=1, `isqrt(1-1)=0`, y in [2,2]. 1 point.
- x=2: dx=0, `isqrt(1)=1`, y in [1,3]. 3 points.
- x=3: 1 point.
- Total 5.

**Reservoir, k=1, stream a b c.**
- a is kept.
- b: j in {0,1}. If j == 0 (prob 1/2), b replaces a.
- c: j in {0,1,2}. If j == 0 (prob 1/3), c replaces.
- P(a kept) = 1/2 * 2/3 = 1/3. P(b) = 1/2 * 2/3 = 1/3. P(c) = 1/3. Uniform.

**Weighted pick, [1, 3, 6].** prefix = [1, 4, 10]. r = 3: `bisect_right([1,4,10], 3) = 1`. Index 1. r = 4: `bisect_right = 2`. Index 2. So index 1 gets r = 1, 2, 3 (three values, weight 3).

**Why Fisher-Yates must use `randint(0, i)` and not `randint(0, n-1)`.** The naive version (swap with any index) gives n^n equal paths for n! orders. n^n is not divisible by n! for n >= 3, so some orders are more likely. The correct loop gives exactly n! paths.

## 8. Common mistakes

- Shuffle with `randint(0, n-1)` in every step (biased).
- Off-by-one in `random.randint`: both ends are included. `random.randrange(n)` excludes n.
- Reservoir: using `randint(0, i)` vs `randint(1, i+1)` inconsistently.
- `(a * b) % m` is fine in Python, but `a % m * b % m` is clearer. In other languages products can overflow; say it.
- Using `/` (float) instead of `//`. Floats lose precision above 2^53.
- `int(x ** 0.5)` for big x. Use `math.isqrt`.
- Sieve loop over `range(2, n)` instead of `sqrt(n)`: slow, not wrong.
- Modular division with `a / b % m`. Use the inverse: `a * pow(b, -1, m) % m` (needs gcd(b, m) = 1).
- Weighted random: using `randint(1, total)` with `bisect_left` and mixing the ends.
- Forgetting a reshuffle or a reset when all values are used (B04).

## 9. How it shows up in the interview

- B01 lattice points in circles: [B01-count-lattice-points-in-circles](../example-questions/B01-count-lattice-points-in-circles.md).
- B04 random 1..N no repeat (array-based): [B04-random-1-to-n-no-repeat](../example-questions/B04-random-1-to-n-no-repeat.md).
- B05 random range (x, y) with a custom shuffle: [B05-random-range-custom-shuffle](../example-questions/B05-random-range-custom-shuffle.md).
- T03 random pick with weight: [T03-random-pick-with-weight](../example-questions/T03-random-pick-with-weight.md). Uses prefix sums ([04](04-prefix-sums-and-difference-arrays.md)) and binary search ([10](10-binary-search.md)).
- Follow-up answers are in section 12.

## 10. Practice problems

1. Greatest common divisor of an array.
2. Count primes below n (sieve).
3. Compute x^n for negative n and for big n.
4. Number of ways to climb stairs, modulo 10^9 + 7 (or any DP with a modulus).
5. Shuffle an array and reset it (implement `shuffle` and `reset`).
6. Pick a random line from a huge file (reservoir with k=1).
7. Random pick with weight: [T03](../example-questions/T03-random-pick-with-weight.md).
8. Count lattice points in several circles: [B01](../example-questions/B01-count-lattice-points-in-circles.md).

## 11. Say it like this

> For gcd I use Euclid: replace (a, b) by (b, a mod b) until b is zero. It is O(log n).
>
> For big powers I use fast power. I square the base and halve the exponent, so it is O(log e). I take the modulus at each step.
>
> For a fair shuffle I use Fisher-Yates. From the last index down, I swap with a random index from 0 to i. Every order has the same chance, 1 over n factorial. It is O(n) time, in place.
>
> For a stream of unknown length I use reservoir sampling with O(k) memory.
>
> For weighted picks I build prefix sums, draw a number below the total, and binary search it.

## 12. Follow-ups

**Q1. Prove that your shuffle is uniform.**

> The loop makes n choices: n, then n-1, then n-2, down to 1 (index i has i + 1 options). So there are n times (n-1) times ... times 1 = n! equal paths, and each path ends in a different order. n! orders, n! paths, so every order has probability 1 over n!. The wrong version, which swaps with any index each time, has n to the power n paths. That is not a multiple of n! for n of 3 or more, so some orders win.

**Q2. The range is 1 to 1e9 and I call `next()` only 10 times. Memory?**

> An array of 1e9 is too big. I use a lazy Fisher-Yates with a dict. The dict holds only the swapped slots: `a[i]` is `d.get(i, i)`. Each call adds at most 2 entries. So memory is O(calls), and each call is O(1).

**Q3. Reservoir sampling: why is each item kept with probability k over n?**

> Take item number i (counted from 1) with i greater than k. It enters with probability k over i. It then survives each later step j with probability (j - 1) over j, because the later item replaces a given slot with probability 1 over j. The product telescopes to k over n. For k = 1 and a, b, c each end up at 1/3 (see the dry run).

**Q4. Weighted pick with updates to the weights.**

> Prefix sums with binary search need a rebuild at O(n) per update. I use a Fenwick tree (lesson [22](22-segment-tree-and-fenwick-tree.md)) over the weights. Update is O(log n), and the pick is a descent in the tree in O(log n).
