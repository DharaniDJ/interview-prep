# F02. OA pattern note: trees, partition DP and array problems

> Source: SDE2 research pack, section 7, item F2, which says only: "Four DSA questions: trees, partition DP and array problems." The pack does not name the problems. So this is a **pattern note**, not one question. Every problem below is a representative of the pattern and is marked [GUESS]. I do not claim any of them was asked.
> LeetCode numbers and titles below were checked against the doocs/leetcode GitHub folder (README_EN files), not against leetcode.com.
> Related lessons: [trees and BST](../lessons/14-trees-and-bst.md), [dynamic programming](../lessons/20-dynamic-programming.md), [arrays and prefix sums](../lessons/04-prefix-sums-and-difference-arrays.md). Related questions: [B11 unnamed OA patterns](B11-unnamed-oa-patterns.md), [F03](F03-distribute-elements-two-arrays-ii.md), [F04](F04-minimum-replacements-to-sort.md). Back to [index](00-index.md).

## 1. The prompt (my words)

This file trains the **shape** of three kinds of OA question. The code solves one representative for two of them.

| Pattern | Representative problem [GUESS] | LC (checked) | Core idea |
|---|---|---|---|
| Trees | Diameter of Binary Tree | 543 | One DFS returns the height. Update the best bent path on the way. |
| Trees | Binary Tree Maximum Path Sum | 124 | Same DFS shape. Return the best downward path, ignore negatives. |
| Partition DP | Split Array Largest Sum | 410 | `dp[parts][i]` = best answer for the first i items in `parts` pieces. Prefix sums for part sums. |
| Partition DP | Palindrome Partitioning II | 132 | `dp[i]` = fewest cuts for the first i letters. Palindrome table for O(1) checks. |
| Array | Distribute Elements Into Two Arrays II | 3072 | See [F03](F03-distribute-elements-two-arrays-ii.md). |
| Array | Minimum Replacements to Sort the Array | 2366 | See [F04](F04-minimum-replacements-to-sort.md). |

Code below, all with a brute force and a random check: tree diameter (543) and an iterative version of it, max path sum (124), split array largest sum (410) as DP and as binary search, and palindrome cuts (132).

**Timed-OA habit from the pack (section 7): write these three lines before you code.**

1. Input: say what the input is (a tree root, or an array and k) and its size limits. If a limit is missing, ask.
2. Rules: say the exact thing you must minimise or maximise, and what counts as one piece or one path.
3. Output: say the type (a number, a list) and what to return when the input is empty.

## 2. What the interviewer tests

- Do you recognise the pattern name quickly (tree DFS that returns one thing and updates another, partition DP, prefix sums)?
- Can you say the DP state in one sentence before writing any code?
- Do you avoid the O(n^2) trap on a skewed tree (calling height again at every node)?
- Do you handle the empty tree and k = 1 or k = n?
- Do you handle negative node values in 124 and build the palindrome table in 132?

## 3. Clarifying questions

| Question | Default answer I assume |
|---|---|
| For trees: is the path counted in nodes or edges? | Edges for diameter (as in 543). I ask, because the answer differs by one. |
| Can the tree be 10^5 deep? | Yes. I mention Python's recursion limit and an iterative version. |
| For partition: must every part be non-empty? | Yes. |
| Are numbers non-negative? | Yes for 410. If negatives exist, binary search on the answer fails and DP stays valid. |
| What are n and k? | Not given in the pack [GUESS]. I assume n up to 1000 so O(k n^2) is fine, and say how I would go faster. |

## 4. Assumptions

- A tree node has `val`, `left`, `right`.
- Diameter counts edges.
- Parts of the array are contiguous and non-empty.

## 5. Brute force

Tree: for every node, compute the left and right heights again from scratch. That is clean but repeats work. Partition: recursion that tries every cut position for the next part.

```python
class Node:
    def __init__(self, val=0, left=None, right=None):
        self.val, self.left, self.right = val, left, right


def diameter_brute(root):
    # Height of a tree, counted in edges. A missing node has height -1.
    def height(n):
        if n is None:
            return -1
        return 1 + max(height(n.left), height(n.right))

    # For every node, the longest path that bends at that node uses its two heights.
    # This calls height() again for every node, so it is O(n^2) on a skewed tree.
    def best(n):
        if n is None:
            return 0
        here = height(n.left) + height(n.right) + 2
        return max(here, best(n.left), best(n.right))

    return best(root)


def split_brute(nums, k):
    # Try every way to cut nums into k parts. Return the smallest "largest part sum".
    def go(start, parts):
        if parts == 1:
            return sum(nums[start:])
        ans = float("inf")
        # The first part is nums[start:cut]. Leave at least parts-1 numbers for the rest.
        for cut in range(start + 1, len(nums) - parts + 2):
            ans = min(ans, max(sum(nums[start:cut]), go(cut, parts - 1)))
        return ans

    return go(0, k)


def max_path_sum_brute(root):
    # Try every pair of nodes (u, v). Add up the nodes on the path between them. Slow but clearly right.
    parent, nodes = {root: None}, [root]
    for n in nodes:
        for c in (n.left, n.right):
            if c is not None:
                parent[c] = n
                nodes.append(c)

    def up(n):
        out = []
        while n is not None:
            out.append(n)
            n = parent[n]
        return out

    best = float("-inf")
    for u in nodes:
        for v in nodes:
            au, av = up(u), up(v)
            common = set(av)
            # The lowest common ancestor is the first node above u that is also above v.
            lca = next(x for x in au if x in common)
            path = set(au[:au.index(lca) + 1]) | set(av[:av.index(lca) + 1])
            best = max(best, sum(x.val for x in path))
    return best


def min_cut_brute(s):
    # Try every palindrome as the first piece, then solve the rest. No memory, so it is exponential.
    def go(i):
        if i == len(s):
            return -1
        return min(1 + go(j) for j in range(i + 1, len(s) + 1) if s[i:j] == s[i:j][::-1])
    return go(0) if s else 0


if __name__ == "__main__":
    t = Node(1, Node(2, Node(4), Node(5)), Node(3))
    assert diameter_brute(t) == 3
    assert diameter_brute(None) == 0
    assert split_brute([7, 2, 5, 10, 8], 2) == 18
    assert split_brute([1, 2, 3, 4, 5], 2) == 9
    assert max_path_sum_brute(Node(-10, Node(9), Node(20, Node(15), Node(7)))) == 42
    assert max_path_sum_brute(Node(-3)) == -3
    assert min_cut_brute("aab") == 1
    assert min_cut_brute("abcba") == 0
    print("brute force: all asserts passed")
```

Test run of the brute force:

```text
brute force: all asserts passed
```

Tree: O(n^2) on a skewed tree (height is O(n) and it runs for n nodes). Partition: about C(n-1, k-1) ways to cut, so exponential.

## 6. Thought process to the better approach

**Trees: the "return one thing, update another" shape.**
1. The longest path in a tree bends at exactly one top node. At that node its length is left height + right height (+2 edges).
2. Heights are needed at every node anyway. So compute them in one post-order DFS.
3. The DFS *returns* the height to the parent. It *updates* a variable `best` as a side effect. That is the whole pattern. 124 uses the same shape, with sums in place of heights.

**Partition DP: name the state first.**
1. State: `dp[j][i]` = the smallest possible largest-part-sum when the first i numbers are split into j parts.
2. Transition: the last part is `nums[c:i]`. Its sum is `prefix[i] - prefix[c]`. The answer for this choice is `max(dp[j-1][c], that sum)`. Take the min over c.
3. Base: `dp[0][0] = 0`. Everything else starts at infinity.
4. Speed-up: binary search the answer. For a cap, walk the array and start a new part when the sum would pass the cap. Count the parts. If the count is at most k, the cap is big enough. It needs non-negative numbers. Code is `split_binary_search`. O(n log S).

**124, max path sum.** Same DFS as 543. The DFS returns the best sum of a path that goes DOWN from this node. Negative branches are clipped to 0 (take nothing). The bent path at a node is `val + left + right`. A tree where every value is negative must return the largest single value, so start `best` at minus infinity, not 0.

**132, palindrome cuts.** First build a table `pal[i][j]` (is `s[i..j]` a palindrome) from short to long. Then `cuts[j]` = the best over all palindromes `s[i..j]` of `cuts[i-1] + 1`. If the whole prefix is a palindrome, cuts is 0.

**Deep trees.** `diameter_iter` does the same post-order with our own stack, so 100000 nodes in a line is safe.

**Arrays:** ask if prefix sums, sorting, two pointers or a Fenwick tree fits. F03 and F04 are examples.

## 7. Optimal solution (Python 3.12)

One script with five functions plus the iterative diameter. Each is checked against a brute force on random inputs in the test block.

```python
import random


class Node:
    def __init__(self, val=0, left=None, right=None):
        self.val, self.left, self.right = val, left, right


def diameter(root):
    best = 0

    # One pass: return the height of this subtree and update the best bent path on the way.
    def height(n):
        nonlocal best
        if n is None:
            return -1
        lh, rh = height(n.left), height(n.right)
        # The path that bends at n has lh + rh + 2 edges.
        best = max(best, lh + rh + 2)
        return 1 + max(lh, rh)

    height(root)
    return best


def diameter_iter(root):
    # Same answer without recursion, so a chain of 10^5 nodes is safe. Post-order with our own stack.
    if root is None:
        return 0
    height = {}
    best = 0
    stack = [(root, False)]
    while stack:
        n, done = stack.pop()
        if not done:
            # Visit this node again after its children are finished.
            stack.append((n, True))
            for c in (n.left, n.right):
                if c is not None:
                    stack.append((c, False))
        else:
            lh = height[n.left] if n.left is not None else -1
            rh = height[n.right] if n.right is not None else -1
            best = max(best, lh + rh + 2)
            height[n] = 1 + max(lh, rh)
    return best


def max_path_sum(root):
    # LC 124 shape. A path goes up to one top node and down both sides. Values can be negative.
    best = float("-inf")

    # Return the best sum of a path that starts at n and goes DOWN. Update best with the bent path at n.
    def down(n):
        nonlocal best
        if n is None:
            return 0
        # A negative branch is worse than taking nothing, so clip it to 0.
        left = max(0, down(n.left))
        right = max(0, down(n.right))
        best = max(best, n.val + left + right)
        return n.val + max(left, right)

    down(root)
    return best


def split_min_largest(nums, k):
    n = len(nums)
    # prefix[i] = sum of the first i numbers, so any part sum is one subtraction.
    prefix = [0]
    for v in nums:
        prefix.append(prefix[-1] + v)
    INF = float("inf")
    # dp[j][i] = smallest possible "largest part" when the first i numbers go into j parts.
    dp = [[INF] * (n + 1) for _ in range(k + 1)]
    dp[0][0] = 0
    for j in range(1, k + 1):
        for i in range(j, n + 1):
            # The last part is nums[c:i]. Try every start c.
            for c in range(j - 1, i):
                dp[j][i] = min(dp[j][i], max(dp[j - 1][c], prefix[i] - prefix[c]))
    return dp[k][n]


def split_binary_search(nums, k):
    # Needs non-negative numbers. Binary search the answer: the smallest cap such that k parts are enough.
    def parts_needed(cap):
        parts, cur = 1, 0
        for v in nums:
            # Start a new part when adding v would pass the cap.
            if cur + v > cap:
                parts += 1
                cur = v
            else:
                cur += v
        return parts

    lo, hi = max(nums), sum(nums)
    while lo < hi:
        mid = (lo + hi) // 2
        # Fewer parts than k is fine: we can always cut a part further without raising the largest sum.
        if parts_needed(mid) <= k:
            hi = mid
        else:
            lo = mid + 1
    return lo


def min_cut(s):
    # LC 132 shape: fewest cuts so every piece is a palindrome.
    n = len(s)
    # pal[i][j] is True when s[i..j] is a palindrome. Built from short to long.
    pal = [[False] * n for _ in range(n)]
    for i in range(n - 1, -1, -1):
        for j in range(i, n):
            # Same ends, and the inside is a palindrome (or has fewer than 2 letters).
            if s[i] == s[j] and (j - i < 2 or pal[i + 1][j - 1]):
                pal[i][j] = True
    # cuts[j] = fewest cuts for the first j+1 letters.
    cuts = [0] * n
    for j in range(n):
        if pal[0][j]:
            cuts[j] = 0
            continue
        # The last piece is s[i..j]. One more cut than the best for the part before it.
        cuts[j] = min(cuts[i - 1] + 1 for i in range(1, j + 1) if pal[i][j])
    return cuts[n - 1] if n else 0


def _slow_split(nums, k):
    def go(start, parts):
        if parts == 1:
            return sum(nums[start:])
        return min(max(sum(nums[start:c]), go(c, parts - 1))
                   for c in range(start + 1, len(nums) - parts + 2))
    return go(0, k)


def _slow_path_sum(root):
    # Brute force: list every node, then try every pair and add up the nodes on the path between them.
    parent, nodes = {root: None}, [root]
    for n in nodes:
        for c in (n.left, n.right):
            if c is not None:
                parent[c] = n
                nodes.append(c)

    def up(n):
        out = []
        while n is not None:
            out.append(n)
            n = parent[n]
        return out

    best = float("-inf")
    for u in nodes:
        for v in nodes:
            au, av = up(u), up(v)
            common = set(av)
            # Lowest common ancestor = first node going up from u that is also above v.
            lca = next(x for x in au if x in common)
            path = set(au[:au.index(lca) + 1]) | set(av[:av.index(lca) + 1])
            best = max(best, sum(x.val for x in path))
    return best


def _slow_cut(s):
    # Brute force: try every first piece that is a palindrome, no memory.
    def go(i):
        if i == len(s):
            return -1
        return min(1 + go(j) for j in range(i + 1, len(s) + 1) if s[i:j] == s[i:j][::-1])
    return go(0) if s else 0


def _rand_tree(n, lo, hi):
    # Build a random tree with n nodes by attaching each new node to a free child slot.
    root = Node(random.randint(lo, hi))
    slots = [(root, "left"), (root, "right")]
    for _ in range(n - 1):
        parent, side = slots.pop(random.randrange(len(slots)))
        child = Node(random.randint(lo, hi))
        setattr(parent, side, child)
        slots += [(child, "left"), (child, "right")]
    return root


if __name__ == "__main__":
    # Tree pattern (543).
    t = Node(1, Node(2, Node(4), Node(5)), Node(3))
    assert diameter(t) == 3
    assert diameter(None) == 0
    assert diameter(Node(1)) == 0
    assert diameter_iter(t) == 3 and diameter_iter(None) == 0
    chain = Node(0)
    cur = chain
    for _ in range(500):
        cur.left = Node(0)
        cur = cur.left
    assert diameter(chain) == 500
    # The iterative version handles a chain of 100000 nodes. The recursive one would hit the recursion limit.
    long_chain = Node(0)
    cur = long_chain
    for _ in range(100_000):
        cur.left = Node(0)
        cur = cur.left
    assert diameter_iter(long_chain) == 100_000
    random.seed(2)
    for _ in range(300):
        tr = _rand_tree(random.randint(1, 30), 0, 0)
        assert diameter(tr) == diameter_iter(tr)
    # Max path sum (124): negatives are the trap.
    assert max_path_sum(Node(-3)) == -3
    assert max_path_sum(Node(1, Node(2), Node(3))) == 6
    assert max_path_sum(Node(-10, Node(9), Node(20, Node(15), Node(7)))) == 42
    assert max_path_sum(Node(-1, Node(-2), Node(-3))) == -1
    for _ in range(300):
        tr = _rand_tree(random.randint(1, 12), -9, 9)
        assert max_path_sum(tr) == _slow_path_sum(tr)
    # Partition DP (410).
    assert split_min_largest([7, 2, 5, 10, 8], 2) == 18
    assert split_min_largest([1, 2, 3, 4, 5], 2) == 9
    assert split_min_largest([5], 1) == 5
    assert split_min_largest([1, 1, 1, 1], 4) == 1
    assert split_binary_search([7, 2, 5, 10, 8], 2) == 18
    assert split_binary_search([0, 0, 0], 2) == 0
    for _ in range(200):
        n = random.randint(1, 8)
        k = random.randint(1, n)
        arr = [random.randint(0, 9) for _ in range(n)]
        want = _slow_split(arr, k)
        assert split_min_largest(arr, k) == want, (arr, k)
        assert split_binary_search(arr, k) == want, (arr, k)
    # Palindrome cuts (132).
    assert min_cut("aab") == 1
    assert min_cut("a") == 0
    assert min_cut("ab") == 1
    assert min_cut("aaaa") == 0
    assert min_cut("") == 0
    assert min_cut("abcba") == 0
    for _ in range(300):
        s = "".join(random.choice("abc") for _ in range(random.randint(0, 9)))
        assert min_cut(s) == _slow_cut(s), s
    print("edge cases ok; every function matches its brute force on random inputs")
    print("diameter(sample tree) =", diameter(t), "| iterative on a 100000-node chain =", diameter_iter(long_chain))
    print("max_path_sum([-10, 9, 20, 15, 7] tree) =", max_path_sum(Node(-10, Node(9), Node(20, Node(15), Node(7)))))
    print("split_min_largest([7,2,5,10,8], 2) =", split_min_largest([7, 2, 5, 10, 8], 2),
          "| binary search version =", split_binary_search([7, 2, 5, 10, 8], 2))
    print("min_cut('aab') =", min_cut("aab"))
```

## 8. Dry run on a small input

Tree `1 -> (2 -> (4, 5)), 3`:

```text
height(4) = 0, height(5) = 0     best = max(0, 0+0+2) = 2 at node 2
height(2) = 1
height(3) = 0
at node 1: left = 1, right = 0   best = max(2, 1+0+2) = 3
answer 3 edges (4 -> 2 -> 1 -> 3)
```

124 on `-10 -> (9, 20 -> (15, 7))`:

```text
down(9) = 9      down(15) = 15      down(7) = 7
at node 20: left 15, right 7, best = 20+15+7 = 42, returns 20+15 = 35
at node -10: left 9, right 35, bent path = -10+9+35 = 34 (less than 42)
answer 42
```

132 on `aab`:

```text
pal: a, a, b, aa are palindromes. aab and ab are not.
cuts[0] = 0 (a)    cuts[1] = 0 (aa)
cuts[2]: last piece b -> cuts[1] + 1 = 1 ; last piece ab is not a palindrome
answer 1  (aa | b)
```

Split `[7,2,5,10,8]` into k = 2:

```text
prefix = [0,7,9,14,24,32]
dp[1][i] = prefix[i]  -> 7, 9, 14, 24, 32
dp[2][5]: try last part start c = 1..4
  c=3 -> max(dp[1][3]=14, 32-14=18) = 18
  c=4 -> max(dp[1][4]=24, 8) = 24
  c=2 -> max(9, 23) = 23
best = 18  (parts [7,2,5] and [10,8])
```

## 9. Tests with edge cases

- Empty tree: 0. Single node: 0.
- A chain of 500 nodes: diameter 500 in one visit per node. A chain of 100000 nodes works with `diameter_iter`.
- 124: one node, all-negative tree (answer is the largest single value), and 300 random trees with values -9..9 against the pair-of-nodes brute force.
- 132: empty string, one letter, `aab`, a string that is already a palindrome, and 300 random strings against the no-memory brute force.
- 410: `split_binary_search` equals the DP and the brute force on 200 random cases (zeros included).
- k = 1: the answer is the total sum.
- k = n: the answer is the largest single number.
- 200 random small arrays: DP equals the exhaustive cut search.

Test run (real output of the code above):

```text
edge cases ok; every function matches its brute force on random inputs
diameter(sample tree) = 3 | iterative on a 100000-node chain = 100000
max_path_sum([-10, 9, 20, 15, 7] tree) = 42
split_min_largest([7,2,5,10,8], 2) = 18 | binary search version = 18
min_cut('aab') = 1
```

## 10. Complexity

|  | Brute force | Optimal |
|---|---|---|
| Time | Tree O(n^2). Split exponential. | Tree O(n). Split DP O(k n^2). Split binary search O(n log S). Cuts O(n^2). |
| Space | Tree O(h). Split O(n) stack. | Tree O(h). Split O(k n). |

h is the tree height (`diameter_iter` uses O(n) memory for its stack and height table). S is the sum of the numbers. 132 uses O(n^2) memory for the palindrome table.

## 11. The 45-minute round, minute by minute

| Minutes | What I do |
|---|---|
| 0-5 | Read the statement. Write the three summary lines. Name the pattern. |
| 5-10 | Brute force in words. Say the cost. |
| 10-18 | State the DP or the DFS return value in one sentence. Confirm with the interviewer. |
| 18-30 | Code. Keep names short and the comment above each step. |
| 30-38 | Dry run on the sample. Run edge cases. |
| 38-45 | Complexity and follow-ups. Timing for a real OA: about 20 minutes per problem. This comes from pack item F3 (75 to 90 minutes for four problems). Item F2 gives no time, so I borrow the F3 number [GUESS]. |

## 12. Follow-ups with spoken answers

**The tree has 10^5 nodes in a line. Your recursion crashes. What now?**

Python's default limit is about 1000 frames. I would do an iterative post-order with my own stack. It is `diameter_iter` in the code above, and I tested it on a chain of 100000 nodes. Raising the limit also works but can crash the process.

**Can 410 go faster than O(k n^2)?**

Yes. Binary search the largest-part limit. It is `split_binary_search` in the code above. It is O(n log S) and needs non-negative numbers. If a part count is below k for some cap, we can still cut further without raising the largest sum, so `<= k` is the right test.

**How is 124 different from 543?**

Same DFS, and now both are in the code. In 124 the DFS returns the best downward path sum, with negatives clipped to zero. The bent path sum is left + right + node value. I update the global best with that, and I start it at minus infinity so an all-negative tree still works.

## 13. Common mistakes

- Calling `height` inside `best` for every node (O(n^2)).
- Counting nodes when the answer wants edges, or the reverse.
- Starting the partition loop at the wrong index so a part is empty.
- Using `0` as the infinity value in the DP table.
- Writing code before saying the DP state.
- 124: starting `best` at 0 (an all-negative tree then returns 0, which is wrong).
- 132: checking palindromes with slicing inside the DP loop (O(n^3)) instead of building the table once.

## 14. Say it like this

> I first name the pattern. This is a tree DFS that returns the height and updates a best answer on the side.
> The brute force asks for the height again at each node. That is O(n squared) on a long chain.
> The better way does it in one post-order pass. At each node the longest path through it is left height plus right height plus two edges.
> For the partition problem I say the state first: dp of j and i is the smallest largest-part when the first i numbers go into j parts.
> The last part starts at c. Its sum comes from prefix sums. I take the max with the earlier state, then the min over c.
> That is O(k n squared). If the numbers are not negative, binary search on the answer makes it O(n log S).
> I want to be clear: I do not know which four problems the OA used. These are the shapes I practise.
