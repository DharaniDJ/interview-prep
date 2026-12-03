# Amazon metadata (internal only)

Saved copies of the Amazon CRs, Quip and Chorus docs, and code packages behind the interview-prep files.
Every Amazon URL is replaced with a plain label, so IDs and names stay but no links do.

| Link to | Saved as |
|---|---|
| A code review | `CR-309931708` |
| A Quip doc | `[Quip doc lUZ4AWbZuZ1P: Federated KB LLD]` |
| A file in a code package | `[package Foo, file lib/a.ts]` |
| A wiki page | `[wiki: Team / Page]` |

**Confidential.** This is Amazon internal data. Keep it on this laptop and use it only with Amazon-approved tools.

## Files

| File | What it holds |
|---|---|
| `00-index.md` | Every saved item, one table per kind |
| `01-fetch-spec.md` | What is fetched for each kind, the limits, and how links are followed. Edit it to change what is fetched |
| `02-seeds.tsv` | The starting list (from the prep docs and the memory index). Add rows to fetch more |
| `03-not-fetched.md` | Linked items that were not saved, and why |
| `crs/` | One file per CR |
| `docs/` | One file per Quip or Chorus doc |
| `packages/` | One file per code package |
| `_tools/` | Converters, the URL scrubber and the index builder |

## Commands

Run these from this folder.

```
python3 _tools/sanitize_urls.py --check .    # list any Amazon URL left; prints OK when none
python3 _tools/sanitize_urls.py crs docs packages   # scrub files in place
python3 _tools/build_index.py                # rebuild 00-index.md and 03-not-fetched.md
```
