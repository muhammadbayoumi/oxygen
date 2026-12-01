# Oxygen: the automated proposal

Status: complete (2026-11-30)

Author: the "automated" architect of this run. Repositories were read, never modified. Repository facts are cited as
Repo/path:line; outside facts by official URL with the snippet relied on; claims taken from the four fact files keep
their citations there and name the fact file and section.

## Findings confirmed in this run (read-only; each is used in the sections below)

- N1. Xadd-in holds no Python file at all (find over the repository, 2026-11-30), and its hosted CI is
  .NET plus pwsh on `windows-2022` (Xadd-in/.github/workflows/ci.yml:33-47, :54-75). A consumer-side
  Oxygen check written in Python adds a CI-only toolchain to Xadd-in; it never enters the product.
- N2. Xadd-in already refused a build-time generator once, with its reason: "adding one to a VSTO publish
  pipeline is riskier than a test that cannot be ignored" (Xadd-in/tests/Core.Tests/VersionConsistencyTests.cs:21-23).
  So Oxygen generates in Oxygen, Xadd-in commits the generated files, and Xadd-in's CI only checks them.
- N3. The add-in project targets .NET Framework 4.8 and sets no LangVersion
  (Xadd-in/mbiXaddin/mbiXaddin.csproj:29); its test projects are net8.0 with `LangVersion latest`
  and xunit 2.9.2 (Xadd-in/tests/Core.Tests/Core.Tests.csproj:4, :8, :13; Xadd-in/tests/UI.Tests/UI.Tests.csproj:4, :8).
  Generated C# must therefore compile under the add-in's default language version (to be sourced in section 3).
- N4. Xadd-in's tests already file-link pure sources from the add-in into net8 test projects
  (Xadd-in/tests/UI.Tests/UI.Tests.csproj:43-58), the route a generated token file can take into tests.
- N5. The design reference already names the C# token layer Oxygen must generate: `ThemeColors` (colour
  roles, one instance per theme), `DesignMetrics`, `Variants`, under Supabase's semantic names, file-linked
  into UI.Tests (out/design-reference-drafts/XADDIN-DESIGN-REFERENCE.md:1587, :1594-1622), and D1 was
  answered with Oxygen (:2056-2058). D7 for Xadd-in: "Supabase's classic-dark is not used" (:2154).
- N6. The reference's conversion method (fact B-001): OKLCH clamped, Ottosson's matrices, out-of-gamut
  channels clipped, round half up; translucent tokens composited from UNROUNDED channels and rounded once.
  It found 19 composites where ScrapeX's shipped 8-bit results differ by one unit, e.g.
  ScrapeX/design/tokens.css:558 and :580 (#3d3f3e, #2f7a57) against #3e3f3e, #2e7a57
  (`facts_query.py --id B-001`). Oxygen's derive step must pick one method and the ScrapeX migration will
  show these diffs.
- N7. ScrapeX already generates a file from a cross-product contract and keeps the hand-written reasoning
  out of the generator on purpose (ScrapeX/tools/sync_addin_contract.py:1-19).
- N8. ScrapeX's CI pins its Python test tools exactly (`pip install pytest==9.1.1 pyyaml==6.0.3`) and uses
  `actions/setup-python@v5` and `actions/setup-node@v4` (ScrapeX/.github/workflows/ci.yml:92, :107, :123).
- N9. The shared design skill is drafted as mbi-skills PR #12 (`design-the-experience`, worktree only,
  unmerged): its profile names "The design system and its pin", "Its sources, in order, and the record of
  departures" and "Gap sources for this platform"
  (mbi-skills/.claude/worktrees/design-the-experience/skills/design-the-experience/profile-template.md:28, :36, :80),
  and its classes S/T/M/R/G/N (…/SKILL.md:86-99). It does not mention Oxygen (grep, 2026-11-30).
- N10. Memory records the owner's two binding instructions for this work: R-74 and R-85 must be put to
  him as a decision, "don't overturn or keep it silently", and the repository must not be created before he
  approves (memory/oxygen-design-hub.md:15, :20).
- N11. Both consumers normalise line endings (`* text=auto`: Xadd-in/.gitattributes:4; ScrapeX/.gitattributes:3),
  and ScrapeX's rule is "Never hash a repo file's raw bytes ... Normalise `b"\r\n"` → `b"\n"` first"
  (ScrapeX/CLAUDE.md:165-166). Every Oxygen byte comparison and every self-hash normalises CRLF first.
- N12. ScrapeX's owner approves a bump, "not its number": the merging session writes `main` + 1 at merge time
  (ScrapeX/CLAUDE.md:72-75), and its version intent lives in the PR body because "A rebase drops a VERSION
  commit silently" (ScrapeX/.github/workflows/version-intent.yml:3-8). Oxygen copies the lesson: a PR declares
  the KIND of bump, the tool writes the number from `main`'s version, and a collision forces a re-run.
- N13. ScrapeX's release chain tags only what CI passed (`workflow_run` on CI, branch main), dispatches the next
  workflow because a `GITHUB_TOKEN` tag push starts none, and then checks that the run really started
  (ScrapeX/.github/workflows/tag-the-release.yml:8-19, :21-25, :122-160). Oxygen's release workflow reuses it.
- N14. Outside facts verified in this run (2026-11-30), used in section 3:
  - .NET Framework projects default to C# 7.3: the table row reads ".NET Framework all C# 7.3"
    (https://learn.microsoft.com/en-us/dotnet/csharp/language-reference/language-versioning); Microsoft also
    warns "Don't set the LangVersion element to latest ... making builds unreliable"
    (https://learn.microsoft.com/en-us/dotnet/csharp/language-reference/configure-language-version).
  - GitHub's Windows 2022 runner image (20261123.376.1) ships "Python 3.12.10", "Git 2.56.1.windows.1",
    "GitHub CLI 2.105.0" and .NET SDKs 8 to 11 (https://github.com/actions/runner-images/blob/main/images/windows/Windows2022-Readme.md);
    Ubuntu 24.04 (20261122.23.1) ships "Node.js 22.23.5", "Python 3.12.3", "GitHub CLI 2.105.0"
    (https://github.com/actions/runner-images/blob/main/images/ubuntu/Ubuntu2404-Readme.md).
  - Licences read from each project's own file: pytest "The MIT License (MIT)"
    (https://raw.githubusercontent.com/pytest-dev/pytest/main/LICENSE); jsonschema 4.26.0 `license_expression: MIT`
    on PyPI (https://pypi.org/pypi/jsonschema/json) with the MIT permission text in its COPYING; GitHub CLI
    "MIT License Copyright (c) 2019 GitHub Inc." (https://raw.githubusercontent.com/cli/cli/trunk/LICENSE);
    actions/create-github-app-token, actions/setup-python, actions/setup-dotnet "The MIT License (MIT)"
    (raw LICENSE of each repository on GitHub).
  - The DTCG schemas live in design-tokens/community-group under `schemas/src/2025.10/` (GitHub trees API), and the
    repository's LICENSE.md names TWO licences: "All Reports in this Repository are licensed by Contributors under
    the W3C Software and Document License" and "Contributions to Test Suites and Other Software are made under the
    W3C 3-clause BSD License" (https://raw.githubusercontent.com/design-tokens/community-group/main/LICENSE.md).
    Which one covers `schemas/` is not stated, so a vendored copy names both.
  - OKLab reference code: "The code is available in public domain ... It is also available under an MIT licensee"
    (https://bottosson.github.io/posts/oklab/). CSS Color 4 is a "W3C Candidate Recommendation Draft, 23 November 2026"
    with "§ 19 Sample code for Color Conversions", under W3C's "permissive document license rules"
    (https://www.w3.org/TR/css-color-4/).
  - `@terrazzo/cli` 2.11.0 declares no `engines` field (https://registry.npmjs.org/@terrazzo/cli/latest).
  - `gh release create`: "--notes-file <file> Read release notes from file" and "--verify-tag to abort the release if
    the tag doesn't already exist" (https://cli.github.com/manual/gh_release_create).

## 0. Summary

The automated architecture: **automate every check, automate every write through a pull request, never automate a merge,
an admission, a ruling or an upstream re-pin.**

1. **Shape (section 1).** One private repository: a closed role contract (the public API); one folder per design system
   admitted by an owner decision (Supabase first, at `86c813ec`); generated packs, each one complete literal role set per
   system x theme (x palette); registers for sources, gaps, mandates, departures and decisions; and a committed, byte-checked
   `dist/` of platform files. Products' facts stay in products.
2. **Token model (section 2).** Components read roles only. A system maps onto the roles by read, derive, map, fill. **A pack
   is complete or refused**, which designs out the failure R-74 measured. Palettes stay colour-only under R-74's own guard;
   hybrids take each family whole from one admitted system. Each product's declaration says what it offers and which
   families a switch may move, validated against per-platform switch classes; the picker is generated and appears only when
   two complete systems are offered. Anatomy, behaviour, words and pinned values never switch.
3. **Formats and tools (section 3).** DTCG 2025.10 packs plus an exported resolver (stable Community Group reports, not W3C
   Standards); Oxygen's own Python generator (option G2) held to the official schemas, with Terrazzo as an optional oracle;
   C# 7.3 data for the add-in; every tool's licence read from its source.
4. **Distribution (section 4).** Products commit generated files with a self-verifying header and a pin, and build offline.
   An offline check catches a hand edit with no credential; an online check proves every body equals Oxygen at a RELEASED
   tag, so no product merges on an unreleased Oxygen.
5. **Automation.** The pull request carries the bump kind, the tool writes the number, the release tags only what passed,
   and one update PR per product per release is opened from that product's own pin, in dry run until the owner creates the
   writer identity. Nothing auto-merges.
6. **Growth (section 5).** A shared `oxygen` skill in mbi-skills drives the loop end to end: look at the pin, design with
   `design-the-experience`, record in Oxygen in the same piece of work, use the Oxygen PR head behind a check that stays red
   until a tag exists, then re-pin; an `oxygen-feedback` issue when it cannot be done now.
7. **Governance (section 6).** One governing source per part per system; bars per product; admission of any system needs an
   owner decision file, so cheap automation cannot route around his rulings; SemVer computed from an API diff; deprecation
   through `$deprecated`, `[Obsolete]` and aliases.
8. **Tests (section 7).** Values against their pinned sources (online fixture check, offline re-derivation, the reference's
   goldens); contrast for every pack and pair with per-pack ruled departures that never transfer; about twenty structure
   guards with floors, workflow-teeth and untrusted-text guards; every guard mutation-proved.
9. **First version (section 8).** Supabase light and dark, only the roles Xadd-in uses, C# output, no visible system switch;
   ScrapeX joins later, in its own session, after the owner rules.
10. **R-74 and R-85 (section 10).** No design satisfies the new requirement and both rulings at once. This one keeps R-74's
    protection twice, behaves like R-85 until he rules, touches nothing in ScrapeX, and puts eight decisions (D-A to D-H) to
    him; only D-F (the contrast floor) blocks the first tag.
11. **Wrong when (section 9.3):** one consumer with rare changes; R-85 stays everywhere; anatomy must switch; run-time
    delivery is the priority; designers author in a design tool.

## 1. Repository structure

### 1.1 The six principles the structure serves

| # | Principle | Precedent it rests on |
|---|---|---|
| P1 | **One writer per piece of knowledge.** Everything else is generated, stamped and byte-checked. | ScrapeX/tools/sync_design_assets.py:23-148, :345-391; ScrapeX/tools/sync_addin_contract.py:6-11 ("A generated file with a `--check` gate cannot drift") |
| P2 | **Automation checks everything and writes only through pull requests.** It never merges, never re-pins an upstream, never admits a system, never rules on a contrast departure, never edits a file it did not generate. | "The owner merges" (mbi-skills feedback-loop skill-steward, facts-precedents §3.4); "Update pull requests merge only by the owner" (facts-distribution §2.3); memory/skills-session-role.md:19 |
| P3 | **Every value has a source, every source a licence as read, every gap a reason.** | The owner's GAP RULE (memory/xaddin-design-system-supabase.md:13); ScrapeX/design/supabase.NOTICE.txt:71-138; ScrapeX/docs/DESIGN-SYSTEM-SOURCES.md:190-260 (facts-precedents U9) |
| P4 | **A pack is complete or it does not exist.** No role ever falls back to another system's value. | R-74's measurement of R-73: 3 of 4 choices fell back to "the old 9px radius, 14px body, Segoe UI" (ScrapeX/docs/archive/RULINGS.md:2965-2981) |
| P5 | **Components read roles; products choose packs; native controls stay native.** | R-59 decision 4 (ScrapeX/docs/archive/RULINGS.md:2430-2440, still binding per ScrapeX/docs/DESIGN-SYSTEM.md:41-43); memory/design-system-native-first.md:11-15 |
| P6 | **Products build offline.** Only checks and the update bot touch the network. | Xadd-in refused a generator in its VSTO publish pipeline (Xadd-in/tests/Core.Tests/VersionConsistencyTests.cs:21-23); facts-distribution option 1.4b |

### 1.2 The tree

Oxygen is one private repository. The owner's open question on its location (beside mbi-skills at
`C:/Users/Muham/Desktop/mbi/Oxygen`, facts-distribution §6 q6) is his; nothing below depends on it.

```
Oxygen/
├── README.md                     what Oxygen is and how to read it; its map is GENERATED between markers
├── CLAUDE.md                     rules for a session working inside Oxygen (portable files only, provenance, owner merges)
├── CHANGELOG.md                  GENERATED from ledger/ (Keep a Changelog sections); never hand-edited
│
├── contract/                     THE PUBLIC API: everything a product may name (SemVer governs it)
│   ├── roles.json                closed role vocabulary: id, family, DTCG $type, meaning, pairs it is drawn on, since, deprecated
│   ├── families.json             each token family: which axis may change it, its switch class per platform, with the source of that class
│   ├── names.json                generated-name grammar per platform (C# members, CSS custom properties, later XAML keys)
│   ├── preference.schema.json    the one stored-choice record every product keeps (JSON Schema)
│   └── preference.vectors.json   golden "stored input -> normalised output" cases every product's normaliser must pass
│
├── systems/                      one folder per design system admitted by an owner decision
│   └── supabase/
│       ├── system.json           manifest: id, neutral label key, status, upstream repo + full 40-char SHA, licences as read,
│       │                         themes (id, appearance, default-for), trademark words, the decision that admitted it
│       ├── NOTICE.txt            attribution, BOTH licences, Apache-2.0 §4(b) statement of changes, brand boundary
│       ├── upstream/             raw declarations read at the pin by the reader, each with path:line (the offline fixture)
│       ├── map.json              upstream name -> Oxygen role, one row per role, each with the upstream line it rests on
│       ├── fills.tokens.json     gap fills and mandates for this system (DTCG), every token naming its register row
│       └── departures.json       contrast departures of this system's packs: pair, theme, measured, floor, ruling, date
├── palettes/<system>/            colour-only variants inside one system (R-74's axis). EMPTY in v0
├── hybrids/                      systems composed family by family from admitted systems. EMPTY in v0
├── platforms/
│   └── windows-contrast.json     role -> SystemColors name for the Windows contrast override (only if D8 is confirmed)
├── patterns/<id>/                platform-neutral rules with their native-first translation per platform, each with sources
│
├── sources/
│   ├── register.json             every outside source: id, URL or repo@sha, licence as read AND where it was read, retrieved, governs
│   ├── precedence.json           per part and per system: the ONE source that governs it
│   ├── gaps.json                 gap register: part, evidence the system is silent, chosen source, licence, reason, status
│   └── mandates.json             owner mandates: request, reason, source, scope, the decision that made it
├── decisions/                    one JSON file per owner decision Oxygen's data rests on (quoted words, link, what it changes, supersedes)
├── consumers/registry.json       the ONLY file that names products: repository + path of its declaration file
│
├── dist/                         GENERATED, committed, byte-checked (header + body; section 4.2)
│   ├── packs/<pack-id>.tokens.json   one fully resolved, literal DTCG file per pack, provenance in $extensions
│   ├── registry.json             pack index: id, system, theme, appearance, palette, status, label key, aliases
│   ├── oxygen.resolver.json      a DTCG Resolver 2025.10 document generated from the manifests, for outside tools
│   ├── api.json                  the public API at this commit (every name, type and id); input of the machine diff
│   ├── csharp/OxygenTokens.g.cs              pure C# 7.3 data (packs, registry), ARGB as uint, no System.Drawing
│   ├── csharp/OxygenTokens.WinForms.g.cs     thin generated adapter to System.Drawing.Color
│   ├── contract/preference.vectors.json      the vectors, for consumers' own test suites
│   └── tools/oxygen_pin.py       the consumer bootstrap (stdlib Python), itself an output like any other
│
├── ledger/
│   ├── version.json              the ONE current version; written by `oxygen.py intent`, never typed; what the release tags
│   └── entries/<slug>.json       one per pull request: bump kind, the version it ships in, sections (Added/Changed/
│                                 Deprecated/Removed/Fixed), links; CHANGELOG.md is rendered from these
├── tools/
│   ├── oxygen.py                 one CLI (section 3.4)
│   ├── oxygen/                   resolver, derive/supabase.py, color.py, contrast.py, emit_*.py, normalise.py, propagate.py
│   └── break_guards.py           proves each guard can fail (mbi-skills precedent)
├── schemas/
│   ├── oxygen/*.schema.json      schemas of Oxygen's own files and of a consumer declaration
│   └── vendor/dtcg-2025.10/      DTCG format and resolver schemas at a pinned community-group SHA, with a NOTICE naming both licences
├── tests/                        pytest (section 7)
└── .github/
    ├── workflows/ci.yml · release.yml · propagate.yml · upstream-watch.yml
    ├── pull_request_template.md  the review fields of section 5.4
    └── ISSUE_TEMPLATE/oxygen-feedback.yml
```

### 1.3 Who writes each part, and what checks it

| Part | Written by | Checked by | Why it is shaped this way |
|---|---|---|---|
| `contract/` | a session, in a PR the owner merges | schema; ledger bump computed from `dist/api.json`; every role filled by every pack | It is the only thing products name, so it is the SemVer surface (facts-distribution §3.1) |
| `systems/<id>/upstream/` | `oxygen.py read-upstream`, never by hand | online re-read at the pin; offline re-derivation | "a hand-typed table of 43 entries against 607 literals made the provenance guard ... a WRONG one" (ScrapeX/tools/read_supabase_tokens.py:3-10) |
| `systems/<id>/map.json`, `fills.tokens.json` | a session | every role mapped exactly once; every fill cites a `gaps.json` or `mandates.json` row | The mapping is knowledge no tool can derive; the fill is the GAP RULE in data |
| `systems/<id>/departures.json` | a session, from the owner's ruling | contrast gate uses it as the floor; a pending row blocks the release | ScrapeX keeps ruled departures as floors at the measured value (ScrapeX/tests/test_panel_dom.py:1504-1530) |
| `sources/*` | a session | one governing source per part per system; licence field carries where it was read | ScrapeX's source rule as tables (ScrapeX/docs/DESIGN-SYSTEM-SOURCES.md:190-260) |
| `decisions/` | a session, quoting the owner | every admitted system, mandate and departure ruling names one | A reference, not a record: what a decision rests on is a file; work and needs are issues (ScrapeX/CLAUDE.md:136-142) |
| `dist/` | `oxygen.py build` only | `--check` (regenerate and compare); stamp; "every generated copy says it is one" | The 2026-08-11 incident: an edit in a generated copy would have been erased "with no diff, no failing test" (ScrapeX/tests/test_design_system.py:30-52) |
| `ledger/`, `CHANGELOG.md` | `oxygen.py intent` in the PR, from `main`'s version and the computed kind | the branch's version is `main`'s bumped by at least the computed kind; CHANGELOG equals its rendering | ScrapeX generates its changelog from a ledger and fails when they disagree (ScrapeX/CHANGELOG.md:3-5); a rebase that silently drops a bump is caught (ScrapeX/.github/workflows/version-intent.yml:3-8) |
| `consumers/registry.json` | a session, in the PR that onboards a product | each entry's declaration file exists and validates (online, with the reader identity) | Products' facts stay in products; Oxygen keeps only where to find them |

What Oxygen deliberately does NOT hold: a product's runtime engine (ThemeService in Xadd-in,
appearance.js in ScrapeX) until a second product on the same platform needs the same code (section 8.4);
a product's barred sources, which belong to the product's profile (memory/all-skills-in-mbi-skills.md:20);
anything about anatomy, behaviour or words, which no switch may change (section 2.6).

## 2. Token model

### 2.1 Seven layers, one direction of dependency

```
 contract/roles.json  (what components may name)
        ^  every pack fills every required role
 system (pinned upstream + map + fills) --> themes (light, dark, ...)      palettes (colour only)      hybrids (by family)
        \_______________________________ resolve ______________________________/
                                           |
                              pack  = one complete literal role set   <- the unit a product loads
                                           |
              product declaration (offers, default, follow, switchable families)  -> the visible switch
```

| Layer | What it is | Rule | Precedent |
|---|---|---|---|
| **Role** | A closed, named meaning: `color.foreground.muted`, `radius.md`, `motion.duration.200` | Components consume roles only, never a raw value and never a system id | R-59 decision 4 (ScrapeX/docs/archive/RULINGS.md:2430-2440); "Components consume roles, not raw colours" (ScrapeX/design/tokens.css:503-522) |
| **System** | A design system admitted by the owner: an upstream at a full SHA, a reader, a derive step, a map onto the roles, gap fills | Complete over the contract in every theme it offers | ScrapeX's pin and reader (ScrapeX/tools/read_supabase_tokens.py:129-134, :413-421) |
| **Theme** | A system's own named variant with an OS appearance (`light`/`dark`) and a default per appearance | A theme is the system's, never invented by Oxygen | Supabase's themes each say `--helpers-os-appearance: Light` or `Dark` (`supabase/packages/ui/build/css/themes/light.css@86c813ec:3`, facts-standards §3.2) |
| **Palette** | Colour-only overrides on a system's themes | May touch colour roles only, nothing else | R-74's guard, kept in meaning (ScrapeX/tests/test_a_palette_may_change_nothing_but_colour.py:48-63, :111-143) |
| **Hybrid** | A system assembled family by family (colour from A, shape from B) | Exactly one source per family; complete; admitted by an owner mandate | The owner asked for "hybrids across them" (memory/oxygen-design-hub.md:11) |
| **Pinned** | Values no pack may change (a third party's brand rules, a platform-owned colour) | Identical in every pack | Google sign-in colours outside every appearance (ScrapeX/design/tokens.css:524-536) |
| **Pack** | `resolve(system, theme, palette?)`: one complete literal role set | Generated, contrast-tested, stamped; the only thing a runtime loads | MAUI's "identical key values" per theme dictionary (https://learn.microsoft.com/en-us/dotnet/maui/user-interface/theming, facts-runtime §3) |

The **Windows contrast override** is not a pack: while `SystemInformation.HighContrast` is on, roles map to
OS colours (`platforms/windows-contrast.json`), because "Contrast themes are never a 'theme'" and the
user's contrast theme overrides every product theme (facts-runtime §5.3; the reference's D8 at
out/design-reference-drafts/XADDIN-DESIGN-REFERENCE.md:2168).

### 2.2 The role contract

- **Vocabulary.** v0 adopts Supabase's semantic role names as Oxygen's contract, because Supabase governs
  what it covers (#1040 rule 1, ScrapeX/docs/DESIGN-SYSTEM.md:10-18) and the design reference already maps
  every Xadd-in colour onto them (out/design-reference-drafts/XADDIN-DESIGN-REFERENCE.md:1598-1619). The names
  are plain words (background, foreground, muted, accent, warning, destructive, info, border, ring), not marks.
  A second system maps ONTO them; a role it lacks is filled by the gap rule (Material Web has "no warning,
  success or info role", facts-runtime §4.1).
- **Scope of v0.** Only the roles a consumer uses today: the colour roles and stepped scales of the reference's
  lookup table, plus radius, spacing steps, type scale, control heights, dialog widths, durations and easings
  (XADDIN-DESIGN-REFERENCE.md:1600-1619). A role enters when a product needs it (section 5), never "for completeness".
- **Each role declares its pairs.** A colour role names what it is drawn on and its class (text or non-text), so
  adding a role adds its contrast assertions the day it lands, the way ScrapeX's derived list "AUTOMATICALLY adds
  17 assertions in each scheme" (ScrapeX/tests/test_panel_dom.py:1358-1395).

Example entry (illustrative shape):

```json
{ "id": "color.foreground.muted", "family": "color", "$type": "color",
  "meaning": "Secondary text: labels, hints, metadata.",
  "pairs": [ { "on": "color.background", "class": "text" },
             { "on": "color.card",       "class": "text" } ],
  "since": "0.1.0" }
```

### 2.3 How a design system maps onto the roles

For Supabase the chain is read, derive, map, fill:

1. **Read.** `oxygen.py read-upstream supabase` fetches only the pinned files (blobless, sparse, depth 1, full SHA
   only: ScrapeX/tools/checkout_supabase_pin.py:73-75, :91-96) and stores each raw declaration with its path:line in
   `systems/supabase/upstream/`, so CI re-derives offline (ScrapeX/tools/read_supabase_tokens.py:26-31, :340-349).
2. **Derive.** Supabase's 34 roles are OKLCH formulas over about a dozen inputs per theme
   (`supabase/packages/ui/build/css/source/semantic.css@86c813ec:144-266`; light sets 12 inputs, dark 9: facts-standards
   §3.2). DTCG has no formulas ("no operation, function or expression syntax exists in it", facts-standards §1.5), so
   `tools/oxygen/derive/supabase.py` ports each formula once, citing its line, and evaluates it per theme with the
   reference's method B-001: OKLCH clamped, Ottosson's matrices, out-of-gamut channels clipped, round half up,
   translucent roles composited from unrounded channels and rounded once (`facts_query.py --id B-001`).
3. **Map.** `map.json` says which Oxygen role each Supabase name fills, one row per role.
4. **Fill.** A role the system does not cover gets a token in `fills.tokens.json` that names its `gaps.json` row
   (source, licence as read, reason). A role the owner wants different gets a `mandates.json` row.

The reader and derive helpers start as a port of ScrapeX's two readers, each ported file naming its origin as
`ScrapeX/tools/<file>@<sha>`, so the code itself has a reference (memory/xaddin-design-system-supabase.md:13).

A **second system** repeats the four steps with its own reader and derive step (or none, when its upstream already
publishes literal values). The completeness test refuses the system until every role in every offered theme
resolves (P4). That is the whole cost of a new system: no component and no product code changes.

### 2.4 Palettes, modes and whole-system packs

- **Pack ids** are stable and grammatical: `<system>.<theme>` or `<system>.<theme>+<palette>`, for example
  `supabase.light`, `supabase.dark`. Labels are separate keys (`system.default`), so a product shows a neutral name
  and the stored id never changes (#740: id `supabase`, label "ScrapeX", ScrapeX/design/appearance.js:34-41).
- **Retired ids are aliases**, never unknowns: `dist/registry.json` carries `aliases`, and the normaliser maps them
  before falling back to the default, so deleting a pack needs no migration (ScrapeX/design/appearance.js:53-61,
  :143-146; R-85 §2 "stored-preference migration needed: none", ScrapeX/docs/archive/RULINGS.md:3809).
- **Palettes** live in `palettes/<system>/<id>.tokens.json` as colour overrides per theme of that one system; the pack
  `supabase.dark+<id>` is the theme's complete set with those colours replaced, and it is contrast-tested as a pack of its own.
- **Hybrids** are manifests, not new values. Illustrative shape:
  `{ "id": "calm", "kind": "hybrid", "labelKey": "system.calm", "families": { "color": "supabase", "radius": "x",
  "motion": "x", "space": "supabase", "type.size": "supabase" }, "admittedBy": "decisions/00NN-calm.json" }`.
  Each family is taken whole from one admitted system, the result must be complete, and its departures are its own,
  because a focus ring from one system drawn on another system's surfaces is a new pair nobody has measured.
- **Modes.** A product never stores "dark"; it stores `follow` or a theme id. `follow` resolves at run time to an
  appearance from the host (Office on Xadd-in, the OS on the web) and then to the system's default theme for that
  appearance. Supabase's `classic-dark` is a second dark theme of the same system, not a mode.
- **The exported resolver.** `dist/oxygen.resolver.json` is generated with ONE modifier whose contexts are the pack
  ids, because "a modifier MUST NOT reference any other modifier" and the two-dimensional "brand x theme" shape is
  still an open question in the group (issue #381, facts-standards §1.6). A flat context list never contains a
  combination that does not exist. It validates against the official schema
  (`"version"` is `"const": "2025.10"` in https://www.designtokens.org/schemas/2025.10/resolver.json, facts-standards §1.6).

Example pack fragment, with values from the design reference (fact B-009: dark `oklch(0.19 0.0025 159) = #131413`):

```json
{ "color": { "background": {
    "$type": "color",
    "$value": { "colorSpace": "oklch", "components": [0.19, 0.0025, 159], "hex": "#131413" },
    "$extensions": { "org.oxygen.provenance": {
        "kind": "derived",
        "formula": "supabase/packages/ui/build/css/source/semantic.css@86c813ec:145",
        "inputs":  "supabase/packages/ui/build/css/themes/dark.css@86c813ec:1-13" } } } } }
```

`$extensions` is where the Format module lets "tools ... add proprietary ... data" (Format 5.2.3, facts-standards §1.2).

### 2.5 The stored choice: one record, one normaliser contract

Every product stores the same record (facts-runtime §1.5 proposed the shape; `palette` is added so R-74's axis has
a place):

```json
{ "version": 1, "system": "supabase", "theme": "follow", "palette": null, "updatedAt": 1795996800000 }
```

Normalisation rules, held as vectors in `contract/preference.vectors.json`: alias first; unknown or absent system ->
the product's default; unknown theme for that system -> `follow`; a palette of another system -> `null`; a newer
`version` -> read the fields it knows; wrong types, `null`, a number id, an empty object -> defaults. Each product's
normaliser, in its own language, runs every vector in its own suite. This is the fix for the defect the precedents
study confirmed: ScrapeX's server still requires `deviceColors`, which the client stopped sending, so a real save is
refused with HTTP 400 while tests that add the key by hand stay green (ScrapeX/scrapex/webui/app.py:266, :277-278
against ScrapeX/design/appearance.js:148-165, :356; facts-precedents §1.6). One schema, one vector file, every surface
tested with the same payloads.

### 2.6 The user-visible switch: what it may change, per product

**The product decides what it offers; Oxygen decides what is possible.** A product's declaration (section 4.1) names
the systems, themes and palettes it offers, its default, what `follow` follows, and which families a switch may move.
`contract/families.json` records, per platform, the switch class each family can have, with its source:

| Family | Web | WinForms, native controls | WinForms, owner-drawn | Source of the class |
|---|---|---|---|---|
| Colour | live | live for `BackColor`/`ForeColor` (ambient); Windows-drawn parts stay Windows' | live, if painters read the current instance | facts-runtime §1.3, §4.2: ambient properties (https://learn.microsoft.com/en-us/dotnet/api/system.windows.forms.control.backcolor?view=netframework-4.8); `FlatStyle.System` ignores `BackColor` (https://learn.microsoft.com/en-us/dotnet/api/system.windows.forms.flatstyle?view=netframework-4.8) |
| Radius, motion | live | none (Windows draws corners) | live | facts-runtime §4.2 (Xadd-in/mbiXaddin/Infrastructure/UI/DialogTheme.cs:140-150; Xadd-in/mbiXaddin/Infrastructure/UI/FluentDialog.cs:102-107) |
| Type size, spacing, control heights | live | next open of a surface (re-layout) | next open | facts-runtime §4.2: layout constants run through `Scale(px)` at construction (Xadd-in/mbiXaddin/Infrastructure/UI/DialogTheme.cs:35-43) |
| Type family | live if the font is loaded | never in Xadd-in (owner's static Segoe UI, D9) | never in Xadd-in | memory/xaddin-design-system-supabase.md:17 |
| Elevation | live | DWM shadow only | live between systems that share an elevation model | facts-runtime §4.2 |
| Icons | data swap with a coverage test | ribbon images are Office's | data swap | facts-runtime §4.2 |
| Anatomy, behaviour, words | **never** | **never** | **never** | "It is X's look, not X" (facts-runtime §4.3); words come from one copy layer (fact F-129) |
| Pinned values, contrast override | **never** | **never** | **never** | U4 (facts-precedents §4); facts-runtime §5.3 |

Two automated consequences:

- **The picker is generated, and it appears only when it can do something.** A product's "Style" choice is built from
  `dist/registry.json` filtered by its declaration, and it is drawn only when two or more complete systems are offered,
  because a control that offers one option is a defect (#1571 finding 1, facts-precedents X4). Adding a system to a
  product is one line in its declaration; the picker appears with no code change.
- **An impossible promise fails the check.** The consumer check validates the declaration against `families.json`: a
  WinForms product that declares type family as live-switchable is refused, with the reason and its source.

Per platform, the mechanism the switch drives (sourced in facts-runtime, summarised):

- **WinForms (Xadd-in).** One `ThemeService.Current` holding an immutable pack instance and a `ThemeChanged` event;
  painters read `Current` inside `OnPaint`; ambient colours and font are set on each host; `Invalidate(true)`; replaced
  fonts disposed; the IE inspector's CSS string rebuilt from `Current` (facts-runtime §1.2). Resolution order: Windows
  contrast theme, else the user's override, else Office's theme, else Windows' app mode, else light (facts-runtime §1.2,
  §1.4). `static readonly` fields cannot switch by construction (https://learn.microsoft.com/en-us/dotnet/csharp/language-reference/keywords/readonly:
  "You can't assign a readonly field after the constructor finishes"), so every option needs the instance.
- **Web (ScrapeX, later).** `data-system` and `data-theme` on `<html>` set by a classic script in `<head>` before the
  stylesheets; one generated CSS block per pack; `color-scheme` per pack appearance (facts-runtime §2.1-2.2).
- **Mobile (later).** One MAUI `ResourceDictionary` per pack with identical keys and `DynamicResource`; Flutter
  `ThemeData` plus a `ThemeExtension` (facts-runtime §3). Both read the same packs.

## 3. Formats and tools

### 3.1 Formats

| Format | Used for in Oxygen | Status or licence, as published | Source |
|---|---|---|---|
| DTCG Format + Color 2025.10 | packs (`dist/packs/*.tokens.json`), `fills.tokens.json` | "Final Community Group Report"; "It is not a W3C Standard nor is it on the W3C Standards Track"; "This specification is considered stable"; implemented under the W3C Community Final Specification Agreement | https://www.w3.org/community/reports/design-tokens/CG-FINAL-format-20251028/ ; https://www.designtokens.org/tr/2025.10/color/ (facts-standards §1.1) |
| DTCG Resolver 2025.10 | the exported `dist/oxygen.resolver.json` | same status; "describes a method to work with design tokens in multiple contexts" | https://www.w3.org/community/reports/design-tokens/CG-FINAL-resolver-20251028/ |
| DTCG JSON Schemas 2025.10 | validating every pack and the resolver in CI | vendored from `design-tokens/community-group` `schemas/src/2025.10/` at a pinned SHA. The repository's LICENSE.md names two licences ("W3C Software and Document License" for reports; "W3C 3-clause BSD License" for "Test Suites and Other Software") and does not say which covers `schemas/`, so the vendored NOTICE names both | https://raw.githubusercontent.com/design-tokens/community-group/main/LICENSE.md (read 2026-11-30) |
| JSON + JSON Schema draft-07 | Oxygen's own files: contract, manifests, registers, ledger, consumer declaration | draft-07 is the draft DTCG's own resolver schema uses (facts-standards §1.6) | https://www.designtokens.org/schemas/2025.10/resolver.json |
| C# 7.3 | generated data for .NET Framework 4.8 consumers | ".NET Framework all C# 7.3" is the default; Microsoft: "Don't set the LangVersion element to latest" | https://learn.microsoft.com/en-us/dotnet/csharp/language-reference/language-versioning ; .../configure-language-version |
| CSS custom properties (phase 1, web) | one block per pack under `[data-system][data-theme]` | "W3C Candidate Recommendation Snapshot, 16 June 2022" | https://www.w3.org/TR/css-variables-1/ (facts-runtime §2.1) |
| SemVer 2.0.0, Keep a Changelog 1.1.0 | versions, `CHANGELOG.md` | MINOR "MUST be incremented if any public API functionality is marked as deprecated"; "Keep an Unreleased section at the top" | https://semver.org/ ; https://keepachangelog.com/en/1.1.0/ (facts-distribution E19, E20) |

### 3.2 Tools

Nothing below ships inside a product: products receive only generated files.

| Tool | Role in Oxygen | Licence, read from the source | Where it runs |
|---|---|---|---|
| CPython 3.12 | every Oxygen tool and the consumer bootstrap, standard library only in the bootstrap | "Python software and documentation are licensed under the Python Software Foundation License Version 2" (https://docs.python.org/3/license.html) | the owner's PC; GitHub runners ship "Python 3.12.10" (Windows 2022) and "Python 3.12.3" (Ubuntu 24.04) (https://github.com/actions/runner-images, image readmes) |
| pytest 9.1.1 | Oxygen's test suite, pinned exactly as ScrapeX pins it (ScrapeX/.github/workflows/ci.yml:123) | "The MIT License (MIT)" (https://raw.githubusercontent.com/pytest-dev/pytest/main/LICENSE) | Oxygen CI |
| jsonschema 4.26.0 | validating files against the DTCG and Oxygen schemas | `license_expression: MIT` (https://pypi.org/pypi/jsonschema/json) | Oxygen CI |
| .NET SDK (8 to 11 on the runner images) | compiling the generated C# with an explicit `LangVersion` 7.3 | dotnet/sdk repository: "The MIT License (MIT)" (https://raw.githubusercontent.com/dotnet/sdk/main/LICENSE.TXT) | Oxygen CI |
| GitHub CLI 2.105.0 | releases (`gh release create --verify-tag --notes-file`), pull requests (`gh pr create -R`), issues | "MIT License Copyright (c) 2019 GitHub Inc." (https://raw.githubusercontent.com/cli/cli/trunk/LICENSE) | preinstalled on both runner images |
| actions/checkout, actions/setup-python, actions/setup-dotnet | workflow steps both repositories already use (Xadd-in/.github/workflows/ci.yml:39-46; ScrapeX/.github/workflows/ci.yml:92) | each "The MIT License (MIT)" (raw LICENSE of each repository) | GitHub Actions |
| actions/create-github-app-token | one-hour tokens for the update bot | "The MIT License (MIT)" (https://raw.githubusercontent.com/actions/create-github-app-token/main/LICENSE) | Oxygen's release workflow only |
| Terrazzo 2.11.0 (optional oracle) | `tz check` ("Validate a given tokens JSON meets the DTCG specification", facts-standards §2.2) on the packs: a second, independent reading of DTCG conformance. Whether it also accepts a resolver document is unverified; `tz bundle` is documented for resolvers. Nothing it outputs is shipped | MIT (https://raw.githubusercontent.com/terrazzoapp/terrazzo/main/LICENSE, facts-standards §2.0); declares no `engines` field (https://registry.npmjs.org/@terrazzo/cli/latest) | Oxygen CI on Ubuntu, which ships "Node.js 22.23.5" |
| Style Dictionary 5.8.0 (named, not adopted) | the path to Android XML, Compose, Swift and Flutter outputs when a mobile product exists, fed with resolved packs, which need no resolver support | Apache-2.0 (facts-standards §2.0) | later |

Rejected, with the reason: Tokens Studio's theme management is a paid feature (https://docs.tokens.studio/get-started/pro-licence);
TokenScript calls itself "an early public release" (MPL-2.0, facts-standards §2.3); Json.NET Schema is AGPL-3.0 and must never
ship in the add-in (facts-runtime §1.1); Renovate and Dependabot cannot move a pin file and regenerate in one PR
(facts-distribution §2.2).

### 3.3 Decision: which generator (owner's format)

| Option | What it is | Effort | Risk | Impact | Maintenance |
|---|---|---|---|---|---|
| G1. Terrazzo generates | Terrazzo 2.11 resolves and emits; Oxygen writes JS plugins for C# and JSON; the Supabase derive step runs before it | M | Medium: a second toolchain (Node) on every Oxygen change; Swift and Android plugins are 0.x and "experimental" (facts-standards §2.2) | resolver semantics from a maintained tool | plugin API upgrades |
| **G2. Oxygen's Python generator (recommended)** | One Python package reads, derives, resolves the flat pack list, emits, checks and releases. Conformance is held by the official DTCG schemas and, optionally, by `tz check` as an oracle | M | Low to medium: Oxygen implements a deliberately small subset (curly-brace aliases, one flat modifier; `$extends` and JSON Pointer `$ref` refused by a guard), so "drift from the spec" (facts-standards §4.3 B3) is bounded and tested | one language across reader, derive, emit, checks, bootstrap and release, the language of the owner's existing tools (ScrapeX/tools/*.py) | Low |
| G3. Style Dictionary generates | SD 5.8 + Oxygen's own resolver layer until issue #1590 ships | M+ | Medium: the layer is thrown away when core support lands | most built-in mobile outputs | Medium |

**Recommendation: G2.** It departs from facts-standards' B1 (Terrazzo) for a measured reason: the parts Terrazzo would
own, resolving contexts and writing CSS, are the smallest parts of Oxygen, while the parts every option must write
anyway are the largest: the Supabase derive step, the C# output ("No tool or package outputs C# (WinForms)",
facts-standards Summary), the contrast gate, provenance, the bootstrap and the release. Xadd-in, the first consumer,
needs no CSS at all. Because Oxygen emits fully resolved DTCG packs, any DTCG tool can be added later as a thin emitter
without the resolver. **G1 becomes right** when web products dominate and want Terrazzo's CSS, Tailwind or
vanilla-extract plugins; **G3 becomes right** when a mobile product needs built-in Android or Swift outputs.

### 3.4 The one CLI and the one bootstrap

`python -I tools/oxygen.py <command>` inside Oxygen. Every command a workflow runs is tested as a process that must exit
non-zero on failure (ScrapeX/CLAUDE.md:103-104).

| Command | Does | Refuses (non-zero exit) |
|---|---|---|
| `read-upstream <system> [--ref <40-hex>]` | fetches the pinned files and rewrites `systems/<id>/upstream/` | a ref that is not a full SHA ("a branch or tag moves", ScrapeX/tools/checkout_supabase_pin.py:73-75); a cache left at another commit (:80-88) |
| `derive <system>` | evaluates the ported formulas per theme | an input a theme omits that has no `:root` fallback; a formula line without its citation |
| `build [--check]` | writes `dist/`; with `--check`, regenerates in memory and compares | any difference; a lost README marker (ScrapeX/tools/sync_design_assets.py:212-220) |
| `check` | every guard of section 7 locally, exactly as CI runs them | any guard red |
| `intent --kind patch\|minor\|major --summary ...` | writes `ledger/entries/<slug>.json`, sets `ledger/version.json` to `main`'s version bumped by the kind, re-renders `CHANGELOG.md` | a kind lower than the kind computed from the `dist/api.json` diff against `main` |
| `scaffold role\|gap\|mandate\|pattern\|system\|output` | creates the entry with every required field empty and marked | (fields stay red until filled) |
| `impact` | lists, per output, every generated name whose body changed; with the reader identity, per consumer, which of those names its sources use | — |
| `find <words>` | searches roles, patterns and registers at a pin | — |
| `feedback` | files an `oxygen-feedback` issue, or writes to `~/.claude/oxygen-inbox/` when GitHub is unreachable | — |
| `triage` | prints open `oxygen-feedback` issues and inbox items as one table for the owner | — |
| `onboard <product>` | prints the declaration skeleton, the bootstrap, the CI job snippet and the profile template a session adds to a new product in that product's own PR (the bot never writes a product's `.github/`) | a declaration that fails its schema |
| `release --dry-run` / `propagate --dry-run` | prints what the release or the bot would do | a pending departure; a version already tagged |
| `break-guards` | breaks each guard on purpose and names the test that caught it, or "THE GUARD IS BLIND" | a blind guard (mbi-skills/tools/break_guards.py:1-52) |

The **bootstrap** `tools/oxygen/oxygen_pin.py` in each product (standard library only, so a C# repository needs no
package install) has four commands: `fetch` (the pinned Oxygen into `~/.cache/oxygen/<sha12>`, outside every
repository, ScrapeX/tools/checkout_supabase_pin.py:52-55), `check --offline|--online`, `sync --to <tag>` and
`pin --tag|--sha`. Everything else a session needs runs from Oxygen's own CLI at the pin, so the code copied into
products stays four commands long.

### 3.5 Colour and contrast arithmetic, each with its reference

- OKLCH to sRGB: Ottosson's OKLab, "available in public domain ... also available under an MIT licensee"
  (https://bottosson.github.io/posts/oklab/); CSS Color 4, a "W3C Candidate Recommendation Draft, 23 November 2026", carries
  "§ 19 Sample code for Color Conversions" under W3C's "permissive document license rules" (https://www.w3.org/TR/css-color-4/).
  Oxygen implements the reference's method B-001 (clip, round half up, composite from unrounded channels) once, in
  `tools/oxygen/color.py`, and golden-tests it against the reference's computed hexes.
- Contrast: "(L1 + 0.05) / (L2 + 0.05)" with the sRGB linearisation of WCAG 2.2, a "W3C Recommendation 12 December 2024"
  (https://www.w3.org/TR/WCAG22/, facts-runtime §5.1); thresholds SC 1.4.3 (4.5:1 text, 3:1 large) and SC 1.4.11 (3:1 non-text).
- Rounding: CSS rounds half away from zero and Python ties to even, measured on real literals
  (ScrapeX/tools/read_supabase_tokens.py:153-198). B-001's "round half up" agrees for positive channels.

## 4. How projects read Oxygen and receive updates

The mechanism is facts-distribution's option 1.4b, automated end to end: a pin, committed generated files, a drift
check, and a release bot that opens one pull request per product.

### 4.1 What a product holds

| File | Holds | Who writes it |
|---|---|---|
| `oxygen.json` (path chosen by the product) | the pin (tag + full SHA), the outputs it takes and where they go, its platform, what `follow` follows, the systems/themes/palettes it offers, its switchable families | the product's session; the bot only moves the pin |
| generated files (stable names) | Oxygen's output bodies with a product-side header | `oxygen_pin.py sync` only |
| `tools/oxygen/oxygen_pin.py` | the bootstrap, itself a generated output | `oxygen_pin.py sync` only |
| `.claude/oxygen-profile.md` | what a session needs that is not machine-readable: where the runtime engine lives, how to run the checks, the product's barred sources; it points at `oxygen.json` for every machine fact | the product's session (Xadd-in needs a `.gitignore` exception: Xadd-in/.gitignore:367-368) |

Example declaration for Xadd-in (illustrative; the paths are that session's choice):

```json
{ "oxygen":  { "tag": "v0.1.0", "commit": "<40 hex>" },
  "platform": "winforms-net48",
  "outputs": [
    { "from": "csharp/OxygenTokens.g.cs",          "to": "mbiXaddin/Core/UI/DesignSystem/Generated/OxygenTokens.g.cs" },
    { "from": "csharp/OxygenTokens.WinForms.g.cs", "to": "mbiXaddin/Core/UI/DesignSystem/Generated/OxygenTokens.WinForms.g.cs" },
    { "from": "contract/preference.vectors.json",  "to": "tests/UI.Tests/DesignSystem/preference.vectors.json" },
    { "from": "tools/oxygen_pin.py",               "to": "tools/oxygen/oxygen_pin.py" } ],
  "follow": "office",
  "offers": { "systems": ["supabase"], "themes": { "supabase": ["light", "dark"] } },
  "switchable": { "live": ["color", "radius", "motion"], "nextOpen": ["type.size", "space", "control.height"] } }
```

**Stable names are what keeps updates out of hand-written files.** The add-in's legacy project lists every source file
explicitly (166 `<Compile Include>` entries, e.g. Xadd-in/mbiXaddin/mbiXaddin.csproj:318), so a generated file is added
to the project once and never renamed; an Oxygen update then touches only generated files, and the bot never edits a
project file. Generated C# is pure data, so the net8 tests can file-link it exactly as they already link pure sources
(Xadd-in/tests/UI.Tests/UI.Tests.csproj:43-58).

### 4.2 Anatomy of a generated file

```
// GENERATED by Oxygen. Do not edit: run tools/oxygen/oxygen_pin.py sync.
// oxygen: v0.1.0 · commit 0123456789abcdef0123456789abcdef01234567 · output csharp/OxygenTokens.g.cs
// body-sha256: <hash of the body below, after CRLF -> LF>
// ---- body ----
namespace Oxygen.Tokens { ... }
```

- **Oxygen's own `dist/` holds the body under a header without a version**, because a version is known only at release;
  the product-side header adds version, commit and hash at `sync`. So Oxygen never needs a bot commit to stamp a version.
- **Line endings.** Both products store LF and check out CRLF on Windows (`* text=auto`: Xadd-in/.gitattributes:4;
  ScrapeX/.gitattributes:3), so every hash and every comparison normalises CRLF to LF first (ScrapeX/CLAUDE.md:165-166).
  A BOM added by an editor is a hand edit and fails.
- **Self-verifying.** The body hash in the header lets a product detect a hand edit with no network and no credential.

### 4.3 Two checks in each product

| Check | Runs | Needs | Proves |
|---|---|---|---|
| `oxygen_pin.py check --offline` | in the product's ordinary test job, every push and PR | nothing | every declared output exists; each header names the pinned tag and commit; each body hashes to its header; the pin is a full 40-hex SHA; the declaration validates against the schema shipped with the pin and against `families.json` |
| `oxygen_pin.py check --online` | a separate job, every push and PR from the repository itself | the reader identity (section 4.6) | the tag points at the pinned commit; every body equals Oxygen's `dist/` at that commit byte for byte; the bootstrap equals Oxygen's copy; **the pin is a released tag**, so a product cannot merge on an unreleased Oxygen commit |
| product-language tests | the product's own suite | nothing | its normaliser passes every preference vector; its picker lists exactly the complete packs its declaration offers |

A missing secret fails the online job with the name of the secret to create, as ScrapeX's workflows already do
(ScrapeX/.github/workflows/publish-docs.yml:208-217, facts-distribution L11). For Xadd-in the online job can run on the
same `windows-2022` image, which ships Python 3.12.10 and Git 2.56.1, with no package install (Xadd-in/.github/workflows/ci.yml:35).
For public ScrapeX, pull requests from forks run the offline check only: "With the exception of GITHUB_TOKEN, secrets
are not passed to the runner when a workflow is triggered from a forked repository", and "Secrets are not available to
workflows triggered by Dependabot events" (https://docs.github.com/en/actions/how-tos/write-workflows/choose-what-workflows-do/use-secrets).

### 4.4 Receiving updates: the release opens a pull request in every product

1. **The version is decided in the pull request, by the tool.** `oxygen.py intent` writes `ledger/version.json` as `main`'s
   version bumped by the kind, and CI holds it to at least the kind computed from the API diff. Two open PRs that both bump
   collide on that one file, so the second cannot merge until a session rebases it and re-runs `intent`; a rebase that
   drops the bump turns CI red. No bot ever commits to `main`, and the author never types a number (ScrapeX's rule: the
   owner "approves each bump, not its number", ScrapeX/CLAUDE.md:72-75).
2. **Tag only what passed.** `release.yml` runs on `workflow_run` after CI concludes green on `main`; if the tag named by
   `ledger/version.json` does not exist, it tags that exact SHA and creates the release with
   `gh release create --verify-tag --notes-file`, the notes being that version's rendered section. What to tag is never a
   choice (ScrapeX's chain: "IT TAGS WHAT PASSED, NOT WHAT IS NEWEST", ScrapeX/.github/workflows/tag-the-release.yml:8-12, :21-25).
3. **Propagate in the same workflow.** A tag pushed with `GITHUB_TOKEN` starts no other workflow, so propagation is a
   later job of the same run, or an explicit dispatch whose start is then verified (ScrapeX/.github/workflows/tag-the-release.yml:14-19, :136-160).
4. **Per product, from `consumers/registry.json`:** mint a one-hour token for that repository only
   (actions/create-github-app-token; "The installation access token will expire after 1 hour", facts-distribution E30);
   check out the product; read its `oxygen.json`; run the NEW release's bootstrap `sync --to vX.Y.Z`; commit to
   `oxygen/vX.Y.Z`; push; `gh pr create -R <owner>/<product> -l oxygen -F body.md`.
5. **The body is computed from the product's own pin, not from the last release:** the changelog range from its
   current version to the new one; the API diff restricted to the generated names its sources actually use; the contrast
   table of the packs it offers; every deprecated name it still uses with the removal version; and one line on how to say
   "not now" (close the PR; the next release carries everything since the pin).
6. **Rails.** One major version per PR (a product two majors behind gets two PRs, reviewed in order); one concurrency group
   per product (as Xadd-in's delivery lanes do, Xadd-in/.github/workflows/publish-data-assets.yml:40-42); re-running a
   version updates the same branch; a product already at the version is skipped and older open bot PRs are closed as
   superseded; text from PR bodies reaches scripts only through environment variables (ScrapeX/.github/workflows/version-intent.yml:48-54);
   manual dispatch defaults to dry run (ScrapeX/.github/workflows/tag-the-release.yml:130-133); generated files never go
   under a product's `.github/`, so the bot never needs workflow permission (facts-distribution §2.1).
7. **Loud, not silent.** After opening the PR the job checks that it exists and that the product's CI started; otherwise
   it fails with what to do by hand, the pattern ScrapeX uses for its dispatched release (ScrapeX/.github/workflows/tag-the-release.yml:136-160).
8. **The owner merges.** Nothing auto-merges.

### 4.5 What a session in a product reads

The whole Oxygen tree at the product's pin, in the cache (`~/.cache/oxygen/<sha12>`), exactly as sessions read Supabase at
its pin today (memory/xaddin-design-system-supabase.md:20). A local Oxygen clone at another version never counts. The
cache lives outside every repository "so a checkout can never be committed by accident" (ScrapeX/tools/checkout_supabase_pin.py:52-55).
On this PC a sandboxed shell's writes outside the working folder may be virtualised (memory/sandboxed-shell-writes.md:11):
harmless for a cache the same session reads back, but anything another program must see is done from the real Terminal.

### 4.6 Identities, and what only the owner can create

| Identity | Holds | Lives in | Reach |
|---|---|---|---|
| Reader | Contents: read on Oxygen | each product's secrets | lets the online check and sessions' CI fetch Oxygen; cannot write anything |
| Writer (update bot) | Contents: write, Pull requests: write on the products | Oxygen's secrets only | one-hour tokens, one repository at a time |
| First step (allowed) | a fine-grained PAT with Contents: read on Oxygen, as the reader | each product's secrets | the pattern the owner already runs (`PUBLIC_SITE_TOKEN`, `DELIVERY_REPO_TOKEN`, facts-distribution L11) |

Two apps rather than one, so that a reader key leaked from one product cannot mint tokens that write to another
(facts-distribution §5.1 item 4). Creating an app, a token or a secret is an account and security setting: **the owner does
it himself**, from his own browser; a session only states which permission and which repository. Until the writer exists,
`propagate` runs in dry run and the release job prints the PRs it would have opened.

## 5. How Oxygen grows from project work

### 5.1 Three homes, three kinds of knowledge

| Home | Holds | Rule it rests on |
|---|---|---|
| **mbi-skills** | the METHOD: a shared skill, `oxygen`, that a session follows to look up, contribute, re-pin and report | "mbi-skills ... holds methods while Oxygen holds references" (memory/oxygen-design-hub.md:20); every skill lives in mbi-skills (memory/all-skills-in-mbi-skills.md:11) |
| **Oxygen** | the REFERENCES: roles, systems, packs, patterns, sources, gaps, mandates, departures, decisions | the owner's direction (memory/oxygen-design-hub.md:11-14) |
| **each product** | its FACTS: `oxygen.json` (machine) and `.claude/oxygen-profile.md` (what a session needs beyond it), plus product-only departures in its own record | "Project-specific knowledge goes in that project's `.claude/<skill>-profile.md`" (mbi-skills/README.md:41-44) |

The `oxygen` skill does not restate the design method. **What** the user sees is decided by `design-the-experience`
(mbi-skills PR #12, unmerged), whose reference map classes every element S/T/M/R/G/N and whose gaps and departures are
shown to the owner as pictures before anything is built (mbi-skills/.claude/worktrees/design-the-experience/skills/design-the-experience/SKILL.md:30-62, :80-114).
**Where** the answer lives, and how it reaches every product, is the `oxygen` skill's job. They stay two skills because
they change for different reasons (the DRY test the owner uses: "Merge two things only if they hold the same knowledge
and would change for the same reason", ScrapeX/CLAUDE.md:26-28).

### 5.2 The loop, end to end, as one session runs it

| Step | The session does | Automated by | Refused when |
|---|---|---|---|
| 0. Start | `python -I tools/oxygen/oxygen_pin.py check --offline` | the bootstrap | a generated file was edited, a header names another pin, the declaration is invalid |
| 1. Look | `oxygen_pin.py fetch`, then `python -I ~/.cache/oxygen/<sha12>/tools/oxygen.py find "<need>"`, at the product's pin only | the CLI | the cache is at another commit, or dirty (ScrapeX/tools/checkout_supabase_pin.py:80-88) |
| 2. Hit | consume the roles; never a raw value, never a system id | the product's literal guard (the reference's §7.11, out/design-reference-drafts/XADDIN-DESIGN-REFERENCE.md:1624-1653) | a view gains a literal |
| 2'. Miss | classify the need: **role**, **value gap**, **pattern**, **platform output**, **platform map** | — | — |
| 3. Design | follow `design-the-experience`: Supabase at its pin first; where it is silent, the best open-source reference with source, licence and reason (memory/xaddin-design-system-supabase.md:13); the owner chooses from pictures | — | — |
| 4. Portability | "would it read the same in any repository?" (mbi-skills/README.md:46-55). Yes: Oxygen. No: the product's own record | — | — |
| 5. Record in Oxygen, in the same piece of work | in the local Oxygen clone: `git worktree add` a branch `from/<product>/<need>`; `oxygen.py scaffold <kind>`; fill source, licence as read with where it was read, reason; `oxygen.py build`, `check`, `intent --kind <k>`; check the git identity (never write it: memory/git-identity-this-machine.md); commit; push; `gh pr create` from the template, label `from-project`, linking the product PR, with `GH_TOKEN` scoped to the repository owner per process (ScrapeX/CLAUDE.md:159-163) | scaffold, build, check, intent, impact, the PR body | a field without a source; a licence without where it was read; a kind lower than computed; any guard red |
| 6. Use it at once, safely | in the product: `oxygen_pin.py pin --sha <Oxygen PR head>` then `sync`; the product PR shows the real generated diff | the bootstrap | the product's online check stays RED ("pin is not a released tag") by design, so it cannot merge |
| 7. Release | the owner merges the Oxygen PR; the release tags it and the bot opens a PR in every product; in the originating product PR the session runs `pin --tag vX.Y.Z` and `sync`, and the check turns green | release + propagate | the bot's PR to the originating product finds it already at the version and closes as superseded |
| 8. Cannot now | an owner decision is needed, or the work is out of scope: `oxygen.py feedback` files an `oxygen-feedback` issue (search first; comment on a duplicate; reopen a closed one), or writes `~/.claude/oxygen-inbox/` offline; one line to the owner; carry on | the CLI | — |
| 9. The skill was wrong | record it with `skill-feedback` (global rule, ~/.claude/CLAUDE.md) and carry on | — | — |

This differs from `skill-feedback` on purpose: a recording session there never edits a shared skill
(mbi-skills/.claude/worktrees/feedback-loop/skills/skill-feedback/SKILL.md:67-73), because a skill is live the moment its
file changes behind the junction (mbi-skills/README.md:23-26). An Oxygen change is live nowhere until the owner merges it
and a product re-pins to a released tag, so the session that meets the need may write it (facts-distribution §4).

### 5.3 What the shared skill holds

`mbi-skills/skills/oxygen/SKILL.md` (method only) and `profile-template.md` beside it. Sketch:

```
---
name: oxygen
description: How a project reads Oxygen, the shared design reference, and how it grows it. Use before typing any
  colour, size, duration, font or theme value; whenever a token, theme, pattern or the source behind a design
  decision is needed; when Oxygen lacks something; and when an Oxygen update pull request arrives.
---
# Reading and growing Oxygen
## The pin is the only Oxygen          (cache at the product's pin; a clone at another version never counts)
## Look before you add                 (find; consume roles; never raw values; never system ids)
## When Oxygen lacks it                (design with design-the-experience; portability test; record in the same work)
## Recording it                        (worktree branch; scaffold; source + licence as read + reason; build; check; intent; PR)
## Using it before it is released      (pin the PR head; the red check is the lock; re-pin to the tag)
## When it cannot be done now          (oxygen-feedback issue or inbox; carry on)
## An update pull request              (read the body; run the product's suite; the owner merges)
## What this skill never does          (merge; re-pin an upstream; admit a system; rule a departure; edit a generated file)
```

Its profile template, numbered so the skills sweep can compare headings (the PR #8 convention, facts-precedents §3.3):
`1. The pin and the declaration file` · `2. Platform, outputs and where they land` · `3. The runtime engine and the switch`
· `4. The native boundary and barred sources` · `5. How this project's Oxygen checks run` · `6. Where needs are recorded`.
A section that does not apply stays and says "None" with the reason.

**Honest dependency.** mbi-skills' loop and templates are unmerged PRs and the junction is off on purpose
(memory/junction-off-until-issue-3.md; facts-precedents §3, X14). Until the owner restores it, a product session reads the
skill by path from the mbi-skills clone, as the skills session already reads skill-steward (memory/skills-session-role.md:16).
The skill is written to pass `main`'s guards on its own: no BOM, name equals directory, no `file:line`, no machine path
(mbi-skills/tests/test_skills.py:21-49, :79-96; facts-precedents §3.1).

### 5.4 What the owner reviews on an Oxygen pull request

The template asks, and CI posts the parts a machine can compute (marked CI):

| Field | Question |
|---|---|
| Need | which product and PR needed it, and what Oxygen lacked |
| Native-first translation | which native control on each platform, and which roles make it look right |
| Source | `repo/path@sha:line` or an official URL with the quoted snippet, for every value and rule |
| Licence and reason | the licence as the source writes it, where it was read, and why this source (gap rule) |
| Portability | would it read the same in any project; project facts left in the project |
| Version impact (CI) | the computed kind and the declared kind |
| Product impact (CI) | per product, which generated names change and whether its sources use them |
| Contrast (CI) | for every changed pack: each pair, its ratio, its threshold or ruled floor, and a swatch sheet |
| Owner decision needed? | admission of a system, a mandate, a departure ruling: each becomes a `decisions/` file quoting him |

On a personal account this review is a process, not a lock: code owners and required reviewers on private repositories
come with GitHub Pro (facts-distribution E46), and the owner's plan was not checked.

### 5.5 Triage without a steward

Oxygen has no roadmap of its own, so no session stewards it full time. The `oxygen-feedback` queue drains two ways: the
next product session that meets the same need takes it (step 1 finds the open issue), and a triage the owner starts when
he wants one: `oxygen.py triage` prints open issues and inbox items as one table, which is put to him "before writing
anything" (mbi-skills/.claude/worktrees/feedback-loop/.claude/skills/skill-steward/SKILL.md:104-105).

## 6. Governance

### 6.1 One governing source per part

- `sources/precedence.json` names, for every part (a token family, a pattern, a platform rule) and for every system, the
  ONE source that governs it. A guard fails a part with none or two.
- **Within a system, the system governs what it covers**; where it is silent, the gap source governs (WCAG 2.2 for contrast
  floors; Microsoft's documentation for WinForms native behaviour). This makes #1040 rule 1 a per-system rule
  (facts-precedents V5).
- **Bars belong to products.** ScrapeX bars "Carbon, Material 3, Polaris, Atlassian, GOV.UK and Office" from governing what
  Supabase covers (ScrapeX/docs/DESIGN-SYSTEM-SOURCES.md:260), while Xadd-in follows Office's theme for its scheme. Both are
  right for their product, so bars live in each product's profile, never in Oxygen's core (memory/all-skills-in-mbi-skills.md:20).
  On Xadd-in, Office's theme chooses the SCHEME only, never a system's values (facts-precedents V8).

### 6.2 The registers

| Register | One row says | Its guard |
|---|---|---|
| `sources/register.json` | id, URL or `repo@sha`, licence exactly as the source writes it, the file or page it was read from, date read, what it governs | no licence without its location; a licence marked ambiguous lists every candidate (ScrapeX/design/supabase.NOTICE.txt:71-84) |
| `sources/gaps.json` | the part; the evidence the system is silent (what was searched, at which pin); the chosen source; licence; reason; status `adopted` or `studied, not adopted` | every fill names a row; every row is used or marked studied |
| `sources/mandates.json` | request, reason, source, scope, the decision file | every mandate names a decision |
| `systems/<id>/departures.json` | pack, pair, measured ratio, floor, the owner's ruling, date | a pending row blocks the release; a row never transfers to another system or theme |
| `decisions/*.json` | the owner's words quoted (Arabic as written), where (issue or comment URL), what it changes, what it supersedes | every admitted system, mandate and ruled departure points to one |

### 6.3 Admission: the one thing automation must never make easy

Automation makes adding a system cheap, which is exactly why a system needs an owner decision to exist: a
`systems/<id>/` folder without an admitting `decisions/` file fails CI, and only a merge by the owner adds that file. The
same holds for hybrids and palettes. This is how the machinery respects the owner's rulings (section 10) instead of
routing around them.

### 6.4 Versioning

- **Public API** (facts-distribution §3.1, extended): role ids and types; family switch classes; pack, system, theme and
  palette ids; the generated names on each platform; the preference record schema and its vectors; the consumer
  declaration schema; the bootstrap's command line.
- **Computed, not guessed.** `dist/api.json` is diffed against `main`: a removed or renamed public name, or a changed type,
  is MAJOR; an addition, a deliberate value change within a role, or a deprecation is MINOR; a value restored to its cited
  source, or byte-identical tooling, is PATCH. CI fails when the declared kind is lower than the computed one. The number
  is written by `oxygen.py intent` from `main`'s version, never typed by the author (ScrapeX's lesson: "He approves each
  bump, not its number", ScrapeX/CLAUDE.md:72-75); a collision on `ledger/version.json` forces a re-run after a rebase.
- **0.y.z while Xadd-in is the only consumer; 1.0.0 when a second product pins Oxygen**, as the owner decides (facts-distribution §3.1).

### 6.5 Deprecation and removal

| What | Step 1 (MINOR) | Step 2 (outputs) | Step 3 (MAJOR, at least one minor later) |
|---|---|---|---|
| A token or role | `"$deprecated": "Use color.x; removal in 2.0.0"` (the DTCG string form, facts-distribution E38) | C# `[Obsolete("...")]`, warning CS0618 on every use (https://learn.microsoft.com/en-us/dotnet/api/system.obsoleteattribute, E53); CSS keeps the variable aliased with a comment; the update PR lists each use in that product | the member and the variable disappear; the compiler forces the change |
| A theme, system or palette | manifest `status: deprecated`, `replacement`, `removal` | products keep loading it for users who chose it and hide it from new choices | its id becomes an alias of the replacement or of the default; the product shows a card that says so and carries the one control that switches (memory/automate-the-obvious.md:13) |

### 6.6 Upstream pins move only on purpose

`upstream-watch.yml` runs on a schedule, reads each upstream's default branch read-only, and keeps ONE issue per system
up to date with how far the pin is behind and which pinned files changed. It never opens a re-pin PR: under #1040 "The
basis moves only by a deliberate re-pin, never by following master" (ScrapeX/docs/DESIGN-SYSTEM-SOURCES.md:20). When the owner asks for a
re-pin, `oxygen.py read-upstream --ref <40-hex>` rewrites the fixture, the PR shows every value that moved, and every
departure resting on the old rule is re-opened, as the design skill requires ("When the pin moves ... every departure that
rested on the old rule is re-opened and shown again", mbi-skills/.claude/worktrees/design-the-experience/skills/design-the-experience/SKILL.md:61-62).

## 7. Tests

Every guard below has a floor (an empty glob or an empty parse fails: "A GUARD THAT CAN BE EMPTIED WITHOUT ANYONE NOTICING
IS THE DEFECT", mbi-skills/tests/test_skills.py:21-31), and every guard is proved able to fail by `break-guards` (7.7).
Parametrised tests read their cases from the source files, never from a third hand-written list
(ScrapeX/tests/test_the_appearance_registry_agrees_across_both_surfaces.py:31-33, facts-precedents U10).

### 7.1 Token values against their sources

| Test | Proves | Precedent |
|---|---|---|
| `test_the_upstream_fixture_is_what_the_pin_says` (online job; weekly and whenever the reader changes) | the stored raw declarations equal the upstream files at the manifest's SHA | `read_supabase_tokens.py --check` refuses any ref but the pin (ScrapeX/tools/read_supabase_tokens.py:413-421) |
| `test_the_derivation_reruns_offline` | the packs regenerate byte for byte from the fixture with no network | raw declarations stored "so CI can re-derive offline" (ScrapeX/tools/read_supabase_tokens.py:26-31) |
| `test_the_derivation_reproduces_the_reference` | every derived role, light and dark, equals the design reference's computed hex (facts B-009 to B-028, B-M1-001, B-M1-002), by method B-001 | the reference's verified facts (`facts_query.py --group foundations --facet color`: 71 facts) |
| `test_every_pack_value_says_where_it_came_from` | provenance kind is `published`, `derived`, `gap` or `mandate`; a derived value names its formula's line at the pin; a gap or mandate names its register row | PUBLISHED / derived markers (ScrapeX/design/tokens.css:102-109) |
| `test_the_map_fills_every_role_exactly_once` and `test_every_upstream_name_in_the_map_exists_at_the_pin` | no role unmapped, none mapped twice, no mapping to a name the pin lacks | — |
| `test_one_pin_everywhere` | the manifest's SHA equals the NOTICE's `Commit` line and the fixture's header | the pin is read from the NOTICE "so the NOTICE and the fixture cannot disagree" (ScrapeX/tools/read_supabase_tokens.py:18-20, :129-134) |
| `test_the_notice_lists_exactly_the_files_the_reader_reads` | attribution covers every file read | "a test holds the two lists equal" (ScrapeX/design/supabase.NOTICE.txt:38-39) |

Named edge cases, one test each, all already measured at the pin: lightness above 1 clamps to white in light (B-012 to
B-014); on-colour ink slightly outside sRGB is clipped (B-028); translucent roles composite over each declared backdrop
from unrounded channels, where rounding first moves 19 composites by one unit (B-001); an input a theme omits falls back
to `:root` (B-M1-002, classic-dark's `--field-alpha`); `:root` does not equal dark (B-006); `--warning-default` is commented
out in light (B-039); `--color-brand` is not `--primary` (B-044). Facts cited from facts-standards §3.5 and §4.5.

### 7.2 Contrast for every pack and every mode

| Test | Proves | Precedent |
|---|---|---|
| `test_every_pack_meets_its_pairs` | for every pack in `dist/registry.json` (every system x theme x palette) and every pair the contract declares: text >= 4.5:1 (large text 3:1), non-text >= 3:1, or a ruled floor; translucent fills are composited over every backdrop they are drawn on and the WORST is asserted | ScrapeX's gate: 19 text pairs, 13 non-text pairs with floors, "a translucent fill is held to the backdrop it reads worst on" (ScrapeX/tests/test_panel_dom.py:1322-1329, :1464-1550) |
| `test_the_contrast_parametrisation_found_every_pack` | the parse found at least the registry's count and the default pack id | the guard asserts the parse found the baseline id (ScrapeX/tests/test_panel_dom.py:1358-1395) |
| `test_a_departure_is_ruled_and_still_needed` | every floor names a ruling; a pair that now passes its threshold fails until its departure row is deleted, so a fixed failure cannot come back | "The_frozen_list_only_shrinks" (out/design-reference-drafts/XADDIN-DESIGN-REFERENCE.md:1644) |
| `test_no_departure_crosses_a_system_or_theme` | a new system never inherits Supabase's departures | facts-runtime §5.2 |
| `test_a_pending_departure_blocks_the_release` | `release --dry-run` refuses while any row lacks a ruling | — |
| `test_the_focus_ring_is_visible_in_every_pack` | the ring role against every backdrop it meets, at 3:1 or a ruled floor; Supabase's light ring measures 1.47:1 (XADDIN-DESIGN-REFERENCE.md §8.3, facts-runtime §5.2) | ScrapeX's `focus` floor of 1.466 light, ruled by the owner (ScrapeX/tests/test_panel_dom.py:1504-1530) |
| `test_the_windows_contrast_map_uses_only_system_colours` | every role maps to a `SystemColors` name and nothing carries alpha | the reference's D8 option A (XADDIN-DESIGN-REFERENCE.md:2168) |

Modes are covered because themes ARE packs: adding classic-dark adds its whole pair matrix the day its pack exists. The
cost is honest: every pack multiplies the matrix, as R-85 measured ("168 executions over 8 states against 21 over 2",
ScrapeX/docs/archive/RULINGS.md:3810); it is paid by CI, not by hand.

### 7.3 Structure guards

| Guard | Fails when |
|---|---|
| `test_every_file_matches_its_schema` | any Oxygen file breaks its schema; any pack, fill or resolver breaks the vendored DTCG schema |
| `test_every_pack_fills_every_required_role` | a pack lacks a role (no fallback, ever: P4) |
| `test_a_palette_may_change_nothing_but_colour` | a palette touches a non-colour family; its list of forbidden families carries a reason per family, as ScrapeX's does (ScrapeX/tests/test_a_palette_may_change_nothing_but_colour.py:48-63) |
| `test_a_hybrid_takes_each_family_from_one_admitted_system` | a family has no source or two |
| `test_pinned_values_are_identical_in_every_pack` | any pack moves a pinned value |
| `test_every_system_has_an_admitting_decision` | a system, hybrid or palette exists without its `decisions/` file (6.3) |
| `test_one_governing_source_per_part_per_system` | a part has none or two |
| `test_every_licence_says_where_it_was_read` | a licence field has no location, or an ambiguous one lists a single candidate |
| `test_no_product_name_or_path_in_portable_files` | a product's name or path appears outside `consumers/registry.json`; the names are READ from the registry, so onboarding a product extends the guard |
| `test_no_path_from_one_machine` | `C:\Users\`, `/home/`, `/Users/` in any file (facts-precedents X7) |
| `test_dist_is_current` and `test_every_generated_file_says_it_is_one` | `build --check` differs; a generated body lacks its header (ScrapeX/tests/test_design_system.py:21-83) |
| `test_dist_has_no_bom_and_only_lf` | a BOM or a CR in `dist/` |
| `test_ids_are_unique_and_aliases_resolve` | an id defined in two places (facts-precedents X6); an alias to a dead id; an alias cycle |
| `test_labels_carry_no_trademark` | a manifest's trademark word appears in a label key or default label (#740, ScrapeX/design/appearance.js:34-41) |
| `test_no_dtcg_feature_outside_oxygens_subset` | `$extends` or a JSON Pointer `$ref` appears (bounds the risk of option G2) |
| `test_every_api_change_has_a_ledger_entry` and `test_the_version_moved_by_at_least_the_computed_kind` | the API diff against `main` is non-empty with no entry; the entry's kind is too low; `ledger/version.json` is not `main`'s version bumped by that kind (the rebase that silently drops a bump) |
| `test_the_changelog_is_the_ledger_rendered` | `CHANGELOG.md` differs from its rendering (ScrapeX/CHANGELOG.md:3-5) |
| `test_the_required_jobs_keep_their_teeth` | a required job gains `if: false`, `continue-on-error`, or a check step gains `\|\| true`; ScrapeX measured that each of these "left every test that reads a workflow green" (ScrapeX/tests/test_the_four_required_jobs_keep_their_teeth.py:1-20) |
| `test_untrusted_text_never_reaches_a_shell` | a workflow splices `github.event.*.body` or `.title` into `run:` (ScrapeX/.github/workflows/version-intent.yml:48-54) |

### 7.4 Generated outputs and the platforms

- **C#.** The data file compiles in a `netstandard2.0` library with an explicit `LangVersion` 7.3 (".NET Standard 2.0 C# 7.3"
  and ".NET Framework all C# 7.3" in Microsoft's table) and in a net8 xunit project, so it compiles where the add-in does
  and where its tests do. Snapshot per output; member names follow `contract/names.json`; every deprecated member carries
  `[Obsolete]`; a round-trip test parses the generated ARGB constants and compares them with the pack hexes.
- **Resolver and packs.** The resolver validates against the official schema with one context per pack; the packs pass the
  optional `tz check` job as an independent oracle (whether `tz check` reads a resolver document too is unverified).
- **Bootstrap, as a process** (ScrapeX/CLAUDE.md:103-104): exits non-zero on a stale body, an edited body with its old hash,
  a header naming another pin, a short SHA, a tag that does not point at the SHA, an unreleased SHA, a missing secret, a dirty
  cache, a cache at another commit, a declaration that promises an impossible switch class; exits zero on a correct file
  checked out with CRLF (ScrapeX/CLAUDE.md:165-166).

### 7.5 Cross-product contracts

`contract/preference.vectors.json` is run by Oxygen's reference normaliser and by EVERY product's own normaliser in its
own suite (xunit in Xadd-in's UI.Tests; for ScrapeX later, both its JavaScript client and its Python server). The vectors
cover: unknown system, retired alias, unknown theme, a palette of another system, a newer `version` with unknown fields,
wrong types, `null`, a number id, an empty object, a missing or future `updatedAt`. This is the precedents' lesson in test
form: "a contract test that sends the payload the real client produces, not a payload the test writes by hand"
(facts-precedents §1.6).

### 7.6 The automation itself

- **Propagation, dry run, against two local bare repositories** (a C# product fixture and a web product fixture): branch
  name; only generated files and the pin change; the body's sections; one major per PR; an idempotent re-run; a product
  already at the version is skipped; older bot PRs are closed as superseded (simulated). ScrapeX already tests its pinned
  fetch against a local repository rather than GitHub (ScrapeX/tools/checkout_supabase_pin.py:17-18).
- **Release, dry run:** the tag is exactly what `ledger/version.json` says; pending departures refuse; a SHA whose CI did
  not conclude green is refused; an existing tag is a no-op, not a failure (ScrapeX/.github/workflows/tag-the-release.yml:36-40).
- **upstream-watch:** asserts it touches only its one issue and never calls the pull-request API.

### 7.7 Every guard proves it can fail

`oxygen.py break-guards` runs in CI on a scratch copy: it removes a role from a pack, adds a radius to a palette, edits a
`dist/` body, drops a licence location, inserts a product name into a pattern, lowers a departure floor, adds `if: false`
to a required job, splices a PR body into `run:`, and asserts each named test goes red. "NOTHING — THE GUARD IS BLIND"
fails the job (mbi-skills/tools/break_guards.py:1-52). It refuses to run in a live clone (facts-precedents §3.5).

### 7.8 What Xadd-in tests on its side (v0)

The offline check in the existing test job; the online check job; xunit tests for the vectors; the picker list equals the
registry filtered by the declaration (and no picker with one system); `ThemeService` resolution with Office's `UI Theme`
value absent, 0, 3, 4, 5, 6, 99 and a non-DWORD (facts-runtime §1.6); the contrast override wins over every choice; the
literal guard of the reference's §7.11 so no view bypasses the packs (XADDIN-DESIGN-REFERENCE.md:1639-1646).

## 8. The first version

### 8.1 Oxygen v0.1.0: only what exists today

| In | Why it is in |
|---|---|
| `contract/` with only the roles Xadd-in's custom surfaces use (the reference's lookup table, XADDIN-DESIGN-REFERENCE.md:1598-1619), `families.json` with the WinForms classes, `names.json` for C#, the preference schema and vectors | the first consumer needs exactly these |
| `systems/supabase/` at `86c813ec03e340ffbe4aeb97cd0c5bee7a0ead94`, themes **light and dark** | the pin both products already use (memory/xaddin-design-system-supabase.md:3, :15); Xadd-in follows Office's light or dark and does not use classic-dark (XADDIN-DESIGN-REFERENCE.md:2154) |
| its NOTICE, fixture, derive port, map, fills, departures | P3; the NOTICE practice exists (ScrapeX/design/supabase.NOTICE.txt) |
| registers seeded with the sources v0 actually uses: Supabase, WCAG 2.2, the Microsoft pages behind the WinForms switch classes, the DTCG schemas, OKLab, CSS Color 4 | every value has a source |
| `platforms/windows-contrast.json` | only if the owner confirms D8 (recommended in the reference; not among the decisions recorded so far) |
| `dist/`: two packs, registry, resolver, api, C# data + WinForms adapter, vectors, bootstrap | what Xadd-in consumes |
| tools, tests, `ci.yml`, `release.yml`, `upstream-watch.yml`; `propagate.yml` in dry run | every check from day one; writes behind the owner's credential |
| `decisions/0001` Supabase admitted as the first system; the departure rulings for the two packs | admission and rulings are the owner's |

| Out of v0 | Arrives when |
|---|---|
| CSS output, classic-dark, the system axis in a web engine | ScrapeX joins (8.4) |
| palettes, hybrids, a second system | a product needs one and the owner admits it |
| mobile outputs | the first mobile product |
| run-time delivery of packs | the owner chooses it, after a content hash exists in Xadd-in's asset channel (facts-runtime §7 q7) |
| a live writer bot | the owner creates the writer identity |

### 8.2 Xadd-in as the first consumer (a later Xadd-in session, its own PR, the owner merges)

- `oxygen.json`, the generated files (one-time project entries, stable names), the bootstrap, `.claude/oxygen-profile.md`
  with its `.gitignore` exception (Xadd-in/.gitignore:367-368).
- The runtime the reference already designed, with its hand-written table replaced by Oxygen's generated packs: a
  `ThemeService` holding the current pack; `DialogTheme` keeps only WinForms work; `ViewerTheme` goes; `EtlStyles` builds
  its CSS from the current pack (option A of D1, XADDIN-DESIGN-REFERENCE.md:1676, sized there at "DialogTheme has 221
  references in 7 files, ViewerTheme 102 in 1, EtlStyles 236 in 5"). This refactor is required for D7 (follow Office) in any case.
- The literal guard, so the packs are the only colour source in views (XADDIN-DESIGN-REFERENCE.md:1624-1653).
- The offline check in the test job, the online check as its own job, the vectors in xunit.
- **No visible system switch** (one system: facts-precedents X4). "Follow Office" is the default; whether Light and Dark are
  offered as overrides is the owner's choice (facts-runtime §7 q3). If an override is offered, the record is stored as JSON
  under the add-in's roaming root, which survives ClickOnce version isolation (facts-runtime §1.5).

### 8.3 Order of work, and who does each step

| # | Step | Who |
|---|---|---|
| 1 | Approve or change this proposal; rule on the decisions of section 10 that v0 needs (only D-F, the contrast floor, blocks the first tag) | the owner |
| 2 | Create the Oxygen repository (memory: not before he approves, memory/oxygen-design-hub.md:20) | the owner, or a session on his explicit word |
| 3 | Skeleton, schemas, structure guards and `break-guards` first, so every later step lands under guards | a session in Oxygen |
| 4 | Reader, fixture, derive, goldens | same |
| 5 | Contract, map, packs, contrast gate; departure rows put to the owner as pictures; his rulings recorded | same, then the owner |
| 6 | C# emitter, compile tests, bootstrap, vectors | same |
| 7 | Ledger, computed bump, release (dry run, then live on the first green `main`) | same |
| 8 | The `oxygen` skill and its profile template, as an mbi-skills PR | the skills session |
| 9 | The reader secret in Xadd-in; later the writer identity in Oxygen | the owner |
| 10 | Xadd-in's adoption PR | a session in Xadd-in |
| 11 | Propagation live | automatic, once step 9's writer exists |

### 8.4 ScrapeX, later, in its own session

Preconditions, none of which this proposal settles: the owner's rulings of section 10; the `deviceColors` defect fixed
with the preference vectors (facts-precedents §1.6 and §7 q1); #1055's four cards (decided 2026-10-31, unbuilt) built
once, as Oxygen's theme axis, rather than in ScrapeX first and again in Oxygen (facts-precedents V11).

Then: Oxygen gains the CSS output and the classic-dark pack through the loop (MINOR releases); ScrapeX's `tokens.css` theme
blocks become generated output, so the hand-kept duplicate dark block (ScrapeX/design/tokens.css:628-642) becomes generator
output; `appearance.js` reads its registry from Oxygen's; ScrapeX's own sync tool keeps copying into `extension/` and
`scrapex/webui/static/` as it does today (ScrapeX/tools/sync_design_assets.py:23-148); the update PR shows the 19 one-unit
composite differences of B-001 for the owner to accept or reject; `v1.0.0` is cut if he chooses. ScrapeX is public, so its
generated values are public, as they already are (facts-distribution L20).

When a second product on the same platform appears, its runtime engine (WinForms `ThemeService`, web `appearance.js`)
moves into Oxygen as an output like any other, or into a package when compiled code must be shared (facts-distribution §5.1
phase 2). Not before: one product's engine is that product's code.

## 9. Effort, risks, and when this approach is wrong

### 9.1 Effort (estimates in S/M/L, not measurements; no hours are claimed)

| Piece | Size | What makes it that size |
|---|---|---|
| Skeleton, schemas, structure guards, `break-guards` | M | about twenty guards, each with a floor and a mutation |
| Supabase reader, fixture, derive port, goldens | M | ScrapeX's readers are the model (ScrapeX/tools/read_supabase_tokens.py, 450 lines; read_supabase_values.py, 268 lines: facts-precedents §1.4); the goldens exist in the reference |
| Contract, map, fills, packs | M | 49 colour roles and scale steps, counted from the rows of the reference's lookup table (XADDIN-DESIGN-REFERENCE.md:1600-1611), plus its metric and variant rows (:1612-1619) |
| Contrast gate and departures | S-M | ScrapeX's gate is the model (ScrapeX/tests/test_panel_dom.py:1464-1550) |
| C# emitter, compile and snapshot tests | S-M | pure data, C# 7.3 |
| Bootstrap, offline and online checks, vectors | M | process tests for every refusal |
| Ledger, computed bump, release | M | ScrapeX's release chain is the model (tag-the-release.yml) |
| Propagation bot and its dry-run fixtures | M | two fixture repositories, idempotence, supersession |
| The `oxygen` skill and its profile template | S | method only |
| Xadd-in adoption | L | the D1 refactor (221 + 102 + 236 references, XADDIN-DESIGN-REFERENCE.md:1676), required for D7 anyway |

**What the automation adds over a minimal hub** (generated files plus a `--check`, updates by hand): the ledger and computed
bump (M), the release and propagation (M), the impact and usage reports (S), the workflow guards and `break-guards` (S).
Roughly a third more work in Oxygen, in exchange for no hand step between "the owner merged" and "every product has a PR".

### 9.2 Risks

| # | Risk | Likelihood | Mitigation |
|---|---|---|---|
| 1 | The machinery outgrows two products: more to maintain than it saves | Medium | staged; standard library in products; every piece tested and mutation-proved; the writer is switched off by deleting one secret, and products still build offline |
| 2 | A write-capable credential leaks | Low | two identities; the writer's key only in Oxygen; one-hour tokens scoped to one repository (facts-distribution E30, E31) |
| 3 | Bot pull-request fatigue | Medium | one PR per product per release; releases only when the ledger holds entries; "not now" is closing the PR; no PR for a product the release does not change |
| 4 | Review is a process, not a lock, on the owner's plan | Medium | computed checks carry the weight; the bot's identity separates its PRs; nothing auto-merges (facts-distribution E46) |
| 5 | Oxygen's own resolver drifts from DTCG | Low | a deliberately small subset, the official schemas, the `tz check` oracle, a guard against features outside the subset |
| 6 | Derivation fidelity (OKLCH, gamut, rounding, compositing) | Medium | one method (B-001), golden-tested; ScrapeX's 19 one-unit composite differences surface in its first update PR for a ruling, never silently |
| 7 | The contrast gate blocks the first tag on Supabase's own sub-AA values | High (it will happen) | the owner rules each departure from pictures before v0.1.0; the floor is the ruled value |
| 8 | Partly dark Windows UI: `FlatStyle.System` buttons and scroll bars stay light | Certain | named to the owner; accepted under native-first; screenshots per theme (facts-runtime §1.3) |
| 9 | Cheap systems tempt a bypass of the owner's rulings | Medium | the admission guard (6.3) |
| 10 | The skill depends on unmerged mbi-skills work and a junction that is off | Certain today | read by path; Oxygen itself depends on no unmerged branch (facts-precedents X14) |
| 11 | GitHub or network outage | Low | products build offline; only checks and the bot wait |
| 12 | Sandboxed shell on this PC hides machine-level writes | Medium | caches are session-local; secrets, apps and clones that other programs must see are made by the owner or in the real Terminal (memory/sandboxed-shell-writes.md:15-18) |
| 13 | Goldens rest on facts that are only "gathered", not verified | Low | v0 uses only the verified foundations facts as goldens; the Xadd-in facts F-029 to F-124 are "gathered only" (facts-standards §5 q7) |
| 14 | Python in a C# repository's CI | Low | standard library only, the interpreter is on the image; the alternative (a PowerShell copy of the check) would be a second procedure for one piece of knowledge |

### 9.3 When this approach is the wrong one

- **One consumer for a long time, few changes a year.** The bot, the ledger and the computed bumps then cost more than they
  save; facts-distribution's phase 0 (a session re-pins by hand) is enough. Signal: after three releases, most bot PRs are
  no-ops or closed. Remedy: delete the writer secret; nothing else changes.
- **R-85 stands everywhere and no product will ever offer a second system.** The admission machinery, the `system` field and
  the picker rule are then overhead; scheme-only (facts-runtime option A) suffices. Most of the rest is still needed for
  light and dark, which are already two packs.
- **"A different system" must change anatomy or behaviour** (button order, dismissal, layout). Tokens cannot carry that
  (facts-runtime §4.3); this design delivers "X's look, not X", and a per-system component layer is rejected by native-first.
- **New looks must reach users without a product release.** Build-time automation does not help; a run-time channel with a
  load-time gate and a content hash comes first (facts-runtime option C; Xadd-in's asset channel has no hash check today).
- **Designers will author in Figma or Penpot rather than sessions in git.** A design-tool-first pipeline then owns the source,
  and Oxygen's derive step is the wrong centre.
- **The owner will not grant any bot write access.** Keep everything except the writer: the dry run prints exactly the PR a
  session then opens by hand.
- **The products diverge so far that one role contract fits none of them.** Per-platform contracts over shared values would
  serve better than one contract.

## 10. The owner's prior rulings R-74 and R-85

### 10.1 What they decided, exactly

| Ruling | Decided | His words, as recorded | Status today |
|---|---|---|---|
| R-73 (2026-08-28) | an appearance is a WHOLE design system; he chose the deepest depth, tokens plus component rules | «اريد عمل apperance جديد اسميه supbase ويصبح default · ولكن لن يكون الوان فقط بل design system كامل» and «الكامل: التوكنز + قواعد المكونات» (ScrapeX/docs/archive/RULINGS.md:2837-2838, :2859-2860) | its per-palette design axis was superseded the same day by R-74 (:2867-2875) |
| R-74 (2026-08-28, GENERAL) | Supabase's system is THE system, complete; the ONLY thing a user chooses is COLOUR, among `supabase`, `whatsapp`, `github`, `device`; a colour theme must not change the design system | «واى تعارض معاها يلغى»; «whatsapp, github الوان theme يمكن اختيارها بواسطة المستخدم فتعدل على الالوان فقط لا تعدل على design system» (:2939-2946, :2952-2963) | part 1 stands through #1040; parts 2-4 superseded by R-85; its guard "A palette entry may contain nothing but colour" STILL STANDS (ScrapeX/docs/DESIGN-SYSTEM.md:39-40) |
| R-85 (2026-08-31, GENERAL) | `supabase` is the ONLY colour choice; the three alternatives and device mode deleted; "exact" means the value layer, Arabic exempt | «عدل اى قرار يتعارض مع هذا النظام»; «احذف الثلاثة وابق supabase وحده»; «القيم فقط، والعربية استثناء» (:3766-3770, :3790-3794, :3868) | corrected by #1040 (values AND components; Arabic became a gap), but "There is one colour choice" STILL STANDS (ScrapeX/docs/DESIGN-SYSTEM.md:35-38) |

What R-74 measured, and why it matters here: on R-73's engine, `supabase` received 9 of 9 design properties and the other
three choices received NONE, falling back to "the old 9px radius, 14px body, Segoe UI" (ScrapeX/docs/archive/RULINGS.md:2965-2981).
R-74 was not a dislike of choice; it was a reaction to choices that silently broke the system.

### 10.2 How the 2026-11-30 requirement collides with them, without softening

The requirement, in his words relayed by this run: «اعمل option فى كل برنامج ابنيه ان المستخدم يقدر يغير طريقة العرض ل نظام مختلف»
and «خلى الموضوع ديناميكى قابل للتعديل والاضافة والحذف والتطوير بسهولة».

- It **reverses R-85's single choice**: more than one choice exists again.
- It goes **past R-74, not back to it**: R-74 allowed several colour themes on one system and forbade any choice from touching
  the system; a user-selectable SYSTEM is exactly the second axis R-73 built and R-74 removed.
- It **collides with #1040 rule 3 and its Barred line** ("Carbon, Material 3, Polaris, Atlassian, GOV.UK and Office cannot govern
  anything Supabase covers", ScrapeX/docs/DESIGN-SYSTEM-SOURCES.md:260) the moment a second system is offered.
- It needs **R-59 decision 5 superseded** ("Shared inside ScrapeX is not a global mbiX contract", ScrapeX/docs/archive/RULINGS.md:2438-2439)
  before ScrapeX's design layer can become one consumer of a cross-product contract.
- Both R-74 and R-85 are GENERAL rulings that cancel or correct any conflicting decision. The new instruction is later and from
  the same owner, which suggests it governs; but he asked for this history to be put to him, "don't overturn or keep it
  silently" (memory/oxygen-design-hub.md:15). This proposal therefore decides nothing on his behalf.

**No design satisfies the new requirement and R-74 parts 2-3 and R-85's single choice at once.** A proposal that claims to is
hiding one of them.

### 10.3 What this proposal does with them

1. **It keeps R-74's protection, twice.** Palettes stay colour-only under R-74's own guard, ported unchanged in meaning
   (7.3). And the failure R-74 measured cannot recur: a pack is a complete system or it is refused (P4, 7.3). Under this model
   a user can never land on "the old 9px radius".
2. **It changes the unit of choice from "palette" to "pack".** A system switch replaces every role at once, never some. That is
   R-73's "not colours only" made safe by R-74's lesson. What it cannot deliver is R-73's "component rules" half beyond style
   data: under native-first a switch never changes anatomy or behaviour (2.6).
3. **It behaves like R-85 until he rules.** Oxygen v0 admits ONE system; every product offers one; the picker is not drawn
   (X4). The engine, ids, admission guard and completeness test are built for N, which is itself a choice he should approve:
   the N-specific extras are small (the admission guard, the picker rule, the `system` field, two empty folders), because
   light and dark are already two packs.
4. **It cannot re-scope #1040 for him, and it will not route around it.** No second system enters Oxygen without an admitting
   decision file that only his merge adds (6.3).
5. **It touches nothing in ScrapeX.** R-74's guard lives in ScrapeX's test file, and "the ruling has to change in that file, by
   the owner's decision, not around it" (facts-runtime §4.4). That change belongs to a ScrapeX session after he rules;
   RULINGS.md is frozen ("no new number is ever issued from it", ScrapeX/docs/archive/RULINGS.md:1-10), so the record of a new
   ruling goes where #1040 lives, and Oxygen's `decisions/` quotes it.

### 10.4 The decisions to put to him

| # | Question | Options | Recommendation | Blocks |
|---|---|---|---|---|
| D-A | What does "a different system" mean? | Reading 1: a SYSTEM axis above palettes, each entry a complete token set (colour, shape, type sizes, spacing, motion), never anatomy. Reading 2: colours only | Reading 1: it is the only reading that matches «نظام مختلف» and keeps R-74's lesson | a second system anywhere |
| D-B | Does R-85's "one colour choice" become "a product offers N complete packs, default X"? | yes / no / per product | yes, per product, through its declaration | a second system in any product |
| D-C | Does R-74's guard stay as the rule for palettes inside a system? | stay / retire | stay | nothing in v0 |
| D-D | #1040 rule 3 and the Barred line | re-scope to "while S is active, S governs what S covers", bars per product / keep as is | re-scope, bars in each product's profile | a second system |
| D-E | R-59 decision 5 for the design layer | supersede / keep | supersede: he pointed this way on #1040, «حاليا لا تتبع النظام ولكن سنعممه» (https://github.com/muhammadbayoumi/ScrapeX/issues/1040#issuecomment-5810579879) | ScrapeX's design layer becoming Oxygen output (not v0, which takes nothing from ScrapeX but code ported with its origin cited) |
| D-F | Contrast floor across systems | strict WCAG 2.2 AA everywhere / per-system departures ruled pack by pack, never inherited | per-pack departures (Supabase's own light ring is 1.47:1, facts-runtime §5.2) | **the first tag of v0.1.0** |
| D-G | Names of selectable systems in product UI | neutral labels with credit in each NOTICE / vendor names | neutral labels (#740, facts-precedents V10) | the first visible picker |
| D-H | Does an OS-accent ("device colours") option return? | no / yes under R-79's two measurements | no until a product asks; if yes, "sit BELOW both dark blocks" and derive the ink (ScrapeX/design/tokens.css:698-712) | nothing in v0 |

## 11. Before / after scenarios

**1. The owner wants a different warning colour.**
- *Before.* Xadd-in holds it three times with two values: `Color.FromArgb(240, 164, 0)` in
  Xadd-in/mbiXaddin/Infrastructure/UI/DialogTheme.cs:118 and Xadd-in/mbiXaddin/UI/TaskPane/Views/LogViewerPanel.cs:85, and
  `#FFB900` in Xadd-in/mbiXaddin/UI/TaskPane/EtlStyles.cs:28 (facts-standards §4.4). ScrapeX holds its own. A change is a hunt,
  and one question keeps two answers.
- *After* (numbers illustrative). A session adds one mandate row and one fill in Oxygen; CI posts the contrast table of every
  pack the change touches; the owner merges; the release opens "Oxygen v0.3.0" in every product with the regenerated file and
  the line "`Warning` changed in supabase.light and supabase.dark (mandate M-3)"; each product's CI runs; the owner merges
  each. Nobody edits a product file by hand.

**2. A Xadd-in user runs Excel in Black.**
- *Before.* An update error opens a white dialog (`#FFFFFF` plate, `#323232` text) over black chrome; the colours were fixed when
  the type loaded (Xadd-in/mbiXaddin/Infrastructure/UI/DialogTheme.cs:45-64; facts-runtime §6.2).
- *After v0.* `ThemeService` reads Office's theme when the dialog opens, resolves `follow` to dark, and paints from the
  `supabase.dark` pack: plate `#131413` (fact B-009) with text `#edefee` at 15.99:1 (facts-runtime §6.2). The task pane's
  `FlatStyle.System` button and the scroll bars stay Windows' light, a named and accepted cost (facts-runtime §1.3).

**3. A second system is added (only after D-A, D-B and D-D).**
- *Before.* Impossible without rewriting every palette in every product, and forbidden in ScrapeX by R-85.
- *After.* The owner admits system X in a decision file. A product session that needs X adds `systems/x/` (reader, map, and gap
  fills for the roles X lacks, e.g. Material Web has no warning, success or info role, facts-runtime §4.1); CI derives X's packs
  and posts their contrast tables; the owner rules X's own departures. The MINOR release reaches every product, but only a
  product whose declaration lists X shows it. In Xadd-in, one line (`"systems": ["supabase", "x"]`) makes the generated picker
  appear with neutral names; choosing X repaints owner-drawn dialogs with X's colours, radius and motion, gives native controls
  X's colours where Windows allows, and keeps Windows' button order. ScrapeX shows nothing until its own declaration says so.

**4. A system is removed.**
- *Before.* Dead values stay behind in some products; nothing says a copy is stale.
- *After.* A MINOR release marks it deprecated: it still loads for users who chose it and disappears from new choices; each update
  PR names the products still offering it. The next MAJOR removes it and aliases its id to the default; a user who had chosen
  it sees one card saying so, with the one control that picks another style (memory/automate-the-obvious.md:13). No stored
  preference is migrated, as R-85 proved (ScrapeX/docs/archive/RULINGS.md:3809).

**5. A new web project starts.**
- *Before.* It starts from zero, or from a copy of ScrapeX's CSS that drifts the day it is copied.
- *After.* Its first commit carries the pin, the checks and the profile; its first screen consumes roles from the generated CSS;
  the first thing it needs that Oxygen lacks (say, a toast pattern) is designed, recorded in Oxygen in the same work, released,
  and found by the next project instead of rebuilt.

## 12. Options and recommendation

| Option | What it is | Effort | Risk | Impact | Maintenance |
|---|---|---|---|---|---|
| O1. Reference only | Oxygen holds values and documents; products copy by hand | S | High: the drift the precedents measured (facts-precedents X2, X9, X10) | Low | High: every change is a hunt in every product |
| O2. Generated and checked, updated by hand | pins, generated files, drift checks; a session re-pins each product after each release (facts-distribution phase 0, kept forever) | M | Low to medium: a product can sit on an old pin unnoticed; bump kinds are guessed | High | Medium: one manual re-pin per product per release |
| **O3. Automated, staged (this proposal)** | O2 plus computed bumps, release tags, one update PR per product per release, impact and contrast reports, workflow guards, mutation-proved guards, a skill-driven contribution loop | M-L (about a third more than O2 inside Oxygen) | Low with the rails of 4.4; medium only for the write credential | Highest: nothing manual between "the owner merged" and "every product has a reviewed PR" | Low per release; medium for the machinery itself |
| O4. O3 plus run-time delivery | packs downloaded by products at run time, gated on load | L | Medium: malformed or hostile files; Xadd-in's asset channel has no hash check (facts-runtime §1.1) | new looks without a product release | High |

**Recommendation: O3, staged.**

- **Automate every check from day one**: generation, drift, provenance, completeness, contrast, schemas, computed bumps,
  workflow teeth, guard mutation.
- **Automate every write from day one, behind dry run, until the owner creates the writer identity**: tags, releases, update PRs.
- **Never automate** a merge, the admission of a system, a contrast ruling, an upstream re-pin, or an edit to a file the bot did
  not generate.
- **Falling back to O2 costs one deleted secret**, and O4 can be added later without changing the packs.

## Sources

Fact files read first (this run's shared inputs, all `Status: complete`):
`facts-precedents.md`, `facts-standards.md`, `facts-runtime.md`, `facts-distribution.md` in
C:/Users/Muham/AppData/Local/Temp/claude/5bf4bdb34b0aa4e1/1ca798e5-90c5-42cc-b154-6eb805ed4bd2/scratchpad/oxygen/.
Claims taken from them keep their citations and are marked with the fact file and section.

Outside sources verified in THIS run (2026-11-30), with the snippet relied on:

| URL | Supports |
|---|---|
| https://learn.microsoft.com/en-us/dotnet/csharp/language-reference/language-versioning | ".NET Framework all C# 7.3"; ".NET Standard 2.0 C# 7.3" |
| https://learn.microsoft.com/en-us/dotnet/csharp/language-reference/configure-language-version | "Don't set the LangVersion element to latest ... making builds unreliable" |
| https://github.com/actions/runner-images/blob/main/images/windows/Windows2022-Readme.md | image 20261123.376.1: "Python 3.12.10", "Git 2.56.1.windows.1", "GitHub CLI 2.105.0", .NET SDK 8 to 11 |
| https://github.com/actions/runner-images/blob/main/images/ubuntu/Ubuntu2404-Readme.md | image 20261122.23.1: "Node.js 22.23.5", "Python 3.12.3", "GitHub CLI 2.105.0" |
| https://docs.github.com/en/actions/how-tos/write-workflows/choose-what-workflows-do/use-secrets | "secrets are not passed to the runner when a workflow is triggered from a forked repository"; "Secrets are not available to workflows triggered by Dependabot events" |
| https://raw.githubusercontent.com/design-tokens/community-group/main/LICENSE.md | the two licences named for reports and for "Test Suites and Other Software"; schemas under `schemas/src/2025.10/` (GitHub trees API) |
| https://raw.githubusercontent.com/pytest-dev/pytest/main/LICENSE | "The MIT License (MIT)" |
| https://pypi.org/pypi/jsonschema/json | jsonschema 4.26.0, `license_expression: MIT` |
| https://raw.githubusercontent.com/cli/cli/trunk/LICENSE | "MIT License Copyright (c) 2019 GitHub Inc." |
| https://raw.githubusercontent.com/actions/create-github-app-token/main/LICENSE ; .../actions/checkout/main/LICENSE ; .../actions/setup-python/main/LICENSE ; .../actions/setup-dotnet/main/LICENSE | each "The MIT License (MIT)" |
| https://raw.githubusercontent.com/dotnet/sdk/main/LICENSE.TXT | "The MIT License (MIT) Copyright (c) .NET Foundation and Contributors" |
| https://docs.python.org/3/license.html | "Python software and documentation are licensed under the Python Software Foundation License Version 2" |
| https://bottosson.github.io/posts/oklab/ | "The code is available in public domain ... It is also available under an MIT licensee" |
| https://www.w3.org/TR/css-color-4/ | "W3C Candidate Recommendation Draft, 23 November 2026"; "§ 19 Sample code for Color Conversions"; "permissive document license rules apply" |
| https://registry.npmjs.org/@terrazzo/cli/latest | 2.11.0, MIT, no `engines` field |
| https://cli.github.com/manual/gh_release_create | "--notes-file <file> Read release notes from file"; "--verify-tag to abort the release if the tag doesn't already exist" |

Other outside sources are cited through the fact files, each with its URL and snippet there: DTCG Format, Color and Resolver
2025.10 and their schemas (facts-standards §1); Style Dictionary, Terrazzo, Tokens Studio (facts-standards §2); WinForms, Office,
Windows, MAUI, Flutter, React Native, CSS and WCAG 2.2 pages (facts-runtime §8); Git, GitHub Actions, GitHub Apps, Packages,
SemVer, Keep a Changelog, Renovate, Dependabot (facts-distribution E1-E55).

Unverified items this proposal carries, each marked where used: whether `tz check` accepts a resolver document (3.2, 7.4);
and those already marked in the fact files (for example ComboBox and TabControl rendering under a dark `BackColor`,
facts-runtime §7 q11; the owner's GitHub plan, facts-distribution §6 q1). Effort sizes in 9.1 are estimates, not measurements.
