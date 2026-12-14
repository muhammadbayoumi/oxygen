"""Builds the window's list of buttons for the owner's yes or no: every piece the parts map
marks proposed, and every button, each with the session's recommendation. It is step 1 of
the window's plan, Xadd-in#306.

usage: python -I build_page.py <parts builder .py> <parts index.html> <out index.html> <out list.md>

The pieces and buttons are read from the parts page's builder, so the two pages hold one list.
The glyphs are copied from the parts page, whose builder already checked each one.
The page is the sheet put to the owner on 2026-12-10, as it was put. The Markdown file is the
list as the owner accepted it on 2026-12-12, with the row the owner added the same day, laid
out as the table Xadd-in#267 asks for.
"""
import ast
import html
import re
import sys
from pathlib import Path

if len(sys.argv) != 5:
    sys.exit(__doc__)
SRC, PARTS_HTML, OUT, MD_OUT = (Path(a) for a in sys.argv[1:5])
e = html.escape
FIX, PER, ON, OFF, OK = "fixed", "per", "on", "off", "ok"


def read_lists():
    names = {"FIX": FIX, "PER": PER, "ON": ON, "OFF": OFF, "OK": OK}

    class Sub(ast.NodeTransformer):
        def visit_Name(self, node):
            if node.id not in names:
                sys.exit(f"{SRC}: unexpected name {node.id}")
            return ast.copy_location(ast.Constant(names[node.id]), node)

    found = {}
    for node in ast.parse(SRC.read_text(encoding="utf-8")).body:
        if (isinstance(node, ast.Assign) and len(node.targets) == 1 and isinstance(node.targets[0], ast.Name)
                and node.targets[0].id in ("PARTS", "BUTTONS")):
            found[node.targets[0].id] = ast.literal_eval(Sub().visit(node.value))
    if set(found) != {"PARTS", "BUTTONS"}:
        sys.exit(f"{SRC}: PARTS or BUTTONS not found")
    return found["PARTS"], found["BUTTONS"]


PARTS, BUTTONS = read_lists()
PART = {p[0]: p for p in PARTS}
PROPOSED = [p[0] for p in PARTS if p[4] is True]
if PROPOSED != ["A1", "A2", "B1a", "B1b", "B2", "D1", "D2", "D4", "D5", "F2", "F3", "G1", "G3", "G4", "G5", "G6", "G7"]:
    sys.exit("the parts page's proposed pieces have changed: " + " ".join(PROPOSED))
if len(BUTTONS) != 67:
    sys.exit(f"the parts page lists {len(BUTTONS)} buttons, not 67")
SYMBOLS = {m.group(2): m.group(1) for m in
           re.finditer(r'(<symbol id="l-([a-z0-9-]+)"[^>]*>.*?</symbol>)', PARTS_HTML.read_text(encoding="utf-8"), re.S)}

# The recommendation for each proposed piece: (the change in a sentence, or "" to keep it as proposed; why).
PIECE_REC = {
    "A1": ("Back and Forward become active.",
           "Claude's sidebar header {o5:7491745282}. Part 1 built back and forward through the pages visited {xa:242}, which A's approved role names."),
    "A2": ("The Activity panel toggle becomes active.",
           "Claude's newer top row {o5:7493599090}, which the roles approved for A2 {o5:7508587188}. D5's job is now decided."),
    "B1a": ("", "Claude's five items stay, per product and inactive until a product gives each a job, as your rule asks {o5:7492255666}. More stays fixed and active."),
    "B1b": ("The groups become the ones the roles set: a group for each module, holding its pages, and a group for the tools.",
            "The roles' sixth change, approved {o5:7508587188}."),
    "B2": ("", "Fixed, as you set it {o5:7492255666}."),
    "D1": ("", "As in Claude: the tabs, a chevron beside some kinds of tab, +, Move, and the side pane toggle just before A3, with no Close {o5:7492881276}."),
    "D2": ("", "As in Claude: the open tab's title with its menu, then the tab's own buttons {o5:7492881276}."),
    "D4": ("", "Its drag stays inside the sizes you approved: the side pane no narrower than 280 and the page no narrower than 320 {o5:7550606294}. How far Claude's edge drags is measured before step 5."),
    "D5": ("Its sections become active, and each job gets Cancel and a way to open what it made.",
           "D5's approved role: background work, with its progress, Cancel and what it produced {o5:7508587188}. Part 3 gave the panel its width {xa:281}."),
    "F2": ("About joins the end of the list, as in the mock-up you approved.",
           "Claude's groups and ours {o5:7493599090}. The mock-up's Settings end with About {o5:7474472239}."),
    "F3": ("The rows you approved with the mock-up join the list: Look, the fonts and Density, Motion and Contrast, Banners, Language, and the Window section.",
           "You approved the Settings rows as the mock-up shows them {o5:7474472239}, and answered on the fonts, Density, Motion and Contrast {o5:7483463136}. The list had only Theme."),
    "G1": ("", "As in Claude: a muted line, the actions in groups, Delete last in red. What it lists is per product {o5:7493599090}."),
    "G3": ("", "As in Claude: the name, then the shortcut in grey {o5:7493599090}. It shows on hover and on keyboard focus, and the build follows WCAG 2.2's 1.4.13, content on hover or focus."),
    "G4": ("", "As in Claude, with the scopes you set: Settings, Language and Help fixed, Usage per product {o5:7492255666}."),
    "G5": ("Its first row becomes the product's kinds of tab, and Background tasks leaves.",
           "The roles set the side pane's tabs, and send background work to D5, never to a tab {o5:7508587188}."),
    "G6": ("", "As in Claude. Each item stays inactive until a product needs to move tabs {o5:7492881276}."),
    "G7": ("", "As in Claude: File, Edit, View, Go and Help. Inactive until your pictures show their submenus {o5:7493599090}."),
}
# What the session says of a piece that is not up for review but whose buttons change.
OTHER_REC = {
    "A3": "Its buttons as proposed.",
    "E1": "Approved. Its role holds Waiting for Excel with Retry, so the list gains that button.",
    "E2": "Approved. Its indicators split in two: the window's own become fixed, and a product's own stay per product.",
    "F1": "Its button as proposed.",
    "G2": "Not reviewed yet: no picture of Claude's dialog. Its two buttons join the list: Cancel, fixed, and the action, per product.",
}

# Changes to proposed rows, keyed by (piece, button as the parts page names it).
CHANGES = {
    ("A1", "Back"): {"state": ON, "why": "Part 1 built back and forward through the pages visited {xa:242}."},
    ("A1", "Forward"): {"state": ON, "why": "As Back {xa:242}."},
    ("A2", "Activity panel toggle"): {"state": ON, "note": "Opens D5; Ctrl+Shift+A in Claude.",
                                      "why": "D5's role is approved: what is running, and what it made {o5:7508587188}."},
    ("B1b", "The product's sections"): {"name": "A group for each module, holding its pages, and a group for the tools",
                                        "note": "RebarX's first: a group named RebarX, holding Piles and its pages.",
                                        "why": "The roles' sixth change, approved {o5:7508587188}."},
    ("D5", "The panel's sections"): {"name": "Each running job, then what it made", "state": ON,
                                     "note": "RebarX's first: writing the bar schedule, then the sheet it wrote.",
                                     "why": "D5's approved role {o5:7508587188}."},
    ("E2", "Indicators"): {"name": "Look, theme, direction", "scope": FIX,
                           "note": "Text for now. Whether each opens a picker, as in Claude, is asked with part 6 {xa:306}.",
                           "why": "They report the window's own settings, whose sections are fixed, so every product shows them alike."},
    ("G5", "Details, Console, Help"): {"name": "The product's kinds of tab",
                                       "note": "RebarX's: Issues, Details and Help. Drawing waits, inactive.",
                                       "why": "The roles set the side pane's tabs {o5:7508587188}. Details, Console and Help were the mock-up's."},
    ("G5", "Background tasks"): {"leaves": True,
                                 "why": "The approved roles keep background work out of the side pane: it goes to D5 {o5:7508587188}."},
}
# Rows the session adds: (piece, button, glyphs, scope, state, source, note, why).
ONE_MODEL = "the one model {xac:306:7575978973}"
ADDED = [
    ("D5", "Cancel, on a running job", "x", FIX, ON, "D5's role {o5:7508587188}; " + ONE_MODEL, "",
     "D5's role gives each job its progress and Cancel, and the one model you chose gives every job the same Cancel."),
    ("D5", "Open what it made", "external-link", PER, ON, "D5's role {o5:7508587188}", "RebarX: the sheet it wrote.",
     "D5's role names what each job produced."),
    ("E1", "Retry, beside a status that can be retried", "rotate-cw", PER, ON, "E1's role {o5:7508587188}",
     "Xadd-in: Waiting for Excel.", "E1's approved role holds Waiting for Excel with Retry, and the list had no button for it."),
    ("E2", "Data source, and the product's own", "", PER, ON, "E2 {o5:7493876517}; the roles {o5:7508587188}",
     "Such as the workbook's state or the count of issues.", "The other half of E2's indicators: what differs from product to product."),
    ("F2", "About", "info", FIX, ON, "the mock-up you approved {o5:7474472239}", "The version and the licences.",
     "The approved Settings end with About, and the list had left it out."),
    ("F3", "Look: Clay, Mint", "", FIX, ON, "the mock-up {o5:7474472239}", "Both looks ship in Oxygen v0.1.0 {oxy:9}.",
     "You approved the two looks and their row, and the list had left it out."),
    ("F3", "Interface font, Headings font, Code and log font, Density", "", FIX, OFF,
     "the mock-up {o5:7474472239}; your answer «نضيفها لـ Oxygen» {o5:7483463136}",
     "Inactive until Oxygen holds the values each may take. Fonts come with its families, after colour {oxy:9}.",
     "Approved rows whose values you sent to Oxygen first."),
    ("F3", "Motion: System, Reduce · Contrast: System, More", "", FIX, OFF,
     "the mock-up {o5:7474472239}; your answer «نخليهم بحدود» {o5:7483463136}",
     "Inactive until Oxygen holds motion and the raised contrast. No choice overrides Windows' own setting.",
     "Approved rows, limited as you answered."),
    ("F3", "Banners: Stay until closed, Close after 8 s", "", FIX, ON, "the mock-up {o5:7474472239}",
     "8 seconds is the mock-up's value. The first choice keeps a banner until it is closed.", "An approved row the list had left out."),
    ("F3", "Language: English, العربية", "", FIX, ON, "the mock-up {o5:7474472239}",
     "The direction follows the language. The window translates its own words, and each product its own.", "An approved row the list had left out."),
    ("F3", "Sidebar at start, Side pane at start, Reset", "", FIX, ON, "the mock-up {o5:7474472239}",
     "The Window section. Side pane at start sets whether the pane is open when the window opens; each page still names the tab it shows.",
     "Approved rows the list had left out."),
    ("G2", "Cancel", "", FIX, ON, "G2 on the parts map {o5:7493599090}", "The same in every product.",
     "G2 names its two buttons, and the list had neither."),
    ("G2", "The action", "", PER, ON, "G2 on the parts map {o5:7493599090}; " + ONE_MODEL,
     "Named by the button that asks, with its confirm text.", "As Cancel."),
]
SOURCE = {
    "A1": "Claude {o5:7491745282}", "A2": "Claude {o5:7493599090}", "A3": "Windows' own, with the drawn title bar {o5:7491561757}",
    "B1a": "Claude {o5:7491745282}", "B1b": "Claude {o5:7491745282}", "B2": "Claude {o5:7492255666}",
    "D1": "Claude {o5:7492881276}", "D2": "Claude {o5:7492881276}", "D5": "Claude {o5:7492881276}",
    "E2": "Claude's line {o5:7493599090}", "F1": "Claude {o5:7493599090}", "F2": "Claude {o5:7493599090}",
    "F3": "Claude {o5:7493599090}", "G1": "Claude {o5:7493599090}", "G4": "Claude {o5:7492255666}",
    "G5": "Claude {o5:7492881276}", "G6": "Claude {o5:7492881276}", "G7": "Claude {o5:7493599090}",
}
SOURCE_ROW = {
    ("A1", "Back"): "Claude {o5:7491745282}; part 1 {xa:242}",
    ("A1", "Forward"): "Claude {o5:7491745282}; part 1 {xa:242}",
    ("B1b", "The product's sections"): "the roles {o5:7508587188}",
    ("D1", "Chevron beside a tab"): "Claude {o5:7493599090}",
    ("D2", "Tab title"): "Claude {o5:7493599090}",
    ("D2", "The tab's own buttons"): "Claude {o5:7493599090}",
    ("D5", "The panel's sections"): "the roles {o5:7508587188}",
    ("E2", "Indicators"): "Claude's line {o5:7493599090}; E2 {o5:7493876517}",
    ("F2", "Accessibility, Language"): "ours: Claude's list has neither {o5:7493599090}",
    ("F2", "The product's own sections"): "ours {o5:7493599090}",
    ("F2", "Window"): "ours, where Claude has Desktop app {o5:7493599090}",
    ("G5", "Details, Console, Help"): "the roles {o5:7508587188}",
}
GROUPS = [("A", ["A1", "A2", "A3"]), ("B", ["B1a", "B1b", "B2"]), ("D", ["D1", "D2", "D4", "D5"]),
          ("E", ["E1", "E2"]), ("F", ["F1", "F2", "F3"]), ("G", ["G1", "G2", "G3", "G4", "G5", "G6", "G7"])]
CHANGED = [
    ("The roles and their six changes", "approved on 2026-12-08 {o5:7508587188}",
     "B1b's groups, D5's job, the side pane's tabs, E1's Retry and E2's two halves."),
    ("The sizes, and part 3's two answers", "approved on 2026-12-09 {o5:7550606294} and built by part 3 {xa:281}",
     "D4's limits and the Activity panel's width."),
    ("Part 1: back and forward through the pages visited", "merged on 2026-12-09 {xa:242}", "Back and Forward become active."),
    ("One model for every button", "your answer of 2026-12-10 {xac:306:7575978973}",
     "A button can carry its confirm text and run a job with Cancel: G2's buttons and D5's Cancel."),
    ("Oxygen v0.1's plan", "approved on 2026-12-10 {oxy:9}",
     "Clay and Mint ship in v0.1.0, so Look is active. Fonts, Density, Motion and Contrast wait for Oxygen."),
    ("The mock-up's Settings", "approved on 2026-12-07 {o5:7474472239}",
     "It listed every Settings row and About; the list had only Theme."),
]


def refs(text):
    """Escapes text, then turns each {o5:ID}, {xa:N}, {xac:N:ID} and {oxy:N} into a reference in brackets.
    The references are text, not links: a link to the record would carry the account's name."""
    out, pos = [], 0
    for m in re.finditer(r"\{(o5|xa|xac|oxy):([0-9:]+)\}", text):
        out.append(e(text[pos:m.start()]))
        kind, val = m.groups()
        if kind == "o5":
            label = f"oxygen#5 -{val}"
        elif kind == "xa":
            label = f"Xadd-in#{val}"
        elif kind == "xac":
            n, c = val.split(":")
            label = f"Xadd-in#{n} -{c}"
        else:
            label = f"oxygen#{val}"
        out.append(f'(<span class="rf">{e(label)}</span>)')
        pos = m.end()
    return "".join(out) + e(text[pos:])


def plain(text):
    """The same references as text, for Markdown."""
    def one(m):
        kind, val = m.groups()
        if kind == "o5":
            return f"(oxygen#5 -{val})"
        if kind == "xa":
            return f"(#{val})"
        if kind == "xac":
            n, c = val.split(":")
            return f"(#{n} -{c})"
        return f"(oxygen#{val})"
    return re.sub(r"\{(o5|xa|xac|oxy):([0-9:]+)\}", one, text)


def ic(n, cls="i"):
    if n not in SYMBOLS:
        sys.exit(f"glyph {n} is not on the parts page")
    return f'<svg class="{cls}" aria-hidden="true"><use href="#l-{n}"/></svg>'


def fmt(text):
    return e(text).replace("{cd}", ic("chevron-down", "i inl")).replace("{cr}", ic("chevron-right", "i inl"))


# One record per row: the proposal and the recommendation side by side.
ROWS, seen = [], set()
for piece, name, glyphs, scope, state, owner, note in BUTTONS:
    ch = CHANGES.get((piece, name), {})
    seen.add((piece, name)) if ch else None
    ROWS.append({
        "piece": piece, "glyphs": glyphs, "owner": owner,
        "was": (name, scope, state), "name": ch.get("name", name), "scope": ch.get("scope", scope), "state": ch.get("state", state),
        "note": ch.get("note", note), "why": ch.get("why", ""), "status": "gone" if ch.get("leaves") else "chg" if ch else "same",
        "source": SOURCE_ROW.get((piece, name), SOURCE.get(piece, "")),
    })
if seen != set(CHANGES):
    sys.exit("a change names no row: " + repr(set(CHANGES) - seen))
for piece, name, glyphs, scope, state, source, note, why in ADDED:
    ROWS.append({"piece": piece, "glyphs": glyphs, "owner": False, "was": None, "name": name, "scope": scope, "state": state,
                 "note": note, "why": why, "status": "add", "source": source})
order = [c for _, codes in GROUPS for c in codes]
ROWS.sort(key=lambda r: order.index(r["piece"]))  # stable: each piece keeps its rows' order, the added ones last
count = {}
for r in ROWS:
    count[r["piece"]] = count.get(r["piece"], 0) + 1
    r["id"] = f'{r["piece"]}.{count[r["piece"]]}'
KEEP = [r for r in ROWS if r["status"] != "gone"]
N = {k: sum(r["status"] == k for r in ROWS) for k in ("same", "chg", "add", "gone")}
FIXED = sum(r["scope"] == FIX for r in KEEP)
ACTIVE = sum(r["state"] == ON for r in KEEP)
PC = sum(1 for c in PROPOSED if PIECE_REC[c][0])
if set(PIECE_REC) != set(PROPOSED):
    sys.exit("each proposed piece needs one recommendation")

SC = {FIX: "Fixed", PER: "Per product"}
ST = {ON: "Active", OFF: "Inactive"}


def chip(kind, value, old=None):
    label = (SC if kind == "scope" else ST)[value]
    new = f'<span class="chip {value}">{label}</span>'
    if old is None or old == value:
        return new
    return f'<s class="chip {old}">{(SC if kind == "scope" else ST)[old]}</s> <span class="to">to</span> {new}'


def check(cid, name):
    return (f'<label class="ck"><input type="checkbox" data-id="{e(cid)}" data-name="{e(name, quote=True)}">'
            f'<span>Change</span></label>')


def tile(r):
    g = r["glyphs"].split()
    face = ic(g[0]) if g else f'<b>{e(r["name"][0])}</b>'
    mark = {"chg": '<i class="rv" aria-hidden="true">Δ</i>', "add": '<i class="rv" aria-hidden="true">+</i>'}.get(r["status"], "")
    what = {"same": "as proposed", "chg": "changed", "add": "added", "gone": "leaves"}[r["status"]]
    label = f'{r["id"]} {r["name"]}: {SC[r["scope"]].lower()}, {ST[r["state"]].lower()}, {what}'
    cls = f'tile {r["scope"]} {r["state"]} {r["status"]}'
    return f'<a class="{cls}" href="#r-{r["id"].replace(".", "-")}" title="{e(label, quote=True)}" aria-label="{e(label, quote=True)}">{face}{mark}</a>'


def row_html(r):
    glyphs = "".join(ic(g) for g in r["glyphs"].split())
    was_name, was_scope, was_state = r["was"] or (None, None, None)
    name = e(r["name"])
    if r["status"] == "gone":
        name = f'<s>{name}</s> <span class="gone-t">leaves</span>'
    elif r["was"] and was_name != r["name"]:
        name = f'{name}<small class="was">was: {e(was_name)}</small>'
    if r["status"] == "add":
        name += ' <span class="new-t">added</span>'
    scope = chip("scope", r["scope"], was_scope) + (' <small class="mute2">(you set it)</small>' if r["owner"] else "")
    state = chip("state", r["state"], was_state)
    note = fmt(r["note"]) if "{cd}" in r["note"] or "{cr}" in r["note"] else refs(r["note"])
    if r["why"]:
        note += f'<small class="why"><b>Why:</b> {refs(r["why"])}</small>'
    rid = r["id"].replace(".", "-")
    return (f'<tr id="r-{rid}" class="{r["status"]}"><td>{check(r["id"], r["name"])}</td><td class="rid">{r["id"]}</td>'
            f'<td class="gl">{glyphs}</td><td>{name}</td><td>{scope}</td><td>{state}</td>'
            f'<td class="src">{refs(r["source"])}</td><td class="nt">{note}</td></tr>')


def piece_html(code):
    _, name, ar, holds, st = PART[code]
    mark = {True: '<em class="prop">proposed</em>', OK: '<em class="apr">approved</em>'}.get(st, "")
    rows = [r for r in ROWS if r["piece"] == code]
    if code in PIECE_REC:
        change, why = PIECE_REC[code]
        verdict = ('<span class="vd chg"><i aria-hidden="true">Δ</i> Keep, with a change</span>' if change
                   else '<span class="vd keep">Keep as proposed</span>')
        rec = (f'<p class="rec"><b>Recommendation:</b> keep it. {e(change)} '
               f'<span class="why"><b>Why:</b> {refs(why)}</span></p>')
        head_check = check(code, name)
    else:
        verdict, head_check = "", ""
        rec = f'<p class="rec">{e(OTHER_REC[code])}</p>'
    table = ""
    if rows:
        table = ('<div class="scroll"><table class="stack"><thead><tr><th>Your answer</th><th>Row</th><th>Glyph</th>'
                 '<th>Button</th><th>Scope</th><th>State</th><th>Source</th><th>Note</th></tr></thead><tbody>'
                 + "".join(row_html(r) for r in rows) + "</tbody></table></div>")
    return (f'<article class="pc" id="p-{code}"><div class="ph"><b class="tag">{code}</b><h3>{e(name)}</h3>'
            f'<span lang="ar" dir="rtl">{e(ar)}</span>{mark}{verdict}{head_check}</div>'
            f'<p class="what">{fmt(holds)}</p>{rec}{table}</article>')


def tally():
    out = []
    for g, codes in GROUPS:
        rows = [r for r in ROWS if r["piece"] in codes]
        _, name, ar, *_ = PART[g]
        out.append(f'<div class="tg"><a class="tgh" href="#part-{g}"><b class="tag">{g}</b> {e(name)} '
                   f'<span lang="ar" dir="rtl">{e(ar)}</span> <small>{len([r for r in rows if r["status"] != "gone"])}</small></a>'
                   f'<div class="tiles">{"".join(tile(r) for r in rows)}</div></div>')
    return "".join(out)


summary_en = (f"Keep all {len(PROPOSED)} pieces, {len(PROPOSED) - PC} as proposed and {PC} with a change. "
              f"Of the {len(BUTTONS)} buttons, keep {N['same']} as proposed, change {N['chg']} and drop {N['gone']}, "
              f"and add {N['add']} that approved decisions already call for: {len(KEEP)} in all.")
summary_ar = (f"توصيتي: إبقاء الأجزاء الـ{len(PROPOSED)} كلها، منها {len(PROPOSED) - PC} كما اقتُرحت و{PC} مع تغيير. "
              f"ومن الأزرار الـ{len(BUTTONS)}: إبقاء {N['same']} كما اقتُرحت، وتغيير {N['chg']}، وحذف {N['gone']}، "
              f"وإضافة {N['add']} تطلبها قرارات معتمدة، فيصير المجموع {len(KEEP)}.")
groups_html = []
for g, codes in GROUPS:
    _, name, ar, holds, _ = PART[g]
    groups_html.append(f'<section class="band grp" id="part-{g}"><h2><span class="gc">{g}</span> {e(name)} '
                       f'<span lang="ar" dir="rtl">{e(ar)}</span></h2><p class="mute">{fmt(holds)}</p>'
                       + "".join(piece_html(c) for c in codes) + "</section>")
changed_html = "".join(f'<li><b>{e(t)}</b>, {refs(when)}. <span>{e(what)}</span></li>' for t, when, what in CHANGED)
nav = "".join(f'<a href="#part-{g}">{g} {e(PART[g][1])}</a>' for g, _ in GROUPS)
used = sorted({g for r in ROWS for g in r["glyphs"].split()} | {"chevron-down", "chevron-right"})
symbols = "".join(SYMBOLS[n] for n in used)
L306, L267, LCMP = refs("{xa:306}"), refs("{xa:267}"), refs("{o5:7507608871}")
SET_BY_OWNER = sum(1 for b in BUTTONS if b[5])

CSS = """
/* VOICE work: a sheet the owner signs off, plain and exact, every row findable.
   IDEA a drawing set's schedule with its revision marks: each row a button, each change flagged with a delta.
   PICTURE the key plan: every button as a tile in its part, solid when fixed, dashed per product, grey when inactive, flagged when it changes.
   COLOUR white and ink; carmine for the revision marks; prussian for links; green for keep.
   TYPE Literata for text, Noto Naskh Arabic for Arabic.
   LAYOUT the title and the ask, the key plan across the full width, what changed, then one schedule per part; one column on a phone. */
:root{color-scheme:light dark;--bg:light-dark(#ffffff,#0f1217);--ink:light-dark(#10131a,#e6e8ee);--mute:light-dark(#596070,#9ca3b4);--line:light-dark(#cdd1d9,#3a404c);--soft:light-dark(#f2f3f6,#1a1e26);--tag:light-dark(#c1121f,#ff8f97);--hi:light-dark(#fdecee,#3a1c20);--acc:light-dark(#0b4f8a,#8bbcec);--ok:light-dark(#1d6b3a,#7fd39b)}
:root[data-theme=light]{color-scheme:light}:root[data-theme=dark]{color-scheme:dark}
*{box-sizing:border-box;min-width:0}
html{scroll-padding-top:72px}
body{margin:0;background:var(--bg);color:var(--ink);font:16px/1.55 Literata,Georgia,serif;overflow-x:clip;padding-bottom:96px}
[lang=ar]{font-family:'Noto Naskh Arabic',Literata,serif}
a{color:var(--acc)}
.rf{color:var(--acc);white-space:nowrap}
.band{padding:clamp(20px,3vw,40px) max(5vw,16px)}
h1{font-weight:600;font-size:clamp(30px,4vw,44px);line-height:1.06;letter-spacing:-.02em;text-wrap:balance;margin:0 0 12px;max-width:26ch}
h2{font-weight:600;font-size:26px;line-height:1.2;margin:0 0 4px;display:flex;flex-wrap:wrap;gap:4px 12px;align-items:baseline}
h3{font-weight:600;font-size:18px;margin:0}
.lead{font-size:17px;max-width:74ch;margin:0 0 14px}
.mute{color:var(--mute);font-size:14px;max-width:84ch;margin:0 0 14px}
.ask{display:grid;gap:8px;max-width:1240px;border:1.5px solid var(--ink);border-radius:10px;padding:14px 18px;margin:0 0 18px}
.ask p{margin:0}.ask [lang=ar]{font-size:17px;line-height:1.7}
.gc{color:var(--tag)}
.tag{flex:none;font:600 11px/1 Literata,serif;color:var(--tag);background:var(--hi);border:1px solid var(--tag);border-radius:4px;padding:3px 4px}
.prop,.apr{flex:none;font:italic 11px/1 Literata,serif;color:var(--acc);border:1px solid var(--acc);border-radius:999px;padding:2px 6px}.apr{color:var(--ok);border-color:var(--ok)}
.plan{display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,360px),1fr));gap:14px 22px;max-width:1240px}
.tg{border-top:1px solid var(--line);padding-top:8px}
.tgh{display:flex;flex-wrap:wrap;align-items:center;gap:4px 8px;color:var(--ink);text-decoration:none;font-weight:600;margin-bottom:8px}.tgh small{color:var(--mute);font-weight:400}
.tiles{display:flex;flex-wrap:wrap;gap:9px}
.tile{position:relative;width:36px;height:36px;display:grid;place-items:center;border:1.5px solid var(--ink);border-radius:8px;color:var(--ink);text-decoration:none;font-size:13px}
.tile.per{border-style:dashed;border-color:var(--mute)}
.tile.off>svg,.tile.off>b{opacity:.38}
.tile.gone{opacity:.55}.tile.gone::after{content:"";position:absolute;inset:-3px;background:linear-gradient(to top right,transparent 46%,var(--tag) 46% 54%,transparent 54%)}
.tile:focus-visible,.ck input:focus-visible,button:focus-visible,a:focus-visible{outline:2px solid var(--acc);outline-offset:2px}
.rv{position:absolute;top:-8px;right:-8px;min-width:17px;height:17px;border-radius:4px;background:var(--tag);color:var(--bg);font:600 11px/17px Literata,serif;font-style:normal;text-align:center}
.legend{display:flex;flex-wrap:wrap;gap:8px 20px;font-size:14px;color:var(--mute);max-width:1240px;margin:14px 0 0}.legend>span{display:flex;align-items:center;gap:8px}
.legend .tile{width:24px;height:24px}
.i{width:16px;height:16px;flex:none}.i.inl{width:14px;height:14px;vertical-align:-2px;margin:0 1px}
.nav{display:flex;flex-wrap:wrap;gap:6px 18px;font-size:15px;padding-block:10px;border-block:1px solid var(--line);background:var(--bg)}
@media(min-width:900px){.nav{position:sticky;top:0;z-index:2}}
.chg-list{max-width:84ch;margin:0;padding-left:20px;display:grid;gap:6px}.chg-list span{color:var(--mute)}
.pc{max-width:1240px;border-top:1px solid var(--line);padding-top:14px;margin-top:18px}
.ph{display:flex;flex-wrap:wrap;align-items:center;gap:6px 10px}
.what{margin:8px 0 6px;max-width:84ch;color:var(--mute);font-size:15px}
.rec{margin:0 0 10px;max-width:90ch}.rec .why,.why{color:var(--mute)}
.vd{font-size:13px;border-radius:999px;padding:1px 10px;border:1px solid var(--ok);color:var(--ok)}.vd.chg{border-color:var(--tag);color:var(--tag)}.vd i{font-style:normal}
.ck{display:inline-flex;align-items:center;gap:6px;min-height:44px;font-size:14px;cursor:pointer;margin-left:auto}td .ck{margin:0}
.ck input{width:20px;height:20px;accent-color:var(--tag);margin:0}
.scroll{overflow-x:auto;padding:2px 0 8px}
table{border-collapse:collapse;width:100%;font-size:15px}
th,td{text-align:start;vertical-align:top;padding:7px 9px;border-bottom:1px solid var(--line)}
thead th{font-size:13px;color:var(--mute);font-weight:400;white-space:nowrap}
td.rid{white-space:nowrap;color:var(--tag);font-weight:600;font-size:14px}
td.gl{white-space:nowrap}td.gl .i{margin-right:4px}
td.src{font-size:13px;color:var(--mute);min-width:150px}td.nt{min-width:220px}
.chip{display:inline-block;font-size:13px;border-radius:999px;padding:1px 9px;border:1px solid var(--line);white-space:nowrap;text-decoration:none}
.chip.fixed{border-color:var(--ink)}.chip.per{border-style:dashed}.chip.on{color:var(--ok);border-color:var(--ok)}.chip.off{color:var(--mute)}
s.chip{opacity:.6;text-decoration:line-through}.to{font-size:12px;color:var(--mute)}
small.was,small.why{display:block;color:var(--mute);font-size:13px;margin-top:3px}.mute2{color:var(--mute)}
.new-t,.gone-t{font-size:12px;color:var(--tag);border:1px solid var(--tag);border-radius:4px;padding:0 5px;white-space:nowrap}
tr.chg td.rid::after{content:" Δ"}tr.add td.rid::after{content:" +"}tr.gone td:not(:first-child){opacity:.6}
tr.picked>td,.pc.picked>.ph{background:var(--hi)}
.bar{position:fixed;left:0;right:0;bottom:0;z-index:3;display:flex;flex-wrap:wrap;align-items:center;gap:8px 14px;padding:10px max(5vw,16px);background:var(--bg);border-top:1.5px solid var(--ink)}
.bar[hidden]{display:none}
.bar b{font-weight:600}.bar #bar-list{color:var(--tag);overflow-wrap:anywhere}
button{font:15px Literata,serif;min-height:44px;padding:6px 14px;border-radius:8px;border:1.5px solid var(--ink);background:var(--bg);color:var(--ink);cursor:pointer}
button.pri{background:var(--ink);color:var(--bg)}
#bar-out{flex:1 1 100%;font:15px Literata,serif;min-height:66px;padding:8px;border:1px solid var(--line);border-radius:8px;background:var(--soft);color:var(--ink)}
#bar-said{font-size:14px;color:var(--mute)}
.foot{color:var(--mute);font-size:14px;max-width:90ch}.foot p{margin:0 0 8px}
@media(max-width:600px){table{font-size:13px}.stack thead{display:none}.stack tr{display:grid;padding-block:10px;border-bottom:1px solid var(--line)}.stack td{display:flow-root;border:0;padding:3px 0;padding-inline-start:7em;text-align:start}.stack td::before{content:attr(data-l);float:inline-start;width:6.5em;margin-inline-start:-7em;white-space:normal;color:var(--mute)}.stack td:empty{display:none}td.src,td.nt{min-width:0}.ck{margin-left:0}}
"""
STACK = ("<script>new MutationObserver(()=>{for(const c of document.querySelectorAll('.stack td:not([data-l])'))"
         "{let i=0,p=c;while(p=p.previousElementSibling)i+=p.colSpan;c.dataset.l=c.closest('table').rows[0].cells[i]?.textContent||''}})"
         ".observe(document,{childList:true,subtree:true})</script>")
SCRIPT = """<script>
{
const KEY = 'mbiw-step1-buttons-v1';
const boxes = [...document.querySelectorAll('input[data-id]')];
const bar = document.getElementById('bar'), n = document.getElementById('bar-n'), list = document.getElementById('bar-list');
const out = document.getElementById('bar-out'), said = document.getElementById('bar-said');
let saved = [];
try { saved = JSON.parse(localStorage.getItem(KEY) || '[]'); } catch (err) { saved = []; }
for (const b of boxes) if (saved.includes(b.dataset.id)) b.checked = true;
const picked = () => boxes.filter(b => b.checked);
const text = () => 'mbi-window button list, step 1 of Xadd-in#306: I accept every recommendation except these rows: '
  + picked().map(b => b.dataset.id + ' ' + b.dataset.name).join('; ') + '. Instead I want: ';
const show = () => {
  const p = picked();
  bar.hidden = !p.length;
  n.textContent = p.length === 1 ? '1 row to change:' : p.length + ' rows to change:';
  list.textContent = p.map(b => b.dataset.id).join(', ');
  for (const b of boxes) { const host = b.closest('tr') || b.closest('.pc'); if (host) host.classList.toggle('picked', b.checked); }
  try { localStorage.setItem(KEY, JSON.stringify(p.map(b => b.dataset.id))); } catch (err) {}
};
for (const b of boxes) b.addEventListener('change', () => { out.hidden = true; said.textContent = ''; show(); });
document.getElementById('bar-copy').addEventListener('click', async () => {
  const t = text();
  out.value = t; out.hidden = false; out.focus(); out.select();
  try { await navigator.clipboard.writeText(t); said.textContent = 'Copied. Paste it in the chat, then add what you want instead.'; }
  catch (err) { said.textContent = 'This page cannot copy here. The text is selected below: press Ctrl+C.'; }
});
document.getElementById('bar-clear').addEventListener('click', () => {
  for (const b of boxes) b.checked = false;
  out.hidden = true; said.textContent = ''; show();
});
show();
}
</script>"""

page = f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>mbi-window button list</title>
<meta name="claude:search" content="A sign-off sheet for the buttons of a desktop window: every button drawn as a tile in its part, then one schedule per part with its scope, state, source and a recommendation. Changed rows carry a revision delta, added rows a plus, and dropped rows are struck through. Ticking rows builds a list of exceptions to copy.">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Literata:opsz,wght@7..72,400;7..72,600&family=Noto+Naskh+Arabic:wght@400;600&display=swap" rel="stylesheet">
<style>{CSS}</style>
{STACK}
</head>
<body>
<svg width="0" height="0" style="position:absolute" aria-hidden="true">{symbols}</svg>
<header class="band">
<h1>Every button of the window, each with my recommendation</h1>
<p class="lead">Step 1 of the window's plan {L306}. The parts map still marks {len(PROPOSED)} pieces proposed, and you have set the scope of {SET_BY_OWNER} of its {len(BUTTONS)} buttons. Here every piece and every button carries my recommendation.</p>
<div class="ask">
<p><b>My recommendation:</b> {e(summary_en)}</p>
<p><b>To answer:</b> accept them all in the chat, or tick <b>Change</b> on the rows you want different, then copy them with the bar that appears at the bottom.</p>
<p lang="ar" dir="rtl">{e(summary_ar)} للرد: وافق على الكل في المحادثة، أو علّم «Change» على ما تريده مختلفًا، ثم انسخه من الشريط السفلي.</p>
</div>
<div class="plan">{tally()}</div>
<div class="legend">
<span><span class="tile fixed on same"><b>A</b></span> fixed: the same in every product</span>
<span><span class="tile per on same"><b>A</b></span> per product: a product may drop it, hide it, or give it another job</span>
<span><span class="tile fixed off same"><b>A</b></span> inactive until decided</span>
<span><span class="tile fixed on chg"><b>A</b><i class="rv">Δ</i></span> changed from the proposal</span>
<span><span class="tile fixed on add"><b>A</b><i class="rv">+</i></span> added</span>
<span><span class="tile fixed on gone"><b>A</b></span> leaves</span>
</div>
</header>
<nav class="nav band" aria-label="Parts">{nav}<a href="#changed">What changed</a><a href="#sources">Sources</a></nav>
<section class="band" id="changed"><h2>What changed since the proposals</h2>
<p class="mute">The pieces and buttons were proposed on oxygen#5 on 2026-12-07. These decisions came after them, or were left out of the list, and each one moves a recommendation.</p>
<ul class="chg-list">{changed_html}</ul></section>
{"".join(groups_html)}
<section class="band" id="sources"><h2>Sources, and what happens next</h2><div class="foot">
<p>The pieces and buttons are read from the parts page's builder, <code>drafts/mbi-window/parts/build_parts_page.py</code>, so the two pages hold one list. The glyphs are Lucide 0.436.0, as the parts page draws them. C, the main area, holds no button of the window's own: its banners and states come with part 6.</p>
<p>Supabase and Microsoft: their comparison with Claude was shown with the roles {LCMP}. Its one open point, whether the status line's items open what they report, is asked with part 6. Every element of this list gets its own Supabase and Microsoft rows in step 5's reference map, before anything is drawn.</p>
<p>After your answer: the parts page takes the final list, the rows you accept are marked approved there, and the issue for part 5 {L267} gets the list as a table of each button, its part, its scope and its source.</p>
</div></section>
<div class="bar" id="bar" hidden><span aria-live="polite"><b id="bar-n"></b> <span id="bar-list"></span></span>
<button type="button" class="pri" id="bar-copy">Copy for the chat</button><button type="button" id="bar-clear">Clear</button>
<span id="bar-said" aria-live="polite"></span><textarea id="bar-out" hidden readonly aria-label="The rows to change, as text"></textarea></div>
{SCRIPT}
</body>
</html>
"""
OUT.write_text(page, encoding="utf-8", newline="\n")
print(f"wrote {OUT}: {len(PROPOSED)} pieces ({PC} changed); rows {N}; kept {len(KEEP)}, fixed {FIXED}, active {ACTIVE}")

# The list as the owner accepted it on 2026-12-12 (oxygen#5 -7645481726): every row above, and the one row the owner
# added the same day, a group of the product's own in the account menu just before Log out (Xadd-in#267 -7651630187).
# The sheet above stays as it was put to the owner, so it does not hold the row.
OWNER_ROW = {"piece": "G4", "name": "The product's own", "scope": PER, "state": ON, "owner": False,
             "source": "the owner {xac:267:7651630187}"}
ACCEPTED = []
for r in KEEP:
    if (r["piece"], r["name"]) == ("G4", "Log out"):
        ACCEPTED.append(OWNER_ROW)
    ACCEPTED.append(r)
count = {}
for r in ACCEPTED:
    count[r["piece"]] = count.get(r["piece"], 0) + 1
    r["id"] = f'{r["piece"]}.{count[r["piece"]]}'
A_FIXED = sum(r["scope"] == FIX for r in ACCEPTED)
A_ACTIVE = sum(r["state"] == ON for r in ACCEPTED)

lines = ["# mbi-window: the list of buttons, as the owner accepted it on 2026-12-12", "",
         "Step 1 of Xadd-in#306. The owner accepted every recommendation on 2026-12-12 (oxygen#5 -7645481726), "
         "and added one row the same day: G4.9, the product's own in the account menu, just before Log out (Xadd-in#267 -7651630187).",
         f"{len(ACCEPTED)} buttons: {A_FIXED} fixed and {len(ACCEPTED) - A_FIXED} per product, {A_ACTIVE} active and {len(ACCEPTED) - A_ACTIVE} inactive.", "",
         "| Row | Part | Button | Scope | State | Source |", "|---|---|---|---|---|---|"]
for r in ACCEPTED:
    cells = [r["id"], r["piece"], r["name"], SC[r["scope"]] + (" (owner)" if r["owner"] else ""), ST[r["state"]], plain(r["source"])]
    lines.append("| " + " | ".join(c.replace("|", "\\|") for c in cells) + " |")
MD_OUT.write_text("\n".join(lines) + "\n", encoding="utf-8", newline="\n")
print(f"wrote {MD_OUT}: {len(ACCEPTED)} rows")
