"""Writes the width choices page from its template and the harness's frames.

Run from the root of this repository:
    python -I drafts/mbi-window/width-choices/build_page.py drafts/mbi-window/width-choices/template.html drafts/mbi-window/width-choices/frames.jsonl drafts/mbi-window/width-choices/index.html

The harness also writes the frames of a third question, q3 (dragging the sidebar's edge). The merge gate dropped
it before the page was shown to the owner, so the page leaves it out.
"""
import json
import sys

template_path, frames_path, out_path = sys.argv[1], sys.argv[2], sys.argv[3]
template = open(template_path, encoding="utf-8").read()
frames = [json.loads(line) for line in open(frames_path, encoding="utf-8") if line.strip()]
frames = [f for f in frames if f["q"] != "q3"]
assert template.count("__FRAMES__") == 1
out = template.replace("__FRAMES__", json.dumps(frames, separators=(",", ":")))
open(out_path, "w", encoding="utf-8", newline=chr(10)).write(out)
print(len(frames), "frames;", len(out), "bytes")
