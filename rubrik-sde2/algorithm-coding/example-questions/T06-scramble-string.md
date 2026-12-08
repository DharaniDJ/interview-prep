# T06. Scramble String

> Tier 3 breadth question. LeetCode 87, "Scramble String". Number and title checked against the doocs/leetcode GitHub folder `0087.Scramble String`.
> Related lesson: [dynamic programming](../lessons/20-dynamic-programming.md). Back to [index](00-index.md).

## 1. The prompt (my words)

Scramble a string like this: if its length is 1, stop. Otherwise cut it in two non-empty parts. You may swap the two parts, or keep them. Then scramble each part the same way. Given `s1` and `s2`, can `s1` become `s2`?

Example: `"great"` → `"rgeat"` is true. `"abcde"` → `"caebd"` is false.

## 2. What the interviewer tests

- Can you see the recursion (split, swap or not)?
- Can you name the state for memo: two start points and a length?
- Do you use a quick prune (same letters)?

## 3. Clarifying questions

| Question | Default answer I assume |
|---|---|
| Same length? | If not, answer false. |
| Only lowercase letters? | Yes. The code works for any characters. |
| Can scramble choose different cuts at each level? | Yes. |
| Max length? | Small. In the doocs mirror of 87: `1 <= s1.length <= 30`. |

## 4. Assumptions

- Strings are non-empty. Equal strings are a scramble of each other.

## 5. Brute force

Try every cut `i`. For each, test two options: no swap (`s1[:i]` with `s2[:i]`, `s1[i:]` with `s2[i:]`) and swap (`s1[:i]` with the **end** of `s2`, and the rest with the start).

```python
def is_scramble_brute(s1: str, s2: str) -> bool:
    if len(s1) != len(s2):
        return False
    if s1 == s2:
        return True
    n = len(s1)
    # Try every split point. Either keep the order or swap the two halves.
    for i in range(1, n):
        if is_scramble_brute(s1[:i], s2[:i]) and is_scramble_brute(s1[i:], s2[i:]):
            return True
        if is_scramble_brute(s1[:i], s2[n - i:]) and is_scramble_brute(s1[i:], s2[:n - i]):
            return True
    return False


if __name__ == "__main__":
    assert is_scramble_brute("great", "rgeat")
    assert not is_scramble_brute("abcde", "caebd")
    assert is_scramble_brute("a", "a")
    assert not is_scramble_brute("ab", "ac")
    print("brute ok", is_scramble_brute("great", "rgeat"), is_scramble_brute("abcde", "caebd"))
```

Test run:

```text
brute ok True False
```

Complexity: exponential. The same pairs of substrings are checked again and again. [GUESS: exact growth rate not proven.]

## 6. Thought process

1. Every recursive call is about a piece of `s1` and a piece of `s2` of the same length. A piece is described by `(i, j, n)`: start in `s1`, start in `s2`, length. There are `O(n^3)` such triples.
2. Many calls repeat the same triple. So **memoize** them. This is the DP.
3. Quick prune: a scramble never changes the letters. If the sorted letters differ, return false at once.
4. Quick win: if the two pieces are equal, return true.

Picture: a tree of folded paper strips. At each fold you may flip the two halves. Memo means: "I already checked this exact pair of strips, do not check again."

| State | Meaning |
|---|---|
| `go(i, j, n)` | Is `s1[i:i+n]` a scramble of `s2[j:j+n]`? |
| no swap | `go(i, j, k)` and `go(i+k, j+k, n-k)` |
| swap | `go(i, j+n-k, k)` and `go(i+k, j, n-k)` |

## 7. Optimal code

```python
import random
import time
from functools import lru_cache


def is_scramble(s1: str, s2: str) -> bool:
    if len(s1) != len(s2):
        return False

    # Memo key: (start in s1, start in s2, length). Same inputs give the same answer.
    @lru_cache(maxsize=None)
    def go(i: int, j: int, n: int) -> bool:
        a, b = s1[i:i + n], s2[j:j + n]
        if a == b:
            return True
        # Prune: scrambles never change the letters, so sorted letters must match.
        if sorted(a) != sorted(b):
            return False
        for k in range(1, n):
            # No swap: left with left, right with right.
            if go(i, j, k) and go(i + k, j + k, n - k):
                return True
            # Swap: left of s1 matches the right end of s2.
            if go(i, j + n - k, k) and go(i + k, j, n - k):
                return True
        return False

    return go(0, 0, len(s1))


def brute(s1, s2):
    if s1 == s2:
        return True
    n = len(s1)
    for i in range(1, n):
        if brute(s1[:i], s2[:i]) and brute(s1[i:], s2[i:]):
            return True
        if brute(s1[:i], s2[n - i:]) and brute(s1[i:], s2[:n - i]):
            return True
    return False


if __name__ == "__main__":
    assert is_scramble("great", "rgeat")
    assert not is_scramble("abcde", "caebd")
    assert is_scramble("a", "a")
    assert not is_scramble("ab", "ac")
    assert is_scramble("ab", "ba")
    assert not is_scramble("abc", "ab")
    random.seed(4)
    for _ in range(300):
        n = random.randint(1, 6)
        x = "".join(random.choice("abc") for _ in range(n))
        y = "".join(random.sample(x, n))
        assert is_scramble(x, y) == brute(x, y), (x, y)
    # Length 30 of one repeated letter pair: fast with memo, too slow for brute force.
    big = "ab" * 15
    t0 = time.monotonic()
    assert is_scramble(big, big[::-1])
    print("best ok", is_scramble("great", "rgeat"), "300 random match brute; n=30 took",
          "under 5s" if time.monotonic() - t0 < 5 else "too long")
```

## 8. Dry run

`s1 = "great"`, `s2 = "rgeat"`.

| Call | Result |
|---|---|
| `go(0, 0, 5)` | not equal, same letters, try cuts |
| cut `k = 2`, no swap | `go(0, 0, 2)`: `"gr"` vs `"rg"` |
| inside `go(0, 0, 2)` | cut `k = 1`, swap: `"g"` vs last letter of `"rg"` = `"g"` true, and `"r"` vs `"r"` true. So true. |
| `go(2, 2, 3)` | `"eat"` vs `"eat"` equal, true |

Both true, so the answer is true.

## 9. Tests

The script checks the two examples, one letter, a mismatch with equal length, a swap of two letters, different lengths, 300 random pairs against the plain brute force, and one string of length 30.

Test run:

```text
best ok True 300 random match brute; n=30 took under 5s
```

## 10. Complexity

| | Time | Space |
|---|---|---|
| Brute force | exponential | `O(n)` stack |
| Memoized | `O(n^4)`: `O(n^3)` states, `O(n)` cuts each. The `sorted` and slicing add more, so the real cost is a bit higher. | `O(n^3)` for the memo |

## 11. 45-minute plan

| Minute | What I do |
|---|---|
| 0-5 | Prompt. Walk through `great` / `rgeat`. |
| 5-12 | Recursive brute force on paper. |
| 12-18 | Explain repeated work and the `(i, j, n)` state. |
| 18-32 | Code with `lru_cache`. Add the sorted-letters prune. |
| 32-38 | Dry run. |
| 38-45 | Tests, follow-ups, bottom-up idea. |

## 12. Follow-ups

| Question | Spoken answer |
|---|---|
| Bottom-up version? | A 3D table `dp[n][i][j]` filled by length. Same transitions. Same `O(n^4)`. |
| Why does the sorted check help? | It cuts many branches early for strings that cannot match. It does not change the worst-case bound. |
| Can I cut the memory? | I can use a letter-count check instead of `sorted`, and store only needed triples. The memo is still big. |
| Does `s1 == s2` count as a scramble? | Yes. A scramble may keep every cut in order. |

## 13. Common mistakes

- In the swap case, matching `s1[:i]` with `s2[:i]` again (that is the no-swap case).
- Not checking the letters, so the search is much slower.
- Using string slices as the memo key. It works but is slower than `(i, j, n)`.
- Mixing up which end of `s2` to use in the swap case.

## 14. Say it like this

"A scramble cuts the string in two, may swap the parts, and repeats. So I ask: is this piece of `s1` a scramble of that piece of `s2`? I describe a pair of pieces by the two start indexes and the length. For each cut, there are two cases. No swap: left matches left and right matches right. Swap: the left of `s1` matches the right end of `s2`, and the right of `s1` matches the left of `s2`. The same pieces repeat a lot, so I memoize. I also stop early if the pieces are equal or if their sorted letters differ. There are `O(n^3)` states and `O(n)` cuts each, so `O(n^4)` time and `O(n^3)` space."
