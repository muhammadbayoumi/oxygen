"""Break each guard on purpose, in a scratch copy, and name the test that catches it.

A guard nobody has seen fail is a guard nobody knows works. Each case below copies the tracked
tree into a temporary repository, breaks one thing there, runs the guards (not the process
tests), and reports which tests failed. A case fails the run when nothing catches it ("NOTHING -
THE GUARD IS BLIND", as mbi-skills@66ea77cfa59747944c95fa20246b85b5117719fa:tools/break_guards.py:82 prints) or when the guard
written for it is not among the catchers. The tree this file stands in is never written.

    python -I tools/break_guards.py                every case
    python -I tools/break_guards.py --blind-probe  one case that breaks nothing, which must be
                                                   reported blind (tests/test_cli.py runs it)
"""
from __future__ import annotations

import argparse
import json
import pathlib
import subprocess
import sys
import tempfile

TOOLS = pathlib.Path(__file__).resolve().parent
if str(TOOLS) not in sys.path:
    sys.path.insert(0, str(TOOLS))

from oxygen import repo, scratch  # noqa: E402

ROOT = repo.ROOT


def _read(copy: pathlib.Path, relative: str):
    return json.loads((copy / relative).read_text(encoding="utf-8"))


def _write(copy: pathlib.Path, relative: str, data) -> None:
    target = copy / relative
    target.parent.mkdir(parents=True, exist_ok=True)
    text = data if isinstance(data, str) else json.dumps(data, indent=2, ensure_ascii=False) + "\n"
    target.write_text(text, encoding="utf-8", newline="\n")


def _decisions(copy: pathlib.Path, kind: str | None = None) -> list[str]:
    found = sorted(path.relative_to(copy).as_posix() for path in (copy / "decisions").glob("*.json"))
    return [path for path in found if kind is None or _read(copy, path)["kind"] == kind]


def _edit(copy: pathlib.Path, relative: str, change) -> None:
    data = _read(copy, relative)
    change(data)
    _write(copy, relative, data)


def _bom(copy):
    target = copy / _decisions(copy)[0]
    target.write_bytes(b"\xef\xbb\xbf" + target.read_bytes())


def _machine_path(copy):
    # Built from pieces, so that this file does not carry the thing the guard refuses.
    _write(copy, "tools/planted.txt", "ROOT = " + "C:" + "\\Users\\" + "someone" + "\\Desktop\\oxygen\n")


def _product_in_readme(copy):
    # The name comes from the registry, so that this file names no product.
    name = repo.product_names(copy)[0]
    readme = copy / "README.md"
    readme.write_text(readme.read_text(encoding="utf-8") + f"\nUsed by {name}.\n", encoding="utf-8")


def _empty_registry(copy):
    _edit(copy, "consumers/registry.json", lambda data: data.update(products=[]))


def _loose_json(copy):
    _write(copy, "contract/loose.json", {"nobody": "governs this"})


def _decision_without_where(copy):
    _edit(copy, _decisions(copy, "ruling")[0], lambda data: data.pop("where"))


def _schema_outside_subset(copy):
    def change(schema):
        schema["properties"]["date"]["format"] = "date"
    _edit(copy, "schemas/oxygen/decision.schema.json", change)


def _renamed_decision(copy):
    source = copy / _decisions(copy)[-1]
    source.rename(source.with_name("9999-renamed.json"))


def _ruling_without_his_words(copy):
    def change(data):
        data.pop("words", None)
        data.pop("chose", None)
    _edit(copy, _decisions(copy, "ruling")[0], change)


def _dangling_reference(copy):
    _edit(copy, _decisions(copy, "pointer")[0], lambda data: data.update(ruled_by=["9999-missing"]))


def _short_sha(copy):
    def change(data):
        data["points_to"] = [target.replace(target.split("@", 1)[1].split(":", 1)[0],
                                            target.split("@", 1)[1][:8]) if "@" in target else target
                             for target in data["points_to"]]
    _edit(copy, _decisions(copy, "pointer")[0], change)


def _no_decisions(copy):
    for relative in _decisions(copy):
        (copy / relative).unlink()


def _gitignore_without_worktrees(copy):
    target = copy / ".gitignore"
    kept = [line for line in target.read_text(encoding="utf-8").splitlines() if line.strip() != ".claude/worktrees/"]
    target.write_text("\n".join(kept) + "\n", encoding="utf-8")


def _gitattributes_without_text_auto(copy):
    target = copy / ".gitattributes"
    kept = [line for line in target.read_text(encoding="utf-8").splitlines() if line.strip() != "* text=auto"]
    target.write_text("\n".join(kept) + "\n", encoding="utf-8")


def _changelog_by_hand(copy):
    target = copy / "CHANGELOG.md"
    target.write_text(target.read_text(encoding="utf-8") + "\n- a line typed by hand\n", encoding="utf-8")


def _version_without_entry(copy):
    _write(copy, "ledger/version.json", {"version": "9.9.9"})


CASES = [
    ("a UTF-8 BOM on a decision", _bom,
     "test_no_tracked_file_starts_with_a_byte_order_mark"),
    ("a path inside one machine's user profile, in a tool", _machine_path,
     "test_nothing_outside_drafts_names_a_path_on_one_machine"),
    ("a product named in the README", _product_in_readme,
     "test_no_product_is_named_outside_its_exemptions"),
    ("the registry names no product", _empty_registry,
     "test_no_product_is_named_outside_its_exemptions"),
    ("a JSON file no schema governs", _loose_json,
     "test_every_json_file_is_governed_by_exactly_one_schema"),
    ("a ruling without where he said it", _decision_without_where,
     "test_every_governed_file_validates_against_its_schema"),
    ("a schema keyword outside the validator's subset", _schema_outside_subset,
     "test_every_schema_stays_inside_the_subset_the_validator_implements"),
    ("a decision whose id is not its file name", _renamed_decision,
     "test_decision_ids_are_their_file_names_and_unique"),
    ("a ruling with neither his words nor his choice", _ruling_without_his_words,
     "test_every_ruling_quotes_him_or_names_his_choice_and_every_pointer_points"),
    ("a decision that refers to one that does not exist", _dangling_reference,
     "test_every_reference_between_decisions_resolves"),
    ("a pointer citing a short sha", _short_sha,
     "test_every_pointer_cites_its_original_pinned_or_by_url"),
    ("every decision moved away", _no_decisions,
     "test_the_guards_see_the_repository"),
    ("`.claude/worktrees/` dropped from .gitignore", _gitignore_without_worktrees,
     "test_git_normalises_line_endings_and_ignores_worktrees"),
    ("`* text=auto` dropped from .gitattributes", _gitattributes_without_text_auto,
     "test_git_normalises_line_endings_and_ignores_worktrees"),
    ("CHANGELOG.md edited by hand", _changelog_by_hand,
     "test_the_changelog_is_its_rendering_and_says_it_is_generated"),
    ("the version moved without an entry", _version_without_entry,
     "test_the_version_is_the_one_the_ledger_implies"),
]
BLIND_PROBE = ("a change that breaks nothing (the blind probe)", lambda copy: None, None)


def run_guards(copy: pathlib.Path) -> tuple[int, list[str]]:
    result = subprocess.run(
        [sys.executable, "-I", "-m", "pytest", "tests", "-q", "-p", "no:cacheprovider",
         "-m", "not process", "--tb=no", "-rfE"],
        cwd=copy, capture_output=True, text=True, encoding="utf-8")
    caught = []
    for line in result.stdout.splitlines():
        if line.startswith(("FAILED ", "ERROR ")):
            name = line.split(" ", 1)[1].split(" - ", 1)[0]
            caught.append(name.split("::", 1)[-1].split("[", 1)[0])
    return result.returncode, sorted(set(caught))


def main(argv: list[str] | None = None) -> int:
    for stream in (sys.stdout, sys.stderr):
        stream.reconfigure(encoding="utf-8")
    parser = argparse.ArgumentParser(description="Break each guard on purpose in a scratch copy.")
    parser.add_argument("--blind-probe", action="store_true",
                        help="run only a case that breaks nothing; it must be reported blind")
    args = parser.parse_args(argv)
    cases = [BLIND_PROBE] if args.blind_probe else CASES
    failures = 0
    with tempfile.TemporaryDirectory(prefix="oxygen-break-", ignore_cleanup_errors=True) as temporary:
        clean = scratch.copy_tracked(ROOT, pathlib.Path(temporary) / "clean")
        code, caught = run_guards(clean)
        if code != 0:
            print(f"the unbroken copy already fails ({caught}); fix that first")
            return 1
        for number, (what, breaks, expected) in enumerate(cases, start=1):
            copy = scratch.copy_tracked(ROOT, pathlib.Path(temporary) / f"case-{number}")
            breaks(copy)
            scratch.stage(copy)
            code, caught = run_guards(copy)
            print(f"  break: {what}")
            if not caught:
                print(f"    exit={code}  caught by: NOTHING - THE GUARD IS BLIND")
                failures += 1
            elif expected not in caught:
                print(f"    exit={code}  caught by: {', '.join(caught)}; NOT BY {expected}")
                failures += 1
            else:
                print(f"    exit={code}  caught by: {', '.join(caught)}")
    print(f"\n{len(cases)} cases, {failures} not caught as they should be; "
          f"the tree this ran from was not written")
    return 1 if failures else 0


if __name__ == "__main__":
    sys.exit(main())
