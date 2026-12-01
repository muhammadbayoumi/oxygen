"""Oxygen's one command line (blueprint 4.4).

Run it from the repository root as `python -I tools/oxygen.py <command>`. Every command a
workflow runs exits non-zero when it fails; tests/test_cli.py runs each one as a process to
prove it.

    check [--quick]              every guard, exactly as CI runs them (--quick: no process tests)
    intent --kind K --summary S  record this pull request's ledger entry and the version it makes
    intent --verify --base REF   CI's check that the entry and the version match main
    release --dry-run            what a release of this commit would tag, or why it refuses
    break-guards                 break each guard on purpose in a scratch copy
"""
from __future__ import annotations

import argparse
import pathlib
import subprocess
import sys

TOOLS = pathlib.Path(__file__).resolve().parent
if str(TOOLS) not in sys.path:
    sys.path.insert(0, str(TOOLS))

from oxygen import ledger, repo  # noqa: E402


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

    args, rest = parser.parse_known_args(argv)
    if rest and args.command != "break-guards":
        parser.error(f"unrecognised arguments: {' '.join(rest)}")
    root = args.root.resolve()
    try:
        if args.command == "check":
            return _check(root, args.quick)
        if args.command == "intent":
            return _intent(root, args)
        if args.command == "release":
            return _release(root, args)
        if args.command == "break-guards":
            return subprocess.run([sys.executable, "-I", str(TOOLS / "break_guards.py"), *rest]).returncode
    except ledger.LedgerError as refused:
        print(f"{args.command}: {refused}", file=sys.stderr)
        return 1
    return 2


if __name__ == "__main__":
    sys.exit(main())
