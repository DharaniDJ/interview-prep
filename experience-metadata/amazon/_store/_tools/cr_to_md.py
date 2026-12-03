#!/usr/bin/env python3
"""Turn saved CR page results into one markdown file per CR, with no Amazon URLs.

Input: one or more files holding the result of ReadInternalWebsites on
  https://code.amazon.com/reviews/CR-XXXX?include-all-comments=true&diffConfig=all
(several CRs per call are fine; results are newline-separated JSON objects).

Usage:
  cr_to_md.py --out DIR --project NAME --depth N --found-from TEXT FILE...
Prints one JSON line per CR: id, file, title, status, author, links found.
"""
import argparse
import json
import re
import sys
from datetime import datetime, timezone
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from sanitize_urls import sanitize  # noqa: E402
from links import find_links, links_table  # noqa: E402

LOCK_FILES = re.compile(r"(package-lock\.json|yarn\.lock|pnpm-lock\.yaml|\.lock|\.snap|\.min\.js|"
                        r"\.min\.css|\.map)$")
KNOWN_BOTS = {"CoverlayWorker", "ChangeGuardianCodeAnalyzer", "MergeService", "AutoSDE",
              "CRUXRulesEngine", "BrazilBuildAnalyzer"}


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
            obj, i = dec.raw_decode(raw, i)
            yield obj


def day(ts):
    if ts is None or ts == "":
        return ""
    if isinstance(ts, (int, float)):
        return datetime.fromtimestamp(ts, tz=timezone.utc).strftime("%Y-%m-%d")
    return str(ts)[:10]


def is_bot(author):
    return author in KNOWN_BOTS or author != author.lower() or not author


def where(location):
    if not location or location.endswith("TOP") or ":TOP:" in location or location == "TOP":
        return "general"
    parts = location.split(":")
    if len(parts) >= 3:
        nums = []
        for n in parts[3:7]:
            if n and n not in nums:
                nums.append(n)
        lines = "-".join(nums[:2]) if nums else ""
        return f"{parts[2]}" + (f" line {lines}" if lines else "")
    return location


def counts(diff):
    add = sum(1 for ln in diff.splitlines() if ln.startswith("+") and not ln.startswith("+++"))
    rem = sum(1 for ln in diff.splitlines() if ln.startswith("-") and not ln.startswith("---"))
    return add, rem


def first_line(text):
    for ln in (text or "").splitlines():
        ln = ln.strip().strip("#").strip()
        if ln:
            return ln[:200]
    return ""


def render(c, args):
    rs = c.get("revisionSummary", {})
    det = c.get("revisionDetails", {})
    rev = det.get("revision", {}).get("cr_revision", {})
    cr = c.get("crId") or rs.get("id", {}).get("review_revision_id", {}).get("cr", "CR-unknown")
    title = rs.get("summary") or rev.get("summary") or ""
    author = (rs.get("author", {}).get("entity_id", {}) or {}).get("id", "")
    status = rs.get("status", "")
    merge_dags = c.get("mergeDags") or {}
    comments = c.get("allComments") or []
    merged_at = ""
    for cm in comments:
        if cm.get("author") == "MergeService" and "Merge succeeded" in (cm.get("content") or ""):
            merged_at = day(cm.get("created_at"))

    pkgs = []
    for p in rev.get("packages") or []:
        name = p if isinstance(p, str) else (p.get("name") or (p.get("package") or {}).get("name"))
        if name and name not in pkgs:
            pkgs.append(name)
    for k in merge_dags:
        if k not in pkgs:
            pkgs.append(k)
    pkg_diffs = c.get("packageDiffs") or {}
    for k in pkg_diffs:
        if k not in pkgs:
            pkgs.append(k)

    approvals, rules = [], []
    for a in (det.get("approval_map") or {}).values():
        if a.get("type") == "SNS":
            continue
        names = [x.get("id") for x in a.get("approvers") or [] if x.get("id")]
        approvals += [n for n in names if n not in approvals]
        rules.append(f"{a.get('type')} {a.get('id')}: {a.get('granted', 0)}/{a.get('required', 0)} granted")
    reviewers = []
    for r in rev.get("reviewers") or []:
        r = r.get("interested_entity", r) if isinstance(r, dict) else {}
        if r.get("type") != "SNS" and r.get("id"):
            reviewers.append(f"{r.get('id')} ({str(r.get('type', '')).lower()})")
    analyzers = [f"{a.get('partner_id')}: {a.get('status')}" for a in det.get("analyzers") or []]

    commits = []
    for pkg, dag in merge_dags.items():
        dag_commits = (dag or {}).get("commits") or []
        # Merge DAGs can include the base commit; keep only commits that name this CR when any do.
        own = [cm for cm in dag_commits if re.search(re.escape(cr) + r"\b", cm.get("body") or "")]
        for cm in own or dag_commits:
            alias = (cm.get("author_email") or "").split("@")[0]
            commits.append(f"{pkg} {cm.get('sha1', '')[:8]} ({day(cm.get('author_date'))}, {alias}): "
                           f"{cm.get('subject', '')}")

    out = [f"# {cr}: {title}", "", "| Field | Value |", "|---|---|",
           f"| Project | {args.project} |", f"| Author | {author} |",
           f"| Status | {status}{' (merged)' if merge_dags or status == 'SHIPPED' else ''} |",
           f"| Latest revision | {c.get('latestRevision', rs.get('id', {}).get('review_revision_id', {}).get('revision', ''))} |",
           f"| Latest revision created | {day(rs.get('created_at'))} |",
           f"| Last updated | {day(rs.get('last_updated_at'))} |"]
    if merged_at:
        out.append(f"| Merged | {merged_at} |")
    out += [f"| Category | {rs.get('category') or rev.get('category') or ''} |",
            f"| Packages | {', '.join(pkgs)} |",
            f"| Approved by | {', '.join(approvals) or 'none recorded'} |",
            f"| Approval rules | {'; '.join(rules)} |",
            f"| Reviewers | {', '.join(reviewers)} |",
            f"| Analyzers | {'; '.join(analyzers)} |",
            f"| Depth | {args.depth} |", f"| Found from | {args.found_from} |", ""]
    if commits:
        out += ["## Merged commits", ""] + [f"- {x}" for x in commits] + [""]

    out += ["## Description", "", (rev.get("description") or "").strip() or "_No description._", ""]

    file_rows, diff_blocks, total = [], [], 0
    for pkg, files in pkg_diffs.items():
        for f in files or []:
            path, diff = f.get("filePath", ""), f.get("diff") or ""
            add, rem = counts(diff)
            file_rows.append(f"| {pkg} | {path} | {add} | {rem} |")
            if LOCK_FILES.search(path):
                diff_blocks.append(f"### {pkg} / {path} (+{add} -{rem})\n\n_Lock or generated file: diff not kept._\n")
                continue
            lines = diff.splitlines()
            keep = lines[:args.max_file_lines]
            if total >= args.max_total_lines:
                diff_blocks.append(f"### {pkg} / {path} (+{add} -{rem})\n\n_Diff not kept: total cap of "
                                   f"{args.max_total_lines} lines reached._\n")
                continue
            keep = keep[:max(0, args.max_total_lines - total)]
            total += len(keep)
            note = f"\n_{len(lines) - len(keep)} more diff lines not kept._\n" if len(keep) < len(lines) else ""
            body = "\n".join(keep).replace("```", "'''")
            diff_blocks.append(f"### {pkg} / {path} (+{add} -{rem})\n\n```diff\n{body}\n```\n{note}")
    out += ["## Files changed", "", "| Package | File | + | - |", "|---|---|---|---|"] + (file_rows or ["| - | - | - | - |"]) + [""]
    out += ["## Diffs", ""] + (diff_blocks or ["_No diff returned._", ""])

    people = [cm for cm in comments if not is_bot(cm.get("author", "")) or not where(cm.get("location", "")) == "general"]
    bots = [cm for cm in comments if cm not in people]
    out += ["## Review comments", ""]
    if not people:
        out += ["_No review comments from people._", ""]
    for cm in people:
        body = (cm.get("content") or "").strip()
        quoted = "\n".join("> " + ln if ln else ">" for ln in body.splitlines())
        flags = []
        if cm.get("fixed"):
            flags.append("marked fixed")
        if not cm.get("published", True):
            flags.append("draft")
        out += [f"**Rev {cm.get('revision')} · {cm.get('author')} · {where(cm.get('location', ''))} · "
                f"{day(cm.get('created_at'))}{' · ' + ', '.join(flags) if flags else ''}**", "", quoted, ""]
    if bots:
        out += ["## Bot comments (first line only)", ""]
        out += [f"- Rev {cm.get('revision')} · {cm.get('author')}: {first_line(cm.get('content'))}" for cm in bots]
        out.append("")

    raw_for_links = "\n".join([rev.get("description") or ""] + [cm.get("content") or "" for cm in people]
                              + [f.get("diff") or "" for fs in pkg_diffs.values() for f in fs or []])
    links = find_links(raw_for_links, self_id=cr)
    for p in pkgs:
        if p not in links["package"]:
            links["package"].append(p)
    out += ["## Links found", ""] + links_table(links) + [""]
    return cr, title, status, author, sanitize("\n".join(out)), links


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--out", required=True)
    ap.add_argument("--project", default="")
    ap.add_argument("--depth", default="0")
    ap.add_argument("--found-from", default="seed list")
    ap.add_argument("--seeds", default="", help="seed TSV; its project/depth/found_from win per CR")
    ap.add_argument("--max-file-lines", type=int, default=300)
    ap.add_argument("--max-total-lines", type=int, default=2000)
    ap.add_argument("files", nargs="+")
    args = ap.parse_args()
    seeds = {}
    if args.seeds and Path(args.seeds).exists():
        import csv
        with open(args.seeds, encoding="utf-8") as f:
            seeds = {r["id"]: r for r in csv.DictReader(f, delimiter="\t")}
    defaults = (args.project, args.depth, args.found_from)
    outdir = Path(args.out)
    outdir.mkdir(parents=True, exist_ok=True)
    for obj in load_objects(args.files):
        c = obj.get("content") if isinstance(obj, dict) else None
        if not isinstance(c, dict) or not (c.get("crId") or c.get("revisionSummary")):
            print(json.dumps({"error": "not a CR page result", "preview": json.dumps(obj)[:300]}))
            continue
        s = seeds.get(c.get("crId", ""), {})
        args.project = s.get("project") or defaults[0]
        args.depth = s.get("depth") or defaults[1]
        args.found_from = s.get("found_from") or defaults[2]
        cr, title, status, author, md, links = render(c, args)
        path = outdir / f"{cr}.md"
        path.write_text(md, encoding="utf-8")
        print(json.dumps({"id": cr, "file": str(path), "title": title, "status": status,
                          "author": author, "links": links}))


if __name__ == "__main__":
    main()
