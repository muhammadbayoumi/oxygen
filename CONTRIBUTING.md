# Contributing to Oxygen

These are the mechanics at this version. They change with Oxygen's tools, so a product's session
reads them at the Oxygen release its product pins, never from a newer clone.

## How a change arrives

1. A product's session meets a need Oxygen lacks, or finds a value that is wrong against its source.
2. It opens a worktree on its own branch in the Oxygen clone, under `.claude/worktrees/`.
3. It writes the failing test first, makes the change, and adds a case to `tools/break_guards.py` for
   any new guard, so the guard is seen to fail.
4. It records the pull request's ledger entry with `intent` (below), runs `check`, and commits as the
   identity git is configured with, never writing that configuration.
5. It opens the pull request from the template, links the product pull request that needs it, and
   waits. **The owner merges every pull request.** Nothing auto-merges.
6. When CI passes on `main`, `.github/workflows/release.yml` tags the version the ledger names on the
   exact commit CI passed. The session then re-pins the product to that tag in the product's own
   pull request.

## The commands

Run every tool from the repository root with `python -I`. Python 3.14 is what CI runs; the tools use
the standard library only, and the tests need pytest.

| Command | Does | Exits non-zero when |
|---|---|---|
| `python -I tools/oxygen.py check` | every guard, exactly as CI runs them | any guard fails |
| `python -I tools/oxygen.py check --quick` | the same without the process tests | any guard fails |
| `python -I tools/oxygen.py intent --kind <patch\|minor\|major> --summary "<one line>" [--section <Added\|Changed\|Deprecated\|Removed\|Fixed\|Security>] [--to <0.1.0\|1.0.0>] [--slug <name>] [--base origin/main]` | writes `ledger/entries/<slug>.json`, sets `ledger/version.json` from main's version, and re-renders `CHANGELOG.md` | `--to 0.1.0` from any version but 0.0.0; `--to 1.0.0` without adding a second product; an existing entry of that name |
| `python -I tools/oxygen.py intent --verify --base origin/main` | CI's check of a pull request | the pull request adds no entry, or two, or its version is not the one main's version and its kind make |
| `python -I tools/oxygen.py release --dry-run [--notes <file>] [--github-output <file>]` | what a release of this commit would tag | an entry arrived after its version was tagged; the version is below an existing tag |
| `python -I tools/break_guards.py` | breaks every guard on purpose in a scratch copy and names the test that catches it | any break is caught by nothing, or not by the guard written for it |

At 0.0.0, `release --dry-run` prints "nothing to tag" and exits 0: no 0.0.z is ever released, and the
first release is 0.1.0, declared by the last pull request of v0.1 with `--to 0.1.0`.

## Which kind

| Kind | When |
|---|---|
| major | a public name removed or renamed, or a type changed |
| minor | an addition; a deliberate change of a value within a role; a deprecation |
| patch | a value restored to its cited source; tooling that changes no output |

While the major version is 0 the kind moves the number one place down: a major raises the middle
number (0.1.0 to 0.2.0), a minor or a patch the last (0.1.0 to 0.1.1). The ledger keeps the kind, so a
breaking change is still named as one. 1.0.0 is declared by the pull request that adds a second
product to `consumers/registry.json` (`decisions/0014`). From the contract onwards the kind is also
computed from the public API's diff, and a lower declared kind is refused.

## A pull request's fields

The template asks for the need, the native-first translation, the source of every value and rule,
the licence as read and the reason for the source, and portability; CI adds what a machine can
compute. A pull request that needs the owner's decision (an admission, a mandate, a ruling) carries
the `decisions/` file that quotes him.

## What CI runs

`.github/workflows/ci.yml` runs on Windows and Ubuntu: `check`, then `break_guards.py`, then
`release --dry-run`, and on a pull request `intent --verify` against main. It installs pytest 9.1.1
and jsonschema 4.26.0, the second only to hold the standard-library validator equal to it.
