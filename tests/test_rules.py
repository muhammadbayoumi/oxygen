"""Mandates on a rule: the owner's rulings that set a rule aside for a pattern, not a value.

`sources/mandates.json` holds two lists. In `mandates` each row moves one value of one theme, and
the build composes it into a pack. In `rules` each row names the pattern it governs, the rule it
sets aside, the rule that holds instead and his decision; the build reads `mandates` only, so no
rule row ever reaches a pack.
"""
from __future__ import annotations

import pathlib
import re

from oxygen import repo

ROOT = pathlib.Path(__file__).resolve().parents[1]
DATA = repo.load_json(ROOT / "sources" / "mandates.json")
RULES = DATA.get("rules", [])
MANDATES = DATA["mandates"]


def test_every_rule_names_his_decision_in_force():
    """A rule is his: it names a decision in decisions/, that decision is in force, and its
    changes name the rule. An id names one row, whether a mandate or a rule."""
    problems = []
    ids = [row["id"] for row in MANDATES + RULES]
    for row in RULES:
        where = row["id"]
        path = ROOT / "decisions" / f"{row['decision']}.json"
        if not path.is_file():
            problems.append(f"{where}: names decision {row['decision']!r}, which does not exist")
            continue
        decision = repo.load_json(path)
        if decision.get("status") != "in force":
            problems.append(f"{where}: its decision {row['decision']} is {decision.get('status')!r}, not in force")
        if not any(row["id"] in change for change in decision.get("changes", [])):
            problems.append(f"{where}: decision {row['decision']} does not name it among its changes")
    problems += [f"{name}: an id that two rows share" for name in sorted({name for name in ids if ids.count(name) > 1})]
    assert not problems, problems


def test_the_window_pattern_s_rules_are_the_owner_s():
    """Every rule row, listed once. 0028 and 0029 each wrote one rule for the window pattern; 0031
    set its widths to Fluent's, 0032 approved three controls it draws itself, 0033 drew its main
    action from the pack, and 0034 set each pack's source: Supabase for Mint, Claude for Clay, Fluent
    where Claude has none; 0036 drew the table editor's delete cell flat and its row roles as the
    text's colour. 0037 wrote the one rule outside the window pattern: RebarX's content in the
    window takes its concept page v26 as its floor. 0039 wrote five for the states of its controls,
    0040 one for mbi, the third look, 0041 one for the lap of a drawing, and 0042 one that keeps
    mbi from white to black."""
    found = sorted((row["scope"], row["id"], row["decision"]) for row in RULES)
    assert found == [
        ("app-window", "app-window-chosen-button-as-claudes", "0039-app-window-control-states"),
        ("app-window", "app-window-count-sign-at-row-end", "0032-app-window-owner-drawn-exceptions"),
        ("app-window", "app-window-current-row-bar", "0039-app-window-control-states"),
        ("app-window", "app-window-drawn-switch", "0032-app-window-owner-drawn-exceptions"),
        ("app-window", "app-window-draws-its-title-bar", "0028-app-window-draws-its-title-bar"),
        ("app-window", "app-window-follows-claude", "0029-app-window-follows-claude"),
        ("app-window", "app-window-loading-skeleton", "0032-app-window-owner-drawn-exceptions"),
        ("app-window", "app-window-main-action-from-the-pack",
         "0033-app-window-main-action-from-the-pack"),
        ("app-window", "app-window-mbi-third-look", "0040-mbi-look"),
        ("app-window", "app-window-mbi-white-to-black", "0042-mbi-white-to-black"),
        ("app-window", "app-window-no-divider-lines", "0039-app-window-control-states"),
        ("app-window", "app-window-pressed-button-quieter", "0039-app-window-control-states"),
        ("app-window", "app-window-source-per-pack", "0034-app-window-source-per-pack"),
        ("app-window", "app-window-table-delete-flat", "0036-app-window-table-editor"),
        ("app-window", "app-window-table-row-roles-as-text", "0036-app-window-table-editor"),
        ("app-window", "app-window-title-one-weight", "0039-app-window-control-states"),
        ("app-window", "app-window-widths-from-fluent", "0031-app-window-widths-from-fluent"),
        ("drawing", "drawing-lap-grey", "0041-drawing-lap-grey"),
        ("rebarx-content", "rebarx-content-follows-concept-v26",
         "0037-rebarx-content-follows-concept-v26"),
    ], found


def test_a_rule_moves_no_value():
    """A rule row never reaches a pack: the build composes `mandates` only, so a role, a value,
    a system or a theme written on a rule would move nothing. The schema refuses these keys
    as well; this says why."""
    for row in RULES:
        assert not {"role", "value", "system", "theme"} & row.keys(), row


def test_clay_s_main_action_states_meet_the_floor_or_the_owner_s_word():
    """Clay's main action takes Fluent's AccentButton states, the fill at the opacities
    ms-accent-button-states records over each pack's background. Each state is computed here
    from the packs, against brand-fill-foreground: a state under decision 0008's 4.5:1 stands
    only where decision 0033 names it with the ratio computed, and the value the owner chose
    in its place meets the floor."""
    from oxygen import color, contrast

    floor = 4.5
    register = {row["id"]: row for row in repo.load_json(ROOT / "sources" / "register.json")["sources"]}
    found = re.search(r'AccentFillColorSecondaryBrush at Opacity="([\d.]+)" and '
                      r'AccentFillColorTertiaryBrush at Opacity="([\d.]+)"',
                      register["ms-accent-button-states"]["read_at"])
    assert found, "ms-accent-button-states no longer records the two opacities"
    hover, pressed = (float(value) for value in found.groups())
    rule = next(row["rule"] for row in RULES if row["id"] == "app-window-main-action-from-the-pack")
    assert f"under the pointer the fill at {hover * 100:.0f} %" in rule, rule
    assert f"pressed, the fill at {pressed * 100:.0f} %" in rule, rule

    def state(theme: str, opacity: float) -> float:
        roles = repo.load_json(ROOT / "dist" / "packs" / f"clay.{theme}.tokens.json")["color"]
        fill = roles["brand-400" if theme == "light" else "brand-500"]["$value"]["components"]
        under = color.srgb(*roles["background"]["$value"]["components"])
        shown = color.composite(color.srgb(*fill, opacity), under).hex
        return contrast.ratio(shown, roles["brand-fill-foreground"]["$value"]["hex"])

    ratios = {(name, theme): state(theme, opacity)
              for name, opacity in (("rest", 1.0), ("hover", hover), ("pressed", pressed))
              for theme in ("light", "dark")}
    under = sorted(key for key, value in ratios.items() if value < floor)
    assert under == [("pressed", "dark")], (
        f"states under {floor}:1 are {under}; the rule and decision 0033 hold only Clay's dark pressed "
        f"fill as under the floor: a change here goes to the owner ({ratios})")
    assert (f"except in dark, where the pressed fill stays at the hover's {hover * 100:.0f} % because "
            f"{pressed * 100:.0f} % reads under decision 0008's floor there") in rule, rule
    ruled = repo.load_json(ROOT / "decisions" / "0033-app-window-main-action-from-the-pack.json")["ruled"]
    assert f"(the fill at {hover * 100:.0f} % and {pressed * 100:.0f} %)" in ruled, ruled
    said = (f"Fluent's pressed fill reads {ratios['pressed', 'dark']:.2f}:1 against its words, under "
            f"0008's {floor}:1, so there the pressed fill stays at the hover's {hover * 100:.0f} % "
            f"({ratios['hover', 'dark']:.2f}:1), by the owner's answer")
    assert said in ruled, f"decision 0033 does not say {said!r}: {ruled}"
    assert ratios["hover", "dark"] >= floor, ratios


def test_the_table_editor_s_ratios_are_computed_from_clay_s_packs():
    """Decision 0036's two rules quote contrast ratios; each is computed here from Clay's packs,
    every role laid over the background as the product draws it, so a pack that moves a role
    fails until the rule says the new ratio."""
    from oxygen import color, contrast

    packs = {theme: repo.load_json(ROOT / "dist" / "packs" / f"clay.{theme}.tokens.json")["color"]
             for theme in ("light", "dark")}

    def shown(theme: str, name: str) -> str:
        roles = packs[theme]
        value = roles[name]["$value"]
        under = color.srgb(*roles["background"]["$value"]["components"])
        return color.composite(color.srgb(*value["components"], value.get("alpha", 1.0)), under).hex

    def ratio(theme: str, fore: str, back: str) -> float:
        return contrast.ratio(shown(theme, fore), shown(theme, back))

    rules = {row["id"]: row["rule"] for row in RULES}
    delete = rules["app-window-table-delete-flat"]
    for words, back in (("muted-foreground on the row's background", "background"),
                        ("under the pointer the cell's background is accent", "accent"),
                        ("pressed, it is tertiary", "tertiary")):
        said = (f"({ratio('light', 'muted-foreground', back):.2f}:1 in light, "
                f"{ratio('dark', 'muted-foreground', back):.2f}:1 in dark)")
        assert f"{words} {said}" in delete, f"{words}: the rule does not say {said}: {delete}"

    roles = ("info", "destructive-600", "warning-600")
    for theme in ("light", "dark"):
        values = [ratio(theme, role, "background") for role in roles]
        said = f"{min(values):.2f}:1 to {max(values):.2f}:1 in {theme}"
        assert said in rules["app-window-table-row-roles-as-text"], f"the row roles rule does not say {said}"
