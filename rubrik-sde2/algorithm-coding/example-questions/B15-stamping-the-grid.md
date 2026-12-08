# B15. Stamping the grid (prefix sums)

> Secondary question in the pack, so this file is shorter. Pack ID: B15, "Stamping the Grid variant, prefix sums". The pack says "variant", so the exact prompt may differ. I teach the standard form [GUESS]. I did not check a LeetCode number, so I print none.
> Related lesson: [prefix sums and difference arrays](../lessons/04-prefix-sums-and-difference-arrays.md). Back to [index](00-index.md).

## 1. The prompt (my words) [GUESS]

A grid has cells `0` (empty) and `1` (blocked). You have a stamp of size `h x w`. You can place it many times. Rules:

- A stamp must cover only empty cells (no blocked cell under it).
- Stamps may overlap each other.
- Stamps may not be rotated and must stay inside the grid.

Can you cover **every** empty cell?

## 2. What the interviewer tests

- Fast "is this rectangle free?" with a 2D prefix sum.
- Fast "paint a rectangle" with a 2D difference array.
- Seeing that overlapping is allowed, so you place a stamp at **every** valid spot.

## 3. Clarifying questions

| Question | Default answer I assume |
|---|---|
| Can stamps overlap? | Yes. |
| Can a stamp cover a blocked cell? | No. |
| Rotate the stamp? | No. |
| Grid size? | Up to 1e5 cells in total. [GUESS] |
| All cells blocked? | Then the answer is true (nothing to cover). |

## 4. Assumptions

- If a stamp fits somewhere, placing it there never hurts. So place on all valid spots.

## 5. Brute force

For every top-left corner, check all `h*w` cells, and mark them if free.

```python
def can_stamp_brute(grid, h, w):
    R, C = len(grid), len(grid[0])
    covered = [[False] * C for _ in range(R)]
    # Try every top-left corner.
    for r in range(R - h + 1):
        for c in range(C - w + 1):
            # The stamp fits only if every cell under it is empty (0).
            if all(grid[r + i][c + j] == 0 for i in range(h) for j in range(w)):
                for i in range(h):
                    for j in range(w):
                        covered[r + i][c + j] = True
    # Every empty cell must be covered.
    return all(grid[r][c] == 1 or covered[r][c] for r in range(R) for c in range(C))


if __name__ == "__main__":
    g1 = [[1, 0, 0, 0]] * 5
    assert can_stamp_brute(g1, 4, 3) is True
    g2 = [[1, 0, 0, 0], [0, 1, 0, 0], [0, 0, 1, 0], [0, 0, 0, 1]]
    assert can_stamp_brute(g2, 2, 2) is False
    assert can_stamp_brute([[1]], 1, 1) is True
    print("brute ok", can_stamp_brute(g1, 4, 3), can_stamp_brute(g2, 2, 2))
```

Test run:

```text
brute ok True False
```

Complexity: O(R * C * h * w). With big stamps this is too slow.

## 6. Thought process

Two slow parts. Fix each one:

| Slow part | Fix | Cost after |
|---|---|---|
| "Is this `h x w` rectangle free?" | 2D prefix sum of blocked cells. Count in the rectangle must be 0. | O(1) |
| "Mark this rectangle as covered" | 2D difference array: +1, -1, -1, +1 on four corners. | O(1) |

At the end, prefix-sum the difference array once. A cell with count 0 that is empty means the answer is false.

Real-life picture: prefix sum is a running total of a spreadsheet, so any block total is four lookups. The difference array is the reverse: you write only the corners of a stripe of paint, and one sweep fills in the whole stripe.

Rectangle sum formula: `P[r2][c2] - P[r][c2] - P[r2][c] + P[r][c]`. Subtract two sides, add back the corner counted twice.

## 7. Optimal code

```python
def can_stamp(grid, h, w):
    R, C = len(grid), len(grid[0])
    # P[i][j] = number of blocked cells in grid[:i][:j].
    P = [[0] * (C + 1) for _ in range(R + 1)]
    for i in range(R):
        for j in range(C):
            P[i + 1][j + 1] = grid[i][j] + P[i][j + 1] + P[i + 1][j] - P[i][j]
    # D is a 2D difference array: +1 on a stamp's corners marks the whole rectangle.
    D = [[0] * (C + 2) for _ in range(R + 2)]
    for r in range(R - h + 1):
        for c in range(C - w + 1):
            r2, c2 = r + h, c + w
            # Zero blocked cells inside this rectangle means the stamp fits.
            if P[r2][c2] - P[r][c2] - P[r2][c] + P[r][c] == 0:
                D[r][c] += 1
                D[r][c2] -= 1
                D[r2][c] -= 1
                D[r2][c2] += 1
    # Prefix-sum D to get how many stamps cover each cell.
    cover = [[0] * (C + 1) for _ in range(R + 1)]
    for i in range(R):
        for j in range(C):
            cover[i + 1][j + 1] = D[i][j] + cover[i][j + 1] + cover[i + 1][j] - cover[i][j]
            if grid[i][j] == 0 and cover[i + 1][j + 1] == 0:
                return False
    return True


if __name__ == "__main__":
    g1 = [[1, 0, 0, 0]] * 5
    assert can_stamp(g1, 4, 3) is True
    g2 = [[1, 0, 0, 0], [0, 1, 0, 0], [0, 0, 1, 0], [0, 0, 0, 1]]
    assert can_stamp(g2, 2, 2) is False
    assert can_stamp([[1]], 1, 1) is True
    assert can_stamp([[0]], 1, 1) is True
    assert can_stamp([[0]], 2, 2) is False
    import random
    random.seed(5)

    def brute(grid, h, w):
        R, C = len(grid), len(grid[0])
        cov = set()
        for r in range(R - h + 1):
            for c in range(C - w + 1):
                cells = [(r + i, c + j) for i in range(h) for j in range(w)]
                if all(grid[a][b] == 0 for a, b in cells):
                    cov.update(cells)
        return all(grid[a][b] == 1 or (a, b) in cov for a in range(R) for b in range(C))

    for _ in range(500):
        R, C = random.randint(1, 5), random.randint(1, 5)
        g = [[1 if random.random() < 0.2 else 0 for _ in range(C)] for _ in range(R)]
        h, w = random.randint(1, 3), random.randint(1, 3)
        assert can_stamp(g, h, w) == brute(g, h, w), (g, h, w)
    print("opt ok", can_stamp(g1, 4, 3), can_stamp(g2, 2, 2))
```

## 8. Dry run: 1 x 3 grid `[0, 0, 1]`, stamp 1 x 2

| Step | What happens |
|---|---|
| Corners | `(0,0)` covers cells 0,1: blocked count 0, valid. `(0,1)` covers cells 1,2: blocked count 1, invalid. |
| Difference array | corner `(0,0)` +1, `(0,2)` -1 |
| Prefix sum | cover = `[1, 1, 0]` |
| Check | cell 2 is blocked, so it can be 0. Cells 0 and 1 are covered. Answer true. |

## 9. Tests and real output

Test run:

```text
opt ok True False
```

Edge cases covered: `1x1` blocked, `1x1` empty with a 1x1 stamp, stamp bigger than the grid, a random check of 500 small grids against the brute force.

## 10. Complexity

| | Time | Space |
|---|---|---|
| Brute force | O(R * C * h * w) | O(R * C) |
| Prefix sum + difference array | O(R * C) | O(R * C) |

## 11. 45-minute plan

| Minutes | Do |
|---|---|
| 0-4 | Prompt. Clarify overlap and rotation. |
| 4-9 | Brute force and its cost. |
| 9-17 | Explain the two array tricks with a tiny drawing. |
| 17-33 | Code. |
| 33-40 | Dry run on the 1 x 3 grid. |
| 40-45 | Follow-ups. |

## 12. Follow-ups (spoken)

- **Can you save memory?** The difference array can be updated row by row, but a simple version uses O(R*C). Fine for this limit.
- **Count how many stamps are needed at least?** That is a harder problem (set cover). I would ask for the real limits first.
- **Why place on every valid spot?** More stamps can only cover more cells. No rule says stamps are limited.

## 13. Common mistakes

- Wrong rectangle sum. Test it with a 1x1 case.
- Difference array too small. It needs one extra row and column.
- Treating blocked cells as "must be covered". They must not be covered, and they need not be.
- Using `<` instead of `<=` for the last valid top-left corner: it is `R - h` and `C - w`, inclusive.

## 14. Say it like this

"I will place a stamp at every spot where it fits, because overlapping is allowed and more stamps only help. To know if a spot fits, I build a 2D prefix sum of blocked cells. The rectangle must have zero blocked cells. To mark the spot as covered in O(1), I use a 2D difference array: plus one and minus one on the four corners. At the end I take one prefix sum to get the cover count per cell. If any empty cell has count zero, the answer is false. Time and space are O of rows times columns."
