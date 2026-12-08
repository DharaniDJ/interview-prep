# 06. Linked lists

Previous: [05](05-hash-tables-and-hash-functions.md). Next: [07](07-stacks-queues-deques-monotonic.md). [Index](00-index.md).

## 1. The idea in plain words

A linked list is a chain of nodes. Each node holds a value and a pointer to the next node. You cannot jump to item 5. You must walk from the head.

| | Array | Linked list |
|---|---|---|
| Read item i | O(1) | O(i) |
| Insert / delete at a known node | O(n) (shift) | O(1) (change pointers) |
| Insert at the front | O(n) | O(1) |
| Memory | One block | Each node has a pointer; nodes are spread out |

A doubly linked list has `prev` and `next`. You can delete a node in O(1) when you hold the node itself. That is why LRU cache uses it ([B10](../example-questions/B10-lru-cache.md)).

## 2. Real-life analogy

A treasure hunt. Each clue tells you where the next clue is. To reach clue 5 you must follow clues 1 to 4. To remove clue 3, you change clue 2 so that it points to clue 4.

A train: you can add or remove a car in the middle by unhooking and re-hooking. You do not move all other cars.

## 3. Diagrams

Delete node B:

```text
before:  A -> B -> C -> None
step:    A.next = B.next      (A now points to C)
after:   A -> C -> None       (B is no longer reachable)
```

Reverse a list with three pointers:

```text
None <- 1    2 -> 3 -> None
        prev cur next
step 1: save next = cur.next
step 2: cur.next = prev
step 3: prev = cur; cur = next
```

Floyd cycle detection:

```mermaid
flowchart LR
    A((1)) --> B((2)) --> C((3)) --> D((4)) --> E((5))
    E --> C
```

`slow` moves 1 step, `fast` moves 2 steps. If there is a cycle, `fast` laps `slow` inside it and they meet.

## 4. Signals in the problem

| You see | Think |
|---|---|
| "reverse", "reverse in groups" | Three-pointer reversal |
| "middle", "k-th from the end" | Slow and fast pointers, or two pointers with a gap of k |
| "cycle", "duplicate in array with values 1..n" | Floyd's slow and fast |
| "merge sorted lists" | Dummy head + compare heads (many lists: heap, see [08](08-heaps-and-priority-queues.md)) |
| "delete the head too" | Dummy head, so the head is not a special case |
| "O(1) remove from the middle" with a node in hand | Doubly linked list |
| "O(1) space" | Do it in place by changing pointers |

## 5. Brute force, then better

| Problem | Brute force | Better |
|---|---|---|
| Reverse a list | Copy values to an array, write them back reversed: O(n) time, O(n) space | Re-point `next` in place: O(n) time, O(1) space |
| Find a cycle | Set of visited nodes: O(n) time, O(n) space | Floyd slow and fast: O(n) time, O(1) space |
| n-th from the end | Count the length, then walk again: two passes | Two pointers with a gap of n: one pass |
| Merge two sorted lists | Dump both into an array and sort: O(n log n) | Walk both heads: O(n + m) |
| Palindrome list | Copy to an array and compare: O(n) space | Reverse the second half: O(1) space |

## 6. Tools that save you

1. Dummy (sentinel) node before the head: `dummy.next = head`. Return `dummy.next`. No special case for deleting the head.
2. Write the pointer changes in the right order. Save `next` before you overwrite it.
3. Draw 3 nodes and trace by hand.
4. For a doubly linked list use two sentinels (head and tail), so insert and remove never check for `None`.

## 7. Code

```python
# Singly linked list node.
class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next


# Helpers for tests: build a list from a Python list, and read it back.
def build(values):
    dummy = ListNode()
    cur = dummy
    for v in values:
        cur.next = ListNode(v)
        cur = cur.next
    return dummy.next


def to_list(head, limit=10_000):
    out = []
    while head and len(out) < limit:
        out.append(head.val)
        head = head.next
    return out


# ---------- Reverse (LeetCode 206) ----------

# Iterative: O(n) time, O(1) space.
def reverse_list(head):
    prev = None
    cur = head
    while cur:
        # Save the next node before we overwrite cur.next.
        nxt = cur.next
        cur.next = prev
        prev = cur
        cur = nxt
    return prev


# Recursive: O(n) time, O(n) call stack. Fails on very long lists in Python.
def reverse_list_rec(head):
    if head is None or head.next is None:
        return head
    new_head = reverse_list_rec(head.next)
    # head.next is now the tail of the reversed part. Point it back at head.
    head.next.next = head
    head.next = None
    return new_head


# ---------- Merge two sorted lists (LeetCode 21) ----------

def merge_two(a, b):
    dummy = ListNode()
    tail = dummy
    while a and b:
        # "<=" keeps the merge stable: equal values keep the order of list a first.
        if a.val <= b.val:
            tail.next, a = a, a.next
        else:
            tail.next, b = b, b.next
        tail = tail.next
    # At most one list still has nodes. Attach it whole.
    tail.next = a or b
    return dummy.next


# ---------- Middle node (slow and fast) ----------

def middle(head):
    slow = fast = head
    while fast and fast.next:
        slow = slow.next
        fast = fast.next.next
    return slow


# ---------- Cycle detection and cycle start (LeetCode 141, 142) ----------

def has_cycle(head):
    slow = fast = head
    while fast and fast.next:
        slow = slow.next
        fast = fast.next.next
        if slow is fast:
            return True
    return False


def cycle_start(head):
    slow = fast = head
    while fast and fast.next:
        slow = slow.next
        fast = fast.next.next
        if slow is fast:
            # Restart one pointer at the head. Both move 1 step. They meet at the entry.
            p = head
            while p is not slow:
                p = p.next
                slow = slow.next
            return p
    return None


# ---------- Remove n-th from the end (LeetCode 19) ----------

def remove_nth_from_end(head, n):
    dummy = ListNode(0, head)
    lead = lag = dummy
    # Move lead n + 1 steps ahead, so the gap between lead and lag is n + 1.
    for _ in range(n + 1):
        lead = lead.next
    while lead:
        lead = lead.next
        lag = lag.next
    # lag is just before the node to delete.
    lag.next = lag.next.next
    return dummy.next


# ---------- Palindrome list in O(1) extra space (LeetCode 234) ----------

def is_palindrome(head):
    if not head or not head.next:
        return True
    # Find the middle, reverse the second half, compare, then (we do not restore it here).
    mid = middle(head)
    second = reverse_list(mid)
    a, b = head, second
    while b:
        if a.val != b.val:
            return False
        a, b = a.next, b.next
    return True


# ---------- Doubly linked list with two sentinels (the base of LRU) ----------

class DNode:
    def __init__(self, key=None, val=None):
        self.key = key
        self.val = val
        self.prev = None
        self.next = None


class DList:
    def __init__(self):
        # Sentinel before the first real node
        self.head = DNode()
        # Sentinel after the last real node
        self.tail = DNode()
        self.head.next = self.tail
        self.tail.prev = self.head
        self.size = 0

    # Insert right after the head (the "most recent" end).
    def push_front(self, node):
        node.prev = self.head
        node.next = self.head.next
        self.head.next.prev = node
        self.head.next = node
        self.size += 1

    # Remove a node in O(1) when we hold the node itself.
    def remove(self, node):
        node.prev.next = node.next
        node.next.prev = node.prev
        node.prev = node.next = None
        self.size -= 1

    def pop_back(self):
        if self.size == 0:
            return None
        node = self.tail.prev
        self.remove(node)
        return node

    def keys(self):
        out, cur = [], self.head.next
        while cur is not self.tail:
            out.append(cur.key)
            cur = cur.next
        return out


if __name__ == "__main__":
    assert to_list(reverse_list(build([1, 2, 3, 4]))) == [4, 3, 2, 1]
    assert to_list(reverse_list(build([]))) == []
    assert to_list(reverse_list(build([7]))) == [7]
    assert to_list(reverse_list_rec(build([1, 2, 3]))) == [3, 2, 1]

    assert to_list(merge_two(build([1, 3, 5]), build([2, 3, 6]))) == [1, 2, 3, 3, 5, 6]
    assert to_list(merge_two(build([]), build([1]))) == [1]
    assert to_list(merge_two(build([]), build([]))) == []

    assert middle(build([1, 2, 3, 4, 5])).val == 3
    # Second middle for even length
    assert middle(build([1, 2, 3, 4])).val == 3

    # Build a cycle: 1 -> 2 -> 3 -> 4 -> 5 -> back to 3.
    head = build([1, 2, 3, 4, 5])
    nodes = []
    cur = head
    while cur:
        nodes.append(cur)
        cur = cur.next
    nodes[-1].next = nodes[2]
    assert has_cycle(head) is True
    assert cycle_start(head) is nodes[2]
    assert has_cycle(build([1, 2, 3])) is False
    assert cycle_start(build([1])) is None
    assert has_cycle(None) is False

    assert to_list(remove_nth_from_end(build([1, 2, 3, 4, 5]), 2)) == [1, 2, 3, 5]
    assert to_list(remove_nth_from_end(build([1]), 1)) == []
    assert to_list(remove_nth_from_end(build([1, 2]), 2)) == [2]

    assert is_palindrome(build([1, 2, 2, 1])) is True
    assert is_palindrome(build([1, 2, 3, 2, 1])) is True
    assert is_palindrome(build([1, 2])) is False
    assert is_palindrome(build([])) is True

    dl = DList()
    a, b, c = DNode("a", 1), DNode("b", 2), DNode("c", 3)
    for n in (a, b, c):
        dl.push_front(n)
    assert dl.keys() == ["c", "b", "a"]
    dl.remove(b)
    assert dl.keys() == ["c", "a"]
    assert dl.pop_back().key == "a"
    assert dl.pop_back().key == "c"
    assert dl.pop_back() is None and dl.size == 0
    print("reversed 1..4:", to_list(reverse_list(build([1, 2, 3, 4]))))
    print("merged:", to_list(merge_two(build([1, 3, 5]), build([2, 3, 6]))))
    print("middle of 1..5:", middle(build([1, 2, 3, 4, 5])).val)
    print("without 2nd from end:", to_list(remove_nth_from_end(build([1, 2, 3, 4, 5]), 2)))
    print("palindrome 1,2,2,1:", is_palindrome(build([1, 2, 2, 1])))
    print("all ok")
```
Test run (pass):

```text
reversed 1..4: [4, 3, 2, 1]
merged: [1, 2, 3, 3, 5, 6]
middle of 1..5: 3
without 2nd from end: [1, 2, 3, 5]
palindrome 1,2,2,1: True
all ok
```


| Function | Time | Space |
|---|---|---|
| `reverse_list` | O(n) | O(1) |
| `reverse_list_rec` | O(n) | O(n) stack |
| `merge_two` | O(n + m) | O(1) |
| `middle`, `has_cycle`, `cycle_start` | O(n) | O(1) |
| `remove_nth_from_end` | O(n), one pass | O(1) |
| `is_palindrome` | O(n) | O(1) (list changed) |
| `DList` push / remove / pop | O(1) | O(1) per node |

## 8. Worked example: dry run of `reverse_list` on 1 -> 2 -> 3

| step | prev | cur | nxt (saved) | action |
|---|---|---|---|---|
| start | None | 1 | | |
| 1 | 1 | 2 | 2 | `1.next = None` |
| 2 | 2 | 3 | 3 | `2.next = 1` |
| 3 | 3 | None | None | `3.next = 2` |

Return `prev` = 3, so the list is 3 -> 2 -> 1.

## 9. Worked example: why Floyd's second phase finds the entry

Let the tail before the cycle be `a` nodes long, the cycle be `c` nodes long, and let the meeting point be `b` steps into the cycle. `slow` walked `a + b`. `fast` walked `2(a + b)`, which is `a + b` plus some full laps, so `a + b = k * c` for some whole `k`. Then walking `a` more steps from the meeting point lands at the entry, because `b + a = k * c` is a full number of laps. A pointer from the head also walks `a` steps, so both meet at the entry. (Standard argument.)

## 10. Common mistakes

1. Losing the rest of the list: you overwrite `cur.next` before saving it.
2. No dummy head, so deleting the first node breaks.
3. `while fast.next.next` without checking `fast.next` for `None`.
4. Returning the old head after reversing. The new head is `prev`.
5. Forgetting `tail.next = None` when you build a list from parts, which makes a hidden cycle.
6. Recursion on a 10^5 long list in Python (see [02](02-big-o-time-and-space.md), the recursion limit is 1000).
7. Comparing nodes by value when you mean identity. Use `is` for "the same node".
8. In a doubly linked list: forgetting to update both `prev` and `next` of the two neighbours.
9. Not clearing a removed node's pointers (a stale pointer causes a bug later).

## 11. How it shows up in the interview

| Question file | Connection |
|---|---|
| [B10 LRU cache](../example-questions/B10-lru-cache.md) | The pack: "doubly-linked list + hash map, O(1) get/put". `DList` above is the base |
| [T10 design circular queue](../example-questions/T10-design-circular-queue.md) | Array or linked version of a queue |
| [T09 design memory allocator](../example-questions/T09-design-memory-allocator.md) | Free list of blocks (see also [A18 thread-safe allocator](../../system-coding/example-questions/A18-thread-safe-memory-allocator.md)) |
| [S00 insert in left-complete binary tree](../example-questions/S00-insert-left-complete-binary-tree.md) | Pointer thinking on nodes (a tree node is a list node with two children) |
| [A16 two queues in one array](../../system-coding/example-questions/A16-two-queues-one-array.md) | Free-slot chain stored inside an array |
| [A14 atomic stack with CAS](../../system-coding/example-questions/A14-atomic-stack-cas.md) | A stack as a linked list of nodes |
| [A03 search, insert, delete with exclusion](../../system-coding/example-questions/A03-search-insert-delete-exclusion.md) | The pack says a singly-linked-list variant exists |

## 12. Practice problems

Numbers checked in doocs/leetcode.

1. LeetCode 206 Reverse Linked List (both ways).
2. LeetCode 21 Merge Two Sorted Lists.
3. LeetCode 141 Linked List Cycle, then 142 Linked List Cycle II.
4. LeetCode 19 Remove Nth Node From End of List.
5. LeetCode 143 Reorder List (middle + reverse + merge).
6. LeetCode 234 Palindrome Linked List.
7. LeetCode 25 Reverse Nodes in k-Group.
8. LeetCode 146 LRU Cache.

## 13. Follow-ups with spoken answers

| Question | Say it like this |
|---|---|
| Why use a dummy head? | "Deleting or inserting at the head becomes the same as any other place. I return `dummy.next`, so I never write a special case for an empty list or for the first node." |
| Can you reverse a list recursively? What is the catch? | "Yes, it is shorter, but it uses O(n) stack. In Python the default limit is 1000 frames, so a long list raises `RecursionError`. I would write the loop version." |
| Why does Floyd's method find a cycle? | "Inside a cycle, the fast pointer gains one step on the slow pointer each turn, so it must land on it. If there is no cycle, fast reaches the end. It uses O(1) space, where a set uses O(n)." |
| Why is a doubly linked list used in an LRU cache? | "Because when a key is used I hold its node from the dict, and I can remove it from the middle in O(1). With a singly linked list I would need the previous node, which costs O(n)." |
| Array or linked list, which one? | "Array for fast reads by index and for cache speed. Linked list when I insert or remove at nodes I already hold, or at the front. In real programs arrays are usually faster, so I say that." |

## 14. Say it like this

> "I will use a dummy head so deleting the first node is not special.
> To reverse, I keep three pointers: `prev`, `cur` and `nxt`. I save `nxt` first, point `cur` back to `prev`, then move all three forward. Time O(n), space O(1).
> To find the middle, I move `slow` by one and `fast` by two. When `fast` reaches the end, `slow` is in the middle.
> For a cycle, if `fast` ever equals `slow`, there is a cycle. I check `fast` and `fast.next` for `None` first.
> For an LRU I use a doubly linked list with two sentinel nodes, so removing a node I already hold is O(1)."

## Sources

- Rubrik doc and SDE2 pack (Dharini's files): B10 note "doubly-linked list + hash map, O(1) get/put", A3 "singly-linked-list variant", A14 "linked-list node".
- Floyd's cycle detection and list patterns: standard textbook / interview knowledge.
- LeetCode numbers checked in [doocs/leetcode](https://github.com/doocs/leetcode) folder names (0019, 0021, 0025, 0141, 0142, 0143, 0146, 0206, 0234).
