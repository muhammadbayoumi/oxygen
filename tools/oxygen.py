"""Oxygen's one command line (blueprint 4.4).

Run it from the repository root as `python -I tools/oxygen.py <command>`. Every command a
workflow runs exits non-zero when it fails; tests/test_cli.py runs each one as a process to
prove it.

    check [--quick]              every guard, exactly as CI runs them (--quick: no process tests)
    intent --kind K --summary S  record this pull request's ledger entry and the version it makes
    intent --verify --base REF   CI's check that the entry and the version match main
    release --dry-run            what a release of this commit would tag, or why it refuses
    break-guards                 break each guard on purpose in a scratch copy
    upstream-checkout SYSTEM     check the system's upstream out at its pin, for a design study
    read-upstream SYSTEM         read the pinned files again (--check: fail if the stored reading differs)
    derive SYSTEM [--theme T]    print every colour the system derives, with the line it rests on
    build [--check]              write dist/ from the sources (--check: fail if dist/ differs)
    emit --declaration F --out D  write exactly what one declaration offers
    contrast [--pack ID]         measure every pair in every pack; fail on a pair under its floor
    validate-dtcg                fetch the DTCG format schema, check its SHA-256, validate every pack
    scaffold mandate ...         add a mandate row that stays red until the owner decides it
"""
from __future__ import annotations

import argparse
import hashlib
import json
import pathlib
import subprocess
import sys
import urllib.request

TOOLS = pathlib.Path(__file__).resolve().parent
if str(TOOLS) not in sys.path:
    sys.path.insert(0, str(TOOLS))

from oxygen import build, contract, contrast, css, derive, emit, jsonsubset, ledger, repo, upstream  # noqa: E402

DTCG_FORMAT = "https://www.designtokens.org/schemas/2025.10/format.json"
SOURCES = ("contract/", "sources/", "systems/")


def _sources(root: pathlib.Path) -> None:
    """Refuse, before anything is composed, a source file that is not JSON or does not match the schema
    schemas/oxygen/index.json gives it, naming the file (#19)."""
    for rule in repo.schema_index(root):
        if not rule["pattern"].startswith(SOURCES):
            continue
        schema = repo.load_json(root / "schemas" / "oxygen" / rule["schema"], root)
        for path in sorted(root.glob(rule["pattern"])):
            errors = jsonsubset.validate(repo.load_json(path, root), schema)
            if errors:
                raise repo.SourceError(f"{path.relative_to(root).as_posix()} does not match {rule['schema']}: "
                                       f"{errors[0]}")


def _system(root: pathlib.Path, system_id: str) -> dict:
    path = root / "systems" / system_id / "system.json"
    if not path.is_file():
        raise upstream.UpstreamError(f"no system {system_id!r}: {path.relative_to(root).as_posix()} does not exist")
    return repo.load_json(path, root)


def _theme(system: dict, theme: str) -> None:
    if theme not in system["themes"]:
        raise upstream.UpstreamError(f"system {system['id']!r} has no theme {theme!r}; its themes are "
                                     f"{sorted(system['themes'])}")


def _upstream_checkout(root: pathlib.Path, args: argparse.Namespace) -> int:
    system = _system(root, args.system)
    commit = args.commit or system["upstream"]["commit"]
    destination = args.dest or upstream.default_destination(system["id"], commit)
    done = upstream.checkout(commit, destination, [*system["study_paths"], *args.path],
                             args.remote or system["upstream"]["repository"])
    print(done)
    return 0


def _read_upstream(root: pathlib.Path, args: argparse.Namespace) -> int:
    system = _system(root, args.system)
    pin = system["upstream"]["commit"]
    if args.check and args.ref not in (None, pin):
        print(f"read-upstream: --check reads at the pin system.json records ({pin[:12]}) and never "
              f"another", file=sys.stderr)
        return 2
    commit = args.ref or pin
    destination = args.dest or upstream.default_destination(system["id"], commit)
    folders = {path.rsplit("/", 1)[0] for path in system["reads"]}
    checked_out = upstream.checkout(commit, destination, [*system["study_paths"], *folders],
                                    args.remote or system["upstream"]["repository"])
    text = upstream.render(upstream.read(system, checked_out))
    target = root / "systems" / system["id"] / "upstream" / "declarations.json"
    if args.check:
        current = repo.read_text(target) if target.exists() else ""
        if current != text:
            print(f"read-upstream: {target.relative_to(root).as_posix()} is stale at {commit[:12]}; run "
                  f"`python -I tools/oxygen.py read-upstream {system['id']}`", file=sys.stderr)
            return 1
        print(f"read-upstream: {target.relative_to(root).as_posix()} equals {system['id']} at {commit[:12]}")
        return 0
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(text, encoding="utf-8", newline="\n")
    print(f"read-upstream: wrote {target.relative_to(root).as_posix()} at {commit[:12]}")
    return 0


def _derive(root: pathlib.Path, args: argparse.Namespace) -> int:
    _sources(root)
    system = _system(root, args.system)
    if "derive" not in system:
        raise upstream.UpstreamError(f"system {system['id']!r} derives nothing: "
                                     f"systems/{system['id']}/system.json has no derive block")
    if args.theme:
        _theme(system, args.theme)
    reading = repo.load_json(root / "systems" / system["id"] / "upstream" / "declarations.json", root)
    themes = [args.theme] if args.theme else list(system["derive"]["themes"])
    for theme in themes:
        for name, found in sorted(derive.derive(system, reading, theme).items()):
            print(f"{theme:<6} {name:<34} {found.hex:<10} {found.source}")
    return 0


def _build(root: pathlib.Path, args: argparse.Namespace) -> int:
    _sources(root)
    if args.check:
        differences = build.check(root)
        for difference in differences:
            print(f"build: {difference}", file=sys.stderr)
        if differences:
            print("build: dist/ is stale; run `python -I tools/oxygen.py build`", file=sys.stderr)
            return 1
        print("build: dist/ is what the build writes")
        return 0
    written = build.write(root)
    print(f"build: wrote {len(written)} files under dist/")
    return 0


def _emit(root: pathlib.Path, args: argparse.Namespace) -> int:
    try:
        declaration = repo.load_json(args.declaration)
    except (FileNotFoundError, ValueError, json.JSONDecodeError) as error:
        print(f"emit: {args.declaration.as_posix()} cannot be read: {error}", file=sys.stderr)
        return 1
    made = emit.outputs(declaration, root)
    for name, text in made.items():
        target = args.out.joinpath(*name.split("/"))
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text(text, encoding="utf-8", newline="\n")
    print(f"emit: wrote {len(made)} files under {args.out.as_posix()}")
    return 0


def _contrast(root: pathlib.Path, args: argparse.Namespace) -> int:
    _sources(root)
    found = build.compose(root)
    rules = contract.load(root)
    packs = {pack_id: pack for pack_id, pack in sorted(found.packs.items()) if args.pack in (None, pack_id)}
    if args.pack and not packs:
        print(f"contrast: no pack {args.pack!r}; the build composed {sorted(found.packs)}", file=sys.stderr)
        return 1
    failing = []
    for pack_id, pack in packs.items():
        for result in contrast.measure(pack.values, rules, pack.appearance):
            verdict = "decorative" if result.floor is None else ("pass" if result.passed else "FAIL")
            floor = "-" if result.floor is None else f"{result.floor:g}"
            line = (f"{pack_id:<16} {verdict:<10} {result.ratio:6.2f} {floor:>4} {result.cls:<10} {result.role} "
                    f"{result.foreground} on {'/'.join(result.on)} against {result.against_hex}")
            print(line)
            if not result.passed:
                failing.append(line)
    for refusal in found.refusals:
        print(f"contrast: refused: {refusal}", file=sys.stderr)
    if failing:
        print(f"contrast: {len(failing)} pairs fall under their floor. Decision 0008 allows no departure: the "
              f"owner picks a mandate from pictures (sources/mandates.json).", file=sys.stderr)
        for line in failing:
            print(f"contrast: {line}", file=sys.stderr)
    if failing or found.refusals:
        return 1
    print(f"contrast: every asserted pair meets its floor in {len(packs)} packs")
    return 0


def _validate_dtcg(root: pathlib.Path, args: argparse.Namespace) -> int:
    rows = [row for row in repo.load_json(root / "sources" / "register.json")["sources"]
            if row["location"] == DTCG_FORMAT]
    if len(rows) != 1 or "sha256" not in rows[0]:
        print(f"validate-dtcg: sources/register.json must hold one row for {DTCG_FORMAT} with its sha256",
              file=sys.stderr)
        return 1
    url = args.schema_url or DTCG_FORMAT
    with urllib.request.urlopen(url, timeout=60) as response:
        data = response.read()
    digest = hashlib.sha256(data).hexdigest()
    if digest != rows[0]["sha256"]:
        print(f"validate-dtcg: {url} has SHA-256 {digest}, but sources/register.json records {rows[0]['sha256']}: "
              f"the schema changed under its URL, so no pack is validated against it until the row is re-read",
              file=sys.stderr)
        return 1
    try:
        import jsonschema
    except ImportError:
        print("validate-dtcg: jsonschema is not installed; CI installs the version it pins", file=sys.stderr)
        return 1
    validator = jsonschema.Draft7Validator(json.loads(data))
    packs = sorted((root / "dist" / "packs").glob("*.tokens.json"))
    if not packs:
        print("validate-dtcg: dist/packs/ holds no pack", file=sys.stderr)
        return 1
    failures = 0
    for path in packs:
        errors = sorted(validator.iter_errors(repo.load_json(path)), key=lambda error: list(error.path))
        for error in errors:
            print(f"validate-dtcg: {path.name} {'/'.join(str(part) for part in error.path)}: {error.message}",
                  file=sys.stderr)
        failures += bool(errors)
    if failures:
        return 1
    print(f"validate-dtcg: {len(packs)} packs validate against {DTCG_FORMAT} (SHA-256 {digest[:12]})")
    return 0


def _scaffold(root: pathlib.Path, args: argparse.Namespace) -> int:
    _sources(root)
    _theme(_system(root, args.system), args.theme)
    values = build.system_values(root, args.system, args.theme)
    if args.role not in values:
        print(f"scaffold: {args.role!r} is not a role of the contract", file=sys.stderr)
        return 1
    path = root / "sources" / "mandates.json"
    data = repo.load_json(path)
    row_id = f"{args.system}-{args.theme}-{args.role.split('.', 1)[1]}"
    if any(row["id"] == row_id for row in data["mandates"]):
        print(f"scaffold: sources/mandates.json already holds {row_id}", file=sys.stderr)
        return 1
    current = values[args.role]
    data["mandates"].append({
        "id": row_id, "system": args.system, "theme": args.theme, "role": args.role,
        "replaces": current.hex, "value": build.dtcg_value(current),
        "decision": "0000-his-decision",
        "why": "Not decided: set value to the colour he chose, decision to his decision's id and why to his reason"})
    path.write_text(json.dumps(data, indent=2, ensure_ascii=False) + "\n", encoding="utf-8", newline="\n")
    print(f"scaffold: added {row_id} to sources/mandates.json, replacing {current.hex}; it stays red until filled")
    return 0


def _check(root: pathlib.Path, quick: bool) -> int:
    command = [sys.executable, "-I", "-m", "pytest", "tests", "-q", "-p", "no:cacheprovider"]
    if quick:
        command += ["-m", "not process"]
    return subprocess.run(command, cwd=root).returncode


def _intent(root: pathlib.Path, args: argparse.Namespace) -> int:
    if args.verify:
        errors = ledger.verify_intent(root, args.base)
        for error in errors:
            print(f"intent: {error}", file=sys.stderr)
        if not errors:
            print(f"intent: the entry and ledger/version.json agree with {args.base}")
        return 1 if errors else 0
    if not args.kind or not args.summary:
        print("intent: --kind and --summary are required (or --verify)", file=sys.stderr)
        return 2
    made = ledger.intent(root, kind=args.kind, summary=args.summary, section=args.section,
                         base_ref=args.base, slug=args.slug, to=args.to)
    print(f"intent: recorded a {made['kind']} change; the version is now {made['version']}")
    return 0


def _release(root: pathlib.Path, args: argparse.Namespace) -> int:
    if not args.dry_run:
        print("release: only --dry-run is run by hand; .github/workflows/release.yml tags", file=sys.stderr)
        return 2
    plan = ledger.release_plan(root)
    print(f"release: {plan['message']}")
    if plan["action"] == "tag":
        print(plan["notes"])
        if args.notes:
            pathlib.Path(args.notes).write_text(plan["notes"], encoding="utf-8", newline="\n")
    if args.github_output:
        with open(args.github_output, "a", encoding="utf-8", newline="\n") as output:
            output.write(f"action={plan['action']}\nversion={plan['version']}\n")
            if "tag" in plan:
                output.write(f"tag={plan['tag']}\n")
    return 1 if plan["action"] == "refuse" else 0


def main(argv: list[str] | None = None) -> int:
    # The owner's words are Arabic, and a Windows console's default code page cannot print
    # them: without this, a release note quoting him would crash the command that prints it.
    for stream in (sys.stdout, sys.stderr):
        stream.reconfigure(encoding="utf-8")
    parser = argparse.ArgumentParser(prog="oxygen.py", description=__doc__.split("\n\n")[0])
    parser.add_argument("--root", type=pathlib.Path, default=repo.ROOT,
                        help="the repository to act on (default: the one this tool belongs to)")
    commands = parser.add_subparsers(dest="command", required=True)

    check = commands.add_parser("check", help="run every guard, exactly as CI runs them")
    check.add_argument("--quick", action="store_true", help="leave out the process tests")

    intent = commands.add_parser("intent", help="record this pull request's ledger entry")
    intent.add_argument("--kind", choices=ledger.KINDS)
    intent.add_argument("--summary", help="what changed, in one line")
    intent.add_argument("--section", choices=ledger.SECTIONS, default="Changed",
                        help="the Keep a Changelog section the line belongs to")
    intent.add_argument("--to", choices=ledger.MILESTONES, help="declare a milestone release")
    intent.add_argument("--slug", help="the entry's file name (default: the branch name)")
    intent.add_argument("--base", default="origin/main", help="main, as this pull request sees it")
    intent.add_argument("--verify", action="store_true", help="check the entry and version against --base")

    release = commands.add_parser("release", help="what a release of this commit would tag")
    release.add_argument("--dry-run", action="store_true", required=True)
    release.add_argument("--notes", help="write the release notes to this file")
    release.add_argument("--github-output", help="append action=, version= and tag= to this file")

    commands.add_parser("break-guards", help="break each guard on purpose in a scratch copy")

    study = commands.add_parser("upstream-checkout", help="check the system's upstream out at its pin")
    study.add_argument("system")
    study.add_argument("--path", action="append", default=[], help="a further upstream path (repeatable)")
    study.add_argument("--commit", help=argparse.SUPPRESS)
    study.add_argument("--dest", type=pathlib.Path, help="default: ~/.cache/oxygen/upstream/<system>-<sha12>")
    study.add_argument("--remote", help=argparse.SUPPRESS)

    reading = commands.add_parser("read-upstream", help="read the system's pinned files again")
    reading.add_argument("system")
    reading.add_argument("--ref", help="a re-pin: read at this full commit SHA instead")
    reading.add_argument("--check", action="store_true", help="write nothing; fail if the reading differs")
    reading.add_argument("--dest", type=pathlib.Path, help=argparse.SUPPRESS)
    reading.add_argument("--remote", help=argparse.SUPPRESS)

    deriving = commands.add_parser("derive", help="print every colour the system derives")
    deriving.add_argument("system")
    deriving.add_argument("--theme", help="one theme (default: every theme)")

    building = commands.add_parser("build", help="write dist/ from the sources")
    building.add_argument("--check", action="store_true", help="write nothing; fail if dist/ differs")

    emitting = commands.add_parser("emit", help="write exactly what one declaration offers")
    emitting.add_argument("--declaration", required=True, type=pathlib.Path)
    emitting.add_argument("--out", required=True, type=pathlib.Path)

    measuring = commands.add_parser("contrast", help="measure every pair in every pack")
    measuring.add_argument("--pack", help="one pack (default: every pack)")

    dtcg = commands.add_parser("validate-dtcg", help="validate every pack against the DTCG format schema")
    dtcg.add_argument("--schema-url", help=argparse.SUPPRESS)

    scaffold = commands.add_parser("scaffold", help="add a row that stays red until it is decided")
    kinds = scaffold.add_subparsers(dest="what", required=True)
    mandate = kinds.add_parser("mandate", help="a mandate row in sources/mandates.json")
    mandate.add_argument("--system", required=True)
    mandate.add_argument("--theme", required=True)
    mandate.add_argument("--role", required=True, help="a role id, such as color.ring")

    args, rest = parser.parse_known_args(argv)
    if rest and args.command != "break-guards":
        parser.error(f"unrecognised arguments: {' '.join(rest)}")
    root = args.root.resolve()
    commands_by_name = {"intent": _intent, "release": _release, "upstream-checkout": _upstream_checkout,
                        "read-upstream": _read_upstream, "derive": _derive, "build": _build,
                        "emit": _emit, "contrast": _contrast, "validate-dtcg": _validate_dtcg, "scaffold": _scaffold}
    try:
        if args.command == "check":
            return _check(root, args.quick)
        if args.command == "break-guards":
            return subprocess.run([sys.executable, "-I", str(TOOLS / "break_guards.py"), *rest]).returncode
        return commands_by_name[args.command](root, args)
    except (ledger.LedgerError, upstream.UpstreamError, css.CssError, build.BuildError,
            contrast.ContrastError, repo.SourceError, emit.EmitError) as refused:
        print(f"{args.command}: {refused}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    sys.exit(main())
