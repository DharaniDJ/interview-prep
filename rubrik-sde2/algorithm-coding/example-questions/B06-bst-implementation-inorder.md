# B06: Binary search tree: insert, search, delete, inorder (recursive and iterative)

Source: pack question bank B6: "BST implementation + inorder traversal." Pack difficulty: Easy-medium (matched by counting: the pack prints 17 ratings for B2 to B18, so the order is reliable).
Back to the [questions index](00-index.md). Related: [14-trees-and-bst](../lessons/14-trees-and-bst.md), [S00-insert-left-complete-binary-tree](S00-insert-left-complete-binary-tree.md).

## 1. The prompt in my own words

Write a binary search tree class. For every node, keys in the left subtree are smaller and keys in the right subtree are larger. Support `insert`, `search`, `delete`, and an inorder walk that returns the keys in sorted order. Show the recursive way and the iterative way.

## 2. What the interviewer tests

- Clean basics, no bugs, fast.
- The three delete cases, especially the node with two children.
- Recursion vs a loop. Do you know a skewed tree can break recursion?
- Do you test it (against a sorted list or set)?

## 3. Clarifying questions, with default answers

| Question | Default answer |
|---|---|
| Duplicate keys? | Ignore them (it is a set). Other choice: count per node. |
| Key type? | Anything that can be compared with `<`. |
| Is the tree balanced? | No. Plain BST. |
| What does delete return? | `True` if found (iterative), nothing for the recursive one. |
| Parent pointers? | No. |
| Max size? | Up to about 1e5 nodes [GUESS]. A sorted insert order makes a chain, so I use loops. |

## 4. Assumptions

- No balancing.
- Delete of a node with two children uses the **inorder successor** (smallest key of the right subtree).
- Python's recursion limit is 1000 by default.

## 5. Brute force, with code and cost

A sorted list with `bisect`: search O(log n), insert and delete O(n) because of the shift, inorder is the list. It is simple, and good in practice. But the question wants a tree. The BST has O(h) per operation, where `h` is the height. O(log n) if the tree is balanced, O(n) for a chain. The tree is the answer here, and the sorted list is my test reference (I use a Python `set`).

## 6. Thought process to the better approach

**Insert.** Walk down: go left if the key is smaller, right if it is larger. At an empty place, put the new node. Equal key: stop.

**Search.** The same walk. Return `True` if the key is found.

**Delete.** Find the node, then three cases:

| Case | What to do |
|---|---|
| Leaf | Remove it (its parent points to `None`). |
| One child | The parent points to that child. |
| Two children | Copy the smallest key from the right subtree into this node. Then delete that smallest node. It has no left child, so it is case 1 or 2. |

Why the successor works: it is larger than everything on the left, and smaller than or equal to everything else on the right. So the BST rule still holds.

**Inorder.** Left, node, right. This gives sorted order.
- Recursive: three lines.
- Iterative: a stack. Go left as far as you can, pushing nodes. Pop one, record it, then move to its right child.

**Why iterative at all?** Insert 1, 2, 3, ... in order. The tree becomes a chain with height n. A recursive method then needs n frames. In Python, a chain of a few thousand nodes raises `RecursionError`. The test below shows it for 5,000 nodes. The loop versions have no such limit. (You can also raise the limit with `sys.setrecursionlimit`, but deep recursion can still crash the interpreter, so I do not rely on it.)

## 7. Optimal Python code

```python
import random


class Node:
    def __init__(self, key):
        self.key = key
        self.left = None
        self.right = None


class BST:
    # Duplicate keys are ignored (a set). [ASSUMPTION] ask the interviewer.
    def __init__(self):
        self.root = None
        self.size = 0

    # ---------- recursive versions (short; depth = tree height) ----------
    def insert_rec(self, key):
        self.root = self._ins(self.root, key)

    def _ins(self, node, key):
        if node is None:
            self.size += 1
            return Node(key)
        if key < node.key:
            node.left = self._ins(node.left, key)
        elif key > node.key:
            node.right = self._ins(node.right, key)
        return node

    def search_rec(self, key):
        return self._find(self.root, key)

    def _find(self, node, key):
        if node is None:
            return False
        if key == node.key:
            return True
        return self._find(node.left if key < node.key else node.right, key)

    def delete_rec(self, key):
        self.root = self._del(self.root, key)

    def _del(self, node, key):
        if node is None:
            return None
        if key < node.key:
            node.left = self._del(node.left, key)
        elif key > node.key:
            node.right = self._del(node.right, key)
        else:
            self.size -= 1
            # zero or one child: the child (or None) takes this place
            if node.left is None:
                return node.right
            if node.right is None:
                return node.left
            # two children: copy the smallest key of the right side here, then delete that key below
            succ = node.right
            while succ.left:
                succ = succ.left
            node.key = succ.key
            # _del will subtract 1 again, so add it back first
            self.size += 1
            node.right = self._del(node.right, succ.key)
        return node

    def inorder_rec(self):
        out = []
        self._in(self.root, out)
        return out

    def _in(self, node, out):
        if node:
            self._in(node.left, out)
            out.append(node.key)
            self._in(node.right, out)

    # ---------- iterative versions (safe for a very tall tree) ----------
    def insert(self, key):
        if self.root is None:
            self.root = Node(key)
            self.size += 1
            return
        cur = self.root
        while True:
            if key == cur.key:
                return
            side = "left" if key < cur.key else "right"
            nxt = getattr(cur, side)
            if nxt is None:
                setattr(cur, side, Node(key))
                self.size += 1
                return
            cur = nxt

    def search(self, key):
        cur = self.root
        while cur:
            if key == cur.key:
                return True
            cur = cur.left if key < cur.key else cur.right
        return False

    def delete(self, key):
        parent, cur = None, self.root
        while cur and cur.key != key:
            parent = cur
            cur = cur.left if key < cur.key else cur.right
        if cur is None:
            return False
        if cur.left and cur.right:
            # two children: find the smallest node on the right and remember its parent
            sp, succ = cur, cur.right
            while succ.left:
                sp, succ = succ, succ.left
            cur.key = succ.key
            # now remove succ instead; it has no left child
            parent, cur = sp, succ
        child = cur.left or cur.right
        if parent is None:
            self.root = child
        elif parent.left is cur:
            parent.left = child
        else:
            parent.right = child
        self.size -= 1
        return True

    # Inorder with an explicit stack. O(n) time, O(h) space.
    def inorder(self):
        out, stack, cur = [], [], self.root
        while cur or stack:
            # go as far left as possible
            while cur:
                stack.append(cur)
                cur = cur.left
            cur = stack.pop()
            out.append(cur.key)
            # then handle the right side
            cur = cur.right
        return out


if __name__ == "__main__":
    # fixed example
    t = BST()
    for k in [50, 30, 70, 20, 40, 60, 80]:
        t.insert(k)
    assert t.inorder() == t.inorder_rec() == [20, 30, 40, 50, 60, 70, 80]
    assert t.search(60) and not t.search(65)
    # delete a leaf, a node with one child, a node with two children, the root
    t.delete(20)
    t.delete(30)
    assert t.inorder() == [40, 50, 60, 70, 80]
    t.delete(50)
    assert t.root.key == 60 and t.inorder() == [40, 60, 70, 80]
    assert t.delete(999) is False
    # duplicates ignored
    t.insert(60)
    assert t.size == 4
    # empty tree
    e = BST()
    assert e.inorder() == [] and not e.search(1) and e.delete(1) is False
    # random operations against a Python set, both styles
    rnd = random.Random(3)
    for style in ("iter", "rec"):
        t, ref = BST(), set()
        for _ in range(3000):
            k = rnd.randint(0, 200)
            op = rnd.choice("idsi")
            if op == "i":
                (t.insert if style == "iter" else t.insert_rec)(k)
                ref.add(k)
            elif op == "d":
                (t.delete if style == "iter" else t.delete_rec)(k)
                ref.discard(k)
            else:
                assert (t.search if style == "iter" else t.search_rec)(k) == (k in ref)
            assert t.size == len(ref)
        assert t.inorder() == t.inorder_rec() == sorted(ref)
    # a sorted insert order makes a chain; iterative code handles 5000 nodes, recursion would not
    chain = BST()
    for k in range(5000):
        chain.insert(k)
    assert len(chain.inorder()) == 5000 and chain.search(4999)
    try:
        chain.inorder_rec()
        recursion_failed = False
    except RecursionError:
        recursion_failed = True
    print("recursive inorder on a 5000-node chain raised RecursionError:", recursion_failed)
    print("all asserts passed")
```

## 8. Dry run on a small input

Insert `50, 30, 70, 20, 40, 60, 80`:

```text
        50
      /    \
    30      70
   /  \    /  \
  20  40  60  80
```

Delete 20 (leaf), delete 30 (one child, 40), delete 50 (two children):

| Step | What happens | Inorder after |
|---|---|---|
| delete 20 | leaf: parent 30 points to None on the left | 30, 40, 50, 60, 70, 80 |
| delete 30 | one child (40): parent 50 points to 40 | 40, 50, 60, 70, 80 |
| delete 50 | two children. Smallest of the right side is 60. Copy 60 into the root. Remove the old 60 node (a leaf). | 40, 60, 70, 80 |

The root key is now 60, as the test asserts.

## 9. Tests and edge cases

Fixed example, all three delete cases, delete of a missing key, duplicate insert, an empty tree, 3,000 random operations against a Python `set` (both styles, with the size checked after each step), and a 5,000-node chain where the recursive inorder fails and the iterative one works.

### Test run

```text
$ python3 b06.py
recursive inorder on a 5000-node chain raised RecursionError: True
all asserts passed
(exit code 0)
```

## 10. Complexity

| Operation | Average (balanced shape) | Worst (a chain) | Space |
|---|---|---|---|
| insert, search, delete | O(log n) | O(n) | O(1) iterative, O(h) recursive |
| inorder | O(n) | O(n) | O(h) |

## 11. How to present it in a 45-minute round

| Minutes | What I do |
|---|---|
| 0-4 | Restate. Ask duplicates, balancing, recursion or loops. |
| 4-8 | Draw the tree. Say the three delete cases. |
| 8-18 | Write `Node`, `insert`, `search`, inorder (recursive). |
| 18-30 | Write `delete`. Say the successor rule. |
| 30-36 | Write the iterative inorder with a stack. |
| 36-43 | Test. Explain the chain and `RecursionError`. |
| 43-45 | Say "for guaranteed O(log n) I would use AVL or red-black." |

## 12. Follow-ups, with spoken answers

**Q: How do you check that a tree is a valid BST?**
"The inorder walk must be strictly increasing. Or pass down `(low, high)` bounds. Checking only a node against its children is wrong, because a grandchild can break the rule."

**Q: Inorder in O(1) extra space?**
"Morris traversal. It uses the empty right pointer of the predecessor as a temporary link. I know the idea. It changes the tree for a short time, so it is not safe with other threads." 

**Q: Find the k-th smallest?**
"Do the iterative inorder and stop after k pops. O(h + k). For many queries, keep a subtree size in each node, and it becomes O(h)."

**Q: What about a balanced tree?**
"AVL or red-black rotate after insert and delete to keep height at O(log n). I would not write one in 45 minutes unless asked. I can explain a single left rotation."

**Q: Thread-safe?**
"A lock for the whole tree is simple. Readers can share a reader-writer lock. The GIL does not protect a multi-step insert or delete. See [A04-reader-writer-lock](../../system-coding/example-questions/A04-reader-writer-lock.md)."

## 13. Common mistakes

- Delete with two children: copying the successor and forgetting to remove the old successor node.
- Forgetting that the successor's parent may be the deleted node itself (when the right child has no left child). The iterative code handles this: `sp` starts as `cur`.
- Not updating the root when the deleted node is the root.
- Using `>=` and `<=` in a way that sends duplicates both ways.
- Checking a BST only against the direct children.
- Updating `size` twice on a two-child delete in the recursive code.

## 14. Say it like this

"A BST keeps smaller keys on the left and larger keys on the right. I assume no duplicates, and I ask if that is right.

Insert and search walk down from the root. They go left or right by comparing keys. That is O(h), where h is the height.

Delete has three cases. A leaf: remove it. One child: the parent points to that child. Two children: I take the smallest key from the right side, put it in this node, and then delete that smallest node. That node has no left child, so it is an easy case.

Inorder is left, node, right, and it gives sorted keys. I write it recursively first. Then I write it with a stack, because a chain of sorted inserts is very deep, and Python recursion would fail.

I test with random operations against a Python set. I will also test a delete of the root."
