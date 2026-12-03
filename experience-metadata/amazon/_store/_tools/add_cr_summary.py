#!/usr/bin/env python3
"""Add a Summary section and a per-file "What changed" column to a CR file.

Usage: add_cr_summary.py JSON_FILE [JSON_FILE...]

JSON (one object, or a list of objects):
{
  "cr": "CR-309931708",
  "summary": ["What it changes", "Why", "How", "Numbers", "Result"],   # 3-8 short bullets
  "files": {"lib/monitoringStack.ts": "one line on what changed", ...}, # key: path, or "Package/path"
  "key_facts": {"Problem": "...", "Fix": "...", "Numbers": "..."}       # optional
}
Running it again replaces the earlier Summary and What changed values.
"""
import json
import os
import re
import sys
import tempfile
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from sanitize_urls import sanitize  # noqa: E402

CRS = Path(__file__).resolve().parent.parent / "crs"


def cell(s):
    return " ".join(str(s).split()).replace("|", "/")


def apply(obj):
    cr = obj["cr"].strip()
    path = CRS / f"{cr}.md"
    if not path.exists():
        return f"{cr}: no file at {path}"
    text = path.read_text(encoding="utf-8")

    block = ["## Summary", ""] + [f"- {cell(b)}" for b in obj.get("summary", []) if str(b).strip()]
    facts = obj.get("key_facts") or {}
    if facts:
        block += ["", "| Fact | Value |", "|---|---|"] + [f"| {cell(k)} | {cell(v)} |" for k, v in facts.items()]
    block_text = "\n".join(block) + "\n\n"

    # Replace an existing Summary, else insert it before the first section after the header table.
    if re.search(r"^## Summary\n", text, re.M):
        text = re.sub(r"^## Summary\n.*?(?=^## )", block_text, text, count=1, flags=re.M | re.S)
    else:
        m = re.search(r"^## ", text, re.M)
        text = text[:m.start()] + block_text + text[m.start():] if m else text + "\n" + block_text

    files = {k.strip(): v for k, v in (obj.get("files") or {}).items()}
    lines, out, in_table, matched = text.split("\n"), [], False, 0
    for ln in lines:
        if ln.startswith("## Files changed"):
            in_table = True
        elif ln.startswith("## ") and in_table:
            in_table = False
        if in_table and ln.startswith("| Package | File |"):
            ln = "| Package | File | + | - | What changed |"
        elif in_table and re.match(r"^\|---\|---\|---\|---\|", ln):
            ln = "|---|---|---|---|---|"
        elif in_table and ln.startswith("| ") and ln.count("|") >= 5:
            cells = [c.strip() for c in ln.strip().strip("|").split("|")]
            pkg, fp = cells[0], cells[1]
            note = files.get(f"{pkg}/{fp}") or files.get(fp) or ""
            if note:
                matched += 1
            ln = f"| {pkg} | {fp} | {cells[2]} | {cells[3]} | {cell(note) or '-'} |"
        out.append(ln)
    text = sanitize("\n".join(out))

    fd, tmp = tempfile.mkstemp(dir=str(CRS), prefix=".tmp-", suffix=".md")
    with os.fdopen(fd, "w", encoding="utf-8") as fh:
        fh.write(text)
    os.replace(tmp, path)
    return f"{cr}: summary {len(obj.get('summary', []))} bullets, files matched {matched}/{len(files)}"


def main():
    for jf in sys.argv[1:]:
        data = json.loads(Path(jf).read_text(encoding="utf-8"))
        for obj in data if isinstance(data, list) else [data]:
            print(apply(obj))


if __name__ == "__main__":
    main()
