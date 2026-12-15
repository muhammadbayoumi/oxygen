"""The ledger: one entry per pull request, the version the tool writes (never typed), the
changelog it renders, and what a release may tag (blueprint 7.4).

The owner "approves each bump, not its number" (ScrapeX@5922369cacedb284941f0eb829022a13d07cc334:CLAUDE.md:72-75),
and "A rebase drops a VERSION commit silently"
(ScrapeX@5922369cacedb284941f0eb829022a13d07cc334:.github/workflows/version-intent.yml:3-8),
so the number is computed from main's version and the kind, and checked on every pull request.
"""
from __future__ import annotations

import json

import pytest

from conftest import entry
from oxygen import ledger, repo

ROOT = repo.ROOT


# Decision 9 A (2026-12-01): while the major is 0, the kind moves the number one place down,
# as Cargo documents for 0.y.z; no 0.0.z is ever released; 0.1.0 and 1.0.0 are declared.
@pytest.mark.parametrize("base,kind,to,expected", [
    ("0.0.0", "patch", None, "0.0.0"),
    ("0.0.0", "minor", None, "0.0.0"),
    ("0.0.0", "major", None, "0.0.0"),
    ("0.0.0", "minor", "0.1.0", "0.1.0"),
    ("0.1.0", "patch", None, "0.1.1"),
    ("0.1.0", "minor", None, "0.1.1"),
    ("0.1.0", "major", None, "0.2.0"),
    ("0.4.7", "major", None, "0.5.0"),
    ("0.4.7", "minor", "1.0.0", "1.0.0"),
    ("1.2.3", "patch", None, "1.2.4"),
    ("1.2.3", "minor", None, "1.3.0"),
    ("1.2.3", "major", None, "2.0.0"),
])
def test_the_version_moves_by_the_rules_of_7_4(base, kind, to, expected):
    assert ledger.next_version(base, kind, to=to, adds_second_product=(to == "1.0.0")) == expected


def test_0_1_0_is_declared_only_from_0_0_0():
    with pytest.raises(ledger.LedgerError, match="0.1.0"):
        ledger.next_version("0.1.0", "minor", to="0.1.0")


def test_1_0_0_is_declared_only_by_the_pull_request_that_adds_a_second_product():
    with pytest.raises(ledger.LedgerError, match="second product"):
        ledger.next_version("0.3.0", "major", to="1.0.0", adds_second_product=False)


def test_an_unknown_kind_is_refused():
    with pytest.raises(ledger.LedgerError, match="kind"):
        ledger.next_version("0.1.0", "huge")


def test_the_version_is_the_one_the_ledger_implies():
    entries = ledger.load_entries(ROOT)
    assert entries, "the ledger holds no entry; every pull request adds one"
    assert ledger.read_version(ROOT) == ledger.implied_version(entries), (
        "ledger/version.json disagrees with the entries; it is written by `oxygen.py intent`, "
        "never by hand")


def test_the_changelog_is_its_rendering_and_says_it_is_generated():
    """CHANGELOG.md is generated from ledger/ and never edited by hand: an edit to a generated
    copy is erased by the next run "with no diff, no failing test"
    (ScrapeX@5922369cacedb284941f0eb829022a13d07cc334:tests/test_design_system.py:30-52)."""
    text = repo.read_text(ROOT / "CHANGELOG.md")
    assert text is not None, "CHANGELOG.md is missing"
    assert text.startswith(ledger.GENERATED_HEADER), "CHANGELOG.md does not say it is generated"
    assert text == ledger.render_changelog(ledger.load_entries(ROOT)), (
        "CHANGELOG.md differs from its rendering; run `python -I tools/oxygen.py intent`, "
        "never edit it by hand")


def test_the_changelog_keeps_unreleased_first_and_the_sections_in_their_order():
    entries = [
        dict(entry("minor", "0.0.0", "Skeleton", "2026-12-01", section="Added"), slug="a"),
        dict(entry("minor", "0.1.0", "Packs", "2026-12-03", to="0.1.0", section="Added"), slug="b"),
        dict(entry("patch", "0.1.1", "A value restored", "2026-12-04", section="Fixed"), slug="c"),
        dict(entry("minor", "0.1.1", "A role", "2026-12-04", section="Added"), slug="d"),
    ]
    text = ledger.render_changelog(entries)
    assert text.index("## [Unreleased]") < text.index("## [0.1.1] - 2026-12-04") < text.index(
        "## [0.1.0] - 2026-12-03")
    section = text[text.index("## [0.1.1]"):text.index("## [0.1.0]")]
    assert section.index("### Added") < section.index("### Fixed")
    released = text[text.index("## [0.1.0]"):]
    assert "Skeleton" in released and "Packs" in released, (
        "entries made at 0.0.0 are released with 0.1.0")


def test_a_release_tags_only_what_the_ledger_says_and_never_twice(history):
    h = history
    h.commit("skeleton", {"ledger/version.json": {"version": "0.0.0"},
                          "ledger/entries/skeleton.json": entry("minor", "0.0.0", "Skeleton")})
    plan = ledger.release_plan(h.path)
    assert plan["action"] == "nothing" and "nothing to tag" in plan["message"]

    h.commit("first release", {"ledger/version.json": {"version": "0.1.0"},
                               "ledger/entries/packs.json": entry("minor", "0.1.0", "Packs", to="0.1.0")})
    plan = ledger.release_plan(h.path)
    assert plan["action"] == "tag" and plan["tag"] == "v0.1.0"
    assert "Skeleton" in plan["notes"] and "Packs" in plan["notes"]

    h.tag("v0.1.0")
    plan = ledger.release_plan(h.path)
    assert plan["action"] == "nothing" and "already exists" in plan["message"]


def test_a_release_refuses_an_entry_that_came_after_its_tag_without_a_bump(history):
    """Judge A14: two pull requests that bumped from the same main would ship under one
    number. The second one's entry names a version that is already tagged."""
    h = history
    h.commit("first release", {"ledger/version.json": {"version": "0.1.0"},
                               "ledger/entries/packs.json": entry("minor", "0.1.0", "Packs", to="0.1.0")})
    h.tag("v0.1.0")
    h.commit("late", {"ledger/entries/late.json": entry("patch", "0.1.0", "Late")})
    plan = ledger.release_plan(h.path)
    assert plan["action"] == "refuse"
    assert "late" in plan["message"]



def _released_then(h, *later):
    """v0.1.0 tagged, then one commit per (slug, version) that sets that version."""
    h.commit("first release", {"ledger/version.json": {"version": "0.1.0"},
                               "ledger/entries/packs.json": entry("minor", "0.1.0", "Packs", to="0.1.0")})
    h.tag("v0.1.0")
    for slug, version in later:
        h.commit(slug, {"ledger/version.json": {"version": version},
                        f"ledger/entries/{slug}.json": entry("patch", version, slug)})


def test_a_release_refuses_a_version_below_it_that_was_never_tagged(history):
    """oxygen#16: CI on main cancelled under 0.1.1 leaves it untagged; tagging 0.1.2 would ship
    0.1.1's entries in no release's notes. The refusal names the skipped version."""
    h = history
    _released_then(h, ("pr-a", "0.1.1"), ("pr-b", "0.1.2"))
    plan = ledger.release_plan(h.path)
    assert plan["action"] == "refuse"
    assert "['0.1.1']" in plan["message"] and "never tagged" in plan["message"]
    assert "Re-run CI" in plan["message"]


def test_a_release_names_every_skipped_version_oldest_first(history):
    h = history
    _released_then(h, ("pr-a", "0.1.1"), ("pr-b", "0.1.2"), ("pr-c", "0.1.3"))
    plan = ledger.release_plan(h.path)
    assert plan["action"] == "refuse" and "['0.1.1', '0.1.2']" in plan["message"]


def test_a_release_tags_once_the_skipped_version_is_tagged(history):
    h = history
    _released_then(h, ("pr-a", "0.1.1"), ("pr-b", "0.1.2"))
    h.tag("v0.1.1")
    plan = ledger.release_plan(h.path)
    assert plan["action"] == "tag" and plan["tag"] == "v0.1.2"
    assert "pr-b" in plan["notes"] and "pr-a" not in plan["notes"]


def test_a_release_ignores_an_untagged_version_below_the_newest_tag(history):
    """Only a version between the newest tag and the current one is skipped: one below the newest
    tag shipped its place to that tag already, and refusing it would block every release after."""
    h = history
    _released_then(h, ("pr-a", "0.1.1"), ("pr-b", "0.1.2"))
    h.tag("v0.1.2")
    h.commit("pr-c", {"ledger/version.json": {"version": "0.1.3"},
                      "ledger/entries/pr-c.json": entry("patch", "0.1.3", "pr-c")})
    plan = ledger.release_plan(h.path)
    assert plan["action"] == "tag" and plan["tag"] == "v0.1.3"


def test_a_release_with_no_tag_yet_refuses_an_untagged_0_1_0_below_it(history):
    """Before any tag, the first release is 0.1.0: a version above it is refused until 0.1.0 is
    tagged. The entries made at 0.0.0 count as 0.1.0."""
    h = history
    h.commit("skeleton", {"ledger/version.json": {"version": "0.0.0"},
                          "ledger/entries/skeleton.json": entry("minor", "0.0.0", "Skeleton")})
    h.commit("pr-a", {"ledger/version.json": {"version": "0.1.1"},
                      "ledger/entries/pr-a.json": entry("patch", "0.1.1", "pr-a")})
    plan = ledger.release_plan(h.path)
    assert plan["action"] == "refuse" and "['0.1.0']" in plan["message"]


def _base_at(h, version: str) -> None:
    h.commit("main", {"ledger/version.json": {"version": version},
                      "ledger/entries/base.json": entry("minor", version, "Base"),
                      "consumers/registry.json": {"products": [
                          {"id": "first", "names": ["First"], "repository": "owner/first",
                           "declaration": "oxygen.json"}]}})
    h.git("checkout", "-q", "-b", "feature")


def test_intent_writes_the_entry_the_version_and_the_changelog(history):
    h = history
    _base_at(h, "0.1.0")
    ledger.intent(h.path, kind="minor", summary="Add a role", section="Added", base_ref="main",
                  slug="add-a-role", today="2026-12-02")
    assert ledger.read_version(h.path) == "0.1.1"
    written = json.loads((h.path / "ledger" / "entries" / "add-a-role.json").read_text(encoding="utf-8"))
    assert written["version"] == "0.1.1" and written["kind"] == "minor"
    changelog = (h.path / "CHANGELOG.md").read_text(encoding="utf-8")
    assert changelog == ledger.render_changelog(ledger.load_entries(h.path))


def test_intent_refuses_0_1_0_from_a_released_version(history):
    h = history
    _base_at(h, "0.1.0")
    with pytest.raises(ledger.LedgerError, match="0.1.0"):
        ledger.intent(h.path, kind="minor", summary="Again", base_ref="main", slug="again",
                      to="0.1.0", today="2026-12-02")


def test_verify_accepts_one_entry_and_the_version_it_implies(history):
    h = history
    _base_at(h, "0.1.0")
    h.commit("feature", {"ledger/version.json": {"version": "0.1.1"},
                         "ledger/entries/role.json": entry("minor", "0.1.1", "A role")})
    assert ledger.verify_intent(h.path, "main") == []


def test_verify_refuses_a_pull_request_without_an_entry(history):
    h = history
    _base_at(h, "0.1.0")
    h.commit("feature", {"README.md": "changed\n"})
    errors = ledger.verify_intent(h.path, "main")
    assert errors and "no ledger entry" in errors[0]


def test_verify_refuses_a_version_the_rebase_dropped(history):
    h = history
    _base_at(h, "0.1.0")
    h.commit("feature", {"ledger/entries/role.json": entry("minor", "0.1.1", "A role")})
    errors = ledger.verify_intent(h.path, "main")
    assert errors and any("0.1.1" in error for error in errors)


def test_verify_refuses_two_entries_in_one_pull_request(history):
    h = history
    _base_at(h, "0.1.0")
    h.commit("feature", {"ledger/version.json": {"version": "0.1.1"},
                         "ledger/entries/one.json": entry("minor", "0.1.1", "One"),
                         "ledger/entries/two.json": entry("minor", "0.1.1", "Two")})
    errors = ledger.verify_intent(h.path, "main")
    assert errors and "one entry" in errors[0]


def test_verify_reads_a_base_without_a_ledger_as_0_0_0(history):
    h = history
    h.commit("root", {"README.md": "# oxygen\n"})
    h.git("checkout", "-q", "-b", "feature")
    h.commit("skeleton", {"ledger/version.json": {"version": "0.0.0"},
                          "ledger/entries/skeleton.json": entry("minor", "0.0.0", "Skeleton")})
    assert ledger.verify_intent(h.path, "main") == []


# The kind a change demands is computed from `dist/api.json` against main (blueprint 7.4): a
# public name removed or renamed, or a type changed, is a major change; an addition is a minor.
API = {"$comment": "GENERATED by tools/oxygen.py build", "roles": {"color.background": "color", "color.ring": "color"},
       "packs": ["supabase.dark", "supabase.light"],
       "declaration": {"oxygen": "required", "contrast": "optional"}}


def _api(**changes) -> dict:
    made = json.loads(json.dumps(API))
    made.update(changes)
    return made


def _feature_with_api(h, base_api, head_api) -> None:
    h.commit("main", {"ledger/version.json": {"version": "0.1.0"},
                      "ledger/entries/base.json": entry("minor", "0.1.0", "Base"),
                      "dist/api.json": base_api})
    h.git("checkout", "-q", "-b", "feature")
    h.write({"dist/api.json": head_api})


@pytest.mark.parametrize("head,kind", [
    (_api(), None),
    (_api(roles={**API["roles"], "color.info": "color"}), "minor"),
    (_api(roles={"color.background": "color"}), "major"),
    (_api(roles={"color.background": "color", "color.ring": "dimension"}), "major"),
    (_api(packs=["supabase.dark", "supabase.light", "supabase.dark+warm"]), "minor"),
    (_api(packs=["supabase.light"]), "major"),
    (_api(declaration={"oxygen": "required", "contrast": "required"}), "major"),
    (_api(declaration={"oxygen": "required", "contrast": "optional", "motion": "optional"}), "minor"),
    (_api(declaration={"oxygen": "required", "contrast": "optional", "motion": "required"}), "major"),
])
def test_the_kind_is_computed_from_the_public_api(history, head, kind):
    _feature_with_api(history, API, head)
    assert ledger.computed_kind(history.path, "main") == kind


def test_the_first_public_api_is_an_addition(history):
    h = history
    h.commit("main", {"ledger/version.json": {"version": "0.0.0"},
                      "ledger/entries/base.json": entry("minor", "0.0.0", "Base")})
    h.git("checkout", "-q", "-b", "feature")
    h.write({"dist/api.json": API})
    assert ledger.computed_kind(h.path, "main") == "minor"


def test_intent_refuses_a_kind_lower_than_the_api_demands(history):
    _feature_with_api(history, API, _api(roles={"color.background": "color"}))
    with pytest.raises(ledger.LedgerError, match="major"):
        ledger.intent(history.path, kind="minor", summary="Drop the ring", base_ref="main",
                      slug="drop-the-ring", today="2026-12-10")


def test_verify_refuses_a_kind_lower_than_the_api_demands(history):
    h = history
    _feature_with_api(h, API, _api(roles={"color.background": "color"}))
    h.commit("feature", {"ledger/version.json": {"version": "0.1.1"},
                         "ledger/entries/drop.json": entry("minor", "0.1.1", "Drop the ring")})
    errors = ledger.verify_intent(h.path, "main")
    assert errors and any("major" in error for error in errors), errors


@pytest.mark.parametrize("base, kind, computed, expected", [
    ("0.1.0", "minor", "major", True),
    ("0.1.0", "patch", "minor", True),
    ("0.1.0", "minor", "minor", False),
    ("0.1.0", "major", "minor", False),
    ("0.1.0", "patch", None, False),
    ("0.0.0", "patch", "major", False),
])
def test_a_kind_is_too_low_only_under_the_computed_one_and_never_from_0_0_0(base, kind, computed, expected):
    assert ledger.kind_too_low(base, kind, computed) is expected


# oxygen#31: the refusals and the entry's own version check, each pinned by its message.
def test_1_0_0_is_refused_once_main_has_left_0_y_z():
    with pytest.raises(ledger.LedgerError, match="already at 1.2.3"):
        ledger.next_version("1.2.3", "major", to="1.0.0", adds_second_product=True)


def test_a_to_that_is_not_a_milestone_is_refused():
    with pytest.raises(ledger.LedgerError) as refused:
        ledger.next_version("0.1.0", "minor", to="0.2.0")
    assert str(refused.value) == "--to takes 0.1.0 or 1.0.0, not '0.2.0'"


def test_verify_refuses_an_entry_that_names_the_wrong_version(history):
    h = history
    _base_at(h, "0.1.0")
    h.commit("feature", {"ledger/version.json": {"version": "0.1.1"},
                         "ledger/entries/role.json": entry("minor", "0.1.2", "A role")})
    assert ledger.verify_intent(h.path, "main") == [
        "ledger/entries/role.json says 0.1.2, but a minor change from main's 0.1.0 makes 0.1.1"]


def test_a_registry_that_already_held_two_products_adds_no_second_one(history):
    h = history
    h.commit("main", {"ledger/version.json": {"version": "0.4.0"},
                      "ledger/entries/base.json": entry("minor", "0.4.0", "Base"),
                      "consumers/registry.json": {"products": [
                          {"id": "first", "names": ["First"], "repository": "owner/first",
                           "declaration": "oxygen.json"},
                          {"id": "second", "names": ["Second"], "repository": "owner/second",
                           "declaration": "oxygen.json"}]}})
    h.git("checkout", "-q", "-b", "feature")
    assert ledger.adds_second_product(h.path, "main") is False


# oxygen#32: the computed kind's boundary, the 0.0.0 exemption, and a release below a tag.
def _feature_with_api_at_0_0_0(h, base_api, head_api) -> None:
    h.commit("main", {"ledger/version.json": {"version": "0.0.0"},
                      "ledger/entries/base.json": entry("minor", "0.0.0", "Base"),
                      "dist/api.json": base_api})
    h.git("checkout", "-q", "-b", "feature")
    h.write({"dist/api.json": head_api})


def test_intent_accepts_a_kind_equal_to_the_one_the_api_demands(history):
    _feature_with_api(history, API, _api(roles={**API["roles"], "color.info": "color"}))
    made = ledger.intent(history.path, kind="minor", summary="Add info", base_ref="main",
                         slug="add-info", today="2026-12-10")
    assert made["version"] == "0.1.1"


def test_verify_accepts_a_kind_equal_to_the_one_the_api_demands(history):
    h = history
    _feature_with_api(h, API, _api(roles={**API["roles"], "color.info": "color"}))
    h.commit("feature", {"ledger/version.json": {"version": "0.1.1"},
                         "ledger/entries/info.json": entry("minor", "0.1.1", "Add info")})
    assert ledger.verify_intent(h.path, "main") == []


def test_intent_at_0_0_0_accepts_a_kind_lower_than_the_api_demands(history):
    _feature_with_api_at_0_0_0(history, API, _api(roles={"color.background": "color"}))
    assert ledger.computed_kind(history.path, "main") == "major"
    made = ledger.intent(history.path, kind="patch", summary="Drop the ring", base_ref="main",
                         slug="drop-the-ring", today="2026-12-10")
    assert made["version"] == "0.0.0"


def test_verify_at_0_0_0_accepts_a_kind_lower_than_the_api_demands(history):
    h = history
    _feature_with_api_at_0_0_0(h, API, _api(roles={"color.background": "color"}))
    h.commit("feature", {"ledger/entries/drop.json": entry("patch", "0.0.0", "Drop the ring")})
    assert ledger.verify_intent(h.path, "main") == []


def test_a_release_below_an_existing_tag_is_refused(history):
    h = history
    h.commit("first release", {"ledger/version.json": {"version": "0.1.0"},
                               "ledger/entries/packs.json": entry("minor", "0.1.0", "Packs", to="0.1.0")})
    h.tag("v0.2.0")
    plan = ledger.release_plan(h.path)
    assert plan["action"] == "refuse"
    assert plan["message"] == "refusing to release: the version 0.1.0 is below v0.2.0, which exists"
