# B08. Minimum moves to make a palindrome

> Secondary question in the pack (marked "secondary"), so this file is shorter than the main ones. Pack ID: B8, LC 2193 (number as written in the pack; I did not open LeetCode).
> Source: SDE2 research pack, section 5 (DSA bank). Related lessons: [two pointers](../lessons/03-arrays-strings-two-pointers-sliding-window.md). Back to [index](00-index.md).

## 1. The prompt (my words)

You get a string of lowercase letters. You know some rearrangement of it is a palindrome. One move swaps two **neighbouring** letters. Return the fewest moves to make the string a palindrome.

Example: `aabb` becomes `abba` in 2 moves.

## 2. What the interviewer tests

- Can you see that a greedy choice is safe (match the outside letters first)?
- Can you handle the odd letter in the middle?
- Can you say why the answer is O(n^2) and be fine with that for small n?

## 3. Clarifying questions

| Question | Default answer I assume |
|---|---|
| Is a palindrome always possible? | The public statement says yes (pack row says LC 2193; I did not open it). I still return -1 if it is not possible. A palindrome needs at most one letter with an odd count. |
| What is the max length? | About 2000 (so O(n^2) is fine). [GUESS] |
| Only lowercase letters? | Yes. |
| Do I return the moves or the final string? | Only the count. |
| Can a move swap far-apart letters? | No. Only neighbours. |

## 4. Assumptions

- Input may be impossible. I check the odd counts first and return -1.
- I may change a copy of the string.

## 5. Brute force

Idea: breadth-first search. Each state is a string. Each move swaps two neighbours. The first palindrome we reach is the answer.

```python
from collections import deque


def min_moves_brute(s: str) -> int:
    # A string is a palindrome if it equals its reverse.
    def is_pal(t):
        return t == t[::-1]

    # BFS: each step swaps one pair of neighbours. First palindrome we reach is the answer.
    seen = {s}
    q = deque([(s, 0)])
    while q:
        cur, d = q.popleft()
        if is_pal(cur):
            return d
        for i in range(len(cur) - 1):
            # Swap neighbours i and i+1.
            nxt = cur[:i] + cur[i + 1] + cur[i] + cur[i + 2:]
            if nxt not in seen:
                seen.add(nxt)
                q.append((nxt, d + 1))
    return -1


if __name__ == "__main__":
    assert min_moves_brute("aabb") == 2
    assert min_moves_brute("letelt") == 2
    assert min_moves_brute("a") == 0
    assert min_moves_brute("abb") == 1
    print("brute ok", min_moves_brute("aabb"), min_moves_brute("letelt"))
```

Test run:

```text
brute ok 2 2
```

Complexity: up to n! states. Only fine for n of about 8.

## 6. Thought process

1. In a palindrome, the first letter must equal the last letter.
2. Take the left letter `a[lo]`. Look from the right end for the nearest equal letter at `k`.
3. Move that letter to the right end with `hi - k` neighbour swaps. Then shrink both ends.
4. Why the nearest one? Using a farther one costs more swaps and leaves the same letters behind.
5. Special case: if the nearest equal letter is `a[lo]` itself, this letter is the odd one. It belongs in the middle. Swap it one step right and try again. That one swap is counted.

Real-life picture: people in a queue must form mirror pairs. Take the first person, find their twin from the back, and walk the twin to the end. Then handle the next pair.

```text
a b a b      lo=0 hi=3, a[lo]='a', nearest 'a' from right is k=2
a b b a      move it right: 1 swap, moves=1
  b b        lo=1 hi=2, match at k=2 = hi, 0 swaps  -> total 1
```

## 7. Optimal code

```python
import itertools
import random
from collections import Counter


def min_moves(s: str) -> int:
    # More than one letter with an odd count means no palindrome exists.
    if sum(v % 2 for v in Counter(s).values()) > 1:
        return -1
    # Work on a list so we can swap characters.
    a = list(s)
    moves = 0
    lo, hi = 0, len(a) - 1
    while lo < hi:
        # Look from the right end for a char equal to a[lo].
        k = hi
        while a[k] != a[lo]:
            k -= 1
        if k == lo:
            # a[lo] is the single odd char. Move it one step toward the middle.
            a[lo], a[lo + 1] = a[lo + 1], a[lo]
            moves += 1
            # Do not shrink the window. Try again with the new a[lo].
            continue
        # Bubble the match from k to hi with adjacent swaps.
        for x in range(k, hi):
            a[x], a[x + 1] = a[x + 1], a[x]
        moves += hi - k
        lo += 1
        hi -= 1
    return moves


if __name__ == "__main__":
    assert min_moves("aabb") == 2
    assert min_moves("letelt") == 2
    assert min_moves("a") == 0
    assert min_moves("abb") == 1
    assert min_moves("aa") == 0
    assert min_moves("abab") == 1
    assert min_moves("abc") == -1
    assert min_moves("") == 0
    # Cross-check against the brute force on all arrangements of small multisets.
    # Tiny reference: BFS over adjacent swaps (the brute force idea).
    def min_moves_brute(s):
        seen, level = {s}, [s]
        d = 0
        while level:
            nxt_level = []
            for cur in level:
                if cur == cur[::-1]:
                    return d
                for i in range(len(cur) - 1):
                    n = cur[:i] + cur[i + 1] + cur[i] + cur[i + 2:]
                    if n not in seen:
                        seen.add(n)
                        nxt_level.append(n)
            level = nxt_level
            d += 1
        return -1

    for base in ["aabb", "aabbc", "aabbcc", "aaabb"]:
        for p in set(itertools.permutations(base)):
            t = "".join(p)
            assert min_moves(t) == min_moves_brute(t), t
    print("opt ok", min_moves("aabb"), min_moves("letelt"), min_moves("abb"))
```

## 8. Dry run on `letelt`

| lo | hi | string before | a[lo] | nearest twin k | swaps | moves after |
|---|---|---|---|---|---|---|
| 0 | 5 | letelt | l | 4 | 1 | 1 (string `letetl`) |
| 1 | 4 | letetl | e | 3 | 1 | 2 (string `lettel`) |
| 2 | 3 | lettel | t | 3 | 0 | 2 |

Final string `lettel` is a palindrome. Answer 2. The script checks the same result.

## 9. Tests and real output

Test run:

```text
opt ok 2 2 1
```

## 9B. Faster version: O(n log n) with a Fenwick tree

Idea: the greedy already says which slot each letter ends in. Pair the leftmost unused copy with the rightmost unused copy. The left one goes to slot `t`, the right one to slot `n-1-t`, and the odd letter goes to the middle. Then the fewest neighbour swaps to reach that order is the number of **inversions** (pairs in the wrong order) in the list of target slots. A Fenwick tree (binary indexed tree) counts inversions in O(log n) per item.

Picture: people in a line holding ticket numbers. Each swap of two neighbours fixes at most one wrongly ordered pair. So the count of wrongly ordered pairs is the number of swaps.

The script compares it with the O(n^2) greedy on 300 random valid strings.

```python
import random
from collections import Counter, deque


def min_moves_fenwick(s: str) -> int:
    n = len(s)
    # More than one letter with an odd count means no palindrome exists.
    if sum(v % 2 for v in Counter(s).values()) > 1:
        return -1
    # pos[c] holds the positions of letter c, left to right.
    pos = {}
    for i, c in enumerate(s):
        pos.setdefault(c, deque()).append(i)
    # target[i] = where the letter now at i must end up.
    target = [-1] * n
    t = 0
    for i in range(n):
        if target[i] != -1:
            continue
        q = pos[s[i]]
        # i is the leftmost unused copy of this letter.
        q.popleft()
        if not q:
            # No twin left: this is the odd letter, it goes to the middle.
            target[i] = n // 2
            continue
        # Its twin is the rightmost unused copy.
        j = q.pop()
        target[i] = t
        target[j] = n - 1 - t
        t += 1
    # Fenwick tree over target slots. Count how many earlier items have a larger target.
    bit = [0] * (n + 1)
    inversions = 0
    for seen, v in enumerate(target):
        # prefix = how many earlier items have target <= v.
        k, prefix = v + 1, 0
        while k > 0:
            prefix += bit[k]
            k -= k & -k
        inversions += seen - prefix
        k = v + 1
        while k <= n:
            bit[k] += 1
            k += k & -k
    return inversions


def min_moves(s: str) -> int:
    # Reference: the O(n^2) greedy from the main solution.
    if sum(v % 2 for v in Counter(s).values()) > 1:
        return -1
    a = list(s)
    moves = 0
    lo, hi = 0, len(a) - 1
    while lo < hi:
        k = hi
        while a[k] != a[lo]:
            k -= 1
        if k == lo:
            a[lo], a[lo + 1] = a[lo + 1], a[lo]
            moves += 1
            continue
        for x in range(k, hi):
            a[x], a[x + 1] = a[x + 1], a[x]
        moves += hi - k
        lo += 1
        hi -= 1
    return moves


if __name__ == "__main__":
    assert min_moves_fenwick("aabb") == 2
    assert min_moves_fenwick("letelt") == 2
    assert min_moves_fenwick("abb") == 1
    assert min_moves_fenwick("a") == 0
    assert min_moves_fenwick("") == 0
    assert min_moves_fenwick("abc") == -1
    random.seed(11)
    for _ in range(300):
        n = random.randint(1, 12)
        half = [random.choice("abcd") for _ in range(n // 2)]
        letters = half + half + (["e"] if n % 2 else [])
        random.shuffle(letters)
        s = "".join(letters)
        assert min_moves_fenwick(s) == min_moves(s), s
    print("fenwick ok", min_moves_fenwick("aabb"), min_moves_fenwick("letelt"))
```

Test run:

```text
fenwick ok 2 2
```

Complexity: time O(n log n), space O(n).

Edge cases covered: impossible input (`abc` gives -1), empty string, single letter, already a palindrome (`aa`), odd letter in the middle (`abb`), all arrangements of `aabb`, `aabbc`, `aabbcc`, `aaabb` against brute force.

## 10. Complexity

| | Time | Space |
|---|---|---|
| Brute force | O(n!) worst | O(n!) |
| Greedy two pointers | O(n^2) | O(n) |
| Fenwick tree (inversions) | O(n log n) | O(n) |

Each pair costs one scan plus one bubble, both up to n. There are n/2 pairs.

## 11. 45-minute plan

| Minutes | Do |
|---|---|
| 0-3 | Repeat the prompt. Ask the clarifying questions. |
| 3-8 | Show `aabb` by hand. Say the BFS brute force and why it is too slow. |
| 8-15 | Explain the greedy: match outside pair, nearest twin. Explain the odd letter. |
| 15-30 | Write the code. Say what each variable means. |
| 30-38 | Dry run `letelt` and `abb`. |
| 38-45 | Complexity. Follow-ups. |

## 12. Follow-ups (spoken)

- **Can you do better than O(n^2)?** Yes. Section 9B. Decide the target slot of each letter, then count inversions with a Fenwick tree. O(n log n).
- **How do I detect impossible input?** Count letters with an odd count. More than one means -1. The code does this first.
- **Why is nearest-twin optimal?** An exchange argument. Any other twin would cross at least as many letters.

## 13. Common mistakes

- Not checking impossible input (`abc`). The loop would never end without the odd-count check.
- Forgetting the odd letter. The loop then runs forever or crashes at `k == lo`.
- Moving `lo` forward after the odd-letter swap. Do not. Try the same `lo` again.
- Swapping far letters directly. A move is only a neighbour swap.

## 14. Say it like this

"The rule is simple. The first and last letters must be the same. So I take the left letter and look from the right for its nearest twin. I walk the twin to the end with neighbour swaps and add that many moves. Then I shrink both sides. If the twin is the left letter itself, it is the odd letter. I push it one step toward the middle and try again. This is O(n squared) time and O(n) space. If n were large, I would find each letter's target slot and count inversions with a Fenwick tree, which is O of n log n."
