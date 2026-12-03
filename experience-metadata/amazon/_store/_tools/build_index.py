#!/usr/bin/env python3
"""Build 00-index.md and 03-not-fetched.md from the files in crs/, docs/ and packages/.

Usage: build_index.py [--notes DIR_WITH_TSV_FILES]
Notes TSV columns: kind, id, reason, found_from (one row per item a helper skipped or could not read).
"""
import argparse
import csv
import re
from collections import defaultdict
from datetime import date
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
KIND_OF_LABEL = {"CR": "cr", "Quip doc": "quip", "Chorus doc": "chorus", "Package": "package",
                 "Pipeline": "pipeline", "Wiki page": "wiki", "SIM": "sim", "Ticket": "ticket",
                 "Taskei task": "taskei", "Kingpin goal": "kingpin", "Figma file": "figma"}
FETCHABLE = ("cr", "quip", "chorus", "package")


def parse(path):
    text = path.read_text(encoding="utf-8", errors="replace")
    lines = text.splitlines()
    title = lines[0][2:].strip() if lines and lines[0].startswith("# ") else path.stem
    fields, links = {}, []
    section, header = None, 0  # header: 0 before the first table, 1 inside it, 2 done
    for ln in lines[1:]:
        if ln.startswith("## "):
            section, header = ln[3:].strip(), 2
            continue
        m = re.match(r"^\|\s*([^|]+?)\s*\|\s*(.*?)\s*\|$", ln)
        if header < 2 and section is None:
            if m:
                header = 1
                if m.group(1) not in ("Field",) and not set(m.group(1)) <= set("-: "):
                    fields.setdefault(m.group(1), m.group(2))
            elif header == 1 and not ln.strip():
                header = 2
            continue
        if section == "Links found" and m:
            kind = KIND_OF_LABEL.get(m.group(1))
            if kind:
                links.append((kind, m.group(2)))
    return title, fields, links


def cell(s, n=90):
    s = (s or "").replace("|", "/").strip()
    return s if len(s) <= n else s[:n - 1] + "…"


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--notes", default="")
    args = ap.parse_args()

    have = {"cr": set(), "quip": set(), "chorus": set(), "package": set()}
    rows = {"cr": [], "doc": [], "package": []}
    linked_from = defaultdict(lambda: defaultdict(list))

    for f in sorted((ROOT / "crs").glob("CR-*.md")):
        title, fl, links = parse(f)
        cr, _, t = title.partition(": ")
        have["cr"].add(cr)
        rows["cr"].append(f"| {cr} | {cell(t)} | {fl.get('Author', '')} | {fl.get('Status', '')} | "
                          f"{fl.get('Project', '')} | {fl.get('Depth', '')} | `crs/{f.name}` |")
        for k, v in links:
            linked_from[k][v].append(cr)
    for f in sorted((ROOT / "docs").glob("*.md")):
        title, fl, links = parse(f)
        kind = "chorus" if f.name.startswith("chorus-") else "quip"
        doc_id = fl.get("ID") or f.stem.split("-", 1)[-1]
        have[kind].add(doc_id)
        rows["doc"].append(f"| {doc_id} | {cell(title)} | {kind.title()} | {fl.get('Project', '')} | "
                           f"{fl.get('Words', '')} | {fl.get('Depth', '')} | `docs/{f.name}` |")
        for k, v in links:
            linked_from[k][v].append(doc_id)
    for f in sorted((ROOT / "packages").glob("*.md")):
        title, fl, links = parse(f)
        have["package"].add(f.stem)
        rows["package"].append(f"| {f.stem} | {cell(fl.get('What it is', ''))} | {fl.get('Project', '')} | "
                               f"{fl.get('Depth', '')} | `packages/{f.name}` |")
        for k, v in links:
            linked_from[k][v].append(f.stem)

    today = date.today().isoformat()
    out = ["# Amazon metadata index", "",
           f"Built {today}. {len(rows['cr'])} CRs, {len(rows['doc'])} docs, {len(rows['package'])} packages.",
           "Items found but not saved are in `03-not-fetched.md`.", "",
           "## CRs", "", "| CR | Title | Author | Status | Project | Depth | File |",
           "|---|---|---|---|---|---|---|"] + rows["cr"] + [
           "", "## Docs", "", "| ID | Title | Type | Project | Words | Depth | File |",
           "|---|---|---|---|---|---|---|"] + rows["doc"] + [
           "", "## Packages", "", "| Package | What it is | Project | Depth | File |",
           "|---|---|---|---|---|"] + rows["package"] + [""]
    (ROOT / "00-index.md").write_text("\n".join(out), encoding="utf-8")

    notes = []
    if args.notes and Path(args.notes).is_dir():
        for nf in sorted(Path(args.notes).glob("*.tsv")):
            with open(nf, encoding="utf-8") as fh:
                for r in csv.reader(fh, delimiter="\t"):
                    if len(r) >= 3 and r[0] != "kind":
                        notes.append(r + [""] * (4 - len(r)))
    nf_out = ["# Found but not saved", "",
              "Links seen in saved files that have no file here, plus items a helper skipped or could not read.",
              "Ask to fetch any of these and they can be added.", ""]
    if notes:
        nf_out += ["## Skipped or unreadable", "", "| Kind | ID | Reason | Found from |", "|---|---|---|---|"]
        nf_out += [f"| {cell(a, 20)} | {cell(b, 60)} | {cell(c, 80)} | {cell(d, 60)} |" for a, b, c, d in notes[:400]]
        nf_out.append("")
    for kind in list(FETCHABLE) + ["pipeline", "wiki", "sim", "ticket", "taskei", "kingpin", "figma"]:
        missing = {v: srcs for v, srcs in linked_from.get(kind, {}).items()
                   if kind not in FETCHABLE or v not in have[kind]}
        if not missing:
            continue
        label = [k for k, v in KIND_OF_LABEL.items() if v == kind][0]
        why = "not saved yet" if kind in FETCHABLE else "this kind is listed only, never fetched"
        nf_out += [f"## {label} links ({len(missing)}, {why})", "", "| ID or name | Linked from |", "|---|---|"]
        for v, srcs in sorted(missing.items(), key=lambda x: (-len(x[1]), x[0])):
            uniq = sorted(set(srcs))
            nf_out.append(f"| {cell(v, 80)} | {cell(', '.join(uniq[:6]) + (' …' if len(uniq) > 6 else ''), 120)} |")
        nf_out.append("")
    (ROOT / "03-not-fetched.md").write_text("\n".join(nf_out), encoding="utf-8")
    print(f"index: {len(rows['cr'])} CRs, {len(rows['doc'])} docs, {len(rows['package'])} packages; "
          f"notes: {len(notes)}")


if __name__ == "__main__":
    main()
