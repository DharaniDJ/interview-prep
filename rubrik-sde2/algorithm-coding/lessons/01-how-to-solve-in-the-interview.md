# 01. How to solve a problem in the interview

Rubrik Algo Coding is one medium-hard problem in about 30-45 minutes. The Rubrik doc says to cover edge cases and test cases in that time, and that interviewers often keep the question vague on purpose (Rubrik doc, Algo Coding and Dos/Don'ts). The SDE2 pack says the round is "medium-hard, stricter limits" than the public version of a problem (research pack, section 5).

Back to the [index](00-index.md). Next: [02 Big-O](02-big-o-time-and-space.md).

## 1. The idea in plain words

The round is not "write code fast". It is "show how you think, then write code that works".

You do six things, in this order:

1. Understand and scope the prompt.
2. Say a simple (brute force) answer and its cost.
3. Find the better answer.
4. Agree on it with the interviewer.
5. Write clean code while you talk.
6. Test it by hand with small and edge inputs.

## 2. Real-life analogy

You are a taxi driver and the passenger says "take me somewhere nice for dinner". You do not start driving. You ask: how many people, what food, what budget, how far. Then you say the route, and only then you drive. A vague prompt is the same. Questions first, code second.

## 3. Diagram

```mermaid
flowchart TD
    A[Hear the prompt] --> B[Ask clarifying questions]
    B --> C[State assumptions out loud]
    C --> D[Work a small example by hand]
    D --> E[Brute force + its cost]
    E --> F[Find the bottleneck]
    F --> G[Better approach + its cost]
    G --> H{Interviewer agrees?}
    H -- no --> F
    H -- yes --> I[Code, talking as you go]
    I --> J[Dry run with a small input]
    J --> K[Edge cases]
    K --> L[Say final time and space]
```

## 4. UMPIRE

UMPIRE is a checklist. I use it as a fixed script so I never freeze. (This UMPIRE expansion is a common study checklist; it is not from the Rubrik doc.)

| Letter | Word | What I do | What I say |
|---|---|---|---|
| U | Understand | Repeat the problem. Ask about input, output, limits | "Let me check I understood it..." |
| M | Match | Match to a pattern: hash map, two pointers, heap, graph, DP | "This looks like a sliding window because..." |
| P | Plan | Brute force first, then better. Agree before coding | "Brute force is O(n^2). The slow part is..." |
| I | Implement | Clean names, small helper functions | "I will write a helper for..." |
| R | Review | Dry run on the example, then edge cases | "Let me trace input [2,7] ..." |
| E | Evaluate | Say time and space. Say trade-offs | "Time O(n), space O(n). If memory is tight..." |

## 5. Signals that the prompt is vague (and what to ask)

The Rubrik doc says vague prompts are on purpose. Ask these every time:

| Topic | Questions |
|---|---|
| Input | Type? Sorted? Duplicates? Negative numbers? Empty? Can it be `None`? |
| Size | How big can n be? (This picks the complexity. See [02](02-big-o-time-and-space.md).) |
| Output | Return a value, an index, or all answers? What if there are many answers? |
| Rules | Can I change the input? Is extra memory allowed? Is the data a stream? |
| Time | Is this called once, or many times (so I should pre-compute)? |
| Concurrency | Do many threads call it? (Rubrik likes this follow-up. See [System Coding](../../system-coding/lessons/00-index.md).) |

Sample from the Rubrik doc: "insert a node in a left-complete binary tree. A linear solution may be a good start, then think of a more optimal one and analyse time and space." See [S00](../example-questions/S00-insert-left-complete-binary-tree.md). The doc is telling you the shape of the round: brute force, then better, then analysis.

## 6. Brute force, then better

Always say the brute force first, even if it is slow.

- It proves you understand the problem.
- It gives a correct answer to compare against.
- The slow part of it points to the better idea.

Then ask: "What work am I repeating?" The answer is usually one of these:

| Repeated work | Fix |
|---|---|
| Looking up "have I seen x?" | Hash set or map ([05](05-hash-tables-and-hash-functions.md)) |
| Re-adding the same range | Prefix sums ([04](04-prefix-sums-and-difference-arrays.md)) |
| Re-scanning a window | Sliding window ([03](03-arrays-strings-two-pointers-sliding-window.md)) |
| Finding min or max again and again | Heap ([08](08-heaps-and-priority-queues.md)) |
| Searching a sorted thing | Binary search (lesson 10) |
| Same sub-problem again | DP (lesson 20) |

## 7. Worked example with code: a test harness and a stress test

I keep this habit: write the brute force too, and compare it with the fast answer on random small inputs. In a real interview you may only do a few hand tests, but in practice this finds bugs fast.

```python
import random


# Brute force: try every pair. Easy to trust.
def two_sum_brute(nums, target):
    n = len(nums)
    for i in range(n):
        for j in range(i + 1, n):
            if nums[i] + nums[j] == target:
                return (i, j)
    return None


# Better: one pass with a dict from value to index.
def two_sum_fast(nums, target):
    seen = {}
    for j, x in enumerate(nums):
        need = target - x
        # Look for the partner we saw earlier.
        if need in seen:
            return (seen[need], j)
        seen[x] = j
    return None


# A checker that does not care which valid pair is returned.
def is_valid(nums, target, ans):
    if ans is None:
        return True
    i, j = ans
    return i != j and nums[i] + nums[j] == target


if __name__ == "__main__":
    # Hand tests: normal, duplicates, empty, one item, no answer.
    assert two_sum_fast([2, 7, 11, 15], 9) == (0, 1)
    assert two_sum_fast([3, 3], 6) == (0, 1)
    assert two_sum_fast([], 5) is None
    assert two_sum_fast([5], 5) is None
    assert two_sum_fast([1, 2], 10) is None
    # Stress test: both must agree on "is there an answer?".
    random.seed(1)
    for _ in range(2000):
        nums = [random.randint(-5, 5) for _ in range(random.randint(0, 8))]
        target = random.randint(-10, 10)
        a = two_sum_brute(nums, target)
        b = two_sum_fast(nums, target)
        assert (a is None) == (b is None), (nums, target)
        assert is_valid(nums, target, b), (nums, target, b)
    print("fast answer for [2, 7, 11, 15], 9:", two_sum_fast([2, 7, 11, 15], 9))
    print("brute answer for [3, 3], 6:", two_sum_brute([3, 3], 6))
    print("no answer case:", two_sum_fast([1, 2], 10))
    print("all ok")
```
Test run (pass):

```text
fast answer for [2, 7, 11, 15], 9: (0, 1)
brute answer for [3, 3], 6: (0, 1)
no answer case: None
all ok
```


Complexity: brute force O(n^2) time, O(1) space. Fast version O(n) time, O(n) space. This is LeetCode 1 "Two Sum" (number checked, see Sources).

## 8. A 45-minute plan

The Rubrik doc says to solve in 30 to 45 minutes and to cover edge cases and test cases. Use a clock. If you have only 30 minutes, squeeze the middle steps and keep the testing step.

| Minutes | Step | What you do | Say this |
|---|---|---|---|
| 0-5 | Read and ask | Repeat the prompt. Ask about input, limits, output, duplicates, empty input. Write one example | "Let me check I understood. The input is ..., the output is ... Can n be 10^5?" |
| 5-10 | Brute force | Say the simple way and its time and space. Do not code it unless asked | "The simple way is two loops, O(n^2). The slow part is the repeated lookup." |
| 10-15 | Better plan | Name the pattern, the data structure and the new cost. Agree with the interviewer | "I can use a dict so each lookup is O(1). Total O(n) time, O(n) space. Shall I code this?" |
| 15-35 | Code | Write clean code with small helpers. Talk while you type. Names that say what they hold | "First the helper. Then the main loop. This pointer only moves right." |
| 35-42 | Test | Dry run the given example. Then one small case and one edge case (empty, one item, all equal) | "Trace: at i = 0 ... at i = 1 ... now empty input returns ..." |
| 42-45 | Close | Say final time and space. Mention follow-ups | "O(n) time and O(n) space. If memory is tight, sort first and use two pointers." |

If the clock runs out:

| Minute | Problem | What to do |
|---|---|---|
| 20 and no plan | Stuck on the better way | Say the brute force is the fallback. Ask for a hint. Code the brute force and say what you would improve |
| 35 and code not done | Slow typing | Finish the main path. Say "I will leave the edge case for the test step" and write a comment where it goes |
| 40 and a bug | Test failed | Trace the failing input line by line. Say what you see. Do not guess-fix |

## 9. Talk while coding

Silence looks like being stuck. The Rubrik doc says: do not be passive, engage, and use hints.

| Moment | Say |
|---|---|
| Starting | "I will write the helper first, then the main loop." |
| Writing a loop | "This pointer only moves right, so the loop is O(n)." |
| Naming a variable | "`need` is the partner value we are looking for." |
| Making a choice | "I use a dict here, because I need O(1) lookup." |
| Spotting a bug | "Wait, this fails when the list is empty. Let me fix it." |
| Stuck | "I am between two options. Option A is..., option B is.... I lean to A because..." |

## 10. Taking hints

A hint is not a failure. The interviewer wants you to finish.

- Stop, repeat the hint in your own words, and try it.
- Say "That makes me think of ...".
- If the hint kills your plan, say so and switch. The doc says to try other techniques when the interviewer guides you.
- Do not argue for a plan that already failed on an example.

## 11. If you have seen the problem

Say it. The Rubrik doc says: "inform the interviewer if you have seen the exact problem earlier (integrity matters!)". Say: "I have seen this problem before. Do you want me to go ahead, or take a different one?" Then follow what they say. If you go ahead, still explain the reasoning, do not recite.

Also from the doc: AI tools and web solutions are not allowed in the interview. Practice without them.

## 12. Testing at the end

Walk one small example line by line (a dry run). Then these edge cases:

| Case | Why |
|---|---|
| Empty input, one item | Loops that start at index 1 break here |
| All same values | Breaks logic that assumes distinct |
| Already sorted / reverse sorted | Breaks sorting-based ideas |
| Negative numbers, zeros | Break prefix sums and "two pointers on sorted positive" |
| Very large n | Shows if the complexity is right |
| Overflow | Python ints do not overflow, but say it if the interviewer uses another language |
| Duplicates of the answer | "Return which one?" |

## 13. Common mistakes

1. Coding in the first two minutes.
2. Not asking the input size.
3. Skipping brute force, then getting stuck.
4. Writing the whole thing, then testing once at the end with no dry run.
5. Using a variable name like `x1`, `tmp2`. Use `left`, `need`, `window_sum`.
6. Not saying the final time and space.
7. Silence for more than 30 seconds.
8. Fixing a bug by guessing. Trace the input instead.

## 14. How it shows up in the interview

The pack lists the Algo round as 1 problem, medium-hard, with stricter limits than the public version (pack, section 5). Every question file below is a place to practise this lesson's routine.

| Question file | Practise |
|---|---|
| [S00 insert in left-complete binary tree](../example-questions/S00-insert-left-complete-binary-tree.md) | The Rubrik doc's own sample: linear first, then better |
| [B01 count lattice points in circles](../example-questions/B01-count-lattice-points-in-circles.md) | Reading limits to pick the approach |
| [B16 interval merge and line sweep](../example-questions/B16-interval-merge-line-sweep.md) | Clarifying questions about overlap rules |
| [B10 LRU cache](../example-questions/B10-lru-cache.md) | Design plus complexity talk |
| [F01 min swaps for a binary palindrome](../example-questions/F01-min-swaps-binary-palindrome.md) | Its file is linked to this lesson: its file shows a BFS brute force first, then a better way |
| [F02 OA trees and partition DP patterns](../example-questions/F02-oa-trees-and-partition-dp-patterns.md) | Timed practice |

## 15. Practice (drill the routine, not the problem)

Pick any 5-8 problems from the other lessons and do this routine on each. For each, write on paper: questions, assumptions, brute force cost, better cost, 3 edge cases.

1. LeetCode 1 Two Sum: ask about duplicates and "exactly one answer".
2. LeetCode 49 Group Anagrams: ask about case and Unicode.
3. LeetCode 146 LRU Cache: ask about thread safety.
4. Interval merge (see [21](21-greedy-intervals-and-line-sweep.md)): ask whether touching intervals overlap.
5. LeetCode 215 Kth Largest Element in an Array: ask if the data is a stream.
6. LeetCode 239 Sliding Window Maximum: ask about k larger than n.

## 16. Follow-ups with spoken answers

| Question | Say it like this |
|---|---|
| "You are stuck. What now?" | "I am stuck on the better way, so I go back to the example. I will write the brute force and look at what it repeats. That usually shows the data structure. If it does not, may I have a hint?" |
| "Your answer fails on this input." | "Thanks. Let me trace it. At step 3 the pointer is ... so it returns ... The bug is that I did not handle ... I fix it by ... and I re-run the same input." |
| "Can you do it with less memory?" | "Yes, with a trade-off. If I sort first I can use two pointers and O(1) extra space, but time becomes O(n log n) and I lose the original order." |
| "You have seen this one before?" | "Yes, I have seen a problem like this. I want to be honest about it. I can still explain it from the start, or you can give me another one." |
| "What would you test?" | "A normal case, empty input, one item, all equal items, the biggest n, and a case with negative numbers if they are allowed." |

## 17. Say it like this

> "Before I code, let me check I understood. The input is ..., the output is ..., and n can be up to ... Is that right?
> I will assume ... Please tell me if that is wrong.
> A simple way is ..., which is O(...). The slow part is ... so I can improve it with ...
> The better way is O(...) time and O(...) space. Do you want me to code this one?
> (while coding) Now I am writing the loop that ...
> Let me trace the example: ... Now an edge case: empty input gives ...
> Final cost: O(...) time, O(...) space. If memory matters, I could ..."

## Sources

- Rubrik interview preparation doc (Dharini's file): Algo Coding, How to Prepare, Dos, Don'ts.
- SDE2 interview prep resources pack (Dharini's file): section 5 (DSA bank) and the Tier list.
- LeetCode problem numbers were checked against the file list of the [doocs/leetcode](https://github.com/doocs/leetcode) repository (solution folders such as `0001.Two Sum`, `0049.Group Anagrams`, `0146.LRU Cache`, `0215.Kth Largest Element in an Array`, `0239.Sliding Window Maximum`).
- UMPIRE as a checklist is common study advice. [GUESS] it comes from a coding bootcamp; I did not open a source for that.
