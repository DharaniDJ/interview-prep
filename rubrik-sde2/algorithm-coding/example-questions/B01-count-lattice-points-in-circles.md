# B01: Count lattice points inside circles (stricter limits)

Source: pack question bank B1: "LC 2249 Count Lattice Points Inside a Circle, strict limits: up to 1e3 circles, coordinates to 1e5." Pack difficulty: Medium (matched by counting: the pack prints 17 ratings for B2 to B18, so the order is reliable). Not a secondary source.
Back to the [questions index](00-index.md). Related: [03-arrays-strings-two-pointers-sliding-window](../lessons/03-arrays-strings-two-pointers-sliding-window.md), [21-greedy-intervals-and-line-sweep](../lessons/21-greedy-intervals-and-line-sweep.md), [B16-interval-merge-line-sweep](B16-interval-merge-line-sweep.md).

## 1. The prompt in my own words

You get circles `(x, y, r)`. Count the integer points `(px, py)` that are inside at least one circle. A point on the edge counts. A point in two circles counts once.

The pack says the public problem (LC 2249) is the base, but the interview version has **stricter limits**: up to 1,000 circles and coordinates up to 100,000.

## 2. What the interviewer tests

- Do you see that the small-limit solution (scan every point of a grid) breaks at 1e5?
- Do you change the loop to run over columns and use `isqrt`, not over points?
- Do you handle overlap by merging intervals, not by a set of points?
- Can you say honestly where the new solution is still slow?

## 3. Clarifying questions, with default answers

| Question | Default answer |
|---|---|
| Is the edge inside? | Yes (`dx² + dy² <= r²`). |
| Max radius? | Not given. I assume `r <= 1e5` and the circle stays at non-negative coordinates (as in the public problem, where `r <= min(x, y)`) [GUESS]. Ask. |
| Can circles repeat or sit inside each other? | Yes. |
| Answer size? | Up to about 3e10. Python ints are fine. In Java it would need `long`. |
| Time limit? | Ask. I plan for a few seconds. |

## 4. Assumptions

- Integer inputs. `r >= 0`.
- 1e5 is the limit for each of `x`, `y` and, by my assumption, `r`.
- Python 3.12 (`math.isqrt` is exact for big ints).

## 5. Brute force, with code and cost

Take the bounding box of all circles. For each integer point in the box, test each circle until one contains it. Cost: `W × H × n`. In the public problem the box is at most about 200 × 200 and `n <= 200`, so it works. With 1e5 coordinates the box has 1e10 points. Impossible. It is `brute` in the code below, and I use it only to check the faster code.

## 6. Thought process to the better approach

How the stricter limits change the approach:

| | Public limits | Strict limits |
|---|---|---|
| Points to test | about 3e4 per circle | up to 3e10 per circle |
| Loop over | points | **columns** (one x at a time) |
| Test a point | `dx² + dy² <= r²` | not used. Work out the y-range directly |

Idea: fix one column `px`. Each circle covers a **contiguous range** of y in that column: from `y - h` to `y + h`, where `h = isqrt(r² - (px - x)²)`. So each column becomes a 1-D problem: "total length of the union of some intervals". That is merge-intervals ([B07](B07-overlapping-intervals-memory.md), [B16](B16-interval-merge-line-sweep.md)).

Steps:

1. Remove circles that are fully inside another circle. A circle `(x, y, r)` is inside `(X, Y, R)` when the centre distance plus `r` is at most `R`. In integers: `dist² <= (R - r)²`. This is O(n²) = 1e6 steps for n = 1000.
2. Sort the circles by their left edge `x - r`.
3. Sweep `px` from the smallest left edge to the largest right edge. Keep an "active" list of circles whose x-range contains `px`.
4. For each column, make one interval per active circle, sort, merge, add the lengths (`hi - lo + 1`).

Cost: `C` columns (at most about 2e5 for one big circle) times `a log a`, where `a` is the number of active circles in that column.

Honest limit: if 1,000 big, overlapping circles all stay active for many columns, then `a` is large and the cost is about 1e8 interval operations. That is slow in plain Python. I timed it (table in section 9). The worst case I could build took about 12 s. If the interviewer's time limit is short, the fix is to drop hidden circles per column with an envelope, or to use numpy. I would say this out loud and ask for the real radius limit.

## 7. Optimal Python code

```python
import random
import time
from math import isqrt


# Brute force: test every integer point inside the bounding box of all circles against every circle.
# Time O(W * H * n). Fine for the public limits, impossible for coordinates up to 1e5.
def brute(circles):
    if not circles:
        return 0
    x0 = min(x - r for x, y, r in circles)
    x1 = max(x + r for x, y, r in circles)
    y0 = min(y - r for x, y, r in circles)
    y1 = max(y + r for x, y, r in circles)
    count = 0
    for px in range(x0, x1 + 1):
        for py in range(y0, y1 + 1):
            for x, y, r in circles:
                if (px - x) ** 2 + (py - y) ** 2 <= r * r:
                    count += 1
                    break
    return count


# Drop a circle that sits fully inside another one. Equal circles: keep one.
def prune(circles):
    circles = sorted(set(circles), key=lambda c: -c[2])
    kept = []
    for x, y, r in circles:
        inside = False
        for kx, ky, kr in kept:
            # circle (x,y,r) is inside (kx,ky,kr) when dist + r <= kr, so dist^2 <= (kr - r)^2
            if (x - kx) ** 2 + (y - ky) ** 2 <= (kr - r) ** 2:
                inside = True
                break
        if not inside:
            kept.append((x, y, r))
    return kept


# Column sweep: for each integer x, every active circle gives one y-interval; merge them and add lengths.
# Time O(C * a log a) where C = number of columns touched and a = active circles per column.
def count_lattice(circles):
    circles = prune(circles)
    if not circles:
        return 0
    # circles sorted by left edge, so we can add them to the active list when their column starts
    order = sorted(circles, key=lambda c: c[0] - c[2])
    x_start = order[0][0] - order[0][2]
    x_end = max(x + r for x, y, r in circles)
    active = []
    nxt = 0
    total = 0
    for px in range(x_start, x_end + 1):
        while nxt < len(order) and order[nxt][0] - order[nxt][2] <= px:
            active.append(order[nxt])
            nxt += 1
        # remove circles whose right edge is left of this column
        active = [c for c in active if c[0] + c[2] >= px]
        spans = []
        for x, y, r in active:
            h = isqrt(r * r - (px - x) ** 2)
            spans.append((y - h, y + h))
        # a gap between two groups of circles leaves this column empty
        if not spans:
            continue
        spans.sort()
        cur_lo, cur_hi = spans[0]
        for lo, hi in spans[1:]:
            if lo <= cur_hi + 1:
                if hi > cur_hi:
                    cur_hi = hi
            else:
                total += cur_hi - cur_lo + 1
                cur_lo, cur_hi = lo, hi
        total += cur_hi - cur_lo + 1
    return total


if __name__ == "__main__":
    # one circle at (2,2) radius 1: centre plus 4 neighbours
    assert count_lattice([(2, 2, 1)]) == 5
    # two overlapping circles: shared points are counted once
    assert count_lattice([(2, 2, 2), (3, 4, 1)]) == brute([(2, 2, 2), (3, 4, 1)]) == 16
    # radius 0 is one point
    assert count_lattice([(5, 5, 0)]) == 1
    # duplicate circles and a circle inside another
    assert count_lattice([(5, 5, 3), (5, 5, 3), (5, 5, 1)]) == brute([(5, 5, 3)]) == 29
    # empty input
    assert count_lattice([]) == 0
    # random small cases against brute force
    rnd = random.Random(1)
    for _ in range(300):
        n = rnd.randint(1, 6)
        cs = []
        for _ in range(n):
            r = rnd.randint(0, 6)
            cs.append((rnd.randint(r, 15), rnd.randint(r, 15), r))
        assert count_lattice(cs) == brute(cs), cs
    # stricter limits: 1000 circles, coordinates up to 1e5, radius up to 300 (assumed)
    rnd = random.Random(2)
    big = []
    for _ in range(1000):
        r = rnd.randint(1, 300)
        big.append((rnd.randint(r, 100000), rnd.randint(r, 100000), r))
    t = time.monotonic()
    res = count_lattice(big)
    print("1000 circles, coords to 1e5, r<=300: points =", res, "in %.2fs" % (time.monotonic() - t))
    # one huge circle: radius 1e5 centred at (1e5,1e5); cost is about 2e5 columns
    t = time.monotonic()
    res2 = count_lattice([(100000, 100000, 100000)])
    print("one circle r=1e5: points =", res2, "in %.2fs" % (time.monotonic() - t))
    # slow case from review: 1000 equal-size circles near r=20000, centres up to 1e5. This is a timing number, not an assert.
    rnd = random.Random(4)
    slow = [(rnd.randint(20000, 80000), rnd.randint(20000, 80000), 20000) for _ in range(1000)]
    kept = len(prune(slow))
    t = time.monotonic()
    res3 = count_lattice(slow)
    print("1000 circles r=20000: kept", kept, "points =", res3, "in %.1fs (timing only)" % (time.monotonic() - t))
    print("all asserts passed")
```

## 8. Dry run on a small input

Circles: `(2, 2, 2)` and `(3, 4, 1)`. Expected count: 16 (the test asserts this against brute force).

Neither circle is inside the other (distance² = 5 > (2-1)² = 1). Columns from `px = 0` to `px = 4`.

| px | Circle A (2,2,2): h | A interval | Circle B (3,4,1): h | B interval | Merged length |
|---|---|---|---|---|---|
| 0 | isqrt(4-4)=0 | [2,2] | not active | | 1 |
| 1 | isqrt(4-1)=1 | [1,3] | not active | | 3 |
| 2 | isqrt(4-0)=2 | [0,4] | isqrt(1-1)=0 at x=2: [4,4] | [4,4] | 5 (B is inside A's range, merged) |
| 3 | isqrt(4-1)=1 | [1,3] | isqrt(1-0)=1 | [3,5] | [1,5] = 5 |
| 4 | isqrt(4-4)=0 | [2,2] | isqrt(1-1)=0 | [4,4] | 1 + 1 = 2 |

Sum: 1 + 3 + 5 + 5 + 2 = 16. At `px = 4` the two spans [2,2] and [4,4] are not touching (3 is missing), so they stay two spans. The `lo <= cur_hi + 1` test merges spans that touch, such as [1,3] and [4,5], which is right for integers.

## 9. Tests and edge cases

One circle (5 points), overlap counted once, radius 0, duplicates and a circle inside another, an empty list, 300 random small cases against brute force, then three stricter-limit runs (the last one is the slow 1,000-circle case, radius 20,000).

### Test run

```text
$ python3 b01.py
1000 circles, coords to 1e5, r<=300: points = 93269657 in 0.17s
one circle r=1e5: points = 31415925457 in 0.08s
1000 circles r=20000: kept 1000 points = 9413639581 in 14.8s (timing only)
all asserts passed
(exit code 0)
```

Timing of `count_lattice` on this Mac (1,000 circles, centres in 0..1e5, Python 3.12). The first three rows are the review's measurements (RV-7). The last row is in the script above and in the pasted run.

| Circles | Kept after prune | Time |
|---|---|---|
| radius 500 to 1,000 | 998 | 0.5 s |
| radius 2,500 to 5,000 | 874 | 1.8 s |
| radius 10,000 to 20,000 | 431 | 5.8 s |
| radius 25,000 to 50,000 | 224 | 6.6 s |
| radius 50,000 to 100,000 | 145 | 8.5 s |
| equal radius about 20,000, none nested (worst I found) | 1,000 | about 12 s (11.8 s and 13.4 s in two of my runs) |

So Python fits when the limit is 15 s or more. It does not fit a 1 to 2 s limit. In C++ or Java the same method is under 1 s [GUESS: not run]. These are timing numbers, not asserts.

## 10. Complexity

| | Time | Space |
|---|---|---|
| Brute force | O(W·H·n) | O(1) |
| Prune | O(n²) | O(n) |
| Column sweep | O(C · a log a) | O(n) |

`C` = columns touched, `a` = active circles per column. Typical random input: `a` is small, so it is fast (under 0.3 s above). Worst case: `a` near n.

## 11. How to present it in a 45-minute round

| Minutes | What I do |
|---|---|
| 0-6 | Restate. Ask the 5 questions. Ask for the real radius limit. |
| 6-10 | Say brute force. Show it is 1e10 points at the new limits. |
| 10-16 | Say the column idea. Draw one column and the y-range from `isqrt`. |
| 16-20 | Say the union by merge-intervals. Say where it is slow. |
| 20-35 | Write prune and the sweep. |
| 35-42 | Dry run on two circles. Test radius 0 and a circle inside another. |
| 42-45 | Talk about the worst case and the fixes. |

## 12. Follow-ups, with spoken answers

**Q: What if there are 1e5 circles?**
"Pruning is O(n²) then. I would skip it, or use a sort by radius and a grid. The column sweep also gets heavier. I would ask about the radius. If it is small, the sweep is fine."

**Q: Can you do better than one pass per column?**
"Yes, I think so, but I would need to think. A union-of-circles area algorithm sweeps only the points where the outline changes. I have not coded that here." [GUESS: not verified]

**Q: Why `isqrt` and not `sqrt`?**
"`sqrt` uses floats. At 1e10 the float can be off by one. `isqrt` is exact for integers."

**Q: How would you count in Java?**
"Use `long` for the answer. Use `(long) dx * dx`."

## 13. Common mistakes

- Counting a point twice when two circles overlap.
- Using floating `sqrt`. It gives wrong edge points.
- Writing `hi - lo` and forgetting `+ 1`.
- Merging only when `lo <= cur_hi`. Touching integer spans like [1,3] and [4,5] also join without a gap, which `+ 1` handles. Both forms give the same count, because the gap has zero points. Stay consistent.
- Looping over a `range(x - r, x + r + 1)` per circle and building a set of points: that is O(n·r²) memory.

## 14. Say it like this

"The public problem has a small grid, so you can test every point. Here coordinates go to 1e5, so a grid has 1e10 points. That is too many.

So I loop over columns, not points. In one column, each circle covers one range of y. I get its ends with integer square root. Now each column is a union of intervals. I sort them, merge them, and add up the lengths.

To save work, I first throw away circles that sit fully inside another one. Then I sweep the columns from left to right, and keep only the circles that touch the current column.

The cost is the number of columns times the active circles per column, times a log. In Python this is about 12 seconds for 1,000 big circles. In C++ or Java it should be under one second, but I have not run it. I would say that and ask for the limit. Let me write it and test it against brute force."
