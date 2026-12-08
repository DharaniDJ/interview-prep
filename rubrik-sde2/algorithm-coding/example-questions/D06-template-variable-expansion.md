# D06. Template variable expansion: nesting, cycles, undefined variables

> Source: SDE2 research pack, section 6, item D6: "Template variable expansion with nesting, cycles and undefined variables." Marked (secondary). The `${name}` syntax and the error choices are mine [GUESS]. No LeetCode number printed.
> Related lessons: [DFS](../lessons/17-graphs-bfs-dfs.md), [G04 BFS and DFS](G04-bfs-dfs-grid-and-graph.md), [hash tables](../lessons/05-hash-tables-and-hash-functions.md), [recursion](../lessons/13-recursion-and-backtracking.md). Related: [D07](D07-app-install-order-cycles.md) uses the same cycle idea. Back to [index](00-index.md).

## 1. The prompt (my words)

You have a dict of variables. A value can use other variables with `${name}`. Write `expand(text)` that replaces every `${name}` with its value, and expands variables inside values too.

Example: `a = "x${b}"`, `b = "y${c}"`, `c = "z"`. Then `expand("${a}!")` gives `xyz!`.

Two bad cases: a **cycle** (`p = ${q}`, `q = ${p}`) and an **undefined** variable (`${user}` has no value).

## 2. What the interviewer tests

- Do you see that variables form a graph and a cycle is a back edge in a DFS?
- Do you tell a cycle apart from a diamond (the same variable used on two paths, which is fine)?
- Do you ask what to do for undefined names, and offer a policy?
- Do you cache finished values and avoid caching failed ones?

## 3. Clarifying questions

| Question | Default answer I assume |
|---|---|
| What syntax marks a variable? | `${name}` where name starts with a letter or `_` and then letters, digits or `_`. |
| Undefined variable: error, keep text, or empty? | Configurable: `error` (default), `keep`, `empty`. |
| What should a cycle do? | Raise `CycleError` with the path, like `p -> q -> r -> p`. |
| Escaping, like `$${x}`? | Not supported. I say so, and add it as a follow-up. |
| Is a value expanded once or on every use? | Once, then cached. |
| Limit on output size? | None now. I mention the blow-up risk in follow-ups. |

## 4. Assumptions

- Variable names are case sensitive.
- A malformed `${` with no closing brace stays as plain text.
- The variable dict does not change during `expand`.

## 5. Brute force

Repeat: replace all `${name}` in the text, again and again, until nothing changes. If it takes more rounds than there are variables, call it a cycle.

```python
import re

PATTERN = re.compile(r"\$\{([A-Za-z_]\w*)\}")


def expand_brute(text, vars_):
    # Keep replacing ${name} until nothing changes. The pass limit stops endless loops from cycles.
    limit = len(vars_) + 1
    for _ in range(limit + 1):
        names = PATTERN.findall(text)
        if not names:
            return text
        for n in names:
            if n not in vars_:
                raise KeyError(f"undefined variable: {n}")
        text = PATTERN.sub(lambda m: vars_[m.group(1)], text)
    # Still has ${...} after more passes than there are variables: a cycle.
    raise ValueError("cycle")


if __name__ == "__main__":
    v = {"a": "x${b}", "b": "y${c}", "c": "z"}
    assert expand_brute("${a}!", v) == "xyz!"
    assert expand_brute("no vars", v) == "no vars"
    try:
        expand_brute("${p}", {"p": "${q}", "q": "${p}"})
        raise SystemExit("expected ValueError")
    except ValueError:
        pass
    print("brute force: all asserts passed")
```

Test run of the brute force:

```text
brute force: all asserts passed
```

Time: O(rounds * text size), and the text can grow each round. Space: the growing text. It finds cycles only after many wasted rounds, and it cannot name the cycle path.

## 6. Thought process to the better approach

1. Each variable points to the variables in its value. That is a directed graph. A cycle means expansion never ends.
2. Use DFS. While expanding a variable, keep a **stack** of names we are inside. If we reach a name already on the stack, that is a cycle. The stack slice gives the path.
3. A diamond (`top = ${l}${r}`, both use `s`) reaches `s` twice, but not while `s` is on the stack. So it is not a cycle. This is why the check uses the current stack, not a global visited set.
4. Cache each finished variable in `done`. Then a shared variable is expanded once.
5. Use `try/finally` to pop the stack, so an error in one expansion does not leave junk on it. Only store in `done` after a full success.
6. Undefined: check the dict before the stack. Apply the chosen policy.
Real-life picture: a recipe that says "use sauce", and the sauce recipe says "use dough". If dough says "use sauce", you will never finish.

## 7. Optimal solution (Python 3.12)

DFS with a stack of names and a cache. The test block covers nesting, a diamond, three undefined policies, two cycle shapes, a repeat after failure and a chain of 300.

```python
import re

PATTERN = re.compile(r"\$\{([A-Za-z_]\w*)\}")


class UndefinedVariable(Exception):
    pass


class CycleError(Exception):
    pass


class Expander:
    # undefined: "error" raises, "keep" leaves ${name} in the text, "empty" uses "".
    def __init__(self, variables, undefined="error"):
        self.vars = dict(variables)
        self.undefined = undefined
        # Cache of finished results, so a shared variable is expanded once.
        self.done = {}

    def expand(self, text):
        # Expand free text. The stack holds the names we are inside right now.
        return self._expand_text(text, [])

    def _expand_text(self, text, stack):
        out, pos = [], 0
        for m in PATTERN.finditer(text):
            out.append(text[pos:m.start()])
            out.append(self._value(m.group(1), stack))
            pos = m.end()
        out.append(text[pos:])
        return "".join(out)

    def _value(self, name, stack):
        if name in self.done:
            return self.done[name]
        if name not in self.vars:
            if self.undefined == "error":
                raise UndefinedVariable(name)
            return "" if self.undefined == "empty" else "${" + name + "}"
        # Seeing a name that is already on the stack means a cycle.
        if name in stack:
            cycle = stack[stack.index(name):] + [name]
            raise CycleError(" -> ".join(cycle))
        stack.append(name)
        try:
            result = self._expand_text(self.vars[name], stack)
        finally:
            stack.pop()
        self.done[name] = result
        return result


if __name__ == "__main__":
    v = {"a": "x${b}", "b": "y${c}", "c": "z", "greet": "Hi ${user}"}
    e = Expander(v, undefined="error")
    assert e.expand("${a}!") == "xyz!"
    assert e.expand("no vars") == "no vars"
    # Edge: empty text and adjacent variables.
    assert e.expand("") == ""
    assert e.expand("${c}${c}") == "zz"
    # Edge: the same variable used twice through two paths (a diamond) is not a cycle.
    d = Expander({"top": "${l}${r}", "l": "<${s}>", "r": "[${s}]", "s": "v"})
    assert d.expand("${top}") == "<v>[v]"
    # Edge: undefined variable, three policies.
    try:
        e.expand("${greet}")
        raise SystemExit("expected UndefinedVariable")
    except UndefinedVariable as ex:
        assert str(ex) == "user"
    assert Expander(v, "keep").expand("${greet}") == "Hi ${user}"
    assert Expander(v, "empty").expand("${greet}") == "Hi "
    # Edge: direct cycle, and indirect cycle with the path in the message.
    try:
        Expander({"p": "${p}"}).expand("${p}")
        raise SystemExit("expected CycleError")
    except CycleError as ex:
        assert str(ex) == "p -> p"
    try:
        Expander({"p": "${q}", "q": "${r}", "r": "${p}"}).expand("${p}")
        raise SystemExit("expected CycleError")
    except CycleError as ex:
        assert str(ex) == "p -> q -> r -> p"
    # Edge: a failed expand must not poison the cache (the failing names are not stored).
    x = Expander({"p": "${q}", "q": "${p}"})
    for _ in range(2):
        try:
            x.expand("${p}")
            raise SystemExit("expected CycleError")
        except CycleError:
            pass
    # Edge: a chain of 300 variables. Recursion is fine here.
    # Say in the interview that a chain of thousands needs an explicit stack.
    chain = {f"v{i}": f"${{v{i + 1}}}" for i in range(300)}
    chain["v300"] = "end"
    assert Expander(chain).expand("${v0}") == "end"
    # Edge: undefined and cycle in one template. I scan left to right, so the first problem I meet is the one reported.
    try:
        Expander({"p": "${p}"}).expand("${nope}${p}")
        raise SystemExit("expected UndefinedVariable")
    except UndefinedVariable as ex:
        assert str(ex) == "nope"
    try:
        Expander({"p": "${p}"}).expand("${p}${nope}")
        raise SystemExit("expected CycleError")
    except CycleError:
        pass
    # Blow-up: 25 levels of "${next}${next}" make a result of 2**25 characters from a tiny template.
    blow = {f"v{i}": f"${{v{i + 1}}}${{v{i + 1}}}" for i in range(25)}
    blow["v25"] = "x"
    out = Expander(blow).expand("${v0}")
    assert len(out) == 2 ** 25
    print("blow-up check: 26 tiny variables expand to", len(out), "characters")
    print("all asserts passed: nesting, diamond, 3 undefined policies, 2 cycles, chain of 300")
    print(e.expand("${a}!"), "|", Expander(v, "keep").expand("${greet}"))
    try:
        Expander({"p": "${q}", "q": "${r}", "r": "${p}"}).expand("${p}")
    except CycleError as ex:
        print("cycle:", ex)
```

## 8. Dry run on a small input

`a = x${b}`, `b = y${c}`, `c = z`. Expand `${a}!`:

```text
value(a): stack [a]  -> text 'x${b}'
  value(b): stack [a,b] -> text 'y${c}'
    value(c): stack [a,b,c] -> 'z'   done[c] = 'z'
  b = 'yz'  done[b]
a = 'xyz'  done[a]
result 'xyz!'
```

Cycle `p = ${q}`, `q = ${r}`, `r = ${p}`: the stack is `[p,q,r]` and `p` is asked again. `stack.index(p)` is 0, so the path is `p -> q -> r -> p`.

## 9. Tests with edge cases

- Plain text with no variables, and the empty string.
- Two variables side by side.
- Diamond: no false cycle.
- Undefined variable with `error`, `keep` and `empty`.
- Self cycle `p -> p` and three-step cycle `p -> q -> r -> p`.
- Calling `expand` again after a cycle error still raises the same error (no bad cache).
- A chain of 300 variables.
- Undefined name and a cycle in the same template: the one met first (left to right) is reported. I say that choice out loud. The brute force checks undefined names first, so for such a template the two can raise different errors; both are valid.
- Blow-up: 26 variables of the form `${next}${next}` expand to 33,554,432 characters (2 to the power 25). The test prints the real length.

Test run (real output of the code above):

```text
blow-up check: 26 tiny variables expand to 33554432 characters
all asserts passed: nesting, diamond, 3 undefined policies, 2 cycles, chain of 300
xyz! | Hi ${user}
cycle: p -> q -> r -> p
```

## 10. Complexity

|  | Brute force | Optimal |
|---|---|---|
| Time | O(rounds * text size) | O(total size of all values used) |
| Space | O(text size) | O(depth + cache) |

Each variable is expanded once because of the cache. Joining the result strings costs the size of the output.

## 11. The 45-minute round, minute by minute

| Minutes | What I do |
|---|---|
| 0-5 | Ask: syntax, undefined policy, cycles, escaping. |
| 5-10 | Brute force idea and why it is weak. |
| 10-17 | Explain the graph, the stack and the cache. |
| 17-30 | Code `Expander` with `_value` and `_expand_text`. |
| 30-38 | Dry run, then cycle and undefined tests. |
| 38-45 | Follow-ups. |

## 12. Follow-ups with spoken answers

**A tiny template can expand to a huge string. How do you guard?**

Yes: `a = ${b}${b}`, `b = ${c}${c}`, and so on doubles each level. In my test, 26 small variables make a result of 33,554,432 characters. The cache saves time but not output size. I would add a max output length and raise an error when it is passed.

**What about escaping a literal `${`?**

I would pick an escape, for example `$$` means a literal `$`. In the scanner I would handle it before matching names. I would ask the interviewer which rule they want.

**A chain of 10,000 variables breaks your recursion.**

I would switch to an explicit stack of frames, or first order the variables with a topological sort (see D07) and expand them in that order. Then there is no recursion.

**Can it work in threads?**

`done` is shared, so I would put one `Lock` around `expand`, or build a separate `Expander` per thread. The class is not thread safe as written, and I say so.

**Why not use `re.sub` with a loop?**

That is my brute force. It cannot tell a cycle from slow progress except by counting rounds, and it cannot name the path.

## 13. Common mistakes

- Using one global `visited` set, which calls a diamond a cycle.
- Not popping the stack after an error.
- Caching a half-finished value.
- Looking at `stack` before checking if the name exists (wrong error).
- Forgetting text before the first match and after the last.

## 14. Say it like this

> I ask about the syntax, what to do for an undefined name, and what to do for a cycle. I choose three policies for undefined names, and an error with the path for a cycle.
> The brute force replaces text again and again until nothing changes, with a round limit. It works but it is slow, and it cannot name the cycle.
> Better: variables form a graph, so I do a DFS. I keep a stack of the names I am inside. If I see a name that is already on the stack, that is a cycle, and the stack gives me the path.
> A diamond is fine. The same variable on two branches is not on the stack twice at once. That is why I use the stack and not one big visited set.
> I cache each finished variable so it is expanded once. I only cache after full success.
> Risk to mention: a small template can double its size at every level, so I would limit output size.
