# Oxygen theming and distribution: the judge's verdict

Status: complete (2026-11-30)

**Verdict.** Winner: proposal-automated.md (weighted 8.11 of 10), staged by lean's triggers, opened
from an Xadd-in session, and proven for N systems by flexible's probe packs. Flexible 7.54, lean 7.09.
Lean wins only if first-version effort and risk carry half the weight.

Judge for the three Oxygen proposals (lean, automated, flexible). Inputs: the four fact files and
three proposals in this folder. Every refutation below cites the fact file entry, the repository
file (Repo/path:line), or an official URL. A claim without evidence defaults to REFUTED.

## 1. Inputs read

| File | Lines | Read |
|---|---|---|
| facts-precedents.md | 585 | whole |
| facts-standards.md | 352 | whole |
| facts-runtime.md | 409 | whole |
| facts-distribution.md | 763 | whole |
| proposal-lean.md | 1116 | whole |
| proposal-automated.md | 1163 | whole |
| proposal-flexible.md | 1199 | whole |

Lean in one line: DTCG plain-value packs (system / colour / hybrid kinds), folder rule as the
resolver, own Python generator, one C# writer, product pin `oxygen.json` + stamp/hash guard
offline, manual update by the session, no bot/credential in v1, picker only at two complete packs.

Automated in one line: same core (pin + committed generated files + checks, own Python generator,
complete packs), plus contract/ (roles, families switch classes, names grammar, preference schema
+ vectors), systems/ with upstream fixture + map + fills, admission-by-decision guard, ledger with
computed SemVer, release-on-green, propagate bot (dry run until the owner creates the writer app),
offline + online checks in each product (online needs a reader credential), ~20 mutation-proved
guards, upstream-watch issue, shared `oxygen` skill + profile template.

Flexible in one line: same distribution core (1.4b with regenerate-and-compare from v0.1, bot at
the second consumer), three axes (system x theme x palette) plus overlays (reduced motion,
contrast-more), declared role defaults, parametric palettes, resolved flat JSON packs embedded in
Xadd-in and parsed at run time with Newtonsoft, probe packs in tests, F3 run-time delivery
designed but deferred, own Python resolver with aliases and merge order.

## 2. Refutation pass

Method: each proposal's load-bearing claims were checked against the fact files and re-read in the
repositories on 2026-11-30 (read-only). Verdicts: CONFIRMED (evidence found), PARTLY REFUTED (true
in part, or true only with a condition the proposal omits), REFUTED (evidence contradicts it or none
exists). Checks run by this judge, beyond the fact files:

| Check | Result |
|---|---|
| `Xadd-in/.gitattributes:4`, `ScrapeX/.gitattributes:3` | both `* text=auto` |
| `ScrapeX/CLAUDE.md:165-166` | "Never hash a repo file's raw bytes. `.gitattributes` sets `* text=auto`, so the repo stores LF and Windows checks out CRLF. Normalise `b"\r\n"` → `b"\n"` first." |
| `Xadd-in/mbiXaddin/mbiXaddin.csproj` | `:29` `<TargetFrameworkVersion>v4.8</TargetFrameworkVersion>`; no `LangVersion`; 166 `<Compile Include>` items (`:318` is DialogTheme.cs); 3 `<EmbeddedResource>` items, among them `Core\endpoints.json` (`:476`); no wildcard item anywhere |
| C# default language version | ".NET Framework \| all \| C# 7.3" and ".NET Standard \| 2.0 \| C# 7.3" (https://learn.microsoft.com/en-us/dotnet/csharp/language-reference/language-versioning, read 2026-11-30) |
| `Xadd-in/tests/UI.Tests/UI.Tests.csproj` | `:4` net8.0, `:8` `<LangVersion>latest</LangVersion>`; pure sources file-linked at `:42-58` |
| `Xadd-in/.github/workflows/ci.yml:11-14`, `release.yml:63` | hosted CI "does not build the add-in itself"; the add-in builds only on `[self-hosted, windows]` |
| `Xadd-in/tests/Core.Tests/VersionConsistencyTests.cs:21-23` | "adding one to a VSTO publish pipeline is riskier than a test that cannot be ignored" |
| Python files in Xadd-in; `Xadd-in/CLAUDE.md`; `Xadd-in/.claude/` | 0 files; absent; absent |
| `Xadd-in/.gitignore:367-368` | ignores `.claude/` |
| `Xadd-in/mbiXaddin/packages.config:8` | Newtonsoft.Json 13.0.4 |
| `FlatStyle = FlatStyle.System` in `Xadd-in/mbiXaddin` | 8 assignments |
| `ScrapeX/.github/workflows/ci.yml:92, :107-109, :123`; `ScrapeX/.python-version` | setup-python@v5; setup-node@v4 with `node-version: "20"`; `pytest==9.1.1`; `3.14` |
| Node.js and Python on this machine | `Get-Command node` finds nothing, no `C:\Program Files\nodejs\node.exe`; `Python 3.14.10` |
| `XADDIN-DESIGN-REFERENCE.md` (out/design-reference-drafts) | lookup table `:1598-1622`; D1 now reads "Owner's direction, 2026-11-30: none of A to C as written ... Oxygen"; D1 sizing 221 / 102 / 236 references; D7 "Decided by the owner, 2026-11-30: option A" (`:2148`) and "Supabase's classic-dark is not used" (`:2154`); 40 rows `T1..T40`, 32 rows `N1..N32` |
| Owner memory | `all-skills-in-mbi-skills.md:11` "each project keeps only its profile(s); mbi-skills must provide a profile template"; `oxygen-design-hub.md:13` "It is not developed on its own"; `:20` "Do not create the repository ... before the owner approves" |
| mbi-skills | worktree `design-the-experience` present, template headings at `:28`, `:36`, `:80`; no `skills` junction under `C:/Users/Muham/.claude` |
| Proposal text | "CRLF / text=auto / LangVersion / C# 7" occur 20 times in proposal-automated.md and 0 times in proposal-lean.md and proposal-flexible.md |

### 2.1 proposal-lean.md

| # | Claim | Verdict | Evidence |
|---|---|---|---|
| L1 | v0.1.0 holds 47 colour roles: the lookup-table rows that replace something today (29 derived + 18 stepped) | CONFIRMED | Counted at XADDIN-DESIGN-REFERENCE.md:1600-1611: 29 derived roles plus brand (7) and warning/destructive (11) steps; the compat-only row (`--border-overlay`, `--border-stronger`) has "Replaces today: —" and is rightly left out (Supabase: "Nothing new should reference them", fact B-036, facts-standards 3.1). Step list assumes 200..600, which lean says the reader confirms at the pin |
| L2 | Xadd-in has no `CLAUDE.md` | CONFIRMED | absent, and there is no `Xadd-in/.claude/` at all |
| L3 | The product's offline test refuses "a body whose SHA-256 differs from its stamp" | REFUTED as specified (one-line fix) | `* text=auto` (Xadd-in/.gitattributes:4) means a generated file stored with LF is checked out with CRLF on Windows, where both the owner and the hosted runner (`windows-2022`, ci.yml:35) work; a raw-byte hash then differs from the stamp. ScrapeX already ruled "Never hash a repo file's raw bytes" (ScrapeX/CLAUDE.md:165-166). Lean never mentions line endings, so its guard is red on every Windows checkout or gets loosened ad hoc. The same applies to the NOTICE hash in the stamp |
| L4 | The same offline test makes sure "no product ships an unreleased Oxygen" (pre-release stamp) | PARTLY REFUTED | Offline, the product cannot verify that the stamped tag exists or points at the stamped commit; it trusts the generator's own refusal to stamp a non-tag commit. A stamp and `oxygen.json` naming a tag at an unreleased commit pass. Lean names only the hash-recompute variant (its R3) and defers regenerate-and-compare to a trigger. Automated's online check ("the tag points at the pinned commit"; "the pin is a released tag") is what proves the property |
| L5 | "Oxygen's Python CI can then prove [generated files] by snapshot without a .NET toolchain" | REFUTED as sufficient | A snapshot proves bytes, not that the add-in compiles them. The add-in is .NET Framework 4.8 with no `LangVersion` (mbiXaddin.csproj:29), so C# 7.3 (Microsoft's table); the net8 test project that file-links pure code uses `LangVersion latest` (UI.Tests.csproj:8); hosted CI never builds the add-in (ci.yml:11-14), only the self-hosted release runner does (release.yml:63). A C# 8+ construct in the writer passes every check and breaks at release. Lean never mentions C# 7.3 |
| L6 | An own Python generator is safe because the file subset has nothing to resolve | CONFIRMED | facts-standards 4.3 rates B3 "High" for re-implementing alias resolution, `$extends`, resolver order and validation; lean forbids all of them and validates against the official schema. Node is absent here (checked), and the derive step and C# writer are Oxygen's own code in every option (facts-standards 4.1 items 3-4). The lowest generator risk of the three |
| L7 | "No product carries a copy of a fetch script"; the git commands sit in the shared skill | CONFIRMED as a weakness, not refuted | The skill is inert: no junction (checked), loop and templates unmerged (facts-precedents 3). Xadd-in has no `CLAUDE.md` for the README pointer. Lean names this (R6, "High today") and leaves the pointer to the owner; until then no v1 session has a sanctioned path into Oxygen |
| L8 | No profile and no profile template for the `oxygen` skill | NOT REFUTED; diverges | The owner's pattern is "each project keeps only its profile(s); mbi-skills must provide a profile template" (memory all-skills-in-mbi-skills.md:11); the template guard binds only skills that name a profile, so lean is within the letter. Barred sources (memory :20, "belong in each profile") then live in design-the-experience's profile, which lean amends by one sentence |
| L9 | "An Xadd-in session (the need is Xadd-in's) opens Oxygen's first pull request" (10.3) | CONFIRMED, and the only proposal that roots v0 in project work | memory oxygen-design-hub.md:13; D1 was answered with Oxygen (XADDIN-DESIGN-REFERENCE.md, D1 header) |
| L10 | D7 decided at `:2148`; classic-dark not used at `:2154`; Xadd-in's side is the D1 refactor (221 / 102 / 236 references) that exists with or without Oxygen | CONFIRMED | design reference, D1 and D7 |
| L11 | If the owner refuses O-1, nothing in lean has to be removed | CONFIRMED by construction | one pack, no picker (X4) |
| L12 | v0.1.0 needs colour only | CONFIRMED for D7, at a price | D7 is light/dark only; but the non-colour families that make a switch "a different system" wait for v0.2.0, and the colour/system choice is one flat "style" list (a colour pack is bound to one base) |
| L13 | D2: a scheme choice (Follow Office, Light, Dark) could ship now as the owner's call | CONFIRMED as an honest option | D7's option C is exactly that setting, set aside on 2026-11-30 (XADDIN-DESIGN-REFERENCE.md D7 table). Lean is the only proposal that prices it, and it gives the owner's "option in every program" two real choices without breaking X4 |

### 2.2 proposal-automated.md

| # | Claim | Verdict | Evidence |
|---|---|---|---|
| A1 | N1: Xadd-in holds no Python file | CONFIRMED | 0 `.py` files outside `.git` |
| A2 | N2: Xadd-in already refused a generator in its VSTO publish pipeline, so Oxygen generates and Xadd-in only checks | CONFIRMED | Xadd-in/tests/Core.Tests/VersionConsistencyTests.cs:21-23 |
| A3 | N3/N14: generated C# must compile as C# 7.3; Oxygen's CI compiles the data file in `netstandard2.0` with `LangVersion` 7.3 and in net8 (7.4) | CONFIRMED, and decisive | mbiXaddin.csproj:29 (no `LangVersion`); Microsoft's table ".NET Framework \| all \| C# 7.3"; hosted CI never builds the add-in (ci.yml:11-14). The only proposal that closes the release-time compile trap of L5 |
| A4 | 166 explicit `<Compile Include>` items, so generated files keep stable names and the bot never edits a project file | CONFIRMED | count 166; `:318` is DialogTheme.cs |
| A5 | N11: every hash and byte comparison normalises CRLF to LF first | CONFIRMED | `* text=auto` in both consumers; ScrapeX/CLAUDE.md:165-166 |
| A6 | N12: the owner approves a bump, not its number; the tool writes the number | CONFIRMED | ScrapeX/CLAUDE.md:72-75 |
| A7 | N8: pytest pinned exactly as ScrapeX pins it; setup-python and setup-node already in use | CONFIRMED | ScrapeX/.github/workflows/ci.yml:92, :107-109, :123 |
| A8 | Workflow-teeth guard has a precedent | CONFIRMED | ScrapeX/tests/test_the_four_required_jobs_keep_their_teeth.py exists |
| A9 | Online check proves each body equals Oxygen's `dist/` at a RELEASED tag; offline check needs no credential | CONFIRMED as design | needs a reader secret per product; fork pull requests of public ScrapeX run offline only (GitHub secrets page quoted in the proposal) |
| A10 | Release tags only what CI passed; propagation is a later job of the same run because a `GITHUB_TOKEN` tag starts nothing | CONFIRMED | facts-distribution E8, L12; ScrapeX/.github/workflows/tag-the-release.yml:8-25, :122-160 (cited there) |
| A11 | "Falling back to O2 costs one deleted secret" | CONFIRMED by design | products build offline; propagate is the only writer |
| A12 | v0 contract holds "only the roles a consumer uses today ... 49 colour roles and scale steps" | PARTLY REFUTED | 49 counts the compat-only row whose "Replaces today" is "—" (XADDIN-DESIGN-REFERENCE.md lookup table), against automated's own "never 'for completeness'" rule; Supabase says of compat aliases "Nothing new should reference them" (fact B-036). Two legacy names would enter a SemVer-governed public API |
| A13 | Admission guard: "cheap automation cannot route around his rulings" | PARTLY REFUTED (overstated) | The `decisions/` file is written by "a session, quoting the owner" (1.3); the guard proves the file exists, not that he said it, and review is "a process, not a lock" on his plan (facts-distribution E46). Its real value is that an admission becomes a visible, quoted artefact in the pull request |
| A14 | "Two open PRs that both bump collide on that one file [`ledger/version.json`], so the second cannot merge until a session rebases it" | PARTLY REFUTED (mechanism imprecise) | Two identical one-line edits merge cleanly in git's three-way merge (unverified, general knowledge), so `version.json` alone does not block; the regenerated `CHANGELOG.md` sections would usually conflict instead, and main's CI catches a reused version only after the merge. A pre-merge lock ("branches must be up to date") is a protected-branch feature, GitHub Pro on private repositories (facts-distribution E46). Outcome mostly holds; the named mechanism does not |
| A15 | Growth: "a shared `oxygen` skill drives the loop end to end" | PARTLY REFUTED for v0 | Its own order of work builds v0 in "a session in Oxygen" (8.3 steps 3-7), including multi-product machinery no product needs yet (propagation bot with two fixture repositories, `upstream-watch.yml`, the ledger), against "It is not developed on its own" (memory oxygen-design-hub.md:13). The loop itself is the best of the three for later growth |
| A16 | "Roughly a third more work in Oxygen" than generated-and-checked by hand | UNVERIFIED (estimate) | labelled an estimate by the proposal; no measurement |
| A17 | Generated C# is pure data, so the net8 tests can file-link it; `.claude/oxygen-profile.md` needs a `.gitignore` exception | CONFIRMED | UI.Tests.csproj:42-58; Xadd-in/.gitignore:367-368 |

### 2.3 proposal-flexible.md

| # | Claim | Verdict | Evidence |
|---|---|---|---|
| F1 | Node.js is not installed on the owner's machine; Python 3.14 is | CONFIRMED | `Get-Command node` finds nothing; no `C:\Program Files\nodejs\node.exe`; `Python 3.14.10` |
| F2 | ScrapeX pins Python 3.14 and its CI sets Node 20, so Style Dictionary 5 (Node 22+) would not fit it | CONFIRMED | ScrapeX/.python-version; ScrapeX/.github/workflows/ci.yml:107-109 |
| F3 | 40 text pairs and 32 non-text pairs, so 144 checks for two resolutions | CONFIRMED | 40 `T` rows and 32 `N` rows in the design reference; 2 x 72 = 144 |
| F4 | Newtonsoft.Json 13.0.4 already ships, so embedded JSON packs need no new dependency | CONFIRMED | packages.config:8; embedded JSON even has a precedent, `<EmbeddedResource Include="Core\endpoints.json" />` (mbiXaddin.csproj:476) |
| F5 | A new look arrives "available, not offered"; "one declaration line offers it, and the Style or Colour control appears by itself" | PARTLY REFUTED for Xadd-in | Values ship as one embedded `packs/*.json` file per resolution, and the legacy project lists every embedded resource explicitly (3 `<EmbeddedResource>` items, no wildcard item anywhere in mbiXaddin.csproj). Offering a look adds files that need project entries: a hand edit in the update pull request. A wildcard item or one bundled file would fix it; the proposal names neither. Automated designs this out with stable file names |
| F6 | A declared role default ("`default`: `{color.ring}`") lets a role be added without editing every system, "never another system's value" | PARTLY REFUTED | facts-runtime 1.6: "A theme that misses one is rejected as a whole, not merged role by role". A system that never designed the role ships with a borrowed in-system value; it is reported, not refused. Not R-73's cross-system failure, but the same shape one level down, and it brings alias resolution into the format, the very feature facts-standards 4.3 rates "High" risk for an own generator |
| F7 | A parametric palette: "One or two numbers give a complete, coherent palette" | REFUTED for "coherent" by its own 5.2 | the stepped scales are per-theme literals (facts-standards 3.1) and must be supplied by hand; R-79 measured wrong inks for saturated blues (ScrapeX/docs/archive/RULINGS.md:3313-3317). Complete, yes; coherent only after a supplied scale and the gate |
| F8 | The product re-runs the contrast gate in C# ("Contrast, product view"), held equal to Oxygen's by a fixture | CONFIRMED as design, with a DRY cost | a second implementation of WCAG's formula; lean states the opposite rule, "Not repeated in products: value correctness and contrast" |
| F9 | "Nothing in v0.1 is speculative" | PARTLY REFUTED | the reduced-motion overlay gives every motion role a reduced value while Xadd-in's motion decision "DC-M2 is still open" (its own 5.3) |
| F10 | (omission) generated C# compiles in the add-in | GAP | C# 7.3 never mentioned (0 matches); smaller exposure than lean, because only role names are C# (`OxygenRoles.g.cs`) |
| F11 | (omission) line endings | GAP, partial | the resolved pack's SHA-256 is "of the canonical roles object", immune to CRLF; the regenerate-and-compare check and the stamp do not say they normalise |
| F12 | The DTCG repository's licence is "unread", so CI downloads the schemas and pins a SHA-256 | NOT REFUTED; superseded | lean and automated read LICENSE.md: two licences (W3C Software and Document License for reports; W3C 3-clause BSD for "Test Suites and Other Software"), and which covers `schemas/` is not stated. Not vendoring is still the conservative choice (lean agrees) |
| F13 | Distribution 1.4b from v0.1: regenerate-and-compare with a read token; a pin that is not a release tag is refused | CONFIRMED as design | facts-distribution 1.4b and 4.1 step 4 |
| F14 | Who builds Oxygen v0.1 | SILENT | section 12 names Xadd-in's own sessions for adoption only; nothing says v0.1 comes from project work |

### 2.4 Claims all three share

| # | Shared claim | Verdict | Evidence |
|---|---|---|---|
| S1 | An own Python generator, not Terrazzo (which facts-standards 4.3 recommended) | CONFIRMED as justified | Node is absent here (checked); facts-runtime 6.1 recommended "a small generator in the house style (Python, `--check`)"; the derive step and the C# output are Oxygen's code in every option (facts-standards 4.1 items 3-4). The residual risk, drift from the spec, is held by the official schema in CI in all three |
| S2 | Distribution by facts-distribution 1.4b (pin, committed generated files, check) | CONFIRMED | submodules fail public ScrapeX (L20); a junction is silent when absent and commits through git (L8, L18) |
| S3 | No picker until two complete options exist | CONFIRMED | facts-precedents X4 (#1571, "a Colour style picker with one option") |
| S4 | The new requirement cannot coexist with R-74 parts 2-3, R-85's single choice and #1040's Barred line; all three put this to the owner and change nothing in ScrapeX in v1 | CONFIRMED | facts-precedents 1.7 and V1-V4; ScrapeX/docs/DESIGN-SYSTEM.md:35-40; ScrapeX/docs/DESIGN-SYSTEM-SOURCES.md:260; memory oxygen-design-hub.md:15 |
| S5 | Supabase's own values need per-pack departure rulings before the first tag | CONFIRMED | light focus ring 1.47:1, control boundaries under 3:1 (facts-runtime 5.2) |
| S6 | Native first leaves a partly dark add-in | CONFIRMED | 8 `FlatStyle.System` assignments (counted); Microsoft: `BackColor` "will be ignored for button controls" (facts-runtime 1.3) |
| S7 | A stored id is a hint; removing a look needs no migration | CONFIRMED | R-85: "stored-preference migration needed: none" (ScrapeX/docs/archive/RULINGS.md:3809); ScrapeX/design/appearance.js:143-146 |
| S8 | v0 is Supabase light and dark for Xadd-in, classic-dark later | CONFIRMED | D1 answered with Oxygen; D7 `:2154` |

Result of the pass: no proposal is refuted at its core; all three share a sound spine (S1-S8). The
refutations that move scores are L3, L4, L5 and L7 (lean's propagation and compile safety), A12 to
A15 (automated's scope and its v0 being built outside project work), and F5 to F9 (flexible's
fit to Xadd-in's legacy project and its softened completeness rule).

## 3. Weights

The owner's goals carry 65% (the newest requirement, in his own words in this run, is the heaviest);
his standing rules 20%; engineering cost 15%.

| Criterion | Weight | Why this weight |
|---|---|---|
| Dynamic themes: change colours; users switch to another system; add, remove, change easily | 20% | the request that triggered this run: «اعمل option فى كل برنامج ابنيه ان المستخدم يقدر يغير طريقة العرض ل نظام مختلف ... ديناميكى قابل للتعديل والاضافة والحذف والتطوير بسهولة» |
| One reference for all projects | 15% | Oxygen's purpose (memory oxygen-design-hub.md:11) |
| Growth from project work, without separate development | 15% | "It is not developed on its own" (:13) |
| Safe propagation to every project | 15% | "improving it should reach every project" (:11) |
| Practicality under native first | 10% | owner's rule 1 |
| DRY and testability | 10% | owner's rules 3 and 4 |
| Effort for the first version (10 = least) | 7.5% | engineering |
| Risk (10 = least) | 7.5% | engineering |

## 4. Scores

Scores are 0-10, after the refutation pass (the ids in brackets are the findings that moved a score).

| Criterion (weight) | Lean | Automated | Flexible |
|---|---|---|---|
| Dynamic themes (20%) | 7: three pack kinds, aliases, deprecation, mandates; but one flat "style" list (a colour pack is bound to one base), non-colour families wait for v0.2.0, normaliser cases wait for a stored choice; the only one that prices a visible scheme choice now (L12, L13) | 8.5: system x theme x palette, hybrids by family, complete-or-refused packs, preference schema and vectors from v0, generated picker, declarations validated against per-platform switch classes | 8.5: three axes plus overlays, "available, not offered", parametric palettes, F3-ready hashed packs, probe packs; minus the project-file edit behind "one line offers it" (F5) and incoherent parametric palettes (F7) |
| One reference (15%) | 7: roles, packs with NOTICE, GAPS, DECISIONS, per-value provenance; no register of outside sources beyond gaps; patterns deferred | 9: contract, systems with upstream fixture and map, source register recording where each licence was read, precedence per part per system, gaps, mandates, decisions, patterns, a `find` command | 8.5: contract with families, pairs, axes, gaps, schemas, fixtures; `platforms/` with native boundary and host signals and each source's standing; code-reference table |
| Growth from project work (15%) | 7: v0 opened by an Xadd-in session (L9); tool mechanics at the pin; but no carrier while the junction is off and no fetch script in products (L7) | 7.5: the best loop tooling (scaffold, find, feedback, triage, impact, onboard), skill plus profile template in the owner's pattern, bootstrap that works without the junction; but v0 and its multi-product machinery are built in Oxygen's own session (A15) | 7.5: loop with a need-classification table, skill plus template with recipes, fetch script in products, Matrix and Switch impact fields; silent on who builds v0.1 (F14) |
| Safe propagation (15%) | 5: manual updates; offline self-consistency only (L4); raw-byte hash breaks on CRLF (L3); staleness notice only from the second product | 9: offline plus online checks, CRLF normalised, released-tag proof, release on green, bot with rails in dry run until the writer exists (A9, A10); collision mechanism imprecise (A14) | 7.5: regenerate-and-compare from v0.1, unreleased pins refused, unoffered looks never touch a product; bot at the second consumer; line endings and C# 7.3 unaddressed (F10, F11) |
| Native first (10%) | 8: one stable generated C# file; colour-only v1 fits D7; per-platform family table; C# 7.3 untested (L5) | 9: C# 7.3 data compiled for `netstandard2.0` and net8, stable names so no project-file edits (A3, A4), switch classes with Microsoft sources refuse impossible promises | 7: run-time JSON parsing, in-code validation and atomic swap inside EXCEL.EXE; per-resolution embedded files against a legacy project (F5) |
| DRY and testability (10%) | 8: one governing source per part; strong Oxygen tests; contrast not repeated in products; snapshot-only C# proof (L5) | 9: one writer per piece, about twenty floored and mutation-proved guards, vectors run by every product, compile and process tests; compat-only roles slip into the API (A12) | 7.5: strong gates with probe packs; a second WCAG implementation in C# (F8); declared defaults soften completeness (F6); own alias resolver |
| First-version effort (7.5%) | 9: smallest (600-900 lines of tools plus 400-700 of tests, its estimate); no credential, bot or Node | 4.5: largest (ledger, release, propagation with fixture repositories, upstream watch, two checks, compile tests on two targets) | 5.5: M-L (three axes, overlays, alias and default resolution, four schemas, product-side loader and validator) |
| Risk (7.5%) | 7.5: least machinery; residual forgotten updates, stamp forgery, release-time compile trap | 6: most moving parts and identities; may outgrow two products (its own risk 1); admission guard overstated (A13); cheap fallback | 6: declared defaults, parametric palettes, run-time parsing in Excel, a larger matrix; gates mitigate |
| **Weighted total** | **7.09** | **8.11** | **7.54** |

Arithmetic: Lean 1.400 + 1.050 + 1.050 + 0.750 + 0.800 + 0.800 + 0.675 + 0.5625 = 7.0875; Automated
1.700 + 1.350 + 1.125 + 1.350 + 0.900 + 0.900 + 0.3375 + 0.450 = 8.1125; Flexible 1.700 + 1.275 +
1.125 + 1.125 + 0.700 + 0.750 + 0.4125 + 0.450 = 7.5375.

Sensitivity:

| Weighting | Lean | Automated | Flexible | Winner |
|---|---|---|---|---|
| As above (owner's goals 65%) | 7.09 | 8.11 | 7.54 | Automated |
| All eight equal (12.5% each) | 7.31 | 7.81 | 7.25 | Automated |
| Engineering-heavy (effort 25%, risk 25%, the rest 8.33% each) | 7.63 | 6.96 | 6.75 | Lean |

The verdict flips to lean only when first-version effort and risk carry half the weight, which
inverts the owner's stated priorities. The grafts below take most of lean's advantage into the
winner (an estimate, not a measurement: effort about 6 and risk about 7 once the bot and the
upstream watch wait for the second consumer, and growth about 8.5 once v0 is opened from an
Xadd-in session, which lifts the winner to about 8.45).

## 5. Winner

**proposal-automated.md, staged by lean's triggers and opened from an Xadd-in session, with
flexible's probe packs.**

Why it wins: its safety claims (A3 to A5, A9 to A11) survived the refutation pass intact; its
partial refutations (A12 to A15) concern scope and wording, not safety. Its products prove,
offline, that nobody edited a generated file (with CRLF normalised) and prove, online, that every
generated file equals Oxygen at a released tag (A5, A9). It is also the only one that compiles the
generated C# at the add-in's real language version, C# 7.3, in CI that runs (A3), and it keeps
generated file names stable against Xadd-in's 166 explicit project items (A4). On the owner's four
goals it leads or ties on each (tied with flexible on dynamic themes and on growth), and its growth
weakness (v0 built in Oxygen's own session, A15) is fixed by one graft. Its cost, the largest first
version, is fixed by staging, which its own design already allows ("Falling back to O2 costs one
deleted secret", A11) and facts-distribution's phase table already prescribes (phase 0: "No bot
yet"). Lean is the better first step only if effort and risk are weighted at half; flexible's extra
flexibility costs native fit in Xadd-in (F5) and a softened completeness rule (F6).

The decision in the owner's format:

| Option | Effort | Risk | Impact | Maintenance |
|---|---|---|---|---|
| Lean as written | S-M | Low machinery risk, but propagation unproven: raw-byte hash, offline-only release check, no C# 7.3 compile (L3, L4, L5) | meets the goals for one product; weakest propagation | Low |
| Automated as written | M-L | Medium: the most machinery, built ahead of need (A15) | highest | Medium, for the machinery |
| Flexible as written | M-L | Medium: softened completeness, run-time parsing in Excel, project-file edits per new look (F5, F6) | highest flexibility, weaker fit to Xadd-in | Medium-High |
| **Recommended: automated + the grafts of section 6** | M | Low-Medium | the goals met for v0, with N systems proven by probe packs before any second system exists | Low-Medium: the bot and the upstream watch arrive with the second consumer |

Before and after (owner changes a colour, then later adds a system):

- **Before (today).** The warning colour lives three times with two values in Xadd-in alone:
  `Color.FromArgb(240, 164, 0)` in Xadd-in/mbiXaddin/Infrastructure/UI/DialogTheme.cs:118 and
  Xadd-in/mbiXaddin/UI/TaskPane/Views/LogViewerPanel.cs:85, `#FFB900` in
  Xadd-in/mbiXaddin/UI/TaskPane/EtlStyles.cs:28 (facts-standards 4.4); ScrapeX keeps its own; no
  product offers any switch, and Excel in Black still gets a white dialog (DialogTheme.cs:45-46).
- **After (recommended v0).** The Xadd-in session that needs the change records it in Oxygen in the
  same work (a mandate row or a role); Oxygen's CI shows the contrast table and compiles the C# at
  7.3; the owner merges; the release tags what passed; the session re-pins Xadd-in (the bot does it
  from the second consumer on); Xadd-in's offline and online checks prove its files equal Oxygen at
  that tag. Dialogs follow Office's light or dark from the same packs (D7). **Later, a second
  system**: the owner rules (automated's D-A, D-B, D-D), admits it by a quoted decision file; the
  axis was already proven by probe packs; one declaration line lists it, the generated picker
  appears with neutral names, and native parts stay Windows' ("X's look, not X").

## 6. Grafts from the other proposals

From lean:

| # | Graft | Why | Source |
|---|---|---|---|
| G1 | The Xadd-in session that needs D1 opens Oxygen's first pull request, instead of "a session in Oxygen" building v0 | "It is not developed on its own" (memory oxygen-design-hub.md:13); fixes A15 | proposal-lean 10.3 |
| G2 | Stage the machinery by trigger: v0 keeps the contract, the Supabase system, the packs, C# 7.3 output, the offline and online checks, the ledger and release on green; the live propagation (writer App, `propagate.yml` and its fixture repositories) and `upstream-watch.yml` arrive with the second consumer or the first missed update | "engineered enough"; facts-distribution 5.1 phase 0, "No bot yet: the session that changes Oxygen re-pins Xadd-in in the same work" | proposal-lean 3.3, 6.5 |
| G3 | Literal-only token files: no curly-brace aliases either, not only no `$extends` and `$ref` | nothing to resolve is the strongest answer to facts-standards 4.3's own-generator risk; packs are resolved anyway | proposal-lean 5.2, 5.3 |
| G4 | v0 roles are the 47 that replace something today; leave out the compat-only pair | fixes A12; Supabase: "Nothing new should reference them" (fact B-036) | proposal-lean 4.2 |
| G5 | Tool mechanics live in Oxygen's `CONTRIBUTING.md`, read at the product's pin; the `oxygen` skill holds the method only | a product pinned to an older Oxygen then reads the commands of its own version, not the junction's newest | proposal-lean 7.2 |
| G6 | The DTCG schemas are fetched from their official URL and checked against a recorded SHA-256, not vendored | the licence of `schemas/` is unstated in LICENSE.md, so nothing is copied that might need one (flexible agrees) | proposal-lean 5.1 |
| G7 | Put the scheme choice in Xadd-in now (Follow Office, Light, Dark) to the owner, priced | the cheapest way to give "an option in every program" two real choices without breaking X4; it re-opens D7's option C, so it is his call | proposal-lean 11.2 D |
| G8 | An equivalence check (Oxygen's CSS output against ScrapeX's current `tokens.css`) before ScrapeX switches | nothing moves by accident when the second consumer joins | proposal-lean 10.5 |

From flexible:

| # | Graft | Why | Source |
|---|---|---|---|
| G9 | Probe packs in `tests/fixtures/packs/` (a second system, a palette, a broken system, a palette with a non-colour key), never generated into a product | proves the N-system machinery in v0 without shipping a second look; turns "built for N" into "tested for N" | proposal-flexible 11.1 |
| G10 | Product outputs generated from the product's declaration: a look a product does not offer never changes its files | "available, not offered"; the online check then compares against a regeneration from the declaration, not a plain copy of `dist/` | proposal-flexible 8.2 |
| G11 | A departure is re-ruled whenever its measured value moves, worse or better | a stale record is a wrong record; automated re-opens one only when the pair starts passing | proposal-flexible 5.5 |
| G12 | The precedence of signals as data (contrast override, stored choice, follow, product default, Oxygen default; overlays last), and a WinForms signals map that records each source's standing (Office's `UI Theme` values come from a Microsoft Q&A answer, not product documentation) | one written order instead of prose; undocumented signals stay visibly marked | proposal-flexible 6.2, 10.1 |
| G13 | "Matrix impact" and "Switch impact" fields in the Oxygen pull-request template | the owner sees the contrast rulings and the user-visible changes a pull request brings | proposal-flexible 9.4 |
| G14 | For any later run-time delivery: a delivered pack admits no departures, embedded packs stay the baseline, and a content hash enters the asset manifest first | no ruling can travel with a file nobody reviewed in a product release; AssetService has no hash check today (facts-runtime 1.1) | proposal-flexible 6.6 |

Fixes the winner needs from this pass: the release job refuses, loudly, when ledger entries exist
after the last tag while `ledger/version.json` still equals it (closes A14); the admission guard is
described as making the owner's decision visible, not as a lock (A13).

Not grafted: flexible's declared role defaults (F6) and parametric palettes before a real need (F7);
run-time JSON parsing and a second C# contrast gate in Xadd-in's v0 (F5, F8; revisit with run-time
delivery); lean's offline-only product guard (L3, L4).

## 7. Risks that survive

Each survives the winner plus its grafts.

| # | Risk | Evidence | What contains it |
|---|---|---|---|
| R1 | No design satisfies the new requirement and R-74 parts 2-3, R-85's single choice and #1040's Barred line at once; a second system waits for the owner's rulings, and R-59 decision 5 must be superseded before ScrapeX's design layer becomes Oxygen output | ScrapeX/docs/DESIGN-SYSTEM.md:35-40; ScrapeX/docs/DESIGN-SYSTEM-SOURCES.md:260; ScrapeX/docs/archive/RULINGS.md:2438-2439 | automated's decisions D-A to D-E; nothing in ScrapeX changes in v0 |
| R2 | Contrast debt: Supabase's light focus ring is 1.47:1 and every control boundary is under 3:1, so the first tag needs per-pack departure rulings, and every added pack multiplies the matrix and the rulings | facts-runtime 5.2; R-85: "168 executions over 8 states against 21 over 2" (RULINGS.md:3810) | D-F before the first tag; departures never inherited; re-ruled on any change (G11) |
| R3 | A partly dark add-in: `FlatStyle.System` buttons, scroll bars and title bars stay Windows'; ComboBox and TabControl under a dark `BackColor` are unverified | 8 assignments counted; facts-runtime 1.3 and 7 q11 | named to the owner; screenshot review per pack |
| R4 | Machinery that outgrows its consumers while Xadd-in is alone | automated's own risk 1 | staging (G2); the writer is switched off by deleting one secret |
| R5 | Review is a process, not a lock, on a plan nobody checked; the admission guard proves a file, not consent | facts-distribution E46; A13 | the owner merges everything; the bot's identity separates its pull requests |
| R6 | The growth loop has no automatic carrier: the junction is off, mbi-skills' loop and templates are unmerged pull requests, and Xadd-in has no `CLAUDE.md` to point sessions at Oxygen | checked 2026-11-30; facts-precedents 3; memory junction-off-until-issue-3 | read the skill by path until the owner restores the junction; a pointer file is his call |
| R7 | Credentials: each product's online check needs a reader secret (a fine-grained PAT first, two GitHub Apps later); a missing or expired one turns the check red; fork pull requests of public ScrapeX run offline only | facts-distribution L11, 1.6, 5.1; GitHub secrets page quoted in proposal-automated 4.3 | the job names the secret to create, as ScrapeX's workflows do |
| R8 | Derivation fidelity: B-001 clips where CSS Color 4 maps gamut (fact B-028); whether Ottosson's matrices and CSS Color 4's 64-bit ones ever round a channel differently is unverified; ScrapeX's shipped composites differ by one unit in 19 places | facts-standards 4.5; proposal-lean 5.2; proposal-automated N6 | golden tests against the reference's verified hexes; the 19 differences ruled when ScrapeX joins |
| R9 | Office's theme signal is undocumented: values 0, 3, 4, 5 come from a Microsoft Q&A answer, "use system setting" is unknown, and the value may be absent | facts-runtime 1.4 | "not known" falls back to Windows' app mode, then light, under a test per value |
| R10 | Two Python versions: 3.14.10 on the owner's machine (checked), 3.12 on GitHub's runner images (proposal-automated N14); the bootstrap runs on whichever the product's CI has | checked; proposal-automated 3.2 | standard library only; test the tools on both versions |
| R11 | ScrapeX's live `deviceColors` defect (HTTP 400 on every real appearance save) persists until a ScrapeX session fixes it; Oxygen's preference vectors prevent recurrence only once ScrapeX adopts them | facts-precedents 1.6 (ScrapeX/scrapex/webui/app.py:266, :277-278 against ScrapeX/design/appearance.js:148-165) | a ScrapeX issue and fix, outside this run (read-only) |
| R12 | The version-collision guard rests on the changelog conflicting, not on `version.json` (A14) | git's identical-change merge: unverified (general knowledge) | the release-job refusal listed under section 6's fixes |
