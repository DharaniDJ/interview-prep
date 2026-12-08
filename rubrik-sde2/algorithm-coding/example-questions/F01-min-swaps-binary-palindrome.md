# F01. Minimum swaps to make a binary string a palindrome

> Source: SDE2 research pack, section 7 (Online assessment), item F1: "Minimum swaps to make a binary string a palindrome (swap any two characters; -1 if impossible)." The pack gives no LeetCode number, so I print none. The exact statement is not in the pack; the details below are my reading [GUESS].
> Related lessons: [two pointers](../lessons/03-arrays-strings-two-pointers-sliding-window.md), [how to solve in the interview](../lessons/01-how-to-solve-in-the-interview.md). Back to [index](00-index.md).

## 1. The prompt (my words)

You get a string of only `0` and `1`. One move picks **any two positions** (not only neighbours) and swaps the letters. Return the fewest moves that make the string a palindrome. If no sequence of swaps can do it, return `-1`.

Example: `0011` is not a palindrome. Swap position 0 and position 2 (`0` and `1`) and you get `1001`. That is a palindrome. Answer: 1.

If the interviewer says only **adjacent** swaps are allowed, the formula below is wrong and the problem changes. Ask first.

**Timed-OA habit from the pack (section 7): write these three lines before you code.**

1. Input: a string `s` of `0`/`1`, length n (limit not given in the pack [GUESS: about 10^5]).
2. Rule: one move swaps any two characters. Goal: `s` reads the same forward and backward.
3. Output: the minimum number of swaps, or -1 if it can never be a palindrome.

## 2. What the interviewer tests

- Can you see that a swap does not change how many 0s and 1s you have? So feasibility is a counting question.
- Can you turn the problem into counting mismatched pairs, with no search?
- Can you prove the lower bound (one swap fixes at most two bad pairs) and show a swap that reaches it?
- Do you handle odd length (the middle letter) and the -1 case?

## 3. Clarifying questions

| Question | Default answer I assume |
|---|---|
| Is a move a swap of neighbours or of any two? | Any two positions (the pack says "any two characters"). |
| Only `0` and `1`? | Yes (the pack says binary string). |
| Empty string? | Return 0. [GUESS] |
| Max length? | Not in the pack. I assume 10^5, so I want O(n). [GUESS] |
| Return the swaps or the count? | Only the count. |

## 4. Assumptions

- Swaps keep the number of 0s and 1s. Only the order changes.
- I may read `s` but I do not need to change it.

## 5. Brute force

Idea: breadth-first search. A state is a string. One move swaps two different letters. The first palindrome we reach is the answer. If the queue runs out, return -1. This is only fine for tiny strings.

```python
from collections import deque


def min_swaps_brute(s: str) -> int:
    # A string is a palindrome if it equals its reverse.
    def is_pal(t):
        return t == t[::-1]

    # BFS over strings. One move swaps ANY two positions.
    seen = {s}
    q = deque([(s, 0)])
    while q:
        cur, d = q.popleft()
        # The first palindrome we reach has the fewest swaps.
        if is_pal(cur):
            return d
        n = len(cur)
        for i in range(n):
            for j in range(i + 1, n):
                # Swapping equal letters changes nothing, so skip it.
                if cur[i] == cur[j]:
                    continue
                lst = list(cur)
                lst[i], lst[j] = lst[j], lst[i]
                nxt = "".join(lst)
                if nxt not in seen:
                    seen.add(nxt)
                    q.append((nxt, d + 1))
    # Queue ran out: no palindrome can be reached.
    return -1


if __name__ == "__main__":
    assert min_swaps_brute("0") == 0
    assert min_swaps_brute("0110") == 0
    assert min_swaps_brute("0011") == 1
    assert min_swaps_brute("01") == -1
    assert min_swaps_brute("0001") == -1
    assert min_swaps_brute("0101") == 1
    print("brute force: all asserts passed")
```

Test run of the brute force:

```text
brute force: all asserts passed
```

Time: up to 2^n states times n^2 moves each, so it explodes after about n = 12. Space: all seen strings.

## 6. Thought process to the better approach

1. Look at the pairs `(s[i], s[n-1-i])`. A palindrome needs every pair to match. Call a pair **bad** if its two letters differ. Let `bad` be the count of bad pairs.
2. A bad pair always has one `0` and one `1`.
3. Take two bad pairs, A and B. Swap the `0` from A with the `1` from B. Now A is `11` and B is `00`. Both are fixed with one swap. This always works, because each bad pair has both letters.
4. One swap touches two positions, so it can fix at most two bad pairs. So the answer is at least `ceil(bad / 2)`. Step 3 shows we can reach it.
5. Feasibility. Swaps do not change the counts. Zeros = 2 * (pairs `00`) + bad (+ the middle if n is odd). For even n, the zero count must be even, so `bad` must be even. If `bad` is odd and n is even, return -1.
6. Odd n, `bad` odd: one bad pair is left. The middle letter is `0` or `1`, so it differs from one letter in the pair. Swap the middle with that letter. The pair now matches. One swap. So `ceil(bad / 2)` still holds.
7. Result: `-1` if n is even and bad is odd, else `(bad + 1) // 2`. One pass, O(n).

## 7. Optimal solution (Python 3.12)

The code has the formula, a short BFS checker, and a test that compares them on every binary string up to length 10.

```python
import itertools


def min_swaps(s: str) -> int:
    n = len(s)
    # Count pairs (i, n-1-i) whose two letters differ.
    bad = 0
    for i in range(n // 2):
        # A mismatched pair holds one '0' and one '1'.
        if s[i] != s[n - 1 - i]:
            bad += 1
    # Even length with an odd number of bad pairs: the zero count is odd, so no palindrome exists.
    if n % 2 == 0 and bad % 2 == 1:
        return -1
    # One swap fixes two bad pairs; a lone bad pair (odd length) is fixed with the middle letter.
    return (bad + 1) // 2


def _slow(s: str) -> int:
    # Tiny BFS used only to check the formula on small inputs.
    seen, frontier, d = {s}, [s], 0
    while frontier:
        nxt = []
        for t in frontier:
            if t == t[::-1]:
                return d
            for i, j in itertools.combinations(range(len(t)), 2):
                if t[i] != t[j]:
                    u = list(t)
                    u[i], u[j] = u[j], u[i]
                    u = "".join(u)
                    if u not in seen:
                        seen.add(u)
                        nxt.append(u)
        frontier, d = nxt, d + 1
    return -1


if __name__ == "__main__":
    # Edge cases.
    assert min_swaps("") == 0
    assert min_swaps("0") == 0
    assert min_swaps("01") == -1
    assert min_swaps("00") == 0
    assert min_swaps("0011") == 1
    assert min_swaps("0001") == -1
    assert min_swaps("001") == 1
    assert min_swaps("010") == 0
    assert min_swaps("000111") == -1
    assert min_swaps("01010101") == 2
    # Check against the slow search on every binary string up to length 10.
    for n in range(0, 11):
        for bits in itertools.product("01", repeat=n):
            t = "".join(bits)
            assert min_swaps(t) == _slow(t), t
    print("edge cases ok")
    print("matches BFS on all binary strings of length 0..10")
    for t in ["0011", "01", "001", "01010101", "000111"]:
        print(f"min_swaps({t!r}) = {min_swaps(t)}")
```

## 8. Dry run on a small input

`s = 0011`, n = 4.

```text
pair (s[0], s[3]) = (0, 1)  -> bad
pair (s[1], s[2]) = (0, 1)  -> bad
bad = 2, n even, bad even -> feasible
answer = (2 + 1) // 2 = 1
```

Real swap: positions 0 and 2 -> `1001`. Palindrome. One swap, matches.

`s = 0001`: pairs (0,1) bad and (0,0) ok. bad = 1, n even, bad odd -> -1. Check: three 0s and one 1 can never mirror.

## 9. Tests with edge cases

- Empty string and a single character: 0.
- `01`: -1 (even length, one 0 and one 1).
- `0001`: -1.
- `001`: 1 (odd length, fixed with the middle).
- `000111`: -1 (three 0s, even length).
- `01010101`: 2 (four bad pairs).
- All 2^0 + ... + 2^10 binary strings: formula equals BFS.

Test run (real output of the code above):

```text
edge cases ok
matches BFS on all binary strings of length 0..10
min_swaps('0011') = 1
min_swaps('01') = -1
min_swaps('001') = 1
min_swaps('01010101') = 2
min_swaps('000111') = -1
```

## 10. Complexity

|  | Brute force | Optimal |
|---|---|---|
| Time | O(2^n * n^2) | O(n) |
| Space | O(2^n * n) | O(1) |



## 11. The 45-minute round, minute by minute

| Minutes | What I do |
|---|---|
| 0-5 | Read. Write the three summary lines. Ask the clarifying questions. |
| 5-10 | Say the BFS brute force and its cost in one minute. Do not code it fully. |
| 10-20 | Explain bad pairs, the swap trick, the lower bound and the -1 rule. Check with the interviewer. |
| 20-28 | Write the O(n) code. |
| 28-36 | Dry run `0011`, `0001`, `001`. Run the edge cases. |
| 36-45 | Follow-ups: adjacent swaps only, non-binary alphabet, return the swaps. |

## 12. Follow-ups with spoken answers

**What if only neighbouring letters can swap?**

That is a different problem and the formula above does not apply. I would use the two-pointer method from [B08](B08-min-moves-make-palindrome.md): fix the outer pair, move a matching letter next to the end with adjacent swaps, repeat. I think the simple version is O(n^2) [GUESS: I did not run a check for the binary case].

**What if the string has more than two letters?**

The pair idea breaks, because a bad pair no longer has the letters I need to fix another pair in one swap. I would count the letters first for feasibility, then think about cycles of mismatches. I would say this is harder and ask to simplify. [GUESS]

**Can you print the swaps?**

Yes. Collect the bad pairs in a list. Take two at a time. For each two, swap the `0` of the first with the `1` of the second. If one is left over (odd n), swap with the middle. That is O(n) too.

**Why is one swap the most you can do per two bad pairs?**

One swap changes two positions. A pair has two positions. So a swap can fix two pairs only if each of the two positions sits in a different bad pair. It cannot fix more.

## 13. Common mistakes

- Searching with BFS or DFS when a count is enough.
- Forgetting that the odd-length middle makes a lone bad pair fixable.
- Returning `bad` (one swap per bad pair). Two bad pairs share one swap.
- Not checking -1 for even length.
- Looping the pairs with `range(n)` instead of `range(n // 2)`, which counts every pair twice.

## 14. Say it like this

> First I restate it: a binary string, swap any two letters, minimum swaps to a palindrome, or minus one.
> Brute force is BFS over strings. It works only for tiny inputs.
> Then I look at mirror pairs. A pair is bad when its letters differ. A bad pair has one zero and one one.
> If I take two bad pairs and swap the zero from one with the one from the other, both pairs become good. So one swap fixes two bad pairs.
> One swap changes only two positions, so it cannot fix more than two pairs. So the answer is bad divided by two, rounded up.
> The only impossible case is even length with an odd number of bad pairs. Then the zero count is odd, and no swap can change that.
> With odd length, a lone bad pair swaps with the middle letter.
> It is one pass, O(n) time, O(1) space. I checked it against BFS on all strings up to length ten.
