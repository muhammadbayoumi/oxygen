"""Mandates on a rule: the owner's rulings that set a rule aside for a pattern, not a value.

`sources/mandates.json` holds two lists. In `mandates` each row moves one value of one theme, and
the build composes it into a pack. In `rules` each row names the pattern it governs, the rule it
sets aside, the rule that holds instead and his decision; the build reads `mandates` only, so no
rule row ever reaches a pack.
"""
from __future__ import annotations

import pathlib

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
    """0028 and 0029 each wrote one rule for the window pattern; 0031 set its widths to Fluent's,
    0032 approved three controls it draws itself, 0033 drew its main action from the pack, and 0034
    set each pack's source: Supabase for Mint, Claude for Clay, Fluent where Claude has none."""
    found = sorted((row["scope"], row["id"], row["decision"]) for row in RULES)
    assert found == [("app-window", "app-window-count-sign-at-row-end", "0032-app-window-owner-drawn-exceptions"),
                     ("app-window", "app-window-drawn-switch", "0032-app-window-owner-drawn-exceptions"),
                     ("app-window", "app-window-draws-its-title-bar", "0028-app-window-draws-its-title-bar"),
                     ("app-window", "app-window-follows-claude", "0029-app-window-follows-claude"),
                     ("app-window", "app-window-loading-skeleton", "0032-app-window-owner-drawn-exceptions"),
                     ("app-window", "app-window-main-action-from-the-pack", "0033-app-window-main-action-from-the-pack"),
                     ("app-window", "app-window-source-per-pack", "0034-app-window-source-per-pack"),
                     ("app-window", "app-window-widths-from-fluent", "0031-app-window-widths-from-fluent")], found


def test_a_rule_moves_no_value():
    """A rule row never reaches a pack: the build composes `mandates` only, so a role, a value,
    a system or a theme written on a rule would move nothing. The schema refuses these keys
    as well; this says why."""
    for row in RULES:
        assert not {"role", "value", "system", "theme"} & row.keys(), row
