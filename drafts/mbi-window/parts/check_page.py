"""Checks a built page before it is published.

usage: python -I check_page.py <page.html> [<refuse.txt>]
Prints: BOM and CR counts, the hosts named, inline handlers, leftover template tokens, and
node --check on every inline script. The optional second file lists strings that must never
appear in a published page, one per line (a name, an account, a local path). It stays on the
machine that runs the check and is never committed.
"""
import os
import re
import subprocess
import sys
import tempfile

path = sys.argv[1]
raw = open(path, "rb").read()
text = raw.decode("utf-8")
print("bytes", len(raw), "BOM", raw[:3] == b"\xef\xbb\xbf", "CR", raw.count(b"\r"))
print("hosts", sorted(set(re.findall(r"https?://([^/\"')\s]+)", text))))
print("inline handlers", re.findall(r"\son[a-z]+\s*=", text)[:5])
print("leftover tokens", text.count("{cd}"), text.count("{cr}"), text.count("{{"), text.count("}}"))
if len(sys.argv) > 2:
    with open(sys.argv[2], encoding="utf-8") as fh:
        refuse = [ln.strip() for ln in fh if ln.strip()]
    print("refused strings found", [(s, text.count(s)) for s in refuse if s in text])
scripts = re.findall(r"<script>(.*?)</script>", text, re.S)
print("scripts", len(scripts))
for i, body in enumerate(scripts):
    fn = os.path.join(tempfile.gettempdir(), f"page_check_{i}.js")
    with open(fn, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(body)
    r = subprocess.run(["node", "--check", fn], capture_output=True, text=True)
    print("script", i, "node --check exit", r.returncode, r.stderr.strip()[:200])
