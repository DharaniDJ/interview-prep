# A09: Shared playground, one team at a time

Family: exclusion and reader-writer. Language: Python 3.12. The pack lists this as A9: "Shared playground: one team at a time, max 10 players concurrently; avoid starvation." (section 4).

Related files: [A03](A03-search-insert-delete-exclusion.md), [A04](A04-reader-writer-lock.md) (a team is like a "mode"), [A10](A10-resource-allocation-facility.md) (groups of people, policies). Lessons: [03-locks](../lessons/2-concurrency/03-locks.md), [05-condition-variables](../lessons/2-concurrency/05-condition-variables.md), [07-concurrency-bugs-and-deadlock](../lessons/2-concurrency/07-concurrency-bugs-and-deadlock.md).

## 1. The prompt

> A playground is shared by teams. At any time, only players of one team may be inside. At most 10 players may be inside at once. A player calls `enter(team)` and `leave(team)`. Make sure no team waits forever.

Real-life picture: a school playground with one rule. Red team plays, or blue team plays, never together. If red keeps sending kids in, blue never gets a turn. That is starvation.

## 2. What the interviewer tests

| They watch for | Why |
|---|---|
| Two rules in one check: same team and under 10 | State design. |
| Condition and `while` | Basics. |
| The starvation problem, found by you before they ask | Shows depth. |
| A fix that is simple: a FIFO queue of waiting players | Fairness without complex code. |
| Tests that prove the team rule and the 10 limit | Proof. |

## 3. Clarifying questions to ask (with default answers)

| Question | Default |
|---|---|
| Which classes may I use? | `Thread`, `Lock`, `Condition` only. |
| Do players of the same team play together? | Yes, up to 10. |
| Do I know the team when the player arrives? | Yes: `enter(team)`. |
| What does "avoid starvation" mean exactly? | A waiting player of team B enters before any player of team A who arrived later. |
| Is order inside one team important? | No. Players of one team may enter in any order. |
| Can a player leave without entering? | No: raise an error. |
| How many teams, players? | 5 teams, hundreds of players. |

## 4. Assumptions

- Team names compare with `==`.
- A player who enters will later leave (I use `with` to make sure).
- The GIL does not make multi-step updates atomic.

## 5. The API

```python
pg = Playground(capacity=10)
pg.enter(team)          # blocks until allowed
pg.leave(team)          # raises RuntimeError if team is not inside
with pg.visit(team):    # enter + leave in finally
    ...
```

## 6. The single-threaded version

**Brute force.** One global lock held for the whole visit. Safe, but only one player at a time. It breaks the "up to 10 players" part.

**Better.** Write only the rules, with no waiting. `try_enter(team)` returns `True` if the player may go in now:

- someone is inside and the team is different: no
- 10 are inside: no
- otherwise: yes, set the team and count + 1

`leave(team)` counts down and clears the team when the count is 0.

```python
MAX_PLAYERS = 10


# Single-threaded rules: no waiting, just yes or no.
class PlaygroundRules:
    def __init__(self, capacity=MAX_PLAYERS):
        self.capacity = capacity
        # Team that is inside now (None when empty) and how many players are inside.
        self.team = None
        self.inside = 0

    # try_enter: True if the player may go in right now.
    def try_enter(self, team):
        # Another team is inside: not allowed.
        if self.inside > 0 and self.team != team:
            return False
        # Full: not allowed.
        if self.inside >= self.capacity:
            return False
        self.team = team
        self.inside += 1
        return True

    def leave(self, team):
        if self.inside == 0 or self.team != team:
            raise RuntimeError("leave by a player who is not inside")
        self.inside -= 1
        # Last player out: the playground is free for any team.
        if self.inside == 0:
            self.team = None


if __name__ == "__main__":
    r = PlaygroundRules(capacity=2)
    assert r.try_enter("A") and r.try_enter("A")
    # Full.
    assert not r.try_enter("A")
    # Other team must wait.
    assert not r.try_enter("B")
    r.leave("A")
    r.leave("A")
    assert r.team is None and r.inside == 0
    assert r.try_enter("B")
    try:
        r.leave("A")
        raise AssertionError("expected RuntimeError")
    except RuntimeError:
        pass
    print("single-threaded rules: all asserts passed")
```

Test run:

```text
single-threaded rules: all asserts passed
```

## 7. The thought process to make it thread-safe

1. State: `team`, `inside`. Put them under one Condition.
2. First try: wait in a `while` until `try_enter` would say yes. This works but **starves**. Picture: team A has 3 players inside. Team B waits. New A players keep arriving, and each can enter at once because the team matches. `inside` never reaches 0. B waits forever.
3. Fix: a FIFO queue of tickets. A player may enter only if:
   - there is room (`inside < 10`), and
   - the playground is empty or it is their team, and
   - **nobody of another team is ahead of them in the queue.**
4. With rule 3, a late A player waits behind a waiting B player. The A players inside leave, the playground gets empty, B goes in. Then A players behind B wait for B to finish. Turns alternate in arrival order.
5. After a player enters, they leave the queue and we `notify_all`. The next player in the queue may now be allowed.
6. Use a small `_Ticket` object per waiting player. Do not use a list like `[team]`: `deque.remove` compares with `==`, and two equal lists make it remove the wrong waiter. I hit this bug in my own first draft: the test hung (see section 15).

```mermaid
sequenceDiagram
    participant A1 as A1 (inside)
    participant B as B1 (waiting)
    participant A2 as A2 (arrives later)
    A1->>Playground: enter(A) ok
    B->>Playground: enter(B) waits (team A inside)
    A2->>Playground: enter(A) waits (B is ahead)
    A1->>Playground: leave(A) -> empty
    Playground-->>B: B enters (head of queue)
    B->>Playground: leave(B)
    Playground-->>A2: A2 enters
```

## 8. The thread-safe code

```python
import threading
import time
from collections import deque

MAX_PLAYERS = 10


# ---------- Single-threaded version (no waiting, just the rules) ----------
class PlaygroundRules:
    def __init__(self, capacity=MAX_PLAYERS):
        self.capacity = capacity
        # Team that is inside now (None when empty) and how many players are inside.
        self.team = None
        self.inside = 0

    # try_enter: True if the player may go in right now.
    def try_enter(self, team):
        if self.inside > 0 and self.team != team:
            return False
        if self.inside >= self.capacity:
            return False
        self.team = team
        self.inside += 1
        return True

    def leave(self, team):
        if self.inside == 0 or self.team != team:
            raise RuntimeError("leave by a player who is not inside")
        self.inside -= 1
        if self.inside == 0:
            self.team = None


# ---------- Thread-safe version ----------
class _Ticket:
    # One waiting player. A class (not a list) so two tickets are never "equal":
    # deque.remove() compares with ==, and equal lists would remove the wrong one.
    def __init__(self, team):
        self.team = team


class Playground:
    """One team at a time, at most `capacity` players, strict arrival order across teams.

    One Condition lock guards: _team, _inside, _queue, _bypassed.

    bypass_limit = 0 is strict fairness. bypass_limit = K lets up to K players of the
    team inside enter ahead of a waiting player of another team (more throughput,
    but the other team waits a bit longer). K is a hard bound, so nobody starves.
    """

    def __init__(self, capacity=MAX_PLAYERS, bypass_limit=0):
        self._cond = threading.Condition(threading.Lock())
        self._capacity = capacity
        # Team that is inside now (None when empty).
        self._team = None
        # Number of players inside now.
        self._inside = 0
        # Waiting players in arrival order (tickets).
        self._queue = deque()
        self._bypass_limit = bypass_limit
        # How many players jumped ahead of a waiting other-team player since the
        # playground was last empty.
        self._bypassed = 0

    # Is a player of another team waiting ahead of this ticket?
    def _other_team_ahead(self, team, entry):
        for e in self._queue:
            if e is entry:
                return False
            if e.team != team:
                return True
        return False

    # A player may enter if: room is free, same team (or empty), and nobody of
    # ANOTHER team arrived before them. The last rule stops starvation.
    # Exception: with bypass_limit K, up to K same-team players may jump ahead.
    def _can_enter(self, team, entry):
        if self._inside >= self._capacity:
            return False
        if self._inside > 0 and self._team != team:
            return False
        if self._other_team_ahead(team, entry):
            return self._inside > 0 and self._bypassed < self._bypass_limit
        return True

    def enter(self, team):
        with self._cond:
            entry = _Ticket(team)
            self._queue.append(entry)
            try:
                while not self._can_enter(team, entry):
                    self._cond.wait()
                if self._other_team_ahead(team, entry):
                    self._bypassed += 1
                self._team = team
                self._inside += 1
            finally:
                self._queue.remove(entry)
                # Our leaving the queue may free players behind us.
                self._cond.notify_all()

    def leave(self, team):
        with self._cond:
            if self._inside == 0 or self._team != team:
                raise RuntimeError("leave by a player who is not inside")
            self._inside -= 1
            if self._inside == 0:
                self._team = None
                self._bypassed = 0
            self._cond.notify_all()

    def visit(self, team):
        return _Visit(self, team)

    def snapshot(self):
        with self._cond:
            return (self._team, self._inside, len(self._queue))


class _Visit:
    def __init__(self, pg, team):
        self._pg, self._team = pg, team

    def __enter__(self):
        self._pg.enter(self._team)
        return self

    def __exit__(self, *a):
        self._pg.leave(self._team)
        return False


# ---------------- tests ----------------
def wait_until(pred, timeout=5.0):
    end = time.monotonic() + timeout
    while not pred():
        assert time.monotonic() < end, "timed out waiting for state"
        time.sleep(0.001)


def run(fn):
    t = threading.Thread(target=fn)
    t.start()
    return t


def test_rules_single_thread():
    r = PlaygroundRules(capacity=2)
    assert r.try_enter("A") and r.try_enter("A")
    assert not r.try_enter("A")      # full
    assert not r.try_enter("B")      # other team
    r.leave("A"); r.leave("A")
    assert r.try_enter("B")
    try:
        r.leave("A")
        raise AssertionError("expected RuntimeError")
    except RuntimeError:
        pass


def test_capacity_and_same_team():
    pg = Playground(capacity=3)
    for _ in range(3):
        pg.enter("A")
    assert pg.snapshot() == ("A", 3, 0)
    got = []
    t = run(lambda: (pg.enter("A"), got.append(1), pg.leave("A")))
    wait_until(lambda: pg.snapshot()[2] == 1)
    assert got == []                  # 4th player waits: full
    pg.leave("A")
    t.join(5)
    assert got == [1] and not t.is_alive()
    pg.leave("A"); pg.leave("A")
    assert pg.snapshot() == (None, 0, 0)


def test_no_starvation_of_other_team():
    pg = Playground(capacity=10)
    log = []
    pg.enter("A")                                   # A1 inside
    tb = run(lambda: (pg.enter("B"), log.append("B"), pg.leave("B")))
    wait_until(lambda: pg.snapshot()[2] == 1)       # B is waiting
    # Later A players arrive. They must NOT jump ahead of B.
    ta = []
    for i in range(3):
        n = pg.snapshot()[2]
        ta.append(run(lambda i=i: (pg.enter("A"), log.append("A%d" % (i + 2)), pg.leave("A"))))
        wait_until(lambda: pg.snapshot()[2] == n + 1)
    assert log == []                                # nobody got in yet
    pg.leave("A")                                   # A1 leaves -> playground empty
    for t in [tb] + ta:
        t.join(5)
        assert not t.is_alive()
    assert log[0] == "B" and sorted(log[1:]) == ["A2", "A3", "A4"], log
    print("order after A1 left:", log)


def test_bypass_limit():
    pg = Playground(capacity=10, bypass_limit=2)
    log = []
    pg.enter("A")                                   # A1 inside
    tb = run(lambda: (pg.enter("B"), log.append("B"), pg.leave("B")))
    wait_until(lambda: pg.snapshot()[2] == 1)       # B waits
    # A2 and A3 may jump ahead of B (limit 2). They stay inside.
    for _ in range(2):
        pg.enter("A")
    assert pg.snapshot() == ("A", 3, 1)
    # A4 is the third jumper. It must wait behind B.
    t4 = run(lambda: (pg.enter("A"), log.append("A4"), pg.leave("A")))
    wait_until(lambda: pg.snapshot()[2] == 2)
    time.sleep(0.05)
    assert log == [] and pg.snapshot() == ("A", 3, 2)
    for _ in range(3):
        pg.leave("A")
    tb.join(5); t4.join(5)
    assert not tb.is_alive() and not t4.is_alive()
    assert log == ["B", "A4"], log
    # With limit 0 the second player already waits.
    strict = Playground(capacity=10, bypass_limit=0)
    strict.enter("A")
    tb2 = run(lambda: (strict.enter("B"), strict.leave("B")))
    wait_until(lambda: strict.snapshot()[2] == 1)
    t2 = run(lambda: (strict.enter("A"), strict.leave("A")))
    wait_until(lambda: strict.snapshot()[2] == 2)
    assert strict.snapshot() == ("A", 1, 2)
    strict.leave("A")
    tb2.join(5); t2.join(5)
    assert not tb2.is_alive() and not t2.is_alive()
    print("bypass limit ok: A2, A3 jumped ahead of B, A4 waited, order:", log)


def test_stress():
    pg = Playground(capacity=10)
    chk = threading.Lock()
    st = {"in": 0, "max": 0, "bad": 0, "teams": set()}
    errors = []

    def player(team, rounds):
        try:
            for _ in range(rounds):
                with pg.visit(team):
                    with chk:
                        st["in"] += 1
                        st["max"] = max(st["max"], st["in"])
                        st["teams"].add(team)
                        if st["in"] > 10 or len(st["teams"]) > 1:
                            st["bad"] += 1
                    time.sleep(0.0005)
                    with chk:
                        st["in"] -= 1
                        if st["in"] == 0:
                            st["teams"].clear()
        except Exception as ex:
            errors.append(ex)

    ts = [run(lambda t=t: player("team%d" % (i % 5), 15))
          for i, t in enumerate(range(40))]
    for t in ts:
        t.join(60)
    assert all(not t.is_alive() for t in ts), "deadlock"
    assert not errors and st["bad"] == 0, (st, errors)
    assert 1 <= st["max"] <= 10
    assert pg.snapshot() == (None, 0, 0)
    print("stress ok: 40 players, 5 teams, max inside=%d, bad=%d" % (st["max"], st["bad"]))


def test_burst_one_team_hits_limit():
    pg = Playground(capacity=10)
    chk = threading.Lock()
    st = {"in": 0, "max": 0}

    def p():
        with pg.visit("A"):
            with chk:
                st["in"] += 1
                st["max"] = max(st["max"], st["in"])
            time.sleep(0.02)
            with chk:
                st["in"] -= 1
    ts = [run(p) for _ in range(25)]
    for t in ts:
        t.join(30)
    assert all(not t.is_alive() for t in ts)
    assert st["max"] == 10, st
    print("burst ok: 25 players of one team, max inside =", st["max"])


if __name__ == "__main__":
    test_rules_single_thread()
    test_burst_one_team_hits_limit()
    test_bypass_limit()
    test_capacity_and_same_team()
    test_no_starvation_of_other_team()
    test_stress()
    print("all asserts passed")
```

## 9. What each lock guards, and why no deadlock or starvation

| Thing | Guarded by | Why |
|---|---|---|
| `_team`, `_inside`, `_queue` | `_cond` | They are read and changed together. |

**No deadlock.** One lock, short sections, no second lock. A waiting player waits only for players already inside. Players inside never wait for anyone (they only call `leave` in `finally`), so they always leave.

**No starvation.** The queue is in arrival order. A player is blocked by (a) a full playground, which clears as players leave, (b) another team inside, which clears when the playground empties, or (c) an earlier player of another team. In case (c) that earlier player is closer to the head, so the chain is finite. There is no new arrival that can jump over a waiting player of another team.

Honest limit: this is only fair across teams. Inside one team, a later player may enter before an earlier one if there is a free slot and both are allowed at the same moment (both pass the check). That is fine for this prompt. This is a fact about the code: every same-team ticket passes the check at the same time. [GUESS] Strict order inside a team would need "head of the queue only", at the cost of less parallelism.

Another cost: a long steady stream of teams alternating (A, B, A, B) keeps `inside` small, so the 10-slot limit is rarely used. Fairness vs throughput is a trade-off. The stress test below shows it: the maximum inside was only 1 or 2 in the mixed run, and 10 when one team arrives in a burst.

## 10. Dry run

Capacity 10. Queue is shown as `[...]`.

| Step | Event | Inside | Queue |
|---|---|---|---|
| 1 | A1 enters | A: 1 | [] |
| 2 | B1 arrives: other team inside | A: 1 | [B1] |
| 3 | A2 arrives: B1 (other team) is ahead | A: 1 | [B1, A2] |
| 4 | A3 arrives: same | A: 1 | [B1, A2, A3] |
| 5 | A1 leaves: empty | none | [B1, A2, A3] |
| 6 | B1 is head and the playground is empty: enters | B: 1 | [A2, A3] |
| 7 | B1 leaves | none | [A2, A3] |
| 8 | A2 and A3 enter (no other team ahead) | A: 2 | [] |

This is `test_no_starvation_of_other_team`: B enters first, then the A players.

## 11. Tests

- **Rules, one thread:** `PlaygroundRules` with capacity 2: third player refused, other team refused, leave by a stranger raises.
- **Capacity and same team:** capacity 3. The fourth player waits (checked by polling the queue length), then enters after one leaves.
- **No starvation:** the dry run above, with real threads.
- **Burst:** 25 players of one team, each inside for 20 ms. Max inside must equal 10.
- **Stress:** 40 players, 5 teams, 15 visits each. A checker (its own lock) counts players inside and teams inside. It flags more than 10 or more than 1 team. At the end the playground is empty and every thread joined. This test proves the one-team rule. It does **not** prove the 10-player limit: with strict order and 5 teams the maximum inside was 1 or 2. The limit is proven by the burst test.
- **Bypass limit:** `test_bypass_limit` (see section 14A).

Test run (real output, Python 3.12.9, 60 second limit; 10 of 10 runs passed):

```text
burst ok: 25 players of one team, max inside = 10
bypass limit ok: A2, A3 jumped ahead of B, A4 waited, order: ['B', 'A4']
order after A1 left: ['B', 'A4', 'A3', 'A2']
stress ok: 40 players, 5 teams, max inside=1, bad=0
all asserts passed
```

The order of A2, A3, A4 after B changes between runs, because they all pass the check at the same moment. B always comes first.

## 12. Time and space complexity

| Part | Compute | Waiting |
|---|---|---|
| `enter` check | O(w): scans the queue up to its own ticket (w = waiting players) | Waits for the other team or for room. |
| `leave` | O(1), plus `notify_all` waking w threads: O(w) | none |
| Space | O(w) tickets + O(1) state | |

`shortcut:` for thousands of waiting players, keep one queue per team and a global arrival number. A player is blocked if the oldest waiting ticket of another team has a smaller number. That makes the check O(teams).

## 13. How to present it in a 45-minute round

| Minute | What to do |
|---|---|
| 0-5 | Clarify. Ask which classes. Draw the two rules. |
| 5-10 | Brute force (one lock for the visit). Single-threaded `try_enter`. |
| 10-18 | Condition version with a `while`. Say out loud: "this can starve". Give the A-keeps-coming picture. |
| 18-30 | Add the FIFO ticket and the "no other team ahead" rule. |
| 30-35 | Dry run (the table above). |
| 35-43 | Tests: capacity, starvation order, stress with N threads. Run. |
| 43-45 | Complexity and follow-ups. |

## 14. Follow-ups, with spoken answers

**Q: Why does the first version starve?**
"Players of the current team can always enter when there is room. So `inside` may never become zero. The other team never gets a turn. The queue fixes it because a later player cannot jump over an earlier player of another team."

**Q: Strict fairness costs throughput. Can you do better?**
"Yes. Picture A inside with room left, B waiting, and more A players arriving. Under strict order they all wait behind B, so the playground is mostly empty. I add a bound K: up to K same-team players may jump ahead of a waiting player of another team. After K jumps, new A players wait behind B. K is a hard number, so B still cannot starve. K = 0 is the strict version."

**Q: Is it fully fair?**
"Across teams, yes. Inside a team, order is not strict. If I need strict order I allow only the head of the queue to enter. That is simpler but allows less parallelism."

**Q: How do you scale to 100 teams?**
"The check scans the queue. I would keep a counter for arrival order and one queue per team. A player is blocked only if another team's oldest waiter is older. Also one Condition per team can avoid waking everybody."

**Q: Memory limits?**
"One ticket per waiting player. If waiting players can grow without bound, I would cap the queue and make `enter` fail fast or accept a timeout."

**Q: Exceptions?**
"`with pg.visit(team)` always calls `leave` in `finally`. If a thread is interrupted while waiting, my `finally` removes its ticket and wakes the others."

**Q: Timeouts?**
"Compute a deadline with `time.monotonic()`, and use `wait(remaining)`. On timeout, remove the ticket in `finally` and call `notify_all`. Other players may have been waiting behind it."

**Q: Shutdown?**
"A `closed` flag. `enter` raises when closed. `close()` sets it and calls `notify_all`. Players who are inside still call `leave`. Then I join the threads."

**Q: Different team sizes or priorities?**
"See [A10](A10-resource-allocation-facility.md): requests with sizes and different policies."

## 14A. The bypass limit (fairness versus throughput)

Strict order has a cost. Queue `[B, A2, A3]` with A inside and room left: A2 and A3 wait behind B, even though they would fit. `Playground(bypass_limit=K)` lets up to K players of the team inside enter ahead of a waiting other-team player. The count resets when the playground is empty. K = 0 gives the code above.

What guards it: `_bypassed` is under the same Condition lock as the other state. The bypass is allowed only while a player of the team is already inside, so a free playground is never taken from a waiting player.

What the test guards: `test_bypass_limit` has A1 inside, B waiting, K = 2. A2 and A3 enter at once. A4 must wait (its ticket queues behind B). When all A players leave, the order is B then A4. A second part checks that K = 0 makes the second A player wait.

Break test: I removed the `_bypassed < _bypass_limit` check. A4 entered at once and `test_bypass_limit` failed (it timed out waiting for A4 to queue). Restored: 10 of 10 runs pass.

## 15. Common mistakes

| Mistake | What goes wrong |
|---|---|
| No fairness rule | The other team starves. |
| `deque.remove(entry)` where entries can be equal (for example `[team]`) | It removes another waiter's entry. That waiter never finds itself in the queue and sleeps forever. My first draft did this and the stress test hung until the time limit killed it. Use one object per waiter. |
| `if` instead of `while` | Wrong entry after a wakeup. |
| `notify` instead of `notify_all` | The head of the queue may not be the thread that woke. |
| Not clearing `team` when `inside` reaches 0 | The playground looks locked to other teams. |
| No error on stray `leave` | Counts go negative. |
| Holding the lock while the player plays | Only one player at a time. |

## 16. "Say it like this"

"Let me say the rules. Only one team inside at a time. At most ten players. No team waits forever.

First I ask which classes I may use. I use a Lock and a Condition.

The simple rule is: a player may enter if there is room and the playground is empty or has their team. That is correct for safety, but it can starve. If team A keeps sending players, the playground never gets empty, and team B waits forever.

My fix is a queue in arrival order. A player may enter only if there is room, the team matches or the playground is empty, and no player of another team is ahead in the queue. Then a late A player waits behind a waiting B player. When the A players inside leave, B enters.

Each waiting player has its own ticket object, and I remove it in finally. I use a while loop around the wait, and notify_all when someone enters or leaves. One lock guards the team, the count and the queue. I never take a second lock, so there is no deadlock.

I will test it with forty threads and a checker that counts who is inside."

---

Sources used: the pack (section 4 row A9); the Python handoff (a lead, group-access synchronization is mentioned as a research lead only); OSTEP chapter 30 on `while` loops and Mesa semantics (threads-cv.pdf) and chapter 31 section 31.5 on starvation (threads-sema.pdf).
