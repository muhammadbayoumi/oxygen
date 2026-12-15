# Review profile — Oxygen

The project's half of the `mbi-review` skill. The skill is the same file in every project and
carries the dimensions, the ranks, the gate and the budget. This carries what it cannot
know, and nothing else.

## 1. The rules document

`CLAUDE.md` holds the rules a session follows inside Oxygen; `CONTRIBUTING.md` holds the commands
at this version; `README.md` holds the principles P1 to P8. Where a ruling in `decisions/` and the
blueprint (`drafts/oxygen-design/OXYGEN-BLUEPRINT.md`) disagree, the ruling wins.

DRY here is P1: one writer per piece of knowledge, and everything else generated, stamped and
compared. A value typed twice, or a generated file edited by hand, is the defect; two tests that
read the same file are not.

The one pass on `CLAUDE.md`, `CONTRIBUTING.md` or this file asks whether each added line changes
what a session or a builder does, and whether a removed rule still lives where a session reads it.

## 2. The controls whose lines a reviewer opens

The architecture dimension says which of these it opened:

- **The owner's decisions.** Everything `CLAUDE.md` lists under "What only the owner decides", and
  a mandate on a rule, needs a `decisions/` file quoting the owner's words as he wrote them; a change
  that moves one without that file is a must fix. A session never words a ruling for him.
- **Every value names its source** (P3): a value in `systems/`, `sources/` or a fill without a
  register row, a pinned line, or a gap row is the defect.
- **No fallback** (P4): a role that takes another system's value, or a pack built with a role
  missing.
- **Contrast** (`decisions/0008`): nothing ships under its floor; a pair's class changed without the
  owner's decision.
- **Products named only where allowed**: `consumers/registry.json`, `decisions/` and `drafts/`.
- **The standard-library validator** (`tools/oxygen/jsonsubset.py`): a schema keyword outside its
  subset is refused by `check_schema`, so the defect to look for is a verdict that differs from
  jsonschema's (held by `tests/test_jsonsubset.py`), or a keyword the validator gains without a case.
- **The ledger**: exactly one entry per pull request, written by `intent`; `CHANGELOG.md` and
  `ledger/version.json` are never edited by hand.
- **Bytes** (P7): LF, UTF-8, no BOM, in every generated and authored file; every hash and byte
  comparison normalises CRLF first.
- **The network** (P6): only `read-upstream`, `validate-dtcg`, `upstream-checkout` (a design
  study's tool), the C# compile harness's package restore (CI's `csharp` job) and the release's
  checks reach it; a build or a guard that fetches is the defect.
- **Every guard has a break** in `tools/break_guards.py`, caught by the test written for it.

## 3. The real scale the performance dimension judges against

None that matters at runtime: Oxygen runs as a command line on a developer machine and in CI.
At 2026-12-15: 2 systems, 4 packs, 50 contrast pairs per pack, 1 product with no declaration
yet. Re-count with `ls dist/packs` and `python -I tools/oxygen.py contrast`. The slow path
worth judging is `tools/break_guards.py`, which copies the tree once per case; its time is in CI's log.

## 4. Proving the environment, before any fan-out

- `git rev-parse HEAD` in the worktree under review equals the PR's `headRefOid`.
- Every tool runs as `python -I tools/oxygen.py …` from the worktree's root, so the package
  `tools/oxygen` resolves from that tree and no installed copy is involved. Prove it with
  `python -I -c "import sys; sys.path.insert(0, 'tools'); import oxygen; print(oxygen.__file__)"`.
- Grep the worktree for a symbol the change added.
- What neither catches: `~/.cache/oxygen/upstream/` holds Supabase's checkout at a pin, which a
  stale cache can serve; `read-upstream --check` in CI is the proof.

## 5. The surfaces a cold read crosses

- Oxygen and a product: `dist/` and, from v0.1.0, `dist/csharp/` and `dist/tools/` are what a
  product pins. A change to a public name is a change to `dist/api.json`, and its kind is checked
  against the API's diff.
- Oxygen and an upstream: `systems/<id>/upstream/` and a re-pin.
- Oxygen and the release: `.github/workflows/release.yml` tags on CI's green; a change there or in
  `tools/oxygen/ledger.py` crosses into every product's pin.

Where a twin can hide: `contract/roles.json` and `contract/names.json` (a role and its C# name);
`systems/*/map.json`, `systems/clay/fills.tokens.json` and `sources/gaps.json` (a role's fill);
`sources/mandates.json` and `decisions/` (a ruling); `schemas/oxygen/index.json` and the schemas;
`CONTRIBUTING.md`'s command table and `tools/oxygen.py`'s parser; `tests/fixtures/` and the probe
packs against the real systems.

## 6. The record

GitHub issues on muhammadbayoumi/oxygen. Before a pass:
`gh issue list -R muhammadbayoumi/oxygen --state all --search "<words>"`. File every surviving
optional with `gh issue create -R muhammadbayoumi/oxygen`. The plan for v0.1 is #9; the review gate
for it is #3. Oxygen is public; nothing needs a token to read it.

## Also, the generated copies and the merge

`dist/` is written by `python -I tools/oxygen.py build`; `CHANGELOG.md` and `ledger/version.json` by
`intent`; `systems/supabase/upstream/declarations.json` by `read-upstream`. A conflict in any of them
is settled by running the tool, never by editing the copy. A head behind main fails
`intent --verify` when main's version has moved, and two open pull requests both adding a ledger
entry conflict in `CHANGELOG.md`: they go one at a time.

## Also, because the tests dimension acts on it

The test command for the mutant runner: `python -I -m pytest -q tests -k {test}`, run from the
worktree's root. `check` also runs the process tests that `check --quick` skips; a verdict on
`--quick` alone says so. `tools/break_guards.py` is the project's own mutation pass: a guard's break
in that file is a mutant already kept, and the runner's table adds what it does not cover.
No UI code, so no mutant raises a window.
