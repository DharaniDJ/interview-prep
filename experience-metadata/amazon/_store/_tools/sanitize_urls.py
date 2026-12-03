#!/usr/bin/env python3
"""Replace Amazon-internal URLs with plain labels, or check that none are left.

Usage:
  sanitize_urls.py PATH...           rewrite .md/.txt files in place (dirs are walked)
  sanitize_urls.py --check PATH...   list leftover Amazon URLs; exit 1 if any
  sanitize_urls.py -                 rewrite stdin to stdout

Examples of rewrites:
  https://quip-amazon.com/lUZ4AWbZuZ1P/Federated-KB-LLD -> [Quip doc lUZ4AWbZuZ1P: Federated KB LLD]
  https://code.amazon.com/reviews/CR-309931708          -> CR-309931708
  code.amazon.com/packages/Foo/blobs/mainline/--/a/b.ts -> [package Foo, file a/b.ts]
  [Design doc](https://quip-amazon.com/abc123def456)    -> Design doc [Quip doc abc123def456]
"""
import re
import sys
from pathlib import Path
from urllib.parse import unquote, urlparse

SUFFIX = (r"(?:amazon\.com|amazon\.dev|a2z\.com|aws\.dev|amazonaws\.com|amazon\.work|"
          r"aws-border\.com|aws-border\.cn)")
URL_CHARS = r"[^\s<>()\[\]\"'`|]"
SCHEME_URL = re.compile(r"https?://" + URL_CHARS + "+", re.I)
BARE_URL = re.compile(r"(?<![@\w./-])(?:(?:[a-z0-9-]+\.)+" + SUFFIX + r"|quip-amazon\.com)"
                      r"(?::\d+)?(?:/" + URL_CHARS + "*)?")
MD_LINK = re.compile(r"(!?)\[([^\]\n]*)\]\(\s*<?(" + URL_CHARS + r"+?)>?(?:\s+\"[^\"]*\")?\s*\)")
REF_DEF = re.compile(r"^[ \t]*\[([^\]\n]+)\]:[ \t]*<?(\S+?)>?(?:[ \t]+\"[^\"]*\")?[ \t]*$", re.M)
REF_USE = re.compile(r"(!?)\[([^\]\n]*)\]\[([^\]\n]+)\]")
CODE_BROWSER_REL = re.compile(r"^/(packages|reviews|users|version-sets|gc|search|api)/")
TRAIL = ".,;:!?"


def is_amazon_host(host):
    host = (host or "").lower().rstrip(".")
    if host == "quip-amazon.com" or host.endswith(".quip-amazon.com"):
        return True
    return bool(re.fullmatch(r"(?:[a-z0-9-]+\.)*" + SUFFIX, host))


def is_amazon_url(url):
    if url.startswith("/") and CODE_BROWSER_REL.match(url):
        return True
    u = urlparse(url if "://" in url else "https://" + url)
    return is_amazon_host(u.hostname)


def label_for(url):
    """Plain-text label for an Amazon URL. Keeps IDs and names, drops the address."""
    if url.startswith("/"):
        url = "https://code.amazon.com" + url
    u = urlparse(url if "://" in url else "https://" + url)
    host = (u.hostname or "").lower()
    path = unquote(u.path or "")
    frag = unquote(u.fragment or "")
    parts = [p for p in path.split("/") if p]

    if host == "quip-amazon.com" or host.endswith(".quip-amazon.com"):
        if parts[:1] == ["blob"]:
            return "[image or file in Quip]"
        if parts and parts[0] not in ("search", "explore"):
            title = " ".join(parts[1:]).replace("-", " ").strip()
            return f"[Quip doc {parts[0]}" + (f": {title}]" if title else "]")
        return "[Quip page]"
    if "chorus" in host:
        if len(parts) >= 2 and parts[0] in ("doc", "docs", "d", "sheet", "canvas"):
            return f"[Chorus doc {parts[1]}]"
        return "[Chorus page]"
    if host == "code.amazon.com":
        if parts[:1] == ["reviews"] and len(parts) >= 2 and parts[1].upper().startswith("CR-"):
            rev = f" rev {parts[3]}" if len(parts) >= 4 and parts[2] == "revisions" else ""
            return f"{parts[1]}{rev}"
        if parts[:1] == ["packages"] and len(parts) >= 2:
            pkg = parts[1]
            if "--" in parts:
                fp = "/".join(parts[parts.index("--") + 1:])
                lines = f" {frag}" if frag else ""
                return f"[package {pkg}, file {fp}{lines}]"
            if len(parts) >= 4 and parts[2] == "commits":
                return f"[package {pkg}, commit {parts[3][:8]}]"
            return f"[package {pkg}]"
        if parts[:1] == ["users"] and len(parts) >= 2:
            return parts[1]
        if parts[:1] == ["version-sets"] and len(parts) >= 2:
            return f"[version set {'/'.join(parts[1:])}]"
        return "[code browser page]"
    if host.startswith("pipelines."):
        if len(parts) >= 2 and parts[0].startswith("pipelines"):
            return f"[pipeline {parts[1]}]"
        return "[pipelines page]"
    if host == "w.amazon.com":
        p = path
        for pre in ("/bin/view/", "/index.php/", "/bin/owner/"):
            if p.startswith(pre):
                p = p[len(pre):]
        p = p.strip("/").replace("/", " / ")
        return f"[wiki: {p}]" if p else "[wiki page]"
    if host in ("issues.amazon.com", "sim.amazon.com", "i.amazon.com"):
        return f"[SIM {parts[-1]}]" if parts else "[SIM]"
    if host == "t.corp.amazon.com":
        return f"[ticket {parts[0]}]" if parts and parts[0] != "issues" else "[ticket search]"
    if host == "taskei.amazon.dev":
        return f"[Taskei {parts[-1]}]" if parts else "[Taskei]"
    if host == "phonetool.amazon.com":
        return parts[-1] if parts else "[phonetool]"
    if host == "kingpin.amazon.com":
        m = re.search(r"items/(\d+)", url)
        return f"[Kingpin goal {m.group(1)}]" if m else "[Kingpin]"
    if host == "docs.aws.amazon.com":
        last = parts[-1].rsplit(".", 1)[0] if parts else ""
        return f"[AWS docs: {last}]" if last else "[AWS docs]"
    if host.endswith("amazonaws.com"):
        return f"[AWS endpoint {host[:-len('.amazonaws.com')]}]"
    if host == "tod.amazon.com":
        return f"[test run {parts[-1]}]" if parts else "[test run]"
    if "weblab" in host:
        return f"[weblab {parts[-1]}]" if parts else "[weblab page]"
    if host.endswith("digital-central.da.amazon.dev"):
        return f"[Digital Central {host.split('.')[0]} page {path or '/'}]"
    if host == "tiny.amazon.com":
        return "[short link removed]"
    if host == "broadcast.amazon.com":
        return "[internal video]"
    if host.startswith("bindles"):
        return "[bindles page]"
    if host.startswith("console.aws.amazon.com") or host.endswith("console.aws.amazon.com"):
        return "[AWS console page]"
    short = re.sub(r"\.?" + SUFFIX + r"$", "", host) or "site"
    return f"[internal link removed: {short}]"


def _split_trailing(url):
    tail = ""
    while url and url[-1] in TRAIL:
        tail = url[-1] + tail
        url = url[:-1]
    return url, tail


def _link_text_is_generic(text, url):
    t = text.strip().lower()
    return (not t or t in ("link", "here", "this", "doc", "url", "click here")
            or t == url.lower() or t.startswith("http") or BARE_URL.fullmatch(t) is not None)


def sanitize(text):
    # 1. Reference-style links: resolve uses, then drop the definition lines.
    refs = {m.group(1).strip().lower(): m.group(2) for m in REF_DEF.finditer(text)}
    if refs:
        def ref_use(m):
            url = refs.get(m.group(3).strip().lower())
            if url is None:
                return m.group(0)
            return f"{m.group(1)}[{m.group(2)}]({url})"
        text = REF_USE.sub(ref_use, text)
        text = REF_DEF.sub("", text)

    # 2. Inline markdown links and images.
    def md_link(m):
        bang, txt, url = m.group(1), m.group(2), m.group(3)
        if not is_amazon_url(url):
            return m.group(0)
        if bang:
            return f"[image: {txt.strip() or 'no caption'}]"
        lab = label_for(url)
        if _link_text_is_generic(txt, url) or txt.strip(" @") == lab or lab in txt:
            return lab if not txt.strip(" @") == lab else txt.strip(" @")
        return f"{txt} {lab}"
    text = MD_LINK.sub(md_link, text)

    # 3. Remaining scheme URLs, then scheme-less host/path forms.
    def scheme(m):
        url, tail = _split_trailing(m.group(0))
        return (label_for(url) if is_amazon_url(url) else url) + tail
    text = SCHEME_URL.sub(scheme, text)

    def bare(m):
        url, tail = _split_trailing(m.group(0))
        return label_for(url) + tail
    text = BARE_URL.sub(bare, text)

    # Collapse blank-line runs left by dropped reference definitions.
    return re.sub(r"\n{4,}", "\n\n\n", text)


def leftovers(text):
    found = []
    for i, line in enumerate(text.splitlines(), 1):
        for m in SCHEME_URL.finditer(line):
            if is_amazon_url(_split_trailing(m.group(0))[0]):
                found.append((i, m.group(0)))
        for m in BARE_URL.finditer(line):
            found.append((i, m.group(0)))
    return found


def iter_files(paths):
    for p in map(Path, paths):
        if p.is_dir():
            for f in sorted(p.rglob("*")):
                if f.is_file() and f.suffix in (".md", ".txt", ".tsv", ".json") and "_tools" not in f.parts:
                    yield f
        elif p.is_file():
            yield p


def main(argv):
    if argv[:1] == ["-"]:
        sys.stdout.write(sanitize(sys.stdin.read()))
        return 0
    check = argv[:1] == ["--check"]
    paths = argv[1:] if check else argv
    if not paths:
        print(__doc__)
        return 2
    bad = 0
    for f in iter_files(paths):
        text = f.read_text(encoding="utf-8", errors="replace")
        if check:
            for line, url in leftovers(text):
                print(f"{f}:{line}: {url}")
                bad += 1
        else:
            new = sanitize(text)
            if new != text:
                f.write_text(new, encoding="utf-8")
            for line, url in leftovers(new):
                print(f"LEFTOVER {f}:{line}: {url}")
                bad += 1
    if check:
        print(f"{bad} Amazon URL(s) found" if bad else "OK: no Amazon URLs")
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
