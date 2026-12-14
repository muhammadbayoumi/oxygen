"""The page for the owner's contrast choices in PR 3 of oxygen#9.

Where Mint, Supabase's own look, fails WCAG 2.2 AA, it draws Supabase's value beside each candidate,
and it lists the class of every pair. Run from anywhere:

    python -I drafts/oxygen-v01-plan/2026-12-12-mandates/build_page.py            # writes index.html
    python -I drafts/oxygen-v01-plan/2026-12-12-mandates/build_page.py --figures  # prints the figures

Every figure comes from Oxygen's own build and contrast gate (tools/oxygen/build.py and contrast.py),
applied to Supabase's values at its pin, so the page and the gate cannot disagree.
"""
from __future__ import annotations

import html
import json
import pathlib
import sys

HERE = pathlib.Path(__file__).resolve().parent
ROOT = HERE.parents[2]
sys.path.insert(0, str(ROOT / "tools"))
from oxygen import build, color, contract, contrast  # noqa: E402

THEMES = ("light", "dark")
RULES = contract.load(ROOT)
SUPABASE = {theme: build.system_values(ROOT, "supabase", theme) for theme in THEMES}
FLOOR = {name: spec["floor"] for name, spec in RULES.classes.items()}
# The approved mock-up's control edge for Mint: Supabase's input colour at a higher alpha
# (oxygen#7 at 8ea6705, drafts/mbi-window/mock-up/index.html:34, --ctl).
MOCK_EDGE_ALPHA = {"light": 0x80, "dark": 0x66}
ESC = html.escape


# ---- colours ------------------------------------------------------------------------------------

def own(theme: str, role: str) -> color.Color:
    return SUPABASE[theme]["color." + role]


def tint(colour: color.Color, byte: int) -> color.Color:
    """The same colour at another alpha, given as the byte its hex writes."""
    return color.Color(colour.space, colour.components, byte / 255, colour.rgb)


def oklch_lightness(colour: color.Color, lightness: float) -> color.Color:
    _, chroma, hue = colour.components
    return color.oklch(lightness, chroma, hue)


def hsl_lightness(colour: color.Color, lightness: float) -> color.Color:
    hue, saturation, _ = colour.components
    return color.hsl(hue, saturation, lightness)


def values_with(theme: str, changes: dict) -> dict:
    values = dict(SUPABASE[theme])
    values.update({"color." + role: value for role, value in changes.items()})
    return values


def measure(values: dict, role: str, on: list[str], against: list[str] | None = None) -> tuple[float, str, str]:
    """(ratio, the role as drawn, what it is read against), as the gate computes them."""
    pair = {"on": ["color." + name for name in on]}
    if against:
        pair["against"] = ["color." + name for name in against]
    return contrast.pair_ratio(values, "color." + role, pair)


def plate(values: dict, *stack: str) -> str:
    return contrast.flatten(values, ["color." + name for name in stack]).hex[:7]


def asserted_pairs_of(values: dict, theme: str, role: str) -> list:
    """Every asserted pair of the contract in which the role is drawn or is part of the plate."""
    name = "color." + role
    return [result for result in contrast.measure(values, RULES, theme)
            if result.floor is not None and (result.role == name or name in result.on or name in result.against)]


def first_passing(theme: str, role: str, candidates, extra: dict | None = None) -> color.Color:
    for candidate in candidates:
        values = values_with(theme, {**(extra or {}), role: candidate})
        if all(result.passed for result in asserted_pairs_of(values, theme, role)):
            return candidate
    raise SystemExit(f"no candidate for {role} passes in {theme}")


# ---- the candidates -----------------------------------------------------------------------------

WARNING = own("light", "warning")          # oklch(0.68 0.14 75)
WARNING_600 = own("light", "warning-600")  # hsl(30.3 80.3% 47.8%)
# The lightest amber at a step of 0.0005 in OKLCH lightness with which every asserted pair passes.
WARNING_DARKER = first_passing("light", "warning", (oklch_lightness(WARNING, round(WARNING.components[0] - step * 0.0005, 4))
                                                    for step in range(1, 400)))
# The lightest warning-600 at a step of 0.1 in HSL lightness with which the glyph on its tile passes.
WARNING_600_DARKER = first_passing("light", "warning-600", (hsl_lightness(WARNING_600, round(WARNING_600.components[2] - step * 0.1, 1))
                                                            for step in range(1, 400)))
# Amber words: the lightest amber at the same step that reads 4.5:1 on the canvas.
CANVAS = own("light", "background").hex[:7]
WARNING_WORDS = next(candidate for candidate in (oklch_lightness(WARNING, round(WARNING.components[0] - step * 0.0005, 4))
                                                 for step in range(1, 800))
                     if contrast.ratio(candidate.hex[:7], CANVAS) >= FLOOR["text"])


def thinnest_edge(theme: str) -> color.Color:
    edge = own(theme, "input")
    start = round(edge.alpha * 255) + 1
    return first_passing(theme, "input", (tint(edge, byte) for byte in range(start, 256)))


CHOICES = {
    "ring": {
        "A": {theme: {"ring": own(theme, "brand-link")} for theme in THEMES},
        "B": {"light": {"ring": own("light", "brand-link")}, "dark": {}},
    },
    "edge": {
        "A": {theme: {"input": tint(own(theme, "input"), MOCK_EDGE_ALPHA[theme]),
                      "border-control-hover": own(theme, "tertiary-foreground")} for theme in THEMES},
        "B": {theme: {"input": own(theme, "tertiary-foreground"),
                      "border-control-hover": own(theme, "muted-foreground")} for theme in THEMES},
        "C": {theme: {"input": thinnest_edge(theme),
                      "border-control-hover": own(theme, "tertiary-foreground")} for theme in THEMES},
    },
    "warning": {
        "A": {"light": {"warning": WARNING_DARKER, "warning-600": WARNING_600_DARKER}, "dark": {}},
        "B": {"light": {}, "dark": {}},
        "C": {"light": {"warning": WARNING_WORDS, "warning-foreground": own("light", "foreground-contrast"),
                        "warning-600": WARNING_600_DARKER}, "dark": {}},
    },
}
RECOMMENDED = {theme: {**CHOICES["ring"]["A"][theme], **CHOICES["edge"]["A"][theme], **CHOICES["warning"]["A"][theme]}
               for theme in THEMES}
# Where a value is another role's own value, the mandate says so (its composition).
BORROWED = {"ring": "brand-link"}


def borrowed_from(theme: str, role: str, value: color.Color) -> str | None:
    for name in ("brand-link", "tertiary-foreground", "muted-foreground", "foreground-contrast"):
        if own(theme, name).hex == value.hex:
            return name
    return None


# ---- figures ------------------------------------------------------------------------------------

def fmt(ratio: float, floor: float | None = None) -> str:
    near = floor is not None and abs(ratio - floor) < 0.01
    return f"{ratio:.3f}" if near else f"{ratio:.2f}"


def verdict(ratio: float, floor: float | None) -> str:
    if floor is None:
        return "reported"
    return "passes" if ratio >= floor else "fails"


def mark(ratio: float, floor: float | None) -> str:
    word = verdict(ratio, floor)
    css = {"passes": "pass", "fails": "fail", "reported": "mute"}[word]
    return f'<span class="{css}">{fmt(ratio, floor)} {word}</span>'


def figures() -> dict:
    out = {"candidates": {}, "failing": {}}
    for theme in THEMES:
        out["failing"][f"supabase.{theme}"] = [
            f"{result.role} on {'/'.join(result.on)}: {fmt(result.ratio, result.floor)}"
            for result in contrast.measure(SUPABASE[theme], RULES, theme) if not result.passed]
        out["failing"][f"recommended.{theme}"] = [
            f"{result.role} on {'/'.join(result.on)}: {fmt(result.ratio, result.floor)}"
            for result in contrast.measure(values_with(theme, RECOMMENDED[theme]), RULES, theme) if not result.passed]
    for choice, options in CHOICES.items():
        for option, themes in options.items():
            for theme, changes in themes.items():
                values = values_with(theme, changes)
                for role, value in changes.items():
                    out["candidates"][f"{choice} {option} {theme} {role}"] = {
                        "replaces": own(theme, role).hex, "value": value.hex, "space": value.space,
                        "components": [round(part, 4) for part in value.components],
                        "borrowed_from": borrowed_from(theme, role, value),
                        "pairs": {f"{'/'.join(result.on)}": fmt(result.ratio, result.floor)
                                  for result in asserted_pairs_of(values, theme, role)}}
    light = values_with("light", CHOICES["warning"]["C"]["light"])
    out["warning words, option C"] = fmt(contrast.ratio(WARNING_WORDS.hex[:7], CANVAS))
    out["warning ink on its fill, option C"] = fmt(measure(light, "warning-foreground", ["warning"])[0])
    return out


# ---- drawings -----------------------------------------------------------------------------------

def glyph(fill: str, cut: str, size: int = 16) -> str:
    """A warning mark: a disc with an exclamation cut out of it, drawn for this page."""
    return (f'<svg viewBox="0 0 16 16" width="{size}" height="{size}" aria-hidden="true">'
            f'<circle cx="8" cy="8" r="7" fill="{fill}"/><rect x="7.2" y="3.8" width="1.6" height="5.2" rx=".8" fill="{cut}"/>'
            f'<circle cx="8" cy="11.6" r="1.05" fill="{cut}"/></svg>')


def tile(back: str, front: str) -> str:
    return (f'<span class="tile" style="background:{back}">'
            f'<svg viewBox="0 0 16 16" width="12" height="12" aria-hidden="true"><path d="M8 1.6 15 14.2H1z" fill="{front}"/>'
            f'<rect x="7.25" y="5.6" width="1.5" height="4.6" rx=".75" fill="{back}"/><circle cx="8" cy="12.1" r=".95" fill="{back}"/></svg></span>')


POINTER = ('<svg class="ptr" viewBox="0 0 12 18" width="12" height="18" aria-hidden="true">'
           '<path d="M1 1v14l3.6-3.4 2.6 5.6 2.2-1-2.6-5.4H12z" fill="#000" stroke="#fff" stroke-width="1"/></svg>')


def paint(theme: str, values: dict) -> dict:
    light = theme == "light"
    return {
        "bg": plate(values, "background"), "card": plate(values, "card"), "menu": plate(values, "secondary"),
        "sheet": plate(values, "popover"),
        "fg": measure(values, "foreground", ["background"])[1],
        "muted": measure(values, "muted-foreground", ["background"])[1],
        "ter": measure(values, "tertiary-foreground", ["background"])[1],
        "field": plate(values, "field", "background"), "raised": plate(values, "control-raised", "background"),
        "edge": measure(values, "input", ["field", "background"])[1],
        "edge_raised": measure(values, "input", ["control-raised", "background"])[1],
        "hover": measure(values, "border-control-hover", ["field", "background"])[1],
        "ring": measure(values, "ring", ["background"])[1],
        "primary": plate(values, "brand-400" if light else "brand-500"),
        "warning": measure(values, "warning", ["background"])[1],
        "w600": plate(values, "warning-600"), "w200": measure(values, "warning-200", ["warning-600"])[1],
        "wink": measure(values, "warning-foreground", ["warning"])[1],
        "wbutton": plate(values, "warning-300" if light else "warning-400"),
    }


def dialog(theme: str, values: dict, caption: str) -> str:
    p = paint(theme, values)
    light = theme == "light"
    figures_shown = [
        ("1", "edge at rest", measure(values, "input", ["field", "background"], ["background"])[0], FLOOR["non-text"]),
        ("2", "edge under the pointer", measure(values, "border-control-hover", ["field", "background"], ["background"])[0], FLOOR["non-text"]),
        ("3", "warning glyph on its tile", measure(values, "warning-200", ["warning-600"])[0], FLOOR["non-text"]),
        ("4", "focus ring", measure(values, "ring", ["background"])[0], FLOOR["focus"]),
    ]
    rows = "".join(f'<li><b class="n">{number}</b> {ESC(name)}: {mark(ratio, floor)}</li>' for number, name, ratio, floor in figures_shown)
    return f'''<figure class="spec">
 <div class="dlg" style="background:{p["bg"]};color:{p["fg"]}" role="img" aria-label="{ESC(caption)}: a dialog drawn with these values">
  <b class="dt">Save a copy</b>
  <span class="fl" style="color:{p["muted"]}">File name</span>
  <span class="fd" style="background:{p["field"]};border-color:{p["edge"]}">Schedule 2026<b class="n">1</b></span>
  <span class="fl" style="color:{p["muted"]}">Sheet</span>
  <span class="fd" style="background:{p["field"]};border-color:{p["hover"]};color:{p["ter"]}">Choose a sheet{POINTER}<b class="n">2</b></span>
  <span class="wl">{tile(p["w600"], p["w200"])}<span>A file with this name exists.</span><b class="n">3</b></span>
  <span class="bt"><span class="b0">Cancel</span><span class="b1" style="background:{p["primary"]};color:{p["fg"]};outline-color:{p["ring"]}">Save</span><b class="n">4</b></span>
 </div>
 <figcaption><b>{ESC(caption)}</b> <span class="mute">{"light" if light else "dark"} theme</span><ul class="figs">{rows}</ul></figcaption>
</figure>'''


def ring_plate(theme: str, values: dict) -> str:
    p = paint(theme, values)
    ratios = [(name, measure(values, "ring", [plate_role])[0]) for name, plate_role in
              (("canvas", "background"), ("card", "card"), ("menu", "secondary"), ("sheet", "popover"))]
    shown = " · ".join(f"{name} {mark(ratio, FLOOR['focus'])}" for name, ratio in ratios)
    return (f'<div class="pl" style="background:{p["bg"]};color:{p["fg"]}"><span class="b1" style="background:{p["primary"]};'
            f'color:{p["fg"]};outline-color:{p["ring"]}">Save</span></div><p class="pr"><b>{theme.title()}</b>: {shown}</p>')


def edge_plate(theme: str, values: dict) -> str:
    p = paint(theme, values)
    rest = measure(values, "input", ["field", "background"], ["background"])[0]
    raised = measure(values, "input", ["control-raised", "background"], ["background"])[0]
    hover = measure(values, "border-control-hover", ["field", "background"], ["background"])[0]
    floor = FLOOR["non-text"]
    return (f'<div class="pl col" style="background:{p["bg"]};color:{p["fg"]}">'
            f'<span class="fd" style="background:{p["field"]};border-color:{p["edge"]}">Schedule 2026</span>'
            f'<span class="fd" style="background:{p["raised"]};border-color:{p["edge_raised"]};color:{p["ter"]}">Choose ▾</span>'
            f'<span class="fd" style="background:{p["field"]};border-color:{p["hover"]}">Schedule 2026{POINTER}</span></div>'
            f'<p class="pr"><b>{theme.title()}</b>: field {mark(rest, floor)} · select {mark(raised, floor)} · '
            f'under the pointer {mark(hover, floor)}</p>')


def warning_plate(theme: str, values: dict, option: str) -> str:
    p = paint(theme, values)
    light = theme == "light"
    floor = FLOOR["non-text"]
    button = "warning-300" if light else "warning-400"
    words_amber = option in ("today", "C")
    words = p["warning"] if words_amber else p["fg"]
    words_ratio = measure(values, "warning" if words_amber else "foreground", ["background"])[0]
    if option == "B":
        bare = f'{tile(p["w600"], measure(values, "warning-foreground", ["warning-600"])[1])}'
        bare_figure = "no bare icon"
        icon_on_button, icon_ratio = p["fg"], measure(values, "foreground", [button])[0]
        tile_front, tile_ratio = measure(values, "warning-foreground", ["warning-600"])[1], measure(values, "warning-foreground", ["warning-600"])[0]
    else:
        bare = glyph(p["warning"], p["bg"])
        bare_figure = f'bare icon {mark(measure(values, "warning", ["background"])[0], floor)}'
        icon_on_button, icon_ratio = measure(values, "warning", [button])[1], measure(values, "warning", [button])[0]
        tile_front, tile_ratio = p["w200"], measure(values, "warning-200", ["warning-600"])[0]
    ink_ratio = measure(values, "warning-foreground", ["warning"])[0]
    return (f'<div class="pl col" style="background:{p["bg"]};color:{p["fg"]}">'
            f'<span class="wl">{bare}<span style="color:{words}">A file with this name exists.</span></span>'
            f'<span class="wl">{tile(p["w600"], tile_front)}<span>Unsaved changes are kept.</span></span>'
            f'<span class="row"><span class="b1 wb" style="background:{p["wbutton"]};color:{p["fg"]}">{glyph(icon_on_button, p["wbutton"], 14)} Replace</span>'
            f'<span class="chip" style="background:{measure(values, "warning", ["background"])[1]};color:{p["wink"]}">Warning</span></span></div>'
            f'<p class="pr"><b>{theme.title()}</b>: words {mark(words_ratio, FLOOR["text"])} · {bare_figure} · '
            f'glyph on the tile {mark(tile_ratio, floor)} · icon on the button {mark(icon_ratio, floor)} · '
            f'ink on the fill {mark(ink_ratio, FLOOR["text"])}</p>')


# ---- the class sheet ----------------------------------------------------------------------------

# Rows of the design reference's section 8 that the contract does not hold, with the reference's figures.
LEFT_OUT = [
    ("T21", "warning as words on the canvas", "2.89", "9.67",
     "Choice 3: the words take foreground, as Supabase's own warning Alert writes them. Under option C it joins at 4.5:1."),
    ("T24", "brand-default as words", "1.96", "9.25",
     "Green words are brand-link (T25), Supabase's own green text that meets contrast."),
    ("T34", "foreground on the success Admonition's tint", "18.91", "13.49",
     "Its plate is a brand tint no role holds; the pair comes with the role, when a product first draws it."),
    ("T35", "warning-600 words on the warning badge's tint", "2.73", "5.79",
     "A tint no role holds; it fails in light, so its picture comes with the role."),
    ("T36", "destructive words on the destructive badge's tint", "5.02", "6.72", "A tint no role holds."),
    ("T37", "brand-600 words on the success badge's tint", "4.82", "9.92", "A tint no role holds."),
    ("T39", "a menu's shortcut: muted-foreground at 60 %", "3.19", "4.02",
     "No menu shows a shortcut yet; it fails in both themes, so its picture comes with the first one."),
    ("T40", "a disabled control: foreground at 50 %", "3.88", "4.77",
     "Exempt: SC 1.4.3 does not apply to an inactive control."),
    ("N4", "border-overlay, a menu's frame", "1.39", "1.42", "No role yet."),
    ("N5", "border-stronger, a highlighted border", "1.55", "1.62", "No role yet."),
    ("N11", "tertiary-foreground icons on the default button", "5.40", "6.18", "The default button's fill has no role yet."),
    ("N15", "tertiary-foreground, a select's chevron", "5.40", "6.23", "Held as T15, at the stricter text floor."),
    ("N16", "tertiary-foreground, an icon tinted like text", "5.40", "6.52", "Held as T11, at the stricter text floor."),
    ("N23", "the success glyph on its tile", "1.99", "5.55",
     "No success tile yet; the reference's DC-A1 puts a success glyph in primary-foreground on primary (T17)."),
    ("N24", "foreground marks on the canvas: a tab's underline, a checked box", "20.28", "15.99", "Held as T1."),
    ("N25", "a checkbox's edge", "1.41", "1.48",
     "Checkboxes, switches and radio buttons stay native in Xadd-in, so Windows draws them (reference section 8.4); "
     "each pair comes with the first product that draws one."),
    ("N26", "a switch's track when on", "1.96", "9.25", "As N25."),
    ("N27", "a switch's thumb on its track", "1.99", "2.00", "As N25."),
    ("N28", "a switch's track when off", "1.09", "1.12", "As N25."),
    ("N29", "a switch's thumb when off", "4.95", "5.84", "As N25."),
    ("N30", "a radio button's edge and dot", "1.99", "9.12", "As N25."),
    ("N31", "a dialog's close X at rest: foreground at 20 %", "1.59", "1.77",
     "A tint no role holds; the reference's DC-C4 rests the X in tertiary-foreground, held as T11."),
    ("N32", "a sheet's close X: foreground at 70 %", "8.19", "7.77", "A tint no role holds."),
]


def short(role_id: str) -> str:
    return role_id.split(".", 1)[1]


def split_where(where: str) -> tuple[str, str]:
    head, _, cited = where.rpartition(" (")
    return (head, cited.rstrip(")")) if head else (where, "")


def sheet_rows() -> tuple[str, dict]:
    rows, counts = [], {}
    after = {theme: values_with(theme, RECOMMENDED[theme]) for theme in THEMES}
    for role in RULES.roles:
        for pair in role.get("pairs", []):
            floor = FLOOR[pair["class"]]
            counts[pair["class"]] = counts.get(pair["class"], 0) + 1
            cells = []
            for theme in THEMES:
                if pair.get("appearance") not in (None, theme):
                    cells.append('<td class="mute">-</td>')
                    continue
                before = contrast.pair_ratio(SUPABASE[theme], role["id"], pair)[0]
                now = contrast.pair_ratio(after[theme], role["id"], pair)[0]
                if fmt(before, floor) == fmt(now, floor):
                    cells.append(f"<td>{mark(now, floor)}</td>")
                else:
                    cells.append(f'<td><s class="mute">{fmt(before, floor)}</s> → {mark(now, floor)}</td>')
            backdrop = " over ".join(short(name) for name in pair["on"])
            if pair.get("against"):
                backdrop += f", read against {' over '.join(short(name) for name in pair['against'])}"
            where, cited = split_where(pair["where"])
            label = ", ".join(pair.get("ref", [])) or "-"
            rows.append(f'<tr><td><b>{ESC(label)}</b> {ESC(short(role["id"]))} <span class="mute">on {ESC(backdrop)}</span></td>'
                        f'<td>{ESC(pair["class"])}{"" if floor is None else f" {floor:g}:1"}</td>{"".join(cells)}'
                        f'<td>{ESC(where)} <code>{ESC(cited)}</code></td></tr>')
    return "".join(rows), counts


def left_out_rows() -> str:
    return "".join(f'<tr><td><b>{ESC(ref)}</b> {ESC(what)}</td><td>{ESC(light)}</td><td>{ESC(dark)}</td><td>{ESC(why)}</td></tr>'
                   for ref, what, light, dark, why in LEFT_OUT)


# ---- the page -----------------------------------------------------------------------------------

STYLE = """
:root{color-scheme:light dark;--bg:light-dark(#ffffff,#111214);--ink:light-dark(#15171a,#eceef0);--mute:light-dark(#555c66,#a6adb6);--rule:light-dark(#d8dce2,#2c3036);--panel:light-dark(#f6f7f9,#191b1e);--you:light-dark(#1546c7,#7ea3ff);--you-ink:light-dark(#ffffff,#0b1020);--bad:light-dark(#b42318,#ff8b80);--good:light-dark(#11703f,#5fd38d)}
:root[data-theme=light]{color-scheme:light}
:root[data-theme=dark]{color-scheme:dark}
*{box-sizing:border-box;min-width:0}
body{margin:0;background:var(--bg);color:var(--ink);font:16px/1.55 "IBM Plex Sans",system-ui,"Segoe UI",sans-serif;overflow-x:clip}
.band{padding:clamp(24px,4vw,56px) max(5vw,16px)}
.wrap{max-width:1240px;margin:0 auto}
h1{font-size:clamp(30px,4.2vw,46px);line-height:1.08;letter-spacing:-.02em;margin:0 0 14px;text-wrap:balance;font-weight:700}
h2{font-size:clamp(22px,2.6vw,30px);line-height:1.15;letter-spacing:-.01em;margin:0 0 6px;font-weight:700}
h3{font-size:17px;margin:0 0 6px;font-weight:600}
p{margin:0 0 10px;max-width:76ch}
code{font-family:"IBM Plex Mono",ui-monospace,Consolas,monospace;font-size:.84em;overflow-wrap:anywhere}
.lede{font-size:18px;max-width:70ch}
.mute{color:var(--mute)}
.pass{color:var(--good);font-weight:600;white-space:nowrap}
.fail{color:var(--bad);font-weight:600;white-space:nowrap}
.head{display:grid;grid-template-columns:minmax(0,1fr) auto;gap:24px;align-items:start}
.block{border:1.5px solid var(--ink);font-size:13px;min-width:240px}
.block div{display:grid;grid-template-columns:6.5em 1fr;border-top:1px solid var(--rule);padding:5px 10px}
.block div:first-child{border-top:0}
@media(max-width:760px){.head{grid-template-columns:1fr}.block{min-width:0}}
.specs{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:16px;margin-top:22px}
@media(max-width:1100px){.specs{grid-template-columns:repeat(2,minmax(0,1fr))}}
@media(max-width:600px){.specs{grid-template-columns:1fr}}
.spec{margin:0}
.spec figcaption{font-size:14px;margin-top:8px}
.figs{list-style:none;margin:6px 0 0;padding:0;font-size:13px}
.figs li{margin:2px 0}
.n{display:inline-grid;place-items:center;width:18px;height:18px;border-radius:50%;background:var(--you);color:var(--you-ink);font:700 11px/1 "IBM Plex Sans",sans-serif;margin-left:6px;flex:none}
.dlg{border-radius:10px;padding:16px;display:grid;gap:6px;font:13px/1.35 "Segoe UI",system-ui,sans-serif;box-shadow:0 1px 3px #0003;border:1px solid #8884}
.dt{font-size:15px;margin-bottom:4px}
.fl{font-size:12px}
.fd{display:flex;align-items:center;gap:6px;border:1px solid;border-radius:6px;padding:6px 8px;position:relative}
.fd .ptr{position:absolute;right:30px;top:12px}
.wl{display:flex;align-items:center;gap:8px;margin-top:4px}
.tile{display:inline-grid;place-items:center;width:18px;height:18px;border-radius:3px;flex:none}
.bt{display:flex;align-items:center;justify-content:flex-end;gap:10px;margin-top:8px}
.b0{padding:5px 10px}
.b1{padding:5px 14px;border-radius:6px;outline:2px solid;outline-offset:2px;font-weight:600}
.wb{outline:0;display:inline-flex;align-items:center;gap:6px}
.chip{padding:2px 8px;border-radius:4px;font-weight:600;font-size:12px}
.row{display:flex;flex-wrap:wrap;align-items:center;gap:12px;margin-top:6px}
.choice{border-top:1.5px solid var(--ink)}
.qn{font-size:14px;font-weight:600;color:var(--you);margin:0 0 4px}
.opts{display:grid;grid-template-columns:repeat(var(--n),minmax(0,1fr));gap:16px;margin-top:18px}
@media(max-width:1000px){.opts{grid-template-columns:repeat(2,minmax(0,1fr))}}
@media(max-width:640px){.opts{grid-template-columns:1fr}}
.opt{background:var(--panel);border:1px solid var(--rule);border-radius:6px;padding:16px;display:flex;flex-direction:column;gap:8px}
.opt.rec{border:2px solid var(--ink)}
.opt.now{border-style:dashed}
.badge{align-self:flex-start;font-size:12px;font-weight:600;padding:2px 8px;border-radius:3px;background:var(--ink);color:var(--bg)}
.badge.alt{background:transparent;color:var(--mute);border:1px solid var(--rule)}
.opt ul{margin:2px 0 0;padding-left:18px;font-size:14px}
.opt li{margin:3px 0}
.pl{border-radius:6px;padding:14px;display:flex;justify-content:center;align-items:center;min-height:70px;font:13px/1.35 "Segoe UI",system-ui,sans-serif;border:1px solid #8884}
.pl.col{flex-direction:column;align-items:stretch;gap:8px}
.pr{font-size:13px;margin:0}
.tablewrap{overflow-x:auto;margin-top:14px}
table{border-collapse:collapse;width:100%;font-size:14px}
th,td{text-align:left;vertical-align:top;padding:7px 8px;border-bottom:1px solid var(--rule)}
th{font-weight:600;border-bottom:1.5px solid var(--ink)}
td code{font-size:11.5px;color:var(--mute)}
.lst{margin:8px 0 0;padding-left:18px}
.lst li{margin:5px 0;max-width:80ch}
.foot{font-size:13px;color:var(--mute);border-top:1px solid var(--rule)}
@media(max-width:600px){table{font-size:13px}.stack thead{display:none}.stack tr{display:grid;padding-block:10px}.stack td{display:flow-root;border:0;padding:3px 0;padding-inline-start:7em;text-align:start}.stack td::before{content:attr(data-l);float:inline-start;width:6.5em;margin-inline-start:-7em;white-space:normal;color:var(--mute)}.stack td:empty{display:none}}
"""
LABEL_CELLS = ("<script>new MutationObserver(()=>{for(const c of document.querySelectorAll('.stack td:not([data-l])')){let i=0,p=c;"
               "while(p=p.previousElementSibling)i+=p.colSpan;c.dataset.l=c.closest('table').rows[0].cells[i]?.textContent||''}})"
               ".observe(document,{childList:true,subtree:true})</script>")


def option(kind: str, title: str, body: str, facts: list[str]) -> str:
    badge = {"rec": '<span class="badge">Recommended</span>', "alt": '<span class="badge alt">Other option</span>',
             "now": '<span class="badge alt">Supabase today</span>'}[kind]
    items = "".join(f"<li>{fact}</li>" for fact in facts)
    return f'<div class="opt {kind}">{badge}<h3>{title}</h3>{body}<ul>{items}</ul></div>'


def choice_ring() -> str:
    def plates(option_name):
        changes = CHOICES["ring"].get(option_name, {"light": {}, "dark": {}})
        return "".join(ring_plate(theme, values_with(theme, changes[theme])) for theme in THEMES)
    return "".join([
        option("now", "Its primary green at 55 %", plates("today"),
               ["<code>--ring</code> is <code>--primary</code> at 55 % (#45cd8e8c).", "Fails in light; dark passes by 0.38 at its lowest."]),
        option("rec", "A. brand-link in both themes", plates("A"),
               ["As the approved mock-up draws it.", "2 mandates, each Supabase's own brand-link: no new colour."]),
        option("alt", "B. brand-link in light only", plates("B"),
               ["Dark keeps Supabase's ring.", "1 mandate, Supabase's own brand-link."]),
    ])


def choice_edge() -> str:
    def plates(option_name):
        changes = CHOICES["edge"].get(option_name, {"light": {}, "dark": {}})
        return "".join(edge_plate(theme, values_with(theme, changes[theme])) for theme in THEMES)
    thin = {theme: CHOICES["edge"]["C"][theme]["input"] for theme in THEMES}
    return "".join([
        option("now", "Foreground at 14.5 % and 13.3 %", plates("today"),
               ["At rest <code>--input</code> #03030325, #eeefee22.", "Under the pointer <code>--border-control-hover</code> #0303034c, #eeefee47."]),
        option("rec", "A. The mock-up's edge", plates("A"),
               ["At rest, Supabase's input colour at 50 % in light and 40 % in dark (#03030380, #eeefee66), as the approved mock-up draws it.",
                "Under the pointer, Supabase's tertiary-foreground.", "4 mandates: 2 new alphas, 2 of Supabase's own values."]),
        option("alt", "B. Supabase's own greys", plates("B"),
               ["At rest tertiary-foreground, under the pointer muted-foreground.", "4 mandates, no new colour.",
                "Heavier than the mock-up, most of all in dark."]),
        option("alt", "C. The thinnest edge that passes", plates("C"),
               [f"At rest, Supabase's input colour at the lowest alpha that passes ({thin['light'].hex}, {thin['dark'].hex}).",
                "Under the pointer, tertiary-foreground.", "4 mandates: 2 new alphas, 2 of Supabase's own values."]),
    ])


def choice_warning() -> str:
    def plates(option_name, themes=("light",)):
        changes = CHOICES["warning"].get(option_name, {"light": {}, "dark": {}})
        return "".join(warning_plate(theme, values_with(theme, changes[theme]), option_name) for theme in themes)
    a = CHOICES["warning"]["A"]["light"]
    return "".join([
        option("now", "Amber on light plates", plates("today", THEMES),
               ["Words in <code>text-warning</code> are Supabase's own advice to use sparingly.", "Dark passes everything."]),
        option("rec", "A. Words in foreground; the amber a touch darker in light", plates("A"),
               ["Words in foreground, as Supabase's own warning Alert writes them.",
                f"warning {WARNING.hex} → {a['warning'].hex} (OKLCH lightness {WARNING.components[0]:g} → {a['warning'].components[0]:g}); "
                f"warning-600 {WARNING_600.hex} → {a['warning-600'].hex} (HSL lightness {WARNING_600.components[2]:g} → {a['warning-600'].components[2]:g}): "
                "the lightest values with which every glyph passes.", "Dark keeps Supabase's. 2 mandates."]),
        option("alt", "B. Composition only, no new value", plates("B", THEMES),
               ["Words in foreground; the icon always on its tile, its glyph in warning-foreground; the button's icon in its label's foreground.",
                "Changes the drawing in both themes: in dark the button's icon turns from amber to grey.", "No mandate."]),
        option("alt", "C. Amber words", plates("C"),
               [f"warning {WARNING.hex} → {WARNING_WORDS.hex}; the ink on the amber fill turns light (foreground-contrast); warning-600 as in A.",
                "The amber is visibly darker in light. 3 mandates."]),
    ])


def page() -> str:
    rows, counts = sheet_rows()
    total = sum(counts.values())
    failing = {theme: sum(not result.passed for result in contrast.measure(SUPABASE[theme], RULES, theme)) for theme in THEMES}
    mandates = sum(len(changes) for changes in RECOMMENDED.values())
    borrowed = sum(borrowed_from(theme, role, value) is not None for theme in THEMES for role, value in RECOMMENDED[theme].items())
    after = {theme: values_with(theme, RECOMMENDED[theme]) for theme in THEMES}
    specs = "".join([dialog("light", SUPABASE["light"], "Supabase today"), dialog("light", after["light"], "Recommended"),
                     dialog("dark", SUPABASE["dark"], "Supabase today"), dialog("dark", after["dark"], "Recommended")])
    classes = ", ".join(f"{count} {name}" for name, count in sorted(counts.items(), key=lambda item: -item[1]))
    tile_now = fmt(contrast.pair_ratio(after["light"], "color.warning-600", {"on": ["color.background"]})[0])
    return f'''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Mint contrast choices</title>
<meta name="claude:search" content="A decision sheet for the colours of a design system's first release. Where the borrowed look fails accessibility contrast, each failing colour is drawn beside its candidates as small interface specimens in light and dark, with the measured contrast ratio under each. A long table lists every colour pair and its contrast class.">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link href="https://fonts.googleapis.com/css2?family=IBM+Plex+Mono:wght@400&family=IBM+Plex+Sans:wght@400;600;700&display=swap" rel="stylesheet">
<style>{STYLE}</style>
{LABEL_CELLS}
</head>
<body>
<header class="band">
 <div class="wrap head">
  <div>
   <h1>Mint meets WCAG 2.2 AA with {mandates} changed values. Four choices are yours.</h1>
   <p class="lede">Supabase's own values fail {failing["light"] + failing["dark"]} of the contract's asserted pairs: {failing["light"]} in light, {failing["dark"]} in dark. Decision 0008 ships no pack under its floor, so each failing value is replaced by a mandate you choose here. Composition comes first, as your design rule asks: where one of Supabase's own values passes, it is offered before a new one. {borrowed} of the {mandates} recommended values are Supabase's own.</p>
  </div>
  <div class="block" aria-label="Sheet details">
   <div><b>Project</b><span>Oxygen</span></div>
   <div><b>Step</b><span>PR 3 of oxygen#9</span></div>
   <div><b>Look</b><span>Mint: Supabase at 86c813ec</span></div>
   <div><b>Rule</b><span>Decision 0008</span></div>
   <div><b>Date</b><span>2026-12-12</span></div>
  </div>
 </div>
 <div class="wrap">
  <div class="specs">{specs}</div>
  <p class="mute" style="font-size:13px;margin-top:12px">The specimen's words are this page's own; no product draws this dialog. The colours are the packs' exact values, and every figure is the contrast gate's.</p>
 </div>
</header>

<section class="band choice" id="ring">
 <div class="wrap">
  <p class="qn">Choice 1</p>
  <h2>The focus ring</h2>
  <p>A focus ring must reach 3:1 against the plate it is drawn on. Supabase's reads 1.47 on the light canvas (<code>supabase/packages/config/css/utilities.css@86c813ec:184-198</code>). The approved mock-up draws it in brand-link, Supabase's own "green text that meets contrast" (<code>apps/design-system/content/docs/typography.mdx@86c813ec:15</code>).</p>
  <div class="opts" style="--n:3">{choice_ring()}</div>
 </div>
</section>

<section class="band choice" id="edge">
 <div class="wrap">
  <p class="qn">Choice 2</p>
  <h2>A control's edge</h2>
  <p>A text field's edge is what shows it is a field, so it needs 3:1 against the canvas beside it (WCAG 2.2 Understanding Non-text Contrast, "Text input"). Under the pointer the edge still has to show the field, so it is held to the same floor ("Hover states"). Supabase's edges read 1.38 to 2.27.</p>
  <div class="opts" style="--n:4">{choice_edge()}</div>
 </div>
</section>

<section class="band choice" id="warning">
 <div class="wrap">
  <p class="qn">Choice 3</p>
  <h2>Warning, in light</h2>
  <p>Every glyph needs 3:1 and every word 4.5:1. In light, Supabase's amber falls short on light plates; dark passes everything. Supabase's own warning Alert already writes its words in foreground and keeps the amber for the tile (<code>packages/ui/src/components/shadcn/ui/alert.tsx@86c813ec:20-21</code>); options A and B do the same.</p>
  <div class="opts" style="--n:4">{choice_warning()}</div>
 </div>
</section>

<section class="band choice" id="classes">
 <div class="wrap">
  <p class="qn">Choice 4</p>
  <h2>The class of every pair</h2>
  <p>Decision 0008 makes each pair's class yours. The contract holds {total} pairs: {classes}. A decorative pair is measured and reported, never held to a floor. Each failing figure below shows Supabase's value struck through, then the recommended one.</p>
  <div class="opts" style="--n:2">
   {option("rec", "Accept the sheet as drawn", "<p>The classes below, with the rows the contract leaves out for the reasons given.</p>", ["One class follows WCAG's own example rather than a first reading: the warning tile's edge (N19) is reported, not held. The glyph on a tile is the graphic; the plate behind it does not decide what it means (Understanding Non-text Contrast, Figure 17). " + f"Under Choice 3's A it reads {tile_now} anyway."])}
   {option("alt", "Also hold the edge of every icon tile to 3:1", "<p>Stricter than WCAG's example.</p>", [f"N19 becomes non-text again. Under Choice 3's A or C it passes ({tile_now}); under B it fails in light (2.997) and needs a mandate of its own."])}
  </div>
  <div class="tablewrap"><table class="stack">
   <thead><tr><th>Pair</th><th>Class</th><th>Light</th><th>Dark</th><th>Where at Supabase's pin</th></tr></thead>
   <tbody>{rows}</tbody>
  </table></div>
  <h3 style="margin-top:28px">Rows the design reference measured that the contract leaves out</h3>
  <p class="mute">Figures are the reference's (<code>drafts/design-reference/XADDIN-DESIGN-REFERENCE.md</code>, sections 8.2 and 8.3), Supabase's values in light and dark.</p>
  <div class="tablewrap"><table class="stack">
   <thead><tr><th>Row</th><th>Light</th><th>Dark</th><th>Why it is not in the contract</th></tr></thead>
   <tbody>{left_out_rows()}</tbody>
  </table></div>
 </div>
</section>

<section class="band choice" id="later">
 <div class="wrap">
  <h2>Not in this pull request</h2>
  <ul class="lst">
   <li><b>The selection tint</b> the mock-up draws (#03030314, #edefee14) is a window role. It enters when the window first draws it (Xadd-in#306 step 6), with its picture then.</li>
   <li><b>Clay's pairs</b> come in PR 3b, after Clay's map.</li>
  </ul>
 </div>
</section>

<footer class="band foot">
 <div class="wrap">
  <p>Sources: WCAG 2.2, SC 1.4.3 and 1.4.11, and Understanding Non-text Contrast, read on 2026-12-10 (<code>sources/register.json</code>: wcag-2-2, wcag-understanding-non-text-contrast). Supabase at its pin 86c813ec, cited beside each pair. The approved mock-up: oxygen#7 at 8ea6705, <code>drafts/mbi-window/mock-up/index.html:34</code>. The rows left out, and DC-A1: <code>drafts/design-reference/XADDIN-DESIGN-REFERENCE.md</code>, section 8. Every other figure: <code>build_page.py</code> beside this page, which runs Oxygen's own contrast gate.</p>
 </div>
</footer>
</body>
</html>
'''


if __name__ == "__main__":
    if sys.argv[1:] == ["--figures"]:
        json.dump(figures(), sys.stdout, indent=1, ensure_ascii=False)
        sys.stdout.write("\n")
    else:
        (HERE / "index.html").write_text(page(), encoding="utf-8", newline="\n")
        print(f"wrote {(HERE / 'index.html').relative_to(ROOT).as_posix()}")
