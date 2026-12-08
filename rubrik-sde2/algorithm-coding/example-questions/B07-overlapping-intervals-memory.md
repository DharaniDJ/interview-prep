# B07: Merge overlapping intervals, then the memory-management discussion

Source: pack question bank B7: "Overlapping intervals plus memory-management discussion." Pack difficulty: Easy (matched by counting: the pack prints 17 ratings for B2 to B18, so the order is reliable). The pack does not say what the memory discussion was. I read it as "free-list coalescing": merging free blocks of memory, the same idea as merging intervals [GUESS].
Back to the [questions index](00-index.md). Related: [21-greedy-intervals-and-line-sweep](../lessons/21-greedy-intervals-and-line-sweep.md), [B16-interval-merge-line-sweep](B16-interval-merge-line-sweep.md), [10-free-space-management](../../system-coding/lessons/1-virtualization/10-free-space-management.md), [A18-thread-safe-memory-allocator](../../system-coding/example-questions/A18-thread-safe-memory-allocator.md), [T09-design-memory-allocator](T09-design-memory-allocator.md).

## 1. The prompt in my own words

**Part 1.** You get a list of intervals `[start, end]`. Merge every group that overlaps. Return the merged list, sorted.

**Part 2.** The interviewer then asks about memory. "Memory is free blocks. When two free blocks sit side by side, what should the allocator do?" The answer: merge them (coalesce) so one big request can succeed. Show how it is the same as part 1.

## 2. What the interviewer tests

- Sort, then one pass. Clean code in 5 minutes.
- Edge cases: touching intervals, nested intervals, empty input, unsorted input.
- The bridge to systems: can you see the interval pattern inside an allocator?
- Fragmentation: why free memory can be big in total but useless in pieces.

## 3. Clarifying questions, with default answers

| Question | Default answer |
|---|---|
| Do `[1,4]` and `[4,5]` merge? | Yes (closed intervals that touch). |
| Is the input sorted? | No. I sort. |
| Do I change the input? | No. I return a new list. |
| Numbers, or other types? | Integers. |
| Size? | Up to about 1e5 intervals [GUESS]. |
| For memory: do I merge free blocks when I free? | Yes, at free time (not in a background pass). |

## 4. Assumptions

- `start <= end` in every interval.
- For memory, blocks are half-open `[start, end)`, so two blocks touch when `end == next start`.
- First-fit allocation. A single thread (thread-safety is a follow-up).

## 5. Brute force, with code and cost

Compare every pair. If two overlap, merge them and start again. Repeat until no pair overlaps. Cost: O(n²) per pass, and up to n passes, so O(n³) worst case. I do not code it. I say it in one sentence.

## 6. Thought process to the better approach

**Part 1.** After sorting by start, an interval can only overlap the **last** merged interval. Why: all earlier merged intervals end before the last one starts (otherwise they would have merged). So one pass is enough:

1. Sort by start.
2. For each interval: if `start <= last.end`, set `last.end = max(last.end, end)`. Else, start a new interval.

Cost: O(n log n) for the sort, O(n) for the pass, O(n) space.

**Part 2. The memory discussion.**

An allocator keeps a **free list**: the blocks of memory that are not in use. Imagine a parking lot of 100 spaces. Cars (blocks) leave at different times. After a while, free spaces are small gaps between cars. A bus (a request for 40 spaces) cannot park, even if 50 spaces are free in total. This is **external fragmentation**.

Fix: when a block is freed, look at the free block just before it and the one just after it. If the end of one equals the start of the next, **coalesce**: join them into one block. This is merge-intervals, with two differences:

| | Merge intervals | Free list |
|---|---|---|
| Overlap | merged | an error (double free, or a bug) |
| Touching | merged | merged (this is the whole point) |
| Order of work | sort once | keep the list sorted all the time |
| Cost | O(n log n) once | O(log n) search + O(n) list insert per free |

In the code, `FreeList.free` uses `bisect` to find the neighbours, then checks the four cases: no merge, merge left, merge right, merge both.

Other things the interviewer may ask: first fit vs best fit vs worst fit, splitting a block when it is larger than the request, headers and alignment, and a buddy allocator. These are explained in [10-free-space-management](../../system-coding/lessons/1-virtualization/10-free-space-management.md).

## 7. Optimal Python code

```python
import random
from bisect import bisect_left


# Part 1: merge overlapping intervals. Sort by start, then extend the last merged interval or open a new one.
# O(n log n) time, O(n) space. Touching intervals ([1,2],[2,3]) are merged. [ASSUMPTION] ask the interviewer.
def merge_intervals(intervals):
    out = []
    for s, e in sorted(intervals):
        if out and s <= out[-1][1]:
            out[-1][1] = max(out[-1][1], e)
        else:
            out.append([s, e])
    return out


# Part 2: a free list. Free blocks are [start, end) pieces of memory, sorted and never touching.
class FreeList:
    def __init__(self, size):
        self.starts = [0]
        self.ends = [size]

    # First fit: take the first block that is big enough. O(n). Returns the address or None.
    def alloc(self, n):
        for i in range(len(self.starts)):
            if self.ends[i] - self.starts[i] >= n:
                addr = self.starts[i]
                self.starts[i] += n
                # block used up completely: remove it
                if self.starts[i] == self.ends[i]:
                    del self.starts[i]
                    del self.ends[i]
                return addr
        return None

    # Give memory back and merge with the free neighbours. O(log n) search, O(n) list insert.
    def free(self, addr, n):
        end = addr + n
        # blocks[i-1] is left of addr, blocks[i] is right of it
        i = bisect_left(self.starts, addr)
        # double free or overlap: the freed range must not touch any free block's inside
        if i > 0 and self.ends[i - 1] > addr:
            raise ValueError("double free or overlap with the left block")
        if i < len(self.starts) and self.starts[i] < end:
            raise ValueError("double free or overlap with the right block")
        merge_left = i > 0 and self.ends[i - 1] == addr
        merge_right = i < len(self.starts) and self.starts[i] == end
        if merge_left and merge_right:
            # new piece joins both neighbours into one block
            self.ends[i - 1] = self.ends[i]
            del self.starts[i]
            del self.ends[i]
        elif merge_left:
            self.ends[i - 1] = end
        elif merge_right:
            self.starts[i] = addr
        else:
            self.starts.insert(i, addr)
            self.ends.insert(i, end)

    def blocks(self):
        return list(zip(self.starts, self.ends))

    # Largest single request that can succeed now.
    def largest(self):
        return max((e - s for s, e in self.blocks()), default=0)


if __name__ == "__main__":
    # Part 1
    assert merge_intervals([[1, 3], [2, 6], [8, 10], [15, 18]]) == [[1, 6], [8, 10], [15, 18]]
    assert merge_intervals([[1, 4], [4, 5]]) == [[1, 5]]
    assert merge_intervals([[1, 10], [2, 3]]) == [[1, 10]]
    assert merge_intervals([]) == []
    assert merge_intervals([[5, 5]]) == [[5, 5]]
    # unsorted input, same answer
    assert merge_intervals([[8, 10], [1, 3], [2, 6]]) == [[1, 6], [8, 10]]
    # Part 2: fragmentation story
    f = FreeList(100)
    a = f.alloc(30)
    b = f.alloc(30)
    c = f.alloc(30)
    assert (a, b, c) == (0, 30, 60) and f.blocks() == [(90, 100)]
    # free the outer two: two separate holes
    f.free(0, 30)
    f.free(60, 30)
    assert f.blocks() == [(0, 30), (60, 100)] and f.largest() == 40
    # free the middle: all three merge into one block of 100
    f.free(30, 30)
    assert f.blocks() == [(0, 100)] and f.alloc(100) == 0
    # double free is caught
    g = FreeList(10)
    g.alloc(10)
    g.free(0, 5)
    try:
        g.free(2, 2)
        assert False
    except ValueError:
        pass
    # random alloc/free against a bitmap model
    rnd = random.Random(4)
    for _ in range(200):
        f, used, live = FreeList(64), [False] * 64, []
        for _ in range(60):
            if live and rnd.random() < 0.5:
                addr, n = live.pop(rnd.randrange(len(live)))
                f.free(addr, n)
                for i in range(addr, addr + n):
                    used[i] = False
            else:
                n = rnd.randint(1, 8)
                addr = f.alloc(n)
                if addr is not None:
                    assert not any(used[addr:addr + n])
                    for i in range(addr, addr + n):
                        used[i] = True
                    live.append((addr, n))
            # blocks must match the bitmap exactly and never touch
            free_cells = [i for i, u in enumerate(used) if not u]
            from_blocks = [i for s, e in f.blocks() for i in range(s, e)]
            assert free_cells == from_blocks
            assert all(f.ends[i] < f.starts[i + 1] for i in range(len(f.starts) - 1))
    print("merge example:", merge_intervals([[1, 3], [2, 6], [8, 10], [15, 18]]))
    print("all asserts passed")
```

## 8. Dry run on a small input

Part 1: `[[1,3],[2,6],[8,10],[15,18]]`.

| Interval | Last merged | Action | Merged list |
|---|---|---|---|
| [1,3] | none | open | [[1,3]] |
| [2,6] | [1,3] | 2 <= 3, end = max(3,6) = 6 | [[1,6]] |
| [8,10] | [1,6] | 8 > 6, open | [[1,6],[8,10]] |
| [15,18] | [8,10] | 15 > 10, open | [[1,6],[8,10],[15,18]] |

Part 2: memory of size 100. Allocate 30, 30, 30 (addresses 0, 30, 60). Free list: `[(90,100)]`.

| Step | Free list |
|---|---|
| free(0, 30) | [(0,30), (90,100)] |
| free(60, 30) | [(0,30), (60,100)] (60..90 touches 90..100, so they merge) |
| largest request now | 40 |
| free(30, 30) | merge left and right: [(0,100)] |
| largest request now | 100 |

## 9. Tests and edge cases

Part 1: the standard example, touching intervals, nested intervals, empty input, a single point, unsorted input. Part 2: the story above, a double free that must raise, and 200 random runs of alloc and free checked against a bitmap, with the extra check that free blocks never touch.

### Test run

```text
$ python3 b07.py
merge example: [[1, 6], [8, 10], [15, 18]]
all asserts passed
(exit code 0)
```

## 10. Complexity

| | Time | Space |
|---|---|---|
| Merge intervals | O(n log n) | O(n) |
| `free` with coalescing | O(log n) search + O(n) list insert | O(n) |
| `alloc` first fit | O(n) | O(1) |

A linked list of blocks with neighbour pointers (as in a real allocator, with a header on each block) makes `free` O(1) if you already know the block's neighbours. I did not build that here.

## 11. How to present it in a 45-minute round

| Minutes | What I do |
|---|---|
| 0-4 | Restate. Ask about touching intervals and sorted input. |
| 4-8 | Say the idea (sort, then compare with the last one). |
| 8-14 | Write `merge_intervals`. |
| 14-18 | Test: touching, nested, empty. |
| 18-24 | Memory question: say free list, fragmentation, coalescing. Draw the parking lot. |
| 24-38 | Write `FreeList` with `alloc` and `free`. |
| 38-43 | Test the three-free story and double free. |
| 43-45 | Talk about best fit, buddy allocator, and thread safety. |

## 12. Follow-ups, with spoken answers

**Q: What is the difference between internal and external fragmentation?**
"Internal: a block is bigger than the request, and the extra space inside is wasted. External: free memory is split into small pieces, so a big request fails even though the total is enough. Coalescing helps external fragmentation."

**Q: First fit, best fit, worst fit?**
"First fit takes the first block that is big enough: fast. Best fit takes the smallest block that fits: it leaves small holes. Worst fit takes the largest: it leaves bigger holes, but in many studies it does not do better. I would say: it depends on the workload." [GUESS: I have not checked the OSTEP chapter for this note. See [10-free-space-management](../../system-coding/lessons/1-virtualization/10-free-space-management.md) for the source-based version.]

**Q: Can you merge when you allocate instead of when you free?**
"Yes, that is lazy coalescing. Free is O(1) but alloc may be slower. It is a trade-off."

**Q: Make the allocator thread-safe.**
"One lock around the free list, because `alloc` and `free` change the list in several steps. The GIL does not make them atomic. See [A18-thread-safe-memory-allocator](../../system-coding/example-questions/A18-thread-safe-memory-allocator.md)."

**Q: What if the intervals arrive as a stream?**
"Keep a sorted list of merged intervals and insert each new one with bisect, like `RangeModuleList.add_range` in [B03](B03-range-module-segment-tree.md)."

## 13. Common mistakes

- Not sorting.
- `last.end = end` instead of `max(last.end, end)`, so nested intervals shrink the result.
- Merging only when `start < last.end` when touching intervals should merge. Ask first.
- Changing the input list while looping.
- For memory: forgetting to merge with the left neighbour, or with the right one, or with both.
- For memory: allowing a double free to silently merge and give wrong numbers.

## 14. Say it like this

"Part one. I sort the intervals by start. Then I go once. If the next interval starts before or at the end of the last merged interval, I extend the end with the maximum. If not, I open a new interval. Only the last merged interval can overlap, because the earlier ones all end before it starts. Time is n log n for the sort. Space is O(n).

Part two. An allocator keeps free blocks. After many allocate and free calls, the free space splits into small pieces. Total free memory can be 50, but no single piece fits a request of 40. This is external fragmentation.

When I free a block, I look at the free block before it and after it. If one ends where the next starts, I merge them. This is the same as merging intervals. The difference is that an overlap here means a double free, so I raise an error.

I keep the free list sorted. I find the place with bisect, and I check the four cases: no merge, merge left, merge right, merge both."
