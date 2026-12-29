"""The registers behind every value (blueprint 7.1, 7.2): the sources with their licences as read,
the gaps with the evidence that the system is silent, and the one source that governs each part.

A licence is never carried twice: a gap row names its register row, and the register holds the
licence and where it was read (P1).
"""
from __future__ import annotations

import re

from oxygen import repo

ROOT = repo.ROOT
REGISTER = repo.load_json(ROOT / "sources" / "register.json")["sources"]
GAPS = repo.load_json(ROOT / "sources" / "gaps.json")["gaps"]
PRECEDENCE = repo.load_json(ROOT / "sources" / "precedence.json")["parts"]
SOURCES = {row["id"]: row for row in REGISTER}
DECISIONS = {path.stem for path in (ROOT / "decisions").glob("*.json")}
DTCG_FORMAT = "https://www.designtokens.org/schemas/2025.10/format.json"

FLOOR_SOURCES = 33
FLOOR_GAPS = 10
FLOOR_PARTS = 18


def test_the_register_guards_see_the_registers():
    assert len(REGISTER) >= FLOOR_SOURCES, f"sources/register.json holds {len(REGISTER)} rows"
    assert len(GAPS) >= FLOOR_GAPS, f"sources/gaps.json holds {len(GAPS)} rows"
    assert len(PRECEDENCE) >= FLOOR_PARTS, f"sources/precedence.json holds {len(PRECEDENCE)} parts"


def test_source_ids_are_unique_and_every_licence_says_where_it_was_read():
    ids = [row["id"] for row in REGISTER]
    assert len(ids) == len(set(ids)), f"a source id repeats: {sorted(ids)}"
    for row in REGISTER:
        assert row["licence"].strip() and row["read_at"].strip(), f"{row['id']}: a licence without where it was read"
        assert re.fullmatch(r"20\d\d-\d\d-\d\d", row["read_on"]), row["id"]


def test_every_gap_names_its_silence_its_source_and_who_decided():
    """A gap row with no source chosen cannot enter: it stays an open decision (blueprint 7.2)."""
    ids = [row["id"] for row in GAPS]
    assert len(ids) == len(set(ids)), f"a gap id repeats: {sorted(ids)}"
    for row in GAPS:
        where = row["id"]
        assert row["silence"]["searched"] and row["silence"]["at"], f"{where}: no evidence that the system is silent"
        unknown = [source for source in row["sources"] if source not in SOURCES]
        assert row["sources"] and not unknown, f"{where}: sources {unknown or row['sources']} are not register rows"
        assert row["snippets"], f"{where}: no quoted words from the chosen source"
        for snippet in row["snippets"]:
            assert snippet["source"] in row["sources"], f"{where}: a snippet from {snippet['source']}, which the row does not choose"
            assert 0 < len(snippet["words"].split()) < 30, f"{where}: a snippet is a short quotation"
        decided = row["decided_by"]
        assert decided in DECISIONS or decided.startswith("https://"), f"{where}: decided by {decided!r}"
        assert row["status"] in {"adopted", "studied, not adopted"}, f"{where}: status {row['status']!r}"


def test_one_source_governs_each_part_in_each_scope():
    """One governing source per part per system (blueprint 7.1): a part with two sources is two
    answers to one question."""
    seen = {}
    for row in PRECEDENCE:
        key = (row["part"], row["scope"])
        assert key not in seen, f"{key} is governed twice"
        seen[key] = row["governed_by"]
        governed = row["governed_by"]
        assert governed in SOURCES or governed in {gap["id"] for gap in GAPS}, (
            f"{key}: governed by {governed!r}, which is neither a source nor a gap row")


def test_every_system_has_its_governing_source():
    for path in sorted((ROOT / "systems").glob("*/system.json")):
        system = path.parent.name
        assert any(row["scope"] == f"system:{system}" for row in PRECEDENCE), (
            f"systems/{system}: no part of it names its governing source in sources/precedence.json")


def test_the_dtcg_schema_is_recorded_with_its_hash():
    """The DTCG schemas are fetched by URL in CI and never vendored, because the repository's
    licence does not say which of its two licences covers them (blueprint 2.2, 7.7)."""
    rows = [row for row in REGISTER if row["location"] == DTCG_FORMAT]
    assert len(rows) == 1, f"sources/register.json has {len(rows)} rows for {DTCG_FORMAT}"
    assert re.fullmatch(r"[0-9a-f]{64}", rows[0].get("sha256", "")), "the DTCG schema's SHA-256 is not recorded"
    vendored = [path for path in repo.tracked_files(ROOT) if path.endswith("format.json")]
    assert not vendored, f"{vendored}: the DTCG schema is fetched in CI, never committed"
