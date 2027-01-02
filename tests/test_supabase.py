"""Supabase at its pin: the reading, the derivation, and every value against its source.

Values are never typed here. The derivation evaluates Supabase's own declarations, stored with
their lines in systems/supabase/upstream/declarations.json, and the goldens are the design
reference's verified hexes, each row naming the line it rests on (blueprint 3.3, 3.7).
"""
from __future__ import annotations

import json
import re

import pytest

from oxygen import derive, repo, upstream

ROOT = repo.ROOT
SYSTEM = json.loads(repo.read_text(ROOT / "systems" / "supabase" / "system.json"))
FIXTURE = json.loads(repo.read_text(ROOT / "systems" / "supabase" / "upstream" / "declarations.json"))
NOTICE = repo.read_text(ROOT / "systems" / "supabase" / "NOTICE.txt")
GOLDENS = json.loads(repo.read_text(ROOT / "tests" / "fixtures" / "goldens" / "supabase.json"))["rows"]
PIN = SYSTEM["upstream"]["commit"]
FLOOR_GOLDENS = 90

DERIVED = {theme: derive.derive(SYSTEM, FIXTURE, theme) for theme in SYSTEM["derive"]["themes"]}


def test_the_golden_guard_sees_every_role():
    assert len(GOLDENS) >= FLOOR_GOLDENS, (
        f"found {len(GOLDENS)} golden rows; the first version's 47 roles, light and dark, are 94")


@pytest.mark.parametrize("row", GOLDENS, ids=lambda row: f"{row['theme']}-{row['role']}")
def test_every_derived_role_equals_the_reference(row):
    found = DERIVED[row["theme"]].get(f"--{row['role']}")
    assert found is not None, f"--{row['role']} is not derived in {row['theme']}"
    assert found.hex == row["hex"], (
        f"{row['theme']} --{row['role']}: derived {found.hex}, the reference verified {row['hex']} "
        f"({row['fact']}, {row['formula']})")


@pytest.mark.parametrize("row", GOLDENS, ids=lambda row: f"{row['theme']}-{row['role']}")
def test_every_golden_describes_itself_and_cites_the_line_it_rests_on(row):
    """The fact id is a label, never the proof: each row names its formula's line at the pin,
    its inputs and the method, and the line is the one the reading recorded."""
    assert row["method"].startswith("B-001:") and "rounded half up" in row["method"]
    assert row["inputs"]
    path, line = re.fullmatch(r"supabase/(.+)@[0-9a-f]+:(\d+)", row["formula"]).groups()
    declared = upstream.declared(FIXTURE, path)
    assert declared.get(f"--{row['role']}", {}).get("line") == int(line), (
        f"{row['formula']} is not where the reading found --{row['role']}")


def test_every_derived_colour_cites_its_declaration():
    """A formula without its citation is refused (blueprint 4.4): every value the derivation
    produces names the file and line that declared it."""
    for theme, colours in DERIVED.items():
        assert len(colours) >= 47, f"{theme} derives only {len(colours)} colours"
        for name, found in colours.items():
            assert found.source and re.fullmatch(r".+\.css:\d+", found.source), (theme, name)


def test_an_input_a_theme_omits_falls_back_to_root():
    """Dark declares no --surface-hue, so :root's var(--hue) supplies 159 (fact B-M1-002's case);
    light declares 34."""
    assert derive.scalar(SYSTEM, FIXTURE, "dark", "--surface-hue") == 159
    assert derive.scalar(SYSTEM, FIXTURE, "light", "--surface-hue") == 34


def test_root_does_not_equal_dark():
    """B-006: root says it mirrors dark, and at the pin it does not."""
    root = derive.derive(SYSTEM, FIXTURE, None)
    assert root["--background"].hex == "#0d110e" != DERIVED["dark"]["--background"].hex
    assert root["--foreground"].hex == "#eaf0ec"


def test_light_declares_no_warning_default():
    """B-039: light.css comments --warning-default out; a comment is not a declaration."""
    assert "--warning-default" not in DERIVED["light"]
    assert DERIVED["dark"]["--warning-default"].hex == "#db8e00"


def test_the_brand_utility_is_not_primary():
    """B-044: the `brand` utility maps to --brand-default, not to --primary."""
    for theme in DERIVED:
        assert DERIVED[theme]["--brand-default"].hex != DERIVED[theme]["--primary"].hex


def test_one_pin_everywhere():
    """The SHA in system.json, the reading, the NOTICE's Commit line and every Supabase
    citation in Oxygen are one commit (ScrapeX@5922369cacedb284941f0eb829022a13d07cc334:tools/read_supabase_tokens.py:129-134)."""
    assert re.fullmatch(r"[0-9a-f]{40}", PIN)
    assert FIXTURE["commit"] == PIN, "the reading was made at another commit; run read-upstream"
    notice_pin = re.search(r"^\s*Commit\s+([0-9a-f]{40})", NOTICE, re.M)
    assert notice_pin and notice_pin.group(1) == PIN, "NOTICE.txt pins another commit"
    stray, seen = [], 0
    for path in repo.tracked_files(ROOT):
        if repo.under(path, "drafts"):
            continue
        text = repo.read_text(ROOT / path) or ""
        for sha in re.findall(r"\bsupabase/[^\s@`'\"]+@([0-9a-f]{7,40})", text):
            seen += 1
            if not PIN.startswith(sha):
                stray.append(f"{path}: @{sha}")
    assert seen >= 90, f"found {seen} Supabase citations; the goldens alone carry more"
    assert not stray, f"{stray}: a Supabase citation at a commit other than the pin"


def test_scrapex_reads_supabase_at_the_same_pin():
    """Until ScrapeX's readers retire into Oxygen's, Supabase is read in two places, and a
    re-pin of either must show (blueprint 3.3, R20). The register records the pin ScrapeX's
    NOTICE holds, as a pinned citation; a re-pin moves this row only when ScrapeX moves, or
    when the owner rules the divergence."""
    rows = [row for row in json.loads(repo.read_text(ROOT / "sources" / "register.json"))["sources"]
            if row["id"] == "scrapex-supabase-pin"]
    assert len(rows) == 1, "sources/register.json has no row for the pin ScrapeX's NOTICE holds"
    assert re.fullmatch(r"ScrapeX@[0-9a-f]{40}:design/supabase\.NOTICE\.txt:\d+", rows[0]["location"])
    assert rows[0]["records"] == PIN, (
        f"ScrapeX reads Supabase at {rows[0]['records'][:12]} and Oxygen at {PIN[:12]}; move one, "
        f"or record the owner's ruling on the divergence")


def test_the_notice_lists_exactly_the_files_read():
    """The attribution covers every file read, and no other
    (ScrapeX@5922369cacedb284941f0eb829022a13d07cc334:design/supabase.NOTICE.txt:38-39)."""
    block = re.search(r"Files read:\n((?:    \S+\n)+)", NOTICE)
    assert block, "NOTICE.txt has no `Files read:` block"
    listed = block.group(1).split()
    assert listed == SYSTEM["reads"] == [entry["path"] for entry in FIXTURE["files"]]


def _in_eight_digits(colour: str, alpha: float = 1) -> str:
    return colour if len(colour) == 9 or alpha == 1 else f"{colour}{round(alpha * 255):02x}"


def test_the_notice_lists_every_value_a_mandate_moved():
    """Apache-2.0, section 4(b): what was changed is said where the values go."""
    mandates = [row for row in json.loads(repo.read_text(ROOT / "sources" / "mandates.json"))["mandates"]
                if row["system"] == "supabase"]
    assert len(mandates) >= 8, f"found {len(mandates)} mandates on Supabase's colours"
    wanted = [f'{row["role"]}, {row["theme"]}: {row["replaces"]} is {_in_eight_digits(row["value"]["hex"], row["value"].get("alpha", 1))} '
              f'(decisions/{row["decision"][:4]})' for row in mandates]
    assert re.findall(r"^ +(color\.\S+, \w+: .*)$", NOTICE, re.M) == wanted


def test_the_reading_is_whole_and_sorted():
    assert [entry["path"] for entry in FIXTURE["files"]] == SYSTEM["reads"]
    for entry in FIXTURE["files"]:
        assert re.fullmatch(r"[0-9a-f]{64}", entry["sha256"])
        assert entry["blocks"], f"{entry['path']}: read no block"
        lines = [d["line"] for block in entry["blocks"] for d in block["declarations"]]
        assert lines == sorted(lines), f"{entry['path']}: declarations out of order"
