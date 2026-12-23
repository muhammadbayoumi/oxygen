"""Clay: a system published as literal values (blueprint 3.3), admitted by decision 0025.

Its colours are typed from two sources, which sources/register.json names: the theme Claude passes to
the apps it embeds, which cannot be pinned, and Anthropic's brand skill, at a commit. Every value keeps
the source's own text beside it, so the reading can be checked against itself; every map row names the
source and the name it rests on; the roles neither source has are gap fills from the approved mock-up.
"""
from __future__ import annotations

import pathlib
import re

import pytest

from oxygen import build, repo

ROOT = pathlib.Path(__file__).resolve().parents[1]
CLAY = ROOT / "systems" / "clay"
KEY = build.EXTENSION_KEY
SYSTEM = repo.load_json(CLAY / "system.json")
PUBLISHED = repo.load_json(CLAY / SYSTEM["published"])
MAP = repo.load_json(CLAY / "map.json")["rows"]
REGISTER = {row["id"]: row for row in repo.load_json(ROOT / "sources" / "register.json")["sources"]}
MANDATES = repo.load_json(ROOT / "sources" / "mandates.json")["mandates"]
THEMES = tuple(SYSTEM["themes"])
FLOOR_PAGE_VARIABLES = 37  # the colour tokens of the page's "Style variables", read on 2026-12-13
WRITTEN = re.compile(r"`?#(?P<hex>[0-9A-Fa-f]{6})`?(?: \((?P<percent>\d+)%\))?(?: - .+)?")


def tokens(theme: str) -> dict[str, dict]:
    return {name: token for name, token in PUBLISHED[theme].items()}


def test_the_reading_holds_every_colour_variable_of_the_page():
    for theme in THEMES:
        from_page = [name for name, token in tokens(theme).items()
                     if token["$extensions"][KEY]["source"] == "claude-mcp-apps-theme"]
        assert len(from_page) >= FLOOR_PAGE_VARIABLES, f"{theme}: {len(from_page)} variables from the page"
        assert set(tokens(theme)) == set(tokens(THEMES[0])), f"{theme} names other variables than {THEMES[0]}"


@pytest.mark.parametrize("theme", THEMES)
def test_every_value_is_what_its_source_writes(theme):
    """The value and the source's own text agree: the hex, and the alpha the page writes as a percent."""
    for name, token in tokens(theme).items():
        own = token["$extensions"][KEY]
        written = WRITTEN.fullmatch(own["as_written"])
        assert written, f"{theme} {name}: {own['as_written']!r} is not a colour as the source writes one"
        assert token["$value"]["hex"] == "#" + written["hex"].lower(), (theme, name)
        alpha = int(written["percent"]) / 100 if written["percent"] else 1
        assert token["$value"].get("alpha", 1) == pytest.approx(alpha, abs=1e-6), (theme, name)
        assert own["source"] in SYSTEM["published_from"], (theme, name, own["source"])


def test_every_source_is_a_register_row_with_a_licence_read():
    for source in SYSTEM["published_from"]:
        assert source in REGISTER, f"{source} is not a row of sources/register.json"
        assert REGISTER[source]["licence"] and REGISTER[source]["read_on"], source
    governed = " ".join(licence["governs"] for licence in SYSTEM["licences"])
    assert all(source in governed for source in SYSTEM["published_from"]), governed


@pytest.mark.parametrize("row", MAP, ids=lambda row: row["role"])
def test_every_row_rests_on_its_source_s_own_name(row):
    """A row names the source and the name it gives the value, and that name is published in every
    theme under that source; a row read from the brand skill names its line at the pin."""
    for theme in THEMES:
        token = tokens(theme).get(row["upstream"])
        assert token, f"{row['role']}: {row['upstream']} is not published in {theme}"
        source = token["$extensions"][KEY]["source"]
        cited = " ".join(row["rests_on"])
        if source == "claude-mcp-apps-theme":
            assert row["rests_on"] == [f"{source}#{row['upstream']}"], row
        else:
            pin = REGISTER[source]["location"].rsplit("@", 1)[1][:12]
            assert re.fullmatch(rf"[a-z0-9-]+/\S+@{pin}:\d+", cited), row


def test_mint_keeps_its_values_on_the_two_brand_fill_roles():
    """Decision 0022 gave the label and the icon on the brand fill roles of their own; Supabase
    maps them to the names it already gave them, so Mint's values do not move."""
    for theme in ("light", "dark"):
        values = build.system_values(ROOT, "supabase", theme)
        assert values["color.brand-fill-foreground"].hex == values["color.foreground"].hex
        assert values["color.brand-fill-icon"].hex == values["color.brand-600"].hex


def test_success_is_each_system_s_own_green():
    """Decision 0038: Clay takes the success colour Claude's theme publishes, and Mint the green Supabase
    writes words and links in, since Supabase declares no success colour."""
    for theme, green in (("light", "#265b19"), ("dark", "#7ab948")):
        clay, mint = (build.system_values(ROOT, system, theme) for system in ("clay", "supabase"))
        assert clay["color.success"].hex == green == PUBLISHED[theme]["color-text-success"]["$value"]["hex"]
        assert mint["color.success"].hex == mint["color.brand-link"].hex


def test_clay_s_mandates_are_the_owner_s_two():
    """0021 and 0023 each wrote one mandate, in light; 0024 wrote none."""
    own = sorted((row["theme"], row["role"], row["decision"]) for row in MANDATES if row["system"] == "clay")
    assert own == [("light", "color.background", "0021-clay-canvas"),
                   ("light", "color.input", "0023-clay-control-edge")], own


def test_the_notice_names_both_sources_and_the_trademarks():
    notice = repo.read_text(CLAY / "NOTICE.txt")
    for source in SYSTEM["published_from"]:
        assert REGISTER[source]["location"].split("@")[0].removeprefix("https://github.com/") in notice, source
    for word in SYSTEM["trademark_words"]:
        assert word in notice, word
