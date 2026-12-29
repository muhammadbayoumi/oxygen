"""The control states of decision 0039, the mark of 0040 and 0042 and the lap of 0041, held to their floors.

Every ratio a rule or a decision quotes is computed here from the packs, so a pack that moves a
role fails until the words say the new ratio; and every mark that has a floor keeps it.
"""
from __future__ import annotations

import re

import pytest

import control_states as states
from oxygen import color, contrast, repo

RULES = {row["id"]: row["rule"] + " " + row["why"]
         for row in repo.load_json(states.ROOT / "sources" / "mandates.json")["rules"]}
RULED = {path.stem: repo.load_json(path)["ruled"] for path in (states.ROOT / "decisions").glob("*.json")
         if path.stem[:4] in {"0039", "0040", "0041"}}
TEXT, MARK = 4.5, 3.0


@pytest.mark.parametrize("rule, ratios", [
    ("app-window-current-row-bar", states.BAR), ("app-window-current-row-bar", states.FILL),
    ("app-window-chosen-button-as-claudes", states.CHOSEN), ("app-window-pressed-button-quieter", states.PRESS),
    ("app-window-pressed-button-quieter", states.PRESS_FILL), ("app-window-title-one-weight", states.TITLE),
    ("app-window-mbi-white-to-black", states.LETTER)])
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
    """At rest, at 90 % under the pointer and at Fluent's 80 % while pressed."""
    rule = RULES["app-window-mbi-third-look"]
    for share in (1, .9, .8):
        assert min(states.main_action(share).values()) >= TEXT, share
    for share in (.9, .8):
        assert f"at {share:.0%}".replace("%", " %") in rule and states.said(states.main_action(share)) in rule, rule


def test_a_lap_is_one_grey_and_the_rule_the_decision_and_the_study_name_the_same():
    said = {found.lower() for text in (RULES["drawing-lap-grey"], RULED["0041-drawing-lap-grey"])
            for found in re.findall(r"#[0-9A-F]{6}", text)}
    assert said == {row["lap"] for row in states.STEEL.values()} == {states.GREY}, said
    assert set(states.STEEL) == set(states.PACKS)
    assert states.GREY[1:3] == states.GREY[3:5] == states.GREY[5:7], "a lap that is not selected has no hue"


@pytest.mark.parametrize("what, ratios, floor", [
    ("a lap against the concrete", states.lap_step(states.GREY), 1.40),
    ("the spiral over a lap", states.spiral_on_lap(states.GREY), 2.0)])
def test_a_lap_keeps_its_own_two_floors(what, ratios, floor):
    """A tint under the steel: it must show, and the spiral over it must still read (decision 0041)."""
    under = {".".join(pack): round(value, 2) for pack, value in ratios.items() if value < floor}
    assert not under, f"{what} is under {floor}:1 in {under}"
    assert f"{states.said(ratios)}, {floor:.2f}:1 or more".replace("2.00:1", "2:1") in RULES["drawing-lap-grey"], what


def test_mbi_s_selected_lap_shows_by_its_edge():
    """mbi's selection has no hue (decision 0042): the edge meets 3:1, and a fill would hide the spiral."""
    rule = RULES["drawing-lap-grey"]
    assert min(states.lap_edge().values()) >= MARK, states.lap_edge()
    assert max(states.spiral_on_filled().values()) < 2, "a filled lap now leaves the spiral to read: the exception is spent"
    assert states.said(states.lap_edge()) in rule and states.said(states.spiral_on_filled()) in rule, rule


@pytest.mark.parametrize("pack", [pack for pack in states.PACKS if pack[0] != "mbi"], ids=".".join)
def test_a_selected_lap_shows_by_its_hue(pack):
    """The selection, the look's brand-link, has a hue; the grey of a lap has none."""
    assert color.srgb_to_oklch(*states.srgb(states.laid(pack, "brand-link")).components)[1] >= .1, pack
