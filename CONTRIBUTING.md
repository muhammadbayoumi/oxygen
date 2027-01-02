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
   waits. **The merge session merges it, and no other session does** (`decisions/0044`): once CI has
   passed on the head, and someone who did not write it has read it and found nothing left to mend.
   The owner is asked first when it changes how anything looks, or what a product takes: a file in
   `dist/`, or what `emit` writes from it or refuses. Nothing auto-merges.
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
| `python -I tools/break_guards.py [--jobs <n>] [--part <n>/<m>]` | breaks every guard on purpose, each case in its own scratch copy, side by side, and names the test that catches it; with `--part`, one of `m` parts that together hold every case once | any break is caught by nothing, or not by the guard written for it |
| `python -I tools/oxygen.py build [--check]` | writes `dist/` from the contract, the systems, the mandates, the palettes and the web files, in that order; `--check` writes nothing | the build refuses a system, a mandate, a palette or a web file, and says why; with `--check`, a `dist/` that differs from what the build writes |
| `python -I tools/oxygen.py emit --declaration <file> --out <dir>` | writes, under `<dir>`, each output the declaration lists in `outputs`, by its `from`, holding only the packs it offers; what a product's `sync` runs at its pin | the declaration cannot be read, fails `schemas/oxygen/declaration.schema.json`, or promises what Oxygen cannot do (a look it does not hold, a default it does not offer, a switch class the platform lacks); an output it lists is none it can have |
| `python -I tools/oxygen.py contrast [--pack <id>]` | measures every pair the contract declares in every pack (or one), with its class, its floor and the colours compared | a pair falls under its class's floor; no pack of that id |
| `python -I tools/oxygen.py scaffold mandate --system <id> --theme <id> --role <color.name>` | appends to `sources/mandates.json` a row that replaces the role's value as the system gives it, and stays red until the owner's choice, decision and reason fill it | the role is not in the contract; a row for that system, theme and role exists |
| `python -I tools/oxygen.py validate-dtcg` | fetches the DTCG 2025.10 format schema, holds it to the SHA-256 in `sources/register.json`, and validates every pack in `dist/packs/` against it (needs the network and jsonschema) | the hash differs; jsonschema is missing; a pack does not validate |
| `python -I tools/oxygen.py upstream-checkout supabase [--path <p>]` | checks Supabase out at the pin `systems/supabase/system.json` records, holding its study paths, into `~/.cache/oxygen/upstream/supabase-<sha12>`, for a design study to search | the pin is not a full SHA; the cache holds another commit, or a fetch that never finished |
| `python -I tools/oxygen.py read-upstream supabase [--ref <40-hex>] [--check]` | reads the files the system lists, at the pin, into `systems/supabase/upstream/declarations.json`; `--check` writes nothing | the same, and with `--check` a stored reading that differs |
| `python -I tools/oxygen.py derive supabase [--theme <light\|dark>]` | prints every colour Supabase derives in each theme, with the line it rests on | an expression outside the subset `tools/oxygen/css.py` evaluates; an input neither the theme nor the root declares |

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

## Re-pinning an upstream

Only on the owner's word: "The basis moves only by a deliberate re-pin, never by following master"
(ScrapeX@5922369cacedb284941f0eb829022a13d07cc334:docs/DESIGN-SYSTEM-SOURCES.md:20). Run
`read-upstream supabase --ref <40-hex>`, then move the commit in `systems/supabase/system.json` and the
`Commit` line of its `NOTICE.txt`; the goldens and the pull request then show every value that moved.
Until ScrapeX reads Supabase through Oxygen, the cross-pin test stays red until ScrapeX holds the
same pin, or until the owner rules the divergence in a `decisions/` file.

## A value under its contrast floor

Every pack meets WCAG 2.2 AA, and nothing ships under its floor (`decisions/0008`). When `contrast`
reports a pair under its floor, the session draws the failing value beside its candidates, in every
theme it fails in, as a page under `drafts/` with the script that builds it. The first candidate keeps
the system's own values and changes how they are composed; a new value comes after. The owner
chooses from the page. Then `scaffold mandate` adds the row, and the session fills in his value, the
`decisions/` file that quotes him, the reason and the page. `composition` names the role whose value
a row borrows. Then `build` and `contrast` must pass. `decisions/0017` to `decisions/0020` and
`drafts/oxygen-v01-plan/2026-12-12-mandates/` are the first such round; `decisions/0021` to
`decisions/0024` and `drafts/oxygen-v01-plan/2026-12-13-clay/` are Clay's.

## A system published as literal values

A system whose source publishes literal values needs no reader (blueprint 3.3). Its `system.json`
names `published` and `published_from` in place of a pin; `published.tokens.json` holds every value
under the name its source gives it, with the register row and the source's own words beside it
(`as_written`); `map.json` names, per role, that name and `<register id>#<name>`, or a pinned line.
Re-reading a source that cannot be pinned is a re-pin: only on the owner's word, and the pull
request shows every value that moved. A role neither source has is a gap fill: a row of
`sources/gaps.json` scoped to the system, and its value in `fills.tokens.json`. The build refuses a
fill for a role the map maps. Clay (`systems/clay/`) is the first, and mbi (`systems/mbi/`) the second.

## A web file

`web/` holds the CSS and JavaScript a product's page loads as they stand (oxygen#132). The build puts
each file in `dist/web/` at the path it has here, under a header, and a product lists that path in
`outputs`. A web file holds no colour of its own, so one file serves every pack: it names a role by its
CSS name (`names.css` in `dist/api.json`, `--color-muted-foreground`), and the product gives those names
their values. `tools/oxygen/web.py` holds what a web file may contain, and the build refuses a tree that
breaks any of it: no colour value, function or name, but for `transparent`, `currentColor`, the
system colours, such as `Highlight`, which a contrast theme needs, and a role let through by a share,
written `color-mix(in srgb, var(--color-accent) 67%, transparent)`; no role's name that
is not one, and no fallback for a role; no address, no `@import`, nothing of a host, no text put in as
HTML; and a script imports only files of its own folder. A product that lists a script lists what it
imports too, in the same folder under the same name. A web file removed or renamed is a major
change; one added is a minor.

A control is `web/controls/<name>.css`, with `<name>.js` beside it when the browser's own element lacks
something. What a pack draws of it in a way of its own, such as a corner or the role its main button
takes, is in `web/looks/<name>.css`, as variables under that pack's id: the page puts the id on its root
element as `data-theme`, or `contrast` while a contrast theme of the computer is on. Each number names
its source beside it, here as anywhere. Such a file holds what a system gave it, so a product that lists
it lists the NOTICE of every system it names too, offered or not, and `emit` refuses one that does not.
`:root` alone is Clay's, for a page that names no pack. The build refuses any selector it could not read a
system from, so only `:root`, `:root[data-theme="<pack>"]` and `:root[data-theme^="<system>."]` stand there,
and each holds variables alone, with no text, address or escape in their values.
What came from a file no reader reads is named in that system's `NOTICE.txt`.

A web file's tests run in an Edge with no window: `dotnet test tests/web/Oxygen.Web.Tests.csproj -c
Release`, on Windows, with .NET 8 or later and Microsoft Edge. Each `tests/web/js/<name>.test.js`
holds tests as `test('<what holds>', async () => { … })` at the margin, and `run.js` gives them the
keys, the mouse and the clipboard. A test opens a page of `tests/web/js/`, which loads a web file from
`/source/<its path under web/>`. A test that fails names its place, and leaves a picture unless the
page no longer answers. The runner itself comes from
Xadd-in@df9a6c06399d1345fa851bee99164161ede0335c:tests/Web.Tests/Browser.cs:1.

## A pull request's fields

The template asks for the need, the native-first translation, the source of every value and rule,
the licence as read and the reason for the source, and portability; CI adds what a machine can
compute. A pull request that needs the owner's decision (an admission, a mandate, a ruling) carries
the `decisions/` file that quotes him.

## What CI runs

`.github/workflows/ci.yml` runs on Windows and Ubuntu: `check`, then
`release --dry-run`, and on a pull request `intent --verify` against main; last, it runs
the bootstrap's command tests (`tests/test_pin_offline.py`, `test_pin_remote.py`, `test_pin_sync.py`,
`test_pin_online.py`) with the bootstrap on Python 3.12 (`OXYGEN_PIN_PYTHON`).
It installs pytest 9.1.1
and jsonschema 4.26.0, the second to hold the standard-library validator equal to it. Beside that,
`break_guards.py` runs every case on both systems: on one Ubuntu machine, and on eight Windows
machines that take one part each, because one of them took 3 h 42 min (oxygen#101). Two separate
jobs need the network: `upstream` runs `read-upstream supabase --check` and `validate-dtcg`, and
`csharp`, on Windows, restores packages to compile `dist/csharp/` for net48 at C# 7.3 and for net8.0,
and then runs the web files' tests in a hidden Edge.
