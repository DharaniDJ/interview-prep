#!/usr/bin/env python3
"""Self-test for lint_metadata.py and number_coverage.py. Run: python3 selftest/run_selftest.py"""
import re
import subprocess
import sys
import tempfile
from pathlib import Path

HERE = Path(__file__).resolve().parent
TOOLS = HERE.parent
LINT = str(TOOLS / "lint_metadata.py")
SEED = str(HERE / "extra-seed.txt")
RULES = "ACCOUNT CR EXTRA IDENT IDLIKE OWNER PATH PERSON TAG TERM URL".split()
results = []


def lint(*args):
    p = subprocess.run([sys.executable, LINT, *args], capture_output=True, text=True)
    return p.returncode, p.stdout + p.stderr


def check(name, ok):
    results.append((name, ok))
    print(("PASS " if ok else "FAIL ") + name)


def counts(out):
    return {m.group(1): int(m.group(2)) for m in re.finditer(r"^  ([A-Z]+): (\d+)$", out, re.M)}


# 1. rule coverage on dirty.md
for line in ["fedkb", "rheem-a"]:
    rc, out = lint("--line", line, "--extra", SEED, str(HERE / "dirty.md"))
    c = counts(out)
    want = [r for r in RULES if r != "TERM" or line == "fedkb"]
    check(f"dirty.md {line}: every rule fires {c}", all(c.get(r, 0) > 0 for r in want) and rc == 1
          and (line == "fedkb" or "TERM" not in c))
    rc, out = lint("--line", line, "--extra", SEED, str(HERE / "clean.md"))
    check(f"clean.md {line}: 0 violations", rc == 0 and out.strip().endswith("0 violations"))

# 2. case rules
tmp = Path(tempfile.mkdtemp())
(tmp / "case.md").write_text("digital central and DIGITAL CENTRAL.\nThe sim and la are words.\nZORBGLAT here.\n")
(tmp / "cs.txt").write_text("cs:Foo\n")
(tmp / "cs.md").write_text("Foo and foo.\n")
rc, out = lint("--line", "fedkb", "--extra", SEED, str(tmp / "case.md"))
c = counts(out)
check(f"multi-word TERM case-insensitive, single word case-sensitive {c}", c.get("TERM") == 2 and c.get("EXTRA") == 1)
rc, out = lint("--line", "mewt", "--extra", str(tmp / "cs.txt"), str(tmp / "cs.md"))
check("cs: entry is case-sensitive", counts(out).get("EXTRA") == 1)

# 3. stamp
cov_ok = tmp / "cov.md"
cov_ok.write_text("| prep | section | topic | where | status |\n|---|---|---|---|---|\n"
                  "| a.md | 1 | x | 01 s1 | covered |\n| a.md | 2 | y | none | Skipped: ownership or coaching |\n"
                  "| a.md | 3 | z | 01 s5 | differs: see section 22 |\n")
cov_bad = tmp / "cov_bad.md"
cov_bad.write_text("| prep | section | topic | where | status |\n|---|---|---|---|---|\n| a.md | 1 | x | 01 | todo |\n")
cov_empty = tmp / "cov_empty.md"
cov_empty.write_text("| prep | section | topic | where | status |\n|---|---|---|---|---|\n")
review = tmp / "review.md"
review.write_text("| ID | severity | q |\n|---|---|---|\n| R1-01 | must | q1 |\n| R1-02 | should | q2 |\n")
resp_ok = tmp / "resp_ok.md"
resp_ok.write_text("| ID | what | where | status |\n|---|---|---|---|\n| R1-01 | a | b | resolved |\n| R1-02 | a | b | not recorded in any source |\n")
resp_miss = tmp / "resp_miss.md"
resp_miss.write_text("| ID | what | where | status |\n|---|---|---|---|\n| R1-01 | a | b | resolved |\n")
resp_badstat = tmp / "resp_badstat.md"
resp_badstat.write_text("| ID | what | where | status |\n|---|---|---|---|\n| R1-01 | a | b | resolved |\n| R1-02 | a | b | open |\n")
hand = tmp / "handover.md"
hand.write_text("handover\n")
clean, dirty = str(HERE / "clean.md"), str(HERE / "dirty.md")
stamp = tmp / "stamp.txt"


def stamp_run(files, cov, *extra):
    return lint("--line", "mewt", "--coverage", str(cov), "--stamp", str(stamp), *extra, *files)


rc, out = stamp_run([clean], cov_ok, "--require", str(hand), "--review", str(review), "--response", str(resp_ok))
body = stamp.read_text() if stamp.exists() else ""
check("stamp written when all checks pass (with sha256)", rc == 0 and "sha256" in body and "mewt" in body and "clean.md" in body)
stamp.write_text("old")
rc, out = stamp_run([dirty], cov_ok)
check("violation blocks stamp and deletes old stamp", rc == 1 and not stamp.exists() and "STAMP BLOCKED" in out)
for name, cov in [("uncovered row", cov_bad), ("empty map", cov_empty), ("missing map", tmp / "nope.md")]:
    stamp.write_text("old")
    rc, out = stamp_run([clean], cov)
    check(f"{name} blocks stamp", rc == 1 and not stamp.exists())
stamp.write_text("old")
rc, out = stamp_run([clean], cov_ok, "--require", str(tmp / "missing.md"))
check("missing --require file blocks stamp", rc == 1 and not stamp.exists())
for name, resp in [("review ID missing from response", resp_miss), ("review ID with bad status", resp_badstat)]:
    stamp.write_text("old")
    rc, out = stamp_run([clean], cov_ok, "--review", str(review), "--response", str(resp))
    check(f"{name} blocks stamp", rc == 1 and not stamp.exists())

# 4. number_coverage
p = subprocess.run([sys.executable, str(TOOLS / "number_coverage.py"), "--selftest"], capture_output=True, text=True)
check("number_coverage selftest", p.returncode == 0)

failed = [n for n, ok in results if not ok]
print(f"\n{len(results) - len(failed)} of {len(results)} checks passed")
sys.exit(1 if failed else 0)
