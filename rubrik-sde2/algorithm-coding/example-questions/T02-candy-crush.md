# T02. Candy Crush

> Tier 3 breadth question. LeetCode 723, "Candy Crush". Number and title checked against the doocs/leetcode GitHub folder `0723.Candy Crush`.
> Related lessons: [arrays and strings](../lessons/03-arrays-strings-two-pointers-sliding-window.md), [recursion](../lessons/13-recursion-and-backtracking.md). Back to [index](00-index.md).

## 1. The prompt (my words)

You get a 2D grid of numbers. `0` means an empty cell. Any 3 or more equal numbers in a row or in a column get crushed at the same time. Crushed cells become `0`. Then candies fall down to fill the holes (gravity). Repeat until nothing can be crushed. Return the final grid.

## 2. What the interviewer tests

- Careful simulation with clean steps: find, crush, drop, repeat.
- Do you crush **all** runs at once, not one by one?
- Do you do gravity in `O(m)` per column with a write pointer?

## 3. Clarifying questions

| Question | Default answer I assume |
|---|---|
| Is `0` empty? | Yes. Real candies are positive. |
| Do crushes in rows and columns happen together? | Yes. An L or T shape is all crushed at once. |
| May I change the input grid? | I will copy it to be safe. |
| Empty grid? | Return it as it is. |

## 4. Assumptions

- Candy values are positive integers, `0` is empty.
- Grid is rectangular.

## 5. Brute force

Each round: scan every cell, walk right and down to measure runs, collect cells in a set, zero them, then rebuild each column as a new list.

```python
import copy


def candy_crush_brute(board: list[list[int]]) -> list[list[int]]:
    b = copy.deepcopy(board)
    m, n = len(b), len(b[0]) if b else 0
    while True:
        crush = set()
        # Rescan the whole board for runs of 3 or more, in rows and columns.
        for r in range(m):
            for c in range(n):
                v = b[r][c]
                if v == 0:
                    continue
                k = c
                while k < n and b[r][k] == v:
                    k += 1
                if k - c >= 3:
                    crush.update((r, x) for x in range(c, k))
                k = r
                while k < m and b[k][c] == v:
                    k += 1
                if k - r >= 3:
                    crush.update((x, c) for x in range(r, k))
        if not crush:
            return b
        for r, c in crush:
            b[r][c] = 0
        # Gravity: rebuild each column from the bottom.
        for c in range(n):
            col = [b[r][c] for r in range(m) if b[r][c] != 0]
            col = [0] * (m - len(col)) + col
            for r in range(m):
                b[r][c] = col[r]


if __name__ == "__main__":
    assert candy_crush_brute([[1, 1, 1]]) == [[0, 0, 0]]
    assert candy_crush_brute([[1, 2, 1]]) == [[1, 2, 1]]
    print("brute ok", candy_crush_brute([[1, 1, 1], [2, 3, 2]]))
```

Test run:

```text
brute ok [[0, 0, 0], [2, 3, 2]]
```

Complexity: each round is `O(m * n * max(m, n))` because of the walks, and there can be up to `O(m * n)` rounds. Extra space for the set and for new lists.

## 6. Thought process

1. The walks repeat work. Checking only 3 cells ahead (`c, c+1, c+2`) is enough. Any longer run is covered by overlapping triples.
2. I need to remember what to crush without a new set. Trick: flip the value to **negative**. `abs()` still gives the colour. So a later check still sees the cell.
3. Why not set to 0 at once? Because a cell can be in a row run and a column run. If I zero it early, the second run would break.
4. After marking, drop each column. Walk from the bottom. Copy positives down with a write pointer. Fill the rest with 0.
5. Loop until a full pass marks nothing.

Real-life picture: shelves of boxes. You first stick a red label on every box that must go. Then you remove all labelled boxes together. Then boxes slide down.

## 7. Optimal code

```python
import random


def candy_crush(board: list[list[int]]) -> list[list[int]]:
    # Work on a copy so the caller's board is not changed.
    b = [row[:] for row in board]
    m, n = len(b), (len(b[0]) if b else 0)
    while True:
        # Step 1: mark runs of 3+ by flipping the value to negative (no extra set).
        found = False
        for r in range(m):
            for c in range(n - 2):
                v = abs(b[r][c])
                if v and v == abs(b[r][c + 1]) == abs(b[r][c + 2]):
                    found = True
                    b[r][c] = b[r][c + 1] = b[r][c + 2] = -v
        for c in range(n):
            for r in range(m - 2):
                v = abs(b[r][c])
                if v and v == abs(b[r + 1][c]) == abs(b[r + 2][c]):
                    found = True
                    b[r][c] = b[r + 1][c] = b[r + 2][c] = -v
        # Step 2: stop when nothing was marked.
        if not found:
            return b
        # Step 3: gravity per column with a write pointer from the bottom.
        for c in range(n):
            w = m - 1
            for r in range(m - 1, -1, -1):
                # Keep only candies that were not marked.
                if b[r][c] > 0:
                    b[w][c] = b[r][c]
                    w -= 1
            # Fill the rest above with empty cells.
            while w >= 0:
                b[w][c] = 0
                w -= 1


def reference(board):
    # Slow, obvious version: find crushable cells, zero them, drop columns, repeat.
    b = [row[:] for row in board]
    m, n = len(b), (len(b[0]) if b else 0)
    while True:
        hit = set()
        for r in range(m):
            for c in range(n):
                v = b[r][c]
                if not v:
                    continue
                if c + 2 < n and b[r][c + 1] == v == b[r][c + 2]:
                    hit |= {(r, c), (r, c + 1), (r, c + 2)}
                if r + 2 < m and b[r + 1][c] == v == b[r + 2][c]:
                    hit |= {(r, c), (r + 1, c), (r + 2, c)}
        if not hit:
            return b
        for r, c in hit:
            b[r][c] = 0
        for c in range(n):
            col = [b[r][c] for r in range(m) if b[r][c]]
            col = [0] * (m - len(col)) + col
            for r in range(m):
                b[r][c] = col[r]


if __name__ == "__main__":
    assert candy_crush([[1, 1, 1]]) == [[0, 0, 0]]
    assert candy_crush([[1, 2, 1]]) == [[1, 2, 1]]
    assert candy_crush([]) == []
    # Chain reaction: crushing the 2s drops the 1s into a new run of three.
    assert candy_crush([[1], [2], [2], [2], [1], [1]]) == [[0]] * 6
    t = [[1, 3, 5], [1, 3, 5], [1, 3, 5], [2, 4, 6]]
    assert candy_crush(t) == [[0, 0, 0], [0, 0, 0], [0, 0, 0], [2, 4, 6]]
    random.seed(2)
    for _ in range(300):
        m, n = random.randint(1, 6), random.randint(1, 6)
        g = [[random.randint(1, 3) for _ in range(n)] for _ in range(m)]
        assert candy_crush(g) == reference(g), g
    print("best ok", candy_crush(t), "300 random boards match reference")
```

## 8. Dry run

Grid with 4 rows, 3 columns. Columns 0, 1, 2 have three equal values on top, last row is `[2, 4, 6]`:

```text
1 3 5
1 3 5
1 3 5
2 4 6
```

| Step | What happens |
|---|---|
| Row pass | No 3 equal in any row. |
| Column pass | Column 0 rows 0-2 are 1,1,1: mark as -1. Same for -3 and -5. |
| Gravity col 0 | From bottom: row 3 has 2 (positive), write it at row 3. Rows 2..0 get 0. |
| Same for col 1, col 2 | Row 3 keeps 4 and 6. |
| Next round | Nothing marked. Stop. |

Result: three rows of zeros, then `[2, 4, 6]`.

## 9. Tests

The script checks one row of three, no crush, an empty grid, a chain reaction (column `1,2,2,2,1,1` from top to bottom: the 2s go, the 1s fall together and go too), the dry-run grid, and 300 random boards against a plain reference.

Test run:

```text
best ok [[0, 0, 0], [0, 0, 0], [0, 0, 0], [2, 4, 6]] 300 random boards match reference
```

## 10. Complexity

| | Time | Space |
|---|---|---|
| Brute force | `O(rounds * m * n * max(m, n))` | `O(m * n)` |
| Mark with negatives | `O(rounds * m * n)` | `O(1)` extra (one copy of the grid) |

`rounds <= m * n / 3`. Proof: each round turns at least 3 non-zero cells into 0, and a cell never goes from 0 back to non-zero.

## 11. 45-minute plan

| Minute | What I do |
|---|---|
| 0-4 | Prompt and clarifying questions. Draw a small grid. |
| 4-9 | Say the brute force. |
| 9-16 | Explain negative marking and the write pointer. |
| 16-30 | Code: mark rows, mark columns, gravity, loop. |
| 30-37 | Dry run on the 4x3 grid. |
| 37-45 | Edge cases and follow-ups. |

## 12. Follow-ups

| Question | Spoken answer |
|---|---|
| Why not zero the cells while scanning? | A cell can belong to a row run and a column run. Zeroing early would break the second run. Negative marking keeps the colour. |
| Can I avoid the full rescan each round? | Yes. Only columns that changed can create new runs. I would track the dirty columns. It is more code, so I would mention it first. |
| How do I make it a game with scores? | Count crushed cells per round and add them up. |
| What if runs need 4 instead of 3? | Make the run length a parameter `K` and check `K` cells. |

## 13. Common mistakes

- Crushing row runs first, then column runs on the changed grid.
- Dropping candies with `pop`/`insert` and breaking the order.
- Forgetting to fill the top with `0` after gravity.
- Checking only `v == next` and missing that 0 is not a candy.
- Using the negative-mark trick when candy values can be 0 or negative. It needs every candy value `> 0` (0 means empty).

## 14. Say it like this

"One round has three steps. First I mark every cell that is part of a run of 3 or more, in rows and in columns. I mark by making the value negative, so I can still read the colour and I do not break crossing runs. Second, for each column I walk from the bottom and copy the positive values down with a write pointer, then fill the top with zeros. Third, if I marked nothing, I stop. Each round is `O(m * n)` time. I copy the grid first so the input is not changed. I tested it on random boards against a simple slow version."
