# 14. Trees and BST

The Rubrik doc's sample Algo Coding question is "insert a node in a left-complete binary tree" (linear first, then a better way). The pack's B6 is "BST implementation + inorder traversal". Trees are in the doc's Graphs & Trees topic.

Previous: [13](13-recursion-and-backtracking.md). Next: [15](15-lca-and-binary-lifting.md). [Index](00-index.md).

## 1. The idea in plain words

A tree is nodes joined by parent-child links, with no cycles. One node is the root. A binary tree has at most two children per node (left, right).

Words you must know:

- **Height**: number of levels (or edges) from the root to the deepest leaf. Pick one meaning and say it.
- **Complete tree**: every level is full except maybe the last, which fills from the left. Because of this you can store it in an array.
- **Balanced tree**: height is O(log n).
- **BST (binary search tree)**: for every node, all values in the left subtree are smaller, all values in the right subtree are bigger. Inorder traversal gives sorted order.

Traversals:

| Name | Order | Typical use |
|---|---|---|
| Preorder | node, left, right | copy a tree, serialise |
| Inorder | left, node, right | sorted order in a BST |
| Postorder | left, right, node | delete a tree, compute sizes from children |
| Level order | level by level (BFS with a queue) | shortest depth, per-level work |

BST operations take O(h). If the tree is balanced, h = log n. If you insert sorted values, the tree becomes a linked list and h = n. Self-balancing trees (AVL, red-black) keep h = O(log n) by rotations. In an interview, you name them and say why; you rarely code them.

## 2. Real-life analogy

A company chart: the CEO is the root, managers are inner nodes, staff are leaves.

A BST is a guessing game with a sorted phone book: "Is the name before or after this page?" Each answer drops half the book, if the book is balanced. If you add names in alphabetical order to a badly built book, you end up with one long page chain.

## 3. Diagram

```text
        4
      /   \
     2     6        inorder   1 2 3 4 5 6 7
    / \   / \       preorder  4 2 1 3 6 5 7
   1   3 5   7      postorder 1 3 2 5 7 6 4
                    level     [4] [2 6] [1 3 5 7]
```

Complete tree in an array (1-based):

```text
index:   1  2  3  4  5  6
value:   A  B  C  D  E  F
parent(i) = i // 2        children(i) = 2i, 2i + 1
        A
      B   C
     D E  F
```

```mermaid
flowchart TD
    A((4)) --> B((2))
    A --> C((6))
    B --> D((1))
    B --> E((3))
    C --> F((5))
    C --> G((7))
```

## 4. Signals in a problem

- "Binary tree", "BST", "subtree", "depth", "path sum", "ancestor".
- "Sorted order from a BST" = inorder.
- "Per level" = level order.
- "Insert into a left-complete tree" = use array indexing or the bits of the node number.
- "The tree is huge or skewed" = iterative, not recursive, because Python stops at depth 1000.
- "Closest value", "k-th smallest" in a BST = inorder with early stop.

## 5. Template code

Contents: `Node`, recursive and iterative traversals, level order, height, `BST` (insert, search, delete with three cases), `is_valid_bst` with ranges, complete-tree array indexing, balanced BST from a sorted list.

```python
from collections import deque


class Node:
    def __init__(self, val, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


# Recursive traversals. Depth = tree height (can hit the 1000 limit on a skewed tree).
def inorder(n, out=None):
    out = [] if out is None else out
    if n:
        inorder(n.left, out)
        out.append(n.val)
        inorder(n.right, out)
    return out


def preorder(n, out=None):
    out = [] if out is None else out
    if n:
        out.append(n.val)
        preorder(n.left, out)
        preorder(n.right, out)
    return out


def postorder(n, out=None):
    out = [] if out is None else out
    if n:
        postorder(n.left, out)
        postorder(n.right, out)
        out.append(n.val)
    return out


# Iterative inorder with our own stack: go left as far as possible, then visit.
def inorder_iter(root):
    out, st, cur = [], [], root
    while cur or st:
        while cur:
            st.append(cur)
            cur = cur.left
        cur = st.pop()
        out.append(cur.val)
        cur = cur.right
    return out


# Iterative preorder: pop, visit, push right then left.
def preorder_iter(root):
    out, st = [], [root] if root else []
    while st:
        n = st.pop()
        out.append(n.val)
        if n.right:
            st.append(n.right)
        if n.left:
            st.append(n.left)
    return out


# Iterative postorder: reverse of (root, right, left).
def postorder_iter(root):
    out, st = [], [root] if root else []
    while st:
        n = st.pop()
        out.append(n.val)
        if n.left:
            st.append(n.left)
        if n.right:
            st.append(n.right)
    return out[::-1]


# Level order (BFS) with a deque.
def level_order(root):
    out = []
    q = deque([root] if root else [])
    while q:
        out.append([n.val for n in q])
        for _ in range(len(q)):
            n = q.popleft()
            if n.left:
                q.append(n.left)
            if n.right:
                q.append(n.right)
    return out


def height(n):
    return 0 if n is None else 1 + max(height(n.left), height(n.right))


class BST:
    def __init__(self):
        self.root = None

    # insert: walk down, attach at the empty spot. Duplicates are ignored here.
    def insert(self, v):
        if self.root is None:
            self.root = Node(v)
            return
        cur = self.root
        while True:
            if v < cur.val:
                if cur.left is None:
                    cur.left = Node(v)
                    return
                cur = cur.left
            elif v > cur.val:
                if cur.right is None:
                    cur.right = Node(v)
                    return
                cur = cur.right
            else:
                return

    def search(self, v):
        cur = self.root
        while cur:
            if v == cur.val:
                return True
            cur = cur.left if v < cur.val else cur.right
        return False

    # delete: 0 children -> remove; 1 child -> replace by child;
    # 2 children -> copy the inorder successor (smallest on the right), delete that.
    def delete(self, v):
        def rec(n, v):
            if n is None:
                return None
            if v < n.val:
                n.left = rec(n.left, v)
            elif v > n.val:
                n.right = rec(n.right, v)
            else:
                if n.left is None:
                    return n.right
                if n.right is None:
                    return n.left
                s = n.right
                while s.left:
                    s = s.left
                n.val = s.val
                n.right = rec(n.right, s.val)
            return n

        self.root = rec(self.root, v)

    def inorder(self):
        return inorder_iter(self.root)


# Validate BST: pass down allowed (low, high) range. Checking only the parent is a classic bug.
def is_valid_bst(n, lo=float("-inf"), hi=float("inf")):
    if n is None:
        return True
    if not lo < n.val < hi:
        return False
    return is_valid_bst(n.left, lo, n.val) and is_valid_bst(n.right, n.val, hi)


# Complete tree in an array (1-based): parent i//2, children 2i and 2i+1.
def parent(i):
    return i // 2


def children(i):
    return 2 * i, 2 * i + 1


# Build a balanced BST from sorted data: middle is the root.
def build_balanced(a, lo=0, hi=None):
    hi = len(a) if hi is None else hi
    if lo >= hi:
        return None
    mid = (lo + hi) // 2
    return Node(a[mid], build_balanced(a, lo, mid), build_balanced(a, mid + 1, hi))


if __name__ == "__main__":
    #        4
    #      2   6
    #     1 3 5 7
    t = Node(4, Node(2, Node(1), Node(3)), Node(6, Node(5), Node(7)))
    assert inorder(t) == inorder_iter(t) == [1, 2, 3, 4, 5, 6, 7]
    assert preorder(t) == preorder_iter(t) == [4, 2, 1, 3, 6, 5, 7]
    assert postorder(t) == postorder_iter(t) == [1, 3, 2, 5, 7, 6, 4]
    assert level_order(t) == [[4], [2, 6], [1, 3, 5, 7]]
    assert height(t) == 3
    assert is_valid_bst(t)
    # looks fine locally but 3 is in the right subtree of 4: invalid
    bad = Node(4, Node(2), Node(6, Node(3), Node(7)))
    assert not is_valid_bst(bad)

    b = BST()
    for v in [5, 3, 8, 1, 4, 7, 9, 2, 6]:
        b.insert(v)
    assert b.inorder() == list(range(1, 10))
    assert b.search(6) and not b.search(10)
    # leaf
    b.delete(1)
    # node 3 has children 2 and 4: two-children case
    b.delete(3)
    # the root, two children
    b.delete(5)
    assert b.inorder() == [2, 4, 6, 7, 8, 9]
    assert is_valid_bst(b.root)
    # missing value: no change
    b.delete(100)
    assert b.inorder() == [2, 4, 6, 7, 8, 9]

    # sorted inserts make a skewed tree: height n. Balanced build: height log n.
    skew = BST()
    for v in range(50):
        skew.insert(v)
    assert height(skew.root) == 50
    assert height(build_balanced(list(range(50)))) == 6
    assert inorder(build_balanced(list(range(50)))) == list(range(50))

    # index 0 is unused
    arr = [None, "A", "B", "C", "D", "E", "F"]
    assert arr[parent(5)] == "B" and [arr[i] for i in children(3) if i < len(arr)] == ["F"]
    assert parent(5) == 2 and children(3) == (6, 7)
    print("inorder:", inorder(t), "| level order:", level_order(t), "| BST after deletes:", b.inorder())
    print("all tree checks passed")
```

Test run:

```text
inorder: [1, 2, 3, 4, 5, 6, 7] | level order: [[4], [2, 6], [1, 3, 5, 7]] | BST after deletes: [2, 4, 6, 7, 8, 9]
all tree checks passed
```

## 6. Thought process

1. **Brute force** for BST search: flatten with inorder, scan the list. O(n).
2. **Use the order.** At each node go left or right. O(h).
3. **Recursion first, iteration if needed.** Say "tree problems are 'solve left, solve right, combine'". Then write the base case `if not node: return ...`.

Complexity:

| Operation | Balanced | Skewed |
|---|---|---|
| BST search, insert, delete | O(log n) | O(n) |
| Any traversal | O(n) time | O(n) time |
| Traversal stack space | O(h) (recursion) | O(n) |
| Level order space | O(width), up to O(n/2) | O(1) |
| Build balanced BST from sorted | O(n) | |

**Insert into a left-complete tree (the doc's sample, see [S00](../example-questions/S00-insert-left-complete-binary-tree.md)).** Linear: BFS to find the first node with a missing child, O(n). Better: with n nodes in an array (1-based) the new node is number n + 1 and its parent is `(n + 1) // 2`. With pointers only, read the bits of n + 1 after the leading 1: 0 means left, 1 means right. That walks O(log n) steps. The full answer and tests are in the question file, so I do not repeat them here.

## 7. Worked examples with dry runs

**Iterative inorder on the sample tree.** `cur=4`.
- Push 4, go left: push 2, push 1, cur = None.
- Pop 1, visit. cur = 1.right = None.
- Pop 2, visit. cur = 3. Push 3. cur = None.
- Pop 3, visit. cur = None.
- Pop 4, visit. cur = 6. Push 6, push 5.
- Pop 5, visit. Pop 6, visit. cur = 7, push 7.
- Pop 7, visit. Stack empty, cur None. Done: 1 2 3 4 5 6 7.

**BST delete, three cases.**
- Leaf: return None to the parent.
- One child: return that child to the parent.
- Two children: find the inorder successor (the smallest in the right subtree). Copy its value into this node. Delete the successor from the right subtree.

In the test: tree built from 5, 3, 8, 1, 4, 7, 9, 2, 6. Delete 1 (leaf). Delete 3 (now has children 2 and 4, so two-children case: successor is 4). Delete 5 (root, two children: successor is 6). Inorder after: 2 4 6 7 8 9. The test run asserts it.

**Validate a BST.** Checking only "left child < node < right child" is wrong. Tree `4 / (2, 6 / (3, 7))`: 3 is smaller than 6, so it is fine locally, but 3 sits in the right subtree of 4 and should be bigger than 4. We pass `(low, high)` down. At node 3 the range is `(4, 6)`, 3 is out, so invalid.

**Balanced build.** Sorted `[1..7]`. Middle 4 is the root. Left half builds the left subtree, right half the right. Height is log n. Inserting 0..49 in order gives height 50. The balanced build gives height 6 (the test asserts both).

## 8. Common mistakes

- Validating a BST by comparing only with the parent.
- Forgetting that inorder is sorted only for a BST.
- BST delete: not handling the root, or losing the subtree when copying the successor.
- Duplicates in a BST: decide where they go (left, right, or a count) and say it.
- Recursion on a tree with 100,000 nodes in a chain: `RecursionError`. Use the iterative form.
- Level order without `for _ in range(len(q))`: levels mix.
- Height defined in nodes vs edges: say which one.
- Using a list as a queue (`pop(0)` is O(n)). Use `deque`.
- Array tree: mixing 0-based (children `2i+1`, `2i+2`) and 1-based (`2i`, `2i+1`).

## 9. How it shows up in the interview

- Doc sample: insert into a left-complete binary tree: [S00-insert-left-complete-binary-tree](../example-questions/S00-insert-left-complete-binary-tree.md).
- B06 BST implementation plus inorder traversal: [B06-bst-implementation-inorder](../example-questions/B06-bst-implementation-inorder.md).
- B13 LCA with binary lifting: [B13-lca-binary-lifting](../example-questions/B13-lca-binary-lifting.md), next lesson [15](15-lca-and-binary-lifting.md).
- F2 "four DSA questions: trees, partition DP and array problems": [F02-oa-trees-and-partition-dp-patterns](../example-questions/F02-oa-trees-and-partition-dp-patterns.md).
- D05 directory tree sizes (postorder: size of a folder = own files + children): [D05-directory-tree-sizes](../example-questions/D05-directory-tree-sizes.md).
- [GUESS: standard knowledge, not from the pack] Storage follow-up: a B-tree is a wide search tree made for disks. See section 12.
- Range queries on trees of ranges: [22](22-segment-tree-and-fenwick-tree.md).

## 10. Practice problems

1. Maximum depth of a binary tree.
2. Invert a binary tree.
3. Level order traversal and zigzag level order.
4. Validate a BST.
5. Kth smallest element in a BST (inorder with early stop).
6. Convert a sorted array to a balanced BST.
7. Delete a node in a BST.
8. Insert into a left-complete tree in O(log n): [S00](../example-questions/S00-insert-left-complete-binary-tree.md).

## 11. Say it like this

> A BST keeps smaller values on the left and bigger values on the right. Search, insert and delete walk one path from the root, so they cost O(h). On a balanced tree h is log n. If values come in sorted order the tree is a chain and h is n, so real systems use self-balancing trees like AVL or red-black.
>
> Inorder traversal of a BST gives sorted values. I write traversals recursively first. If the tree can be deep, I use my own stack, because Python stops at about 1000 frames.
>
> For a complete tree I store nodes in an array. The parent of i is i divided by 2, and the children are 2i and 2i plus 1. So the next free slot is always at the end.

## 12. Follow-ups

**Q1. Insert into a left-complete tree: why is the fast way O(log n)?**

> With n nodes, the new node is number n + 1. Write n + 1 in binary and drop the leading 1. The other bits are the path from the root: 0 means left, 1 means right. The path has about log2(n) steps, so it is O(log n), against O(n) for a level-order scan. If nodes can be deleted, I keep a size counter and delete by swapping with the last node, as in a heap. Full answer and tests are in [S00-insert-left-complete-binary-tree](../example-questions/S00-insert-left-complete-binary-tree.md).

**Q2. A BST becomes a chain. How do you stop that?**

> I use a self-balancing tree. AVL trees and red-black trees rotate nodes after insert and delete, so the height stays O(log n). Another way is to build once from sorted data (middle is the root). In Python I would use a sorted list with `bisect` if I do not need to write the tree myself.

**Q3. Why B-trees for disks?**

> [GUESS: standard knowledge, no source opened] A disk read is slow and reads a whole block. A B-tree node holds many keys, about one block, so the tree is very wide and very short. Fewer levels means fewer disk reads.

**Q4. Tree has 100,000 nodes in a chain. Your recursive code fails. Why?**

> Python allows 1000 frames by default, so a chain of 100,000 raises `RecursionError`. I switch to the iterative traversals in the lesson (`inorder_iter`, `preorder_iter`), which use my own stack.
