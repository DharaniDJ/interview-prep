# Lesson 20: Dynamic Programming

Previous: [19](19-shortest-paths-dijkstra-and-a-star.md). Next: [21](21-greedy-intervals-and-line-sweep.md). [Index](00-index.md).

The Rubrik doc lists "Dynamic Programming & Recursion" under Algo Coding. The pack's tiers mention DP in the hard contest set, and one question is "DP on strings in an OA" (exact problem not shared).

## 1. The idea in plain words

DP is recursion that remembers answers. If the same small question comes up again and again, solve it once and store it.

DP works when two things are true:
1. **Overlapping sub-problems.** The same sub-problem appears many times.
2. **Optimal substructure.** The best answer is built from best answers of smaller parts.

### Real-life analogy

Paying a bill with coins. To pay 11, you ask: "if I use a 5, what is the best way to pay 6?" That 6 question comes up again from other branches. You write the answer for 6 on a sticky note. Next time you read the note.

## 2. Memo vs table

| | Top-down (memo) | Bottom-up (table) |
|---|---|---|
| How | Recursion plus a cache | Loops fill a table from small to big |
| Python | `@functools.cache` | list or list of lists |
| Good | Easy to write. Only computes needed states. | No recursion limit. Easy to shrink space. |
| Bad | Recursion depth ~1000 by default | You must pick the right loop order |

`functools.cache` needs hashable arguments (ints, strings, tuples; not lists). Use `@cache` on an inner function so the cache dies with the call. With a module-level function, clear it between tests with `f.cache_clear()`.

## 3. How to find the state and the transition

Ask these questions in order. Say them out loud in the interview.

1. **What changes as I make decisions?** Index in the array, money left, last choice, a mask of used items. That is the **state**.
2. **What is the question I answer for each state?** "Best value", "number of ways", "possible or not". That is the **value**.
3. **What choices do I have at a state?** Take or skip, which coin, split here. That is the **transition**.
4. **What are the smallest cases?** That is the **base case**.
5. **In what order do states depend on each other?** That is the **loop order**.
6. **Which earlier rows do I use?** If only the last one or two, shrink the space.

```
dp[i]     = best answer using the first i things
dp[i][j]  = best answer for prefix i of A and prefix j of B
dp[l][r]  = best answer inside the range l..r
dp[mask][last] = best answer having used the set mask, ending at last
```

## 4. Diagram

```
Edit distance "horse" -> "ros"  (rows = prefix of horse, cols = prefix of ros)

        ""  r  o  s
    ""   0  1  2  3
    h    1  1  2  3
    o    2  2  1  2
    r    3  2  2  2
    s    4  3  3  2
    e    5  4  4  3    <- answer 3

cell = same char ? diag : 1 + min(diag(replace), up(delete), left(insert))
```

## 5. Signals in a problem

| You read | Pattern |
|---|---|
| "number of ways", "minimum cost", "maximum value" with choices | DP |
| "can we make exactly X" | subset sum, knapsack |
| two strings, "common", "convert", "match" | 2-D string DP (LCS, edit distance) |
| "split into K parts", "cut", "burst", "merge stones" | interval DP |
| "buy and sell with a cooldown", "at most K transactions" | state machine DP |
| n up to 15-20 and "visit all", "assign", "subset" | bitmask DP |
| brute force is 2^n and a repeat shows up | add memo |
| greedy fails on a small counter-example | DP |

## 6. Template code

The script has: stairs (memo and table), house robber (1-D), 0/1 knapsack, coin change, grid paths (2-D), LCS, edit distance, longest palindromic subsequence (interval), stock with cooldown (state machine), shortest Hamiltonian path (bitmask), and four more: LIS in O(n log n) with `bisect`, paint fence (two states), partition DP (split an array into m parts), and a two-player game on intervals. `lcs_string` prints the actual subsequence. The script ends with asserts and a random check of every new function against brute force.

```python
import random
from bisect import bisect_left
from functools import cache
from itertools import combinations, product


# Memo (top-down) vs table (bottom-up) on the same problem: climb stairs, 1 or 2 steps
def stairs_memo(n):
    @cache
    def go(i):
        if i <= 1:
            return 1
        return go(i - 1) + go(i - 2)

    return go(n)


# Table version, O(1) space: only the last two values are needed
def stairs_table(n):
    a, b = 1, 1
    for _ in range(n - 1):
        a, b = b, a + b
    return b if n >= 1 else 1


# 1-D: house robber. State = best money up to house i
def rob(nums):
    take, skip = 0, 0
    for x in nums:
        # either rob this house (after skipping the last) or skip it
        take, skip = skip + x, max(take, skip)
    return max(take, skip)


# 0/1 knapsack, 1-D table. Go through capacity backwards so each item is used once
def knapsack(weights, values, cap):
    dp = [0] * (cap + 1)
    for w, v in zip(weights, values):
        for c in range(cap, w - 1, -1):
            dp[c] = max(dp[c], dp[c - w] + v)
    return dp[cap]


# Coin change (unbounded): fewest coins for amount, -1 if impossible
def coin_change(coins, amount):
    INF = amount + 1
    dp = [0] + [INF] * amount
    for a in range(1, amount + 1):
        for c in coins:
            if c <= a:
                dp[a] = min(dp[a], dp[a - c] + 1)
    return dp[amount] if dp[amount] != INF else -1


# 2-D grid: unique paths with obstacles (1 = blocked)
def grid_paths(grid):
    rows, cols = len(grid), len(grid[0])
    dp = [[0] * cols for _ in range(rows)]
    for r in range(rows):
        for c in range(cols):
            if grid[r][c] == 1:
                continue
            if r == 0 and c == 0:
                dp[r][c] = 1
            else:
                dp[r][c] = (dp[r - 1][c] if r else 0) + (dp[r][c - 1] if c else 0)
    return dp[-1][-1]


# Strings: longest common subsequence, dp[i][j] for prefixes a[:i], b[:j]
def lcs(a, b):
    dp = [[0] * (len(b) + 1) for _ in range(len(a) + 1)]
    for i in range(1, len(a) + 1):
        for j in range(1, len(b) + 1):
            if a[i - 1] == b[j - 1]:
                dp[i][j] = dp[i - 1][j - 1] + 1
            else:
                dp[i][j] = max(dp[i - 1][j], dp[i][j - 1])
    return dp[-1][-1]


# Strings: edit distance (insert, delete, replace), rolling 1-D rows
def edit_distance(a, b):
    prev = list(range(len(b) + 1))
    for i in range(1, len(a) + 1):
        cur = [i] + [0] * len(b)
        for j in range(1, len(b) + 1):
            if a[i - 1] == b[j - 1]:
                cur[j] = prev[j - 1]
            else:
                cur[j] = 1 + min(prev[j - 1], prev[j], cur[j - 1])
        prev = cur
    return prev[-1]


# Interval DP: longest palindromic subsequence. State = best inside s[i..j]
def longest_pal_subseq(s):
    n = len(s)
    dp = [[0] * n for _ in range(n)]
    # shorter ranges first, so the inner range is ready
    for i in range(n - 1, -1, -1):
        dp[i][i] = 1
        for j in range(i + 1, n):
            if s[i] == s[j]:
                dp[i][j] = dp[i + 1][j - 1] + 2
            else:
                dp[i][j] = max(dp[i + 1][j], dp[i][j - 1])
    return dp[0][n - 1] if n else 0


# State machine: stock with cooldown. Three states: hold, sold (cooling), rest
def max_profit_cooldown(prices):
    hold, sold, rest = float("-inf"), 0, 0
    for p in prices:
        hold, sold, rest = max(hold, rest - p), hold + p, max(rest, sold)
    return max(sold, rest)


# Bitmask DP: shortest tour visiting every node once (start anywhere, no return)
def shortest_hamiltonian_path(dist):
    n = len(dist)
    INF = float("inf")
    # dp[mask][last] = cheapest cost to visit the set 'mask' and end at 'last'
    dp = [[INF] * n for _ in range(1 << n)]
    for i in range(n):
        dp[1 << i][i] = 0
    for mask in range(1 << n):
        for last in range(n):
            cur = dp[mask][last]
            if cur == INF:
                continue
            for nxt in range(n):
                if not mask & (1 << nxt):
                    nm = mask | (1 << nxt)
                    dp[nm][nxt] = min(dp[nm][nxt], cur + dist[last][nxt])
    return min(dp[(1 << n) - 1])


# LIS in O(n log n): tails[k] = smallest tail of an increasing run of length k+1
def lis_nlogn(nums):
    tails = []
    for x in nums:
        i = bisect_left(tails, x)
        if i == len(tails):
            tails.append(x)
        else:
            tails[i] = x
    return len(tails)


# Paint fence: n posts, k colours, no three in a row with the same colour
def paint_fence(n, k):
    if n == 1:
        return k
    # same = ways where the last two posts match; diff = ways where they differ
    same, diff = k, k * (k - 1)
    for _ in range(n - 2):
        same, diff = diff, (same + diff) * (k - 1)
    return same + diff


# Partition DP: split nums into m non-empty parts, minimise the largest part sum
def split_min_largest(nums, m):
    n = len(nums)
    pre = [0]
    for x in nums:
        pre.append(pre[-1] + x)
    INF = float("inf")
    # dp[j][i] = best answer for the first i numbers cut into j parts
    dp = [[INF] * (n + 1) for _ in range(m + 1)]
    dp[0][0] = 0
    for j in range(1, m + 1):
        for i in range(j, n + 1):
            for cut in range(j - 1, i):
                dp[j][i] = min(dp[j][i], max(dp[j - 1][cut], pre[i] - pre[cut]))
    return dp[m][n]


# Game DP (intervals): two players take a number from either end. Returns first minus second
def game_diff(nums):
    @cache
    def go(i, j):
        if i == j:
            return nums[i]
        # I take one end, then the other player plays the best on what is left
        return max(nums[i] - go(i + 1, j), nums[j] - go(i, j - 1))

    return go(0, len(nums) - 1)


# Print the actual LCS, not only its length: walk the table backwards
def lcs_string(a, b):
    dp = [[0] * (len(b) + 1) for _ in range(len(a) + 1)]
    for i in range(1, len(a) + 1):
        for j in range(1, len(b) + 1):
            if a[i - 1] == b[j - 1]:
                dp[i][j] = dp[i - 1][j - 1] + 1
            else:
                dp[i][j] = max(dp[i - 1][j], dp[i][j - 1])
    out, i, j = [], len(a), len(b)
    while i and j:
        if a[i - 1] == b[j - 1]:
            out.append(a[i - 1])
            i -= 1
            j -= 1
        elif dp[i - 1][j] >= dp[i][j - 1]:
            i -= 1
        else:
            j -= 1
    return "".join(reversed(out))


# Brute force helpers for the random check
def brute_lis(nums):
    best = 0
    for mask in range(1 << len(nums)):
        sub = [nums[i] for i in range(len(nums)) if mask >> i & 1]
        if all(sub[i] < sub[i + 1] for i in range(len(sub) - 1)):
            best = max(best, len(sub))
    return best


def brute_fence(n, k):
    return sum(1 for c in product(range(k), repeat=n)
               if all(not (c[i] == c[i + 1] == c[i + 2]) for i in range(n - 2)))


def brute_split(nums, m):
    n = len(nums)
    best = float("inf")
    for cuts in combinations(range(1, n), m - 1):
        b = (0,) + cuts + (n,)
        best = min(best, max(sum(nums[b[i]:b[i + 1]]) for i in range(m)))
    return best


def brute_game(nums, turn=True):
    if not nums:
        return 0
    opts = [(nums[0], nums[1:]), (nums[-1], nums[:-1])]
    vals = [(v if turn else -v) + brute_game(rest, not turn) for v, rest in opts]
    return max(vals) if turn else min(vals)


if __name__ == "__main__":
    assert stairs_memo(10) == stairs_table(10) == 89
    assert rob([2, 7, 9, 3, 1]) == 12
    assert knapsack([1, 3, 4, 5], [1, 4, 5, 7], 7) == 9
    assert coin_change([1, 2, 5], 11) == 3
    assert coin_change([2], 3) == -1
    assert grid_paths([[0, 0, 0], [0, 1, 0], [0, 0, 0]]) == 2
    assert lcs("abcde", "ace") == 3
    assert edit_distance("horse", "ros") == 3
    assert longest_pal_subseq("bbbab") == 4
    assert max_profit_cooldown([1, 2, 3, 0, 2]) == 3
    d = [[0, 1, 9], [1, 0, 2], [9, 2, 0]]
    assert shortest_hamiltonian_path(d) == 3
    assert lis_nlogn([10, 9, 2, 5, 3, 7, 101, 18]) == 4
    assert paint_fence(3, 2) == 6 and paint_fence(1, 5) == 5
    assert split_min_largest([7, 2, 5, 10, 8], 2) == 18
    assert game_diff([1, 5, 2]) == -2 and game_diff([1, 5, 233, 7]) == 222
    assert lcs_string("abcde", "ace") == "ace"
    # random check: each new function against brute force
    random.seed(20)
    for _ in range(200):
        nums = [random.randint(0, 9) for _ in range(random.randint(1, 8))]
        assert lis_nlogn(nums) == brute_lis(nums)
        n, k = random.randint(1, 6), random.randint(1, 3)
        assert paint_fence(n, k) == brute_fence(n, k)
        m = random.randint(1, len(nums))
        assert split_min_largest(nums, m) == brute_split(nums, m)
        assert game_diff(nums) == brute_game(nums)
        a = "".join(random.choice("abc") for _ in range(random.randint(0, 6)))
        b = "".join(random.choice("abc") for _ in range(random.randint(0, 6)))
        sub = lcs_string(a, b)
        assert len(sub) == lcs(a, b)
        it = iter(a)
        assert all(ch in it for ch in sub)
        it = iter(b)
        assert all(ch in it for ch in sub)
    print("stairs(10):", stairs_memo(10), "| rob:", rob([2, 7, 9, 3, 1]), "| knapsack:", knapsack([1, 3, 4, 5], [1, 4, 5, 7], 7))
    print("coins:", coin_change([1, 2, 5], 11), "| LCS:", lcs("abcde", "ace"), lcs_string("abcde", "ace"), "| edit:", edit_distance("horse", "ros"))
    print("LIS:", lis_nlogn([10, 9, 2, 5, 3, 7, 101, 18]), "| paint fence(3,2):", paint_fence(3, 2), "| split:", split_min_largest([7, 2, 5, 10, 8], 2), "| game:", game_diff([1, 5, 233, 7]))
    print("cooldown:", max_profit_cooldown([1, 2, 3, 0, 2]), "| tour:", shortest_hamiltonian_path(d))
    print("dp: all asserts passed")
```

### Test run

```text
stairs(10): 89 | rob: 12 | knapsack: 9
coins: 3 | LCS: 3 ace | edit: 3
LIS: 4 | paint fence(3,2): 6 | split: 18 | game: 222
cooldown: 3 | tour: 3
dp: all asserts passed
```

Exit code: 0

## 7. Brute force, then thought process, then better approach

Take coin change, amount 11, coins [1,2,5].

**Brute force:** try every coin at every step. Recursion `f(a) = 1 + min f(a - c)`. The tree has repeats, so it grows like a power of the number of coins.

**Thought process:** `f(6)` is asked from `f(11)` via coin 5, and also from `f(8)` via coin 2, and so on. The answer for 6 never changes. So store it.

**Better approach:** `dp[a]` for a = 0..amount. Time O(amount * coins). Space O(amount).

## 8. Complexity

| Problem | States | Time | Space |
|---|---|---|---|
| Stairs, robber | n | O(n) | O(1) |
| Knapsack | n * cap | O(n*cap) | O(cap) |
| Coin change | amount | O(amount*coins) | O(amount) |
| Grid paths | R*C | O(R*C) | O(R*C) |
| LCS, edit distance | n*m | O(n*m) | O(n*m), or O(m) rolling |
| Interval DP | n^2 | O(n^2) to O(n^3) | O(n^2) |
| Bitmask | 2^n * n | O(2^n * n^2) | O(2^n * n) |

The knapsack time is "pseudo-polynomial": it depends on the number `cap`, not on the digits of `cap`.

## 9. Worked examples with dry runs

**Example 1: knapsack.** weights [1,3,4,5], values [1,4,5,7], cap 7. Expected 9 (items of weight 3 and 4: 4+5).

`dp` starts `[0,0,0,0,0,0,0,0]`.
- Item (1,1): c from 7 down to 1: `dp[c] = max(dp[c], dp[c-1]+1)`. dp = `[0,1,1,1,1,1,1,1]`.
- Item (3,4): dp[7] = max(1, dp[4]+4 = 5) = 5, ..., dp[3] = 4. dp = `[0,1,1,4,5,5,5,5]`.
- Item (4,5): dp[7] = max(5, dp[3]+5 = 9) = 9. dp[4] = max(5, dp[0]+5) = 5.
- Item (5,7): dp[7] = max(9, dp[2]+7 = 8) = 9.
Answer 9. **Why backwards:** a forward loop would let one item be used twice in the same pass.

**Example 2: LCS("abcde","ace").** Table cell `[i][j]`: same letter, take diagonal + 1. Else the larger of up and left. The last cell is 3 ("ace").

**Example 3: stock with cooldown, prices [1,2,3,0,2].** Three states: `hold` (own a share), `sold` (just sold, in cooldown), `rest` (own nothing, free to buy).

| Price | hold | sold | rest |
|---|---|---|---|
| start | -inf | 0 | 0 |
| 1 | max(-inf, 0-1) = -1 | -inf+1 = -inf | 0 |
| 2 | max(-1, 0-2) = -1 | -1+2 = 1 | 0 |
| 3 | -1 | -1+3 = 2 | max(0,1) = 1 |
| 0 | max(-1, 1-0) = 1 | -1+0 = -1 | max(1,2) = 2 |
| 2 | max(1, 2-2) = 1 | 1+2 = 3 | max(2,-1) = 2 |

Answer max(3, 2) = 3. The state machine is the transition diagram: hold -> sold -> rest -> hold.

**Example 4: bitmask.** `dp[mask][last]` for 3 nodes. Start with `dp[001][0] = 0`, etc. Add one new node at a time. The final answer is the minimum over `dp[111][*]`. For distances 0-1 = 1, 1-2 = 2, 0-2 = 9 the best path is 0,1,2 with cost 3.

**Example 5: LIS with `tails`.** nums = [10,9,2,5,3,7,101,18]. `tails[k]` is the smallest tail of any increasing run of length k+1.

| x | tails after |
|---|---|
| 10 | [10] |
| 9 | [9] |
| 2 | [2] |
| 5 | [2,5] |
| 3 | [2,3] |
| 7 | [2,3,7] |
| 101 | [2,3,7,101] |
| 18 | [2,3,7,18] |

Length 4. `tails` is not the sequence itself. It is only the right length.

**Example 6: paint fence, n = 3, k = 2.** State: `same` (last two posts match) and `diff`. Start for 2 posts: same = 2, diff = 2. For the third post: new `same` = old `diff` (a match is allowed only after a difference) = 2. New `diff` = (same + diff) * (k-1) = 4. Total 6. This is all 2^3 = 8 colourings minus the 2 with three equal colours.

**Example 7: partition DP.** Split [7,2,5,10,8] into 2 parts, minimise the largest part sum. `dp[j][i]` = best for the first i numbers in j parts. Try the last cut at every place: `max(dp[j-1][cut], sum(cut..i))`. Best cut is after 7,2,5: parts 14 and 18. Answer 18.

**Example 8: game on intervals, [1,5,233,7].** `go(i,j)` = my score minus the other player's, if I move first on nums[i..j]. I take one end. Then the other player is first on what is left, so I subtract `go` of the rest. If I take 1, the other player faces [5,233,7]. Whichever end they take (5 or 7), I can then take 233, and they get 12 in total. The result is 222 (I have 234, they have 12).

## 10. Common mistakes

- Wrong loop order in knapsack (forward vs backward).
- Using `dp = [[0]*m]*n`. All rows are the same list. Use a list comprehension.
- Base case missing for empty string or amount 0.
- Using a mutable list as a `@cache` argument. It raises `TypeError: unhashable`.
- Recursion depth on big inputs. Switch to a table.
- Counting problems: forgetting the modulo when the problem asks for one.
- Starting to code before you can say the state and the transition in one sentence each.
- Using `-1` as the "impossible" value inside the table. `min` will pick it. Use `inf` inside, and convert to `-1` at the end (as `coin_change` does).

## 11. How it shows up in the interview

- [B09-paint-fence](../example-questions/B09-paint-fence.md): the pack lists it as LC 276, secondary. A 1-D DP with two states (same colour as last, or different).
- [B11-unnamed-oa-patterns](../example-questions/B11-unnamed-oa-patterns.md): the pack says "DP on strings in an OA, exact problem not shared".
- [F02-oa-trees-and-partition-dp-patterns](../example-questions/F02-oa-trees-and-partition-dp-patterns.md): partition DP.
- [F05-bitmask-subset-selection](../example-questions/F05-bitmask-subset-selection.md): bitmask DP.
- [T06-scramble-string](../example-questions/T06-scramble-string.md): a memoised recursion on two substrings.
- [F06-two-player-game](../example-questions/F06-two-player-game.md): game DP, state is the position and whose turn.

## 12. Practice problems

1. Climbing stairs, then with steps {1,3,5}.
2. House robber on a circle (two runs of the 1-D DP).
3. Partition equal subset sum (knapsack, "is it possible").
4. Longest increasing subsequence (O(n^2) table, then O(n log n) with `bisect`).
5. Edit distance with different costs.
6. Longest palindromic substring.
7. Best time to buy and sell stock with at most K transactions (state machine).
8. Minimum cost to cut a stick (interval DP).

## 13. Say it like this

> "I see the same sub-question again and again, so I use DP. My state is the index and the money left. For each state I can take the item or skip it. The base case is zero items, which gives zero value. I fill the table in an order where every cell I need is already filled. That is O(n * capacity) time. I only read the previous row, so I can cut space to one row. I loop the capacity backwards so each item is used once."

## 14. Follow-ups

**Q: Print the actual LCS, not only its length.**
A: I keep the full table. Then I walk back from the last cell. If the two letters match, I take the letter and go diagonal. If not, I go to the larger neighbour. I reverse the letters at the end. The script has `lcs_string`.

**Q: Reduce the space to O(n).**
A: Each row needs only the row above, so I keep two rows. For knapsack I keep one row and loop the capacity backwards. The cost is that I cannot rebuild the answer from the table. If I need the answer, I use Hirschberg's method or I keep the full table [GUESS: Hirschberg is named from general knowledge, I did not write it here].

**Q: Memo or table, which do you choose?**
A: Memo is faster to write and computes only the states I reach. A table has no recursion limit and gives me an easy way to cut space. If depth can pass about 1000, I use the table.

**Q: How do you know it is DP and not greedy?**
A: I try a small counter-example for the greedy rule. For coins [1,3,4] and amount 6, greedy takes 4+1+1 (3 coins) but 3+3 needs 2. If I find one, I use DP.

## 15. Sources

- Rubrik interview doc: "Dynamic Programming & Recursion". Pack DSA bank: B9 (LC 276, paint fence), B11 (DP on strings, exact problem not shared), B12 (min-cost array splitting, secondary), F2 (partition DP), F6 (two-player game).
- The split-into-m-parts problem is my own example of partition DP. It is not stated as B12 [GUESS on the match].
- Standard algorithms knowledge. Each script was run (see "Test run").
