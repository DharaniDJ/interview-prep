# T08. Smallest String With Swaps

> Tier 3 breadth question. LeetCode 1202, "Smallest String With Swaps". Number and title checked against the doocs/leetcode GitHub folder `1202.Smallest String With Swaps`.
> Related lesson: [topological sort and union-find](../lessons/18-topological-sort-and-union-find.md). Back to [index](00-index.md).

## 1. The prompt (my words)

You have a string `s` and a list of index pairs. For a pair `[a, b]` you may swap the letters at `a` and `b`, as many times as you want, in any order. Return the lexicographically smallest string you can make.

Example: `s = "dcab"`, `pairs = [[0,3],[1,2],[0,2]]` gives `"abcd"`.

## 2. What the interviewer tests

- The key idea: connected indexes can be arranged in **any** order.
- Union-find (or DFS) to group indexes.
- Sorting letters inside a group.

## 3. Clarifying questions

| Question | Default answer I assume |
|---|---|
| Can I use a pair many times? | Yes. |
| Can a pair have `a == b`? | Yes. It does nothing. |
| Lowercase letters only? | Yes, but the code works for any characters. |
| No pairs? | Return `s` unchanged. |

## 4. Assumptions

- Indexes in `pairs` are valid (`0 <= a, b < len(s)`).

## 5. Brute force

Do a search over all strings you can reach with swaps. Keep the smallest.

```python
def smallest_string_brute(s: str, pairs: list[list[int]]) -> str:
    # BFS over every string reachable by swaps. Keep the smallest one.
    seen = {s}
    stack = [s]
    while stack:
        cur = stack.pop()
        for a, b in pairs:
            chars = list(cur)
            chars[a], chars[b] = chars[b], chars[a]
            nxt = "".join(chars)
            if nxt not in seen:
                seen.add(nxt)
                stack.append(nxt)
    return min(seen)


if __name__ == "__main__":
    assert smallest_string_brute("dcab", [[0, 3], [1, 2]]) == "bacd"
    assert smallest_string_brute("dcab", [[0, 3], [1, 2], [0, 2]]) == "abcd"
    assert smallest_string_brute("cba", []) == "cba"
    print("brute ok", smallest_string_brute("dcab", [[0, 3], [1, 2], [0, 2]]))
```

Test run:

```text
brute ok abcd
```

Complexity: up to `n!` strings, so exponential. It is my checker for `n <= 6`.

I tried a smaller idea first: "swap a pair if the left letter is bigger, repeat". It fails. For `"dcab"` with pairs `[0,3],[1,2],[0,2]`, positions 1 and 3 are not a direct pair, but the letters can still travel through position 0 or 2. Swapping only "if it helps now" gets stuck. (My first test run of that idea failed on this example.)

## 6. Thought process

1. If index 0 is linked to 3, and 3 is linked to 5, then I can send any letter from one of {0, 3, 5} to any other. I can make any order in that group by swapping along the links.
2. So the pairs only matter for **which indexes are in the same group**.
3. Inside a group, the best string puts the smallest letter at the smallest index, the next smallest at the next index, and so on.
4. So: union-find to build groups. Collect each group's indexes (already in increasing order). Sort the group's letters. Write them back.

Picture: friends who can pass notes along a chain. Any note can reach any friend in the same chain. Different chains do not mix.

| Step | Cost |
|---|---|
| Union pairs | almost `O(P)` (`P` = number of pairs) |
| Group indexes | `O(n)` |
| Sort letters per group | `O(n log n)` in total |

## 7. Optimal code

```python
import random
from collections import defaultdict


def smallest_string(s: str, pairs: list[list[int]]) -> str:
    n = len(s)
    parent = list(range(n))

    # Find the group leader. Path halving keeps trees flat.
    def find(x: int) -> int:
        while parent[x] != x:
            parent[x] = parent[parent[x]]
            x = parent[x]
        return x

    # Join the two groups of every allowed swap.
    for a, b in pairs:
        ra, rb = find(a), find(b)
        if ra != rb:
            parent[ra] = rb
    # Collect the positions of each group, in increasing order.
    groups: dict[int, list[int]] = defaultdict(list)
    for i in range(n):
        groups[find(i)].append(i)
    out = [""] * n
    for idxs in groups.values():
        # Inside a group any order is reachable: smallest letters go to smallest positions.
        letters = sorted(s[i] for i in idxs)
        for i, ch in zip(idxs, letters):
            out[i] = ch
    return "".join(out)


def brute(s: str, pairs: list[list[int]]) -> str:
    # BFS over every string reachable by swaps. Keep the smallest one.
    seen = {s}
    stack = [s]
    while stack:
        cur = stack.pop()
        for a, b in pairs:
            chars = list(cur)
            chars[a], chars[b] = chars[b], chars[a]
            nxt = "".join(chars)
            if nxt not in seen:
                seen.add(nxt)
                stack.append(nxt)
    return min(seen)


if __name__ == "__main__":
    assert smallest_string("dcab", [[0, 3], [1, 2]]) == "bacd"
    assert smallest_string("dcab", [[0, 3], [1, 2], [0, 2]]) == "abcd"
    assert smallest_string("cba", []) == "cba"
    assert smallest_string("", []) == ""
    assert smallest_string("a", []) == "a"
    random.seed(8)
    for _ in range(300):
        n = random.randint(1, 6)
        s = "".join(random.choice("abcd") for _ in range(n))
        ps = [[random.randrange(n), random.randrange(n)] for _ in range(random.randint(0, 6))]
        assert smallest_string(s, ps) == brute(s, ps), (s, ps)
    print("best ok", smallest_string("dcab", [[0, 3], [1, 2], [0, 2]]), "300 random cases match brute")
```

## 8. Dry run

`s = "dcab"`, `pairs = [[0,3],[1,2]]` (no third pair).

| Group | Indexes | Letters | Sorted letters | Written back |
|---|---|---|---|---|
| A | 0, 3 | d, b | b, d | idx 0 = b, idx 3 = d |
| B | 1, 2 | c, a | a, c | idx 1 = a, idx 2 = c |

Result `"bacd"`. With the third pair `[0,2]` all four indexes join one group. Letters sorted: `a b c d`. Result `"abcd"`.

## 9. Tests

The script checks both examples, no pairs, empty string, one letter, and 300 random cases against the search brute force (`n <= 6`).

Test run:

```text
best ok abcd 300 random cases match brute
```

## 10. Complexity

| | Time | Space |
|---|---|---|
| Brute force | exponential | exponential |
| Union-find + sort | `O((n + P) * α(n) + n log n)` | `O(n)` |

`α` is the inverse Ackermann function. It is below 5 for any input you will see.

## 11. 45-minute plan

| Minute | What I do |
|---|---|
| 0-4 | Prompt. Draw the `dcab` example. |
| 4-9 | Brute force search. Say it is too slow. |
| 9-16 | Explain "connected means any order". |
| 16-30 | Code union-find, groups, sort. |
| 30-36 | Dry run. |
| 36-45 | Tests and follow-ups. |

## 12. Follow-ups

| Question | Spoken answer |
|---|---|
| DFS instead of union-find? | Also fine: build a graph, find components, same sorting step. |
| Why do swaps along links reach any order? | Take a spanning tree of the group. To move a letter from node `u` to node `v`, swap it step by step along the tree path. Each step only shifts the other letters on that path back by one place, and a fix-up swap along the same path puts them back. Repeat for each position. So every order is reachable. |
| Can I avoid sorting per group? | With lowercase letters only, a counting sort per group works in `O(n + 26 * groups)`. |
| Largest string instead? | Sort the letters in decreasing order. |

## 13. Common mistakes

- Sorting the whole string and ignoring groups.
- Sorting the indexes wrongly. They must stay in increasing order in each group.
- Writing the sorted letters to the wrong positions.
- Not using path compression in `find`.

## 14. Say it like this

"The pairs make a graph. If indexes are connected, I can put their letters in any order, because I can swap along the links. So I build groups with union-find. For each group I take its indexes in increasing order, sort its letters, and write the smallest letter to the smallest index, and so on. Different groups do not affect each other. Time is `O(n log n)` for the sorting, plus the union-find cost for the pairs. Space is `O(n)`. I tested it against a brute force search on small random cases."
