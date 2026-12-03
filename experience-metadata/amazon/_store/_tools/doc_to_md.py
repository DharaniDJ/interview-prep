#!/usr/bin/env python3
"""Turn saved Quip or Chorus read results into one markdown file per doc, with no Amazon URLs.

Input: files holding the result of ReadInternalWebsites on
  https://quip-amazon.com/<ID>?includeComments=true   (several docs per call is fine)
or of ChorusDocRead action=read. Results are newline-separated JSON objects, in the
same order as the inputs, so pass the IDs in that order with --ids.

Usage:
  doc_to_md.py --out DIR --ids ID1,ID2 [--kind quip|chorus] [--seeds TSV]
               [--project NAME] [--depth N] [--found-from TEXT] FILE...
Prints one JSON line per doc: id, file, title, words, links found.
"""
import argparse
import csv
import json
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from sanitize_urls import sanitize  # noqa: E402
from links import find_links, links_table  # noqa: E402

CHORUS_DELIM = re.compile(r"^\s*<!--\s*id=[^>]*-->\s*$\n?", re.M)
META_HINT = re.compile(r"^\s*[|*_]*\s*(author|authors|owner|owners|written by|created by|date|last updated|"
                       r"updated|status|reviewers?|approvers?|version)\b[^|\n]*", re.I)


def load_objects(paths):
    dec = json.JSONDecoder()
    for p in paths:
        raw = Path(p).read_text(encoding="utf-8", errors="replace")
        i = 0
        while i < len(raw):
            while i < len(raw) and raw[i] in " \r\n\t,":
                i += 1
            if i >= len(raw):
                break
            try:
                obj, i = dec.raw_decode(raw, i)
            except json.JSONDecodeError:
                # Not JSON: treat the rest as one plain markdown result.
                yield {"status": "success", "content": raw[i:]}
                break
            yield obj


def text_of(obj):
    if isinstance(obj, str):
        return obj, None
    if not isinstance(obj, dict):
        return "", "unexpected result type"
    status = str(obj.get("status", "success")).lower()
    c = obj.get("content", obj)
    if isinstance(c, dict):
        for k in ("markdown", "content", "text", "body"):
            if isinstance(c.get(k), str):
                return c[k], None
        return json.dumps(c, indent=1), None
    if status not in ("success", "ok") and not c:
        return "", f"read failed: {json.dumps(obj)[:300]}"
    return c if isinstance(c, str) else json.dumps(c), None


def load_seeds(path):
    seeds = {}
    if path and Path(path).exists():
        with open(path, encoding="utf-8") as f:
            for row in csv.DictReader(f, delimiter="\t"):
                seeds[row["id"]] = row
    return seeds


def render(doc_id, body, kind, project, depth, found_from, hint):
    raw = CHORUS_DELIM.sub("", body).strip()
    lines = raw.splitlines()
    title = ""
    for idx, ln in enumerate(lines):
        if ln.startswith("# "):
            title = ln[2:].strip()
            lines = lines[:idx] + lines[idx + 1:]
            break
    if not title:
        title = hint or next((ln.strip("#* ").strip() for ln in lines if ln.strip()), doc_id)
    content = "\n".join(lines).strip()
    words = len(re.findall(r"\w+", content))
    outline = [ln for ln in lines if re.match(r"^#{2,3} ", ln)]
    outline = ["  " * (len(ln.split(" ")[0]) - 2) + "- " + ln.split(" ", 1)[1].replace("*", "").strip()
               for ln in outline]
    stated = []
    for ln in lines[:60]:
        m = META_HINT.match(ln)
        if m and len(ln) < 300:
            stated.append(ln.strip().strip("|").strip())
    links = find_links(raw, self_id=doc_id)
    kind_label = "Quip document" if kind == "quip" else "Chorus document"
    out = [f"# {title}", "", "| Field | Value |", "|---|---|",
           f"| Type | {kind_label} |", f"| ID | {doc_id} |", f"| Project | {project} |",
           f"| Words | {words} |", f"| Depth | {depth} |", f"| Found from | {found_from} |", ""]
    if stated:
        out += ["**Doc details as stated in the doc:**", ""] + [f"- {s.replace('|', ' / ')}" for s in stated[:8]] + [""]
    if outline:
        out += ["## Outline", ""] + outline + [""]
    out += ["## Content", "", content or "_Empty document._", "", "## Links found", ""]
    out += links_table(links) + [""]
    return title, words, sanitize("\n".join(out)), links


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--out", required=True)
    ap.add_argument("--ids", required=True, help="comma-separated doc IDs in input order")
    ap.add_argument("--kind", default="quip", choices=["quip", "chorus"])
    ap.add_argument("--seeds", default="")
    ap.add_argument("--project", default="")
    ap.add_argument("--depth", default="0")
    ap.add_argument("--found-from", default="seed list")
    ap.add_argument("files", nargs="+")
    args = ap.parse_args()
    ids = [x.strip() for x in args.ids.split(",") if x.strip()]
    seeds = load_seeds(args.seeds)
    outdir = Path(args.out)
    outdir.mkdir(parents=True, exist_ok=True)
    objs = list(load_objects(args.files))
    if len(objs) != len(ids):
        print(json.dumps({"error": f"{len(objs)} results but {len(ids)} ids; check the input order"}))
    for doc_id, obj in zip(ids, objs):
        body, err = text_of(obj)
        if err or not body.strip():
            print(json.dumps({"id": doc_id, "error": err or "empty result"}))
            continue
        s = seeds.get(doc_id, {})
        title, words, md, links = render(doc_id, body, args.kind, s.get("project") or args.project,
                                         s.get("depth") or args.depth, s.get("found_from") or args.found_from,
                                         s.get("hint", ""))
        path = outdir / f"{args.kind}-{doc_id}.md"
        path.write_text(md, encoding="utf-8")
        print(json.dumps({"id": doc_id, "file": str(path), "title": title, "words": words, "links": links}))


if __name__ == "__main__":
    main()
