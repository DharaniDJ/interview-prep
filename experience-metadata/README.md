> Note: this folder holds raw research with internal identifiers. The clean metadata is in /Users/nvchinta/.kiro/crew/workspace/interview-prep/project-metadata. Both stay on this laptop only.

# Experience metadata

Built 2026-12-02. One folder per job. No Amazon URLs anywhere: links are replaced by IDs and names.

| Company | Project | Folder | Sources | Main files |
|---|---|---|---|---|
| Amazon | Federated KB / self-service portal | `amazon/federated-kb/` | 19 CRs, 72 docs, 23 packages | 00-overview.md, 01-flows.md, 02-session-facts.md |
| Amazon | RAGAS evaluation gate | `amazon/ragas-evaluation/` | 25 CRs, 56 docs, 8 packages | 00-overview.md, 01-flows.md, 02-session-facts.md |
| Amazon | Dynamic BRD (LA BRD rendering + Feature Hub dynamic feature configuration) | `amazon/dynamic-brd/` | 39 CRs, 39 docs, 22 packages | 00-overview.md, 01-flows.md, 02-session-facts.md |
| Rheem | All projects | `rheem/` | chats and prep files | 00-overview.md, 01-flows.md, 02-session-facts.md, 03-sources.md |
| SuperPe (previously MEWT) | All projects | `mewt/` | chats and prep files | 00-overview.md, 01-flows.md, 02-session-facts.md, 03-sources.md |
| Infor | All projects | `infor/` | chats and prep files | 00-overview.md, 01-flows.md, 02-session-facts.md, 03-sources.md |

## Labels used outside Amazon

| Label | Meaning |
|---|---|
| [you said] | You stated or confirmed it in a chat |
| [prep] | From the prep docs only. It may be invented or inferred, and is not confirmed |
| [public] | From a public doc, listed in that folder's `03-sources.md` |

## Commands (run in `amazon/_store/`)

```
python3 _tools/sanitize_urls.py --check ../..   # list any Amazon URL left in the whole tree
python3 _tools/build_index.py                   # rebuild _store/00-index.md and 03-not-fetched.md
python3 _tools/build_projects.py                # recopy items into the project folders, rebuild indexes
```

Confidential: the Amazon folders hold Amazon internal data. Keep them on this laptop.
