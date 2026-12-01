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
"""
from __future__ import annotations

import argparse
import json
import pathlib
import subprocess
import sys

TOOLS = pathlib.Path(__file__).resolve().parent
if str(TOOLS) not in sys.path:
    sys.path.insert(0, str(TOOLS))

from oxygen import css, derive, ledger, repo, upstream  # noqa: E402


def _system(root: pathlib.Path, system_id: str) -> dict:
    path = root / "systems" / system_id / "system.json"
    if not path.is_file():
        raise upstream.UpstreamError(f"no system {system_id!r}: {path.relative_to(root)} does not exist")
    return json.loads(repo.read_text(path))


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
    system = _system(root, args.system)
    reading = json.loads(repo.read_text(root / "systems" / system["id"] / "upstream" / "declarations.json"))
    themes = [args.theme] if args.theme else list(system["derive"]["themes"])
    for theme in themes:
        for name, found in sorted(derive.derive(system, reading, theme).items()):
            print(f"{theme:<6} {name:<34} {found.hex:<10} {found.source}")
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

    args, rest = parser.parse_known_args(argv)
    if rest and args.command != "break-guards":
        parser.error(f"unrecognised arguments: {' '.join(rest)}")
    root = args.root.resolve()
    commands_by_name = {"intent": _intent, "release": _release, "upstream-checkout": _upstream_checkout,
                        "read-upstream": _read_upstream, "derive": _derive}
    try:
        if args.command == "check":
            return _check(root, args.quick)
        if args.command == "break-guards":
            return subprocess.run([sys.executable, "-I", str(TOOLS / "break_guards.py"), *rest]).returncode
        return commands_by_name[args.command](root, args)
    except (ledger.LedgerError, upstream.UpstreamError, css.CssError) as refused:
        print(f"{args.command}: {refused}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    sys.exit(main())
