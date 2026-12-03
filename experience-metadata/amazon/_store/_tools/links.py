"""Find links to CRs, docs, packages and other items in raw text (before URLs are removed)."""
import re
from urllib.parse import unquote

PATTERNS = {
    "cr": re.compile(r"\b(CR-\d{6,})\b"),
    "quip": re.compile(r"quip-amazon\.com/(?!blob/|search|explore)([A-Za-z0-9]{11,12})(?![A-Za-z0-9])"),
    "chorus": re.compile(r"chorus[a-z0-9.-]*\.aws\.dev/(?:doc|docs|d|sheet)/([A-Za-z0-9_-]{8,})"),
    "package": re.compile(r"code\.amazon\.com/packages/([A-Za-z0-9_.-]+)"),
    "pipeline": re.compile(r"pipelines\.amazon\.(?:com|dev)/pipelines(?:-wip)?/([A-Za-z0-9_.-]+)"),
    "wiki": re.compile(r"w\.amazon\.com/(?:bin/view|index\.php)/([^\s)\]>\"'`|#?]+)"),
    "sim": re.compile(r"(?:issues|sim)\.amazon\.com/issues/([A-Za-z0-9-]+)"),
    "ticket": re.compile(r"t\.corp\.amazon\.com/(?!issues|create)([A-Za-z0-9-]+)"),
    "taskei": re.compile(r"taskei\.amazon\.dev/tasks/([A-Za-z0-9-]+)"),
    "kingpin": re.compile(r"kingpin\.amazon\.com/#/items/(\d+)"),
    "figma": re.compile(r"figma\.com/(?:file|design|board)/([A-Za-z0-9]+)"),
}
KIND_LABEL = {"cr": "CR", "quip": "Quip doc", "chorus": "Chorus doc", "package": "Package",
              "pipeline": "Pipeline", "wiki": "Wiki page", "sim": "SIM", "ticket": "Ticket",
              "taskei": "Taskei task", "kingpin": "Kingpin goal", "figma": "Figma file"}
GENERIC_WIKI = re.compile(r"^(BrazilBuildSystem|ChangeGuardian|CRUX|BuilderTools|GoodCop|Coverlay|NeoWeblab$)",
                          re.I)


def find_links(text, self_id=None):
    text = text or ""
    found = {k: [] for k in PATTERNS}
    for kind, rx in PATTERNS.items():
        for m in rx.finditer(text):
            val = unquote(m.group(1)).rstrip(".,;:")
            if kind == "wiki" and GENERIC_WIKI.match(val):
                continue
            if val == self_id or val in found[kind]:
                continue
            found[kind].append(val)
    return found


def links_table(links):
    rows = ["| Kind | ID or name |", "|---|---|"]
    for kind, vals in links.items():
        for v in vals:
            rows.append(f"| {KIND_LABEL.get(kind, kind)} | {v} |")
    return rows if len(rows) > 2 else ["_No links found._"]
