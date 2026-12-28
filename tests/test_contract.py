"""The contract: the closed list of roles a component may name, and everything a product may
rely on about them (blueprint 3.2, 3.5).

Cases are read from the contract's own files, never from a list typed here a second time. Each
guard asserts a floor, so a contract emptied by mistake cannot pass.
"""
from __future__ import annotations

import json
import re

import pytest

from oxygen import contract, repo

ROOT = repo.ROOT
CONTRACT = contract.load(ROOT)
REGISTER = {row["id"] for row in repo.load_json(ROOT / "sources" / "register.json")["sources"]}
GAPS = {row["id"] for row in repo.load_json(ROOT / "sources" / "gaps.json")["gaps"]}
DECISIONS = {path.stem for path in (ROOT / "decisions").glob("*.json")}

# Floors sit below today's counts on purpose (blueprint 3.7): a count may fall when a role is
# retired, never to nothing. The list itself lives once, in contract/roles.json.
FLOOR_ROLES = 40
FLOOR_PAIRS = 40

PAIRS = [(role["id"], number, pair) for role in CONTRACT.roles
         for number, pair in enumerate(role.get("pairs", []))]
PINNED_UPSTREAM = re.compile(r"\bsupabase/[^\s@]+@[0-9a-f]{7,40}:\d+(?:-\d+)?")


def test_the_contract_guards_see_the_contract():
    assert len(CONTRACT.roles) >= FLOOR_ROLES, (
        f"contract/roles.json holds {len(CONTRACT.roles)} roles; the guards below walk them")
    assert len(PAIRS) >= FLOOR_PAIRS, (
        f"contract/roles.json declares {len(PAIRS)} pairs; the contrast gate walks them")


def test_role_ids_are_unique_and_carry_their_family():
    ids = [role["id"] for role in CONTRACT.roles]
    doubled = sorted({role for role in ids if ids.count(role) > 1})
    assert not doubled, f"{doubled}: a role defined twice"
    families = {family["id"] for family in CONTRACT.families}
    for role in CONTRACT.roles:
        family, _, name = role["id"].partition(".")
        assert family == role["family"], f"{role['id']}: its id says {family}, its family {role['family']}"
        assert family in families, f"{role['id']}: no family {family!r} in contract/families.json"
        assert re.fullmatch(r"[a-z][a-z0-9]*(?:-[a-z0-9]+)*", name), f"{role['id']}: not a generic word"


def test_every_role_says_what_it_means_and_where_its_name_comes_from():
    """Names are Supabase's semantic names (blueprint 3.2): each meaning ends on the line at
    the pin that declares or describes it, so the name has a reference, not an invention."""
    missing = [role["id"] for role in CONTRACT.roles if not PINNED_UPSTREAM.search(role["meaning"])]
    assert not missing, f"{missing}: a meaning that cites no line at the pin"


def test_every_pair_is_drawn_among_roles_in_a_known_class():
    colour = {role["id"] for role in CONTRACT.roles if role["family"] == "color"}
    problems = []
    for role, number, pair in PAIRS:
        where = f"{role} pair {number}"
        if role not in colour:
            problems.append(f"{where}: only a colour role has pairs")
        for side in ("on", "against"):
            for backdrop in pair.get(side, []):
                if backdrop not in colour:
                    problems.append(f"{where}: {side} names {backdrop!r}, which is no colour role")
        if pair["class"] not in CONTRACT.classes:
            problems.append(f"{where}: class {pair['class']!r} is not in the contract's classes")
        if not PINNED_UPSTREAM.search(pair["where"]):
            problems.append(f"{where}: says where it is drawn without a line at the pin")
    assert not problems, problems


def test_no_pair_is_declared_twice():
    """One pair, one class: the same role on the same backdrop, compared with the same colour
    in the same appearance, is measured once, against the class he ruled for it."""
    seen = {}
    for role, number, pair in PAIRS:
        key = (role, tuple(pair["on"]), tuple(pair.get("against", pair["on"])), pair.get("appearance"))
        assert key not in seen, f"{role}: pair {number} repeats pair {seen[key]}"
        seen[key] = number


def test_every_class_has_its_floor_and_its_source():
    """Decision 0008: text 4.5:1, large text 3:1, non-text and focus 3:1; a decorative pair is
    measured and reported, never asserted (blueprint 3.7). The floor's source is the gap row
    that chose WCAG 2.2, because Supabase states no ratio."""
    assert set(CONTRACT.classes) >= {"text", "large-text", "non-text", "focus", "decorative"}
    for name, spec in CONTRACT.classes.items():
        assert spec["gap"] in GAPS, f"class {name}: names gap row {spec['gap']!r}, which is not in sources/gaps.json"
        assert spec["decided_by"] in DECISIONS, f"class {name}: names decision {spec['decided_by']!r}, which does not exist"
        if name == "decorative":
            assert spec["floor"] is None, "a decorative pair is never asserted"
        else:
            assert isinstance(spec["floor"], (int, float)) and spec["floor"] >= 3, (name, spec["floor"])
    assert CONTRACT.classes["text"]["floor"] == 4.5
    assert CONTRACT.classes["non-text"]["floor"] == CONTRACT.classes["focus"]["floor"] == 3


def test_the_generated_names_are_unique_and_follow_the_grammar():
    """`color.muted-foreground` becomes `ThemeColors.MutedForeground` and `color.brand-200`
    becomes `ThemeColors.Brand200` (blueprint 3.2): two roles may never meet in one name."""
    names = {role["id"]: contract.csharp_name(role["id"], CONTRACT.names) for role in CONTRACT.roles}
    assert names["color.muted-foreground"] == "ThemeColors.MutedForeground"
    assert names["color.brand-200"] == "ThemeColors.Brand200"
    values = list(names.values())
    doubled = sorted({name for name in values if values.count(name) > 1})
    assert not doubled, f"{doubled}: two roles generate one name"
    for name in values:
        assert re.fullmatch(r"[A-Z][A-Za-z]*\.[A-Z][A-Za-z0-9]*", name), name


def test_the_css_names_are_unique_and_follow_the_grammar():
    """`color.muted-foreground` becomes `--color-muted-foreground`: the role's id with its dot as a
    hyphen, so a family's name and a role's words may never meet in one name (oxygen#132)."""
    names = {role["id"]: contract.css_name(role["id"]) for role in CONTRACT.roles}
    examples = CONTRACT.names["css"]["examples"]
    assert set(examples) == {"color.muted-foreground", "color.brand-200"}
    assert {role: names[role] for role in examples} == examples
    values = list(names.values())
    doubled = sorted({name for name in values if values.count(name) > 1})
    assert not doubled, f"{doubled}: two roles have one CSS name"
    for name in values:
        assert re.fullmatch(r"--[a-z]+(-[a-z0-9]+)+", name), name


def test_every_family_has_a_switch_class_on_every_platform_with_its_sources():
    """What a switch may change is data, with each class's source (blueprint 3.5): a product
    that declares a family switchable on a platform with no class is refused."""
    assert CONTRACT.families, "contract/families.json holds no family"
    kinds = set(CONTRACT.switch_classes)
    assert kinds >= {"live", "next-open", "never"}
    for family in CONTRACT.families:
        assert family["axes"], f"{family['id']}: no axis may change it"
        assert family["switch"], f"{family['id']}: no platform"
        for platform, spec in family["switch"].items():
            for surface in ("native", "owner-drawn"):
                assert spec[surface] in kinds, f"{family['id']} on {platform}: {surface} is {spec[surface]!r}"
            unknown = [source for source in spec["sources"] if source not in REGISTER]
            assert spec["sources"] and not unknown, (
                f"{family['id']} on {platform}: sources {unknown or spec['sources']} are not rows of "
                f"sources/register.json")


def test_the_precedence_is_written_once_and_in_order():
    """Blueprint 3.5: the contrast override (only where the product opts in), the stored
    choice, follow, the product's default, then Oxygen's own; overlays apply last."""
    order = [rule["id"] for rule in CONTRACT.signals["precedence"]]
    assert order == ["contrast-override", "stored-choice", "follow", "product-default", "oxygen-default"]
    override = CONTRACT.signals["precedence"][0]
    assert override["only_when"] == {"contrast": "platform"}, "the override applies only to a product that opts in"
    default = CONTRACT.signals["precedence"][-1]["value"]
    assert (ROOT / "systems" / default["system"] / "system.json").is_file(), default
    assert default["theme"] == "follow" and default["palette"] is None
    assert [overlay["id"] for overlay in CONTRACT.signals["overlays"]] == ["reduced-motion"]


@pytest.mark.parametrize("name", ["roles.json", "families.json", "names.json", "signals.json"])
def test_every_contract_file_says_what_it_is(name):
    data = json.loads(repo.read_text(ROOT / "contract" / name))
    assert data.get("$comment"), f"contract/{name} has no $comment saying what it holds"
