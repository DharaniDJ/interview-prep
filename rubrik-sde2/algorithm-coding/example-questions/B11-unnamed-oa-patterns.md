# B11. Unnamed online-assessment patterns (B11, B12, B14)

> One file for three pack items whose exact problems were **not shared**.
> Pack text, section 5: B11 "DP on strings in an OA (exact problem not shared)". B12 "Minimum-cost array splitting in an OA" (secondary summary). B14 "'Ping Log' question, named only".
> **I do not know the real problems.** For each one I teach one representative problem that fits the topic. Each is marked **[GUESS]**. Do not tell an interviewer these are the real questions.
> Related lessons: [dynamic programming](../lessons/20-dynamic-programming.md), [queues and deques](../lessons/07-stacks-queues-deques-monotonic.md). Back to [index](00-index.md).

| Pack ID | What the pack says | Representative problem I teach [GUESS] | Pattern |
|---|---|---|---|
| B11 | DP on strings | Edit distance between two strings | 2D DP, then one row |
| B12 | Minimum-cost array splitting | Split into exactly `m` parts, cost of a part is its sum squared | DP over split points with prefix sums |
| B14 | "Ping Log" | Count pings in the last 3000 ms for each new ping. [GUESS] Same shape as LC 933 Number of Recent Calls (I found the title and window in search results; the pack does not tie B14 to it). | Sliding window with a deque |

For a different real problem, the same pattern steps apply. Say the pattern first, then adapt.

Common clarifying questions for all three:

| Question | Default answer I assume |
|---|---|
| Input size? | Strings up to 1000, arrays up to 1000, pings up to 1e5. [GUESS] |
| Empty input? | Allowed. Return the base case. |
| Can I change the input? | No. Copy if needed. |

---

## Part 1. B11 [GUESS]: edit distance (DP on strings)

### Prompt (my words)

Given strings `a` and `b`. One move is insert a letter, delete a letter, or replace a letter. Return the fewest moves to turn `a` into `b`.

### What the interviewer tests

State design, base cases, and cutting space from a table to one row.

### Brute force

Recursion on two positions. If letters match, move both. If not, try the three moves.

```python
from functools import lru_cache


def edit_distance_brute(a: str, b: str) -> int:
    # Plain recursion without a cache: exponential. Shown only to explain the idea.
    def go(i, j):
        if i == len(a):
            return len(b) - j
        if j == len(b):
            return len(a) - i
        if a[i] == b[j]:
            return go(i + 1, j + 1)
        # insert, delete, replace
        return 1 + min(go(i, j + 1), go(i + 1, j), go(i + 1, j + 1))

    return go(0, 0)


if __name__ == "__main__":
    assert edit_distance_brute("horse", "ros") == 3
    assert edit_distance_brute("", "abc") == 3
    assert edit_distance_brute("abc", "abc") == 0
    print("edit brute ok", edit_distance_brute("horse", "ros"))
```

Test run:

```text
edit brute ok 3
```

Time O(3^(n+m)), space O(n+m) stack.

### Thought process

The same pair `(i, j)` repeats in the recursion. So store `dp[i][j]` = cost to turn `a[:i]` into `b[:j]`.

- Match: `dp[i][j] = dp[i-1][j-1]`.
- No match: `1 + min(replace dp[i-1][j-1], delete dp[i-1][j], insert dp[i][j-1])`.
- Base: `dp[i][0] = i`, `dp[0][j] = j`.

Each cell needs only the row above and the cell to the left. So keep one row.

### Optimal code

```python
def edit_distance(a: str, b: str) -> int:
    n, m = len(a), len(b)
    # prev[j] = cost to turn a[:i-1] into b[:j]. Only one row is kept.
    prev = list(range(m + 1))
    for i in range(1, n + 1):
        # Turning a[:i] into "" costs i deletes.
        cur = [i] + [0] * m
        for j in range(1, m + 1):
            if a[i - 1] == b[j - 1]:
                # Last chars match: no cost.
                cur[j] = prev[j - 1]
            else:
                # 1 + best of replace, delete from a, insert into a.
                cur[j] = 1 + min(prev[j - 1], prev[j], cur[j - 1])
        prev = cur
    return prev[m]


if __name__ == "__main__":
    assert edit_distance("horse", "ros") == 3
    assert edit_distance("intention", "execution") == 5
    assert edit_distance("", "abc") == 3
    assert edit_distance("abc", "") == 3
    assert edit_distance("", "") == 0
    assert edit_distance("abc", "abc") == 0
    print("edit opt ok", edit_distance("horse", "ros"), edit_distance("intention", "execution"))
```

### Dry run: `ab` to `b`

| | "" | b |
|---|---|---|
| "" | 0 | 1 |
| a | 1 | 1 (replace a with b) |
| ab | 2 | 1 (a deleted, b matches) |

Answer 1.

Test run:

```text
edit opt ok 3 5
```

Complexity: time O(n*m), space O(min(n,m)) if I keep the shorter string as columns (my code keeps O(m)).

---

## Part 2. B12 [GUESS]: minimum-cost array splitting

### Prompt (my words)

Cut an array into exactly `m` pieces (in order, none empty). The cost of a piece is the **square of its sum**. Find the smallest total cost. Return -1 if `m > n`.

### What the interviewer tests

Seeing "split into contiguous pieces" as DP over cut points, and using prefix sums for fast piece cost.

### Brute force

Try every place for the first cut, recurse for the rest.

```python
def split_brute(nums, m):
    # Cost of a part = (sum of the part) squared. Split into exactly m parts, in order.
    n = len(nums)

    def go(i, parts):
        if parts == 1:
            return sum(nums[i:]) ** 2 if i < n else float("inf")
        best = float("inf")
        # Try every end for the first part.
        for j in range(i + 1, n - parts + 2):
            best = min(best, sum(nums[i:j]) ** 2 + go(j, parts - 1))
        return best

    return go(0, m)


if __name__ == "__main__":
    assert split_brute([1, 2, 3, 4], 2) == 52
    assert split_brute([5], 1) == 25
    assert split_brute([1, 1, 1], 3) == 3
    print("split brute ok", split_brute([1, 2, 3, 4], 2))
```

Test run:

```text
split brute ok 52
```

Time O(C(n-1, m-1) * n). Space O(m).

### Thought process

Let `dp[i]` = best cost for the first `i` items using the current number of pieces. To add one more piece ending at `i`, try every start `j < i`: `dp_new[i] = min(dp_old[j] + (pre[i]-pre[j])^2)`. Repeat `m` times. Prefix sums give each piece sum in O(1).

### Optimal code

```python
def split_cost(nums, m):
    n = len(nums)
    if m > n:
        return -1
    # pre[i] = sum of nums[:i], so a part nums[j:i] has sum pre[i]-pre[j].
    pre = [0]
    for x in nums:
        pre.append(pre[-1] + x)
    INF = float("inf")
    # dp[i] = best cost to split the first i items into the current number of parts.
    dp = [INF] * (n + 1)
    dp[0] = 0
    for _ in range(m):
        nd = [INF] * (n + 1)
        for i in range(1, n + 1):
            for j in range(i):
                if dp[j] < INF:
                    # Last part is nums[j:i].
                    c = dp[j] + (pre[i] - pre[j]) ** 2
                    if c < nd[i]:
                        nd[i] = c
        dp = nd
    return dp[n]


if __name__ == "__main__":
    assert split_cost([1, 2, 3, 4], 2) == 52
    assert split_cost([5], 1) == 25
    assert split_cost([1, 1, 1], 3) == 3
    assert split_cost([1, 2], 3) == -1
    import random
    random.seed(1)

    # Tiny brute force for cross-checking.
    def brute(nums, m):
        n = len(nums)

        def go(i, parts):
            if parts == 1:
                return sum(nums[i:]) ** 2
            return min(
                sum(nums[i:j]) ** 2 + go(j, parts - 1)
                for j in range(i + 1, n - parts + 2)
            )

        return go(0, m)

    for _ in range(200):
        n = random.randint(1, 7)
        m = random.randint(1, n)
        arr = [random.randint(1, 9) for _ in range(n)]
        assert split_cost(arr, m) == brute(arr, m), (arr, m)
    print("split opt ok", split_cost([1, 2, 3, 4], 2))
```

Test run:

```text
split opt ok 52
```

Dry run on `[1,2,3,4]`, `m=2`: options are `[1]|[2,3,4]` = 1+81 = 82, `[1,2]|[3,4]` = 9+49 = 58, `[1,2,3]|[4]` = 36+16 = 52. Minimum 52.

Complexity: time O(m * n^2), space O(n). For big `n` the real problem would need something faster (divide and conquer or convex hull trick). I would say that and not code it. [GUESS] whether the real problem needs it.

### Second B12 representative [GUESS]: same title as LC 2547

The pack title "Minimum-cost array splitting" is also the title of LC 2547 Minimum Cost to Split an Array. I checked the title and number in search results. The pack does not say B12 is this problem, so this is [GUESS].

Prompt (my words): split `nums` into any number of non-empty pieces in order. The cost of a piece is `k` plus the number of items left after you drop every number that appears only once in that piece. Return the smallest total cost.

Example: `nums = [1,2,1,2,1,3,3]`, `k = 2` gives 8. Pieces `[1,2]` cost 2 + 0 = 2. Piece `[1,2,1,3,3]` drops the lone 2, leaving 4 items, so it costs 2 + 4 = 6. Total 8.

Brute force: try every end of the next piece and count the piece from scratch (a dict count).

```python
from functools import lru_cache


def split_cost_brute(nums, k):
    n = len(nums)

    # Importance of a piece: k + length of the piece after dropping numbers that appear once.
    def importance(part):
        cnt = {}
        for x in part:
            cnt[x] = cnt.get(x, 0) + 1
        return k + sum(c for c in cnt.values() if c > 1)

    @lru_cache(maxsize=None)
    def go(i):
        if i == n:
            return 0
        # Try every end of the next piece, and count its importance from scratch.
        return min(importance(nums[i:j]) + go(j) for j in range(i + 1, n + 1))

    return go(0)


if __name__ == "__main__":
    assert split_cost_brute([1, 2, 1, 2, 1, 3, 3], 2) == 8
    assert split_cost_brute([1, 2, 1, 2, 1], 2) == 6
    assert split_cost_brute([1, 2, 1, 2, 1], 5) == 10
    print("lc2547 brute ok", split_cost_brute([1, 2, 1, 2, 1, 3, 3], 2))
```

Test run:

```text
lc2547 brute ok 8
```

Thought process: `dp[i]` = best cost for the first `i` numbers. For each `i`, walk the start `j` leftward. Keep a count dict and the trimmed length: when a value reaches count 2, add 2; for count 3 or more, add 1. Then `dp[i] = min(dp[j] + k + trimmed)`. This is O(n^2) time, O(n) space. The script checks it against the brute force on 300 random inputs.

```python
from functools import lru_cache


def split_cost(nums, k):
    n = len(nums)
    INF = float("inf")
    # dp[i] = best cost for the first i numbers.
    dp = [0] + [INF] * n
    for i in range(1, n + 1):
        # cnt counts values in nums[j:i] as j walks left.
        cnt = {}
        trimmed = 0
        for j in range(i - 1, -1, -1):
            x = nums[j]
            c = cnt.get(x, 0) + 1
            cnt[x] = c
            if c == 2:
                # Second copy: both copies now count.
                trimmed += 2
            elif c > 2:
                trimmed += 1
            # Last piece is nums[j:i].
            cand = dp[j] + k + trimmed
            if cand < dp[i]:
                dp[i] = cand
    return dp[n]


def split_cost_brute(nums, k):
    n = len(nums)

    def importance(part):
        cnt = {}
        for x in part:
            cnt[x] = cnt.get(x, 0) + 1
        return k + sum(c for c in cnt.values() if c > 1)

    @lru_cache(maxsize=None)
    def go(i):
        if i == n:
            return 0
        return min(importance(nums[i:j]) + go(j) for j in range(i + 1, n + 1))

    return go(0)


if __name__ == "__main__":
    import random

    assert split_cost([1, 2, 1, 2, 1, 3, 3], 2) == 8
    assert split_cost([1, 2, 1, 2, 1], 2) == 6
    assert split_cost([1, 2, 1, 2, 1], 5) == 10
    assert split_cost([7], 3) == 3
    random.seed(8)
    for _ in range(300):
        arr = tuple(random.randint(0, 3) for _ in range(random.randint(1, 9)))
        k = random.randint(1, 5)
        assert split_cost(arr, k) == split_cost_brute(arr, k), (arr, k)
    print("lc2547 opt ok", split_cost([1, 2, 1, 2, 1, 3, 3], 2))
```

Test run:

```text
lc2547 opt ok 8
```

---

## Part 3. B14 [GUESS]: Ping Log

### Prompt (my words)

`ping(t)` is called with increasing timestamps in milliseconds. Return how many pings happened in the window `[t - 3000, t]`, including this one.

### What the interviewer tests

Sliding window with a queue, and amortized O(1).

### Brute force

Keep all pings. Count the ones in the window on each call.

```python
class PingBrute:
    def __init__(self, window=3000):
        self.window = window
        self.times = []

    def ping(self, t: int) -> int:
        self.times.append(t)
        # Scan the whole log every time: O(n).
        return sum(1 for x in self.times if t - self.window <= x <= t)


if __name__ == "__main__":
    p = PingBrute()
    assert [p.ping(1), p.ping(100), p.ping(3001), p.ping(3002)] == [1, 2, 3, 3]
    print("ping brute ok")
```

Test run:

```text
ping brute ok
```

Time O(n) per call. Space O(n).

### Thought process

Timestamps only grow. Old pings never come back. So keep a deque. Add the new time at the right. Remove from the left while too old. The length is the answer. Each time is added once and removed once, so the average cost is O(1).

### Optimal code

```python
from collections import deque


class PingLog:
    def __init__(self, window=3000):
        self.window = window
        # Timestamps still inside the window. Oldest on the left.
        self.q = deque()

    def ping(self, t: int) -> int:
        self.q.append(t)
        # Drop timestamps older than t - window. Each one is dropped once: O(1) amortized.
        while self.q[0] < t - self.window:
            self.q.popleft()
        return len(self.q)


if __name__ == "__main__":
    p = PingLog()
    assert [p.ping(1), p.ping(100), p.ping(3001), p.ping(3002)] == [1, 2, 3, 3]
    # Same timestamp twice counts twice.
    q = PingLog(10)
    assert [q.ping(5), q.ping(5), q.ping(15), q.ping(16)] == [1, 2, 3, 2]
    # Exact edge: t - window is still inside.
    r = PingLog(10)
    assert [r.ping(0), r.ping(10), r.ping(11)] == [1, 2, 2]
    print("ping opt ok")
```

Test run:

```text
ping opt ok
```

Dry run (window 10): pings 5, 5, 15, 16. Deque after each: `[5]`, `[5,5]`, `[5,5,15]` (5 >= 15-10, kept), `[15,16]` after 5 < 6 is dropped. Answers 1, 2, 3, 2. Matches the test.

Same shape as LC 933 Number of Recent Calls [GUESS]. I checked the title, number and the inclusive window `[t - 3000, t]` in a search result. The pack does not say B14 is this problem.

Follow-up: with many users, keep one deque per user in a dict. For threads, one lock per deque or one lock for the dict. The GIL does not make "append then trim" atomic.

---

## Complexity summary

| Part | Brute force | Better | Space |
|---|---|---|---|
| Edit distance | O(3^(n+m)) | O(n*m) | O(m) |
| Splitting (squared sum) | exponential | O(m*n^2) | O(n) |
| Splitting (LC 2547 shape) | exponential | O(n^2) | O(n) |
| Ping log | O(n) per call | O(1) amortized | O(window) |

## 45-minute plan (any one of the three)

| Minutes | Do |
|---|---|
| 0-5 | Repeat the prompt. Ask the shared questions. Name the pattern. |
| 5-10 | Brute force, with its cost. |
| 10-18 | State what `dp[i]` or the window means. Write the rule in words. |
| 18-32 | Code. |
| 32-40 | Dry run on a small input. Edge cases: empty, one item. |
| 40-45 | Complexity. Follow-ups. |

## Follow-ups (spoken)

- **Edit distance: print the edits.** Keep the full table, then walk back from `dp[n][m]`.
- **Splitting: why not greedy?** Squares reward balance, but a greedy cut can block a better later cut. DP checks all cuts.
- **Ping: out-of-order timestamps?** A deque no longer works. Use a sorted list with bisect, or a heap with lazy delete.

## Common mistakes

- Starting to code before saying what `dp[i][j]` means.
- Wrong base case (`dp[i][0]`).
- Off-by-one on the window edge. Say whether the edge is included.
- Not copying the row in the DP and overwriting values you still need (my code makes a new `cur` row).

## Say it like this

"I do not know the exact problem, so I will name the pattern first. For string DP I define dp of i and j as the cost for the first i and j letters. I write the three cases, set the base cases, and then see I need only the last row. For splitting into pieces I use prefix sums so a piece sum is O(1), and a DP over the end of each piece. For a ping log I keep a queue of recent times and drop old ones from the front. Each time enters and leaves once, so it is O(1) on average."
