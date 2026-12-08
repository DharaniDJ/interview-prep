# T07. Remove Invalid Parentheses

> Tier 3 breadth question. LeetCode 301, "Remove Invalid Parentheses". Number and title checked against the doocs/leetcode GitHub folder `0301.Remove Invalid Parentheses`.
> Related lessons: [recursion and backtracking](../lessons/13-recursion-and-backtracking.md), [stacks](../lessons/07-stacks-queues-deques-monotonic.md). Back to [index](00-index.md).

## 1. The prompt (my words)

A string has letters and the brackets `(` and `)`. Remove the **fewest** brackets so the string is valid. Return all different valid results, in any order.

Example: `"()())()"` gives `["(())()", "()()()"]`.

## 2. What the interviewer tests

- Counting the minimum removals first.
- Backtracking with pruning.
- Removing duplicate answers.

## 3. Clarifying questions

| Question | Default answer I assume |
|---|---|
| Letters allowed? | Yes. They are never removed. |
| Only the minimum removals? | Yes. |
| If the string is already valid? | Return it alone. |
| Result can be an empty string? | Yes, `[""]`. |

## 4. Assumptions

- The input is short. In the doocs mirror of 301: `1 <= s.length <= 25`, with at most 20 parentheses.
- Order of the result list does not matter. My script sorts it for easy checks.

## 5. Brute force

Try every subset of characters to keep (`2^n`). Keep valid strings. Keep only the longest ones.

```python
def valid(s: str) -> bool:
    bal = 0
    for ch in s:
        if ch == "(":
            bal += 1
        elif ch == ")":
            bal -= 1
            if bal < 0:
                return False
    return bal == 0


def remove_invalid_brute(s: str) -> list[str]:
    n = len(s)
    best_len = -1
    out: set[str] = set()
    # Try every subset of characters to keep (2^n). Keep the valid, longest ones.
    for mask in range(1 << n):
        t = "".join(s[i] for i in range(n) if mask >> i & 1)
        if len(t) < best_len or not valid(t):
            continue
        if len(t) > best_len:
            best_len = len(t)
            out = set()
        out.add(t)
    return sorted(out)


if __name__ == "__main__":
    assert remove_invalid_brute("()())()") == ["(())()", "()()()"]
    assert remove_invalid_brute("(a)())()") == ["(a())()", "(a)()()"]
    assert remove_invalid_brute(")(") == [""]
    assert remove_invalid_brute("") == [""]
    print("brute ok", remove_invalid_brute("()())()"))
```

Test run:

```text
brute ok ['(())()', '()()()']
```

Complexity: time `O(2^n * n)`, space for the answers.

## 6. Thought process

1. Scan once. Count `left` = unmatched `(` and `right` = unmatched `)`. These are the **exact** numbers I must delete. No search is needed to know the count.
2. Now backtrack over the string. At each bracket I can delete it (if I still owe a deletion of that kind) or keep it.
3. Prune: when I keep `)`, the balance must be above 0. If not, this path is dead.
4. At the end I accept only if I owe nothing and balance is 0.
5. Different delete choices can make the same string (for example, deleting either of two equal neighbouring `)`). Use a set to remove duplicates.

Picture: a bank balance. `(` is a deposit, `)` is a withdrawal. The balance must never go below zero and must end at zero.

| Item | Meaning |
|---|---|
| `l_rem` | `(` still to delete |
| `r_rem` | `)` still to delete |
| `bal` | open brackets kept and not yet closed |

## 7. Optimal code

```python
import random


def remove_invalid(s: str) -> list[str]:
    # Pass 1: count the minimum ")" and "(" that must go.
    left = right = 0
    for ch in s:
        if ch == "(":
            left += 1
        elif ch == ")":
            if left:
                left -= 1
            else:
                right += 1
    out: set[str] = set()

    def dfs(i: int, l_rem: int, r_rem: int, bal: int, path: list[str]) -> None:
        if i == len(s):
            if l_rem == 0 and r_rem == 0 and bal == 0:
                out.add("".join(path))
            return
        ch = s[i]
        # Option 1: delete this char if we still owe deletions of that kind.
        if ch == "(" and l_rem:
            dfs(i + 1, l_rem - 1, r_rem, bal, path)
        elif ch == ")" and r_rem:
            dfs(i + 1, l_rem, r_rem - 1, bal, path)
        # Option 2: keep it. Prune if the balance would go negative.
        path.append(ch)
        if ch == "(":
            dfs(i + 1, l_rem, r_rem, bal + 1, path)
        elif ch == ")":
            if bal > 0:
                dfs(i + 1, l_rem, r_rem, bal - 1, path)
        else:
            dfs(i + 1, l_rem, r_rem, bal, path)
        path.pop()

    dfs(0, left, right, 0, [])
    return sorted(out)


def valid(s):
    b = 0
    for c in s:
        b += (c == "(") - (c == ")")
        if b < 0:
            return False
    return b == 0


def brute(s):
    n, best, out = len(s), -1, set()
    for m in range(1 << n):
        t = "".join(s[i] for i in range(n) if m >> i & 1)
        if len(t) >= best and valid(t):
            if len(t) > best:
                best, out = len(t), set()
            out.add(t)
    return sorted(out)


if __name__ == "__main__":
    assert remove_invalid("()())()") == ["(())()", "()()()"]
    assert remove_invalid("(a)())()") == ["(a())()", "(a)()()"]
    assert remove_invalid(")(") == [""]
    assert remove_invalid("") == [""]
    assert remove_invalid("abc") == ["abc"]
    assert remove_invalid("(((") == [""]
    random.seed(6)
    for _ in range(300):
        s = "".join(random.choice("()a") for _ in range(random.randint(0, 10)))
        assert remove_invalid(s) == brute(s), s
    print("best ok", remove_invalid("()())()"), "300 random strings match brute")
```

## 8. Dry run

`s = "()())()"`. The characters: `(` `)` `(` `)` `)` `(` `)`.

Scan: `(` gives left 1. `)` matches it, left 0. `(` left 1. `)` matches, left 0. Next `)` has nothing to match, so `right = 1`. Next `(` left 1 and `)` matches it. Final: `left = 0`, `right = 1`.

I must delete exactly one `)`. The choices:

| Delete index | Result | Valid? |
|---|---|---|
| 1 | `(())()` | yes |
| 3 | `()()()` | yes |
| 4 | `()()()` | yes (same as above, the set removes the copy) |
| 6 | `()())(` | no, the balance drops below 0 |

Answer: `["(())()", "()()()"]`.

## 9. Tests

The script checks the examples, a string with letters, `")("`, the empty string, a string with no brackets, `"((("`, and 300 random strings (letters `(`, `)`, `a`, up to length 10) against the `2^n` brute force.

Test run:

```text
best ok ['(())()', '()()()'] 300 random strings match brute
```

## 10. Complexity

| | Time | Space |
|---|---|---|
| Brute force | `O(2^n * n)` | answers |
| Counted backtracking | worst case still `O(2^n * n)`, but far fewer paths in practice | `O(n)` recursion + answers |

I do not claim a better worst-case bound. The pruning helps in practice.

## 11. 45-minute plan

| Minute | What I do |
|---|---|
| 0-4 | Prompt and clarifying questions. |
| 4-9 | Brute force and why it is `2^n`. |
| 9-17 | Count `left` and `right`. Explain the balance rule. |
| 17-32 | Code the DFS with a set. |
| 32-38 | Dry run `()())()`. |
| 38-45 | Tests, duplicate-skip follow-up. |

## 12. Follow-ups

| Question | Spoken answer |
|---|---|
| How to avoid the set? | Skip repeats: when deleting a bracket, skip the next equal brackets in a run so you do not delete the same-looking one twice. |
| Can I just return one answer? | Yes. Count, then delete the first possible brackets with a stack. `O(n)`. |
| Why exact counts of removals? | A greedy scan finds the smallest number of removals. Any path that removes more is not minimal. |
| BFS version? | Remove one bracket at a time, level by level, stop at the first level with a valid string. It is easy to write but visits more strings. |

## 13. Common mistakes

- Removing letters.
- Accepting a path with balance > 0 at the end.
- Letting `bal` go negative while still going on.
- Returning duplicates.
- Counting `right` with a wrong rule (do not count a `)` that can match an earlier `(`).

## 14. Say it like this

"First I scan once to count how many `)` have no partner, and how many `(` are left over. These are exactly the numbers I must delete. Then I do a DFS over the characters. At a bracket I can delete it if I still owe that kind of deletion, or keep it. If I keep a `)` and the open balance is zero, that path is dead, so I stop. At the end I accept the string if I owe nothing and the balance is zero. I use a set to remove duplicate strings. Worst case is still exponential, but the pruning makes it fast on normal inputs. I tested it against a `2^n` brute force on 300 random strings."
