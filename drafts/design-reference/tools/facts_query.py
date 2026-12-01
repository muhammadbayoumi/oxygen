"""Query the design-reference facts: verified files first, gathered files as the fallback.

  python -I facts_query.py --list                            groups, sources, facet counts
  python -I facts_query.py --group overlays --facet "Modality|Layout"
  python -I facts_query.py --group words --grep "button label"
  python -I facts_query.py --group xaddin --facet color-constant --full
  python -I facts_query.py --id D2-014,B-051
  python -I facts_query.py --group motion --silent           topics the gatherer found silent

Lines: id | status | facet | element | claim | value | source
status: confirmed / corrected / missed (verified groups) or unverified (gathered only).
Refuted facts never appear. --facet and --grep are case-insensitive regular expressions.
"""
import argparse
import glob
import json
import os
import re
import sys
from collections import Counter

sys.stdout.reconfigure(encoding="utf-8")
_HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
FACTS_DIR = next((p for p in (os.path.join(_HERE, "design-ref", "facts"), os.path.join(_HERE, "facts")) if os.path.isdir(p)), os.path.join(_HERE, "facts"))
GROUPS = ["foundations", "motion", "inputs", "overlays", "words", "scrapex", "xaddin", "skills"]


def load(group):
    """Verified slices where they exist; every gathered fact outside them stays, marked unverified."""
    gp = os.path.join(FACTS_DIR, f"{group}.gathered.json")
    gathered = json.load(open(gp, encoding="utf-8"))
    parts = sorted(glob.glob(os.path.join(FACTS_DIR, f"{group}.part*.verified.json")))
    single = os.path.join(FACTS_DIR, f"{group}.verified.json")
    if os.path.exists(single):
        parts = [single]
    facts, silent, sources, covered = [], [], [], set()
    for p in parts:
        o = json.load(open(p, encoding="utf-8"))
        start, end = o["slice"]
        covered |= set(range(start, end))
        facts += o.get("facts", []) + o.get("missed", [])
        silent += [s for s in o.get("silent", []) if s not in silent]
        sources.append(os.path.basename(p))
    rest = [dict(f, status="unverified") for i, f in enumerate(gathered.get("facts", [])) if i not in covered]
    if rest:
        sources.append(f"{os.path.basename(gp)} ({len(rest)} facts unverified)")
    if not parts:
        silent = list(gathered.get("silent", []))
    return facts + rest, silent, sources, bool(parts) and not rest


def line(f):
    cut = lambda s, n: (str(s or "").replace("\n", " "))[:n]
    return " | ".join([f.get("id", ""), f.get("status", ""), cut(f.get("facet"), 30), cut(f.get("element"), 70),
                       cut(f.get("claim"), 600), cut(f.get("value"), 200), cut(f.get("source"), 200)])


ap = argparse.ArgumentParser()
ap.add_argument("--list", action="store_true")
ap.add_argument("--group", help="one group or a comma list; default all")
ap.add_argument("--facet")
ap.add_argument("--grep")
ap.add_argument("--id")
ap.add_argument("--full", action="store_true")
ap.add_argument("--silent", action="store_true")
a = ap.parse_args()

groups = a.group.split(",") if a.group else GROUPS
if a.list:
    for g in GROUPS:
        facts, silent, sources, verified = load(g)
        unverified = sum(1 for f in facts if f.get("status") == "unverified")
        state = "verified" if verified else ("gathered only" if unverified == len(facts) else "partly verified")
        print(f"== {g}: {len(facts)} facts, {state} ({', '.join(sources)}), silent topics {len(silent)}")
        for facet, n in Counter(f.get("facet") for f in facts).most_common():
            print(f"     {n:4}  {facet}")
    sys.exit(0)

wanted_ids = set(a.id.split(",")) if a.id else None
fr = re.compile(a.facet, re.I) if a.facet else None
gr = re.compile(a.grep, re.I) if a.grep else None
shown = 0
for g in groups:
    facts, silent, _, _ = load(g)
    if a.silent:
        for s in silent:
            print(f"{g} | silent | {s}")
        continue
    for f in facts:
        if wanted_ids and f.get("id") not in wanted_ids:
            continue
        if fr and not fr.search(str(f.get("facet", ""))):
            continue
        if gr and not gr.search(" ".join(str(f.get(k, "")) for k in ("element", "claim", "value"))):
            continue
        print(json.dumps(f, ensure_ascii=False) if a.full else line(f))
        shown += 1
if not a.silent:
    print(f"-- {shown} facts")
