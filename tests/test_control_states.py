"""The control states of decision 0039, the mark of 0040 and the laps of 0041, held to their floors.

Every ratio a rule or a decision quotes is computed here from the packs, so a pack that moves a
role fails until the words say the new ratio; and every mark that has a floor keeps it.
"""
from __future__ import annotations

import pytest

import control_states as states
from oxygen import contrast, repo

RULES = {row["id"]: row["rule"] + " " + row["why"]
         for row in repo.load_json(states.ROOT / "sources" / "mandates.json")["rules"]}
RULED = {path.stem: repo.load_json(path)["ruled"] for path in (states.ROOT / "decisions").glob("*.json")
         if path.stem[:4] in {"0039", "0040", "0041"}}
TEXT, MARK = 4.5, 3.0


@pytest.mark.parametrize("rule, ratios", [
    ("app-window-current-row-bar", states.BAR), ("app-window-current-row-bar", states.FILL),
    ("app-window-chosen-button-as-claudes", states.CHOSEN), ("app-window-pressed-button-quieter", states.PRESS),
    ("app-window-pressed-button-quieter", states.PRESS_FILL), ("app-window-title-one-weight", states.TITLE),
    ("app-window-mbi-blue-marks-what-acts", states.LETTER)])
def test_a_control_rule_says_the_ratio_the_packs_give(rule, ratios):
    assert states.said(ratios) in RULES[rule], f"{rule} does not say {states.said(ratios)}: {RULES[rule]}"


@pytest.mark.parametrize("what, ratios, floor", [
    ("the bar beside the open row", states.BAR, MARK), ("the word on the chosen button", states.CHOSEN_WORD, TEXT),
    ("a pressed button's icon and words", states.PRESS, TEXT), ("the names in the title", states.TITLE, TEXT),
    ("the letter in the account's mark", states.LETTER, TEXT)])
def test_every_control_state_keeps_its_floor(what, ratios, floor):
    under = {".".join(pack): round(value, 2) for pack, value in ratios.items() if value < floor}
    assert not under, f"{what} is under {floor}:1 in {under}"


def test_only_the_chosen_button_s_plate_stands_under_the_floor_by_his_word():
    """Decision 0039 names it with its ratios; no other mark of a state may read under 3:1."""
    assert max(states.CHOSEN.values()) < MARK, "the plate now meets the floor: the rule's exception is spent"
    assert f"reads {states.said(states.CHOSEN)} on its track, under decision 0008's 3:1" in RULED["0039-app-window-control-states"]


def test_the_plate_is_the_lighter_one_in_every_pack():
    for pack in states.PACKS:
        plate, track = (states.laid(pack, *stack[pack[1]]) for stack in (states.PLATE, states.TRACK))
        assert contrast.luminance(plate) > contrast.luminance(track), (pack, plate, track)


def test_mbi_s_main_action_keeps_its_floor_in_every_state():
    """At rest and at 90 % it meets 4.5:1; Fluent's 80 % does not in light, so the rule leaves it out."""
    rule = RULES["app-window-mbi-third-look"]
    for share in (1, .9):
        assert min(states.main_action(share).values()) >= TEXT, share
    pressed = states.main_action(.8)["mbi", "light"]
    assert pressed < TEXT, f"80 % now reads {pressed:.2f}:1: the rule's departure from Fluent is spent"
    assert states.said(states.main_action(.9)) in rule and f"reads {pressed:.2f}:1 in light" in rule, rule


LAPS = states.laps_in(RULES["drawing-lap-per-look"])


def test_each_look_has_a_lap_and_the_decision_says_the_same():
    assert set(LAPS) == set(states.PACKS), LAPS
    assert states.laps_in(RULED["0041-drawing-lap-per-look"]) == LAPS


@pytest.mark.parametrize("pack", states.PACKS, ids=".".join)
def test_a_lap_keeps_its_floors_and_its_distance(pack):
    """Decision 0035's floors on the paper and the concrete; its hue apart from the selection's,
    which is the look's brand-link, and from every other look's lap (decision 0041)."""
    lap = LAPS[pack]
    assert contrast.ratio(lap, states.laid(pack, "background")) >= 3.10, pack
    assert contrast.ratio(lap, states.concrete(pack)) >= {"light": 3.0, "dark": 3.6}[pack[1]], pack
    assert states.apart(lap, states.laid(pack, "brand-link")) >= 90, pack
    others = {other: round(states.apart(lap, LAPS[other])) for other in LAPS if other[1] == pack[1] and other != pack}
    assert all(gap >= 20 for gap in others.values()), (pack, others)
