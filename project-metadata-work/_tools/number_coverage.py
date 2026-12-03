#!/usr/bin/env python3
"""List figures that appear in the prep files but not in the metadata.

Usage: python3 number_coverage.py --prep FILE... --deliv FILE... [--selftest]
A figure is covered when the same number (thousands separators ignored) appears
anywhere in the DELIV text. Output: "prep file:line: figure :: context", then
"N of M figures missing".
"""
import argparse
import re
import sys
from pathlib import Path

NUM = r"\d[\d,]*(?:\.\d+)?"
UNITS = r"(?:ms|seconds?|secs?|minutes?|mins?|hours?|hrs?|days?|weeks?|KBs?|MBs?|GBs?|TBs?|INR|[smxkKM])"
PATTERNS = [
    ("money", re.compile(r"(?:\$|₹|Rs\.?\s?)\s?(" + NUM + r")(?:\s?[kKM])?(?![A-Za-z])")),
    ("unit", re.compile(r"(?<![\w.])(" + NUM + r")\s?(?:%|" + UNITS + r"(?![A-Za-z]))")),
    ("separator", re.compile(r"(?<![\w.,])(\d{1,3}(?:,\d{3})+)(?![\d])")),
    ("decimal", re.compile(r"(?<![\w.])(\d+\.\d+)(?![\d.])")),
    ("count", re.compile(r"(?<![\w.,])(\d+)\s+(?!(?:the|and|for|was|has|are|its|his|her|this|was)\b)[A-Za-z]{2,}s\b")),
]
LEAD = re.compile(r"^\s*(?:#+\s*)?(?:\d+(?:\.\d+)*[.):]?\s+|[-*]\s+\d+[.)]\s+)")
QNUM = re.compile(r"\b(?:Q|Question)\s?\d+\b[.:)]?", re.I)
YEAR = re.compile(r"^20\d\d$")


def norm(n):
    return n.replace(",", "")


def figures(line):
    line = LEAD.sub("", line, count=1)
    line = QNUM.sub("", line)
    spans, out = [], []
    for kind, rx in PATTERNS:
        for m in rx.finditer(line):
            n = norm(m.group(1))
            if kind == "count" and YEAR.match(n):
                continue
            if line[max(0, m.start() - 1):m.start()] == "§":
                continue  # section reference, not a figure
            if any(s < m.end() and m.start() < e for s, e in spans):
                continue  # already reported by an earlier pattern
            spans.append((m.start(), m.end()))
            out.append((m.group(0).strip(), n, line[max(0, m.start() - 30): m.end() + 30].replace("\n", " ")))
    return out


def covered(n, deliv):
    rx = re.compile(r"(?<![\d.])" + re.escape(n) + r"(?!\d|\.\d)")
    return bool(rx.search(deliv))


def run(prep_files, deliv_files):
    deliv = norm("\n".join(Path(f).read_text(encoding="utf-8", errors="replace") for f in deliv_files))
    missing, total = [], 0
    for f in prep_files:
        for ln, text in enumerate(Path(f).read_text(encoding="utf-8", errors="replace").splitlines(), 1):
            for shown, n, ctx in figures(text):
                total += 1
                if not covered(n, deliv):
                    missing.append(f"{f}:{ln}: {shown} :: {ctx[:60]}")
    return missing, total


def selftest():
    import tempfile
    d = Path(tempfile.mkdtemp())
    prep, deliv = d / "prep.md", d / "deliv.md"
    prep.write_text("## 3 Heading\n1. First item\nQ12 what is it\n"
                    "Latency was 250 ms and 0.75 recall in 2024.\nCost $1,200 and 358,906 rows.\n"
                    "We had 19 KBs and 18 teams, 90% pass.\n", encoding="utf-8")
    deliv.write_text("Latency 250 ms. Rows 358906. 19 KBs. 18 teams.", encoding="utf-8")
    missing, total = run([prep], [deliv])
    got = " | ".join(missing)
    ok = (total == 7 and len(missing) == 3 and "0.75" in got and "1,200" in got and "90%" in got
          and ": 2024 ::" not in got and ": 12 ::" not in got and ": 3 ::" not in got)
    print(f"selftest: {total} figures, {len(missing)} missing -> {'PASS' if ok else 'FAIL'}")
    for m in missing:
        print("  " + m)
    return 0 if ok else 1


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--prep", nargs="*", default=[])
    ap.add_argument("--deliv", nargs="*", default=[])
    ap.add_argument("--selftest", action="store_true")
    a = ap.parse_args()
    if a.selftest:
        return selftest()
    if not a.prep:
        ap.error("--prep is required")
    missing, total = run(a.prep, a.deliv)
    for m in missing:
        print(m)
    print(f"{len(missing)} of {total} figures missing")
    return 0


if __name__ == "__main__":
    sys.exit(main())
