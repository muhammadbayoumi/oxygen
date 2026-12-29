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
                                  "switch": contract.switch_platforms(contract.load(repo.ROOT)),
                                  "comment": build.COMMENT, "comment_end": build.COMMENT_END, "licence_line": build.LICENCE_LINE,
                                  "body_marker": build.BODY_MARKER}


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


# The header of a generated file in a product, and its one-file check (oxygen#60, blueprint 5.2).

TAG = "v0.1.0"
SHA = "0123456789abcdef0123456789abcdef01234567"
OTHER = "89abcdef0123456789abcdef0123456789abcdef"
BOOTSTRAP = "tools/oxygen/oxygen_pin.py"
OUTPUT = "csharp/OxygenTokens.g.cs"
WRITTEN = build.outputs(repo.ROOT)
assert WRITTEN[OUTPUT].startswith(build.text_header(".cs"))
BODY = WRITTEN[OUTPUT][len(build.text_header(".cs")):]
NOTICES = {"supabase": WRITTEN["notices/supabase-NOTICE.txt"]}
WEB_BODY = ".probe { color: var(--color-foreground); }\n"
PIN = _bootstrap()
GOOD = (PIN.render_header(".cs", BOOTSTRAP, TAG, SHA, OUTPUT, BODY, NOTICES) + BODY).encode("utf-8")


def check(data, **changes):
    arguments = {"suffix": ".cs", "bootstrap": BOOTSTRAP, "tag": TAG, "commit": SHA, "output": OUTPUT,
                 "notices": NOTICES}
    arguments.update(changes)
    return PIN.file_problems("x.g.cs", data, **arguments)


def test_the_header_is_five_exact_lines():
    assert PIN.render_header(".cs", BOOTSTRAP, TAG, SHA, OUTPUT, BODY, NOTICES).split("\n")[:-1] == [
        "// GENERATED by Oxygen. Do not edit: run tools/oxygen/oxygen_pin.py sync.",
        "// " + build.LICENCE_LINE,
        "// oxygen: v0.1.0 " + chr(0xB7) + " commit " + SHA + " " + chr(0xB7) + " output csharp/OxygenTokens.g.cs",
        "// body-sha256: " + build.digest(BODY) + "   supabase-notice-sha256: " + build.digest(NOTICES["supabase"]),
        "// " + build.BODY_MARKER,
    ]


def test_a_py_header_uses_the_hash_sign_and_carries_no_notice():
    lines = PIN.render_header(".py", BOOTSTRAP, TAG, SHA, "tools/x.py", BODY, {}).split("\n")[:-1]
    assert len(lines) == 5
    assert all(line.startswith("# ") for line in lines), lines
    assert lines[3] == "# body-sha256: " + build.digest(BODY)


@pytest.mark.parametrize("suffix, start, end", [(".css", "/* ", " */"), (".js", "// ", "")])
def test_a_web_file_s_header_is_five_exact_lines(suffix, start, end):
    output = "web/controls/button" + suffix
    dot = " " + chr(0xB7) + " "
    assert PIN.render_header(suffix, BOOTSTRAP, TAG, SHA, output, WEB_BODY, {}).split("\n") == [
        start + "GENERATED by Oxygen. Do not edit: run tools/oxygen/oxygen_pin.py sync." + end,
        start + "Covered by the licence of the repository that holds it" + end,
        start + "oxygen: v0.1.0" + dot + "commit " + SHA + dot + "output " + output + end,
        start + "body-sha256: " + build.digest(WEB_BODY) + end,
        start + "---- body ----" + end,
        ""]


def test_two_notices_are_written_in_system_order():
    line = PIN.render_header(".cs", BOOTSTRAP, TAG, SHA, OUTPUT, BODY, {"supabase": "b", "clay": "a"}).split("\n")[3]
    assert line == ("// body-sha256: " + build.digest(BODY) + "   clay-notice-sha256: " + build.digest("a")
                    + "   supabase-notice-sha256: " + build.digest("b"))


def test_the_rules_carry_the_comment_the_licence_and_the_marker():
    assert PIN.RULES["comment"] == build.COMMENT
    assert PIN.RULES["comment_end"] == build.COMMENT_END
    assert PIN.RULES["licence_line"] == build.LICENCE_LINE
    assert PIN.RULES["body_marker"] == build.BODY_MARKER


def test_normalise_and_digest_agree_with_oxygen_s():
    for data in (b"a\r\nb\n", b"a\rb", b""):
        assert PIN.normalise(data) == repo.normalise(data)
    for text in ("a\nb", ""):
        assert PIN.digest(text) == build.digest(text)


def test_a_correct_file_has_no_problem():
    assert check(GOOD) == []


def test_a_correct_file_checked_out_with_crlf_has_no_problem():
    assert check(GOOD.replace(b"\n", b"\r\n")) == []


def test_a_bom_is_a_hand_edit():
    assert check(b"\xef\xbb\xbf" + GOOD) == [
        "x.g.cs: starts with a byte order mark (U+FEFF); a BOM is a hand edit"]


def test_a_bom_is_found_before_the_utf8_check():
    assert check(b"\xef\xbb\xbf\xff") == [
        "x.g.cs: starts with a byte order mark (U+FEFF); a BOM is a hand edit"]


def test_a_file_that_is_not_utf8_is_refused():
    found = check(b"\xff\xfe")
    assert len(found) == 1 and "is not UTF-8 text" in found[0], found


def test_a_file_without_a_header_is_refused():
    assert check(BODY.encode("utf-8")) == ["x.g.cs: has no Oxygen header; run tools/oxygen/oxygen_pin.py sync"]


def test_an_edited_body_with_its_old_hash_is_refused():
    text = GOOD.decode("utf-8")
    at = text.index(build.BODY_MARKER) + len(build.BODY_MARKER) + 10
    edited = text[:at] + ("A" if text[at] != "A" else "B") + text[at + 1:]
    assert check(edited.encode("utf-8")) == [
        "x.g.cs: its body does not hash to its header; it was edited by hand"]


@pytest.mark.parametrize("changes", [{"commit": OTHER}, {"tag": "v0.1.1"}], ids=["commit", "tag"])
def test_a_header_naming_another_pin_is_refused(changes):
    tag, commit = changes.get("tag", TAG), changes.get("commit", SHA)
    assert check(GOOD, **changes) == [
        f"x.g.cs: its header names v0.1.0 at 0123456789ab, but the declaration pins {tag} at {commit[:12]}"]


def test_a_header_naming_another_output_is_refused():
    found = check(GOOD, output="csharp/OxygenTokens.WinForms.g.cs")
    assert found == ["x.g.cs: its header names output csharp/OxygenTokens.g.cs, "
                     "not csharp/OxygenTokens.WinForms.g.cs"], found


def test_a_notice_changed_under_its_values_is_refused():
    assert check(GOOD, notices={"supabase": NOTICES["supabase"] + "x"}) == [
        "x.g.cs: the supabase NOTICE does not hash to its header"]
    assert check(GOOD, notices={**NOTICES, "clay": "a"}) == ["x.g.cs: the clay NOTICE does not hash to its header"]


def test_rules_5_5_to_5_8_all_report_in_order():
    text = GOOD.decode("utf-8")
    at = text.index(build.BODY_MARKER) + len(build.BODY_MARKER) + 10
    edited = text[:at] + ("A" if text[at] != "A" else "B") + text[at + 1:]
    notices = {"supabase": NOTICES["supabase"] + "x", "clay": "a"}  # not in system order on purpose
    assert check(edited.encode("utf-8"), commit=OTHER, output="csharp/OxygenTokens.WinForms.g.cs",
                 notices=notices) == [
        f"x.g.cs: its header names v0.1.0 at 0123456789ab, but the declaration pins v0.1.0 at {OTHER[:12]}",
        "x.g.cs: its header names output csharp/OxygenTokens.g.cs, not csharp/OxygenTokens.WinForms.g.cs",
        "x.g.cs: its body does not hash to its header; it was edited by hand",
        "x.g.cs: the clay NOTICE does not hash to its header",
        "x.g.cs: the supabase NOTICE does not hash to its header",
    ]


def test_a_line_4_whose_first_field_does_not_parse_is_a_body_edit():
    lines = GOOD.decode("utf-8").split("\n")
    lines[3] = lines[3].replace("body-sha256: ", "body-sha512: ", 1)
    assert check("\n".join(lines).encode("utf-8")) == [
        "x.g.cs: its body does not hash to its header; it was edited by hand"]


def _first_line(lines):
    lines[0] = lines[0].replace("Do not edit", "Edit freely")


def _no_licence(lines):
    del lines[1]


def _bar(lines):
    lines[2] = lines[2].replace(chr(0xB7), "|")


def _licence_changed(lines):
    lines[1] = "// Covered by another licence"


def _notice_not_offered(lines):
    lines[3] += "   clay-notice-sha256: " + build.digest("a")


def _no_line_4(lines):
    del lines[3]


@pytest.mark.parametrize("change", [_first_line, _no_licence, _bar, _licence_changed, _notice_not_offered, _no_line_4],
                         ids=["first-line", "no-licence", "bar", "licence-changed", "notice-not-offered", "no-line-4"])
def test_a_changed_header_line_is_refused(change):
    lines = GOOD.decode("utf-8").split("\n")
    change(lines)
    assert check("\n".join(lines).encode("utf-8")) == ["x.g.cs: its header is not the one sync writes"]
