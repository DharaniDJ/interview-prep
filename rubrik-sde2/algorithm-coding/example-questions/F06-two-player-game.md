# F06. Two-player game (representative: Predict the Winner)

> Source: SDE2 research pack, section 7, item F3: the campus set has a "two-player game" as a pattern. The pack names no problem. **I picked a representative problem myself [GUESS]: LC 486 Predict the Winner** (a stone-game style minimax DP). Number, title and limits were checked in the doocs/leetcode GitHub README_EN (not leetcode.com). I do not claim it was asked. Other game shapes are in section 15 below.
> Related lessons: [dynamic programming](../lessons/20-dynamic-programming.md), [recursion](../lessons/13-recursion-and-backtracking.md). Back to [index](00-index.md).

## 1. The prompt (my words)

There is a row of piles with scores `nums`. Two players take turns. On a turn, a player takes the **leftmost or the rightmost** pile and adds it to their score. Player 1 goes first. Both play the best they can. Return `True` if player 1 ends with a score at least as high as player 2.

Example: `[1,5,2]` gives `False`. `[1,5,233,7]` gives `True`.

**Timed-OA habit from the pack (section 7): write these three lines before you code.**

1. Input: a list of non-negative scores (piles in a row). Size not given in the pack. LC 486 says 1 <= n <= 20 (doocs README_EN).
2. Rule: players alternate taking the left or right end. Both play optimally. Player 1 wins on a tie.
3. Output: True if player 1 can finish with score >= player 2, else False.

## 2. What the interviewer tests

- Do you turn a two-player game into one number: "my score minus the opponent's score"?
- Do you see that the opponent also plays their best, so their gain is subtracted?
- Can you go from plain recursion to an interval DP, and then to one row of memory?

## 3. Clarifying questions

| Question | Default answer I assume |
|---|---|
| Do both players play perfectly? | Yes. |
| Who wins a tie? | Player 1 (so the test is difference >= 0). |
| Are scores non-negative? | Yes. The recursion works with negatives too, but I would confirm. |
| How long can the row be? | The pack gives no size. LC 486 has at most 20 piles (doocs README_EN). I plan O(n^2) time anyway, which is fine up to a few thousand [GUESS for the OA]. |

## 4. Assumptions

- Both players know all the piles.
- The row is not empty.

## 5. Brute force

Define `score_diff(i, j)` = best (my score minus opponent score) when piles `i..j` are left and it is my turn. Take the left pile, then subtract what the opponent can get from the rest. Or take the right pile. Take the better one.

```python
def can_first_win_brute(nums):
    # score_diff(i, j) = best (my score - opponent score) when piles i..j are left and it is my turn.
    def score_diff(i, j):
        if i == j:
            return nums[i]
        # Take the left pile, then the opponent plays the best move on the rest.
        left = nums[i] - score_diff(i + 1, j)
        # Or take the right pile.
        right = nums[j] - score_diff(i, j - 1)
        return max(left, right)

    # The first player wins or ties when the final difference is not negative.
    return score_diff(0, len(nums) - 1) >= 0


if __name__ == "__main__":
    assert can_first_win_brute([1, 5, 2]) is False
    assert can_first_win_brute([1, 5, 233, 7]) is True
    assert can_first_win_brute([3]) is True
    print("brute force: all asserts passed")
```

Test run of the brute force:

```text
brute force: all asserts passed
```

Time: O(2^n), because each call makes two calls and the same `(i, j)` is solved many times. Space: O(n) stack.

## 6. Thought process to the better approach

1. Key idea: store one number, the **difference**. After I take a pile, the opponent is in my shoes on a smaller row. What they gain is what I lose. So `diff(i, j) = max(nums[i] - diff(i+1, j), nums[j] - diff(i, j-1))`.
2. Many `(i, j)` pairs repeat. Cache them. That is an n by n table.
3. `diff(i, j)` needs only `diff(i+1, j)` (the row below) and `diff(i, j-1)` (the cell to the left). So fill `i` from the end to the start, and one 1-D list is enough.
4. Player 1 wins if `diff(0, n-1) >= 0`.
Real-life picture: you and a friend eat pieces from the two ends of a chocolate bar. After you take a piece, your friend faces the same question on a shorter bar. Their gain cancels yours.

## 7. Optimal solution (Python 3.12)

Bottom-up interval DP with one row. The same script also has Nim (XOR rule) and the subtraction game, each checked against a full search. The test block checks 300 random games against the full game tree, 200 Nim heap sets, 200 subtraction games, and times 1500 piles.

```python
import random
import time
from functools import lru_cache


def can_first_win(nums):
    n = len(nums)
    # dp[j] holds score_diff(i, j) for the current i. We fill i from the right to the left.
    dp = [0] * n
    for i in range(n - 1, -1, -1):
        # One pile left: the player takes it.
        dp[i] = nums[i]
        for j in range(i + 1, n):
            # dp[j] still holds score_diff(i+1, j); dp[j-1] already holds score_diff(i, j-1).
            dp[j] = max(nums[i] - dp[j], nums[j] - dp[j - 1])
    return dp[n - 1] >= 0


def _slow(nums):
    # Full game tree, only for cross-checking.
    def f(i, j):
        if i == j:
            return nums[i]
        return max(nums[i] - f(i + 1, j), nums[j] - f(i, j - 1))
    return f(0, len(nums) - 1) >= 0


def nim_first_wins(heaps):
    # Nim: each turn take any number (at least 1) from ONE heap. The player who takes the last item wins.
    # The first player wins exactly when the XOR of all heap sizes is not 0.
    x = 0
    for h in heaps:
        x ^= h
    return x != 0


def _nim_slow(heaps):
    # Full game search with memory, only for cross-checking. State = sorted tuple of heaps.
    @lru_cache(maxsize=None)
    def wins(state):
        # Can the player to move reach a state where the other player loses?
        for i, h in enumerate(state):
            for take in range(1, h + 1):
                nxt = tuple(sorted(state[:i] + (h - take,) + state[i + 1:]))
                if not wins(nxt):
                    return True
        return False
    return wins(tuple(sorted(heaps)))


def subtraction_game_wins(n, moves):
    # One pile of n stones. A move removes m stones, with m in `moves`. Whoever cannot move loses.
    # win[i] is True when the player to move with i stones can force a win.
    win = [False] * (n + 1)
    for i in range(1, n + 1):
        # I win if some move leaves the other player in a losing state.
        win[i] = any(m <= i and not win[i - m] for m in moves)
    return win[n]


def subtraction_game_memo(n, moves):
    # Same game written as top-down recursion with a cache (the "memoised win/lose" shape).
    @lru_cache(maxsize=None)
    def wins(i):
        return any(m <= i and not wins(i - m) for m in moves)
    return wins(n)


if __name__ == "__main__":
    # Examples.
    assert can_first_win([1, 5, 2]) is False
    assert can_first_win([1, 5, 233, 7]) is True
    # Edge cases: one pile, two piles, all equal, zeros.
    assert can_first_win([0]) is True
    assert can_first_win([4, 4]) is True
    assert can_first_win([2, 2, 2]) is True
    assert can_first_win([0, 0, 0, 0]) is True
    # Even number of piles: the first player can always at least tie. Check on random data.
    random.seed(5)
    for _ in range(300):
        n = random.randint(1, 12)
        arr = [random.randint(0, 20) for _ in range(n)]
        assert can_first_win(arr) == _slow(arr), arr
        if n % 2 == 0:
            assert can_first_win(arr) is True
    # Nim with XOR.
    assert nim_first_wins([1]) is True
    assert nim_first_wins([1, 1]) is False
    assert nim_first_wins([1, 2, 3]) is False
    assert nim_first_wins([3, 4, 5]) is True
    assert nim_first_wins([]) is False
    for _ in range(200):
        hs = [random.randint(0, 5) for _ in range(random.randint(0, 4))]
        assert nim_first_wins(hs) == _nim_slow(hs), hs
    # Subtraction game. Take 1 to 3 stones: the first player loses exactly when n is a multiple of 4.
    for n in range(0, 40):
        assert subtraction_game_wins(n, (1, 2, 3)) == (n % 4 != 0)
        assert subtraction_game_memo(n, (1, 2, 3)) == subtraction_game_wins(n, (1, 2, 3))
    for _ in range(200):
        n = random.randint(0, 40)
        mv = tuple(sorted(random.sample(range(1, 8), random.randint(1, 3))))
        assert subtraction_game_wins(n, mv) == subtraction_game_memo(n, mv), (n, mv)
    print("edge cases ok; 300 random games match the full game tree; even-length games always True")
    print("nim: XOR rule matches full search on 200 random heap sets; subtraction game {1,2,3}: loses at n = 0,4,8,...")
    print("can_first_win([1,5,2]) =", can_first_win([1, 5, 2]))
    print("can_first_win([1,5,233,7]) =", can_first_win([1, 5, 233, 7]))
    print("nim_first_wins([3,4,5]) =", nim_first_wins([3, 4, 5]), "| nim_first_wins([1,2,3]) =", nim_first_wins([1, 2, 3]))
    big = [random.randint(0, 10**7) for _ in range(1500)]
    t0 = time.monotonic()
    can_first_win(big)
    print(f"n=1500 piles: {time.monotonic() - t0:.2f}s")
```

## 8. Dry run on a small input

`[1,5,2]`:

```text
diff(0,0)=1  diff(1,1)=5  diff(2,2)=2
diff(0,1) = max(1 - 5, 5 - 1) = 4
diff(1,2) = max(5 - 2, 2 - 5) = 3
diff(0,2) = max(nums[0] - diff(1,2), nums[2] - diff(0,1)) = max(1 - 3, 2 - 4) = -2
-2 < 0 -> False
```

## 9. Tests with edge cases

- One pile: True.
- Two equal piles: True.
- All zeros: True (tie, player 1 wins ties).
- Both statement examples.
- Even number of piles: always True. The test checks it on random data, and the proof is in the follow-ups.
- 300 random games equal the full game tree.
- Nim: `[1]` first wins, `[1,1]` and `[1,2,3]` first loses, `[3,4,5]` first wins, no heaps first loses; 200 random heap sets equal a full search.
- Subtraction game with moves 1, 2, 3: the first player loses exactly when n is a multiple of 4, for n = 0..39; the bottom-up and memoised versions agree on 200 random cases.
- 1500 piles runs in well under a second (time in the output).

Test run (real output of the code above):

```text
edge cases ok; 300 random games match the full game tree; even-length games always True
nim: XOR rule matches full search on 200 random heap sets; subtraction game {1,2,3}: loses at n = 0,4,8,...
can_first_win([1,5,2]) = False
can_first_win([1,5,233,7]) = True
nim_first_wins([3,4,5]) = True | nim_first_wins([1,2,3]) = False
n=1500 piles: 0.15s
```

## 10. Complexity

|  | Brute force | Optimal |
|---|---|---|
| Time | O(2^n) | O(n^2) |
| Space | O(n) | O(n) |

Nim by XOR is O(number of heaps). The subtraction game is O(n * number of moves).

## 11. The 45-minute round, minute by minute

| Minutes | What I do |
|---|---|
| 0-4 | Read. Write the three summary lines. Confirm tie rule. |
| 4-9 | Say the game tree and its cost. |
| 9-17 | Explain the difference trick and the recurrence. |
| 17-27 | Code the DP. |
| 27-36 | Dry run `[1,5,2]`. Edge cases. |
| 36-45 | Follow-ups. |

## 12. Follow-ups with spoken answers

**Where do the other game shapes go?**

Section 15 below: Nim with XOR, a subtraction game, and a memoised win or lose DP. They use the same idea: the player to move wins if some move leaves the other player in a losing state.

**Why subtract the opponent's value?**

Because the table value means "best lead for the player to move". After my move, the opponent is that player on the smaller row. Their best lead is my loss, so I subtract it.

**Can you return the actual scores?**

I can get the total sum S and the difference D. Player 1 score is (S + D) / 2. Player 2 is (S - D) / 2.

**What if players may take from either end, or take 1 to 3 piles?**

The idea is the same. The recurrence has more choices. I would still store the best lead for the player to move.

**Is there an O(1) answer for even length?**

Yes, for an even number of piles the first player can always at least tie. Proof: add up the piles at even positions, and add up the piles at odd positions. Pick the group with the bigger sum. The first player can take only piles of that group: take the end that is in the group. After that move, both ends of the row are in the other group, so the second player must take a pile of the other group. That leaves both ends in the first player's group again. So the first player takes the whole bigger group and never scores less. I would still code the DP in case the rules change.

## 13. Common mistakes

- Tracking two scores in the recursion instead of one difference.
- Adding the opponent's best instead of subtracting it.
- Filling the table in the wrong order (i must go from high to low).
- Forgetting the tie rule (> 0 instead of >= 0).
- No cache: exponential time.

## 14. Say it like this

> The pack only says two-player game, so I use a standard one: take from either end of a row. I say that clearly.
> I do not track two scores. I track one number: my score minus my opponent's score when it is my turn on piles i to j.
> If I take the left pile, I get that pile, and then my opponent is the one to move on the rest. Their lead is my loss, so I subtract it. Same for the right pile. I take the larger.
> The plain recursion repeats the same ranges, so it is exponential. With a table it is n squared. Each cell uses the cell below and the cell to the left, so one row of memory is enough.
> Player 1 wins if the final difference at the whole row is zero or more.

## 15. Other two-player game shapes (for the same OA slot)

The pack says only "two-player game". The slot could also be one of these. All three use one rule: **the player to move wins if some move leaves the other player in a losing state.** The LeetCode numbers below were checked in the doocs/leetcode GitHub README_EN (not leetcode.com). Which one the OA used is [GUESS]: the pack does not say.

| Shape | Representative (checked) | Core idea |
|---|---|---|
| Take from the ends of a row | 486 Predict the Winner, 877 Stone Game | Section 7 above. 877 has an even number of piles and an odd total, so there is no tie and the first player always wins. |
| Take 1 to 3 stones from one pile | 292 Nim Game | The first player loses exactly when n is a multiple of 4. |
| Take stones from one of several heaps (Nim) | none (I did not look for one) | XOR of all heap sizes. Not zero means the first player wins. |
| Take a square number of stones | 1510 Stone Game IV | Memoised win/lose DP: `wins(i)` is true if some square `s*s <= i` has `wins(i - s*s)` false. |

**Nim with XOR.** Why XOR? A position with XOR 0 has a property: any move makes the XOR not 0. A position with XOR not 0 always has a move that makes it 0. The last position (no items) has XOR 0 and the player to move loses. So positions with XOR 0 are exactly the losing ones. Code: `nim_first_wins`, checked against a full search with `lru_cache` on 200 random heap sets.

**Subtraction game.** One pile of n. A move removes m stones, m from a set. `win[i]` is true if some move m has `win[i - m]` false. `win[0]` is false (no move, you lose). With moves {1,2,3}, the losing sizes are the multiples of 4. Code: `subtraction_game_wins` (bottom-up) and `subtraction_game_memo` (top-down, same answers).

**Memoised win/lose DP in an interview.** Say the state (what is left, who moves), say the rule above, add a cache, and test the smallest cases by hand: n = 0 loses, n = 1 wins. Time is the number of states times the number of moves. Mistake to avoid: a cache key that forgets part of the state.

Spoken: "I do not know which game the OA used. All of them reduce to one question: does the player to move have a move into a losing state? For the row game I store the score lead. For Nim I use XOR. For small piles I use a table."
