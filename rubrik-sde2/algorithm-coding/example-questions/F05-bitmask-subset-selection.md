# F05. Bitmask subset selection (representative: smallest sufficient team)

> Source: SDE2 research pack, section 7, item F3: the campus set has "bitmask subset selection" as a pattern. The pack names no problem. **I picked a representative problem myself [GUESS]: LC 1125 Smallest Sufficient Team.** Number, title and limits were checked in the doocs/leetcode GitHub README_EN (not leetcode.com). I do not claim it was asked.
> Related lessons: [bit manipulation](../lessons/11-bit-manipulation.md), [dynamic programming](../lessons/20-dynamic-programming.md). Back to [index](00-index.md).

## 1. The prompt (my words)

You have a list of required skills (at most 16) and a list of people. Each person knows some of those skills. Pick the **smallest group of people** so that every required skill is known by someone in the group. Return their indices.

Example: skills `java, nodejs, reactjs`; people `[java]`, `[nodejs]`, `[nodejs, reactjs]`. Answer: people 0 and 2.

**Timed-OA habit from the pack (section 7): write these three lines before you code.**

1. Input: `req_skills` (a short list of names) and `people` (a list of skill lists).
2. Rule: choose some people so every required skill is covered by at least one chosen person.
3. Output: the indices of a smallest group (any smallest group is fine) [GUESS].

## 2. What the interviewer tests

- Do you see that a small number of skills means each set of skills fits in one integer (a bitmask)?
- Can you build a DP over masks: "smallest team that covers exactly this mask"?
- Do you handle ties and people with no useful skill?

## 3. Clarifying questions

| Question | Default answer I assume |
|---|---|
| How many skills? | At most 16 (doocs/leetcode README_EN for 1125: `1 <= req_skills.length <= 16`). That is why a mask works. |
| How many people? | Up to 60 (same README: `1 <= people.length <= 60`). |
| Is an answer guaranteed? | Yes. The LeetCode 1125 text says a sufficient team is guaranteed (doocs/leetcode README_EN). My code still returns `None` when it is impossible, instead of crashing. |
| Which smallest team if there are several? | Any one. |

## 4. Assumptions

- Skill names are unique. In LC 1125 every skill a person lists is in `req_skills`. My code also ignores a listed skill that is not required.
- Mask bit i means skill i is covered.

## 5. Brute force

Try team sizes 1, 2, 3 and so on. For each size, test every group of that size. The first group that covers all skills wins.

```python
from itertools import combinations


def smallest_team_brute(req_skills, people):
    # Try team sizes 1, 2, 3, ... and every group of that size.
    need = set(req_skills)
    for size in range(1, len(people) + 1):
        for team in combinations(range(len(people)), size):
            have = set()
            for i in team:
                have |= set(people[i])
            # The first group that covers every skill is a smallest team.
            if need <= have:
                return list(team)
    return []


if __name__ == "__main__":
    skills = ["java", "nodejs", "reactjs"]
    people = [["java"], ["nodejs"], ["nodejs", "reactjs"]]
    assert len(smallest_team_brute(skills, people)) == 2
    assert smallest_team_brute(["a"], [["a"], ["a"]]) in ([0], [1])
    print("brute force: all asserts passed")
```

Test run of the brute force:

```text
brute force: all asserts passed
```

Time: O(2^m * s), where m = people and s = skills per check. With 60 people that is far too large. Space: O(1).

## 6. Thought process to the better approach

1. Few skills (<= 16) means one integer can hold "which skills are covered". Bit i = skill i. The goal is the mask with all bits on.
2. Change the question. Do not choose among people. Walk through the people one by one and keep `best[mask]` = the smallest team found so far that covers that mask.
3. For a new person with mask `pm`, every old mask `m` can grow into `m | pm`. If that gives a smaller team for `m | pm`, store it.
4. Copy the dict items before looping, so the person is used at most once per round.
5. At the end, return `best[full]`.
6. States: up to 2^s masks. Work: people * 2^s. For s = 16 and 60 people, that is about 4 million steps. Fine.
Real-life picture: a checklist of 16 boxes. Each hire ticks some boxes. You want the fewest hires that tick all boxes.

## 7. Optimal solution (Python 3.12)

Mask DP with a dict (only the masks we can reach are stored). It returns `None` when no team can cover every skill. The test block compares it with the brute force on 300 random cases.

```python
import random
from itertools import combinations


def smallest_team(req_skills, people):
    # Give each skill one bit. Bit i is 1 when skill i is covered.
    bit = {s: i for i, s in enumerate(req_skills)}
    full = (1 << len(req_skills)) - 1
    # best[mask] = the smallest list of people that covers exactly the skills in mask (or more).
    best = {0: []}
    for idx, skills in enumerate(people):
        # Turn this person into a mask.
        pm = 0
        for s in skills:
            # A skill that is not required adds nothing, so skip it instead of crashing.
            if s in bit:
                pm |= 1 << bit[s]
        # A person with no needed skill never helps.
        if pm == 0:
            continue
        # Copy the items first, because we add to best while looping.
        for mask, team in list(best.items()):
            new = mask | pm
            # Keep the new team only if the mask is new or the team is smaller.
            if new not in best or len(best[new]) > len(team) + 1:
                best[new] = team + [idx]
    # None means no group of people can cover every skill.
    return best.get(full)


def _slow(req, people):
    need = set(req)
    for size in range(1, len(people) + 1):
        for team in combinations(range(len(people)), size):
            have = set()
            for i in team:
                have |= set(people[i])
            if need <= have:
                return size
    return 0


def _covers(req, people, team):
    have = set()
    for i in team:
        have |= set(people[i])
    return set(req) <= have


if __name__ == "__main__":
    # Examples.
    req = ["java", "nodejs", "reactjs"]
    ppl = [["java"], ["nodejs"], ["nodejs", "reactjs"]]
    team = smallest_team(req, ppl)
    assert sorted(team) == [0, 2]
    # Edge: one skill, one person.
    assert smallest_team(["a"], [["a"]]) == [0]
    # Edge: one person covers everything, so the team has size 1.
    assert len(smallest_team(["a", "b"], [["a"], ["b"], ["a", "b"]])) == 1
    # Edge: people with no needed skills are ignored.
    assert smallest_team(["a"], [[], ["a"]]) == [1]
    # Edge: nobody can cover skill "b", so the answer is None (no crash).
    assert smallest_team(["a", "b"], [["a"], ["a"]]) is None
    # Edge: a person lists a skill that is not required. It is ignored.
    assert smallest_team(["a"], [["zzz", "a"]]) == [0]
    # Edge: no people at all.
    assert smallest_team(["a"], []) is None
    # Random cross-check: valid cover and the same size as brute force.
    random.seed(11)
    names = ["s0", "s1", "s2", "s3", "s4"]
    for _ in range(300):
        k = random.randint(1, 5)
        req = names[:k]
        m = random.randint(1, 8)
        ppl = [random.sample(req, random.randint(0, k)) for _ in range(m)]
        # Make sure the case is solvable.
        ppl.append(list(req))
        t = smallest_team(req, ppl)
        assert _covers(req, ppl, t)
        assert len(t) == _slow(req, ppl)
    print("edge cases ok; 300 random cases give a valid team of the smallest size")
    print("smallest_team example ->", smallest_team(["java", "nodejs", "reactjs"],
          [["java"], ["nodejs"], ["nodejs", "reactjs"]]))
```

## 8. Dry run on a small input

skills: java=bit0, nodejs=bit1, reactjs=bit2. People masks: p0 = 001, p1 = 010, p2 = 110.

```text
start:      best = {000: []}
after p0:   {000: [], 001: [0]}
after p1:   adds 010: [1], 011: [0,1]
after p2:   000|110 -> 110: [2];  001|110 -> 111: [0,2];  010|110 -> 110 stays [2] (smaller);  011|110 -> 111 stays [0,2]
full = 111 -> [0, 2]
```

## 9. Tests with edge cases

- One skill, one person: `[0]`.
- One person who knows every skill: team of size 1.
- People with an empty skill list are skipped.
- Nobody can cover a skill: returns `None`. A person lists a skill that is not required: ignored. No people at all: `None`.
- 300 random cases: the team is valid and has the same size as the brute force answer.

Test run (real output of the code above):

```text
edge cases ok; 300 random cases give a valid team of the smallest size
smallest_team example -> [0, 2]
```

## 10. Complexity

|  | Brute force | Optimal |
|---|---|---|
| Time | O(2^m * s) | O(m * 2^s) |
| Space | O(s) | O(2^s * team size) |

m = number of people, s = number of skills. This is good when s is small, even if m is large.

## 11. The 45-minute round, minute by minute

| Minutes | What I do |
|---|---|
| 0-5 | Read. Write the three summary lines. Ask how many skills. |
| 5-10 | Say the subsets brute force. Say it dies at 60 people. |
| 10-18 | Explain the mask and `best[mask]`. |
| 18-30 | Code. |
| 30-38 | Dry run the example. Run edge cases. |
| 38-45 | Follow-ups. |

## 12. Follow-ups with spoken answers

**Why a dict and not an array of size 2^s?**

Both work. A dict stores only masks we can really reach, so it uses less memory when many masks are not reachable. An array is a bit faster.

**What if there are 40 skills?**

2^40 is too big. I would ask for the real limit. If it is true, I would think of a greedy cover as an approximation, or a different method. Set cover is NP-hard (Karp, 1972, a well-known result), so I would say so.

**Does the order of people matter?**

No. The order only decides which smallest team I find first.

**Why is no person used twice?**

For each person I loop over `list(best.items())`, a copy of the table as it was before this person. New entries go into `best`, but the loop never sees them. So a person can be added to an old team only once. If I looped over `best` itself, a new entry could grow again with the same person.

**Can you use an array instead of a dict?**

Yes. Make a list of size 2^s filled with `None`, and set index 0 to an empty team. The loop is over all masks that are not `None`. It is O(m * 2^s) time and the same memory. A dict only stores reachable masks, which can be fewer.

## 13. Common mistakes

- Looping over `best` while changing it (use `list(best.items())`).
- Using a person twice.
- Forgetting to skip a person with mask 0.
- Using `<` and `>` on masks as if they were sizes.
- Starting `best` empty instead of `{0: []}`.

## 14. Say it like this

> The pack only says bitmask subset selection, so I picked a standard problem for this pattern: the smallest team that covers all skills. I say that out loud, so no one thinks it was the real question.
> Brute force tries every group by size. With many people it is too slow.
> The skills are few, so I give each skill one bit. A mask tells me which skills are covered.
> I keep, for each mask, the smallest team that reaches it. I take the people one by one. A new person turns each old mask into old mask OR the person's mask. If the team for that new mask gets smaller, I keep it.
> The answer is the team for the all-ones mask. Time is people times two to the power of skills.
