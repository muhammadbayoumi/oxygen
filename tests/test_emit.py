"""`emit.outputs`: exactly what one product's declaration asks for, holding only the looks it
offers, and a refusal for a declaration that fails its schema or promises what Oxygen cannot do
(blueprint 4.4, 5.1 "Available, not offered"; oxygen#58).
"""
from __future__ import annotations

import copy
import json

import pytest

from oxygen import build, emit, repo, scratch
from test_web import PROBE, write_probe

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
    declaration["offers"] = {system: {"themes": ["light", "dark"], "palettes": []} for system in ("supabase", "clay", "mbi")}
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


# The web files (oxygen#134): offered whatever the platform is, and a script with what it imports.

ONE, TWO = "web/probe/one.js", "web/probe/two.js"


@pytest.fixture(scope="module")
def web_tree(tmp_path_factory):
    tree = scratch.copy_tracked(ROOT, tmp_path_factory.mktemp("web") / "copy")
    write_probe(tree)
    return tree


def _listing(*outputs) -> dict:
    declaration = copy.deepcopy(BASE)
    declaration["outputs"] += [{"from": source, "to": to} for source, to in outputs]
    return declaration


def test_emit_offers_a_web_file_to_a_winforms_product(web_tree):
    declaration = _listing(("web/probe/one.css", "page/one.css"))
    assert declaration["platform"] == "winforms-net48"
    assert emit.outputs(declaration, web_tree)["web/probe/one.css"] == build.outputs(web_tree)["web/probe/one.css"]


def test_an_unknown_web_file_is_refused(web_tree):
    with pytest.raises(emit.EmitError) as refused:
        emit.outputs(_listing(("web/probe/three.css", "page/three.css")), web_tree)
    assert str(refused.value).startswith(
        "outputs names 'web/probe/three.css', which is no output this declaration can have")


@pytest.mark.parametrize("beside", [[], [(TWO, "page/other/two.js")], [(TWO, "page/second.js")], [(TWO, "page/Two.js")],
                                    [(TWO, "page\\two.js")]],
                         ids=["not-listed", "another-folder", "another-name", "another-case", "a-backslash"])
def test_a_script_without_what_it_imports_is_refused(web_tree, beside):
    with pytest.raises(emit.EmitError) as refused:
        emit.outputs(_listing((ONE, "page/one.js"), *beside), web_tree)
    assert str(refused.value) == f"{ONE} imports ./two.js, and outputs does not put {TWO} beside it"


@pytest.mark.parametrize("listed", [[(ONE, "page/one.js"), (TWO, "page/two.js")],
                                    [(TWO, "page/two.js"), (ONE, "page/1.js")],
                                    [(ONE, "./page/one.js"), (TWO, "page/two.js")]],
                         ids=["after", "before", "a-dot"])
def test_a_script_with_what_it_imports_beside_it_is_written(web_tree, listed):
    made = emit.outputs(_listing(*listed), web_tree)
    assert made[ONE].endswith(PROBE[ONE]) and made[TWO].endswith(PROBE[TWO])


# What each pack draws in a way of its own, in one file for all of them (oxygen#139).

LOOKS = "web/looks/button.css"
NOTICES = ("notices/clay-NOTICE.txt", "notices/mbi-NOTICE.txt", NOTICE)


def _looks(*notices) -> dict:
    declaration = _listing((LOOKS, "page/looks.css"), *((notice, notice) for notice in notices))
    declaration["outputs"] = [entry for entry in declaration["outputs"] if entry["from"] in {LOOKS, *notices}]
    return declaration


@pytest.mark.parametrize("missing", NOTICES)
def test_a_look_without_the_notice_of_what_it_holds_is_refused(missing):
    """Offered or not: the file holds what every system gave it, so each one's NOTICE goes with it."""
    declaration = _looks(*(notice for notice in NOTICES if notice != missing))
    with pytest.raises(emit.EmitError) as refused:
        emit.outputs(declaration, ROOT)
    system = missing.removeprefix("notices/").removesuffix("-NOTICE.txt")
    assert str(refused.value) == (f"{LOOKS} holds what {system} gave it, and outputs does not carry {missing}; "
                                  f"the NOTICE travels with the values it covers")


def test_a_look_of_no_named_pack_needs_the_notice_of_the_default_system(web_tree):
    probe = "web/looks/probe.css"
    write_probe(web_tree, {probe: ":root { --button-corner: 8px; }\n"})
    with pytest.raises(emit.EmitError) as refused:
        emit.outputs(_listing((probe, "page/probe.css")), web_tree)
    assert str(refused.value) == (f"{probe} holds what clay gave it, and outputs does not carry {NOTICES[0]}; "
                                  f"the NOTICE travels with the values it covers")


def test_a_look_with_every_notice_is_written_to_a_product_that_offers_one_system():
    declaration = _looks(*NOTICES)
    assert list(declaration["offers"]) == ["supabase"]
    written = build.outputs(ROOT)
    assert emit.outputs(declaration, ROOT) == {source: written[source] for source in (LOOKS, *NOTICES)}
