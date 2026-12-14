"""The page for the owner's choices on Clay in PR 3b of oxygen#9.

Clay is mapped onto the contract's roles from the theme Claude publishes for the apps it embeds, the
orange and the dark of Anthropic's brand skill, and, where neither has the role, the mbi-window mock-up
the owner approved. Where that map fails WCAG 2.2 AA, the page draws each candidate beside the others.
Run from anywhere:

    python -I drafts/oxygen-v01-plan/2026-12-13-clay/build_page.py            # writes index.html
    python -I drafts/oxygen-v01-plan/2026-12-13-clay/build_page.py --figures  # prints the figures

Every ratio comes from Oxygen's own contrast gate (tools/oxygen/contrast.py) over the contract's pairs,
so the page and the gate cannot disagree.
"""
from __future__ import annotations

import html
import pathlib
import sys

HERE = pathlib.Path(__file__).resolve().parent
ROOT = HERE.parents[2]
sys.path.insert(0, str(ROOT / "tools"))
from oxygen import color, contract, contrast  # noqa: E402

THEMES = ("light", "dark")
RULES = contract.load(ROOT)
ESC = html.escape

# ---- the sources --------------------------------------------------------------------------------

THEME_PAGE = "https://claude.com/docs/connectors/building/mcp-apps/design-guidelines"
SKILL = "anthropics/skills@c82f95bc9d46711013adb11f692bcd915f559ce0:skills/brand-guidelines/SKILL.md"
MOCK = "the mbi-window mock-up the owner approved (oxygen#5 issuecomment-7474472239, version 1796626369-a2b2)"

# The page's "Style variables", read on 2026-12-13: (light, dark); a pair (hex, percent) where the page
# writes an alpha.
CLAUDE = {
    "color-background-primary": ("#FFFFFF", "#30302E"),
    "color-background-secondary": ("#F5F4ED", "#262624"),
    "color-background-tertiary": ("#FAF9F5", "#141413"),
    "color-background-danger": ("#F7ECEC", "#602A28"),
    "color-background-warning": ("#F6EEDF", "#483A0F"),
    "color-text-primary": ("#141413", "#FAF9F5"),
    "color-text-secondary": ("#3D3D3A", "#C2C0B6"),
    "color-text-tertiary": ("#73726C", "#9C9A92"),
    "color-text-inverse": ("#FFFFFF", "#141413"),
    "color-text-info": ("#3266AD", "#80AADD"),
    "color-text-danger": ("#7F2C28", "#EE8884"),
    "color-text-warning": ("#5A4815", "#D1A041"),
    "color-border-primary": (("#1F1E1D", 40), ("#DEDCD1", 40)),
    "color-border-tertiary": (("#1F1E1D", 15), ("#DEDCD1", 15)),
    "color-border-info": ("#4682D5", "#4682D5"),
    "color-border-danger": ("#A73D39", "#CD5C58"),
    "color-border-warning": ("#805C1F", "#A87829"),
    "color-ring-primary": (("#141413", 70), ("#FAF9F5", 70)),
}
BRAND = {"Orange": ("#d97757", 28), "Dark": ("#141413", 21)}  # value, line in SKILL
# The mock-up's own values (its --sel, --hover, --ctl and --ink), light and dark.
MOCKED = {"--sel": ("#1f1e1d14", "#faf9f51c"), "--hover": ("#1f1e1d0d", "#faf9f50f"),
          "--ctl": ("#1f1e1d80", "#faf9f566"), "--ink": ("#ae5630", "#d97757")}


def parse(text: str, percent: float | None = None) -> color.Color:
    digits = text.lstrip("#")
    red, green, blue = (int(digits[i:i + 2], 16) / 255 for i in (0, 2, 4))
    alpha = int(digits[6:8], 16) / 255 if len(digits) == 8 else (percent / 100 if percent is not None else 1.0)
    return color.srgb(red, green, blue, alpha)


def claude(name: str, theme: str) -> color.Color:
    value = CLAUDE[name][THEMES.index(theme)]
    return parse(*value) if isinstance(value, tuple) else parse(value)


def mocked(name: str, theme: str) -> color.Color:
    return parse(MOCKED[name][THEMES.index(theme)])


def brand(name: str) -> color.Color:
    return parse(BRAND[name][0])


# ---- the map ------------------------------------------------------------------------------------

# role -> (where it comes from, light and dark). "claude:<variable>", "brand:<name>" or "mock:<name>".
MAP = {
    "background": "claude:color-background-secondary",
    "foreground": "claude:color-text-primary",
    "foreground-contrast": "claude:color-text-inverse",
    "card": "claude:color-background-primary",
    "popover": "claude:color-background-primary",
    "secondary": "claude:color-background-primary",
    "tertiary": "mock:--sel",
    "muted": "mock:--hover",
    "accent": "mock:--hover",
    "muted-foreground": "claude:color-text-secondary",
    "tertiary-foreground": "claude:color-text-tertiary",
    "primary": "brand:Orange",
    "primary-foreground": "brand:Dark",
    "field": "claude:color-background-primary",
    "control-raised": "claude:color-background-primary",
    "warning": "claude:color-text-warning",
    "destructive": "claude:color-text-danger",
    "info": "claude:color-text-info",
    "warning-foreground": "claude:color-text-inverse",
    "destructive-foreground": "claude:color-text-inverse",
    "info-foreground": "claude:color-text-inverse",
    "border-destructive": "claude:color-border-danger",
    "border-warning": "claude:color-border-warning",
    "border-info": "claude:color-border-info",
    "border-brand": "brand:Orange",
    "border": "claude:color-border-tertiary",
    "input": "claude:color-border-primary",
    "border-control-hover": "claude:color-text-tertiary",
    "ring": "claude:color-ring-primary",
    "brand-link": "mock:--ink",
    "brand-default": "brand:Orange",
    "brand-600": "claude:color-text-primary",
    "brand-500": "brand:Orange",
    "brand-400": "brand:Orange",
    "brand-300": "brand:Orange",
    "brand-200": "brand:Orange",
    "warning-600": "claude:color-text-warning",
    "warning-500": "claude:color-border-warning",
    "warning-400": "claude:color-background-warning",
    "warning-300": "claude:color-background-warning",
    "warning-200": "claude:color-background-warning",
    "destructive-default": "claude:color-border-danger",
    "destructive-600": "claude:color-text-danger",
    "destructive-500": "claude:color-border-danger",
    "destructive-400": "claude:color-background-danger",
    "destructive-300": "claude:color-background-danger",
    "destructive-200": "claude:color-background-danger",
}
# The rows where the first reading (the closest variable by name) failed, and another of Claude's own
# variables passes: (role, the first reading, why it moved).
MOVED = [
    ("warning", "claude:color-border-warning", "on the warning plate in dark, 2.85:1"),
    ("warning-600", "claude:color-border-warning", "the warning plate against the tile's edge in dark, 2.85:1"),
    ("destructive-600", "claude:color-border-danger", "the destructive plate against the tile's edge in dark, 2.83:1"),
    ("brand-600", "mock:--ink", "the icon on the orange fill, 1.61:1 in light"),
]


def source_value(source: str, theme: str) -> color.Color:
    kind, name = source.split(":", 1)
    if kind == "claude":
        return claude(name, theme)
    if kind == "brand":
        return brand(name)
    return mocked(name, theme)


def map_values(theme: str) -> dict:
    return {"color." + role: source_value(source, theme) for role, source in MAP.items()}


# ---- the choices --------------------------------------------------------------------------------

# Each option: (label, what changes as {theme: {role: Color}}, where its value comes from).
CHOICES = [
    {
        "key": "canvas",
        "title": "The canvas",
        "question": "Which plate is the window's canvas?",
        "role": "background",
        "why": "The theme has three plates. The one nearest by name, its secondary, is a shade darker than "
               "the mock-up in light, and there a caption (the third tier of text) reads at 4.38:1, under 4.5.",
        "drawn": "caption",
        "options": [
            ("The mock-up's canvas: the tertiary plate in light, the secondary in dark",
             {"light": {"background": claude("color-background-tertiary", "light")}, "dark": {}},
             "color-background-tertiary in light (#FAF9F5) and color-background-secondary in dark (#262624), "
             "both Claude's; one mandate in light, composed from Claude's own variable"),
            ("The secondary plate in both", {"light": {}, "dark": {}},
             "color-background-secondary, as the map reads it"),
            ("The tertiary plate in both",
             {"light": {"background": claude("color-background-tertiary", "light")},
              "dark": {"background": claude("color-background-tertiary", "dark")}},
             "color-background-tertiary; the dark canvas becomes #141413, darker than the mock-up's"),
        ],
    },
    {
        "key": "ink-on-orange",
        "title": "Ink on the orange fill",
        "question": "What colour is the label on the orange button?",
        "role": "primary-foreground",
        "why": "White on Claude's orange reads at 3.12:1, under 4.5.",
        "drawn": "primary",
        "options": [
            ("The brand's Dark in both themes", {"light": {}, "dark": {}},
             f"Dark #141413 from the brand skill ({SKILL}:21); a map row, no mandate"),
            ("White on the orange", {"light": {"primary-foreground": parse("#FFFFFF")},
                                     "dark": {"primary-foreground": parse("#FFFFFF")}},
             "color-text-inverse in light (#FFFFFF), as Claude's own buttons draw it"),
            ("White on the mock-up's darker orange in light",
             {"light": {"primary-foreground": parse("#FFFFFF"), "primary": mocked("--ink", "light")}, "dark": {}},
             "the mock-up's light primary #ae5630, with white; two mandates in light"),
        ],
    },
    {
        "key": "control-edge",
        "title": "A control's edge in light",
        "question": "Which edge does a text field have in light?",
        "role": "input",
        "why": "Claude's primary border, #1F1E1D at 40 %, reads at 2.34:1 on the canvas, under 3. In dark it "
               "passes, at 3.28:1, and stays.",
        "drawn": "field",
        "options": [
            ("The mock-up's edge: #1F1E1D at 50 %",
             {"light": {"input": mocked("--ctl", "light")}, "dark": {}},
             "the mock-up's --ctl, the same colour as Claude's border at a higher alpha; as Mint's edge was "
             "chosen (decision 0018)"),
            ("Claude's primary border, #1F1E1D at 40 %", {"light": {}, "dark": {}},
             "color-border-primary, as the map reads it"),
            ("Claude's tertiary text colour, opaque",
             {"light": {"input": claude("color-text-tertiary", "light")}, "dark": {}},
             "color-text-tertiary (#73726C); composed from Claude's own variable"),
        ],
    },
    {
        "key": "dark-fill",
        "title": "The orange button's fill in dark",
        "question": "What is the orange button's fill in dark?",
        "role": "brand-500",
        "why": "In dark the contract draws the body text, #FAF9F5, on the brand fill. On Claude's orange it "
               "reads at 2.96:1, under 4.5.",
        "drawn": "dark-fill",
        "options": [
            ("The mock-up's darker orange, #ae5630",
             {"light": {}, "dark": {"brand-500": mocked("--ink", "light")}},
             "the mock-up's light primary, #ae5630; one mandate in dark"),
            ("Claude's orange, #d97757", {"light": {}, "dark": {}}, "the brand skill's Orange, as the map reads it"),
            ("The nearest darker orange that passes",
             {"light": {}, "dark": {"brand-500": color.oklch(0.567, 0.13084, 38.756)}},
             "the brand's Orange at OKLCH lightness 0.567, hue and chroma kept; a new value"),
        ],
    },
]


def values_for(theme: str, changes: dict) -> dict:
    values = map_values(theme)
    values.update({"color." + role: value for role, value in changes.get(theme, {}).items()})
    return values


def failures(values: dict, theme: str) -> list:
    return [r for r in contrast.measure(values, RULES, theme) if not r.passed]


def figures_of(option) -> dict:
    """Every failing pair, per theme, with the option applied and the recommended options of the other
    choices applied too, so each option is judged in the window it would ship in."""
    own = next(choice for choice in CHOICES if any(option is o for o in choice["options"]))
    found = {}
    for theme in THEMES:
        values = map_values(theme)
        for choice in CHOICES:
            picked = option if choice is own else choice["options"][0]
            values.update({"color." + r: v for r, v in picked[1].get(theme, {}).items()})
        found[theme] = (values, failures(values, theme))
    return found


def ratio(values: dict, role: str, on: list[str]) -> float:
    return contrast.pair_ratio(values, "color." + role, {"on": ["color." + n for n in on]})[0]


def hexed(values: dict, role: str) -> str:
    return values["color." + role].hex


def plate(values: dict, *stack: str) -> str:
    return contrast.flatten(values, ["color." + n for n in stack]).hex[:7]


# ---- drawings -----------------------------------------------------------------------------------

def drawing(kind: str, theme: str, values: dict) -> tuple[str, list[str]]:
    v = lambda role: hexed(values, role)  # noqa: E731
    if kind == "caption":
        r = ratio(values, "tertiary-foreground", ["background"])
        body = (f'<div class="pl col" style="background:{v("background")};color:{v("foreground")}">'
                f'<b>Bars for pile P-12</b><span style="color:{v("tertiary-foreground")}">Updated 2 minutes ago</span>'
                f'<div style="background:{v("card")};border:1px solid {plate(values, "border", "background")};'
                f'border-radius:8px;padding:8px">A card on the canvas</div></div>')
        return body, [f"caption on canvas {fmt(r, 4.5)}"]
    if kind == "primary":
        r = ratio(values, "primary-foreground", ["primary"])
        body = (f'<div class="pl" style="background:{v("background")}"><span class="btn" '
                f'style="background:{v("primary")};color:{v("primary-foreground")}">Create tables</span></div>')
        return body, [f"label on fill {fmt(r, 4.5)}"]
    if kind == "field":
        r = ratio(values, "input", ["field", "background"])
        body = (f'<div class="pl" style="background:{v("background")}"><span class="fd" style="background:{v("field")};'
                f'border-color:{plate(values, "input", "field", "background")};color:{v("tertiary-foreground")}">'
                f'Pile mark</span></div>')
        return body, [f"edge against canvas {fmt(r, 3)}"]
    r = ratio(values, "foreground", ["brand-500"])
    i = ratio(values, "brand-600", ["brand-500"])
    body = (f'<div class="pl" style="background:{v("background")}"><span class="btn" '
            f'style="background:{v("brand-500")};color:{v("foreground")}">'
            f'<span style="color:{v("brand-600")}">&#9654;</span> Create tables</span></div>')
    return body, [f"label on fill {fmt(r, 4.5)}", f"icon on fill {fmt(i, 3)}"]


def fmt(value: float, floor: float) -> str:
    verdict = "pass" if value >= floor else "fail"
    return f'<span class="{verdict}">{value:.2f}:1 {verdict}</span>'


# ---- the page -----------------------------------------------------------------------------------

STYLE = """
:root{color-scheme:light dark;--bg:light-dark(#ffffff,#111214);--ink:light-dark(#15171a,#eceef0);--mute:light-dark(#555c66,#a6adb6);--rule:light-dark(#d8dce2,#2c3036);--panel:light-dark(#f6f7f9,#191b1e);--you:light-dark(#1546c7,#7ea3ff);--bad:light-dark(#b42318,#ff8b80);--good:light-dark(#11703f,#5fd38d)}
*{box-sizing:border-box;min-width:0}
body{margin:0;background:var(--bg);color:var(--ink);font:16px/1.55 "IBM Plex Sans",system-ui,"Segoe UI",sans-serif;overflow-x:clip}
.band{padding:clamp(24px,4vw,56px) max(5vw,16px)}
.wrap{max-width:1240px;margin:0 auto}
h1{font-size:clamp(30px,4.2vw,46px);line-height:1.08;letter-spacing:-.02em;margin:0 0 14px;font-weight:700}
h2{font-size:clamp(22px,2.6vw,30px);line-height:1.15;margin:0 0 6px;font-weight:700}
h3{font-size:16px;margin:0;font-weight:600}
p{margin:0 0 10px;max-width:76ch}
code{font-family:"IBM Plex Mono",ui-monospace,Consolas,monospace;font-size:.84em;overflow-wrap:anywhere}
.lede{font-size:18px;max-width:72ch}
.mute{color:var(--mute)}
.pass{color:var(--good);font-weight:600;white-space:nowrap}
.fail{color:var(--bad);font-weight:600;white-space:nowrap}
.choice{border-top:1.5px solid var(--ink)}
.qn{font-size:14px;font-weight:600;color:var(--you);margin:0 0 4px}
.opts{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:16px;margin-top:18px}
@media(max-width:900px){.opts{grid-template-columns:1fr}}
.opt{background:var(--panel);border:1px solid var(--rule);border-radius:6px;padding:16px;display:flex;flex-direction:column;gap:8px}
.opt.rec{border:2px solid var(--ink)}
.badge{align-self:flex-start;font-size:12px;font-weight:600;padding:2px 8px;border-radius:3px;background:var(--ink);color:var(--bg)}
.badge.alt{background:transparent;color:var(--mute);border:1px solid var(--rule)}
.pair{display:grid;grid-template-columns:1fr 1fr;gap:8px}
.pl{border-radius:6px;padding:14px;display:flex;justify-content:center;align-items:center;min-height:86px;font:13px/1.35 "Segoe UI",system-ui,sans-serif;border:1px solid #8884}
.pl.col{flex-direction:column;align-items:stretch;gap:6px}
.btn{padding:6px 14px;border-radius:8px;font-weight:600}
.fd{display:inline-block;min-width:130px;border:1px solid;border-radius:8px;padding:6px 8px}
.figs{list-style:none;margin:0;padding:0;font-size:13px}
.src{font-size:13px;margin:0}
.tablewrap{overflow-x:auto;margin-top:14px}
table{border-collapse:collapse;width:100%;font-size:14px}
th,td{text-align:left;vertical-align:top;padding:6px 8px;border-bottom:1px solid var(--rule)}
th{font-weight:600;border-bottom:1.5px solid var(--ink)}
.sw{display:inline-block;width:14px;height:14px;border:1px solid #8886;border-radius:3px;vertical-align:-2px;margin-inline-end:6px}
.lst{margin:8px 0 0;padding-left:18px}
.lst li{margin:5px 0;max-width:80ch}
.foot{font-size:13px;color:var(--mute);border-top:1px solid var(--rule)}
"""


def option_html(choice: dict, index: int, option) -> str:
    label, _, source = option
    found = figures_of(option)
    halves, notes = [], []
    for theme in THEMES:
        values, fails = found[theme]
        body, figs = drawing(choice["drawn"], theme, values)
        halves.append(f'<div>{body}<ul class="figs"><li class="mute">{theme}</li>'
                      + "".join(f"<li>{f}</li>" for f in figs) + "</ul></div>")
        if fails:
            notes.append(f"{theme}: {len(fails)} pair(s) under the floor")
    badge = '<span class="badge">Recommended</span>' if index == 0 else f'<span class="badge alt">Option {"ABC"[index]}</span>'
    verdict = ('<p class="src fail">' + "; ".join(notes) + "</p>") if notes else '<p class="src pass">Every pair meets its floor in both themes</p>'
    return (f'<div class="opt{" rec" if index == 0 else ""}">{badge}<h3>{"ABC"[index]}. {ESC(label)}</h3>'
            f'<div class="pair">{"".join(halves)}</div>{verdict}<p class="src mute">{ESC(source)}</p></div>')


def map_table() -> str:
    rows = []
    for role, source in MAP.items():
        kind, name = source.split(":", 1)
        where = {"claude": f"<code>{name}</code>", "brand": f"brand skill: {name}", "mock": f"mock-up: <code>{name}</code>"}[kind]
        cells = "".join(f'<td><span class="sw" style="background:{source_value(source, t).hex}"></span>'
                        f'<code>{source_value(source, t).hex}</code></td>' for t in THEMES)
        rows.append(f"<tr><td><code>color.{role}</code></td><td>{where}</td>{cells}</tr>")
    return ('<div class="tablewrap"><table><thead><tr><th>Role</th><th>From</th><th>Light</th><th>Dark</th></tr></thead>'
            "<tbody>" + "".join(rows) + "</tbody></table></div>")


def page() -> str:
    first = sum(len(failures(map_values(t) | {}, t)) for t in THEMES)
    sections = []
    for n, choice in enumerate(CHOICES, 1):
        opts = "".join(option_html(choice, i, o) for i, o in enumerate(choice["options"]))
        sections.append(f'<section class="band choice"><div class="wrap"><p class="qn">Choice {n} of {len(CHOICES)}</p>'
                        f'<h2>{ESC(choice["title"])}</h2><p>{ESC(choice["question"])} {ESC(choice["why"])}</p>'
                        f'<div class="opts">{opts}</div></div></section>')
    moved = "".join(f"<li><code>color.{r}</code>: from <code>{ESC(f)}</code> to <code>{ESC(MAP[r])}</code>, "
                    f"because {ESC(w)}.</li>" for r, f, w in MOVED)
    return f"""<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>Clay contrast choices</title><style>{STYLE}</style></head><body>
<header class="band"><div class="wrap"><h1>Clay: four choices before its packs</h1>
<p class="lede">Clay is mapped onto Oxygen's 47 colour roles from the theme Claude publishes for the apps it
embeds, in light and dark, with the orange and the dark of Anthropic's brand skill. Where neither has a
role, the map takes the mbi-window mock-up you approved. On this map {first} of the 100 pairs fail
WCAG 2.2 AA. Four rows moved to another of Claude's own variables. Each of the four choices below
fixes what is left, and each option is drawn in both themes.</p>
<p class="mute">Each option is measured with the recommended option of the other three choices.</p></div></header>
{"".join(sections)}
<section class="band choice"><div class="wrap"><h2>Rows that moved without a choice</h2>
<p>The closest variable by name failed, and another of Claude's own variables passes. Nothing new enters.</p>
<ul class="lst">{moved}</ul></div></section>
<section class="band choice"><div class="wrap"><h2>Clay's map, before the choices</h2>{map_table()}</div></section>
<section class="band choice"><div class="wrap"><h2>Where the values come from</h2><ul class="lst">
<li>Claude's theme: <code>{THEME_PAGE}</code>, section "Style variables", read on 2026-12-13. The page shows no
date and states no licence. You chose it knowing that (oxygen#5 issuecomment-7483463136, «ثيم Claude + البرتقالي»).</li>
<li>The orange and the dark: <code>{SKILL}</code>, lines 21 and 28, Apache-2.0 (<code>skills/brand-guidelines/LICENSE.txt</code>).</li>
<li>The fills: {ESC(MOCK)}.</li></ul></div></section>
<footer class="band foot"><div class="wrap">Built by <code>drafts/oxygen-v01-plan/2026-12-13-clay/build_page.py</code>
with Oxygen's contrast gate. For oxygen#9, PR 3b.</div></footer></body></html>
"""


def main() -> None:
    if "--figures" in sys.argv:
        for theme in THEMES:
            for r in failures(map_values(theme), theme):
                print(theme, r.role, "+".join(r.on), f"{r.ratio:.2f}")
        for choice in CHOICES:
            for option in choice["options"]:
                print(choice["key"], option[0], {t: len(figures_of(option)[t][1]) for t in THEMES})
        return
    (HERE / "index.html").write_text(page(), encoding="utf-8", newline="\n")


main()
