"""`emit.outputs`: exactly what one product's declaration asks for, holding only the looks it
offers, and a refusal for a declaration that fails its schema or promises what Oxygen cannot do
(blueprint 4.4, 5.1 "Available, not offered"; oxygen#58).
"""
from __future__ import annotations

import copy
import json

import pytest

from oxygen import build, emit, repo

ROOT = repo.ROOT
FIXTURES = ROOT / "tests" / "fixtures" / "declarations"
INVALID = sorted((FIXTURES / "invalid").glob("*.json"))
CSHARP = "csharp/OxygenTokens.g.cs"
ADAPTER = "csharp/OxygenTokens.WinForms.g.cs"
NOTICE = "notices/supabase-NOTICE.txt"
PIN = "tools/oxygen_pin.py"


def _base() -> dict:
    declaration = json.loads((FIXTURES / "valid" / "01-the-first-release.json").read_text(encoding="utf-8"))["declaration"]
    declaration["outputs"] = [entry for entry in declaration["outputs"] if entry["from"] != PIN]
    return declaration


BASE = _base()


def _defaults(text: str) -> list[str]:
    return [line for line in text.split("\n") if line.strip().startswith("public const string Default")]


def test_emit_writes_what_the_declaration_lists():
    assert set(emit.outputs(copy.deepcopy(BASE), ROOT)) == {CSHARP, ADAPTER, NOTICE}


def test_emit_writes_only_what_the_declaration_lists():
    declaration = copy.deepcopy(BASE)
    declaration["outputs"] = [entry for entry in declaration["outputs"] if entry["from"] == CSHARP]
    assert set(emit.outputs(declaration, ROOT)) == {CSHARP}


def test_emit_holds_only_the_offered_packs():
    text = emit.outputs(copy.deepcopy(BASE), ROOT)[CSHARP]
    assert '"supabase.dark"' in text and '"supabase.light"' in text
    assert '"clay.dark"' not in text and '"clay.light"' not in text

    declaration = copy.deepcopy(BASE)
    declaration["offers"]["clay"] = {"themes": ["dark"], "palettes": []}
    text = emit.outputs(declaration, ROOT)[CSHARP]
    assert '"clay.dark"' in text
    assert '"clay.light"' not in text


def test_emit_writes_the_declaration_s_default():
    text = emit.outputs(copy.deepcopy(BASE), ROOT)[CSHARP]
    assert 'public const string DefaultSystem = "supabase";' in text
    assert 'public const string DefaultTheme = "follow";' in text
    assert "public const string DefaultPalette = null;" in text


def test_the_adapter_and_the_notice_are_what_build_writes():
    made = emit.outputs(copy.deepcopy(BASE), ROOT)
    written = build.outputs(ROOT)
    assert made[ADAPTER] == written[ADAPTER]
    assert made[NOTICE] == written[NOTICE]


def test_emit_writes_the_bootstrap():
    whole = json.loads((FIXTURES / "valid" / "01-the-first-release.json").read_text(encoding="utf-8"))["declaration"]
    made = emit.outputs(whole, ROOT)
    assert PIN in made
    assert made[PIN] == build.outputs(ROOT)[PIN]


def test_offering_everything_emits_dist_but_the_default():
    declaration = copy.deepcopy(BASE)
    declaration["offers"] = {system: {"themes": ["light", "dark"], "palettes": []} for system in ("supabase", "clay")}
    text = emit.outputs(declaration, ROOT)[CSHARP]
    dist = build.outputs(ROOT)[CSHARP]
    ours, theirs = _defaults(text), _defaults(dist)
    assert len(ours) == len(theirs) == 3
    for line, replacement in zip(ours, theirs):
        text = text.replace(line, replacement)
    assert text == dist


@pytest.mark.parametrize("path", INVALID, ids=lambda path: path.stem)
def test_a_declaration_that_fails_its_schema_is_refused(path):
    case = json.loads(path.read_text(encoding="utf-8"))
    with pytest.raises(emit.EmitError) as refused:
        emit.outputs(case["declaration"], ROOT)
    assert str(refused.value).startswith("the declaration fails its schema: ")


def _switchable(declaration):
    declaration["switchable"] = ["color", "type-family"]


def _platform(declaration):
    declaration["platform"] = "toaster-os"


def _theme(declaration):
    declaration["offers"]["supabase"]["themes"] = ["sepia"]


@pytest.mark.parametrize("change, named", [
    (_switchable, "type-family"),
    (_platform, "toaster-os"),
    (_platform, "switchable family color has no switch class on toaster-os"),
    (_theme, "sepia"),
], ids=["switchable", "platform", "switch-class", "theme"])
def test_a_promise_oxygen_cannot_keep_is_refused(change, named):
    declaration = copy.deepcopy(BASE)
    change(declaration)
    with pytest.raises(emit.EmitError) as refused:
        emit.outputs(declaration, ROOT)
    assert str(refused.value).startswith("the declaration promises what Oxygen cannot do: ")
    assert named in str(refused.value)


@pytest.mark.parametrize("output", [{"from": "csharp/Nothing.g.cs", "to": "x"},
                                    {"from": "notices/clay-NOTICE.txt", "to": "x"}],
                         ids=["unknown", "notice-not-offered"])
def test_an_output_it_cannot_have_is_refused(output):
    declaration = copy.deepcopy(BASE)
    declaration["outputs"].append(output)
    with pytest.raises(emit.EmitError) as refused:
        emit.outputs(declaration, ROOT)
    assert str(refused.value).startswith(
        f"outputs names {output['from']!r}, which is no output this declaration can have")
