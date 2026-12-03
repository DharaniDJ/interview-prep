# Fetch spec

This file says what is fetched and saved for each kind of item. Change it, then ask for a re-run.

## 1. Where items come from

| Kind | Read with | Saved as |
|---|---|---|
| CR | Code review page, all revisions' comments, full diff | `crs/CR-<number>.md` |
| Quip doc | Quip page with comments | `docs/quip-<ID>.md` |
| Chorus doc | Chorus doc read plus doc metadata | `docs/chorus-<ID>.md` |
| Package | Code browser pages: repo info, permissions, releases, file tree, README, Config or package.json, commit log | `packages/<Name>.md` |

All reads are read-only. Nothing is edited, posted or commented anywhere.

## 2. What each file holds

**CR file**

| Section | Content | Limit |
|---|---|---|
| Header table | Project, author, status, revisions, dates, merge date, packages, approvers, approval rules, reviewers, analyzer results, depth, found from | none |
| Summary | 5-8 bullets: what changed, why, how, numbers, review outcome, result; plus a key facts table | written by reading the CR file |
| Merged commits | Package, short commit, date, author alias, subject | only commits that name this CR |
| Description | Full CR description | none |
| Files changed | Package, file, lines added, lines removed, one line on what changed | "(diff not fully kept)" when the saved diff was cut |
| Diffs | Unified diff per file | 300 lines per file, 2,000 per CR; lock and generated files skipped |
| Review comments | Every comment from people, all revisions: revision, author, file and line, date, full text | none |
| Bot comments | Bot name and first line | first line only |
| Links found | CRs, Quip and Chorus docs, packages, pipelines, wikis, SIMs, tickets, Taskei tasks | none |

**Doc file**

| Section | Content | Limit |
|---|---|---|
| Header table | Type, ID, project, word count, depth, found from | none |
| Doc details | Author, owner, date, status lines as stated in the doc | first 60 lines scanned |
| Outline | Level 2 and 3 headings | none |
| Content | Full doc text, tables kept, comment threads kept (quoted text, author, reply) | images become `[image: caption]` |
| Links found | Same kinds as for CRs | none |

**Package file**

| Section | Content | Limit |
|---|---|---|
| Header table | What it is, project, language and build, created, last commit, branches, owners, version sets, pipelines, depth, found from | none |
| Purpose | 2-6 sentences from the README, repo info and code | none |
| Layout | Top-level tree, plus second level of the main source folders | 2 levels |
| Key files | Path and what it does, for the files that matter to the projects | 8-25 rows |
| Dependencies | Main build and runtime dependencies | main ones |
| README | Full README text | none |
| Recent commits | Date, author alias, short commit, subject | last 20 on mainline |
| Links found | Docs and CRs linked from the README; packages it depends on in these projects | commit-log CRs are not listed |

## 3. Following links

- Items in `02-seeds.tsv` are depth 0. They come from the three Amazon prep docs and the memory index.
- A CR or doc linked from a saved item is depth 1. One linked from a depth-1 item is depth 2. Nothing deeper is fetched.
- A linked item is fetched only if it is about Digital Central, Parker, Federated KB, RAGAS evaluation, or Launch Acceleration (BRD, Feature Hub, feature adoption, workflows). Generic process docs, templates and other teams' docs are skipped.
- First pass: each helper fetched at most 6 linked items.
- Second pass (2026-12-02): every linked CR, Quip doc and Chorus doc from the first pass was fetched, without the topic filter. Links inside those are listed only.
- Wikis, SIMs, tickets, pipelines, Taskei tasks, Kingpin goals and Figma files are listed, never fetched.
- Everything linked but not saved is listed in `03-not-fetched.md` with the item that linked it.

## 4. URL rule

- No Amazon URL is kept: any address on the Amazon domains (amazon.com, amazon.dev, a2z.com, aws.dev, amazonaws.com, amazon.work) or on Quip's Amazon domain, with or without `https://`.
- Each one becomes a label that keeps the ID or name (see `README.md`).
- Email addresses and non-Amazon links (for example GitHub) are kept.
- Check with `python3 _tools/sanitize_urls.py --check .`

## 5. Not stored

- Images and attachments (only their captions).
- Full bot reports on CRs (first line only).
- Package source code beyond the README, Config and the key-files list.
- Doc version history.
