"""Every command a workflow runs, run as a process: it exits non-zero on its failure input.

"A script a workflow runs gets a test that runs it as a process and sees it exit non-zero"
(ScrapeX@5922369cacedb284941f0eb829022a13d07cc334:CLAUDE.md:104). A command that prints an
error and exits 0 turns a red check green.
"""
from __future__ import annotations

import json
import subprocess
import sys

import break_guards
import pytest

from conftest import entry
from oxygen import emit, repo, scratch

pytestmark = pytest.mark.process

ROOT = repo.ROOT
CLI = str(ROOT / "tools" / "oxygen.py")
BREAK_GUARDS = str(ROOT / "tools" / "break_guards.py")


def run(*args: str, cwd=ROOT) -> subprocess.CompletedProcess:
    return subprocess.run([sys.executable, "-I", *args], cwd=cwd, capture_output=True,
                          text=True, encoding="utf-8")


def test_check_passes_on_a_clean_copy_and_fails_on_a_broken_one(tmp_path):
    clean = scratch.copy_tracked(ROOT, tmp_path / "clean")
    ok = run("tools/oxygen.py", "check", "--quick", cwd=clean)
    assert ok.returncode == 0, ok.stdout + ok.stderr

    broken = scratch.copy_tracked(ROOT, tmp_path / "broken")
    readme = broken / "README.md"
    readme.write_bytes(b"\xef\xbb\xbf" + readme.read_bytes())
    scratch.stage(broken)
    bad = run("tools/oxygen.py", "check", "--quick", cwd=broken)
    assert bad.returncode != 0, bad.stdout + bad.stderr


def test_release_dry_run_says_nothing_to_tag_at_0_0_0(history):
    history.commit("skeleton", {"ledger/version.json": {"version": "0.0.0"},
                                "ledger/entries/skeleton.json": entry("minor", "0.0.0", "Skeleton")})
    result = run(CLI, "--root", str(history.path), "release", "--dry-run")
    assert result.returncode == 0, result.stdout + result.stderr
    assert "nothing to tag" in result.stdout


def test_release_dry_run_exits_non_zero_on_an_entry_without_its_bump(history):
    history.commit("release", {"ledger/version.json": {"version": "0.1.0"},
                               "ledger/entries/packs.json": entry("minor", "0.1.0", "Packs", to="0.1.0")})
    history.tag("v0.1.0")
    history.commit("late", {"ledger/entries/late.json": entry("patch", "0.1.0", "Late")})
    result = run(CLI, "--root", str(history.path), "release", "--dry-run")
    assert result.returncode != 0, result.stdout + result.stderr
    assert "late" in result.stdout + result.stderr


def test_release_writes_its_plan_for_the_workflow(history, tmp_path):
    history.commit("release", {"ledger/version.json": {"version": "0.1.0"},
                               "ledger/entries/packs.json": entry("minor", "0.1.0", "Packs", to="0.1.0")})
    output, notes = tmp_path / "github_output", tmp_path / "notes.md"
    result = run(CLI, "--root", str(history.path), "release", "--dry-run",
                 "--github-output", str(output), "--notes", str(notes))
    assert result.returncode == 0, result.stdout + result.stderr
    written = output.read_text(encoding="utf-8")
    assert "action=tag" in written and "tag=v0.1.0" in written
    assert "Packs" in notes.read_text(encoding="utf-8")


def test_intent_verify_exits_non_zero_without_an_entry(history):
    history.commit("main", {"ledger/version.json": {"version": "0.1.0"},
                            "ledger/entries/base.json": entry("minor", "0.1.0", "Base")})
    history.git("checkout", "-q", "-b", "feature")
    history.commit("feature", {"README.md": "changed\n"})
    result = run(CLI, "--root", str(history.path), "intent", "--verify", "--base", "main")
    assert result.returncode != 0, result.stdout + result.stderr
    assert "no ledger entry" in result.stdout + result.stderr


def test_intent_exits_non_zero_on_0_1_0_from_a_released_version(history):
    history.commit("main", {"ledger/version.json": {"version": "0.1.0"},
                            "ledger/entries/base.json": entry("minor", "0.1.0", "Base")})
    history.git("checkout", "-q", "-b", "feature")
    result = run(CLI, "--root", str(history.path), "intent", "--kind", "minor", "--summary",
                 "Again", "--to", "0.1.0", "--base", "main", "--slug", "again")
    assert result.returncode != 0, result.stdout + result.stderr


def test_break_guards_exits_non_zero_when_a_guard_is_blind():
    result = run(BREAK_GUARDS, "--blind-probe")
    assert result.returncode != 0, result.stdout + result.stderr
    assert "THE GUARD IS BLIND" in result.stdout


def test_break_guards_reads_what_its_guards_write():
    """A failure can print a rule's own text, and decision 0036's holds a "×"."""
    result = subprocess.run([*break_guards.GUARDS_PYTHON, "-c", "print(chr(0xD7))"], capture_output=True)
    assert result.stdout.decode("utf-8").strip() == "×", result.stderr


def test_build_check_exits_non_zero_on_an_edited_pack_and_build_restores_it(tmp_path):
    copy = scratch.copy_tracked(ROOT, tmp_path / "copy")
    pack = next((copy / "dist" / "packs").glob("*.tokens.json"))
    original = pack.read_bytes()
    pack.write_text(pack.read_text(encoding="utf-8").replace("GENERATED", "Edited", 1), encoding="utf-8", newline="\n")
    stale = run("tools/oxygen.py", "build", "--check", cwd=copy)
    assert stale.returncode != 0, stale.stdout + stale.stderr
    assert pack.name in stale.stdout + stale.stderr
    written = run("tools/oxygen.py", "build", cwd=copy)
    assert written.returncode == 0, written.stdout + written.stderr
    assert repo.normalise(pack.read_bytes()) == repo.normalise(original)
    again = run("tools/oxygen.py", "build", "--check", cwd=copy)
    assert again.returncode == 0, again.stdout + again.stderr


def test_build_check_accepts_a_checkout_with_crlf(tmp_path):
    """P7: a Windows checkout stores CRLF; the comparison normalises before it compares."""
    copy = scratch.copy_tracked(ROOT, tmp_path / "copy")
    for path in (copy / "dist").rglob("*.json"):
        path.write_bytes(repo.normalise(path.read_bytes()).replace(b"\n", b"\r\n"))
    result = run("tools/oxygen.py", "build", "--check", cwd=copy)
    assert result.returncode == 0, result.stdout + result.stderr


def test_contrast_exits_non_zero_when_a_pair_falls_under_its_floor(tmp_path):
    copy = scratch.copy_tracked(ROOT, tmp_path / "copy")
    ok = run("tools/oxygen.py", "contrast", cwd=copy)
    assert ok.returncode == 0, ok.stdout + ok.stderr
    assert "supabase.light" in ok.stdout and "decorative" in ok.stdout
    mandates = copy / "sources" / "mandates.json"
    mandates.write_text('{"$comment": "emptied on purpose", "mandates": []}\n', encoding="utf-8", newline="\n")
    bad = run("tools/oxygen.py", "contrast", cwd=copy)
    assert bad.returncode != 0, bad.stdout + bad.stderr
    assert "color.ring" in bad.stdout + bad.stderr


def test_contrast_names_a_pair_it_cannot_measure_and_exits_non_zero(tmp_path):
    """A backdrop stack that ends on a translucent role leaves the plate under it unknown: the
    command says so in one line, with no traceback."""
    copy = scratch.copy_tracked(ROOT, tmp_path / "copy")
    roles = copy / "contract" / "roles.json"
    data = json.loads(roles.read_text(encoding="utf-8"))
    next(role for role in data["roles"] if role.get("pairs"))["pairs"][0]["on"] = ["color.input"]
    roles.write_text(json.dumps(data, indent=2, ensure_ascii=False) + "\n", encoding="utf-8", newline="\n")
    result = run("tools/oxygen.py", "contrast", cwd=copy)
    assert result.returncode != 0, result.stdout + result.stderr
    assert "color.input ends a backdrop stack but is translucent" in result.stderr, result.stderr
    assert "Traceback" not in result.stderr, result.stderr


def test_validate_dtcg_exits_non_zero_on_a_schema_whose_hash_differs(tmp_path):
    impostor = tmp_path / "format.json"
    impostor.write_text('{"$schema": "http://json-schema.org/draft-07/schema#", "type": "object"}\n',
                        encoding="utf-8", newline="\n")
    result = run("tools/oxygen.py", "validate-dtcg", "--schema-url", impostor.as_uri())
    assert result.returncode != 0, result.stdout + result.stderr
    assert "SHA-256" in result.stdout + result.stderr


def test_scaffold_mandate_adds_a_row_that_stays_red_until_filled(tmp_path):
    copy = scratch.copy_tracked(ROOT, tmp_path / "copy")
    made = run("tools/oxygen.py", "scaffold", "mandate", "--system", "supabase", "--theme", "light",
               "--role", "color.border", cwd=copy)
    assert made.returncode == 0, made.stdout + made.stderr
    assert "color.border" in (copy / "sources" / "mandates.json").read_text(encoding="utf-8")
    scratch.stage(copy)
    red = run("tools/oxygen.py", "check", "--quick", cwd=copy)
    assert red.returncode != 0, red.stdout + red.stderr


def _refused(result: subprocess.CompletedProcess, line: str) -> None:
    assert result.returncode == 1, result.stdout + result.stderr
    assert line in result.stderr, result.stderr
    assert "Traceback" not in result.stderr, result.stderr


def test_derive_refuses_a_theme_the_system_does_not_hold():
    result = run(CLI, "derive", "supabase", "--theme", "nosuch")
    _refused(result, "derive: system 'supabase' has no theme 'nosuch'; its themes are ['dark', 'light']")


def test_derive_refuses_a_system_with_no_derive_block():
    result = run(CLI, "derive", "clay")
    _refused(result, "derive: system 'clay' derives nothing: systems/clay/system.json has no derive block")


def test_scaffold_refuses_a_system_that_does_not_exist(tmp_path):
    copy = scratch.copy_tracked(ROOT, tmp_path / "copy")
    mandates = copy / "sources" / "mandates.json"
    before = mandates.read_bytes()
    result = run("tools/oxygen.py", "scaffold", "mandate", "--system", "nosuch", "--theme", "dark",
                 "--role", "color.ring", cwd=copy)
    _refused(result, "scaffold: no system 'nosuch': systems/nosuch/system.json does not exist")
    assert mandates.read_bytes() == before


def test_scaffold_refuses_a_theme_the_system_does_not_hold(tmp_path):
    copy = scratch.copy_tracked(ROOT, tmp_path / "copy")
    mandates = copy / "sources" / "mandates.json"
    before = mandates.read_bytes()
    result = run("tools/oxygen.py", "scaffold", "mandate", "--system", "supabase", "--theme", "nosuch",
                 "--role", "color.ring", cwd=copy)
    _refused(result, "scaffold: system 'supabase' has no theme 'nosuch'; its themes are ['dark', 'light']")
    assert mandates.read_bytes() == before


def test_build_check_refuses_a_system_whose_hsl_leaves_its_range(tmp_path):
    copy = scratch.copy_tracked(ROOT, tmp_path / "copy")
    declarations = copy / "systems" / "supabase" / "upstream" / "declarations.json"
    text = declarations.read_text(encoding="utf-8")
    assert text.count('"value": "14deg 80.4% 58%"') == 1
    declarations.write_text(text.replace('"value": "14deg 80.4% 58%"', '"value": "14deg 150% 58%"'),
                            encoding="utf-8", newline="\n")
    result = run("tools/oxygen.py", "build", "--check", cwd=copy)
    _refused(result, "system supabase refused whole: --code-block-5 (")
    assert "a saturation of 150% is outside 0% to 100%, in '14deg 150% 58%'" in result.stderr, result.stderr


def test_build_check_refuses_a_truncated_source_by_file_and_line(tmp_path):
    copy = scratch.copy_tracked(ROOT, tmp_path / "copy")
    (copy / "systems" / "clay" / "map.json").write_text('{"rows": [', encoding="utf-8", newline="\n")
    result = run("tools/oxygen.py", "build", "--check", cwd=copy)
    _refused(result, "build: systems/clay/map.json:1:11: not JSON: Expecting value")


def test_contrast_refuses_a_truncated_source_by_file_and_line(tmp_path):
    copy = scratch.copy_tracked(ROOT, tmp_path / "copy")
    (copy / "systems" / "clay" / "map.json").write_text('{"rows": [', encoding="utf-8", newline="\n")
    result = run("tools/oxygen.py", "contrast", cwd=copy)
    _refused(result, "contrast: systems/clay/map.json:1:11: not JSON: Expecting value")


def test_derive_refuses_a_system_json_that_is_not_utf8(tmp_path):
    copy = scratch.copy_tracked(ROOT, tmp_path / "copy")
    (copy / "systems" / "supabase" / "system.json").write_bytes(b"\xff\xfe{}")
    result = run("tools/oxygen.py", "derive", "supabase", cwd=copy)
    _refused(result, "derive: systems/supabase/system.json is not UTF-8 text")


def test_read_upstream_refuses_a_system_json_that_is_not_utf8(tmp_path):
    copy = scratch.copy_tracked(ROOT, tmp_path / "copy")
    (copy / "systems" / "supabase" / "system.json").write_bytes(b"\xff\xfe{}")
    result = run("tools/oxygen.py", "read-upstream", "supabase", "--check", cwd=copy)
    _refused(result, "read-upstream: systems/supabase/system.json is not UTF-8 text")


def test_build_check_refuses_a_map_row_without_upstream(tmp_path):
    copy = scratch.copy_tracked(ROOT, tmp_path / "copy")
    path = copy / "systems" / "clay" / "map.json"
    data = json.loads(path.read_text(encoding="utf-8"))
    del data["rows"][0]["upstream"]
    path.write_text(json.dumps(data, indent=2, ensure_ascii=False) + "\n", encoding="utf-8", newline="\n")
    result = run("tools/oxygen.py", "build", "--check", cwd=copy)
    _refused(result, "build: systems/clay/map.json does not match map.schema.json: /rows/0: 'upstream' is required")


def test_derive_refuses_a_system_json_that_breaks_its_schema(tmp_path):
    copy = scratch.copy_tracked(ROOT, tmp_path / "copy")
    path = copy / "systems" / "supabase" / "system.json"
    data = json.loads(path.read_text(encoding="utf-8"))
    del data["derive"]["themes"]
    path.write_text(json.dumps(data, indent=2, ensure_ascii=False) + "\n", encoding="utf-8", newline="\n")
    result = run("tools/oxygen.py", "derive", "supabase", cwd=copy)
    _refused(result, "derive: systems/supabase/system.json does not match system.schema.json: /derive: 'themes' is required")

def test_derive_refuses_a_truncated_reading(tmp_path):
    copy = scratch.copy_tracked(ROOT, tmp_path / "copy")
    (copy / "systems" / "supabase" / "upstream" / "declarations.json").write_text(
        '{"files"', encoding="utf-8", newline="\n")
    result = run("tools/oxygen.py", "derive", "supabase", cwd=copy)
    _refused(result, "derive: systems/supabase/upstream/declarations.json:1:9: not JSON: Expecting ':' delimiter")


def test_scaffold_refuses_a_truncated_mandates_file_and_writes_nothing(tmp_path):
    copy = scratch.copy_tracked(ROOT, tmp_path / "copy")
    mandates = copy / "sources" / "mandates.json"
    mandates.write_text('{"mandates": [', encoding="utf-8", newline="\n")
    before = mandates.read_bytes()
    result = run("tools/oxygen.py", "scaffold", "mandate", "--system", "supabase", "--theme", "light",
                 "--role", "color.border", cwd=copy)
    _refused(result, "scaffold: sources/mandates.json:1:15: not JSON: Expecting value")
    assert mandates.read_bytes() == before


def test_build_rewrites_a_malformed_dist_file(tmp_path):
    copy = scratch.copy_tracked(ROOT, tmp_path / "copy")
    (copy / "dist" / "registry.json").write_text("{", encoding="utf-8", newline="\n")
    written = run("tools/oxygen.py", "build", cwd=copy)
    assert written.returncode == 0, written.stdout + written.stderr
    again = run("tools/oxygen.py", "build", "--check", cwd=copy)
    assert again.returncode == 0, again.stdout + again.stderr


EMIT_FIXTURES = ROOT / "tests" / "fixtures" / "declarations"
EMIT_OUTPUTS = ("csharp/OxygenTokens.g.cs", "csharp/OxygenTokens.WinForms.g.cs", "notices/supabase-NOTICE.txt")


def _emit_base() -> dict:
    case = json.loads((EMIT_FIXTURES / "valid" / "01-the-first-release.json").read_text(encoding="utf-8"))
    declaration = case["declaration"]
    declaration["outputs"] = [entry for entry in declaration["outputs"] if entry["from"] != "tools/oxygen_pin.py"]
    return declaration


def _write_declaration(tmp_path, declaration: dict):
    path = tmp_path / "oxygen.json"
    path.write_text(json.dumps(declaration, indent=2) + "\n", encoding="utf-8", newline="\n")
    return path


def test_emit_writes_each_output_under_out(tmp_path):
    path = _write_declaration(tmp_path, _emit_base())
    out = tmp_path / "out"
    result = run(CLI, "emit", "--declaration", str(path), "--out", str(out))
    assert result.returncode == 0, result.stdout + result.stderr
    assert "emit: wrote 3 files under" in result.stdout, result.stdout
    expected = emit.outputs(_emit_base(), ROOT)
    for name in EMIT_OUTPUTS:
        target = out.joinpath(*name.split("/"))
        assert target.is_file(), name
        assert b"\r" not in target.read_bytes(), name
        assert target.read_bytes() == expected[name].encode("utf-8"), name


def test_emit_writes_only_the_outputs_listed(tmp_path):
    declaration = _emit_base()
    declaration["outputs"] = [entry for entry in declaration["outputs"] if entry["from"] == EMIT_OUTPUTS[0]]
    path = _write_declaration(tmp_path, declaration)
    out = tmp_path / "out"
    result = run(CLI, "emit", "--declaration", str(path), "--out", str(out))
    assert result.returncode == 0, result.stdout + result.stderr
    written = sorted(item.relative_to(out).as_posix() for item in out.rglob("*") if item.is_file())
    assert written == [EMIT_OUTPUTS[0]]


def test_emit_exits_non_zero_on_an_invalid_declaration(tmp_path):
    case = json.loads((EMIT_FIXTURES / "invalid" / "short-commit.json").read_text(encoding="utf-8"))
    path = _write_declaration(tmp_path, case["declaration"])
    out = tmp_path / "out"
    result = run(CLI, "emit", "--declaration", str(path), "--out", str(out))
    _refused(result, "emit: the declaration fails its schema: ")
    assert not out.exists()


def test_emit_exits_non_zero_on_an_impossible_switch_class(tmp_path):
    declaration = _emit_base()
    declaration["switchable"] = ["color", "type-family"]
    path = _write_declaration(tmp_path, declaration)
    out = tmp_path / "out"
    result = run(CLI, "emit", "--declaration", str(path), "--out", str(out))
    _refused(result, "emit: the declaration promises what Oxygen cannot do: ")
    assert "type-family" in result.stderr, result.stderr
    assert not out.exists()


def test_emit_exits_non_zero_on_a_platform_with_no_switch_class(tmp_path):
    declaration = _emit_base()
    declaration["platform"] = "toaster-os"
    path = _write_declaration(tmp_path, declaration)
    out = tmp_path / "out"
    result = run(CLI, "emit", "--declaration", str(path), "--out", str(out))
    _refused(result, "emit: the declaration promises what Oxygen cannot do: ")
    assert "switchable family color has no switch class on toaster-os" in result.stderr, result.stderr
    assert not out.exists()


def test_emit_exits_non_zero_on_a_file_that_is_not_json(tmp_path):
    path = tmp_path / "oxygen.json"
    path.write_text("{", encoding="utf-8")
    result = run(CLI, "emit", "--declaration", str(path), "--out", str(tmp_path / "out"))
    assert result.returncode == 1, result.stdout + result.stderr
    assert result.stderr.startswith("emit: "), result.stderr
    assert "cannot be read" in result.stderr, result.stderr
    assert "Traceback" not in result.stderr, result.stderr
