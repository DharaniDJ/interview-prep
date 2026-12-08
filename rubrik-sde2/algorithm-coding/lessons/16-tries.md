# 16. Tries

The Rubrik doc names "Trie" in the Algo Coding list (Graphs & Trees: DFS, BFS, Dijkstra's, A*, Trie).

Previous: [15](15-lca-and-binary-lifting.md). Next: [17](17-graphs-bfs-dfs.md). [Index](00-index.md).

## 1. The idea in plain words

A trie (prefix tree) stores words letter by letter. Each node is one letter. A path from the root spells a prefix. Words with the same start share the same path.

Cost: insert, search and prefix search are O(L) where L is the word length. The cost does not depend on how many words are stored. A hash set also gives O(L) per lookup (hashing reads all letters), but it cannot answer "any word starting with `ap`?" quickly. A trie can.

Each node usually holds:
- `kids`: letter to child node.
- `end`: how many words end here (or a True flag).
- `pass_count`: how many words go through here (for "count words with this prefix").

## 2. Real-life analogy

A phone's autocomplete. You type "ap". The phone walks to the "a" then "p" node and lists what hangs below. Or a paper dictionary with thumb tabs: first letter tab, then second letter, and so on.

## 3. Diagram

Words: app, apple, apt, bat.

```text
(root)
 |-- a -- p -- p* -- l -- e*
 |         \
 |          t*
 |-- b -- a -- t*
* = a word ends here
```

```mermaid
flowchart TD
    R((root)) --> a
    R --> b
    a --> p1["p"]
    p1 --> p2["p *"]
    p1 --> t["t *"]
    p2 --> l
    l --> e["e *"]
    b --> a2["a"]
    a2 --> t2["t *"]
```

## 4. Signals in a problem

- "Starts with", "prefix", "autocomplete", "dictionary of words".
- "Longest common prefix of many words".
- "Word search" on a grid with a word list (trie prunes the DFS, lesson [13](13-recursion-and-backtracking.md)).
- "Replace words with their shortest root".
- "Maximum XOR of two numbers": a trie of bits (lesson [11](11-bit-manipulation.md)).
- Paths such as `/a/b/c` or IP routes: a trie over path parts. The in-memory file system question [D02-in-memory-file-system](../../system-coding/example-questions/D02-in-memory-file-system.md) uses the same shape: a node with a dict of children, and one lookup per path part (I opened it). It is a tree of directories, not a letter trie.

## 5. Template code

Contents: `Trie` with `insert`, `search`, `starts_with`, `count_word`, `count_prefix`, `words_with_prefix`, `delete` (prunes empty nodes), a brute-force prefix counter, a node counter, and a memory check of `__slots__`. `count_prefix("")` returns the number of stored words (the class keeps a `size` counter), and a random test with inserts and deletes compares it with a brute force.

```python
import sys


class TrieNode:
    # __slots__ removes the per-object dict: less memory per node
    __slots__ = ("kids", "end", "pass_count")

    def __init__(self):
        self.kids = {}
        # how many times a word ends here
        self.end = 0
        # how many words pass through here
        self.pass_count = 0


class Trie:
    def __init__(self):
        self.root = TrieNode()
        # total words stored, so the empty prefix has an answer
        self.size = 0

    # insert: walk, create missing nodes. O(L) for word length L.
    def insert(self, word):
        n = self.root
        for ch in word:
            n = n.kids.setdefault(ch, TrieNode())
            n.pass_count += 1
        n.end += 1
        self.size += 1

    def _walk(self, s):
        n = self.root
        for ch in s:
            n = n.kids.get(ch)
            if n is None:
                return None
        return n

    # search: whole word present?
    def search(self, word):
        n = self._walk(word)
        return n is not None and n.end > 0

    # prefix check
    def starts_with(self, prefix):
        return self._walk(prefix) is not None

    # how many words equal `word`
    def count_word(self, word):
        n = self._walk(word)
        return n.end if n else 0

    # how many words start with prefix: O(L) thanks to pass_count
    def count_prefix(self, prefix):
        # the empty prefix matches every word
        if prefix == "":
            return self.size
        n = self._walk(prefix)
        return n.pass_count if n else 0

    # all words with a prefix (DFS with an explicit stack)
    def words_with_prefix(self, prefix):
        n = self._walk(prefix)
        out = []
        if n is None:
            return out
        st = [(n, prefix)]
        while st:
            node, s = st.pop()
            if node.end:
                out.extend([s] * node.end)
            for ch, kid in node.kids.items():
                st.append((kid, s + ch))
        return sorted(out)

    # delete one copy. Counts first, so a missing word changes nothing.
    # Then walk again and prune nodes whose pass_count falls to 0.
    def delete(self, word):
        if self.count_word(word) == 0:
            return False
        n = self.root
        for ch in word:
            kid = n.kids[ch]
            kid.pass_count -= 1
            if kid.pass_count == 0:
                del n.kids[ch]
                self.size -= 1
                # the whole subtree below is gone
                return True
            n = kid
        n.end -= 1
        self.size -= 1
        return True


# Brute force for comparison: scan every word. O(total letters) per query.
def count_prefix_brute(words, prefix):
    return sum(1 for w in words if w.startswith(prefix))


def count_nodes(trie):
    total, st = 0, [trie.root]
    while st:
        n = st.pop()
        total += 1
        st.extend(n.kids.values())
    return total


if __name__ == "__main__":
    t = Trie()
    words = ["apple", "app", "apply", "apt", "bat", "bath", "app"]
    for w in words:
        t.insert(w)
    assert t.search("app") and t.search("apple") and not t.search("ap")
    assert t.starts_with("ap") and not t.starts_with("c")
    assert t.count_word("app") == 2
    assert t.count_prefix("app") == count_prefix_brute(words, "app") == 4
    assert t.count_prefix("ba") == 2
    # empty prefix = every word (7 inserts, duplicates counted)
    assert t.count_prefix("") == 7 == count_prefix_brute(words, "") and t.starts_with("")
    assert t.words_with_prefix("ap") == sorted(w for w in words if w.startswith("ap"))
    assert t.delete("app") and t.count_word("app") == 1
    assert t.delete("app") and not t.search("app")
    assert t.search("apple") and t.starts_with("app")
    assert not t.delete("zzz")
    assert t.delete("bat") and t.search("bath")
    assert t.delete("bath") and not t.starts_with("b")
    assert "b" not in t.root.kids
    # node count: 'apple','apply','apt' share a prefix; 1 root + a,p,p,l,e,y,t = 8
    t2 = Trie()
    for w in ["apple", "apply", "apt"]:
        t2.insert(w)
    assert count_nodes(t2) == 8
    # memory: slots vs normal object
    class Plain:
        def __init__(self):
            self.kids, self.end, self.pass_count = {}, 0, 0
    a, b = TrieNode(), Plain()
    slots_size = sys.getsizeof(a)
    plain_size = sys.getsizeof(b) + sys.getsizeof(b.__dict__)
    assert slots_size < plain_size
    print("node bytes with __slots__:", slots_size, "| plain object + __dict__:", plain_size)
    # random check with deletes, including the empty prefix
    import random
    random.seed(9)
    for _ in range(200):
        tr, live = Trie(), []
        for _ in range(random.randint(0, 25)):
            w = "".join(random.choice("ab") for _ in range(random.randint(1, 4)))
            if live and random.random() < 0.3:
                x = random.choice(live)
                live.remove(x)
                assert tr.delete(x)
            else:
                tr.insert(w)
                live.append(w)
            for p in ["", "a", "b", "ab", "ba", "aab"]:
                assert tr.count_prefix(p) == count_prefix_brute(live, p)
            assert tr.search("ab") == ("ab" in live)
    print("count_prefix('ap'):", Trie.count_prefix(t2, "ap"), "| nodes for apple/apply/apt:", count_nodes(t2), "| size after deletes:", t.size)
    print("all trie checks passed")
```

Test run:

```text
node bytes with __slots__: 56 | plain object + __dict__: 344
count_prefix('ap'): 3 | nodes for apple/apply/apt: 8 | size after deletes: 3
all trie checks passed
```

## 6. Thought process

1. **Brute force.** Keep a list of words and scan with `startswith`. O(N * L) per query for N words.
2. **Hash set.** Exact lookup is fast. Prefix questions still scan.
3. **Trie.** O(L) per query for any of the three questions: exact, prefix, count with prefix (thanks to `pass_count`).

Complexity (L = word length, N = words, A = alphabet size):

| Operation | Time | Notes |
|---|---|---|
| insert, search, starts_with | O(L) | |
| count_prefix | O(L) | with `pass_count` |
| words_with_prefix | O(L + size of the answer) | |
| delete | O(L) | |
| Space | O(total letters) worst case | shared prefixes save space |

**Memory trade-offs.**

| Choice | Pro | Con |
|---|---|---|
| `dict` per node | only stores letters that exist; any alphabet (Unicode) | each dict is heavy in Python |
| `list` of 26 per node | fast index by `ord(c) - 97` | 26 slots even when 1 child is used |
| `__slots__` on nodes | the test run prints 56 bytes vs 344 for a plain object plus its `__dict__` (this does not count the `kids` dict itself) | none for this use |
| Compressed trie (radix tree) | merges single-child chains, fewer nodes | harder to code (insert splits edges) |
| Sorted list + `bisect` | tiny memory; prefix = a range found by 2 binary searches | inserts are O(n) |

If words share few prefixes, a trie can use more memory than a set of strings. Say that.

## 7. Worked examples with dry runs

**Insert "app" then "apple".**
- "app": root -> a (pass 1) -> p (pass 1) -> p (pass 1, end 1).
- "apple": a (pass 2) -> p (pass 2) -> p (pass 2) -> l (pass 1) -> e (pass 1, end 1).

**count_prefix("app").** Walk a, p, p. The last node has `pass_count`. In the test, words are `apple, app, apply, apt, bat, bath, app`. Words starting with "app": apple, app, apply, app = 4. The test run checks this against the brute force.

**starts_with("ap") vs search("ap").** "ap" is a prefix (the path exists) but no word ends there (`end == 0`). So `starts_with` is True and `search` is False.

**Delete "app" twice, with the words above.**
- First delete: `count_word("app")` is 2. Decrement `pass_count` along a, p, p and `end` at the last p. One copy left.
- Second delete: same, `end` becomes 0. The path stays because "apple" and "apply" still pass through.
- Delete "bat" (the test does this first): `pass_count` on b, a, t falls from 2 to 1, so nothing is cut. Only `end` at `t` becomes 0. "bath" still works.
- Then delete "bath": `pass_count` on `b` falls to 0, so we cut `b` from the root and the whole branch goes. The test checks `"b" not in root.kids`.

## 8. Common mistakes

- Mixing up "prefix exists" and "word exists" (no `end` flag).
- Delete that only clears the flag and never frees nodes (a memory leak in a long-running service), or that frees a node still used by another word.
- Using a 26-slot list with uppercase or Unicode input: index out of range.
- The empty prefix: the root has no `pass_count`, so without the `size` counter `count_prefix("")` gave 0. Now it returns the number of words.
- Recursion for insert on very long words (1000 limit). The loops here are iterative.
- Forgetting duplicates: insert "app" twice, delete once.
- Printing `words_with_prefix` in random order. Sort if the problem needs order.
- Calling a trie O(1): it is O(L).

## 9. How it shows up in the interview

- Named by the Rubrik doc under Graphs & Trees (Trie).
- Full question write-up with autocomplete: [G03-trie-prefix-search](../example-questions/G03-trie-prefix-search.md).
- B11 and D06 do not use a trie. I opened both: B11 is edit distance (DP), D06 is DFS with a stack of names. They are not listed here.
- D02 in-memory file system, a tree of path parts: [D02-in-memory-file-system](../../system-coding/example-questions/D02-in-memory-file-system.md).
- T08 smallest string with swaps uses union-find, not a trie. See [18](18-topological-sort-and-union-find.md).
- If asked to make it thread-safe: one lock around the whole trie is the first answer. State what the lock guards. See the concurrency lessons: [04-lock-based-data-structures](../../system-coding/lessons/2-concurrency/04-lock-based-data-structures.md).

## 10. Practice problems

1. Implement a trie with insert, search, starts_with.
2. Autocomplete: top 3 words for each prefix (store a small list per node).
3. Longest common prefix of a list of words.
4. Add and search words with `.` as a wildcard (DFS on a trie).
5. Replace words with the shortest root.
6. Word search with a word list on a grid (trie plus backtracking).
7. Count words with a given prefix, and delete a word.
8. Maximum XOR of two numbers using a binary trie.

## 11. Say it like this

> A trie stores words one letter per node, so words with the same start share a path. Insert, search and prefix search all cost O(L), the length of the word, no matter how many words are stored.
>
> The brute force scans every word with `startswith`, which is O(N times L) per query. A hash set cannot answer prefix questions fast.
>
> I keep a count of words passing through each node, so "how many words start with this prefix" is O(L). For delete I lower the counts and cut a node when its count is zero.
>
> The cost is memory. In Python each node holds a dict, so I use `__slots__`. For a smaller footprint I would use a compressed trie or a sorted list with binary search.

## 12. Follow-ups

**Q1. Autocomplete: the top 3 words for a prefix.**

> Each node keeps a small list of the top 3 words that pass through it, with their counts. On insert I update the lists along the path. A query walks to the prefix node in O(L) and returns its list in O(1). The cost is more memory per node. The other way is to walk the whole subtree and sort, which is slow for short prefixes. The write-up is in [G03-trie-prefix-search](../example-questions/G03-trie-prefix-search.md).

**Q2. A trie uses too much memory. What now?**

> First `__slots__` to shrink each node. Then a compressed (radix) trie that merges chains of single children into one edge, so a long unique word is one node. Or a sorted list with `bisect`: a prefix is a range found by two binary searches, and memory is tiny, but insert is O(n).

**Q3. Trie or hash set?**

> For exact lookups a hash set is simpler and fast. I pick a trie when I need prefix questions: starts with, count with prefix, autocomplete, or the longest common prefix. A trie also gives sorted order of words by a DFS in letter order.

**Q4. Make it thread-safe.**

> Start with one lock for the whole trie, held for each insert, search and delete. The lock guards the node dicts and the counters (`pass_count`, `end`, `size`). Ask the interviewer which classes are allowed. Finer locks per node are harder because delete removes nodes. Lesson [04-lock-based-data-structures](../../system-coding/lessons/2-concurrency/04-lock-based-data-structures.md) has the idea.
