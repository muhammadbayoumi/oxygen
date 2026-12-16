"""`dist/tools/oxygen_pin.py`, the bootstrap every product carries: standard library only, with the
declaration schema, the switch classes and the validator embedded by the build, each from its one
writer (blueprint 4.4, 5.3; 3.7's guard "the bootstrap's declaration check agrees with the
schema"; oxygen#59). Every test loads the file a product gets, not its source.
"""
from __future__ import annotations

import ast
import importlib.util
import json
import sys

import pytest

from oxygen import build, contract, declaration, jsonsubset, pin, repo, scratch

ROOT = repo.ROOT
DIST_PIN = repo.ROOT / "dist" / "tools" / "oxygen_pin.py"
SCHEMA = ROOT / "schemas" / "oxygen" / "declaration.schema.json"
FIXTURES = ROOT / "tests" / "fixtures" / "declarations"
VALID = sorted((FIXTURES / "valid").glob("*.json"))
INVALID = sorted((FIXTURES / "invalid").glob("*.json"))
CONTRACT = contract.load(ROOT)
REGISTRY = build.registry(build.compose(ROOT))


def _bootstrap():
    """The bootstrap, loaded as a module from dist/, as a product loads it. No bytecode is written:
    a __pycache__ under dist/ is a file the build does not write."""
    spec = importlib.util.spec_from_file_location("oxygen_pin_under_test", DIST_PIN)
    module = importlib.util.module_from_spec(spec)
    before, sys.dont_write_bytecode = sys.dont_write_bytecode, True
    try:
        spec.loader.exec_module(module)
    finally:
        sys.dont_write_bytecode = before
    return module


def _declaration(path) -> dict:
    return json.loads(path.read_text(encoding="utf-8"))["declaration"]


def test_the_bootstrap_imports_only_the_standard_library():
    tree = ast.parse(repo.read_text(DIST_PIN))
    modules = []
    for node in ast.walk(tree):
        if isinstance(node, ast.Import):
            modules += [alias.name for alias in node.names]
        elif isinstance(node, ast.ImportFrom):
            modules.append(node.module or "")
    assert len(modules) >= 2, modules
    for module in modules:
        first = module.split(".", 1)[0]
        assert first == "__future__" or first in sys.stdlib_module_names, f"the bootstrap imports {module}"


def test_the_bootstrap_parses_as_python_3_12():
    ast.parse(repo.read_text(DIST_PIN), feature_version=(3, 12))


def test_the_bootstrap_embeds_the_schema_and_the_switch_classes():
    assert _bootstrap().RULES == {"declaration_schema": repo.load_json(SCHEMA),
                                  "switch": contract.switch_platforms(contract.load(repo.ROOT))}


def test_the_bootstrap_holds_the_validator_once():
    text = repo.read_text(DIST_PIN)
    validator = repo.read_text(jsonsubset.__file__).replace(build.FUTURE_LINE, "")
    assert text.count(validator) == 1
    assert text.count("def validate(") == 1
    assert "from oxygen" not in text


@pytest.mark.parametrize("path", VALID + INVALID, ids=lambda path: f"{path.parent.name}/{path.stem}")
def test_the_bootstrap_agrees_on_every_fixture(path):
    found = _bootstrap().declaration_problems(_declaration(path))
    assert bool(found) is (path.parent.name == "invalid"), found


def _switchable(decl):
    decl["switchable"] = ["color", "type-family"]


def _platform(decl):
    decl["platform"] = "toaster-os"


@pytest.mark.parametrize("change, expected", [
    (_switchable, ["switchable family type-family is not in the contract"]),
    (_platform, ["platform toaster-os: no family has a switch class there (contract/families.json)",
                 "switchable family color has no switch class on toaster-os"]),
], ids=["switchable", "platform"])
def test_the_bootstrap_refuses_an_impossible_switch_class(change, expected):
    decl = _declaration(FIXTURES / "valid" / "01-the-first-release.json")
    change(decl)
    found = _bootstrap().declaration_problems(decl)
    assert found == expected  # rule 2's messages, word for word
    assert found == pin.switch_problems(decl, contract.switch_platforms(CONTRACT))
    kept = declaration.problems(decl, REGISTRY, CONTRACT)
    for line in found:
        assert line in kept


def test_the_build_refuses_to_embed_a_schema_outside_the_subset(tmp_path):
    copy = scratch.copy_tracked(repo.ROOT, tmp_path / "copy")
    target = copy / "schemas" / "oxygen" / "declaration.schema.json"
    schema = repo.load_json(target)
    schema["properties"]["platform"]["format"] = "uri"
    target.write_text(json.dumps(schema, indent=2) + "\n", encoding="utf-8", newline="\n")
    with pytest.raises(build.BuildError) as refused:
        build.outputs(copy)
    assert str(refused.value).startswith(
        "schemas/oxygen/declaration.schema.json cannot be embedded in the bootstrap: ")


@pytest.mark.parametrize("name, line, message", [
    ("pin.py", build.VALIDATOR_LINE, "tools/oxygen/pin.py must hold the line the validator replaces exactly once"),
    ("pin.py", build.RULES_LINE, "tools/oxygen/pin.py must hold the line the rules replace exactly once"),
    ("jsonsubset.py", build.FUTURE_LINE, "tools/oxygen/jsonsubset.py must hold its __future__ import exactly once"),
], ids=["validator", "rules", "future"])
def test_the_build_refuses_a_source_without_its_marked_lines(tmp_path, name, line, message):
    copy = scratch.copy_tracked(repo.ROOT, tmp_path / "copy")
    target = copy / "tools" / "oxygen" / name
    source = repo.read_text(target)
    assert source.count(line) == 1
    target.write_text(source.replace(line, ""), encoding="utf-8", newline="\n")
    with pytest.raises(build.BuildError) as refused:
        build.outputs(copy)
    assert str(refused.value) == message
