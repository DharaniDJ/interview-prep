# T01. Maximum Points After Enemy Battles

> Tier 3 breadth question (pack: "OA-pattern breadth"). LeetCode 3207, "Maximum Points After Enemy Battles". Number and title checked against the doocs/leetcode GitHub folder `3207.Maximum Points After Enemy Battles` and its problem text.
> Shorter than a Tier-1 file on purpose. Related lesson: [greedy, intervals and line sweep](../lessons/21-greedy-intervals-and-line-sweep.md). Back to [index](00-index.md).

## 1. The prompt (my words)

You have `currentEnergy` and a list `enemyEnergies`. You start with 0 points. You can do two moves, as many times as you like:

1. **Attack** an enemy if `currentEnergy >= its energy`. You get 1 point and lose that energy. The enemy stays in the game, so you can attack it again.
2. **Absorb** an enemy if you have at least 1 point. You gain its energy and the enemy is marked. A marked enemy is gone.

Return the most points you can get.

Example: `enemyEnergies = [3, 2, 2]`, `currentEnergy = 2` gives 3.

## 2. What the interviewer tests

- Can you see that one cheap enemy is a points machine?
- Can you turn a game into a one-line formula and defend it?
- Do you notice that the order of moves hides inside the formula?

## 3. Clarifying questions

| Question | Default answer I assume |
|---|---|
| Can I attack the same enemy many times? | Yes, until I mark it. |
| Are all energies positive? | Yes. In the doocs/leetcode mirror of 3207: `1 <= enemyEnergies[i] <= 10^9`, `0 <= currentEnergy <= 10^9`, and up to `10^5` enemies. |
| Empty enemy list? | Answer 0. |
| Can energy be huge? | Python ints do not overflow. In Java use `long`. |

## 4. Assumptions

- Energies are positive integers.
- I follow the LeetCode rules exactly as written above.

## 5. Brute force

Try every legal move from every state. The state is (energy, points, set of marked enemies). With memory, it is `O(2^n * states)`. It only works for tiny `n`.

```python
from functools import lru_cache


def max_points_brute(enemies: list[int], energy: int) -> int:
    n = len(enemies)

    # State: (energy, points, bitmask of marked enemies). Try every move.
    @lru_cache(maxsize=None)
    def go(e: int, p: int, mask: int) -> int:
        best = p
        for i in range(n):
            if mask >> i & 1:
                continue
            # Option 1: attack enemy i (needs enough energy). It stays unmarked.
            if e >= enemies[i]:
                best = max(best, go(e - enemies[i], p + 1, mask))
            # Option 2: absorb enemy i (needs at least 1 point). It gets marked.
            if p >= 1:
                best = max(best, go(e + enemies[i], p, mask | 1 << i))
        return best

    return go(energy, 0, 0)


if __name__ == "__main__":
    assert max_points_brute([3, 2, 2], 2) == 3
    assert max_points_brute([2], 10) == 5
    assert max_points_brute([5], 4) == 0
    assert max_points_brute([], 7) == 0
    print("brute ok", max_points_brute([3, 2, 2], 2), max_points_brute([2], 10))
```

Test run:

```text
brute ok 3 5
```

Complexity: time exponential in `n` (bitmask times reachable energies and points), space the same. Fine as a checker for `n <= 5`.

## 6. Thought process

1. Each point costs energy. Which enemy is the cheapest to attack? The **smallest** one, call it `s`.
2. Attacking the smallest enemy never removes it. So I can attack it again and again. Every attack is 1 point for `s` energy.
3. Absorbing gives energy. Absorbing the smallest one is a waste: it removes my machine. Absorbing every **other** enemy is free value.
4. I need 1 point before I can absorb. So: first attack the smallest once. This needs `energy >= s`. If not, the answer is 0.
5. After that, my energy pool is `energy + sum(all enemies) - s`. Every point costs `s`.
6. So points = `pool // s`.

Real-life picture: a vending machine that sells one cheap snack. You first need one coin to open the shop. After that, you sell all your other items for cash and spend all cash on the cheap snack.

| Step | What I do | Energy left |
|---|---|---|
| start | have `energy` | `energy` |
| 1 | attack smallest once | `energy - s` |
| 2 | absorb all others | `energy - s + (sum - s)` |
| 3 | attack smallest again and again | `pool mod s` at the end |

## 7. Optimal code

```python
from functools import lru_cache
import random


def max_points(enemies: list[int], energy: int) -> int:
    # No enemies means no points.
    if not enemies:
        return 0
    smallest = min(enemies)
    # If we cannot afford even the cheapest enemy, we can never start.
    if energy < smallest:
        return 0
    # After the first point we can absorb everyone except one copy of the smallest.
    total = energy + sum(enemies) - smallest
    # Every point is an attack on the smallest enemy, which costs `smallest`.
    return total // smallest


def reference(enemies: list[int], energy: int) -> int:
    n = len(enemies)

    @lru_cache(maxsize=None)
    def go(e: int, p: int, mask: int) -> int:
        best = p
        for i in range(n):
            if mask >> i & 1:
                continue
            if e >= enemies[i]:
                best = max(best, go(e - enemies[i], p + 1, mask))
            if p >= 1:
                best = max(best, go(e + enemies[i], p, mask | 1 << i))
        return best

    return go(energy, 0, 0)


if __name__ == "__main__":
    assert max_points([3, 2, 2], 2) == 3
    assert max_points([2], 10) == 5
    assert max_points([5], 4) == 0
    assert max_points([], 7) == 0
    assert max_points([1], 1) == 1
    assert max_points([10**9] * 3, 10**9) == 3
    random.seed(1)
    for _ in range(300):
        arr = [random.randint(1, 6) for _ in range(random.randint(0, 5))]
        e = random.randint(0, 8)
        assert max_points(arr, e) == reference(arr, e), (arr, e)
    print("best ok", max_points([3, 2, 2], 2), max_points([2], 10), "300 random cases match brute")
```

## 8. Dry run

`enemies = [3, 2, 2]`, `energy = 2`.

| Step | Value |
|---|---|
| smallest `s` | 2 |
| `energy >= s`? | 2 >= 2, yes |
| `energy + sum - s` | 2 + 7 - 2 = 7 |
| `7 // 2` | 3 |

Answer 3. It matches the LeetCode example. Real play: attack a 2 (energy 0, 1 point), absorb the 3 (energy 3), attack a 2 (energy 1, 2 points), absorb the other 2 (energy 3), attack the 2 again (energy 1, 3 points).

## 9. Tests

The script checks the example, one enemy, not enough energy, empty list, equal big numbers, and 300 random cases against the brute force.

Test run:

```text
best ok 3 5 300 random cases match brute
```

## 10. Complexity

| | Time | Space |
|---|---|---|
| Brute force | exponential | exponential |
| Formula | `O(n)` (one `min`, one `sum`) | `O(1)` |

## 11. 45-minute plan

| Minute | What I do |
|---|---|
| 0-3 | Repeat the prompt. Ask the clarifying questions. |
| 3-8 | Say the brute force out loud. Do not code it. |
| 8-15 | Explain the smallest-enemy idea with the example. |
| 15-22 | Code the formula. |
| 22-28 | Dry run on `[3,2,2]`, energy 2. |
| 28-35 | Test: empty, not enough energy, one enemy. |
| 35-45 | Follow-ups. |

## 12. Follow-ups

| Question | Spoken answer |
|---|---|
| Why not absorb the smallest enemy too? | It gives `s` energy once. But it removes the machine that gives a point for `s` each time. Attacking it is always at least as good. |
| What if each enemy can be attacked only once? | Then the game changes. I would sort, attack from the cheapest and absorb from the most expensive with two pointers. I would need to work out the exact rule first. [GUESS] |
| Can you prove the formula? | Upper bound: every point costs at least `s`, and total energy ever available is `energy + sum - s` at most. The plan above reaches that bound. |
| What about overflow? | Python has none. In Java I use `long`. |

## 13. Common mistakes

- Forgetting the first attack, so absorbing with 0 points.
- Absorbing the smallest enemy too.
- Returning `energy // s` and ignoring the absorbed energy.
- Not handling the empty list (`min` of empty list raises an error).

## 14. Say it like this

"I first look for the cheapest enemy. Attacking it costs `s` and does not remove it, so every point costs `s`. I need one point before I can absorb, so I attack it once. If I cannot afford even that, the answer is 0. After that I absorb every other enemy. My total energy is `energy + sum - s`. I spend it all on the cheap enemy. So the answer is that total divided by `s`, rounded down. It is one pass, `O(n)` time and `O(1)` space. I checked it against a brute force on 300 small random cases."
