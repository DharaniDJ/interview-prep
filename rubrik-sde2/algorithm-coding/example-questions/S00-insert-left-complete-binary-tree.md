# S00: Insert a node in a left-complete binary tree

Source: the sample question in the Rubrik interview doc ("insert a node in a left-complete binary tree; a linear solution is a good start, you may be asked for a more optimal one, with time and space analysis"). Pack difficulty: not rated (it is a sample question, not in the DSA bank).
Back to the [questions index](00-index.md). Related: [14-trees-and-bst](../lessons/14-trees-and-bst.md), [B06-bst-implementation-inorder](B06-bst-implementation-inorder.md).

## 1. The prompt in my own words

We have a binary tree. All levels are full, except maybe the last one. The last level is filled from the left, with no gaps. Write `insert(val)` that adds one new node so the tree is still shaped like that.

"Left-complete" is not a standard name. I read it as a **complete binary tree**, the same shape as a heap. I will say this to the interviewer first.

## 2. What the interviewer tests

- Do you ask what the shape rule is before you code?
- Can you give a working O(n) answer fast (BFS)?
- Can you use the shape to do better (heights, then bits)?
- Can you explain why each faster answer is correct, and state the cost?

## 3. Clarifying questions, with the default answers I will use

| Question | Default answer |
|---|---|
| Is "left-complete" the same as a complete binary tree? | Yes. Last level filled left to right. |
| Is it a heap? Do values need an order? | No. Only the shape matters. |
| Do nodes have parent pointers? | No. |
| Do I know the node count? Can I store it? | Not given. First solve without it. Then ask if I may keep `size`. |
| Many inserts, or one? | Many. So cost per insert matters. |
| Empty tree? | Return a new root. |

## 4. Assumptions

- Plain `Node(val, left, right)`. No parent pointer.
- Inserts only. No delete.
- Shape stays complete after each insert.
- Node numbers start at 1 at the root. Node `i` has children `2i` and `2i+1`. This is the heap numbering. I use it in approach 3.

## 5. Brute force: BFS, O(n)

Think of a queue at a ticket counter. People go in level by level, left to right. The first node that has an empty child slot is the parent of the new node.

- Time: O(n). In the worst case we visit almost every node.
- Space: O(w), where w is the widest level. That is up to n/2, so O(n).

This is the answer I give in the first 3 minutes. It is correct and short. It is `insert_bfs` in the code below.

## 6. Thought process to the better approach

The BFS ignores the shape. We know a lot about the shape:

1. A **perfect** subtree (every level full) has the same leftmost depth and rightmost depth.
2. In a complete tree, at a node with two children, only three cases exist.

| Left depth vs right depth (walk down the left side) | What it means | Where the next slot is |
|---|---|---|
| equal, and right subtree is perfect | whole subtree is perfect | far-left new level: go **left** |
| equal, and right subtree is not perfect | left is full, right is still filling | go **right** |
| left is one deeper, and left is perfect | left has a full last level, right is one level shorter | go **right** |
| left is one deeper, and left is not perfect | last level is still filling on the left | go **left** |

(Why equal depth means the left is full: if the left had a gap on its last level, then the right, being to the right of the gap, could not reach the last level at all. So the right would be shallower.)

Each step down costs a few "walk down one side" loops. Each loop is O(log n). We take at most log n steps. So **O(log² n)**. Space is O(1).

Then one more idea: if I know `size`, I do not need to look at the tree at all. The new node is number `size + 1`. In binary, drop the leading 1. The remaining bits are the path. `0` means left, `1` means right. This is the same trick used for heaps stored as trees.

Example, node 6 = `110`. Drop the leading 1: `10`. Right, then left. Parent is node 3, new node is the left child of 3. The next to last bit tells how to reach the parent. The last bit tells which side of the parent.

```text
        1            numbers by level:
      /   \          1
     2     3         2 3
    / \   /          4 5 6
   4   5 6           6 = binary 110 -> after the leading 1: "10" -> right, left
```

Cost: **O(log n) time**, because the number has log n bits. Space O(1). The tree must keep its `size`. If the size is not stored, counting it costs O(log² n) with the height trick (the same as LC-style "count nodes of a complete tree"). I do not claim an LC number here because I did not check it.

## 7. Optimal Python code

All three approaches are in one script. It builds the same tree with all three and compares.

```python
from collections import deque


class Node:
    def __init__(self, val):
        self.val = val
        self.left = None
        self.right = None


# Approach 1: BFS. Find the first node (level by level) that has a free child slot. O(n) time, O(w) space.
def insert_bfs(root, val):
    new = Node(val)
    if root is None:
        return new
    q = deque([root])
    while q:
        cur = q.popleft()
        # left slot is filled before the right slot in a complete tree
        if cur.left is None:
            cur.left = new
            return root
        if cur.right is None:
            cur.right = new
            return root
        q.append(cur.left)
        q.append(cur.right)
    return root


# Number of nodes on the leftmost path below node (0 if node is None).
def left_depth(node):
    d = 0
    while node:
        d += 1
        node = node.left
    return d


# Number of nodes on the rightmost path below node (0 if node is None).
def right_depth(node):
    d = 0
    while node:
        d += 1
        node = node.right
    return d


# A subtree of a complete tree is perfect when its leftmost and rightmost paths are equally long.
def is_perfect(node):
    return left_depth(node) == right_depth(node)


# Approach 2: use heights to choose left or right at each step. O(log^2 n): log n levels, O(log n) per height walk.
def insert_heights(root, val):
    new = Node(val)
    if root is None:
        return new
    cur = root
    while True:
        if cur.left is None:
            cur.left = new
            return root
        if cur.right is None:
            cur.right = new
            return root
        dl = left_depth(cur.left)
        dr = left_depth(cur.right)
        if dl == dr:
            # same height: left is full. If right is full too, the new level starts on the far left.
            go_left = is_perfect(cur.right)
        else:
            # left is one level taller: right is full. If left is full too, go right to start its new level.
            go_left = not is_perfect(cur.left)
        cur = cur.left if go_left else cur.right


class CompleteTree:
    # Approach 3: keep the size. Node number n+1 (root = 1) has its path written in the bits of n+1.
    def __init__(self):
        self.root = None
        self.size = 0

    # O(log n) time, O(1) space.
    def insert(self, val):
        new = Node(val)
        self.size += 1
        pos = self.size
        if pos == 1:
            self.root = new
            return
        # bits after the leading 1, from high to low: 0 = go left, 1 = go right
        bits = bin(pos)[3:]
        cur = self.root
        # walk all bits except the last one to reach the parent
        for b in bits[:-1]:
            cur = cur.right if b == "1" else cur.left
        # the last bit says which child slot of the parent is used
        if bits[-1] == "1":
            cur.right = new
        else:
            cur.left = new


# Level-order list of values, used for checking.
def level_order(root):
    out = []
    q = deque([root] if root else [])
    while q:
        n = q.popleft()
        out.append(n.val)
        for c in (n.left, n.right):
            if c:
                q.append(c)
    return out


# Heap-shape rule: the node numbered i (1-based) has children 2i and 2i+1.
def is_complete(root):
    if root is None:
        return True
    q = deque([root])
    seen_gap = False
    while q:
        n = q.popleft()
        for c in (n.left, n.right):
            if c is None:
                seen_gap = True
            else:
                if seen_gap:
                    return False
                q.append(c)
    return True


if __name__ == "__main__":
    # all three methods must build the same tree: values 1..40 appear in level order
    r_bfs = r_h = None
    ct = CompleteTree()
    for v in range(1, 41):
        r_bfs = insert_bfs(r_bfs, v)
        r_h = insert_heights(r_h, v)
        ct.insert(v)
        assert level_order(r_bfs) == list(range(1, v + 1))
        assert level_order(r_h) == list(range(1, v + 1))
        assert level_order(ct.root) == list(range(1, v + 1))
        assert is_complete(r_h) and is_complete(ct.root)
    # empty tree and single insert
    assert insert_bfs(None, 7).val == 7
    assert insert_heights(None, 7).val == 7
    # shape after 6 inserts: 3 has left child 6 only
    t = None
    for v in range(1, 7):
        t = insert_heights(t, v)
    assert t.right.left.val == 6 and t.right.right is None
    # bit path for node 6 is "10" -> after the leading 1: "10" = right, then left
    assert bin(6)[3:] == "10"
    # big tree: 2**12 - 1 nodes is perfect, next insert starts a new level at far left
    ct2 = CompleteTree()
    for v in range(1, 2**12):
        ct2.insert(v)
    assert is_perfect(ct2.root)
    ct2.insert(0)
    d = 0
    n = ct2.root
    while n.left:
        n = n.left
        d += 1
    assert n.val == 0 and d == 12
    print("all asserts passed; level order of 6 nodes:", level_order(t))
```

## 8. Dry run on a small input

Insert 1..6, using approach 2 (heights). Insert the 6th value into this tree:

```text
      1
    /   \
   2     3
  / \
 4   5
```

| Step | cur | Has both children? | Left depth | Right depth | Decision |
|---|---|---|---|---|---|
| 1 | 1 | yes | left_depth(2) = 2 | left_depth(3) = 1 | left is deeper. Is left (node 2) perfect? left depth 2, right depth 2: yes. So go **right** |
| 2 | 3 | no, left is empty | | | put 6 as the left child of 3 |

Result: 3.left = 6. Matches the bit path `10` (right, left).

## 9. Tests and edge cases

Edge cases covered by the asserts: empty tree, a single insert, 40 inserts where all three methods must give a level order of 1..n, shape after 6 inserts, a perfect tree of 4095 nodes where the next node must go to the far left of a new level.

### Test run

```text
$ python3 s00.py
all asserts passed; level order of 6 nodes: [1, 2, 3, 4, 5, 6]
(exit code 0)
```

## 10. Complexity

| Approach | Time | Space | Needs size? |
|---|---|---|---|
| BFS | O(n) | O(n) | no |
| Heights | O(log² n) | O(1) | no |
| Bits of position | O(log n) | O(1) | yes |

## 11. How to present it in a 45-minute round

| Minutes | What I do |
|---|---|
| 0-5 | Repeat the problem. Ask the 6 questions. Say "I read left-complete as complete binary tree." Draw a tree with 6 nodes. |
| 5-10 | Say the BFS idea. Give the cost. Say "I will code this first, then improve." |
| 10-17 | Write `insert_bfs`. Run on the 6-node example by hand. |
| 17-22 | Say why O(n) is wasteful. Show the 4-row table of cases. |
| 22-33 | Write `insert_heights`. Say the cost: O(log² n). |
| 33-38 | Ask "may I keep the size?" Show the bit path. Write `CompleteTree.insert`. |
| 38-43 | Test: empty tree, one node, perfect tree, the next node after a perfect tree. |
| 43-45 | Compare the three. Ask if they want parent pointers or a delete. |

## 12. Follow-ups, with spoken answers

**Q: How do I get the size if it is not stored?**
"I count nodes with heights. At each node, if the left and right depth are equal, the left side is a perfect tree with 2^h - 1 nodes. I add that and go right. If not, the right side is perfect. I add that and go left. That is O(log² n)."

**Q: What if the tree is a heap and I must keep the heap order?**
"I put the value at the new position, then swap it up with its parent while it is smaller. This adds O(log n). With a parent pointer, or with the bit path saved in a stack, I can do it."

**Q: What about delete of the last node?**
"The last node is number `size`. I use the same bit path to reach its parent and set that child to None. Then `size` goes down by one."

**Q: Why not store the tree in an array?**
"For a complete tree an array is best. Insert is `append`. Children of `i` are `2i` and `2i+1`. It is O(1) amortized. The question asks about nodes, so I used pointers."

**Q: Thread-safe?**
"Wrap the insert in one lock. The GIL does not make a multi-step update like this atomic. I would ask which classes I am allowed to use." (See [A03-search-insert-delete-exclusion](../../system-coding/example-questions/A03-search-insert-delete-exclusion.md) for locking patterns.)

## 13. Common mistakes

- Making the new node a child of the first node with one free slot found by DFS. DFS does not go level by level, so the shape breaks.
- Forgetting the case "tree is perfect, the new node starts a new level".
- In the bit path: using the leading 1, or reading the bits low to high.
- Off by one: `size` before or after the insert.
- Saying the O(log² n) walk is O(log n).

## 14. Say it like this

"First, I want to check the shape. By left-complete I mean a complete binary tree: all levels full, the last level filled from the left. Is that right?

My first idea is BFS. I walk level by level and stop at the first node with a free child slot. That is O(n) time and O(n) space. It works, so I will write it first.

But we can use the shape. At a node, I compare the depth of the left side and the right side. If they are equal, the left side is full, so the next slot is on the right. If the left is deeper, then the right is full. I go left, unless the left is also full. That is one walk of O(log n) at each of log n levels, so O(log squared n), and O(1) space.

If I can keep the size, I can do better. The new node is number size plus one. I write that number in binary and drop the first bit. Zero means left. One means right. I follow those bits from the root. That is O(log n) time and O(1) space.

Let me test: empty tree, one node, a perfect tree, and the node right after a perfect tree."
