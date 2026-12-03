#!/usr/bin/env python3
"""Extract user/assistant text of the experience chats to WORK/_sources/chats/<name>.md."""
import json
from pathlib import Path

SESS = Path.home() / ".kiro/crew/sessions"
OUT = Path(__file__).resolve().parent.parent / "_sources/chats"
PAIRS = {"fedkb": "chat-16-1793210737", "ragas": "chat-21-1793644616", "dbrd": "chat-27-1793813703",
         "rheem": "chat-28-1793816739", "mewt": "chat-29-1793818665", "infor": "chat-32-1793902351",
         "portfolio": "chat-43-1794165359"}
CUTOFF = {"fedkb": "2026-12-02"}  # keep rows whose ts is before this date

for name, key in PAIRS.items():
    src = SESS / f"dashboard_{key}.jsonl"
    try:
        lines = src.read_text(encoding="utf-8", errors="replace").splitlines()
    except OSError as e:
        print(f"{name}: CANNOT READ {src}: {e}")
        continue
    out, kept, bad = [f"# Chat extract: {name} ({key})\n"], 0, 0
    for ln in lines:
        try:
            row = json.loads(ln)
        except ValueError:
            bad += 1
            continue
        if not isinstance(row, dict) or row.get("role") not in ("user", "assistant"):
            continue
        c = row.get("content")
        if not isinstance(c, str) or not c.strip():
            continue
        ts = str(row.get("ts", ""))
        if name in CUTOFF and not ts[:10] < CUTOFF[name]:
            continue
        out.append(f"### {row['role'].upper()} · {ts[:16]}\n{c}\n")
        kept += 1
    (OUT / f"{name}.md").write_text("\n".join(out), encoding="utf-8")
    print(f"{name}: rows={len(lines)} kept={kept} badjson={bad} bytes={(OUT / (name + '.md')).stat().st_size}")
