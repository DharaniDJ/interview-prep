#!/usr/bin/env python3
"""Copy each Amazon project's CRs, docs and packages from _store into its project folder,
and write the project index files plus the top-level README and index.

Usage: build_projects.py
Copies overwrite; nothing is deleted. Edit items in _store, then run this again.
"""
import re
import shutil
from datetime import date
from pathlib import Path

STORE = Path(__file__).resolve().parent.parent
AMAZON = STORE.parent
EXP = AMAZON.parent
PROJECTS = [("Federated KB", "federated-kb", "Federated KB / self-service portal"),
            ("RAGAS gate", "ragas-evaluation", "RAGAS evaluation gate"),
            ("Dynamic BRD", "dynamic-brd", "Dynamic BRD (LA BRD rendering + Feature Hub dynamic feature configuration)")]
OTHERS = [("rheem", "Rheem"), ("mewt", "SuperPe (previously MEWT)"), ("infor", "Infor")]
PROJ_RE = re.compile(r"^\| Project \| (.*?) \|$", re.M)


def field(text, name):
    m = re.search(r"^\| " + re.escape(name) + r" \| (.*?) \|$", text, re.M)
    return m.group(1).strip() if m else ""


def first_summary(text):
    m = re.search(r"^## Summary\n\n- (.+)$", text, re.M)
    return m.group(1).strip() if m else ""


def cell(s, n=110):
    s = (s or "").replace("|", "/").strip()
    return s if len(s) <= n else s[:n - 1] + "…"


def items_for(name):
    out = {"crs": [], "docs": [], "packages": []}
    for kind in out:
        for f in sorted((STORE / kind).glob("*.md")):
            t = f.read_text(encoding="utf-8", errors="replace")
            m = PROJ_RE.search(t)
            if m and name in m.group(1):
                out[kind].append((f, t))
    return out


def present(folder, names):
    return [n for n in names if (folder / n).exists()]


def main():
    today = date.today().isoformat()
    top_rows, counts = [], {}
    for name, slug, label in PROJECTS:
        pdir = AMAZON / slug
        items = items_for(name)
        for kind, lst in items.items():
            (pdir / kind).mkdir(parents=True, exist_ok=True)
            for f, _ in lst:
                shutil.copy2(f, pdir / kind / f.name)
        counts[slug] = {k: len(v) for k, v in items.items()}
        main_files = present(pdir, ["00-overview.md", "01-flows.md", "02-session-facts.md"])
        lines = [f"# {label}: index", "",
                 f"Built {today}. {len(items['crs'])} CRs, {len(items['docs'])} docs, "
                 f"{len(items['packages'])} packages (copied from `../_store`).", "",
                 "## Start here", "", "| File | What it holds |", "|---|---|",
                 "| `00-overview.md` | What it is, architecture, data model, APIs, numbers, decisions, who did what |",
                 "| `01-flows.md` | Every end-to-end flow, step by step, with packages, files and functions |",
                 "| `02-session-facts.md` | What you confirmed or corrected in chats, and open questions |", ""]
        missing = [x for x in ["00-overview.md", "01-flows.md", "02-session-facts.md"] if x not in main_files]
        if missing:
            lines += [f"Not written yet: {', '.join(missing)}.", ""]
        lines += ["## CRs", "", "| CR | Title | Author | Status | Depth | What it does | File |",
                  "|---|---|---|---|---|---|---|"]
        for f, t in items["crs"]:
            title = t.splitlines()[0][2:].partition(": ")[2]
            lines.append(f"| {f.stem} | {cell(title, 80)} | {field(t, 'Author')} | {field(t, 'Status')} | "
                         f"{field(t, 'Depth')} | {cell(first_summary(t))} | `crs/{f.name}` |")
        lines += ["", "## Docs", "", "| ID | Title | Words | Depth | File |", "|---|---|---|---|---|"]
        for f, t in items["docs"]:
            lines.append(f"| {field(t, 'ID')} | {cell(t.splitlines()[0][2:], 90)} | {field(t, 'Words')} | "
                         f"{field(t, 'Depth')} | `docs/{f.name}` |")
        lines += ["", "## Packages", "", "| Package | What it is | Depth | File |", "|---|---|---|---|"]
        for f, t in items["packages"]:
            lines.append(f"| {f.stem} | {cell(field(t, 'What it is'))} | {field(t, 'Depth')} | `packages/{f.name}` |")
        (pdir / "index.md").write_text("\n".join(lines) + "\n", encoding="utf-8")
        top_rows.append(f"| Amazon | {label} | `amazon/{slug}/` | {len(items['crs'])} CRs, {len(items['docs'])} docs, "
                        f"{len(items['packages'])} packages | {', '.join(main_files) or 'none yet'} |")

    for slug, label in OTHERS:
        files = sorted(p.name for p in (EXP / slug).glob("*.md")) if (EXP / slug).exists() else []
        top_rows.append(f"| {label} | All projects | `{slug}/` | chats and prep files | {', '.join(files) or 'none yet'} |")

    store_counts = {k: len(list((STORE / k).glob('*.md'))) for k in ("crs", "docs", "packages")}
    amazon_readme = [
        "# Amazon (Digital Acceleration, ClientX team)", "",
        "Three projects, each in its own folder. Each folder has its own copies of the CRs, docs and packages it uses.",
        "`_store/` holds the master copies, the tools, the seed list and the list of links not fetched.", "",
        "| Folder | Project | Items |", "|---|---|---|"]
    for name, slug, label in PROJECTS:
        c = counts[slug]
        amazon_readme.append(f"| `{slug}/` | {label} | {c['crs']} CRs, {c['docs']} docs, {c['packages']} packages |")
    amazon_readme += ["", f"`_store/` totals: {store_counts['crs']} CRs, {store_counts['docs']} docs, "
                      f"{store_counts['packages']} packages. An item used by two projects is copied into both.", "",
                      "Confidential: Amazon internal data. Keep it on this laptop; use only Amazon-approved tools.", ""]
    (AMAZON / "README.md").write_text("\n".join(amazon_readme), encoding="utf-8")

    top = ["# Experience metadata", "",
           f"Built {today}. One folder per job. No Amazon URLs anywhere: links are replaced by IDs and names.", "",
           "| Company | Project | Folder | Sources | Main files |", "|---|---|---|---|---|"] + top_rows + [
           "", "## Labels used outside Amazon", "",
           "| Label | Meaning |", "|---|---|",
           "| [you said] | You stated or confirmed it in a chat |",
           "| [prep] | From the prep docs only. It may be invented or inferred, and is not confirmed |",
           "| [public] | From a public doc, listed in that folder's `03-sources.md` |", "",
           "## Commands (run in `amazon/_store/`)", "", "```",
           "python3 _tools/sanitize_urls.py --check ../..   # list any Amazon URL left in the whole tree",
           "python3 _tools/build_index.py                   # rebuild _store/00-index.md and 03-not-fetched.md",
           "python3 _tools/build_projects.py                # recopy items into the project folders, rebuild indexes",
           "```", "",
           "Confidential: the Amazon folders hold Amazon internal data. Keep them on this laptop.", ""]
    (EXP / "README.md").write_text("\n".join(top), encoding="utf-8")
    print({slug: counts[slug] for _, slug, _ in PROJECTS}, store_counts)


if __name__ == "__main__":
    main()
