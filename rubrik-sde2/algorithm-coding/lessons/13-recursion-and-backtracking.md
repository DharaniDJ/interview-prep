# 13. Recursion and backtracking

The Rubrik doc lists "Dynamic Programming & Recursion" as one Algo Coding topic. Recursion is the base for trees (lesson [14](14-trees-and-bst.md)), graphs (lesson [17](17-graphs-bfs-dfs.md)) and DP (lesson [20](20-dynamic-programming.md)). The pack names Remove Invalid Parentheses and Scramble String (both Tier 3) which are recursion or backtracking problems.

Previous: [12](12-math-and-randomness.md). Next: [14](14-trees-and-bst.md). [Index](00-index.md).

## 1. The idea in plain words

A recursive function solves a problem by calling itself on a smaller problem. It needs:

1. **Base case.** The smallest problem. Answer directly. No more calls.
2. **Recursive step.** Make the problem smaller and call yourself.
3. **Progress.** Each call must get closer to the base case.

**Backtracking** is recursion that builds an answer one choice at a time. You choose, go deeper, then **undo** the choice and try the next one. It walks a "decision tree". **Pruning** means you stop a branch early when it cannot lead to an answer.

The three classic shapes:

| Shape | Count | Choice at each step |
|---|---|---|
| Subsets | 2^n | take or skip item i |
| Permutations | n! | pick any unused item for the next slot |
| Combinations C(n, k) | n! / (k!(n-k)!) | pick the next item bigger than the last |

## 2. Real-life analogy

A maze with a ball of string. At every fork you pick a path and unroll string. At a dead end you roll the string back to the last fork and try another path. The string is the call stack. Rolling back is "undo".

Russian dolls: to open the whole set, open the biggest doll and "open the rest". The smallest doll is the base case.

## 3. Diagram

Decision tree for subsets of [1, 2]:

```text
                  []
          skip 1 /    \ take 1
              []        [1]
        skip 2/ \take 2  skip 2/ \take 2
            []   [2]       [1]  [1,2]
```

```mermaid
flowchart TD
    A["go(0) cur=[]"] --> B["go(1) cur=[]"]
    A --> C["go(1) cur=[1]"]
    B --> D["[]"]
    B --> E["[2]"]
    C --> F["[1]"]
    C --> G["[1,2]"]
```

The call stack holds one frame per level. Max depth = number of choices, not number of answers.

## 4. Signals in a problem

- "Return all subsets / permutations / combinations / arrangements / paths".
- "Is there a way to ...?" with a small input (n up to about 20).
- "Place N queens", "solve Sudoku", "word search in a grid".
- A tree or a nested structure (recursion is natural).
- Problem splits into smaller copies of itself (factorial, Fibonacci, power).
- If the same sub-problem repeats many times, add a cache: that is DP (lesson [20](20-dynamic-programming.md)).

## 5. Template code

Contents: subsets, permutations, combinations with pruning, permutations with duplicates, combination sum with pruning, N-Queens, subsets with an explicit stack (no recursion), and a demo of Python's recursion limit.

```python
import itertools
import sys


# Subsets: at each item choose "skip" or "take". 2^n results.
def subsets(a):
    out = []
    cur = []

    def go(i):
        # base case: all items decided
        if i == len(a):
            out.append(cur[:])
            return
        go(i + 1)
        cur.append(a[i])
        go(i + 1)
        cur.pop()

    go(0)
    return out


# Permutations: pick any unused item for the next slot. n! results.
def permutations(a):
    out = []
    used = [False] * len(a)
    cur = []

    def go():
        if len(cur) == len(a):
            out.append(cur[:])
            return
        for i in range(len(a)):
            if not used[i]:
                used[i] = True
                cur.append(a[i])
                go()
                cur.pop()
                used[i] = False

    go()
    return out


# Combinations C(n, k): only move forward, so order never repeats.
def combinations(n, k):
    out = []
    cur = []

    def go(start):
        if len(cur) == k:
            out.append(cur[:])
            return
        # pruning: stop when too few numbers remain to fill k slots
        for x in range(start, n - (k - len(cur)) + 2):
            cur.append(x)
            go(x + 1)
            cur.pop()

    go(1)
    return out


# Permutations of items with duplicates, no duplicate answers.
def permutations_unique(a):
    a = sorted(a)
    out = []
    used = [False] * len(a)
    cur = []

    def go():
        if len(cur) == len(a):
            out.append(cur[:])
            return
        for i in range(len(a)):
            if used[i]:
                continue
            # skip a copy if its twin to the left is unused (same level, same value)
            if i > 0 and a[i] == a[i - 1] and not used[i - 1]:
                continue
            used[i] = True
            cur.append(a[i])
            go()
            cur.pop()
            used[i] = False

    go()
    return out


# Combination sum: reuse numbers allowed. Sorting lets us prune early.
def combination_sum(nums, target):
    nums = sorted(nums)
    out = []
    cur = []

    def go(i, left):
        if left == 0:
            out.append(cur[:])
            return
        for j in range(i, len(nums)):
            # pruning: later numbers are bigger, so stop
            if nums[j] > left:
                break
            cur.append(nums[j])
            go(j, left - nums[j])
            cur.pop()

    go(0, target)
    return out


# N-Queens: place one queen per row; track used columns and diagonals in sets.
def n_queens(n):
    cols, d1, d2 = set(), set(), set()
    cur = []
    count = 0

    def go(r):
        nonlocal count
        if r == n:
            count += 1
            return
        for c in range(n):
            if c in cols or r - c in d1 or r + c in d2:
                continue
            cols.add(c); d1.add(r - c); d2.add(r + c)
            cur.append(c)
            go(r + 1)
            cur.pop()
            cols.remove(c); d1.remove(r - c); d2.remove(r + c)

    go(0)
    return count


# Same recursion turned into a loop with our own stack (no recursion limit).
def subsets_iter(a):
    out = []
    stack = [(0, [])]
    while stack:
        i, cur = stack.pop()
        if i == len(a):
            out.append(cur)
        else:
            stack.append((i + 1, cur + [a[i]]))
            stack.append((i + 1, cur))
    return out


def depth(n):
    return 0 if n == 0 else 1 + depth(n - 1)


if __name__ == "__main__":
    assert sorted(subsets([1, 2, 3])) == sorted([list(c) for r in range(4) for c in itertools.combinations([1, 2, 3], r)])
    assert len(subsets(list(range(10)))) == 1024
    assert sorted(permutations([1, 2, 3])) == sorted(map(list, itertools.permutations([1, 2, 3])))
    assert combinations(4, 2) == [[1, 2], [1, 3], [1, 4], [2, 3], [2, 4], [3, 4]]
    assert combinations(6, 3) == [list(c) for c in itertools.combinations(range(1, 7), 3)]
    assert permutations_unique([1, 1, 2]) == [[1, 1, 2], [1, 2, 1], [2, 1, 1]]
    assert combination_sum([2, 3, 6, 7], 7) == [[2, 2, 3], [7]]
    assert [n_queens(n) for n in range(1, 9)] == [1, 0, 0, 2, 10, 4, 40, 92]
    assert sorted(subsets_iter([1, 2, 3])) == sorted(subsets([1, 2, 3]))
    # recursion limit: default is 1000 frames
    limit = sys.getrecursionlimit()
    assert limit == 1000
    try:
        depth(5000)
        raise AssertionError("expected RecursionError")
    except RecursionError:
        pass
    assert depth(500) == 500
    print("recursion limit:", limit, "| n_queens(8):", n_queens(8), "| combinations(4,2):", combinations(4, 2))
    print("all recursion checks passed")
```

Test run:

```text
recursion limit: 1000 | n_queens(8): 92 | combinations(4,2): [[1, 2], [1, 3], [1, 4], [2, 3], [2, 4], [3, 4]]
all recursion checks passed
```

The generic backtracking template:

```text
def go(state):
    # base case
    if state is a full answer:
        save a COPY of state
        return
    for each choice in choices(state):
        # pruning
        if choice is bad: continue
        # choose
        apply choice
        # explore
        go(state)
        # un-choose
        undo choice
```

## 6. Thought process

1. **Brute force.** Generate all candidates (for example `itertools.product`) and filter. Works for tiny input.
2. **Backtracking.** Build the answer step by step and stop a branch when it breaks a rule. Same worst case, but far fewer steps in practice.
3. **Pruning ideas.**
   - Sort the input so a "too big" item lets you `break`.
   - For combinations, stop when too few items are left to fill k slots.
   - For duplicates, sort and skip a value equal to its left twin at the same level.
   - Keep sets of used columns and diagonals (N-Queens) so a check is O(1).
4. **Make it iterative** if depth may pass the limit.

Complexity:

| Problem | Time | Space (stack) |
|---|---|---|
| Subsets | O(n * 2^n) (copy each answer) | O(n) |
| Permutations | O(n * n!) | O(n) |
| Combinations C(n, k) | O(k * C(n, k)) | O(k) |
| N-Queens | at most about n! (one queen per row and column), much less with diagonal pruning. [GUESS: standard bound, no source opened] The test run shows 92 solutions for n = 8. | O(n) |

The output itself is exponential, so any solution is at least as big as the output.

**Python recursion limit.** The default is 1000 frames (`sys.getrecursionlimit()`). The test run above prints it. A chain of 5000 calls raises `RecursionError`. You can raise it with `sys.setrecursionlimit`. I tested this on this Mac with Python 3.12.9: with the limit set to 10 million, a plain recursion of depth 10,000, 100,000 and 1,000,000 all worked and printed the right depth. No crash. At depth 10 million it raised `RecursionError`, since that needs more frames than the limit. Other Python versions or small thread stacks may behave differently, and I did not test those. In an interview I still prefer an explicit stack. Better: use an explicit stack (see `subsets_iter`) or loops. Python does not optimise tail calls.

## 7. Worked examples with dry runs

**Subsets of [1, 2], `go(i)`.**
- go(0): not the end. Skip 1: go(1).
  - go(1): skip 2: go(2). i == n, save `[]`.
  - take 2: cur=[2], go(2), save `[2]`. pop.
- Back in go(0): take 1: cur=[1], go(1).
  - skip 2: save `[1]`.
  - take 2: save `[1, 2]`.
- Result: `[], [2], [1], [1, 2]`.

We save `cur[:]` (a copy). Saving `cur` itself would store the same list many times, and it would end empty.

**Combinations C(4, 2).** `start=1`. First slot tries 1, 2, 3 (the upper limit is `n - (k - len) + 1 = 3`; 4 is pruned because no number is left for the second slot).
- cur=[1]: second slot 2, 3, 4. Save [1,2], [1,3], [1,4].
- cur=[2]: second slot 3, 4. Save [2,3], [2,4].
- cur=[3]: second slot 4. Save [3,4].

**Permutations with duplicates `[1, 1, 2]`.** Sorted. At the first level, index 0 (value 1) is used. Index 1 (value 1) has the same value as index 0 and index 0 is unused at this moment (it is a twin), so we skip it. This stops the same answer appearing twice. Output: `[1,1,2], [1,2,1], [2,1,1]`.

**Combination sum, [2, 3, 6, 7], target 7.** Sorted. Take 2 (left 5), 2 (left 3), 2 (left 1). Now every number is at least 2, which is more than 1, so `break`. Back one level: take 3 (left 0), save `[2,2,3]`. Other starts: 3 (left 4) then 3 (left 1) breaks; 6 (left 1) breaks. 7 (left 0) saves `[7]`. Result `[[2,2,3],[7]]`.

## 8. Common mistakes

- No base case, or a base case that is never reached: `RecursionError`.
- Saving the live list instead of a copy.
- Forgetting to undo (`pop`, `used[i] = False`).
- Passing a mutable default argument (`def go(cur=[])`).
- Duplicates: no sort, or skipping with the wrong condition.
- Counting leaf calls: exponential algorithms cannot be made polynomial by cache if there is no repeated state.
- Recursion on a long list or a skewed tree in Python: the 1000 limit.
- Using string concatenation to build the state: fine for small input, but each step copies.

## 9. How it shows up in the interview

- F5 bitmask subset selection: [F05-bitmask-subset-selection](../example-questions/F05-bitmask-subset-selection.md). Subsets with masks, lesson [11](11-bit-manipulation.md).
- T07 remove invalid parentheses: [T07-remove-invalid-parentheses](../example-questions/T07-remove-invalid-parentheses.md) (BFS or backtracking with pruning).
- T06 scramble string: [T06-scramble-string](../example-questions/T06-scramble-string.md) (recursion, then memo).
- T04 3Sum and 4Sum: [T04-3sum-and-4sum](../example-questions/T04-3sum-and-4sum.md) (sorted, pruning).
- D06 template variable expansion: [D06-template-variable-expansion](../example-questions/D06-template-variable-expansion.md). The question file uses DFS with a stack of names to catch cycles.
- D07 app install order and cycles: [D07-app-install-order-cycles](../example-questions/D07-app-install-order-cycles.md) (DFS with a "visiting" state).
- Next: trees ([14](14-trees-and-bst.md)), DP ([20](20-dynamic-programming.md)).

## 10. Practice problems

1. Subsets, and subsets with duplicates in the input.
2. Permutations, and next permutation.
3. Combination sum (reuse allowed) and combination sum II (no reuse, with duplicates).
4. Generate all valid parentheses of n pairs.
5. Letter combinations of a phone number.
6. Word search in a grid (mark visited, then unmark).
7. N-Queens (count and print boards).
8. Palindrome partitioning (all ways to cut a string).

## 11. Say it like this

> Backtracking builds an answer one choice at a time. I choose, recurse, and undo. The base case saves a copy of the current answer.
>
> The brute force is to generate every candidate and filter. With backtracking I stop a branch as soon as it breaks a rule. For example, I sort the numbers so I can break when a number is too big.
>
> The depth of the recursion is the number of choices, so the stack space is O(n). The time is exponential because the output is exponential.
>
> Python limits recursion to 1000 frames by default, so for deep inputs I use an explicit stack.

## 12. Follow-ups

**Q1. Why is the time exponential, and can you do better?**

> The output itself is exponential: 2^n subsets, n! permutations. I cannot beat the size of the output. For "count" questions with repeated states I can cache results (DP), and the time drops to polynomial. If every state is different, I cannot.

**Q2. How do you avoid duplicates in the answer?**

> I sort the input. At one level of the recursion I skip a value if it equals the one before it and the one before it was not used in this path (or, for subsets, if I already tried that value at this level). The test run asserts `[1, 1, 2]` gives 3 permutations, not 6.

**Q3. Recursion depth is too high. What do I do?**

> I turn it into a loop with my own stack, like `subsets_iter`. Each stack entry holds what the call frame held: the position and the current choice list. Python has no tail-call optimisation, so a tail call does not help.

**Q4. How do you make N-Queens faster?**

> I keep three sets (columns, and the two diagonals `r - c` and `r + c`), so every check is O(1). I could also use three bitmasks and `lowbit` tricks from lesson [11](11-bit-manipulation.md), which is faster still.
