# A15: Ticket booking with seat holds

Family: booking and consistency. Source: pack System Coding bank, row A15. Difficulty in the pack: Hard `[CONFIRM against the PDF page: the pack table is scrambled in the text export]`. Tier: not tiered.

Back to the [questions index](00-index.md). Related: [A10 resource allocation facility](A10-resource-allocation-facility.md), [A06 parking lot](A06-parking-lot-car-truck.md), [lesson: locks](../lessons/2-concurrency/03-locks.md), [lesson: time keeping and clocks](../lessons/1-virtualization/07-time-keeping-and-clocks.md).

Source: pack bank A15: "Ticket-booking system with concurrency constraints." The pack gives no more detail. So the hold and expiry rules below are my own reading of the prompt `[GUESS]`. Ask the interviewer to confirm them.

## 1. The prompt

"Build a ticket booking system. Users pick seats. A seat is held for a short time while the user pays. If the user pays in time, the seat is booked. If not, the hold expires and the seat is free again. Never sell a seat twice."

## 2. What the interviewer tests

| They watch for | Why |
|---|---|
| No double booking | The core invariant. |
| All-or-nothing for several seats | A user who wants seats 4 and 5 must not hold only seat 4. |
| Hold expiry, and confirm after expiry fails | The time rule. |
| Who may confirm | Only the user who holds. |
| Clock choice | Monotonic time, and a fake clock for tests. |
| Cleaning expired holds | Lazy or a background thread. |

## 3. Clarifying questions (with defaults)

First, ask what "concurrency constraints" means. It could mean (a) a plain race: many buyers, one seat, first wins; (b) seat holds with expiry (my main design); (c) limits, such as at most K seats per user. If it is (a), the answer is one lock around `if seat is free: mark it booked`. That is `book(user, seat)` in the code. State it first, then add holds.

| Question | Default |
|---|---|
| Hold length? | A parameter. Default 5 seconds in code (real life: minutes). |
| Hold several seats in one call? | Yes, all or nothing. |
| What if one seat is taken? | Raise an error. Hold nothing. |
| Can the same user extend a hold? | No (follow-up). |
| Can one user hold every seat? | No. Limits: `max_user_held` per user and `max_total_held` for everyone. Default: no limit. |
| Confirm called twice (payment retry)? | Same user, same hold id: same answer. Another user: error. |
| Seat numbers that are not ints? | `BookingError`. |
| Does `confirm` after expiry work? | No. Error. |
| Do I need a waiting list? | No. |
| Background cleanup thread? | No. Clean lazily on each call. |
| Do seats have types or prices? | No. Seats are numbers 0 to N-1. |

## 4. Assumptions

- One process, many threads. The system is the single source of truth.
- Time comes from `time.monotonic()`. Wall-clock time can jump (a clock change), which would expire holds wrongly or never.
- The GIL does not make "check seats, then mark them" atomic.
- Payment happens elsewhere. `confirm` is called after it succeeds.

## 5. The API

```text
TicketBooking(n_seats, hold_seconds, clock=time.monotonic, max_user_held=None, max_total_held=None)
hold(user, seats) -> hold_id            all or nothing; raises BookingError
confirm(user, hold_id) -> seats          raises if expired, unknown or not yours; repeat by the same user returns the same seats
book(user, seat)                         plain reading: book one seat now, no hold
release(user, hold_id) -> bool           give the seats back early
available() -> list of free seats
booked() -> {seat: user}
```

## 6. The single-threaded version

### Brute force

Each seat has a state: free, held (with a deadline), booked. On every call, scan all seats and free the ones whose deadline passed. O(N) per call. Easy to get right.

### Better

Keep a dict of seat states and a **min-heap** of `(expires_at, hold_id)`. On each call, pop from the heap while the top has expired, and free those seats. The cost is only for holds that really expired. Heap entries for confirmed or released holds stay in the heap, but they are skipped, because their `hold_id` is no longer in `_holds`. `[GUESS]` The interviewer may prefer a background reaper thread. Lazy cleaning avoids a thread, and `available()` is still always right because it cleans first.

```mermaid
stateDiagram-v2
  [*] --> Free
  Free --> Held: hold()
  Held --> Booked: confirm() before expiry
  Held --> Free: release() or expiry
  Booked --> [*]
```

## 7. Thought process: make it thread-safe

1. Shared: seat states, the holds dict, the heap, the id counter.
2. Race: two users both check seat 7 is free, then both hold it. Check and mark must be one atomic step.
3. One lock for all of it. The seat map, the holds and the heap must agree with each other.
4. All-or-nothing: check *every* seat first, then mark them all. Both happen under the same lock. If a check fails, nothing was marked, so there is nothing to undo.
5. Expiry check inside the lock at the start of each call. Otherwise `confirm` could run on a hold that expired a moment ago, and the seat could already be held by someone else.
6. `confirm` checks the owner. Otherwise any user can book with someone else's hold id.
7. Inject the clock. Tests can then move time by hand and have no sleeps.
8. No `Timer` and no background thread: fewer things to shut down.

## 8. The thread-safe code

```python
import heapq
import threading
import time


class BookingError(Exception):
    pass


# One lock guards ALL of: _seat_state, _holds, _expiry_heap, _next_id,
# _held_count, _confirmed.
# Seat state: absent = free, ("held", hold_id), ("booked", user).
# Expiry is lazy: every public call first drops holds whose time is up.
class TicketBooking:
    # max_user_held: most seats one user may hold (not yet booked) at once.
    # max_total_held: most seats held by everyone together.
    def __init__(self, n_seats, hold_seconds=5.0, clock=time.monotonic,
                 max_user_held=None, max_total_held=None):
        self._n = n_seats
        self._max_user = max_user_held
        self._max_total = max_total_held
        # user -> seats currently held. Guarded by _lock.
        self._held_count = {}
        # hold_id -> (user, seats) for holds already confirmed (makes confirm idempotent).
        self._confirmed = {}
        self._ttl = hold_seconds
        self._clock = clock
        self._lock = threading.Lock()
        self._seat_state = {}
        # hold_id -> (user, seats, expires_at)
        self._holds = {}
        # (expires_at, hold_id); entries may be stale (confirmed or released).
        self._expiry_heap = []
        self._next_id = 1

    # Lock held. Remove expired holds and free their seats.
    def _expire(self):
        now = self._clock()
        while self._expiry_heap and self._expiry_heap[0][0] <= now:
            _, hid = heapq.heappop(self._expiry_heap)
            hold = self._holds.pop(hid, None)
            if hold:
                for s in hold[1]:
                    del self._seat_state[s]
                self._uncount(hold[0], len(hold[1]))

    # Lock held. Lower the held-seat count of a user.
    def _uncount(self, user, n):
        left = self._held_count[user] - n
        if left:
            self._held_count[user] = left
        else:
            del self._held_count[user]

    # All-or-nothing: hold every seat or none. Returns a hold id.
    def hold(self, user, seats):
        seats = self._clean(seats)
        with self._lock:
            self._expire()
            if any(s in self._seat_state for s in seats):
                raise BookingError("seat not available")
            if (self._max_user is not None
                    and self._held_count.get(user, 0) + len(seats) > self._max_user):
                raise BookingError("too many seats held by this user")
            if (self._max_total is not None
                    and sum(self._held_count.values()) + len(seats) > self._max_total):
                raise BookingError("too many seats held in total")
            self._held_count[user] = self._held_count.get(user, 0) + len(seats)
            hid = self._next_id
            self._next_id += 1
            expires = self._clock() + self._ttl
            for s in seats:
                self._seat_state[s] = ("held", hid)
            self._holds[hid] = (user, seats, expires)
            heapq.heappush(self._expiry_heap, (expires, hid))
            return hid

    # Input check: a non-empty list of ints inside 0..N-1. Sorted, no repeats.
    def _clean(self, seats):
        try:
            seats = sorted(set(seats))
        except TypeError:
            raise BookingError("bad seat number")
        if (not seats or any(type(x) is not int for x in seats)
                or seats[0] < 0 or seats[-1] >= self._n):
            raise BookingError("bad seat number")
        return seats

    # Plain reading of the prompt: book one seat now, no hold. One locked step.
    def book(self, user, seat):
        seat = self._clean([seat])[0]
        with self._lock:
            self._expire()
            if seat in self._seat_state:
                raise BookingError("seat not available")
            self._seat_state[seat] = ("booked", user)

    # Turn a live hold into a booking. Fails if the hold expired or is not yours.
    def confirm(self, user, hold_id):
        with self._lock:
            self._expire()
            hold = self._holds.get(hold_id)
            if hold is None:
                # Same user retrying after a lost reply gets the same answer.
                done = self._confirmed.get(hold_id)
                if done is not None and done[0] == user:
                    return list(done[1])
                raise BookingError("hold expired or unknown")
            if hold[0] != user:
                raise BookingError("not your hold")
            del self._holds[hold_id]
            self._uncount(user, len(hold[1]))
            for s in hold[1]:
                self._seat_state[s] = ("booked", user)
            self._confirmed[hold_id] = (user, list(hold[1]))
            return list(hold[1])

    # Give the seats back early. Returns False if the hold is gone.
    def release(self, user, hold_id):
        with self._lock:
            self._expire()
            hold = self._holds.get(hold_id)
            if hold is None or hold[0] != user:
                return False
            del self._holds[hold_id]
            for s in hold[1]:
                del self._seat_state[s]
            self._uncount(user, len(hold[1]))
            return True

    def available(self):
        with self._lock:
            self._expire()
            return [s for s in range(self._n) if s not in self._seat_state]

    def booked(self):
        with self._lock:
            return {s: st[1] for s, st in self._seat_state.items() if st[0] == "booked"}


class FakeClock:
    def __init__(self):
        self.t = 0.0

    def __call__(self):
        return self.t


if __name__ == "__main__":
    # Single-threaded flow with a fake clock.
    clk = FakeClock()
    tb = TicketBooking(5, hold_seconds=10, clock=clk)
    h1 = tb.hold("ann", [0, 1])
    try:
        tb.hold("bob", [1, 2])
        assert False
    except BookingError:
        pass
    assert tb.available() == [2, 3, 4], "failed hold must not keep seat 2"
    assert tb.confirm("ann", h1) == [0, 1]
    assert tb.booked() == {0: "ann", 1: "ann"}

    # Expiry: bob's hold ends, carl can take the seat, bob's confirm fails.
    h2 = tb.hold("bob", [2])
    clk.t = 9.9
    assert tb.available() == [3, 4]
    clk.t = 10.0
    assert tb.available() == [2, 3, 4]
    h3 = tb.hold("carl", [2])
    try:
        tb.confirm("bob", h2)
        assert False
    except BookingError:
        pass
    assert tb.confirm("carl", h3) == [2]

    # Wrong user, release, bad seats.
    h4 = tb.hold("dan", [3])
    try:
        tb.confirm("eve", h4)
        assert False
    except BookingError:
        pass
    assert tb.release("dan", h4) and not tb.release("dan", h4)
    for bad in ([], [-1], [5]):
        try:
            tb.hold("x", bad)
            assert False
        except BookingError:
            pass

    # Plain book(seat): two users, one seat, first wins.
    tb2 = TicketBooking(3, clock=clk)
    tb2.book("ann", 0)
    try:
        tb2.book("bob", 0)
        assert False
    except BookingError:
        pass
    assert tb2.booked() == {0: "ann"}

    # Input check: seats must be ints.
    for bad in (["a"], [1.5], [None], 5):
        try:
            tb2.hold("x", bad)
            assert False
        except BookingError:
            pass

    # Hold limits, with the fake clock: one user cannot hold everything.
    clk.t = 100.0
    lim = TicketBooking(10, hold_seconds=10, clock=clk, max_user_held=3, max_total_held=5)
    h = lim.hold("evil", [0, 1, 2])
    try:
        lim.hold("evil", [3])
        assert False
    except BookingError:
        pass
    lim.hold("amy", [4, 5])
    try:
        lim.hold("bo", [6])
        assert False, "total limit is 5"
    except BookingError:
        pass
    # Confirm frees the user's allowance. Expiry frees it too.
    lim.confirm("evil", h)
    lim.hold("evil", [7, 8, 9])
    clk.t = 111.0
    lim.hold("bo", [6])

    # Confirm twice by the same user gives the same answer. Another user is refused.
    c1 = TicketBooking(3, clock=clk)
    hid = c1.hold("ann", [0])
    assert c1.confirm("ann", hid) == [0] and c1.confirm("ann", hid) == [0]
    try:
        c1.confirm("bob", hid)
        assert False
    except BookingError:
        pass

    # Stress: 16 threads fight for 50 seats (real clock, short hold).
    tb = TicketBooking(50, hold_seconds=0.05)
    wins, wlock = [], threading.Lock()
    expired_confirms = []
    import random

    def buyer(seed):
        rnd = random.Random(seed)
        for _ in range(300):
            seats = rnd.sample(range(50), rnd.choice([1, 2, 3]))
            try:
                hid = tb.hold(f"u{seed}", seats)
            except BookingError:
                continue
            if rnd.random() < 0.5:
                # Sometimes wait past the hold time so the expiry path runs.
                if rnd.random() < 0.3:
                    time.sleep(0.06)
                try:
                    got = tb.confirm(f"u{seed}", hid)
                except BookingError:
                    with wlock:
                        expired_confirms.append(1)
                    continue
                with wlock:
                    wins.extend(got)
            else:
                tb.release(f"u{seed}", hid)

    ts = [threading.Thread(target=buyer, args=(k,)) for k in range(16)]
    for t in ts:
        t.start()
    for t in ts:
        t.join(60)
    assert not any(t.is_alive() for t in ts), "a buyer is stuck"
    assert expired_confirms, "the expiry path was never hit"
    assert len(wins) == len(set(wins)), "double booking!"
    assert sorted(wins) == sorted(tb.booked()), "booked map disagrees with confirms"
    time.sleep(0.1)
    free = set(tb.available())
    assert free | set(tb.booked()) == set(range(50)) and not free & set(tb.booked())
    print(f"A15 all tests passed ({len(wins)} seats sold, none twice; "
          f"{len(expired_confirms)} confirms failed after expiry)")
```

## 9. What each lock guards, and why no deadlock or starvation

| Lock | Guards |
|---|---|
| `TicketBooking._lock` | `_seat_state`, `_holds`, `_expiry_heap`, `_next_id`, `_held_count`, `_confirmed` |

**No deadlock.** One lock. `_expire` is a private helper that does not lock again.

**Starvation.** Python's `Lock` is not fair. A user can lose repeatedly to others, but nothing waits for a long time, because every call is short and none of them blocks. A user who loses a seat gets an error at once, and can try other seats. There is no waiting queue, so nobody sits in line forever.

**Why not one lock per seat?** All-or-nothing over several seats needs several locks. You must take them in seat order, or you can deadlock. One lock is simpler. If it becomes the bottleneck, shard by seat range (follow-up).

## 10. Dry run

5 seats, hold = 10 s, fake clock.

| Time | Call | Result | Seat states |
|---|---|---|---|
| 0 | ann hold [0,1] | hold 1 | 0,1 held |
| 0 | bob hold [1,2] | error: seat 1 not available | seat 2 stays free |
| 0 | ann confirm 1 | [0,1] | 0,1 booked |
| 0 | bob hold [2] | hold 2 | 2 held until t=10 |
| 9.9 | available | [3,4] | still held |
| 10.0 | available | [2,3,4] | hold expired |
| 10.0 | carl hold [2] | hold 3 | 2 held by carl |
| 10.0 | bob confirm 2 | error: hold expired | |
| 10.0 | carl confirm 3 | [2] | 2 booked |

## 11. Tests (real output)

The script checks:

1. The dry run above, with a fake clock (no sleeping).
2. A failed hold leaves no seat held.
3. Confirm by the wrong user fails. Release works once, then returns `False`.
4. Bad seat numbers (empty list, negative, too large) raise.
5. Plain `book(user, seat)`: two users, one seat, first wins. Seats that are not ints raise `BookingError`.
6. Limits with the fake clock: one user cannot hold more than 3 seats; everyone together not more than 5; confirm and expiry give the allowance back.
7. Confirm twice by the same user returns the same seats; another user is refused.
8. Stress: 16 threads, 300 tries each, on 50 seats with a real 0.05 s hold. Each thread picks 1 to 3 random seats, then confirms or releases at random. About 30 percent of the time a thread waits past the hold time first, so the expiry path runs. The test asserts that at least one confirm failed by expiry, and that no buyer thread is stuck. At the end: no seat was confirmed twice, the confirmed seats equal the `booked()` map, and free plus booked seats cover all 50 with no overlap.

Test run:

```text
A15 all tests passed (48 seats sold, none twice; 11 confirms failed after expiry)
```

## 12. Complexity

| Operation | Compute | Waiting |
|---|---|---|
| `hold` of k seats | O(k log H) for H live holds (heap push), plus any expired holds cleaned | lock wait only |
| `confirm`, `release` | O(k) | lock wait only |
| `_expire` | O(E log H) for E holds that expired | |
| `available` | O(N) | |
| Space | O(N + H) | |

No call blocks for a business reason. The only waiting is for the lock.

## 13. How to present in a 45-minute round

| Minutes | What you do |
|---|---|
| 0-5 | Clarify hold rules, all-or-nothing, expiry, who confirms. |
| 5-10 | State the invariant: a seat is free, held by one hold, or booked by one user. |
| 10-18 | Single-threaded states + expiry (scan first, heap as the better way). |
| 18-30 | One lock. Atomic check-all-then-mark-all. Lazy expiry. Owner check. |
| 30-38 | Fake clock tests and the stress test. |
| 38-45 | Follow-ups: reaper thread, sharding, extend hold, many machines. |

## 14. Follow-ups with spoken answers

**Lazy expiry vs a background thread.** "Lazy: every call first frees expired holds. No extra thread, and answers are always right. A reaper thread frees seats on time even when nobody calls, but needs a stop flag, a join, and a Condition to sleep until the next deadline. I would start lazy."

**Double booking proof.** "A seat enters `booked` only from `confirm`. `confirm` needs a live hold on that seat. A seat has at most one hold, because `hold` checks all seats under the lock. So a seat has at most one owner."

**Timeouts.** "The hold *is* the timeout. For a user waiting on a lock, there is none, because calls are short. If I add blocking, I would use a deadline from `monotonic()`."

**Clock.** "`time.monotonic()` never goes back. Wall time can. The fake clock in my tests makes expiry exact: at 9.9 the hold is alive, at 10.0 it is gone."

**Scale.** "Many seats and many shows: one booking object per show, so shows do not block each other. Within a show, shard seats by section. A hold across sections takes the locks in section order. Across machines, use a database transaction or a conditional update on the seat row, and the same hold-with-deadline idea."

**Memory limits.** "State is O(N + H). Expired holds are removed, so holds do not pile up. Stale heap entries for confirmed holds stay until their time passes. If that matters, remove them on confirm with a lazy-delete counter."

**Exceptions.** "`hold` checks everything before it changes anything, so an error leaves no half-hold. `with self._lock` releases the lock on any error."

**Fairness.** "Whoever takes the lock first wins the seat. That is first come, first served by lock order, which is not exactly arrival order. If strict order matters, put requests in a FIFO queue and have one thread apply them."

**Limits on holds.** "Without a limit, one user can hold every seat and sell nothing. I count held seats per user under the same lock. `hold` refuses a request that would pass `max_user_held` or `max_total_held`. Confirm, release and expiry lower the count. Test 6 shows it."

**Idempotent confirm.** "A payment can retry. I keep `_confirmed[hold_id] = (user, seats)`. A second confirm by the same user returns the same seats. Another user is refused. Memory: this dict grows with each booking, so I would drop entries after a time `[GUESS]`."

**Plain `book(seat)`.** "If the prompt is only about the race, `book` is one locked step: expire, check the seat, mark it booked. Two threads on one seat: one wins, one gets an error."

**Extending a hold.** "Under the lock, check the owner and that the hold is live. Then replace the deadline and push a new heap entry. The old entry is stale. When it pops, I compare its time with the stored deadline and skip if they differ."

**Shutdown.** "No threads of mine, so nothing to join. With a reaper, set a stop flag, notify, join."

## 15. Common mistakes

- Checking seats outside the lock.
- Marking seats one by one and leaving some held when a later one fails.
- Not checking expiry in `confirm`.
- `time.time()` instead of `time.monotonic()`.
- Not checking who owns the hold.
- Sleeping in tests when a fake clock would do.
- A reaper thread without a stop and join.
- Leaving the ticket "booked" when the payment failed (the system must confirm only after payment, and release on failure).

## 16. Say it like this

"I ask: how long is a hold, can a user hold several seats, and what happens when one is taken. I choose all or nothing.

A seat is free, held, or booked. A hold has an owner and a deadline.

For one thread: hold marks the seats, confirm turns them to booked, and expiry frees them. I keep a min-heap of deadlines, so I only look at holds that really expired.

With threads, the danger is two users checking the same seat as free. So one lock guards the seats, the holds and the heap. Hold checks all seats first, then marks them, in one locked step. If one seat is taken, nothing changes.

Every call cleans expired holds first, so confirm after the deadline fails, even if nobody cleaned the seat yet. Confirm also checks that the caller owns the hold.

I use monotonic time, and in tests a fake clock. The stress test has sixteen threads on fifty seats. I check that no seat was sold twice."

## 17. Sources and notes

- Pack: bank A15 (title only). The hold and expiry design is my reading of it `[GUESS]`. Confirm it with the interviewer.
- Run on Python 3.12.9. The number of seats sold in the stress test varies by run.
