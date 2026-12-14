"""A product's declaration (`oxygen.json`, blueprint 5.1), and the checks every product's
bootstrap will run on it with no package installed (5.3).

The schema lives once, in `schemas/oxygen/declaration.schema.json`, inside the subset the
standard-library validator implements. The shared fixtures in `tests/fixtures/declarations/`
hold valid declarations and invalid ones that each break one rule; both validators must give
the same verdict on every one, locally when jsonschema is installed and always in CI.
"""
from __future__ import annotations

import json
import os
import pathlib

import pytest

from oxygen import build, contract, declaration, jsonsubset, repo

ROOT = repo.ROOT
SCHEMA = repo.load_json(ROOT / "schemas" / "oxygen" / "declaration.schema.json")
FIXTURES = pathlib.Path(__file__).resolve().parent / "fixtures" / "declarations"
VALID = sorted((FIXTURES / "valid").glob("*.json"))
INVALID = sorted((FIXTURES / "invalid").glob("*.json"))
FLOOR_VALID = 2
FLOOR_INVALID = 8


def load(path: pathlib.Path):
    return json.loads(path.read_text(encoding="utf-8"))


def test_the_fixtures_are_there():
    assert len(VALID) >= FLOOR_VALID, f"found {len(VALID)} valid declarations"
    assert len(INVALID) >= FLOOR_INVALID, f"found {len(INVALID)} invalid declarations"
    for path in INVALID:
        assert load(path).get("because"), f"{path.name} does not say which rule it breaks"


@pytest.mark.parametrize("path", VALID, ids=lambda path: path.stem)
def test_every_valid_declaration_passes(path):
    errors = jsonsubset.validate(load(path)["declaration"], SCHEMA)
    assert not errors, f"{path.name}: {errors}"


@pytest.mark.parametrize("path", INVALID, ids=lambda path: path.stem)
def test_every_invalid_declaration_fails(path):
    case = load(path)
    assert jsonsubset.validate(case["declaration"], SCHEMA), (
        f"{path.name}: accepted a declaration that breaks {case['because']!r}")


def _jsonschema():
    try:
        import jsonschema
    except ImportError:
        if os.environ.get("CI"):
            pytest.fail("jsonschema is not installed in CI; the agreement check must run there")
        pytest.skip("jsonschema is not installed here; CI runs this check")
    return jsonschema


@pytest.mark.parametrize("path", VALID + INVALID, ids=lambda path: f"{path.parent.name}-{path.stem}")
def test_both_validators_agree_on_every_declaration(path):
    jsonschema = _jsonschema()
    jsonschema.Draft7Validator.check_schema(SCHEMA)
    instance = load(path)["declaration"]
    theirs = not list(jsonschema.Draft7Validator(SCHEMA).iter_errors(instance))
    ours = not jsonsubset.validate(instance, SCHEMA)
    assert ours == theirs, f"{path.name}: ours says {ours}, jsonschema says {theirs}"
    assert ours == (path.parent.name == "valid"), f"{path.name} is in the wrong folder"


CONTRACT = contract.load(ROOT)
REGISTRY = build.registry(build.compose(ROOT))


def test_a_declaration_of_what_oxygen_offers_has_no_problem():
    offered = load(VALID[0])["declaration"]
    assert declaration.problems(offered, REGISTRY, CONTRACT) == []


@pytest.mark.parametrize("change,word", [
    (lambda d: d.update(offers={"nowhere": {"themes": ["light"], "palettes": []}}), "nowhere"),
    (lambda d: d["offers"]["supabase"].update(themes=["sepia"]), "sepia"),
    (lambda d: d["offers"]["supabase"].update(palettes=["sunset"]), "sunset"),
    (lambda d: d.update(default={"system": "supabase", "theme": "sepia", "palette": None}), "default"),
    (lambda d: d.update(switchable=["color", "type-family"]), "type-family"),
    (lambda d: d.update(platform="toaster-os"), "toaster-os"),
])
def test_a_declaration_promising_what_oxygen_cannot_do_is_refused(change, word):
    """An offer of a look Oxygen does not hold, a default it does not offer, or a switch the
    platform cannot make (a family with no switch class there) is refused with its reason."""
    offered = load(VALID[0])["declaration"]
    change(offered)
    found = declaration.problems(offered, REGISTRY, CONTRACT)
    assert found and any(word in problem for problem in found), found
