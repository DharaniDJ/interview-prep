# D02. In-memory Linux-like file system, then thread-safe

Source: LLD bank item D2 ("Linux-like / in-memory file system, multi-part implementation", pack section 6). Related: [D05 directory-tree sizes](../../algorithm-coding/example-questions/D05-directory-tree-sizes.md), [lesson 04 on file-system implementation](../lessons/3-persistence/04-file-system-implementation.md), [lesson 03 on files and directories](../lessons/3-persistence/03-files-and-directories-syscalls.md), [index](00-index.md).

## 1. The prompt

Part 1: `mkdir(path)` and `ls(path)`. Part 2: `add_content(path, text)` and `read_content(path)`. Part 3: paths and errors done right, then `rm`, `mv`, `cd`, `pwd` and `..`. Part 4: make it thread-safe. Then: one big lock versus a lock per node.

## 2. What the interviewer tests

- A tree of nodes (directory has children, file has content). Clean path parsing.
- Behaviour like Linux: `ls` of a file prints the file name; `mkdir -p`; sorted `ls`.
- Part 4: can you reason about **lock order**? Per-node locking and deadlock.

## 3. Clarifying questions (with default answers)

| Question | Default |
|---|---|
| Absolute paths only? | Yes, start with `/`. Else `ValueError`. |
| `.` and `..`? | The file system itself takes absolute paths without them (`ValueError`). A `Session` object (one per thread, holds its own `cwd`) turns relative paths with `.` and `..` into absolute ones with the pure function `resolve`, then calls the file system. `..` at the root stays at the root. |
| `mkdir` creates missing parents? | Yes, like `mkdir -p`. Existing dir is fine. |
| `ls` of a file? | Returns just that name. |
| `ls` order? | Sorted by name. |
| `add_content` on a missing file? | Creates it (and parent dirs). It **appends**. |
| Delete, move, copy? | `rm` (like `rm -r`: a file or a whole directory, never `/`) and `mv` (target must not exist, parent of target must exist, no move into itself) are built. Copy is not. `mv` is the hard one for locking: see section 7. |

## 4. Assumptions

Names have no `/`. Text content is a `str`. Memory only.

## 5. API

```
mkdir(path); ls(path) -> [names]; isdir(path) -> bool
add_content(path, text); read_content(path) -> str
rm(path); mv(src, dst)
resolve(cwd, path) -> absolute path        # pure helper
Session(fs): cd(path), pwd(), mkdir(path), ls(path)
```

## 6. Single-threaded version

**Brute force:** one dict keyed by full path (`{"/a/b": ...}`). `mkdir` is easy. `ls("/a")` must scan every key to find children: O(total entries). Renaming a directory means rewriting every key under it.

**Better:** a tree. `Node(name, is_dir, children dict | content)`. A walk from the root follows one dict lookup per path part: O(depth). `ls` sorts the children: O(k log k). This is class `FS`. It is also how real file systems think: a directory maps names to entries (OSTEP file-system chapters, which I opened: `file-intro.pdf`).

Real-life picture: folders in a cabinet. To find `/a/b/f.txt`, open drawer a, then folder b, then take f.txt.

## 7. Thought process to make it thread-safe

1. Danger: two threads `mkdir /a/x` at once, both see "no x", both create it, one overwrites the other (lost directory). Two appends to one file lose text (`+=` on a string is read, add, write: not atomic. The GIL does not make it atomic).
2. **Version A, one big lock** (`CoarseFS`). Every command takes it. Easy to prove right. No deadlock (one lock). Cost: all commands run one at a time, even on different folders.
3. **Version B, one lock per node** (`FineFS`), with **hand-over-hand locking** (also called lock coupling; OSTEP's lock-based data structures chapter mentions it, I opened `threads-locks-usage.pdf`): lock the root, lock the child, then unlock the parent, and so on down. At the end you hold the last node.
4. **Lock order rule: always parent before child, top to bottom, in path order.** Every command only moves down and holds at most two locks. A cycle of waiting would need someone holding a child and wanting its parent. Nobody does that. So there is no deadlock.
5. `add_content`: hold the parent while creating or finding the file (so no duplicate creation), then lock the file, append, release both.
6. Why hand-over-hand and not "lock the whole path first"? Holding the whole path blocks the root for the whole call, which makes it no better than one big lock.

7. `rm`: lock the parent, then lock the child, then delete the child from the parent. Waiting for the child lets a call that is still inside it finish first.
8. `mv` touches two parents, maybe far apart. Two hand-over-hand walks could meet in the middle and wait for each other. So `mv` collects every node it needs: all nodes on the path to the source parent, to the target parent, and the moved node. It sorts them by path (a tuple of names) and locks them in that order. A parent always sorts before its child. Normal calls also lock parent before child. So every wait goes "up" one order, and a cycle cannot form. Opposite moves (`mv /m/a /m/b` and `mv /m/b /m/a`) cannot deadlock. The price: `mv` holds the root lock while it works.
9. Moving a directory into itself (`mv /a /a/b/c`) would cut the tree off. It is refused first, by comparing the path parts.

Honest note: in CPython the GIL already makes all of these run one Python step at a time. The per-node version is for the interview. OSTEP says the same about hand-over-hand lists: in practice it is hard to make such a structure faster than the simple single lock approach, because taking and releasing a lock per node costs a lot (`threads-locks-usage.pdf`, chapter on lock-based data structures, which I opened). So the best spoken answer to "which would you ship" is: the big lock, unless a measurement shows a hot spot. My own stress test also shows no gain (about 0.05 to 0.06 s for both in my runs).

## 8. Code (thread-safe Python)

```python
import threading


def split_path(path):
    # Absolute paths only. "/" -> []. Repeated and trailing slashes are ignored. No "." or "..".
    if not isinstance(path, str) or not path.startswith("/"):
        raise ValueError("path must start with /")
    parts = [p for p in path.split("/") if p]
    if any(p in (".", "..") for p in parts):
        raise ValueError("'.' and '..' not supported")
    return parts


def resolve(cwd, path):
    # Pure helper: turn a relative path with "." and ".." into an absolute one.
    # ".." at the root stays at the root, like Linux. No file system access, so no lock needed.
    stack = [] if path.startswith("/") else [p for p in cwd.split("/") if p]
    for p in path.split("/"):
        if p in ("", "."):
            continue
        if p == "..":
            if stack:
                stack.pop()
        else:
            stack.append(p)
    return "/" + "/".join(stack)


class Session:
    # cd and pwd. One Session per thread (it holds a private cwd, so it is not shared).
    def __init__(self, fs):
        self.fs = fs
        self.cwd = "/"

    def pwd(self):
        return self.cwd

    def cd(self, path):
        target = resolve(self.cwd, path)
        if not self.fs.isdir(target):
            raise NotADirectoryError(target)
        self.cwd = target

    def mkdir(self, path):
        self.fs.mkdir(resolve(self.cwd, path))

    def ls(self, path="."):
        return self.fs.ls(resolve(self.cwd, path))


class Node:
    def __init__(self, name, is_dir):
        self.name = name
        self.is_dir = is_dir
        self.children = {} if is_dir else None
        self.content = "" if not is_dir else None
        # Used only by FineFS. Guards this node's children (dir) or content (file).
        self.lock = threading.Lock()


class FS:
    # Parts 1-3, single thread. A tree of Nodes; every command walks the path from the root.
    def __init__(self):
        self.root = Node("", True)

    def _walk(self, parts, create_dirs=False):
        n = self.root
        for p in parts:
            if not n.is_dir:
                raise NotADirectoryError(p)
            c = n.children.get(p)
            if c is None:
                if not create_dirs:
                    raise FileNotFoundError(p)
                c = n.children[p] = Node(p, True)
            n = c
        return n

    def mkdir(self, path):
        # Like mkdir -p: creates missing parents, ok if it already exists.
        n = self._walk(split_path(path), create_dirs=True)
        if not n.is_dir:
            raise NotADirectoryError(path)

    def isdir(self, path):
        return self._walk(split_path(path)).is_dir

    def ls(self, path):
        parts = split_path(path)
        n = self._walk(parts)
        return sorted(n.children) if n.is_dir else [parts[-1]]

    def add_content(self, path, text):
        # Append. Creates the file (and parent dirs) if missing.
        parts = split_path(path)
        if not parts:
            raise IsADirectoryError(path)
        d = self._walk(parts[:-1], create_dirs=True)
        if not d.is_dir:
            raise NotADirectoryError(path)
        f = d.children.get(parts[-1])
        if f is None:
            f = d.children[parts[-1]] = Node(parts[-1], False)
        if f.is_dir:
            raise IsADirectoryError(path)
        f.content += text

    def read_content(self, path):
        n = self._walk(split_path(path))
        if n.is_dir:
            raise IsADirectoryError(path)
        return n.content

    def rm(self, path):
        # Like rm -r: removes a file or a whole directory. The root cannot be removed.
        parts = split_path(path)
        if not parts:
            raise ValueError("cannot remove /")
        d = self._walk(parts[:-1])
        if not d.is_dir or parts[-1] not in d.children:
            raise FileNotFoundError(path)
        del d.children[parts[-1]]

    def mv(self, src, dst):
        sp, dp = split_path(src), split_path(dst)
        _check_mv(sp, dp)
        sd = self._walk(sp[:-1])
        dd = self._walk(dp[:-1])
        if not sd.is_dir or sp[-1] not in sd.children:
            raise FileNotFoundError(src)
        if not dd.is_dir:
            raise NotADirectoryError(dst)
        if dp[-1] in dd.children:
            raise FileExistsError(dst)
        node = sd.children.pop(sp[-1])
        node.name = dp[-1]
        dd.children[dp[-1]] = node


def _check_mv(sp, dp):
    if not sp or not dp:
        raise ValueError("cannot move /")
    # Moving a directory into itself would cut it off the tree.
    if dp[:len(sp)] == sp:
        raise ValueError("cannot move into itself")


class CoarseFS(FS):
    # Thread-safe v1: ONE lock guards the whole tree. Simple and correct. Operations never run in parallel.
    def __init__(self):
        super().__init__()
        self.big = threading.Lock()

    def mkdir(self, path):
        with self.big:
            super().mkdir(path)

    def isdir(self, path):
        with self.big:
            return super().isdir(path)

    def ls(self, path):
        with self.big:
            return super().ls(path)

    def add_content(self, path, text):
        with self.big:
            super().add_content(path, text)

    def read_content(self, path):
        with self.big:
            return super().read_content(path)

    def rm(self, path):
        with self.big:
            super().rm(path)

    def mv(self, src, dst):
        with self.big:
            super().mv(src, dst)


class FineFS:
    # Thread-safe v2: one lock per node, hand-over-hand ("lock coupling").
    # Rule: always lock the PARENT before the CHILD (root to leaf = path order). Never the other way.
    # Each normal call holds at most 2 locks and moves down only. So no cycle is possible: no deadlock.
    # mv needs several nodes at once. It locks them in sorted path order (see mv).
    def __init__(self):
        self.root = Node("", True)

    def _descend(self, parts, create_dirs):
        # Returns the last node on the path, LOCKED. Caller must release it.
        cur = self.root
        cur.lock.acquire()
        try:
            for p in parts:
                if not cur.is_dir:
                    raise NotADirectoryError(p)
                nxt = cur.children.get(p)
                if nxt is None:
                    if not create_dirs:
                        raise FileNotFoundError(p)
                    nxt = cur.children[p] = Node(p, True)
                # Take the child while still holding the parent. Then the parent can go.
                nxt.lock.acquire()
                cur.lock.release()
                cur = nxt
            return cur
        except BaseException:
            cur.lock.release()
            raise

    def mkdir(self, path):
        n = self._descend(split_path(path), True)
        try:
            if not n.is_dir:
                raise NotADirectoryError(path)
        finally:
            n.lock.release()

    def isdir(self, path):
        n = self._descend(split_path(path), False)
        try:
            return n.is_dir
        finally:
            n.lock.release()

    def ls(self, path):
        parts = split_path(path)
        n = self._descend(parts, False)
        try:
            return sorted(n.children) if n.is_dir else [parts[-1]]
        finally:
            n.lock.release()

    def add_content(self, path, text):
        parts = split_path(path)
        if not parts:
            raise IsADirectoryError(path)
        # Parent dir, locked.
        d = self._descend(parts[:-1], True)
        try:
            if not d.is_dir:
                raise NotADirectoryError(path)
            f = d.children.get(parts[-1])
            if f is None:
                f = d.children[parts[-1]] = Node(parts[-1], False)
            if f.is_dir:
                raise IsADirectoryError(path)
            # Parent then child: same order.
            with f.lock:
                f.content += text
        finally:
            d.lock.release()

    def read_content(self, path):
        parts = split_path(path)
        if not parts:
            raise IsADirectoryError(path)
        d = self._descend(parts[:-1], False)
        try:
            if not d.is_dir:
                raise NotADirectoryError(path)
            f = d.children.get(parts[-1])
            if f is None:
                raise FileNotFoundError(path)
            if f.is_dir:
                raise IsADirectoryError(path)
            with f.lock:
                return f.content
        finally:
            d.lock.release()

    def rm(self, path):
        parts = split_path(path)
        if not parts:
            raise ValueError("cannot remove /")
        d = self._descend(parts[:-1], False)
        try:
            if not d.is_dir or parts[-1] not in d.children:
                raise FileNotFoundError(path)
            child = d.children[parts[-1]]
            # Parent then child. Waiting for the child lets a call that is inside it finish first.
            with child.lock:
                del d.children[parts[-1]]
        finally:
            d.lock.release()

    def mv(self, src, dst):
        sp, dp = split_path(src), split_path(dst)
        _check_mv(sp, dp)
        # Lock every node on the path to both parents, plus the moved node itself.
        # Sort by path (a tuple of names). A parent always sorts before its child,
        # and a normal call also locks parent before child. So every wait goes "up" in one
        # order and a cycle is impossible.
        wanted = set()
        for parts in (sp[:-1], dp[:-1], sp):
            for i in range(len(parts) + 1):
                wanted.add(tuple(parts[:i]))
        held = []
        nodes = {}
        try:
            for key in sorted(wanted):
                if key == ():
                    node = self.root
                else:
                    parent = nodes[key[:-1]]
                    if not parent.is_dir or key[-1] not in parent.children:
                        raise FileNotFoundError("/" + "/".join(key))
                    node = parent.children[key[-1]]
                node.lock.acquire()
                held.append(node)
                nodes[key] = node
            sd, dd = nodes[tuple(sp[:-1])], nodes[tuple(dp[:-1])]
            if not dd.is_dir:
                raise NotADirectoryError(dst)
            if dp[-1] in dd.children:
                raise FileExistsError(dst)
            node = sd.children.pop(sp[-1])
            node.name = dp[-1]
            dd.children[dp[-1]] = node
        finally:
            for n in reversed(held):
                n.lock.release()


def run_suite(make):
    fs = make()
    fs.mkdir("/a/b/c")
    # Again: ok.
    fs.mkdir("/a/b/c/")
    fs.add_content("/a/b/f.txt", "hi ")
    fs.add_content("/a/b/f.txt", "there")
    assert fs.read_content("/a/b/f.txt") == "hi there"
    assert fs.ls("/a/b") == ["c", "f.txt"]
    assert fs.ls("/a/b/f.txt") == ["f.txt"]
    assert fs.ls("/") == ["a"]
    assert fs.isdir("/a/b") and not fs.isdir("/a/b/f.txt")
    for bad, exc in ((lambda: fs.ls("/zzz"), FileNotFoundError),
                     (lambda: fs.ls("a/b"), ValueError),
                     (lambda: fs.mkdir("/a/b/f.txt"), NotADirectoryError),
                     (lambda: fs.read_content("/a/b"), IsADirectoryError),
                     (lambda: fs.add_content("/a/b/f.txt/x", "1"), NotADirectoryError),
                     (lambda: fs.read_content("/a/b/f.txt/x"), NotADirectoryError),
                     (lambda: fs.add_content("/", "x"), IsADirectoryError),
                     (lambda: fs.rm("/"), ValueError),
                     (lambda: fs.rm("/nope"), FileNotFoundError),
                     (lambda: fs.mv("/nope", "/x"), FileNotFoundError),
                     (lambda: fs.mv("/a", "/a/b/inside"), ValueError),
                     (lambda: fs.mv("/a/b/f.txt", "/a/b/c"), FileExistsError),
                     (lambda: fs.mv("/a/b/f.txt", "/nodir/f"), FileNotFoundError),
                     (lambda: fs.mv("/", "/x"), ValueError)):
        try:
            bad()
            raise SystemExit("expected " + exc.__name__)
        except exc:
            pass
    # mv a file and a directory, rm a file and a directory.
    fs.mv("/a/b/f.txt", "/g.txt")
    assert fs.read_content("/g.txt") == "hi there" and fs.ls("/a/b") == ["c"]
    fs.mv("/a/b", "/a/moved")
    assert fs.ls("/a") == ["moved"] and fs.ls("/a/moved") == ["c"]
    fs.rm("/g.txt")
    fs.rm("/a")
    assert fs.ls("/") == []


def stress(make, M):
    fs = make()
    errs = []
    # elock guards: errs
    elock = threading.Lock()
    T = 8

    def appender(t):
        try:
            for i in range(M):
                # Same file, all threads.
                fs.add_content("/logs/app.log", "x")
                # Own subtree.
                fs.add_content("/logs/t%d/n%d.txt" % (t, i % 5), "y")
                # Same dirs, all threads.
                fs.mkdir("/shared/d%d" % (i % 10))
        except BaseException as e:
            with elock:
                errs.append(repr(e))

    def lister():
        try:
            for _ in range(M):
                names = fs.ls("/logs")
                assert names == sorted(names)
        except FileNotFoundError:
            # /logs not created yet: fine.
            pass
        except BaseException as e:
            with elock:
                errs.append(repr(e))

    ts = [threading.Thread(target=appender, args=(t,)) for t in range(T)]
    ts += [threading.Thread(target=lister) for _ in range(2)]
    [x.start() for x in ts]
    [x.join(60) for x in ts]
    assert not any(x.is_alive() for x in ts), "a thread is stuck"
    assert not errs, errs[:2]
    # No lost append.
    assert fs.read_content("/logs/app.log") == "x" * (T * M)
    # No duplicate or missing dir.
    assert fs.ls("/shared") == sorted("d%d" % i for i in range(10))
    assert len(fs.ls("/logs")) == T + 1
    for t in range(T):
        assert fs.read_content("/logs/t%d/n0.txt" % t) == "y" * (M // 5)


def conflict_tests(make):
    ok_errors = (FileNotFoundError, FileExistsError, NotADirectoryError)
    # 1. Eight threads create the SAME new file at once. One node, eight appends.
    fs = make()
    ts = [threading.Thread(target=fs.add_content, args=("/x/new.txt", "z")) for _ in range(8)]
    [t.start() for t in ts]
    [t.join(60) for t in ts]
    assert fs.ls("/x") == ["new.txt"] and fs.read_content("/x/new.txt") == "z" * 8
    # 2. mkdir below /r/d while another thread removes /r/d. Allowed: not found. Never a crash or a hang.
    fs = make()
    fs.mkdir("/r")
    bad = []
    # bad_lock guards: bad
    bad_lock = threading.Lock()

    def creator():
        for _ in range(300):
            try:
                fs.mkdir("/r/d/e")
                fs.add_content("/r/d/e/f", "1")
            except ok_errors:
                pass
            except BaseException as e:
                with bad_lock:
                    bad.append(repr(e))

    def remover():
        for _ in range(300):
            try:
                fs.rm("/r/d")
            except ok_errors:
                pass
            except BaseException as e:
                with bad_lock:
                    bad.append(repr(e))

    ts = [threading.Thread(target=creator) for _ in range(3)] + [threading.Thread(target=remover) for _ in range(2)]
    [t.start() for t in ts]
    [t.join(60) for t in ts]
    assert not any(t.is_alive() for t in ts), "deadlock in mkdir/rm"
    assert not bad, bad[:2]
    # 3. Opposite moves: /m/a -> /m/b and /m/b -> /m/a, and cross-directory moves both ways.
    fs = make()
    fs.mkdir("/m")
    fs.mkdir("/p")
    fs.mkdir("/q")
    fs.add_content("/m/a", "A")
    fs.add_content("/p/x", "X")
    fs.add_content("/q/y", "Y")

    def swap(s, d):
        for _ in range(400):
            try:
                fs.mv(s, d)
            except ok_errors:
                pass
            except BaseException as e:
                with bad_lock:
                    bad.append(repr(e))

    ts = [threading.Thread(target=swap, args=("/m/a", "/m/b")), threading.Thread(target=swap, args=("/m/b", "/m/a")),
          threading.Thread(target=swap, args=("/p/x", "/q/x")), threading.Thread(target=swap, args=("/q/y", "/p/y")),
          threading.Thread(target=swap, args=("/q/x", "/p/x")), threading.Thread(target=swap, args=("/p/y", "/q/y"))]
    [t.start() for t in ts]
    [t.join(60) for t in ts]
    assert not any(t.is_alive() for t in ts), "deadlock in mv"
    assert not bad, bad[:2]
    # Nothing was lost or doubled: each file exists exactly once, with its content.
    assert sorted(fs.ls("/m")) in (["a"], ["b"])
    found = {}
    for d in ("/p", "/q"):
        for n in fs.ls(d):
            found[n] = fs.read_content(d + "/" + n)
    assert sorted(found.values()) == ["X", "Y"], found


if __name__ == "__main__":
    import time
    for name, make in (("single-thread FS", FS), ("CoarseFS", CoarseFS), ("FineFS", FineFS)):
        run_suite(make)
        print(name, "suite: ok")
    # Paths: "." and ".." and cd/pwd.
    assert resolve("/a/b", "../c") == "/a/c" and resolve("/a", "/x/./y/") == "/x/y"
    assert resolve("/", "..") == "/" and resolve("/a/b", ".") == "/a/b"
    fs = CoarseFS()
    fs.mkdir("/a/b")
    fs.add_content("/a/f", "1")
    se = Session(fs)
    se.cd("a")
    se.cd("b")
    assert se.pwd() == "/a/b"
    se.cd("../..")
    assert se.pwd() == "/"
    se.mkdir("a/new")
    assert se.ls("a") == ["b", "f", "new"]
    try:
        se.cd("a/f")
        raise SystemExit("cd into a file must fail")
    except NotADirectoryError:
        pass
    print("resolve, cd, pwd: ok")
    for name, make in (("CoarseFS", CoarseFS), ("FineFS", FineFS)):
        t0 = time.monotonic()
        stress(make, 2000)
        print(name, "stress 8 appenders + 2 listers: ok in %.2fs" % (time.monotonic() - t0))
        conflict_tests(make)
        print(name, "same-file creators, mkdir vs rm, opposite mv: ok, no deadlock")
```

## 9. What each lock guards, and why no deadlock or starvation

| Lock | Guards |
|---|---|
| `CoarseFS.big` | the whole tree |
| `Node.lock` of a directory | its `children` dict (add, look up, list) |
| `Node.lock` of a file | its `content` |

- Lock order: root, then down. Parent before child. Never a child then its parent. **No cycle, no deadlock.**
- An exception in `_descend` releases the lock held at that moment (the `except BaseException` branch).
- **Starvation:** Python locks are not fair. The root lock is touched briefly by every call, and it is held only while moving one step, so each call passes it fast. Under heavy load a thread could still wait long. Fix if asked: a fair (FIFO) lock built with a Condition and ticket numbers.
- Reading `ls` copies the names while holding the directory lock, so the caller never sees a half-changed dict.
- `mv` locks many nodes, in sorted path order, and releases them in the reverse order. A thread that holds a parent and waits for a child never meets a thread that holds that child and waits for the parent.
- `Session` is not shared between threads, so it needs no lock. `resolve` only works on strings.

## 10. Dry run

Two threads: T1 `mkdir /a/b`, T2 `mkdir /a/c`.

```
T1: lock root
T2: wait for root
T1: root has 'a'? no -> create a. lock a. unlock root
T2: lock root. has 'a'? yes. lock a? T1 holds it -> T2 waits (holding root!)
T1: has 'b'? no -> create b. lock b. unlock a. unlock b
T2: gets a, unlock root. has 'c'? no -> create c. unlock
```

T2 held the root while waiting for `a`. That is fine: T1 never asks for the root again, so T1 will finish and release `a`. (If any code locked a child and then asked for its parent, this would deadlock.)

## 11. Tests

- Suite (run on the single-thread class, `CoarseFS` and `FineFS`): `mkdir -p`, repeated `mkdir`, append twice, `ls` of dir and of file, root, `isdir`, `mv` of a file and of a directory, `rm` of a file and of a directory, and errors (`FileNotFoundError`, relative path `ValueError`, mkdir over a file, read a dir, path under a file for both read and write (`NotADirectoryError` in all three classes), write to `/`, `rm /`, `rm` and `mv` of a missing path, `mv` into itself, `mv` onto an existing name, `mv` to a missing parent, `mv /`).
- Paths: `resolve` with `..` and `.`; `cd`, `pwd`, relative `mkdir` and `ls` in a `Session`; `cd` into a file fails.
- Concurrent stress: 8 appender threads, each 2000 times: append one char to the same `/logs/app.log`; append to its own `/logs/t<i>/n<j>.txt`; `mkdir` the same 10 directories under `/shared`. Two threads call `ls /logs` all the time. Checks: the shared log has exactly 16000 chars (no lost append), `/shared` has exactly 10 names (no duplicate or lost dir), 9 entries in `/logs`, each own-file has the right size, no thread raised, and every thread finished (`is_alive()` is false after `join`).
- Conflict tests (both locked classes): (a) 8 threads create the same new file at once: one node, 8 appends. (b) 3 threads `mkdir` and append below `/r/d` while 2 threads `rm /r/d`: only "not found" style errors are allowed, no crash, no hang. (c) six threads move files back and forth: `/m/a` and `/m/b` in opposite directions, and files between `/p` and `/q` both ways. No hang, and each file exists exactly once at the end with its own content.

### Test run

```
single-thread FS suite: ok
CoarseFS suite: ok
FineFS suite: ok
resolve, cd, pwd: ok
CoarseFS stress 8 appenders + 2 listers: ok in 0.06s
CoarseFS same-file creators, mkdir vs rm, opposite mv: ok, no deadlock
FineFS stress 8 appenders + 2 listers: ok in 0.06s
FineFS same-file creators, mkdir vs rm, opposite mv: ok, no deadlock
```

## 12. Time and space complexity

- Compute: walk O(depth). `ls` O(k log k) for k children. `rm` and `mv` in the single lock version: O(depth). Append: O(len) for the string copy [GUESS: CPython may append in place for strings with one reference; do not rely on it]. Version A and B have the same cost per call.
- Waiting: Version A: all callers wait for each other. Version B: callers wait only on a shared path prefix and on the same node.
- Space: O(nodes + total content).

## 13. 45-minute plan

| Minutes | Do |
|---|---|
| 0-5 | Clarify paths, errors. |
| 5-10 | Say the dict-of-paths brute force and why it fails. |
| 10-25 | Tree: `mkdir`, `ls`, then content. |
| 25-30 | Path edge cases and errors. |
| 30-35 | Big lock. |
| 35-43 | Per-node hand-over-hand, state the order rule. |
| 43-45 | Stress test and follow-ups. |

## 14. Follow-ups with spoken answers

- **How does `mv` avoid deadlock?** "It is built. It locks every node it needs in sorted path order, so a parent comes before its child, like all other calls. Opposite moves cannot wait for each other. It also refuses to move a directory into itself."
- **Scale?** "A hot root is a hot spot. Real systems cache path lookups. Shard by top-level directory. Use a read-write lock per node so many `ls` calls run together."
- **Memory limits?** "Count bytes. Refuse writes over a quota. Store file content in chunks."
- **Exceptions?** "Locks are released in `finally`; no change is made before an error is found, except `mkdir -p` which may leave parents created. Say so. It matches `mkdir -p`."
- **Timeouts?** "`Lock.acquire(timeout=...)` and give up with an error. Release held locks."
- **Shutdown?** "No threads owned by the file system. A `close` flag could reject new calls."
- **Fairness?** "FIFO lock with tickets."
- **Persistence?** "Write-ahead log of operations. See [lesson 06 on crash consistency](../lessons/3-persistence/06-crash-consistency-fsck-journaling.md)."
- **Deleting while someone holds a path?** "With hand-over-hand, a thread that holds the node is safe. A delete must lock the parent and the child before removing."

## 15. Common mistakes

- Dict keyed by full path (slow `ls`, slow rename).
- `mv` that locks the source parent and then the target parent in the order the caller gave them (two opposite moves deadlock).
- Different errors in different classes for the same bad input (for example `FileNotFoundError` in one and `NotADirectoryError` in another).
- `ls` of a file returns an error instead of the name.
- `mkdir` fails when it already exists, or does not create parents.
- Not sorting `ls`.
- Check-then-create without a lock on the parent.
- Releasing the parent **before** locking the child (a gap where the child can vanish).
- Locking in different orders in different methods.
- Splitting `"/a//b/"` wrong (empty parts).

## 16. Say it like this

"First I think of a dictionary from full path to data. But `ls` needs a scan of everything, and a rename rewrites many keys. So I use a tree. A directory holds a dict from name to child. A file holds text. Each command walks from the root, one lookup per part. For threads, I start with one big lock. It is simple and has no deadlock, but it makes every call wait. To do better I give each node its own lock, and I use hand-over-hand: lock the child, then release the parent. The rule is always parent before child, in path order, so no one waits in a circle. In my test, eight threads appended to one file and created the same folders. I got exactly the expected text length, and no duplicate folder. A move command needs two paths, so I would lock the two parents in a fixed order."

## Sources

- OSTEP `file-intro.pdf` (files and directories) and `threads-locks-usage.pdf` (hand-over-hand locking), both opened: https://pages.cs.wisc.edu/~remzi/OSTEP/file-intro.pdf , https://pages.cs.wisc.edu/~remzi/OSTEP/threads-locks-usage.pdf
- SDE2 research pack, LLD bank (D2).
