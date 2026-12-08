# G03. Trie: Prefix Search and Autocomplete

> Source: Rubrik interview doc, Algo topic "Trie" (the review found no question file for it). LeetCode shapes: LC 208 "Implement Trie (Prefix Tree)" (number and title checked in the doocs/leetcode GitHub folder listing; I did not open the LeetCode page). The autocomplete top-k part is my own extension. Difficulty: not rated in the pack [GUESS: medium].
> Theory: [lesson 16](../lessons/16-tries.md), [lesson 05](../lessons/05-hash-tables-and-hash-functions.md), [lesson 10](../lessons/10-binary-search.md). Related: [B10](B10-lru-cache.md). Back to [index](00-index.md).

## 1. The prompt (my words)

Build a word store with four calls:

- `insert(word)`: add a word.
- `search(word)`: is this exact word stored?
- `starts_with(prefix)`: does any stored word begin with this prefix?
- `autocomplete(prefix, k)`: return up to `k` stored words that begin with the prefix, in alphabetical order.

## 2. What the interviewer tests

- Can you build the node and the walk without bugs?
- Do you know the difference between "a path exists" and "a word ends here" (the `end` flag)?
- Can you talk about memory: dict children vs a 26-slot array?
- Do you know a sorted list with `bisect` is a simple alternative?

## 3. Clarifying questions

| Question | Default answer I assume |
|---|---|
| Letters? | Lowercase a-z. The dict version works for any character. |
| Empty word or empty prefix? | Empty prefix matches all words. Empty word is allowed if inserted. |
| Duplicates? | Ignored. |
| Delete? | Not needed. I can add it as a follow-up. |
| Order of autocomplete? | Alphabetical, first k. |
| Number of words? | Up to about 10^5 [GUESS]. |

## 4. Assumptions

- Single thread, all words in memory.
- Words are strings with no limit that matters.
- "Top k" means the first k in alphabetical order. For top k by popularity I explain a change in the follow-ups.

## 5. Brute force

Keep a list of words. Each query scans every word. A second version keeps the list sorted and uses `bisect` (the sorted-list alternative the interviewer may ask about).

```python
import bisect


class WordListBrute:
    """Keeps words in a plain list. Every query scans all words."""

    def __init__(self):
        self.words = []

    def insert(self, w):
        if w not in self.words:
            self.words.append(w)

    def search(self, w):
        return w in self.words

    def starts_with(self, p):
        return any(w.startswith(p) for w in self.words)

    def autocomplete(self, p, k):
        # Sort all matches: best are the smallest in alphabetical order.
        return sorted(w for w in self.words if w.startswith(p))[:k]


class SortedListIndex:
    """The alternative: a sorted list plus bisect. Prefix = one range."""

    def __init__(self):
        self.words = []

    def insert(self, w):
        i = bisect.bisect_left(self.words, w)
        if i == len(self.words) or self.words[i] != w:
            self.words.insert(i, w)

    def search(self, w):
        i = bisect.bisect_left(self.words, w)
        return i < len(self.words) and self.words[i] == w

    def starts_with(self, p):
        i = bisect.bisect_left(self.words, p)
        return i < len(self.words) and self.words[i].startswith(p)

    def autocomplete(self, p, k):
        # All words with prefix p sit together, right after position i.
        i = bisect.bisect_left(self.words, p)
        out = []
        while i < len(self.words) and self.words[i].startswith(p) and len(out) < k:
            out.append(self.words[i])
            i += 1
        return out


if __name__ == "__main__":
    for cls in (WordListBrute, SortedListIndex):
        t = cls()
        for w in ["apple", "app", "apt", "bat", "app"]:
            t.insert(w)
        assert t.search("app") and not t.search("ap")
        assert t.starts_with("ap") and not t.starts_with("c")
        assert t.autocomplete("ap", 2) == ["app", "apple"]
        assert t.autocomplete("z", 3) == []
        print(cls.__name__, t.autocomplete("ap", 3))
```

Test run:

```text
WordListBrute ['app', 'apple', 'apt']
SortedListIndex ['app', 'apple', 'apt']
```

Complexity (n words, average length L, prefix length p):

| | insert | search | starts_with | autocomplete |
|---|---|---|---|---|
| Plain list | O(n * L) (the `in` check) | O(n * L) | O(n * p) | O(n * p + n log n) |
| Sorted list + bisect | O(log n * L) to find the spot, plus O(n) to shift items | O(L log n) | O(p log n) | O(p log n + k * p) |

## 6. Thought process

| Step | Thought |
|---|---|
| 1 | Words that share a start repeat the same letters. "app", "apple" and "apt" all start with "ap". |
| 2 | Store each shared start once, as a path from a root. Each node is one letter. |
| 3 | A flag `end` on a node says "a word stops here". "app" is a word, "ap" is not. |
| 4 | `search` and `starts_with` walk the letters. Cost depends on the word length, not on how many words are stored. |
| 5 | For autocomplete: walk to the prefix node, then DFS below it, smallest letter first. Stop when I have k words. |

Picture: a phone book with tabs. First tab A, then tab P, then tab P again. Everything under that tab is a word starting with "app". You never look at the other tabs.

**Dict vs array children.**

| | dict children | array of 26 |
|---|---|---|
| Space per node | Only the letters used | 26 slots always |
| Lookup | Hash lookup | Index `ord(ch) - 97` |
| Letters | Any character | Only a-z |
| Order for autocomplete | Must sort the keys | Already in order |

On this Mac with Python 3.12, the empty dict child container is 64 bytes and a list of 26 is 264 bytes (see the real output below). That is the container only, not the whole node. A trie where most nodes have 1 or 2 children wastes most of the array slots.

**Trie vs sorted list + bisect.** The sorted list is simpler and uses less memory per word, because there are no node objects. Its weak point is `insert`: shifting items costs O(n). A trie inserts in O(L). If the words never change, the sorted list is a good answer. I say that.

## 7. Optimal code

```python
import random
import sys


class TrieNode:
    __slots__ = ("kids", "end")

    def __init__(self):
        # Only the letters that exist are stored (dict children).
        self.kids = {}
        self.end = False


class Trie:
    def __init__(self):
        self.root = TrieNode()

    def insert(self, word):
        node = self.root
        for ch in word:
            # Create the child on the first visit.
            if ch not in node.kids:
                node.kids[ch] = TrieNode()
            node = node.kids[ch]
        node.end = True

    def _walk(self, s):
        # Follow s from the root. Return the node, or None if the path breaks.
        node = self.root
        for ch in s:
            node = node.kids.get(ch)
            if node is None:
                return None
        return node

    def search(self, word):
        node = self._walk(word)
        return node is not None and node.end

    def starts_with(self, prefix):
        node = self._walk(prefix)
        # The node must lead to at least one word (matters for an empty trie).
        return node is not None and (node.end or bool(node.kids))

    def autocomplete(self, prefix, k):
        # Return up to k words with this prefix, in alphabetical order.
        start = self._walk(prefix)
        out = []
        if start is None or k <= 0:
            return out
        # Iterative DFS. Push kids in reverse so the smallest letter pops first.
        stack = [(start, prefix)]
        while stack and len(out) < k:
            node, text = stack.pop()
            if node.end:
                out.append(text)
            for ch in sorted(node.kids, reverse=True):
                stack.append((node.kids[ch], text + ch))
        return out


class ArrayNode:
    __slots__ = ("kids", "end")

    def __init__(self):
        # 26 slots per node, used or not (fixed array children).
        self.kids = [None] * 26
        self.end = False


def count_nodes_dict(trie):
    total, stack = 0, [trie.root]
    while stack:
        n = stack.pop()
        total += 1
        stack.extend(n.kids.values())
    return total


def bytes_per_node():
    d = TrieNode()
    a = ArrayNode()
    return sys.getsizeof(d.kids), sys.getsizeof(a.kids)


if __name__ == "__main__":
    t = Trie()
    for w in ["apple", "app", "apt", "bat", "app", "ape"]:
        t.insert(w)
    assert t.search("app") and not t.search("ap") and not t.search("apples")
    assert t.starts_with("ap") and not t.starts_with("c")
    assert t.starts_with("")
    assert t.autocomplete("ap", 3) == ["ape", "app", "apple"]
    assert t.autocomplete("ap", 10) == ["ape", "app", "apple", "apt"]
    assert t.autocomplete("z", 3) == []
    print("autocomplete ap k=3:", t.autocomplete("ap", 3))
    # Edge: the empty string is a valid word if inserted.
    t2 = Trie()
    t2.insert("")
    assert t2.search("") and t2.autocomplete("", 5) == [""]
    print("nodes in trie (dict):", count_nodes_dict(t))
    d_size, a_size = bytes_per_node()
    print("child container bytes: dict", d_size, "list of 26", a_size)
    # Random test against a plain set of words.
    rng = random.Random(5)
    for _ in range(300):
        words = {"".join(rng.choice("abc") for _ in range(rng.randint(0, 5)))
                 for _ in range(rng.randint(0, 12))}
        tr = Trie()
        for w in words:
            tr.insert(w)
        for _ in range(20):
            q = "".join(rng.choice("abc") for _ in range(rng.randint(0, 5)))
            assert tr.search(q) == (q in words)
            assert tr.starts_with(q) == any(w.startswith(q) for w in words)
            k = rng.randint(0, 4)
            assert tr.autocomplete(q, k) == sorted(w for w in words if w.startswith(q))[:k]
    print("300 random word sets match the brute-force set")
```

## 8. Dry run

Words: apple, app, apt, bat, app, ape. (The second "app" is a duplicate.)

```text
root
 |-- a
 |    |-- p
 |         |-- p (end: "app")
 |         |    |-- l
 |         |         |-- e (end: "apple")
 |         |-- t (end: "apt")
 |         |-- e (end: "ape")
 |-- b -- a -- t (end: "bat")
```

`autocomplete("ap", 3)`:

| Step | Stack top | Action | Output |
|---|---|---|---|
| 1 | node "ap" | not a word. Push kids e, p, t in reverse so "e" is on top | [] |
| 2 | "ape" | end, take it | ape |
| 3 | "app" | end, take it. Push child "l" | ape, app |
| 4 | "appl" then "apple" | "apple" is a word | ape, app, apple |
| 5 | k reached | stop. "apt" never visited | ape, app, apple |

## 9. Tests and real output

In the script: the words above, `search("ap")` is false because "ap" is not a word, `starts_with("")`, an unknown prefix, `k` larger than the matches, the empty word, a node count, the container sizes, and 300 random word sets (letters a-c, length 0 to 5, up to 12 words, 20 queries each, seed 5) checked against a plain Python set and `sorted`.

Test run:

```text
autocomplete ap k=3: ['ape', 'app', 'apple']
nodes in trie (dict): 11
child container bytes: dict 64 list of 26 264
300 random word sets match the brute-force set
```

A bug found while testing: `starts_with("")` on an empty trie returned true because the root exists. The fix is to require that the node has a child or an end flag.

## 10. Complexity

| | Time | Space |
|---|---|---|
| insert, search, starts_with | O(L) for a word of length L | O(total letters) in the worst case, less when words share starts |
| autocomplete(prefix, k) | O(p) to walk, plus the nodes visited by the DFS. With sorted kids it is about O(p + (nodes visited) * log 26) | O(depth) for the stack |

The DFS can visit nodes that lead to no answer only if the subtree has no words, and a trie without delete has none. So it visits at most about k words times their length. I did not prove a tight bound.

## 11. How to present it in 45 minutes

| Minutes | What I do and say |
|---|---|
| 0-5 | Read. Ask section 3 questions. Say what "starts_with" means. |
| 5-10 | Brute force: list and scan. Then the sorted list with bisect. Give the costs. |
| 10-15 | Draw the trie for 3 words. Explain the `end` flag. |
| 15-30 | Write the node, `insert`, `_walk`, `search`, `starts_with`. |
| 30-35 | Write `autocomplete` with an iterative DFS. |
| 35-42 | Test: duplicates, "ap" is not a word, unknown prefix, empty prefix. |
| 42-45 | Memory and follow-ups. |

## 12. Follow-ups with spoken answers

**Dict children or array of 26?**
"Dict stores only the letters that exist, so it is smaller for sparse tries and works for any character. The array is faster to index and already sorted, but wastes slots. In Python I choose dict. In C++ or Java with a-z only, and a dense trie, I would choose the array."

**Memory is too high. What do I do?**
"Four ideas. First, a compressed trie (radix tree), where a chain of single-child nodes becomes one edge with a string. Second, use `__slots__` on nodes, as I did. Third, if words do not change, a sorted list with bisect uses no node objects. Fourth, share the suffixes as well (a DAWG). I know the idea of the DAWG but have not coded it."

**Top k by popularity, not alphabet?**
"Keep a count at each word end. At each node, keep the best k words below it, updated on insert. Then autocomplete is O(p + k). The cost is more memory and slower insert. Or run the DFS and use a heap of size k."

**How do I delete a word?**
"Walk to the end, clear the `end` flag. Then walk back and remove nodes that have no children and no `end` flag. If I skip the cleanup, `starts_with` could say true for a prefix with no words. My fixed `starts_with` already guards that."

**Sorted list + bisect instead?**
"Good when the words are fixed. Prefix query is `bisect_left(prefix)`, then read forward while words start with the prefix. Query costs O(p log n + k * p). Insert costs O(n) because of the shift. Use a trie if inserts are frequent."

**Wildcard like "a.p"?**
"At a dot, try every child with DFS. Worst case is the whole subtree. I have not coded it here."

## 13. Common mistakes

- Returning true from `search` for a prefix that is not a word. Forget the `end` flag.
- Using a shared mutable default, like `kids = {}` as a class attribute. All nodes then share one dict.
- Using recursion for DFS on very long words. The script uses a stack.
- Pushing kids in sorted order instead of reverse, so the autocomplete order is wrong.
- `starts_with` true for an empty trie (found in my own test).
- Forgetting to count `k <= 0`.

## 14. Say it like this

"A list scan is O of n times L per query. I want to share the repeated starts. So I use a trie: each node is one letter, and a flag says a word ends here.

Insert walks the word and makes missing nodes. Search walks the word and checks the flag. Starts-with walks the prefix and checks the node leads to some word. All are O of L.

For autocomplete, I walk to the prefix node, then do an iterative DFS. I push the children in reverse, so the smallest letter pops first. I stop at k words.

I use dict children, so I store only the letters I need. An array of 26 is faster to index but wastes space.

If the words never change, a sorted list with bisect is simpler. I tested my trie against a set on 300 random word sets."
