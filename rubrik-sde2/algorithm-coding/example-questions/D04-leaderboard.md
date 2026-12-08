# D04. Leaderboard: add_score, get_rank, top_k

> Source: SDE2 research pack, section 6 (low-level / object-oriented design), item D4: "Leaderboard: add_score, get_rank, top_k." It is marked (secondary) in the pack, so it is a weaker source. The exact rules of the original question are not in the pack. The tie rule, score range and thread safety below are my choices [GUESS]. No LeetCode number printed.
> Related lessons: [Fenwick tree](../lessons/22-segment-tree-and-fenwick-tree.md), [heaps](../lessons/08-heaps-and-priority-queues.md), [design data structures](../lessons/23-design-data-structures-lru-and-snapshots.md). Thread-safe style: see [A05](../../system-coding/example-questions/A05-bounded-queue-and-thread-pool.md). Back to [index](00-index.md).

## 1. The prompt (my words)

Design a `Leaderboard` class with three methods.

- `add_score(player, delta)`: add `delta` points to the player. A new player starts at 0.
- `get_rank(player)`: return the player's rank. Rank 1 is the highest score.
- `top_k(k)`: return the `k` best players, best first.

## 2. What the interviewer tests

- Can you pick the right data structure for each call and say what each call costs?
- Do you ask about ties before coding (shared rank or not)?
- Do you notice that sorting on every call is slow and offer a better version?
- Do you keep the class clean: clear errors, no hidden state, a lock only if asked?

## 3. Clarifying questions

| Question | Default answer I assume |
|---|---|
| How do ties get ranked? | Players with the same score share a rank. Rank = 1 + number of players with a strictly higher score. |
| How do ties order in `top_k`? | Smaller player name first, so the result is the same every run. |
| Is the score range bounded? (ask this first) | The pack gives no range. I assume whole numbers from 0 to `max_score` (default 100000) so I can use a Fenwick tree [GUESS]. If there is no range, I use `SortedLeaderboard` (second class in the code). |
| Can `delta` be negative? | Yes, if the total stays inside the range. Otherwise `ValueError`. |
| Unknown player in `get_rank`? | Raise `KeyError`. |
| Do multiple threads call it? | Not by default. I add one lock at the end and say what it guards. |

## 4. Assumptions

- Player names are hashable and sortable (strings).
- `k` can be 0 or bigger than the player count.
- The top ranks matter more than exact numbers for a million players, so O(log) rank is the goal [GUESS].

## 5. Brute force

One dict `player -> score`. Every query scans or sorts the whole dict.

```python
class LeaderboardBrute:
    # Simple version: one dict, sort on every query.
    def __init__(self):
        self.score = {}

    def add_score(self, player, delta):
        # Add delta to the player's total. New players start at 0.
        self.score[player] = self.score.get(player, 0) + delta

    def get_rank(self, player):
        # Rank = 1 + number of players with a strictly higher score. Ties share a rank.
        mine = self.score[player]
        return 1 + sum(1 for s in self.score.values() if s > mine)

    def top_k(self, k):
        # Sort everything: higher score first, then smaller player name first.
        ordered = sorted(self.score.items(), key=lambda kv: (-kv[1], kv[0]))
        return [p for p, _ in ordered[:k]]


if __name__ == "__main__":
    lb = LeaderboardBrute()
    lb.add_score("amy", 50)
    lb.add_score("bob", 70)
    lb.add_score("cat", 70)
    assert lb.get_rank("bob") == 1
    assert lb.get_rank("cat") == 1
    assert lb.get_rank("amy") == 3
    assert lb.top_k(2) == ["bob", "cat"]
    print("brute force: all asserts passed")
```

Test run of the brute force:

```text
brute force: all asserts passed
```

`add_score` O(1). `get_rank` O(n). `top_k` O(n log n). Space O(n). Fine for a few hundred players, slow for a million.

## 6. Thought process to the better approach

1. Ask which call is called most. A leaderboard is read a lot, so `get_rank` should be fast.
2. Rank = 1 + how many players have a **higher** score. That is a count over score values. A Fenwick tree over scores 0..M counts "players with score <= v" in O(log M).
3. When a score changes, move the player: subtract 1 at the old score, add 1 at the new score. The `score` dict still stores the exact total.
4. Higher count = total players - count with score <= mine. Rank = 1 + that.
5. `top_k`: do not sort everyone. Use `heapq.nsmallest(k, ..., key=(-score, name))`. It is O(n log k). [GUESS: it is fine for the interview. For a very large n and frequent `top_k`, I would keep a sorted structure of (score, name) and read the first k.]
6. Thread safety: three steps in `add_score` (read old, update tree, write dict) are not atomic, even with the GIL. One `threading.Lock` guards `score` and `tree` together. Every public method takes it with `with`.
Trade-off to say: the tree needs a bounded score range. If scores are unbounded, I would use a balanced tree or a skip list, or sort scores offline.

## 7. Optimal solution (Python 3.12)

Dict plus Fenwick tree plus heap, behind one lock (class `Leaderboard`). Below it is `SortedLeaderboard`, the version with no score range. The test block cross-checks both on 2000 random steps, then runs a thread stress test that can fail: it passes with the real lock and fails without it.

```python
import bisect
import contextlib
import heapq
import random
import sys
import threading


class Leaderboard:
    # Scores are whole numbers in 0..max_score. The count tree is a Fenwick tree over score values.
    def __init__(self, max_score=100_000, lock=None):
        self.max_score = max_score
        # score[player] = current total.
        self.score = {}
        # tree[i] helps answer "how many players have score <= v" in O(log M).
        self.tree = [0] * (max_score + 2)
        # One lock guards score and tree together. The GIL does not make the multi-step update atomic.
        # A caller can pass another lock object. The test below passes a do-nothing lock to show the race.
        self.lock = lock if lock is not None else threading.Lock()

    def _update(self, value, delta):
        # Shift by 1 so score 0 maps to index 1.
        i = value + 1
        while i < len(self.tree):
            self.tree[i] += delta
            i += i & -i

    def _count_le(self, value):
        # Number of players whose score is <= value.
        i, total = value + 1, 0
        while i > 0:
            total += self.tree[i]
            i -= i & -i
        return total

    def add_score(self, player, delta):
        with self.lock:
            old = self.score.get(player)
            new = (old or 0) + delta
            # Reject a result outside the range we promised to support.
            if new < 0 or new > self.max_score:
                raise ValueError("score out of range")
            # Move the player from the old count slot to the new one.
            if old is not None:
                self._update(old, -1)
            self._update(new, +1)
            self.score[player] = new

    def get_rank(self, player):
        with self.lock:
            mine = self.score[player]
            # Players with a strictly higher score = all players minus those with score <= mine.
            return 1 + len(self.score) - self._count_le(mine)

    def top_k(self, k):
        with self.lock:
            # Heap of size k: O(n log k). Higher score first, then smaller name.
            best = heapq.nsmallest(k, self.score.items(), key=lambda kv: (-kv[1], kv[0]))
            return [p for p, _ in best]


class SortedLeaderboard:
    # No score range needed. A sorted list of (-score, name). Insert is O(n), rank is O(log n).
    def __init__(self):
        self.score = {}
        self.items = []

    def add_score(self, player, delta):
        old = self.score.get(player)
        new = (old or 0) + delta
        # Remove the old pair, then insert the new one, so the list stays sorted.
        if old is not None:
            del self.items[bisect.bisect_left(self.items, (-old, player))]
        bisect.insort(self.items, (-new, player))
        self.score[player] = new

    def get_rank(self, player):
        # Rank = 1 + number of players with a strictly higher score = first position with -score >= -mine.
        return 1 + bisect.bisect_left(self.items, (-self.score[player], ""))

    def top_k(self, k):
        return [p for _, p in self.items[:k]]


class _Slow:
    def __init__(self):
        self.s = {}

    def add(self, p, d):
        self.s[p] = self.s.get(p, 0) + d

    def rank(self, p):
        return 1 + sum(1 for v in self.s.values() if v > self.s[p])

    def top(self, k):
        return [p for p, _ in sorted(self.s.items(), key=lambda kv: (-kv[1], kv[0]))[:k]]


if __name__ == "__main__":
    lb = Leaderboard(max_score=1000)
    lb.add_score("amy", 50)
    lb.add_score("bob", 70)
    lb.add_score("cat", 70)
    assert lb.get_rank("bob") == 1 and lb.get_rank("cat") == 1
    assert lb.get_rank("amy") == 3
    assert lb.top_k(2) == ["bob", "cat"]
    # Edge: top_k larger than the player count.
    assert lb.top_k(10) == ["bob", "cat", "amy"]
    # Edge: top_k(0).
    assert lb.top_k(0) == []
    # Edge: amy catches up and ties for first.
    lb.add_score("amy", 20)
    assert lb.get_rank("amy") == 1
    assert lb.top_k(3) == ["amy", "bob", "cat"]
    # Edge: unknown player raises KeyError.
    try:
        lb.get_rank("zed")
        raise SystemExit("expected KeyError")
    except KeyError:
        pass
    # Edge: out-of-range score is rejected and does not change state.
    try:
        lb.add_score("amy", 10_000)
        raise SystemExit("expected ValueError")
    except ValueError:
        pass
    assert lb.get_rank("amy") == 1
    # Random cross-check against the sort-every-time version.
    random.seed(9)
    fast, slow = Leaderboard(max_score=5000), _Slow()
    names = [f"p{i:02d}" for i in range(30)]
    for _ in range(2000):
        p, d = random.choice(names), random.randint(0, 5)
        fast.add_score(p, d)
        slow.add(p, d)
        q = random.choice(list(slow.s))
        assert fast.get_rank(q) == slow.rank(q)
        k = random.randint(0, 8)
        assert fast.top_k(k) == slow.top(k)
    # Unbounded version: same answers as the sort-every-time version on random steps.
    srt, slow2 = SortedLeaderboard(), _Slow()
    for _ in range(2000):
        p, d = random.choice(names), random.randint(0, 5)
        srt.add_score(p, d)
        slow2.add(p, d)
        q = random.choice(list(slow2.s))
        assert srt.get_rank(q) == slow2.rank(q)
        k = random.randint(0, 8)
        assert srt.top_k(k) == slow2.top(k)

    # Thread test. Many players, many threads. Each add_score is a read, a tree update and a write.
    # A tiny switch interval makes Python swap threads often, so a missing lock shows up fast.
    sys.setswitchinterval(1e-6)

    def stress(board, players=8, n_threads=6, rounds=3000):
        pl = [f"p{i}" for i in range(players)]

        def work(seed):
            for i in range(rounds):
                board.add_score(pl[(i + seed) % players], 1)

        ts = [threading.Thread(target=work, args=(s,)) for s in range(n_threads)]
        for t in ts:
            t.start()
        # Join every thread before looking at the result.
        for t in ts:
            t.join()
        # Good run: no point is lost, and the tree holds one entry per player.
        total_ok = sum(board.score.values()) == n_threads * rounds
        tree_ok = board._count_le(board.max_score) == len(board.score)
        return total_ok and tree_ok

    # With the real lock the check must pass every time.
    for _ in range(5):
        assert stress(Leaderboard(max_score=100_000)), "locked version lost an update"
    # With a do-nothing lock the same check must FAIL at least once in 20 tries. This proves the test can fail.
    failures = sum(not stress(Leaderboard(max_score=100_000, lock=contextlib.nullcontext())) for _ in range(20))
    assert failures > 0, "test cannot detect a missing lock"
    print("edge cases ok; 2000 random steps match brute force (bounded and unbounded versions)")
    print(f"locked: 5 of 5 stress runs correct. No lock: {failures} of 20 runs lost updates (test can fail)")
    print("rank(amy) =", lb.get_rank("amy"), "| top_k(3) =", lb.top_k(3))
```

## 8. Dry run on a small input

Scores: amy 50, bob 70, cat 70. The tree counts players at each score.

```text
get_rank(bob): count(score <= 70) = 3, total = 3 -> higher = 0 -> rank 1
get_rank(amy): count(score <= 50) = 1, total = 3 -> higher = 2 -> rank 3
top_k(2): keys (-70,'bob'), (-70,'cat'), (-50,'amy') -> bob, cat
add_score(amy, 20): amy 70. old slot 50 loses 1, slot 70 gains 1
get_rank(amy) -> count(<=70) = 3 -> rank 1 (three-way tie)
```

## 9. Tests with edge cases

- `top_k(0)` is `[]`. `top_k(10)` with 3 players gives 3.
- Ties share a rank and sort by name.
- Unknown player raises `KeyError`.
- Out-of-range score raises `ValueError` and does not change state.
- 2000 random steps equal the sort-every-time version.
- Thread stress test: 6 threads, 8 players, 18000 adds. With the lock, no point is lost (5 of 5 runs). With a do-nothing lock, the same check fails (20 of 20 runs in my runs). The test asserts that it fails at least once, so it cannot pass by accident.
- `SortedLeaderboard` (no range) equals the sort-every-time version on 2000 random steps.
- `get_rank` on an unknown player raises `KeyError`. An interviewer may prefer `None`; I say which I chose.

Test run (real output of the code above):

```text
edge cases ok; 2000 random steps match brute force (bounded and unbounded versions)
locked: 5 of 5 stress runs correct. No lock: 20 of 20 runs lost updates (test can fail)
rank(amy) = 1 | top_k(3) = ['amy', 'bob', 'cat']
```

## 10. Complexity

|  | Brute force | Optimal |
|---|---|---|
| add_score | O(1) | O(log M) |
| get_rank | O(n) | O(log M) |
| top_k | O(n log n) | O(n log k) |
| Space | O(n) | O(n + M) |

n = players, M = max score, k = requested size.

## 11. The 45-minute round, minute by minute

| Minutes | What I do |
|---|---|
| 0-5 | Ask the clarifying questions. First: is the score range bounded? Then ties and threads. |
| 5-10 | Write the dict version and say the cost of each call. |
| 10-18 | Explain the Fenwick tree for rank and the heap for top_k. |
| 18-32 | Code the class. |
| 32-40 | Run the dry run and edge cases. Add the lock. |
| 40-45 | Follow-ups. |

## 12. Follow-ups with spoken answers

**What if scores are not bounded?**

A Fenwick tree needs a range, so I switch to `SortedLeaderboard`: a sorted list of (-score, name) kept with `bisect`. Rank is O(log n). An update is O(n) because the list shifts, but that shift is a fast memory move. A balanced tree with subtree sizes would make it O(log n) everywhere, and Python has none built in, so I would say that and keep the list.

**What if `top_k` is called all the time?**

Then `O(n log k)` each time hurts. I would keep a sorted structure of (score, name) pairs. Updates cost more, and `top_k` becomes O(k). That is the usual read-heavy versus write-heavy trade-off.

**What if rank must be unique (no shared ranks)?**

Order by (score high, name low). Rank is then the position in that order. The Fenwick tree needs one slot per (score, name). A sorted list or order-statistic tree is simpler.

**What does the thread test prove?**

That the lock is needed. I add 18000 points from 6 threads. Without the lock about a third of the points are lost; I paste that failing run below. With the lock, none are lost. A test that also passes without the lock proves nothing, so this one asserts that it can fail.

**Unknown player in get_rank?**

I raise KeyError. If you prefer, I can return None. I pick one and say it.

**Is the lock enough for many threads?**

It is correct but it serialises everything. With many readers I could use a reader-writer lock. I would first ask the interviewer which classes I may use, because I would have to build it from `Lock` and `Condition`.

**How would you scale to many servers?**

Shard players by hash. Each shard keeps its own top k. A global top k merges the shard lists. A global rank needs counts from every shard. [GUESS: this is design talk, not coded here.]

## 13. Common mistakes

- Sorting on every `get_rank` call.
- Using `>=` and counting the player's own tie group as higher.
- Updating the tree without removing the old score first.
- Assuming the GIL makes `add_score` atomic.
- No answer for `top_k` ties, so the output changes between runs.

## 14. Say it like this

> Before I code, I ask about ties, the score range and threads. I choose: ties share a rank, scores are whole numbers up to a limit, and one lock if we need threads.
> First version: a dict and a sort on every call. It is simple and slow for large boards.
> Better: rank is one plus the number of players with a higher score. I keep a Fenwick tree over score values. It counts players with score at most v in log time.
> On add_score I move the player in the tree from the old score to the new one.
> For top k, I use a heap of size k. That is n log k.
> With threads, add_score does several steps. The GIL does not make them one step, so I use one lock around the dict and the tree.
> The price is a bounded score range. If scores are unbounded, I would use an order-statistic tree. With no range, I use a sorted list and bisect.

## 15. Proof that the thread test can fail

The same stress test, with the lock replaced by a do-nothing lock (`contextlib.nullcontext()`) and a plain assert. This is the failing run. Real output:

```text
points added: 18000, points stored: 11808
Traceback (most recent call last):
  File "/Users/nvchinta/.kiro/crew/scratch/8065797c/aq3/race_demo.py", line 25, in <module>
    assert total == 18000, "lost update: the lock is missing"
           ^^^^^^^^^^^^^^
AssertionError: lost update: the lock is missing
```

The numbers change from run to run. I did not test the default switch interval, so I cannot say how often this race shows without it. The test calls `sys.setswitchinterval(1e-6)` to make threads swap often, and in my runs that was enough. I keep the locked version. The GIL protects one bytecode at a time. It does not make read, tree update and write one step.
