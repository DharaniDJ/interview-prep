# D05. Total file size for every folder in a directory tree

> Source: SDE2 research pack, section 6, item D5: "Directory-tree total file sizes." Marked (secondary) in the pack. The input format and output shape are my choice [GUESS]. No LeetCode number printed.
> Related lessons: [trees](../lessons/14-trees-and-bst.md), [graphs, BFS and DFS](../lessons/17-graphs-bfs-dfs.md), [G04 BFS and DFS](G04-bfs-dfs-grid-and-graph.md). Related question: [D02 in-memory file system](../../system-coding/example-questions/D02-in-memory-file-system.md). Back to [index](00-index.md).

## 1. The prompt (my words)

You have a directory tree. A folder holds files and other folders. Each file has a size in bytes. Return the **total size of every folder**, counting everything inside it, at any depth.

Example: `/` has `z.txt` (1 byte) and folder `a`. `a` has `x.txt` (10) and folder `b`. `b` has `y.txt` (5). Answer: `/` = 16, `/a` = 15, `/a/b` = 5.

## 2. What the interviewer tests

- Do you notice that a folder total = its files + the totals of its child folders, so each folder needs to be computed once?
- Do you pick post-order (children before parent)?
- Do you think about very deep trees and Python's recursion limit?
- Do you ask about the input shape, symlinks and hard links?

## 3. Clarifying questions

| Question | Default answer I assume |
|---|---|
| How is the tree given? | As nested dicts. A folder is `{name: child}`. A file is an int (size in bytes). I would ask if the interviewer has a Node class instead. |
| What is the output? | A dict from folder path to total size, including the root path `/`. |
| Can names repeat? | Not in the same folder. Names can repeat across folders, so I key by full path. |
| Are symlinks or hard links possible? | No. I mention them as a follow-up. |
| How deep can the tree be? | Unknown [GUESS]. I write the loop version so depth does not matter. |
| What counts as a file size? | A non-negative int. A `bool` or `float` is not a size. The code treats every non-dict as a file, so I would check the type if bad input is possible. |
| Empty folders? | They have total 0 and still appear in the result. |

## 4. Assumptions

- No cycles (it is a tree).
- File sizes are non-negative integers.
- Paths use `/`.

## 5. Brute force

For each folder, walk everything below it and add up the file sizes. Then repeat for each child folder.

```python
def folder_sizes_brute(tree, path="/"):
    # tree: a folder is a dict {name: child}. A file is an int (its size in bytes).
    # Total size of one folder = walk everything below it.
    def total(node):
        if isinstance(node, int):
            return node
        return sum(total(c) for c in node.values())

    result = {}

    # For every folder, call total() again. Deep trees repeat the same work many times.
    def visit(node, p):
        result[p] = total(node)
        for name, child in node.items():
            if isinstance(child, dict):
                visit(child, p.rstrip("/") + "/" + name)

    visit(tree, path)
    return result


if __name__ == "__main__":
    tree = {"a": {"x.txt": 10, "b": {"y.txt": 5}}, "z.txt": 1}
    assert folder_sizes_brute(tree) == {"/": 16, "/a": 15, "/a/b": 5}
    print("brute force: all asserts passed")
```

Test run of the brute force:

```text
brute force: all asserts passed
```

Time: O(n * depth). A file at depth d is counted once for each folder above it, d times. On a chain it is O(n^2). Space: O(depth) stack.

## 6. Thought process to the better approach

1. The brute force counts the same file many times. The total of folder `/a` already includes `/a/b`. Reuse it.
2. So visit a folder's children first. Then the folder total is its own files plus its children's saved totals. That is post-order.
3. Recursion is short, but a chain thousands deep breaks Python's limit (about 1000 frames by default). So I use my own stack.
4. Stack entries are `(node, path, state)`. State 0: first time, push self back with state 1, then push the child folders. State 1: all children are done, add up.
5. Each file and folder is touched a constant number of times. O(n).
Real-life picture: the disk usage tool `du`. It adds the small boxes into bigger boxes, from the inside out.

## 7. Optimal solution (Python 3.12)

Iterative post-order with a stack. The test block builds a chain 5000 folders deep.

```python
import time


def folder_sizes(tree, root_path="/"):
    # tree: a folder is a dict {name: child}. A file is an int (its size in bytes).
    sizes = {}
    # Stack entries: (node, path, state). state 0 = first visit, 1 = all children done.
    # Iterative on purpose: a very deep tree would break Python's recursion limit.
    stack = [(tree, root_path, 0)]
    while stack:
        node, path, state = stack.pop()
        if state == 0:
            # Come back to this folder after its children are finished.
            stack.append((node, path, 1))
            for name, child in node.items():
                if isinstance(child, dict):
                    stack.append((child, path.rstrip("/") + "/" + name, 0))
        else:
            total = 0
            for name, child in node.items():
                if isinstance(child, dict):
                    # The child folder is already finished, so just read its total.
                    total += sizes[path.rstrip("/") + "/" + name]
                else:
                    total += child
            sizes[path] = total
    return sizes


if __name__ == "__main__":
    tree = {"a": {"x.txt": 10, "b": {"y.txt": 5}}, "z.txt": 1}
    assert folder_sizes(tree) == {"/": 16, "/a": 15, "/a/b": 5}
    # Edge: empty root.
    assert folder_sizes({}) == {"/": 0}
    # Edge: empty folder inside, and a zero-byte file.
    assert folder_sizes({"e": {}, "f": 0}) == {"/": 0, "/e": 0}
    # Edge: only files.
    assert folder_sizes({"a": 1, "b": 2}) == {"/": 3}
    # Edge: same file name in two folders is fine because paths differ.
    assert folder_sizes({"p": {"f": 1}, "q": {"f": 2}}) == {"/": 3, "/p": 1, "/q": 2}
    # Edge: a tree 5,000 folders deep. A recursive version would hit the recursion limit near 1,000 levels.
    deep = {}
    cur = deep
    for i in range(5_000):
        nxt = {"f": 1}
        cur["d"] = nxt
        cur = nxt
    t0 = time.monotonic()
    out = folder_sizes(deep)
    assert out["/"] == 5_000
    print(f"deep tree ok: {len(out)} folders in {time.monotonic() - t0:.2f}s")
    print(folder_sizes(tree))
    print("all asserts passed")
```

## 8. Dry run on a small input

Tree `{a: {x.txt: 10, b: {y.txt: 5}}, z.txt: 1}`.

```text
push (/ , state 0)
pop /  (0) -> push (/,1), push (/a,0)
pop /a (0) -> push (/a,1), push (/a/b,0)
pop /a/b (0) -> push (/a/b,1)
pop /a/b (1): files 5            -> sizes[/a/b] = 5
pop /a   (1): file 10 + sizes[/a/b]=5 -> sizes[/a] = 15
pop /    (1): file 1 + sizes[/a]=15   -> sizes[/] = 16
```

## 9. Tests with edge cases

- Empty root: `{'/': 0}`.
- Empty folder and zero-byte file.
- Only files in the root.
- Same file name in two folders.
- A chain 5000 folders deep works.
- The output order is post-order (children first). If a caller wants a sorted order, sort the keys.

Test run (real output of the code above):

```text
deep tree ok: 5001 folders in 0.03s
{'/a/b': 5, '/a': 15, '/': 16}
all asserts passed
```

## 10. Complexity

|  | Brute force | Optimal |
|---|---|---|
| Time | O(n * depth) | O(n) |
| Space | O(depth) | O(n) for the result, plus the stack |

One honest note: building the path strings costs O(length of path) per folder. On a very deep chain, that makes the string work O(depth^2) in total. If that matters, key by the node object or an id, and build the path only when printing.

## 11. The 45-minute round, minute by minute

| Minutes | What I do |
|---|---|
| 0-5 | Ask about the input shape, links and depth. |
| 5-10 | Brute force and its repeat counting. |
| 10-17 | Explain post-order and the recursion limit. |
| 17-28 | Code the iterative version. |
| 28-36 | Dry run and edge cases. Run the deep test. |
| 36-45 | Follow-ups. |

## 12. Follow-ups with spoken answers

**What if there are symlinks?**

A link can point back up the tree, so a plain walk can loop forever. I would keep a visited set of real folder ids, and not follow links by default. I would ask what `du` rules we want.

**What if hard links make one file appear twice?**

I would count a file once. I would store a set of file ids (like the inode number) and skip repeats. The file size is added to the first folder that sees it, so I would ask which folder should own it.

**The tree is huge and does not fit in memory.**

Walk one folder at a time from disk with `os.scandir`, keep only the stack of folder totals, and write results as folders finish. Memory is then O(depth), not O(n).

**What do you return for a path that is a file, not a folder?**

The file size. The walk already reads it, but I do not store files in the result now. I would add them to the dict, or look them up with one more function.

**How would you update a total after one file changes?**

Add the size difference to that folder and to each ancestor. That costs O(depth). I would store parent pointers for it.

## 13. Common mistakes

- Re-walking subtrees for every folder.
- Recursion on a deep tree and hitting `RecursionError`.
- Keying by file or folder name only (two folders can share a name).
- Forgetting empty folders in the result.
- Forgetting to add child totals (only adding direct files).

## 14. Say it like this

> I ask how the tree is given. I will use nested dicts: a folder is a dict, a file is its size.
> The brute force walks everything under each folder. A file deep in the tree gets counted once per folder above it. On a long chain that is n squared.
> The fix is to compute a folder after its children. Folder total equals its own files plus the saved totals of its child folders. That is post-order, and every item is touched once.
> I write it with my own stack, because a deep tree would break Python's recursion limit.
> Time is O(n). The result needs O(n) space. Symlinks and hard links need a visited set, and I would ask about them.
