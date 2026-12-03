#!/usr/bin/env python3
"""Lint clean project metadata for internal names, IDs, people, tags and code identifiers.

Usage: python3 lint_metadata.py --line <line> PATH...
       python3 lint_metadata.py --line <line> --camel PATH...
Lines: fedkb ragas dbrd (Amazon rules on), rheem-a rheem-b mewt infor-a..infor-d.
Stamp: add --coverage MAP --stamp OUT [--require F] [--review F --response F] [--extra F].
Output: "path:line: RULE: text", counts by rule and file, then "N violations".
Exit 1 when N > 0.
"""
import argparse
import datetime
import hashlib
import re
import sys
from collections import Counter
from pathlib import Path
from urllib.parse import urlparse

TOOLS = Path(__file__).resolve().parent
WORK = TOOLS.parent
LINES = ["fedkb", "ragas", "dbrd", "rheem-a", "rheem-b", "mewt", "infor-a", "infor-b", "infor-c", "infor-d"]
AMAZON_LINES = {"fedkb", "ragas", "dbrd"}

# ---- URL host logic (copied from sanitize_urls.py) ----
SUFFIX = (r"(?:amazon\.com|amazon\.dev|a2z\.com|aws\.dev|amazonaws\.com|amazon\.work|"
          r"aws-border\.com|aws-border\.cn)")
URL_CHARS = r"[^\s<>()\[\]\"'`|]"
SCHEME_URL = re.compile(r"https?://" + URL_CHARS + "+", re.I)
BARE_URL = re.compile(r"(?<![@\w./-])(?:(?:[a-z0-9-]+\.)+" + SUFFIX + r"|quip-amazon\.com)"
                      r"(?::\d+)?(?:/" + URL_CHARS + "*)?", re.I)
PUBLIC_HOSTS = {"docs.aws.amazon.com", "aws.amazon.com"}


def is_amazon_host(host):
    host = (host or "").lower().rstrip(".")
    if host == "quip-amazon.com" or host.endswith(".quip-amazon.com"):
        return True
    return bool(re.fullmatch(r"(?:[a-z0-9-]+\.)*" + SUFFIX, host))


def url_host(url):
    return (urlparse(url if "://" in url else "https://" + url).hostname or "").lower()


def is_internal_url(url):
    host = url_host(url)
    return is_amazon_host(host) and host not in PUBLIC_HOSTS


# ---- word lists ----
PERSON_ALIASES = ("vibhuvt nitsekar sindhugi aronlin hankaizy sawdan dbalam jianyume "
                  "jinzhaof bisib rushinal siyizhan saichinu khshort nvchinta").split()
PERSON_NAMES = ["Vaibhav", "Tyagi", "Nitish", "Sekar", "Sindhu", "Gummadi", "Jane", "Jiang",
                "Aaron", "Hankai", "Xing", "Daniel", "Kyle", "Rushikesh", "Nalla", "Prashant",
                "Brahme", "Phyllis", "Deepika", "Rainy", "Siyi", "Sai", "Bisi", "Derrick",
                "Dharini", "Dharani", "Chinta", "Michelle"]
TERMS = ["Digital Central", "DigitalCentral", "Digital Acceleration", "ClientX",
         "Launch Acceleration", "LaunchAcceleration", "LADMS", "Feature Hub", "FeatureHub",
         "Console Registry", "ACS", "ORCA", "PDL", "Meridian", "Coral", "Brazil", "Apollo",
         "Hydra", "Weblab", "weblab", "NeoWeblab", "Bindle", "bindle", "BRASS", "AAA", "SIM",
         "SIM-T", "CTI", "Isengard", "Midway", "Mons", "Quip", "Chorus", "CRUX", "Kingpin",
         "Taskei", "Phonetool", "Mirage", "ToD", "Harmony", "Carnaval", "Superstar", "Coverlay",
         "AutoSDE", "GoodCop", "Change Guardian", "Code Browser", "SWAYAM", "DAIS", "FRK",
         "Eywa", "YMS", "DBPS", "Samurai", "Bishop", "Paved Road", "MCM", "ECD", "DC", "DA",
         "LA", "FH", "EP"]
# multi-word phrases match case-insensitively; single words stay case-sensitive
TERMS_CI = [t for t in TERMS if " " in t] + ["version set", "dev desktop", "cloud desktop"]
TERMS = [t for t in TERMS if " " not in t]
OWNER = ["who did what", "my part", "your part", "your role", "the user",
         "portion of contribution", "my contribution", "your contribution",
         "i built", "i owned", "i wrote"]
PATH_EXT = "ts|tsx|js|jsx|java|py|kt|kts|smithy|pdl|gradle|json|yaml|yml|sh|txt|xml|properties"


def word_re(words, flags=0):
    """Whole-word match: not glued to letters, digits or underscore on either side."""
    alt = "|".join(re.escape(w) for w in sorted(words, key=len, reverse=True))
    return re.compile(r"(?<![A-Za-z0-9_])(?:" + alt + r")(?![A-Za-z0-9_])", flags)


RE_CR = re.compile(r"(?<![A-Za-z0-9])CR-?\d{5,}")
RE_CR_WORD = re.compile(r"(?<![A-Za-z0-9_-])CRs?(?![A-Za-z0-9_-])")
RE_ACCOUNT = re.compile(r"(?<!\d)\d{12}(?!\d)")
RE_TAG = re.compile(
    r"\[you said\]|\[prep\]|\[public\]|"
    r"\[\s*(?:confirm|guess|inferred|important|made up|verified|aws-prep)[^\]]*\]|"
    r"\(made up\)|verified in code|not verified", re.I)
RE_OWNER = word_re(OWNER, re.I)
RE_PERSON_ALIAS = word_re(PERSON_ALIASES, re.I)
RE_PERSON_NAME = word_re(PERSON_NAMES)
RE_TERM = word_re(TERMS)
RE_TERM_CI = word_re(TERMS_CI, re.I)
RE_IDLIKE = [
    re.compile(r"(?<![A-Za-z0-9])(?=[A-Z0-9]{10}(?![A-Za-z0-9]))(?=[A-Z0-9]*\d)(?=[A-Z0-9]*[A-Z])[A-Z0-9]{10}"),
    re.compile(r"(?<![A-Za-z0-9_])[A-Z][A-Z_]*_\d{5,}(?![A-Za-z0-9_])"),
    re.compile(r"(?<![A-Za-z0-9])(?=[0-9a-f]{7,40}(?![A-Za-z0-9]))(?=[0-9a-f]*\d)(?=[0-9a-f]*[a-f])[0-9a-f]{7,40}"),
]
RE_PATH = re.compile(r"(?<![A-Za-z0-9_])[\w./~-]*[\w-]\.(?:" + PATH_EXT + r")(?![A-Za-z0-9_])", re.I)
RE_TOKEN = re.compile(r"[A-Za-z][A-Za-z0-9_]*")
FENCE = re.compile(r"^\s*(```|~~~)")


def is_ident(tok):
    """Return the kind of identifier, or None."""
    if re.fullmatch(r"[a-z][a-z0-9]*[A-Z][A-Za-z0-9]*", tok):
        return "camelCase"
    if re.fullmatch(r"(?:[A-Z][a-z0-9]+){2,}", tok):
        return "PascalCase"
    if re.fullmatch(r"[a-z][a-z0-9]*(?:_[a-z0-9]+)+", tok):
        return "snake_case"
    if re.fullmatch(r"[A-Z][A-Z0-9]*(?:_[A-Z0-9]+)+", tok):
        return "UPPER_SNAKE"
    return None


def read_list(path):
    items = []
    if path.is_file():
        for raw in path.read_text(encoding="utf-8", errors="replace").splitlines():
            s = raw.split("#", 1)[0].strip() if not raw.strip().startswith("re:") else raw.strip()
            if s:
                items.append(s)
    return items


def load_config(line, extra_files=()):
    allow = set(read_list(TOOLS / "allow-terms-base.txt")) | set(read_list(WORK / line / "allow-terms.txt"))
    entries = read_list(WORK / line / "extra-terms.txt")
    for f in extra_files:
        entries += read_list(Path(f))
    ci_words, cs_words, extra_res = [], [], []
    for e in entries:
        if e.startswith("re:"):
            try:
                extra_res.append(re.compile(e[3:].strip()))
            except re.error as err:
                print(f"warning: bad regex in extra-terms: {e} ({err})", file=sys.stderr)
        elif e.startswith("cs:"):
            cs_words.append(e[3:].strip())
        else:
            ci_words.append(e)
    extra_word_res = []
    if ci_words:
        extra_word_res.append(word_re(ci_words, re.I))
    if cs_words:
        extra_word_res.append(word_re(cs_words))
    return allow, extra_word_res, extra_res


def url_spans(text):
    """(start, end, internal?) for every URL in a line."""
    spans, taken = [], []
    for m in list(SCHEME_URL.finditer(text)) + list(BARE_URL.finditer(text)):
        if any(s <= m.start() < e for s, e, _ in taken):
            continue
        url = m.group(0).rstrip(".,;:!?")
        end = m.start() + len(url)
        taken.append((m.start(), end, None))
        spans.append((m.start(), end, is_internal_url(url), url))
    return spans


def mask(text, spans):
    """Blank out the given spans so other rules do not look inside them."""
    out = list(text)
    for s, e, *_ in spans:
        out[s:e] = " " * (e - s)
    return "".join(out)


def lint_line(text, amazon, allow, extra_word_res, extra_res, tokens):
    """Yield (rule, matched) for one line. Fill tokens with IDENT candidates."""
    found = []
    spans = url_spans(text)
    for _, _, internal, url in spans:
        if internal:
            found.append(("URL", url))
    # public URLs are skipped for every other rule; internal ones are already reported
    body = mask(text, spans)

    def add(rule, regex):
        for m in regex.finditer(body):
            found.append((rule, m.group(0)))

    add("CR", RE_CR)
    if amazon:
        add("CR", RE_CR_WORD)
    add("ACCOUNT", RE_ACCOUNT)
    add("TAG", RE_TAG)
    add("OWNER", RE_OWNER)
    add("PERSON", RE_PERSON_ALIAS)
    add("PERSON", RE_PERSON_NAME)
    if amazon:
        add("TERM", RE_TERM)
        add("TERM", RE_TERM_CI)
    for rx in extra_word_res + extra_res:
        add("EXTRA", rx)
    for rx in RE_IDLIKE:
        add("IDLIKE", rx)
    add("PATH", RE_PATH)

    path_spans = [m.span() for m in RE_PATH.finditer(body)]
    for m in RE_TOKEN.finditer(body):
        tok = m.group(0)
        kind = is_ident(tok)
        if not kind:
            continue
        # a token inside a file path is already a PATH finding
        if any(s <= m.start() and m.end() <= e for s, e in path_spans):
            continue
        status = "allowed" if tok in allow else "flagged"
        tokens[tok] += 1
        tokens_status[tok] = status
        if status == "flagged":
            found.append(("IDENT", tok))
    return found


tokens_status = {}


def collect_files(paths):
    files = []
    for p in paths:
        p = Path(p)
        if p.is_dir():
            files += sorted(p.rglob("*.md"))
        elif p.is_file():
            files.append(p)
        else:
            print(f"warning: no such path: {p}", file=sys.stderr)
    return files


def check_coverage(path):
    """Return a list of failure messages for a coverage map."""
    p = Path(path)
    if not p.is_file():
        return [f"coverage map missing: {p}"]
    rows, header_seen = [], False
    for raw in p.read_text(encoding="utf-8", errors="replace").splitlines():
        t = raw.strip()
        if not t.startswith("|"):
            header_seen = False  # a new table starts after any non-table line
            continue
        cells = [c.strip() for c in t.strip("|").split("|")]
        if all(re.fullmatch(r":?-{2,}:?", c) for c in cells if c) and any(cells):
            header_seen = True  # separator row; the next rows are data
            continue
        if header_seen:
            rows.append(cells)
        # the line before the separator is the header; it is skipped by header_seen
    fails = []
    if not rows:
        return [f"coverage map has no data rows: {p}"]
    for i, cells in enumerate(rows, 1):
        status = cells[-1].lower() if cells else ""
        if not status.startswith(("covered", "skipped", "differs")):
            fails.append(f"coverage row {i} has bad status: {cells[-1] if cells else ''!r}")
    return fails


def table_ids(path, first_col_only=True):
    """Map ID -> status text from the first column of every table row in a file."""
    ids = {}
    for raw in Path(path).read_text(encoding="utf-8", errors="replace").splitlines():
        t = raw.strip()
        if not t.startswith("|"):
            continue
        cells = [c.strip() for c in t.strip("|").split("|")]
        if cells and re.fullmatch(r"R\d+-\d{2,}", cells[0]):
            ids[cells[0]] = cells
    return ids


def check_review(review, response):
    for f in (review, response):
        if not Path(f).is_file():
            return [f"file missing: {f}"]
    rv, rs = table_ids(review), table_ids(response)
    fails = []
    for rid in rv:
        cells = rs.get(rid)
        # the status is the last cell of the response row
        if cells is None:
            fails.append(f"review ID {rid} has no row in the response")
        elif not cells[-1].lower().startswith(("resolved", "not recorded", "disagree")):
            fails.append(f"review ID {rid} has bad status in the response: {cells[-1]!r}")
    return fails


def write_stamp(out, line, files, checks):
    rows = []
    for f in files:
        data = Path(f).read_bytes()
        rows.append(f"{f}\t{len(data)}\t{hashlib.sha256(data).hexdigest()}")
    now = datetime.datetime.now().astimezone().isoformat(timespec="seconds")
    body = [f"stamp: {now}", f"line: {line}", "checks passed: " + ", ".join(checks), "files (path, bytes, sha256):"] + rows
    Path(out).write_text("\n".join(body) + "\n", encoding="utf-8")


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--line", required=True, choices=LINES)
    ap.add_argument("--camel", action="store_true", help="list every token the IDENT rule looks at")
    ap.add_argument("--coverage", metavar="MAP")
    ap.add_argument("--stamp", metavar="OUT")
    ap.add_argument("--require", action="append", default=[], metavar="FILE")
    ap.add_argument("--review", metavar="FILE")
    ap.add_argument("--response", metavar="FILE")
    ap.add_argument("--extra", action="append", default=[], metavar="FILE")
    ap.add_argument("paths", nargs="+")
    args = ap.parse_args()

    amazon = args.line in AMAZON_LINES
    allow, extra_word_res, extra_res = load_config(args.line, args.extra)
    tokens = Counter()
    by_rule, by_file, findings = Counter(), Counter(), []

    files = collect_files(args.paths)
    for f in files:
        for n, text in enumerate(f.read_text(encoding="utf-8", errors="replace").splitlines(), 1):
            for rule, matched in lint_line(text, amazon, allow, extra_word_res, extra_res, tokens):
                findings.append(f"{f}:{n}: {rule}: {matched}")
                by_rule[rule] += 1
                by_file[str(f)] += 1

    if args.camel:
        for tok, count in sorted(tokens.items(), key=lambda kv: (-kv[1], kv[0])):
            print(f"{tok}\t{count}\t{tokens_status[tok]}")
        return 0

    for line in findings:
        print(line)
    total = sum(by_rule.values())
    if total:
        print("\nCounts by rule:")
        for rule, c in sorted(by_rule.items()):
            print(f"  {rule}: {c}")
        print("Counts by file:")
        for fn, c in sorted(by_file.items()):
            print(f"  {fn}: {c}")
    print(f"{total} violations")
    if not args.stamp:
        return 1 if total else 0
    fails = [] if total == 0 else [f"lint found {total} violations"]
    checks = ["lint 0 violations"] if total == 0 else []
    if not args.coverage:
        fails.append("--coverage is required with --stamp")
    else:
        cf = check_coverage(args.coverage)
        fails += cf
        if not cf:
            checks.append("coverage map complete")
    for r in args.require:
        rp = Path(r)
        if not rp.is_file() or rp.stat().st_size == 0:
            fails.append(f"required file missing or empty: {r}")
        else:
            checks.append(f"required file present: {rp.name}")
    if args.review or args.response:
        if not (args.review and args.response):
            fails.append("--review and --response must be given together")
        else:
            rf = check_review(args.review, args.response)
            fails += rf
            if not rf:
                checks.append("every review ID has a response status")
    if fails:
        for m in fails:
            print(f"STAMP BLOCKED: {m}")
        out = Path(args.stamp)
        if out.exists():
            out.unlink()
        return 1
    write_stamp(args.stamp, args.line, files, checks)
    print(f"stamp written: {args.stamp}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
