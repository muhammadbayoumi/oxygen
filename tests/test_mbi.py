"""mbi: the third look, admitted by decision 0040. Its greys are Fluent's at a commit, and its
error, warning and success are Clay's: no other role has a hue (decision 0042). Every value keeps the source's own text beside it, so the reading can
be checked against itself.
"""
from __future__ import annotations

import re

import pytest

from oxygen import build, repo

ROOT = repo.ROOT
MBI = ROOT / "systems" / "mbi"
KEY = build.EXTENSION_KEY
SYSTEM = repo.load_json(MBI / "system.json")
PUBLISHED = repo.load_json(MBI / SYSTEM["published"])
FILLS = repo.load_json(MBI / "fills.tokens.json")
MAP = repo.load_json(MBI / "map.json")["rows"]
CLAY = repo.load_json(ROOT / "systems" / "clay" / "published.tokens.json")
REGISTER = {row["id"]: row for row in repo.load_json(ROOT / "sources" / "register.json")["sources"]}
THEMES = ("light", "dark")
FLUENT, CLAUDE = "ms-common-theme-resources", "claude-mcp-apps-theme"
FLOOR_FLUENT = 13  # the names mbi takes from Fluent's file
WRITTEN = re.compile(r"#(?P<alpha>[0-9A-F]{2})?(?P<hex>[0-9A-F]{6})(?: on #(?P<under>[0-9A-F]{6}))?")
STATUSES = {"warning", "destructive", "success"}


def of(source: str, theme: str) -> dict:
    return {name: token for name, token in PUBLISHED[theme].items()
            if token["$extensions"][KEY]["source"] == source}


def channels(text: str) -> list[int]:
    return [int(text[at:at + 2], 16) for at in (0, 2, 4)]


@pytest.mark.parametrize("theme", THEMES)
def test_every_grey_is_what_fluent_writes(theme):
    """Fluent writes #AARRGGBB. A value kept as written carries the alpha; one laid on a surface is
    opaque, and is what the two make."""
    names = of(FLUENT, theme)
    assert len(names) >= FLOOR_FLUENT, sorted(names)
    for name, token in names.items():
        text = token["$extensions"][KEY]["as_written"]
        found = WRITTEN.fullmatch(text)
        assert found, f"{theme} {name}: {text!r} is not a colour as Fluent writes one"
        alpha, value = int(found["alpha"] or "FF", 16) / 255, token["$value"]
        want = channels(found["hex"])
        if found["under"]:
            want = [round(top * alpha + under * (1 - alpha)) for top, under in zip(want, channels(found["under"]))]
            alpha = 1
        assert channels(value["hex"][1:]) == want, (theme, name, text, value["hex"])
        assert value.get("alpha", 1) == pytest.approx(alpha, abs=1e-5), (theme, name)


def test_the_statuses_are_clay_s():
    """A warning reads the same in both looks (rule app-window-mbi-third-look): the rows, and the
    values, are Clay's."""
    clay = {row["role"]: row for row in repo.load_json(ROOT / "systems" / "clay" / "map.json")["rows"]}
    rows = [row for row in MAP if CLAUDE in row["rests_on"][0]]
    assert {row["role"].split(".")[1].removeprefix("border-").split("-")[0] for row in rows} == STATUSES, rows
    assert all(row == clay[row["role"]] for row in rows)
    for theme in THEMES:
        for name, token in of(CLAUDE, theme).items():
            assert token == CLAY[theme][name], (theme, name)


@pytest.mark.parametrize("theme", THEMES)
def test_every_fill_has_a_gap_and_a_grey_of_fluent_s_is_the_one_it_names(theme):
    gaps = {}
    for role, token in FILLS[theme]["color"].items():
        own = token["$extensions"][KEY]
        gaps.setdefault(own["gap"], []).append(role)
        if own["gap"] == "mbi-greys-named-per-theme":
            name = re.search(r"\((\w+)\)$", own["formula"])[1]
            assert token["$value"] == PUBLISHED[theme][name]["$value"], (theme, role, name)
            pin = REGISTER[FLUENT]["location"].split("@")[1][:12]
            assert f"@{pin}:" in own["formula"], own
    assert set(gaps) <= {"mbi-greys-named-per-theme", "mbi-quiet-grey-in-light"}, gaps
    assert ("mbi-quiet-grey-in-light" in gaps) == (theme == "light"), gaps


@pytest.mark.parametrize("theme", THEMES)
def test_mbi_plays_from_white_to_black(theme):
    """Rule app-window-mbi-white-to-black: only an error, a warning and a success have a hue. A name
    says which role is one of the three, so a role added later is held too."""
    hued = {}
    for role, value in build.system_values(ROOT, "mbi", theme).items():
        name = role.split(".")[1]
        if len(set(channels(value.hex[1:7]))) > 1 and name.removeprefix("border-").split("-")[0] not in STATUSES:
            hued[name] = value.hex
    assert not hued, f"mbi {theme} has a hue on {hued}"


@pytest.mark.parametrize("theme", THEMES)
def test_what_acts_or_is_chosen_is_the_strongest_neutral(theme):
    values = {role.split(".")[1]: value.hex for role, value in build.system_values(ROOT, "mbi", theme).items()}
    strongest = {values[role] for role in ("foreground", "primary", "ring", "brand-link", "border-brand", "info")}
    assert strongest == {PUBLISHED[theme]["TextFillColorPrimary"]["$value"]["hex"]}, strongest


def test_mbi_is_never_the_look_a_product_opens_in():
    rule = next(row["rule"] for row in repo.load_json(ROOT / "sources" / "mandates.json")["rules"]
                if row["id"] == "app-window-mbi-third-look")
    assert "Clay stays the look a product opens in, and a saved choice stays as it is" in rule


def test_the_notice_carries_the_mit_licence_and_names_both_sources():
    notice = repo.read_text(MBI / "NOTICE.txt")
    for source in SYSTEM["published_from"]:
        assert REGISTER[source]["location"].split(":controls")[0].removeprefix("https://") in notice, source
    assert "Copyright (c) Microsoft Corporation. All rights reserved." in notice
    assert "The above copyright notice and this permission notice shall be included in all" in notice
    for word in SYSTEM["trademark_words"]:
        assert word in notice, word
