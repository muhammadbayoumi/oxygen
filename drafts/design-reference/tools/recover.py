"""Recover StructuredOutput results from workflow agent transcripts."""
import json, sys, os, glob
sys.stdout.reconfigure(encoding="utf-8")
W, OUT = sys.argv[1], sys.argv[2]
rows = []
for meta in sorted(glob.glob(os.path.join(W, "*.meta.json"))):
    aid = os.path.basename(meta)[:-len(".meta.json")]
    m = json.load(open(meta, encoding="utf-8"))
    label = m.get("description")
    so_input, so_id, ok = None, None, None
    n = 0
    for line in open(os.path.join(W, aid + ".jsonl"), encoding="utf-8"):
        n += 1
        try:
            o = json.loads(line)
        except Exception:
            continue
        msg = o.get("message") or {}
        content = msg.get("content")
        if not isinstance(content, list):
            continue
        for c in content:
            if not isinstance(c, dict):
                continue
            if c.get("type") == "tool_use" and "StructuredOutput" in (c.get("name") or ""):
                so_input, so_id, ok = c.get("input"), c.get("id"), None
            elif c.get("type") == "tool_result" and so_id and c.get("tool_use_id") == so_id:
                ok = not c.get("is_error", False)
    mtime = os.path.getmtime(os.path.join(W, aid + ".jsonl"))
    rows.append((label, aid, n, so_input is not None, ok, mtime, so_input))
# keep, per label, the newest transcript that has an accepted StructuredOutput
best = {}
for label, aid, n, has, ok, mtime, inp in rows:
    print(f"{label:22} {aid} lines={n:4} structured={has!s:5} accepted={ok!s:5}")
    if has and ok:
        if label not in best or mtime > best[label][0]:
            best[label] = (mtime, aid, inp)
print("--- recovered")
for label, (mtime, aid, inp) in sorted(best.items()):
    kind, key = label.split(":", 1)
    path = os.path.join(OUT, f"{key}.{'gathered' if kind == 'gather' else kind}.json")
    with open(path, "w", encoding="utf-8") as f:
        json.dump(inp, f, ensure_ascii=False, indent=1)
    facts = inp.get("facts") or inp.get("verified") or []
    print(f"{label:22} -> {os.path.basename(path)}  items={len(facts)}  missed={len(inp.get('missed') or [])}  silent={len(inp.get('silent') or [])}  bytes={os.path.getsize(path)}")
