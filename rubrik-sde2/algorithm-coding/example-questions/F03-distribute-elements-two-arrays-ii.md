# F03. Distribute Elements Into Two Arrays II (LC 3072)

> Source: SDE2 research pack, section 7, item F3 (campus set; "named problems include LC 3072 and LC 2366"). I checked the number and title against the doocs/leetcode GitHub README_EN for 3072: "3072. Distribute Elements Into Two Arrays II", Hard, constraints 3 <= n <= 10^5 and 1 <= nums[i] <= 10^9. I did not open leetcode.com.
> Related lessons: [Fenwick tree](../lessons/22-segment-tree-and-fenwick-tree.md), [hash tables](../lessons/05-hash-tables-and-hash-functions.md). Back to [index](00-index.md).

## 1. The prompt (my words)

You get an array `nums` (1-indexed). Build two arrays `arr1` and `arr2`. The first number goes to `arr1`, the second to `arr2`. For each next number `x`, count how many numbers in each array are **strictly greater** than `x`. Put `x` in the array with the higher count. If the counts tie, use the shorter array. If still tied, use `arr1`. Return `arr1` followed by `arr2`.

Example: `[2,1,3,3]` gives `[2,3,1,3]`.

**Timed-OA habit from the pack (section 7): write these three lines before you code.**

1. Input: `nums`, 3 <= n <= 10^5, values up to 10^9.
2. Rule: for each x from the third on, compare greater-counts of arr1 and arr2; tie -> shorter array; tie -> arr1.
3. Output: arr1 followed by arr2 as one list.

## 2. What the interviewer tests

- Do you see that each step needs a fast "count greater than x" query on a growing set?
- Can you pick a Fenwick tree (BIT) or a sorted structure, and say why?
- Do you compress the values (10^9) into ranks?
- Do you keep the tie rules in the right order?

## 3. Clarifying questions

| Question | Default answer I assume |
|---|---|
| Do I return the concatenation or both arrays? | The concatenation `arr1 + arr2`. |
| Are values distinct? | No. Equal values are not "greater", so they do not count. |
| Is n at least 3? | Yes (checked constraint). |
| Are values positive up to 10^9? | Yes (checked constraint). So I compress them. |

## 4. Assumptions

- Python lists and ints. Fenwick tree is mine, no libraries.
- The input list is not changed.

## 5. Brute force

Follow the rules directly. For each x, scan both arrays to count greater values.

```python
def distribute_brute(nums):
    # Follow the rules literally. arr1 and arr2 are plain lists.
    arr1, arr2 = [nums[0]], [nums[1]]
    for x in nums[2:]:
        # Count elements strictly greater than x by scanning both lists.
        g1 = sum(1 for v in arr1 if v > x)
        g2 = sum(1 for v in arr2 if v > x)
        # Rule order: more greater elements, then shorter list, then arr1.
        if g1 > g2 or (g1 == g2 and len(arr1) <= len(arr2)):
            arr1.append(x)
        else:
            arr2.append(x)
    return arr1 + arr2


if __name__ == "__main__":
    assert distribute_brute([2, 1, 3, 3]) == [2, 3, 1, 3]
    assert distribute_brute([5, 14, 3, 1, 2]) == [5, 3, 1, 2, 14]
    assert distribute_brute([3, 3, 3, 3]) == [3, 3, 3, 3]
    print("brute force: all asserts passed")
```

Test run of the brute force:

```text
brute force: all asserts passed
```

Time: O(n^2), because each step scans up to n numbers. At n = 10^5 that is about 10^10 steps, too slow. Space: O(n).

## 6. Thought process to the better approach

1. The slow part is "how many numbers in this array are greater than x?" It is asked 2n times on arrays that only grow.
2. That is a counting query over a set that gets one insert at a time. A Fenwick tree does insert and prefix count in O(log n).
3. Values reach 10^9, so a tree of that size is too big. Sort the distinct values and give each a rank 1..m. Order is kept, so "greater" still works on ranks.
4. Keep one Fenwick tree per array. `greater = size of array - count of values with rank <= r`.
5. Apply the tie rules in order, then add the rank to the chosen tree.
Real-life picture: two classrooms. For each new student with height x, you ask each class "how many are taller?" The tree is a quick tally by height bucket.

## 7. Optimal solution (Python 3.12)

Fenwick tree with rank compression. The test block cross-checks 500 random arrays against the brute force and times n = 100000.

```python
import random
import time


class Fenwick:
    # Fenwick tree (BIT): point add, prefix sum, both O(log n).
    def __init__(self, n):
        self.n = n
        self.t = [0] * (n + 1)

    def add(self, i):
        # i is 1-based.
        while i <= self.n:
            self.t[i] += 1
            i += i & -i

    def prefix(self, i):
        # How many added values have rank <= i.
        s = 0
        while i > 0:
            s += self.t[i]
            i -= i & -i
        return s


def distribute(nums):
    # Compress values to ranks 1..m so the BIT stays small even if values reach 10^9.
    rank = {v: i + 1 for i, v in enumerate(sorted(set(nums)))}
    m = len(rank)
    b1, b2 = Fenwick(m), Fenwick(m)
    arr1, arr2 = [nums[0]], [nums[1]]
    b1.add(rank[nums[0]])
    b2.add(rank[nums[1]])
    for x in nums[2:]:
        r = rank[x]
        # greater = (size of array) - (count of values <= x).
        g1 = len(arr1) - b1.prefix(r)
        g2 = len(arr2) - b2.prefix(r)
        # Same rule order as the prompt: greater count, then shorter list, then arr1.
        if g1 > g2 or (g1 == g2 and len(arr1) <= len(arr2)):
            arr1.append(x)
            b1.add(r)
        else:
            arr2.append(x)
            b2.add(r)
    return arr1 + arr2


def _slow(nums):
    # Brute force copy, only for cross-checking.
    a, b = [nums[0]], [nums[1]]
    for x in nums[2:]:
        g1 = sum(v > x for v in a)
        g2 = sum(v > x for v in b)
        if g1 > g2 or (g1 == g2 and len(a) <= len(b)):
            a.append(x)
        else:
            b.append(x)
    return a + b


if __name__ == "__main__":
    # Examples from the problem statement.
    assert distribute([2, 1, 3, 3]) == [2, 3, 1, 3]
    assert distribute([5, 14, 3, 1, 2]) == [5, 3, 1, 2, 14]
    # Edge: minimum length 3, all equal, strictly decreasing, strictly increasing.
    assert distribute([1, 2, 3]) == _slow([1, 2, 3])
    assert distribute([7] * 6) == [7] * 6
    assert distribute([9, 8, 7, 6, 5]) == _slow([9, 8, 7, 6, 5])
    assert distribute([1, 2, 3, 4, 5]) == _slow([1, 2, 3, 4, 5])
    # Big values must still work after compression.
    assert distribute([10**9, 1, 10**9, 1, 5]) == _slow([10**9, 1, 10**9, 1, 5])
    # Random cross-check against the brute force.
    random.seed(7)
    for _ in range(500):
        n = random.randint(3, 40)
        arr = [random.randint(1, 12) for _ in range(n)]
        assert distribute(arr) == _slow(arr), arr
    print("edge cases ok; 500 random arrays match brute force")
    print("distribute([2,1,3,3]) =", distribute([2, 1, 3, 3]))
    print("distribute([5,14,3,1,2]) =", distribute([5, 14, 3, 1, 2]))
    # Speed check at the real limit n = 10^5.
    big = [random.randint(1, 10**9) for _ in range(10**5)]
    t0 = time.monotonic()
    out = distribute(big)
    print(f"n=100000 finished, length {len(out)}, {time.monotonic() - t0:.2f}s")
    assert len(out) == len(big)
```

## 8. Dry run on a small input

`nums = [2,1,3,3]`. Ranks: 1->1, 2->2, 3->3.

```text
start: arr1=[2], arr2=[1]
x=3 (rank 3): greater in arr1 = 1 - count(rank<=3)=1 -> 0 ; arr2 -> 0
   tie on count, lengths 1 and 1 -> equal, so arr1 -> arr1=[2,3]
x=3: greater both 0. arr1 has 2, arr2 has 1 -> shorter is arr2 -> arr2=[1,3]
result = [2,3,1,3]
```

## 9. Tests with edge cases

- The two examples from the statement.
- n = 3 (smallest).
- All equal values: nothing is strictly greater, so only the length rule works.
- Strictly increasing and strictly decreasing input.
- Values at 10^9 (needs compression).
- 500 random arrays equal the brute force.
- n = 10^5 finishes in well under a second (time in the output).

Test run (real output of the code above):

```text
edge cases ok; 500 random arrays match brute force
distribute([2,1,3,3]) = [2, 3, 1, 3]
distribute([5,14,3,1,2]) = [5, 3, 1, 2, 14]
n=100000 finished, length 100000, 0.25s
```

## 10. Complexity

|  | Brute force | Optimal |
|---|---|---|
| Time | O(n^2) | O(n log n) |
| Space | O(n) | O(n) |

The sort for ranks is O(n log n). Each step does two prefix queries and one update, all O(log n). The n = 100000 run in the test finishes in a fraction of a second on my laptop; your time will differ, so trust the asserts, not the number.

## 11. The 45-minute round, minute by minute

| Minutes | What I do |
|---|---|
| 0-5 | Read. Write the three summary lines. Ask about equal values. |
| 5-9 | Say the O(n^2) simulation and why it is too slow. |
| 9-17 | Explain Fenwick tree, compression, and the greater formula. |
| 17-30 | Code the Fenwick class and the main loop. |
| 30-38 | Dry run the example. Run the edge cases. |
| 38-45 | Follow-ups. |

## 12. Follow-ups with spoken answers

**Why not a sorted list with bisect?**

`bisect` finds the position in O(log n), but `insort` shifts items, so insert is O(n). In practice it is fast for 10^5, but the tree is O(log n) in theory. I would mention both.

**Could a segment tree do it?**

Yes. It also counts a range in O(log n). The Fenwick tree is shorter to write for prefix counts only.

**What if values can be negative or floats?**

Rank compression still works. It only needs the values to be comparable and sortable. I sort the distinct values and use their positions. Nothing else changes.

**Can you do it without a Fenwick tree?**

Yes. Keep each array also as a sorted list. Use `bisect.bisect_right` to count the greater ones, and `bisect.insort` to insert. Insert shifts items, so it is O(n) per step, but the shift is a fast memory move in C. I would measure at n = 100000 before I trust it. A `SortedList` from a library is not allowed in an interview, so I would not use it.

**What if values arrive online and I cannot sort them first?**

Then I cannot compress ahead of time. I would use a balanced tree, or a dynamic segment tree over the value range. [GUESS: I would say this and ask the interviewer.]

## 13. Common mistakes

- Counting values >= x instead of strictly greater.
- Using the full value range 10^9 as the tree size.
- Checking the tie rules in the wrong order.
- Starting the Fenwick index at 0 (it must start at 1).
- Adding the first two numbers to the arrays but not to the trees.

## 14. Say it like this

> The statement is a simulation. The only hard part is counting how many numbers in an array are bigger than x.
> A plain scan gives O(n squared). For n up to 100 thousand, that is too slow.
> I use a Fenwick tree. It supports one insert and one prefix count, both in log n.
> The values go up to a billion, so I sort the distinct values and replace each by its rank.
> For each array I keep a tree. Greater than x equals the array size minus the count with rank at most x.
> I follow the tie rules in order: more greater numbers, then the shorter array, then arr1.
> Total time is O(n log n). Space is O(n). I checked it against the plain simulation on 500 random arrays.
