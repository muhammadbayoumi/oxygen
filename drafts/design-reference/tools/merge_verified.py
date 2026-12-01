"""Merge a verifier's exceptions into a slice of gathered facts.

usage: python -I merge_verified.py GATHERED EXCEPTIONS OUT [--start N] [--end M]

EXCEPTIONS is JSON:
  {"summary": str,
   "corrected": [{"id", "claim", "value", "source", "evidence"}],
   "refuted":   [{"id", "evidence"}],
   "missed":    [fact objects: id, facet, element, claim, value, source, ...],
   "silent_overturned": [topic strings from the gathered 'silent' list]}

Facts in the slice that the exceptions do not name are confirmed.
Exits 1, writing nothing, when an exception names an id outside the slice,
names one id twice, or a missed fact lacks a required field.
"""
import argparse
import json
import sys

sys.stdout.reconfigure(encoding="utf-8")
REQUIRED = ("id", "facet", "element", "claim", "source")

ap = argparse.ArgumentParser()
ap.add_argument("gathered")
ap.add_argument("exceptions")
ap.add_argument("out")
ap.add_argument("--start", type=int, default=0)
ap.add_argument("--end", type=int, default=None)
a = ap.parse_args()

g = json.load(open(a.gathered, encoding="utf-8"))
x = json.load(open(a.exceptions, encoding="utf-8"))
end = len(g["facts"]) if a.end is None else a.end
facts = g["facts"][a.start:end]
ids = {f["id"] for f in facts}

corrected = x.get("corrected") or []
refuted = x.get("refuted") or []
missed = x.get("missed") or []
errors = []
seen = {}
for kind, items in (("corrected", corrected), ("refuted", refuted)):
    for item in items:
        i = item.get("id")
        if i not in ids:
            errors.append(f"{kind} id {i!r} is not in the slice [{a.start}:{end}]")
        if i in seen:
            errors.append(f"id {i!r} is listed twice ({seen[i]} and {kind})")
        seen[i] = kind
for m in missed:
    for k in REQUIRED:
        if not m.get(k):
            errors.append(f"missed fact {m.get('id')!r} lacks {k}")
missed_ids = [m.get("id") for m in missed]
if len(set(missed_ids)) != len(missed_ids):
    errors.append("missed facts repeat an id")
if set(missed_ids) & ids:
    errors.append("a missed fact reuses an id of a gathered fact")
if errors:
    print("FAIL")
    print("\n".join(errors))
    sys.exit(1)

corr = {c["id"]: c for c in corrected}
ref = {r["id"] for r in refuted}
out_facts = []
for f in facts:
    if f["id"] in ref:
        continue
    nf = dict(f)
    if f["id"] in corr:
        c = corr[f["id"]]
        for k in ("claim", "value", "source"):
            if c.get(k):
                nf[k] = c[k]
        nf["status"] = "corrected"
        nf["evidence"] = c.get("evidence", "")
    else:
        nf["status"] = "confirmed"
    out_facts.append(nf)

overturned = set(x.get("silent_overturned") or [])
result = {
    "slice": [a.start, end],
    "gathered_summary": g.get("summary", ""),
    "verifier_summary": x.get("summary", ""),
    "facts": out_facts,
    "missed": [dict(m, status="missed") for m in missed],
    "refuted": refuted,
    "silent": [s for s in (g.get("silent") or []) if s not in overturned],
    "silent_overturned": sorted(overturned),
    "open_questions": g.get("open_questions") or [],
    "counts": {
        "slice": len(facts),
        "confirmed": sum(1 for f in out_facts if f["status"] == "confirmed"),
        "corrected": len(corr),
        "refuted": len(ref),
        "missed": len(missed),
    },
}
with open(a.out, "w", encoding="utf-8") as fh:
    json.dump(result, fh, ensure_ascii=False, indent=0)
print("OK", json.dumps(result["counts"]))
