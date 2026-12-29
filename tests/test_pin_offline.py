"""`check --offline`, run as a process in a product: the bootstrap a product carries, with no
network and no credential, exits zero on a product as `sync` writes it and non-zero on each of
step 6's offline failure inputs (blueprint 5.3, 5.6, 8.3 step 6; oxygen#61).

It never imports `tools/oxygen/pin.py`: it loads `dist/tools/oxygen_pin.py`, the file a product
gets, only to write the headers a product's files carry. `OXYGEN_PIN_PYTHON` names the
interpreter that runs the bootstrap, so CI can drive it on Python 3.12 while the suite runs on 3.14.
"""
from __future__ import annotations

import importlib.util
import json
import os
import pathlib
import subprocess
import sys

import pytest

from oxygen import build, repo

pytestmark = pytest.mark.process

PYTHON = os.environ.get("OXYGEN_PIN_PYTHON") or sys.executable
DIST_PIN = repo.ROOT / "dist" / "tools" / "oxygen_pin.py"
FIRST_RELEASE = repo.ROOT / "tests" / "fixtures" / "declarations" / "valid" / "01-the-first-release.json"
BOOTSTRAP = "tools/oxygen/oxygen_pin.py"
TAG = "v0.1.0"
COMMIT = "0123456789abcdef0123456789abcdef01234567"
TOKENS = "src/DesignSystem/Generated/OxygenTokens.g.cs"
WINFORMS = "src/DesignSystem/Generated/OxygenTokens.WinForms.g.cs"
NOTICE = "src/DesignSystem/Generated/supabase-NOTICE.txt"


def _bootstrap():
    """The bootstrap, loaded as a module from dist/, as `tests/test_pin.py` loads it. No bytecode
    is written: a __pycache__ under dist/ is a file the build does not write."""
    spec = importlib.util.spec_from_file_location("oxygen_pin_under_test", DIST_PIN)
    module = importlib.util.module_from_spec(spec)
    before, sys.dont_write_bytecode = sys.dont_write_bytecode, True
    try:
        spec.loader.exec_module(module)
    finally:
        sys.dont_write_bytecode = before
    return module


@pytest.fixture(scope="module")
def dist():
    return build.outputs(repo.ROOT)


@pytest.fixture
def product(tmp_path, dist):
    """A product as `sync` will write it, at the first release's declaration."""
    pin = _bootstrap()
    declaration = json.loads(FIRST_RELEASE.read_text(encoding="utf-8"))["declaration"]
    assert declaration["oxygen"] == {"tag": TAG, "commit": COMMIT}
    _write(tmp_path / "oxygen.json", json.dumps(declaration, indent=2) + "\n")
    notice = dist["notices/supabase-NOTICE.txt"]
    for output in declaration["outputs"]:
        source, text = output["from"], dist[output["from"]]
        if not source.startswith("notices/"):
            suffix = pathlib.PurePosixPath(source).suffix
            header = build.text_header(suffix)
            assert text.startswith(header), source
            body = text[len(header):]
            notices = {"supabase": notice} if source.startswith("csharp/") else {}
            text = pin.render_header(suffix, BOOTSTRAP, TAG, COMMIT, source, body, notices) + body
        _write(tmp_path / output["to"], text)
    return tmp_path


def _write(path, text, newline="\n"):
    path.parent.mkdir(parents=True, exist_ok=True)
    with open(path, "w", encoding="utf-8", newline=newline) as stream:
        stream.write(text)


def _declare(product, change):
    """Rewrite the product's oxygen.json after `change` edits its parsed declaration."""
    path = product / "oxygen.json"
    declaration = json.loads(path.read_text(encoding="utf-8"))
    change(declaration)
    _write(path, json.dumps(declaration, indent=2) + "\n")


def _without(source):
    def change(declaration):
        declaration["outputs"] = [output for output in declaration["outputs"] if output["from"] != source]
    return change


def run(product, *args: str) -> subprocess.CompletedProcess:
    return subprocess.run([PYTHON, "-I", BOOTSTRAP, *args], cwd=product, capture_output=True, text=True,
                          encoding="utf-8")


def _refused(result, expected):
    assert result.returncode == 1, result.stdout + result.stderr
    assert expected in result.stderr, result.stderr
    assert "Traceback" not in result.stderr, result.stderr


def test_a_correct_product_passes(product):
    result = run(product, "check", "--offline")
    assert result.returncode == 0, result.stdout + result.stderr
    assert result.stdout == f"check: 4 outputs match {TAG} at {COMMIT[:12]}\n"


def test_a_correct_product_checked_out_with_crlf_passes(product):
    for path in [product / "oxygen.json", product / TOKENS, product / WINFORMS, product / NOTICE,
                 product / BOOTSTRAP]:
        text = path.read_bytes().decode("utf-8")
        assert "\r" not in text
        _write(path, text, newline="\r\n")
        assert b"\r\n" in path.read_bytes()
    result = run(product, "check", "--offline")
    assert result.returncode == 0, result.stdout + result.stderr


def test_an_edited_body_with_its_old_hash_fails(product):
    path = product / TOKENS
    text = path.read_text(encoding="utf-8")
    at = text.index(build.BODY_MARKER) + len(build.BODY_MARKER) + 10
    _write(path, text[:at] + ("x" if text[at] != "x" else "y") + text[at + 1:])
    _refused(run(product, "check", "--offline"),
             f"check: {TOKENS}: its body does not hash to its header; it was edited by hand")


def test_a_header_naming_another_pin_fails(product):
    _declare(product, lambda declaration: declaration["oxygen"].update(
        commit="89abcdef0123456789abcdef0123456789abcdef"))
    _refused(run(product, "check", "--offline"),
             "its header names v0.1.0 at 0123456789ab, but the declaration pins v0.1.0 at 89abcdef0123")


def test_a_short_sha_fails(product):
    _declare(product, lambda declaration: declaration["oxygen"].update(commit="0123456"))
    result = run(product, "check", "--offline")
    _refused(result, "check: oxygen.json: ")
    assert "0123456" in result.stderr, result.stderr


def test_an_impossible_switch_class_fails(product):
    _declare(product, lambda declaration: declaration.update(switchable=["color", "type-family"]))
    _refused(run(product, "check", "--offline"),
             "check: oxygen.json: switchable family type-family is not in the contract")


def test_a_bom_fails(product):
    path = product / WINFORMS
    path.write_bytes(b"\xef\xbb\xbf" + path.read_bytes())
    _refused(run(product, "check", "--offline"),
             "starts with a byte order mark (U+FEFF); a BOM is a hand edit")


def test_an_edited_notice_fails(product):
    path = product / NOTICE
    _write(path, path.read_text(encoding="utf-8") + "Edited.\n")
    _refused(run(product, "check", "--offline"), "the supabase NOTICE does not hash to its header")


def test_a_missing_output_fails(product):
    (product / NOTICE).unlink()
    _refused(run(product, "check", "--offline"), f"check: {NOTICE}: is missing; run {BOOTSTRAP} sync")


def test_values_without_their_notice_fail(product):
    _declare(product, _without("notices/supabase-NOTICE.txt"))
    _refused(run(product, "check", "--offline"),
             "check: oxygen.json: outputs carries C# values without notices/supabase-NOTICE.txt; "
             "the NOTICE travels with the values it covers")


def test_a_declaration_without_the_bootstrap_fails(product):
    _declare(product, _without("tools/oxygen_pin.py"))
    _refused(run(product, "check", "--offline"),
             "check: oxygen.json: outputs does not carry tools/oxygen_pin.py; every product carries the bootstrap")


def test_a_declaration_without_the_bootstrap_reports_only_that(product):
    _declare(product, _without("tools/oxygen_pin.py"))
    _declare(product, _without("notices/supabase-NOTICE.txt"))
    result = run(product, "check", "--offline")
    assert result.returncode == 1, result.stdout + result.stderr
    assert result.stderr == ("check: oxygen.json: outputs does not carry tools/oxygen_pin.py; "
                             "every product carries the bootstrap\n")


def test_the_bootstrap_edited_by_hand_fails(product):
    path = product / BOOTSTRAP
    _write(path, path.read_text(encoding="utf-8") + "# edited\n")
    _refused(run(product, "check", "--offline"),
             f"check: {BOOTSTRAP}: its body does not hash to its header; it was edited by hand")


def test_problems_come_in_the_declaration_s_order(product):
    (product / TOKENS).unlink()
    (product / NOTICE).unlink()
    result = run(product, "check", "--offline")
    assert result.returncode == 1, result.stdout + result.stderr
    assert result.stderr == (f"check: {TOKENS}: is missing; run {BOOTSTRAP} sync\n"
                             f"check: {NOTICE}: is missing; run {BOOTSTRAP} sync\n")


@pytest.mark.parametrize("source", ["packs/supabase.light.tokens.json", "registry", "web/x.ts"])
def test_an_output_oxygen_writes_no_header_for_fails(product, source):
    _declare(product, lambda declaration: declaration["outputs"].append({"from": source, "to": "extra"}))
    _refused(run(product, "check", "--offline"),
             f"check: oxygen.json: outputs carries {source}, a file Oxygen writes no header for")


def test_an_output_that_is_a_folder_fails(product):
    def change(declaration):
        for output in declaration["outputs"]:
            if output["from"] == "notices/supabase-NOTICE.txt":
                output["to"] = "src"
    _declare(product, change)
    assert (product / "src").is_dir()
    _refused(run(product, "check", "--offline"), f"check: src: is not a file; run {BOOTSTRAP} sync")


def test_a_notice_that_is_not_utf8_is_left_out_and_the_headers_report_it(product):
    (product / NOTICE).write_bytes(b"\xff\xfe not UTF-8\n")
    result = run(product, "check", "--offline")
    assert result.returncode == 1, result.stdout + result.stderr
    assert result.stderr == (f"check: {TOKENS}: its header is not the one sync writes\n"
                             f"check: {WINFORMS}: its header is not the one sync writes\n")


def test_a_product_without_csharp_needs_no_notice(product):
    _declare(product, _without("csharp/OxygenTokens.g.cs"))
    _declare(product, _without("csharp/OxygenTokens.WinForms.g.cs"))
    _declare(product, _without("notices/supabase-NOTICE.txt"))
    result = run(product, "check", "--offline")
    assert result.returncode == 0, result.stdout + result.stderr
    assert result.stdout == f"check: 1 outputs match {TAG} at {COMMIT[:12]}\n"


def test_outputs_are_found_beside_the_declaration_not_the_working_folder(product):
    elsewhere = product / "elsewhere"
    elsewhere.mkdir()
    result = subprocess.run([PYTHON, "-I", str(product / BOOTSTRAP), "--declaration", str(product / "oxygen.json"),
                             "check", "--offline"], cwd=elsewhere, capture_output=True, text=True, encoding="utf-8")
    assert result.returncode == 0, result.stdout + result.stderr
    assert result.stdout == f"check: 4 outputs match {TAG} at {COMMIT[:12]}\n"


def test_a_declaration_that_is_not_json_fails(product):
    _write(product / "oxygen.json", "{")
    _refused(run(product, "check", "--offline"), "check: oxygen.json: cannot be read: ")


def test_a_non_ascii_path_is_printed_intact(product):
    """The streams are reconfigured to UTF-8: without it, a Windows console's code page mangles
    or cannot print the path. It bites on Windows only; elsewhere the streams are UTF-8 already."""
    _refused(run(product, "--declaration", "oxygen-\u00e9.json", "check", "--offline"),
             "check: oxygen-\u00e9.json: cannot be read: ")


def test_a_declaration_that_cannot_be_read_fails(product):
    _refused(run(product, "--declaration", "nowhere.json", "check", "--offline"),
             "check: nowhere.json: cannot be read: ")


def test_check_without_a_mode_is_a_usage_error(product):
    result = run(product, "check")
    assert result.returncode == 2, result.stdout + result.stderr


# A web file (oxygen#134). CSS has no line comment, so each line of its header has an end too.

BUTTON = "web/controls/button.css"
SHEET = "src/Page/button.css"
SHEET_BODY = ".button { color: var(--color-foreground); }\n"


@pytest.fixture
def web_product(product):
    _declare(product, lambda declaration: declaration["outputs"].append({"from": BUTTON, "to": SHEET}))
    header = _bootstrap().render_header(".css", BOOTSTRAP, TAG, COMMIT, BUTTON, SHEET_BODY, {})
    _write(product / SHEET, header + SHEET_BODY)
    return product


def test_a_correct_style_sheet_passes(web_product):
    result = run(web_product, "check", "--offline")
    assert result.returncode == 0, result.stdout + result.stderr
    assert result.stdout == f"check: 5 outputs match {TAG} at {COMMIT[:12]}\n"


def test_a_correct_style_sheet_checked_out_with_crlf_passes(web_product):
    _write(web_product / SHEET, (web_product / SHEET).read_bytes().decode("utf-8"), newline="\r\n")
    assert b"\r\n" in (web_product / SHEET).read_bytes()
    result = run(web_product, "check", "--offline")
    assert result.returncode == 0, result.stdout + result.stderr


@pytest.mark.parametrize("old, new, said", [
    (SHEET_BODY, SHEET_BODY + "/* edited */\n", "its body does not hash to its header; it was edited by hand"),
    ("---- body ---- */", "---- body ----", f"has no Oxygen header; run {BOOTSTRAP} sync"),
    (build.digest(SHEET_BODY) + " */", build.digest(SHEET_BODY), "its header is not the one sync writes"),
    (f"output {BUTTON}", "output web/controls/input.css",
     f"its header names output web/controls/input.css, not {BUTTON}"),
    (f"commit {COMMIT}", "commit 89abcdef0123456789abcdef0123456789abcdef",
     f"its header names {TAG} at 89abcdef0123, but the declaration pins {TAG} at {COMMIT[:12]}"),
], ids=["body", "marker-line-end", "hash-line-end", "output", "pin"])
def test_a_style_sheet_that_sync_did_not_write_fails(web_product, old, new, said):
    text = (web_product / SHEET).read_bytes().decode("utf-8")
    assert text.count(old) == 1
    _write(web_product / SHEET, text.replace(old, new))
    result = run(web_product, "check", "--offline")
    assert result.returncode == 1, result.stdout + result.stderr
    assert result.stderr == f"check: {SHEET}: {said}\n"


@pytest.mark.parametrize("suffix, marker", [(".css", "/* ---- body ---- */"), (".js", "// ---- body ----")])
def test_a_web_file_is_checked_to_its_last_line_end(suffix, marker):
    """An empty body is the marker line and nothing after it, and a script's body is checked too."""
    pin, output = _bootstrap(), "web/controls/button" + suffix

    def problems(text):
        return pin.file_problems("button", text.encode("utf-8"), suffix, BOOTSTRAP, TAG, COMMIT, output, {})

    empty = pin.render_header(suffix, BOOTSTRAP, TAG, COMMIT, output, "", {})
    assert empty.endswith(marker + "\n")
    assert problems(empty) == []
    assert problems(empty[:-1]) == ["button: its header is not the one sync writes"]
    assert problems(empty + "\n") == ["button: its body does not hash to its header; it was edited by hand"]
