"""Write the icon-match page without the crops of the owner's screenshots.

The page compared 60 icons of the Claude window, cropped from the owner's
screenshots, with Lucide 0.436.0 and Fluent System Icons. Those screenshots
show the owner's account, so the crops never leave the owner's machine. The
owner chose, on 2026-12-10, to keep a copy of the page here without them.

Usage: python -I strip_crops.py <the artifact's index.html> <out index.html>

The input must be the private artifact's page at version 1796664897-6419,
whose sha256 is checked below. Each of its 60 <img src="ref/....png"> becomes
an empty box of the same size and the same accessible name. Nothing else
changes but a CSS rule for that box, a notice under the heading, and the
source line that names the crops.
"""

import hashlib
import re
import sys

PAGE_SHA256 = "2e0bc2c23b6069937340ac795f3ecf438b39e7c38ac8d5f3f426165e1aa7d5b6"
CROPS = 60

IMG = re.compile(
    r'<img src="ref/(?P<name>[a-z0-9-]+)\.png" width="(?P<w>\d+)" height="(?P<h>\d+)"'
    r' style="--w:(?P<cw>\d+)" alt="(?P<alt>[^"]*)">'
)


def box(m):
    return (
        '<span class="gone" role="img" style="--w:{cw};aspect-ratio:{w}/{h}"'
        ' aria-label="{alt}, crop not kept in this copy"'
        ' title="Claude\'s crop is not kept in this copy"></span>'
    ).format(cw=m["cw"], w=m["w"], h=m["h"], alt=m["alt"])


def swap_once(text, old, new):
    if text.count(old) != 1:
        sys.exit("expected exactly one of: " + old[:60])
    return text.replace(old, new)


def main(src, dst):
    raw = open(src, "rb").read()
    if hashlib.sha256(raw).hexdigest() != PAGE_SHA256:
        sys.exit("not the artifact's page at version 1796664897-6419")
    text = raw.decode("utf-8")

    text, count = IMG.subn(box, text)
    if count != CROPS:
        sys.exit("expected %d crops, found %d" % (CROPS, count))

    rule = ".ref img{background:#fff;border:1px solid var(--line);border-radius:8px;width:calc(var(--w) * var(--s) / 24);height:auto;flex:none}"
    text = swap_once(text, rule, rule + "\n.ref .gone{display:block;box-sizing:border-box;border:1px dashed var(--line);border-radius:8px;width:calc(var(--w) * var(--s) / 24);flex:none}")

    heading = "<h1>60 icons from the Claude window, each beside its nearest Lucide and Fluent glyphs</h1>"
    text = swap_once(text, heading, heading + "\n<p class=\"how\"><b>This copy leaves out the 60 crops of the owner's screenshots of Claude.</b> Each one is an empty box with its name, because the screenshots show the owner's account. The private artifact keeps them. The owner's choice of Lucide is recorded on oxygen#5 (issuecomment-7490728871).</p>")

    text = swap_once(text, "Icon areas only.</li>", "Icon areas only. This copy leaves them out.</li>")

    if "ref/" in text or "<img" in text:
        sys.exit("a crop is still referenced")
    with open(dst, "w", encoding="utf-8", newline="\n") as out:
        out.write(text)
    print("wrote %s: %d crops left out" % (dst, count))


if __name__ == "__main__":
    if len(sys.argv) != 3:
        sys.exit(__doc__)
    main(sys.argv[1], sys.argv[2])
