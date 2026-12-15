"""The standard-library validator for the subset of JSON Schema draft-07 Oxygen writes in.

Oxygen's guards and, from pull request 4, every product's bootstrap validate with it, so a
product needs no package installed (blueprint 5.3). Its answers are held equal to
jsonschema's on every case here and on every governed file: locally when jsonschema is
installed, and always in CI, where its absence is a failure rather than a skip.
"""
from __future__ import annotations

import json
import os
import pathlib

import pytest

from oxygen import jsonsubset, repo

CASES = sorted((pathlib.Path(__file__).parent / "fixtures" / "schema-cases").glob("*.json"))
FLOOR_CASES = 6


def load(path: pathlib.Path):
    return json.loads(path.read_text(encoding="utf-8"))


def test_the_cases_are_there():
    assert len(CASES) >= FLOOR_CASES, (
        f"found {len(CASES)} files in tests/fixtures/schema-cases/; the tests below are "
        f"parametrised over them")


@pytest.mark.parametrize("case", CASES, ids=lambda path: path.stem)
def test_every_valid_instance_passes(case):
    data = load(case)
    assert data["valid"], f"{case.name} has no valid instance"
    for instance in data["valid"]:
        assert jsonsubset.validate(instance, data["schema"]) == [], (case.name, instance)


@pytest.mark.parametrize("case", CASES, ids=lambda path: path.stem)
def test_every_invalid_instance_fails(case):
    data = load(case)
    assert data["invalid"], f"{case.name} has no invalid instance"
    for item in data["invalid"]:
        errors = jsonsubset.validate(item["instance"], data["schema"])
        assert errors, f"{case.name}: accepted an instance that breaks {item['because']!r}"


@pytest.mark.parametrize("case", CASES, ids=lambda path: path.stem)
def test_every_case_schema_stays_inside_the_subset(case):
    assert jsonsubset.check_schema(load(case)["schema"]) == []


@pytest.mark.parametrize("schema,keyword", [
    ({"type": "object", "dependencies": {"a": ["b"]}}, "dependencies"),
    ({"type": "string", "format": "date"}, "format"),
    ({"if": {"type": "string"}, "then": {"minLength": 1}}, "if"),
    ({"type": "array", "items": [{"type": "string"}]}, "items"),
    ({"properties": {"a": {"type": "string", "contentMediaType": "x"}}}, "contentMediaType"),
    ({"$ref": "https://example.com/other.json"}, "$ref"),
    ({"$ref": "#/definitions/a", "type": "string", "definitions": {"a": {}}}, "siblings"),
    ({"anyOf": []}, "anyOf"),
])
def test_a_keyword_the_validator_does_not_implement_is_refused(schema, keyword):
    """A keyword the validator skipped would pass every instance in silence."""
    errors = jsonsubset.check_schema(schema)
    assert errors and any(keyword in error for error in errors), errors


def _jsonschema():
    try:
        import jsonschema
    except ImportError:
        if os.environ.get("CI"):
            pytest.fail("jsonschema is not installed in CI; the agreement check must run there")
        pytest.skip("jsonschema is not installed here; CI runs this check")
    return jsonschema


def _agrees(jsonschema, instance, schema) -> tuple[bool, bool]:
    theirs = not list(jsonschema.Draft7Validator(schema).iter_errors(instance))
    ours = not jsonsubset.validate(instance, schema)
    return ours, theirs


@pytest.mark.parametrize("case", CASES, ids=lambda path: path.stem)
def test_both_validators_agree_on_every_case(case):
    jsonschema = _jsonschema()
    data = load(case)
    jsonschema.Draft7Validator.check_schema(data["schema"])
    for instance in data["valid"] + [item["instance"] for item in data["invalid"]]:
        ours, theirs = _agrees(jsonschema, instance, data["schema"])
        assert ours == theirs, f"{case.name}: ours says {ours}, jsonschema says {theirs} for {instance!r}"


def test_both_validators_agree_on_every_governed_file():
    jsonschema = _jsonschema()
    root = repo.ROOT
    seen = 0
    for path in repo.tracked_files(root):
        for rule in repo.schema_index(root):
            if path.endswith(".json") and repo.path_matches(path, rule["pattern"]):
                schema = json.loads(repo.read_text(root / "schemas" / "oxygen" / rule["schema"]))
                jsonschema.Draft7Validator.check_schema(schema)
                ours, theirs = _agrees(jsonschema, json.loads(repo.read_text(root / path)), schema)
                assert ours == theirs, f"{path}: ours says {ours}, jsonschema says {theirs}"
                seen += 1
    assert seen >= 16, f"compared {seen} governed files; expected more"
