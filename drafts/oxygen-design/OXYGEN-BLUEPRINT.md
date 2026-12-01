# Oxygen blueprint

Status: complete and ruled. Revised against the review findings on 2026-12-01 (see "Revised on 2026-12-01"
below); the owner ruled all eleven decisions the same day (see "The owner's rulings" below). Where a ruling
departs from the text of this blueprint, the ruling wins.

**What this is.** The plan the owner approves before Oxygen is created. It is the judge's winner,
proposal-automated.md (8.11 of 10), with the judge's grafts: built in stages on lean's triggers,
opened from an Xadd-in session, and proven for N systems by flexible's probe packs (judge §5-§6).
Nothing here is built. No repository was created or changed; every repository was read only.

**How the citations read.** Repository files: `Repo/path:line` (ScrapeX at 5922369c, Xadd-in at
b3a4b11, mbi-skills at 66ea77c, all read on 2026-11-30). Supabase: `supabase/<path>@86c813ec:line`.
The owner's memory: `memory/<file>:line` (in C:/Users/Muham/.claude/projects/C--Users-Muham-Desktop-mbi/memory/).
The design reference: `XADDIN-DESIGN-REFERENCE.md:line` (in C:/Users/Muham/Desktop/mbi/out/design-reference-drafts/).
That folder is in no repository, on a machine that loses power without warning; Decision 11 gives it a
versioned home, and until then a line cited from it is a line of a draft.
This run's inputs, beside this file: `facts-precedents`, `facts-standards`, `facts-runtime`,
`facts-distribution` (by section and row id), `proposal-automated`, `proposal-lean`,
`proposal-flexible` (by section), `judge` (by section and finding id, for example A3 or G1).
Outside sources: the official URL with the quoted snippet, either read in this run or recorded with
its snippet in a fact file. "Unverified" marks what no source settled.

**Re-checked while writing (2026-11-30), beyond the judge's own checks.**
- mbi-skills `main` now holds PRs #2, #8, #10, #12 and #14 (`git log`, head 66ea77c): the
  skill-feedback loop, the profile-template guards and `design-the-experience` are merged. The fact
  files, the proposals and the judge's R6 predate this and call them unmerged. The `~/.claude/skills`
  junction is still absent (directory listing), and it returns only on the owner's word after ScrapeX
  #2036 and #2075 merge (memory/junction-off-until-issue-3.md:15, :17-22).
- Xadd-in has no `CLAUDE.md` and no `LICENSE` at its root; ScrapeX/LICENSE:1 reads "MIT License".
- A net48 compile of generated C# is possible on a hosted runner (section 4.3).
- The `.gitignore` trap for a versioned profile is already written down in mbi-skills: "a negation
  under an ignored directory has no effect, and git never tracks the file"
  (mbi-skills/skills/design-the-experience/profile-template.md:6-8).

**Revised on 2026-12-01 against an independent review** (one must-fix and sixteen should-fix findings).
New since the first draft: Decision 3 now carries the whole contrast history and a part 2 on moved
departures; Decisions 10 (Oxygen's own licence) and 11 (a home for the design reference drafts); the 0.y.z
versioning rule (7.4); the contrast override as an opt-in of each product (3.5, 5.1); the interim rule while
Supabase is read in two places (3.3); `upstream-checkout` (4.4); and what v0.1 does and does not offer users
(sections 1 and 8, T4). Every repository citation was re-read at the pins (Sources).

## The owner's rulings (2026-12-01)

Put to the owner on 2026-12-01, in Arabic, one decision per question, each with its options and the
recommended one first. His words are quoted as he wrote them. Where he chose an option as offered, the
option is named; where he wrote his own answer, that answer is the ruling, and what it changes in this
blueprint is said here, once. Sections that still read otherwise are superseded by this table.

| # | Ruled | His words | What it changes in this blueprint |
|---|---|---|---|
| 1 | **A, in his own framing.** The machinery to switch whole systems is built; a second system (his example: IBM Carbon) may come later; each product enables a switch or not; for now one system, Supabase, until it is complete and stable. The question had put B first, because his Decision 4 answer read that way; his answer describes A | «فى OXGYGEN اول مصدر هيكون SUBABASE فى المستقبل ممكن اضيف مثلا ibm carbon وبعدين كل اداة ممكن اضيف فيها امكانية switch او لا» «الغرض انى يكون عندى الاماكانية فى المستقبل switch بين اكثر من حاجة وممكن افعله او لا فا فى المرحلة الحالية حذفت كل شى فى scrapex وتركت نظام واحد حتى يكتمل ويستقر ثم ابدا فى التفكير هل فى حاجة لاضافة نظام اخر ام لا» | Nothing in v0.1: one system, and the probe packs prove the machinery (3.7). R-85's single choice reads, in his words, as a stage ("until it is complete and stable"), not a ban. The follow-on rulings of Decision 1 (#1040 rule 3, R-59 decision 5, neutral labels) still wait for T4. Q10 has a candidate he named, IBM Carbon, which is an example and not an admission |
| 2 | **A**: Xadd-in's first need only | chose the option offered as recommended | none |
| 3, part 1 | **B: strict WCAG 2.2 AA in every pack**, with a general rule added | chose «AA صارم في كل حزمة» and wrote: «لو فى قاعدة عند اى reference غير محددة بشكل دقيق سنتجنب المشكلة بوضع حد لنا» «وايضا ضع فى الحسبان نعدل scrapex فى المستقبل لهذه النقطة» | Every pair below its threshold gets a mandate in v0.1 (text 4.5:1, large text 3:1, non-text and focus 3:1), each new value chosen by him from pictures in pull request 3. `sources/mandates.json` and `scaffold mandate` move into v0.1 (T11 comes forward). No departure exists, so `departures.json` and the departure machinery leave v0.1, and the release gate is the strict thresholds. **His general rule:** where a source states a rule imprecisely, Oxygen sets its own exact limit and records it as a `decisions/` file (the class of every pair, decorative included, is such a limit, put to him with the pictures). ScrapeX adopts the same mandates when it joins (8.4), in its own session |
| 3, part 2 | **not asked: moot under part 1 B** | — | With no departure allowed, no ruled value can move. The question returns only if a departure is ever ruled |
| 4 | **A**: pin, committed generated files, offline and online checks | «pin والمشكلة التى طرحتها فى السؤال سواء كانت فى نفس المنتج او منتجات مختلفة تم انشاء Oxygen  للتوحيد وحل هذه المشكلة فمشاريعى سوف تتشارك كل شى لا اختلاف حتى لو طفيف بين واحد والاخر» | None to the mechanism. **A principle for every later choice:** products share every value; no product keeps a variant of its own, even a slight one. Which looks a product offers stays per product (Decision 1); the values never differ |
| 5 | **A, chosen for him**: literal DTCG 2025.10 and Oxygen's own Python generator | «لا افهم فى هذا الامر نهائيا ويجب اختيار شى عملى قابل للتوسع اكثر استدامة» | None. A meets his three criteria. Practical: Python only, already on his machine, with no Node.js to install. Scalable: the packs are standard DTCG files that any tool reads as they are (Terrazzo at T5 or T6, Style Dictionary at T7). Sustainable: the derive step and the C# emitter are Oxygen's own code in every option, so A adds the least code to keep |
| 6 | **A**: "Oxygen", private, beside mbi-skills | chose the option offered as recommended | The `$extensions` key is `io.github.muhammadbayoumi.oxygen` (Q8). He creates the repository himself |
| 7 | **A**: follow Office only | chose the option offered as recommended | none |
| 8 | **A**: one pointer line in Xadd-in | chose the option offered as recommended | Xadd-in gains a rules file carrying the line, in its adoption pull request (8.2) |
| 9 | **A**: 1.0.0 when a second product pins Oxygen | chose the option offered as recommended | none |
| 10 | **A**: Oxygen unlicensed while private; a file it writes into a product is covered by that product's licence | chose the option offered as recommended | The header line of 5.2 ("Covered by the licence of the repository that holds it") is in v0.1 |
| 11 | **The drafts move into Oxygen, not Xadd-in, as drafts, as they stand.** Neither A nor B as offered | «انا عملت repo علشان design system لا اريد ان يعيش فى المشروع اريده منفصلا لامكانية مشاركة تفضيلاتى بين المشاريع فى المستقبل لذلك افضل ان ننقلها» «وبالمثل فكرة skills عندى skills بدل من بناء جديد لكل مشروع ساضعهم فى repo»; then, asked how they enter: «انقلها draft فهى قديمة جدا» | The first pull request after the repository exists carries `out/design-reference-drafts` as `drafts/design-reference/`, marked as old drafts, with the temporary scratchpad paths in its query commands corrected; each part is verified when a project first uses it, and moves to its place in Oxygen then, leaving a pointer. 2.5 changes: a product's design record lives in Oxygen, not in the product ("لا اريد ان يعيش فى المشروع"), so `drafts/` holds Xadd-in's parts too, and the portability guard exempts `drafts/`. This blueprint's own folder, `out/oxygen-design`, is on the same machine and goes with it, as `drafts/oxygen-design/`. The goldens still describe themselves (3.7) |

## 1. Oxygen in one paragraph

Oxygen is one private repository that becomes the single reference for how every one of the owner's
products looks, and why. It holds a closed vocabulary of **roles** that components may name
(`color.background`, `color.muted-foreground`); one or more **design systems** mapped onto those roles,
each read at a pinned upstream commit (Supabase first, at `86c813ec03e340ffbe4aeb97cd0c5bee7a0ead94`);
colour **palettes** inside a system and **hybrids** across systems; the **packs** a product loads, each
one complete literal value set for one system and theme; the native-first **patterns** and platform
facts; and the **registers** behind every value: its source, its licence as read, the reason, and the
owner's decision. A product never copies a value by hand. It pins an Oxygen release, commits the files
Oxygen generates for its platform (C# for WinForms, CSS for the web, later mobile), and its CI proves
those files equal Oxygen at that release. From the first version a product follows its host's light or
dark; once the owner rules Decision 1, its users may also choose another complete system or a colour
palette, as that product offers. A switch replaces values, never components (section 3). With the
recommended Decisions 1 A and 7 A, **v0.1 offers users no choice; it proves the machinery** (probe packs in
Oxygen's tests, 3.7), and the first real switch follows the path of T4 (2.4).
Oxygen is never developed on its own: the project session that meets a need Oxygen lacks designs it,
records it in Oxygen in the same piece of work, and the release reaches every product as a pull request
the owner merges (memory/oxygen-design-hub.md:11, :13).

| Home | Holds | Never holds | Rests on |
|---|---|---|---|
| **mbi-skills** (methods) | the `oxygen` skill: when to look in Oxygen, how to contribute, re-pin and report, and its `profile-template.md`. `design-the-experience` keeps deciding WHAT a user sees; `oxygen` says WHERE the answer lives and how it reaches every product | a value, role, source or product fact; the tool commands, which change with Oxygen's version and so live in Oxygen's `CONTRIBUTING.md`, read at the product's pin (judge G5) | "mbi-skills, which holds methods while Oxygen holds references" (memory/oxygen-design-hub.md:20); every skill in mbi-skills, a project keeps only its profiles (memory/all-skills-in-mbi-skills.md:11) |
| **Oxygen** (references) | contract, systems, packs, palettes, hybrids, patterns, platform facts, registers, decisions; the tools that derive, generate, check and release | a product's runtime engine, paths, labels and words; barred-source lists; work in progress, which lives in issues ("A reference is not a record", ScrapeX/CLAUDE.md:139) | memory/oxygen-design-hub.md:11-14 |
| **Each product** (facts, and the consumer) | `oxygen.json` (the pin and the declaration: outputs, offered looks, what "follow" follows, switchable families, whether it opts into the contrast override); the generated files; the bootstrap; `.claude/oxygen-profile.md`; its runtime engine and its copy | a hand-typed copy of any Oxygen value; an edit to a generated file | memory/all-skills-in-mbi-skills.md:11, :24 |

A product becomes a consumer through two files: its own `oxygen.json`, and one entry in Oxygen's
`consumers/registry.json` that says where that declaration lives. Oxygen never holds more of a
product's facts than that.

## 2. Repository structure

### 2.1 Principles the structure serves

| # | Principle | Precedent |
|---|---|---|
| P1 | One writer per piece of knowledge. Everything else is generated, stamped and compared | ScrapeX/tools/sync_design_assets.py:345-391 (`--check`); ScrapeX/tests/test_design_system.py:30-52 (the 2026-08-11 edit to a generated copy, which the next sync would have erased "with no diff, no failing test") |
| P2 | Automation checks everything and writes only through pull requests. It never merges, admits a system, rules a contrast departure, re-pins an upstream, or edits a file it did not generate | "The owner merges" (memory/skills-session-role.md:19); facts-distribution §2.3 |
| P3 | Every value has a source, every source a licence as read with where it was read, every gap a reason | memory/xaddin-design-system-supabase.md:13; ScrapeX/design/supabase.NOTICE.txt:71-84 |
| P4 | A pack is complete or it does not exist. No role ever falls back to another system's value | R-74's measurement: three of four choices fell back to "the old 9px radius, 14px body, 400/700 weights, Segoe UI" (ScrapeX/docs/archive/RULINGS.md:2965-2981) |
| P5 | Components read roles; products choose packs; native controls stay native | ScrapeX/docs/DESIGN-SYSTEM.md:41-43 (R-59 decision 4); memory/design-system-native-first.md:11-15 |
| P6 | Products build offline. Only checks and the update bot touch the network | Xadd-in/tests/Core.Tests/VersionConsistencyTests.cs:21-23 ("adding one to a VSTO publish pipeline is riskier than a test that cannot be ignored") |
| P7 | Every hash and byte comparison normalises CRLF to LF first; generated files are LF without a BOM, and a BOM is a hand edit | "Never hash a repo file's raw bytes ... Normalise `b"\r\n"` → `b"\n"` first" (ScrapeX/CLAUDE.md:165-166); `* text=auto` in Xadd-in/.gitattributes:4 and ScrapeX/.gitattributes:3 |
| P8 | Built for N, shipped for one: the machinery for many systems is proven by probe packs in tests, never by shipping a look nobody asked for | judge G9; facts-precedents X4 ("Colour style" with one option, #1571) |

### 2.2 The tree

Marks: **[v0.1]** is in the first release; **[Tn]** arrives at trigger n (2.4); anything unmarked is
[v0.1].

```
Oxygen/
├── README.md                 what Oxygen is and how to read it at a pin; its map is GENERATED between markers
├── CONTRIBUTING.md           the version-bound mechanics: CLI commands, pull-request fields, how a release happens
├── CLAUDE.md                 rules for a session working inside Oxygen
├── CHANGELOG.md              GENERATED from ledger/ (Keep a Changelog sections); never hand-edited
├── .python-version           the CPython Oxygen's own CI runs (3.14, as ScrapeX/.python-version)
├── .gitattributes            * text=auto, as in both products
│
├── contract/                 THE PUBLIC API: everything a product may name (SemVer governs it)
│   ├── roles.json            closed role list: id, family, $type, meaning with its upstream line, pairs, since, deprecated
│   ├── families.json         per family: the axes that may change it; its switch class per platform, each with its source
│   ├── names.json            generated-name grammar per platform (C# in v0.1; CSS custom properties [T5])
│   ├── signals.json          the one precedence: contrast override (only for a product that opts in), stored choice, follow,
│   │                         product default, Oxygen default; overlays last
│   ├── preference.schema.json   the one stored-choice record every product keeps                          [T2]
│   └── preference.vectors.json  "stored input -> normalised output" cases every product's normaliser runs   [T2]
│
├── systems/<id>/             one folder per design system the owner admitted (v0.1: supabase)
│   ├── system.json           id, label key, status, upstream repo + 40-hex SHA, licences as read, themes with
│   │                         their OS appearance, default theme per appearance, trademark words, admitting decision,
│   │                         the upstream paths a design study reads (for `upstream-checkout`, 4.4)
│   ├── NOTICE.txt            pin, files read, every licence that may govern, Apache-2.0 §4(b) statement of changes,
│   │                         brand boundary
│   ├── upstream/             raw declarations read at the pin, each with path:line (reader output; CI re-derives offline)
│   ├── map.json              upstream name -> role, one row per role, each with the upstream line it rests on
│   ├── fills.tokens.json     gap fills, each naming its sources/gaps.json row                                [T11]
│   └── departures.json       contrast pairs below the floor: pack, pair, measured ratio, floor, ruling, decision
├── palettes/<system>/<id>.tokens.json   colour-only overrides inside one system (R-74's axis)              [T4]
├── hybrids/<id>.json         a manifest that takes each family whole from one admitted system               [T4]
├── platforms/winforms/
│   ├── signals.json          host signals (Office's `UI Theme`, Windows app mode, contrast theme) and each source's standing
│   └── contrast-map.json     role -> SystemColors name under a Windows contrast theme      [only if the owner decides D8]
├── patterns/<id>/            native-first translation per platform, with sources                             [T9]
│
├── sources/
│   ├── register.json         every outside source: URL or repo@sha, licence exactly as written, where it was read,
│   │                         date read, what it governs (the DTCG schemas' URL and SHA-256 live here)
│   ├── precedence.json       per part and per system: the ONE source that governs it
│   ├── gaps.json             the gap register: one file, with a scope column (system, platform, Oxygen-wide)
│   └── mandates.json         the owner's deliberate changes to a system's values                             [T11]
├── decisions/                one JSON file per owner decision Oxygen rests on (his words quoted as written, where he
│                             said them, what they change, what they supersede); pointers to R-59, R-74, R-85, #1040
├── consumers/registry.json   the ONLY file that names products: repository and path of each declaration
│
├── dist/                     GENERATED, committed, compared byte for byte after CRLF -> LF
│   ├── packs/<pack-id>.tokens.json        one complete, literal DTCG file per pack; provenance in $extensions
│   ├── registry.json                      pack index: id, system, theme, appearance, palette, status, label key, aliases
│   ├── api.json                           every public name and type at this commit; input of the computed bump
│   ├── csharp/OxygenTokens.g.cs           C# 7.3 data: packs and registry, ARGB as uint, no System.Drawing
│   ├── csharp/OxygenTokens.WinForms.g.cs  generated adapter to System.Drawing.Color
│   ├── notices/supabase-NOTICE.txt        the NOTICE, travelling with the values it covers
│   └── tools/oxygen_pin.py                the bootstrap every product carries, standard library only; the build embeds
│                                          the declaration schema and the switch classes in it as data (5.3)
├── ledger/
│   ├── version.json          the one current version; written by `oxygen.py intent`, never typed
│   └── entries/<slug>.json   one per pull request: bump kind, Keep a Changelog sections, links
├── tools/
│   ├── oxygen.py             the one CLI (4.4)
│   ├── oxygen/               read, derive/<system>.py, color.py, contrast.py, emit_*.py, normalise.py, ledger.py
│   └── break_guards.py       breaks each guard on purpose; "THE GUARD IS BLIND" fails the job
├── schemas/oxygen/           JSON Schema draft-07 for every Oxygen file and for a product's declaration
├── tests/                    pytest; fixtures/packs (a probe contract and probe packs, never shipped);
│                             fixtures/goldens (the reference's verified hexes, each self-describing: formula line, inputs,
│                             method B-001, the fact id as a label only); fixtures/declarations (valid and invalid
│                             declarations both validators run, 5.3); csharp/ (compile harness)
└── .github/
    ├── workflows/ci.yml, release.yml
    ├── workflows/propagate.yml, upstream-watch.yml                                                       [T3]
    ├── pull_request_template.md
    └── ISSUE_TEMPLATE/oxygen-feedback.yml
```

Not in the tree on purpose: a vendored copy of the DTCG schemas. CI fetches them from their official
URL and checks a SHA-256 recorded in `sources/register.json`, because the DTCG repository's LICENSE.md
names two licences and does not say which covers `schemas/` (judge G6; section 7.7).

### 2.3 Who writes each part, and what checks it

| Part | Written by | Checked by |
|---|---|---|
| `contract/` | a project session, in a pull request the owner merges | its schema; the bump computed from `dist/api.json`; every pack fills every role |
| `systems/<id>/upstream/` | `oxygen.py read-upstream`, never by hand (stepped scales typed "into the test file by hand -- 43 entries, against the 607 colour literals the files below actually declare" made a guard "not a smaller check but a WRONG one", ScrapeX/tools/read_supabase_tokens.py:3-10) | the online re-read at the pin; the offline re-derivation |
| `map.json`, `fills.tokens.json` | a session: the mapping is knowledge no tool derives | every role mapped exactly once; a fill only where the map is empty, naming its gap row |
| `departures.json` | a session, from the owner's ruling | the contrast gate reads it as the floor; a pending row blocks the release; a row whose measured value fell fails; a rise passes and is listed, or fails, as Decision 3 part 2 rules |
| `sources/`, `decisions/` | a session, quoting the owner where a decision is his | one governing source per part per system; every licence names where it was read; every admitted system, mandate and departure ruling names a decision |
| `dist/` | `oxygen.py build` only | `build --check` regenerates in memory and compares; every generated body says it is generated |
| `ledger/`, `CHANGELOG.md` | `oxygen.py intent` in the pull request | the version moved by at least the computed kind; the changelog equals its rendering |
| `consumers/registry.json` | the session that onboards a product, in that product's onboarding work | v0.1, offline only: the registry validates against its schema and each entry names a repository and a path; the product's own checks validate its declaration (5.3). From T3, online: each entry's declaration exists at that path and validates, read with the writer App's installation token, which T3 installs on the products (that its Contents: write also reads is unverified, general knowledge). Reading private Xadd-in from Oxygen's CI before T3 would need a second credential stored in Oxygen, which v0.1 does not create (5.5) |

### 2.4 What arrives when (the triggers)

| Id | Trigger | What arrives |
|---|---|---|
| T1 | Xadd-in migrates its first size, radius, type size or motion (its literal guard's `Scale(n)` and font counts start to fall, XADDIN-DESIGN-REFERENCE.md:1635-1637) | the non-colour families: radius, spacing steps, type scale, control heights, dialog widths, durations and easings, each motion role with its reduced value; their `families.json` rows |
| T2 | the first product stores a user's choice (Decision 7 B brings it into v0.1) | `preference.schema.json`, `preference.vectors.json`, Oxygen's reference normaliser |
| T3 | a second product pins Oxygen, or the first update a product missed | the writer GitHub App, `propagate.yml` with its two fixture repositories, `upstream-watch.yml`, per-product usage in impact reports, the registry's online check (2.3); when the trigger is a second product, 1.0.0 is the release it first pins (Decision 9 A, by the rule in 7.4) |
| T4 | the owner rules Decision 1 and names the second look. His request of 2026-11-30 («اعمل option فى كل برنامج ...», 3.8) is already every product's ask, so nothing else is waited for | in this order, each in its own pull request: (1) Decision 1 ruled, with its follow-on rulings (3.8); (2) Q10 answered: which system, with its licence read from its repository at a pinned commit; (3) `systems/<second>/`: its reader, map, gap rows and departures, each departure ruled from pictures (M per system, Decision 1 A); (4) T2, the stored choice and its vectors (S, proposal-lean §11.2 D2); (5) the picker, in the pull request of the product that offers the look (S-M). The sizes are judgements, as in section 9. `palettes/` and `hybrids/` arrive only when he admits one |
| T5 | the first web product joins (ScrapeX, in its own session) | the CSS emitter, Supabase's `classic-dark`, the web column of `families.json`, the equivalence check against ScrapeX's `tokens.css` |
| T6 | a tool that reads DTCG resolver documents is adopted (Terrazzo, a Penpot import) | a generated `dist/oxygen.resolver.json`; `tz check` as a required oracle job |
| T7 | the first mobile product | mobile emitters (MAUI `ResourceDictionary`, Flutter `ThemeExtension`, or Style Dictionary's Compose and Swift formats) |
| T8 | two products on one platform need the same engine code | that engine as an Oxygen output, or a package in `lib/net48`, on Oxygen's version line (facts-distribution §5.1 phase 2) |
| T9 | the first pattern a project designs that would read the same in another project | `patterns/<id>/` |
| T10 | the owner chooses run-time delivery, and Xadd-in's asset manifest carries a content hash first | packs delivered at run time; a delivered pack admits no departures (judge G14; facts-runtime §1.1: `AssetService.cs` has no hash or size check) |
| T11 | the first gap fill or owner mandate on a value; a composition he chooses under Decision 3 D is a mandate row, and would bring `sources/mandates.json` into v0.1 | `fills.tokens.json`, `sources/mandates.json` |

**The first real switch, before and after** (the path of T4).
- *Before* (v0.1, with Decisions 1 A and 7 A): Xadd-in follows Office's light or dark and shows no setting; a
  second system exists only as a probe pack in Oxygen's tests (3.7).
- *After T4*: Xadd-in's Appearance setting shows Style with two neutral tiles beside Theme's Follow Office.
  Choosing the second tile repaints the add-in's own dialogs with that system's colours (its radius and
  motion too once T1 has brought those families), gives native controls its colours where Windows allows,
  keeps the `FlatStyle.System` buttons and ComboBoxes Windows' (R3), and stores
  `{ "version": 1, "system": "<second>", "theme": "follow", "palette": null, "updatedAt": <ms> }` under the
  roaming root (3.5).
  The cost is the five steps above: M for the system, S for T2, S-M for the picker, then a ruling for each
  new departure and a screenshot review for each new pack (3.7, R2).

### 2.5 What never goes in Oxygen

- A product's runtime engine (Xadd-in's theme holder and Office resolver; ScrapeX's `appearance.js`)
  until T8; a product's own decisions (Xadd-in's D6, D7, D9 stay in Xadd-in's record, which today is the
  drafts folder, in no repository: Decision 11).
- A product's labels and words: they live in its copy layer (facts-runtime §4.2, fact F-129).
- A product's barred sources: they belong in that product's design profile, section 2 "Any source
  barred from governing what the design system covers"
  (mbi-skills/skills/design-the-experience/profile-template.md:36-41; memory/all-skills-in-mbi-skills.md:20).
- A product name or path outside `consumers/registry.json`, `decisions/` (which quote where the owner
  spoke) and pinned citations of the form `Repo@sha:path:line` in `sources/register.json` and in the
  origin header of ported tool code. A pinned citation stays true; an unpinned one "is true in the
  repository it was written in and false in the next one" (mbi-skills/README.md:89-91).
- A path from one machine, a secret, a BOM (facts-precedents X7; mbi-skills/tests/test_skills.py:180).
- Findings, plans and progress: those are issues (`oxygen-feedback`, `from-project`), as ScrapeX rules
  for itself (ScrapeX/CLAUDE.md:136-139).
- Anything about component anatomy, behaviour or words, which no switch may change (3.5).

## 3. Token and theme model

### 3.1 The layers, with one direction of dependency

```
 contract/roles.json  (the only names a component may use)
        ^  every pack fills every role, or it does not exist
 system (upstream at a pin + map + fills + mandates) -> its themes (light, dark, ...)   palettes (colour only)   hybrids (by family)
        \_________________________ Oxygen's build, in a fixed and guarded order _________________________/
                                              |
                     pack = one complete, literal role set   <- the only unit a product loads
                                              |
        product declaration (offers, default, follow, switchable families)  ->  what the user can choose
                                              |
        platform overlays, above every choice: contrast theme / forced colours; reduced motion
```

| Layer | What it is | Rule | Precedent |
|---|---|---|---|
| Role | a closed, named meaning: `color.muted-foreground`, later `radius.md`, `motion.duration.200` | components name roles only: never a raw value, never a system or pack id | R-59 decision 4, still binding (ScrapeX/docs/DESIGN-SYSTEM.md:41-43); "Add-in components must consume semantic roles, not palette identifiers" (Xadd-in/docs/design-system/MBIXADDIN_GLOBAL_MAPPING.md:45) |
| System | a design system the owner admitted: upstream at a 40-hex SHA, a reader, a derive step, a map onto the roles, gap fills | complete over the contract in every theme it offers | ScrapeX's pin and reader (ScrapeX/tools/read_supabase_tokens.py:129-134, :413-421) |
| Theme ("mode" in the owner's words) | the system's own named variant with an OS appearance, light or dark | a theme is the system's, never invented by Oxygen | every Supabase theme file sets `--helpers-os-appearance: Light` or `Dark` (facts-standards §3.2) |
| Palette | colour overrides on one system's themes | colour roles only | R-74's guard, live: "A palette entry may contain nothing but colour" (ScrapeX/docs/DESIGN-SYSTEM.md:39-40) |
| Hybrid | a system assembled family by family from admitted systems | exactly one source per family; complete | the owner asked for "hybrids across them" (memory/oxygen-design-hub.md:11) |
| Pinned value | a value no pack may move (a third party's brand rule, a platform-owned colour) | identical in every pack | Google sign-in colours outside every appearance (ScrapeX/design/tokens.css:524-536) |
| Pack | `<system>.<theme>[+<palette>]`: one complete literal role set | generated, contrast-proven, stamped; the only thing a runtime loads | MAUI: one dictionary per theme "using identical key values" (facts-runtime §3) |
| Overlay | the platform's contrast theme or forced colours; reduced motion | never a choice. Reduced motion outranks every pack. A contrast theme outranks every pack and replaces every colour role with the platform's only in a product whose declaration opts in (5.1): Xadd-in's D8 option A would, and D8 is undecided (Q7) | "Contrast themes are never a 'theme'" (facts-runtime §5.3); XADDIN-DESIGN-REFERENCE.md:2168 (D8 option A), :2162-2174 (D8 has no "Decided" line, unlike D7 at :2148 and D9 at :2178) |

### 3.2 Semantic roles: the contract

- **Names are Supabase's semantic names under a family prefix**: `color.background`,
  `color.muted-foreground`, `color.border-control-hover`, `color.brand-200`. Supabase governs what it
  covers (#1040 rule 1, ScrapeX/docs/DESIGN-SYSTEM.md:10-18), the design reference already maps every
  Xadd-in colour onto these names (XADDIN-DESIGN-REFERENCE.md:1598-1611), and a documented upstream
  vocabulary is a reference where an invented one is not (the gap rule, memory/xaddin-design-system-supabase.md:13).
  The cost is named: a second system maps onto Supabase's words, and fills by the gap rule what it
  lacks (Material Web lists 23 colour roles and "no warning, success or info role", facts-runtime §4.1).
- **Frozen at the pin they came from.** An upstream rename changes the reader's map, never the role;
  renaming a role is a deliberate MAJOR (7.4).
- **Each role records** its id, family, DTCG `$type`, its meaning in one sentence with the upstream line,
  the version it arrived in, and, for a colour role, its **pairs**: every backdrop it is drawn on and
  the class of that pair (text, large text, non-text, focus, decorative). A pair lives beside its role
  because both change together, and a new role brings its contrast assertions the day it lands, as
  ScrapeX's derived list "AUTOMATICALLY adds 17 assertions in each scheme" (ScrapeX/tests/test_panel_dom.py:1358-1395).
- **Closed.** A pack defines every role and no other key.
- **A role enters only when a product consumes it**: the pull request names the product change that
  reads it. "A rule added because it sounds right" is what skill-steward refuses (facts-precedents §3.4);
  a role added for completeness is the same defect.
- **v0.1 holds 47 colour roles**: the rows of the reference's lookup table that replace something in
  Xadd-in today (XADDIN-DESIGN-REFERENCE.md:1600-1611; judge L1, G4).
  - 29 derived: `background`, `foreground`, `foreground-contrast`, `card`, `popover`, `secondary`,
    `muted`, `accent`, `tertiary`, `muted-foreground`, `tertiary-foreground`, `field`,
    `control-raised`, `primary`, `primary-foreground`, `ring`, `warning`, `warning-foreground`,
    `destructive`, `destructive-foreground`, `info`, `info-foreground`, `border`, `input`,
    `border-control-hover`, `border-warning`, `border-destructive`, `border-info`, `border-brand`.
  - 18 stepped: `brand-default`, `brand-link`, `brand-200` to `brand-600`, `warning-200` to
    `warning-600`, `destructive-default`, `destructive-200` to `destructive-600` (the reader confirms
    the steps at the pin).
  - Left out: the compat-only pair `border-overlay` and `border-stronger`, whose row replaces nothing
    today ("—", XADDIN-DESIGN-REFERENCE.md:1608), and of which Supabase says "Nothing new should reference
    them" (fact B-036); and the five derived roles no row maps (`card-foreground`, `popover-foreground`,
    `secondary-foreground`, `accent-foreground`, `control`), until a product draws one.
  - This count is the plan for v0.1; afterwards the list lives once, in `roles.json`, and nothing
    restates it ("a count is that same restatement in miniature", ScrapeX/docs/DESIGN-SYSTEM.md:47-51).
- **Generated names** follow `contract/names.json`. In C#, a colour role becomes a member of
  `ThemeColors` named by the part after the family, in PascalCase: `color.muted-foreground` →
  `ThemeColors.MutedForeground`, `color.brand-200` → `ThemeColors.Brand200`, the grammar the reference
  already chose (XADDIN-DESIGN-REFERENCE.md:1594-1611).

Illustrative entry:

```json
{ "id": "color.muted-foreground", "family": "color", "$type": "color",
  "meaning": "Secondary text: labels, hints, metadata. supabase/packages/ui/build/css/source/semantic.css@86c813ec:190",
  "pairs": [ { "on": "color.background", "class": "text" },
             { "on": "color.card",       "class": "text" } ],
  "since": "0.1.0" }
```

### 3.3 How a design system maps onto the roles

**Supabase, in four steps.**

1. **Read.** `oxygen.py read-upstream supabase` fetches only the pinned files (blobless, sparse, depth 1,
   a full SHA only, because "a branch or tag moves": ScrapeX/tools/checkout_supabase_pin.py:73-75,
   :91-96) and stores each raw declaration with its path and line in `systems/supabase/upstream/`, so
   CI re-derives offline (ScrapeX/tools/read_supabase_tokens.py:26-31, :340-349).
2. **Derive.** A Supabase theme sets a dozen numeric inputs (light 12, dark 9) and 34 roles are OKLCH
   formulas over them (supabase/packages/ui/build/css/source/semantic.css@86c813ec:144-266;
   facts-standards §3.2-3.3). DTCG has "no operation, function or expression syntax" (facts-standards
   §1.5), so `tools/oxygen/derive/supabase.py` ports each formula once, citing its line, and evaluates it
   per theme with the reference's method B-001: OKLCH clamped, Ottosson's matrices, out-of-gamut
   channels clipped, round half up, translucent roles composited from unrounded channels and rounded
   once. The stepped scales are per-theme HSL literals, taken as published
   (supabase/packages/ui/build/css/themes/light.css@86c813ec:37-59, dark.css@86c813ec:21-43, each block
   headed "Stepped numeric scales (per-theme literals; mapped in theme.css)").
3. **Map.** `map.json` names, for every role, the upstream name that fills it and the line it rests on.
   For Supabase the map is the identity on names.
4. **Fill and mandate.** A role the system does not cover gets a fill that names its gap row (source,
   licence as read, reason). A value the owner wants different gets a mandate row that names his
   decision. No fill exists in v0.1, and no mandate unless he chooses a composition under Decision 3 D.

The reader and the derive step start as ports of ScrapeX's two readers, each ported file naming its
origin as `ScrapeX@<sha>:tools/<file>`, so the code itself has a reference
(memory/xaddin-design-system-supabase.md:13).

**Until ScrapeX joins, Supabase is read in two places**: by Oxygen's ported readers, pinned in
`systems/supabase/system.json`, and by ScrapeX's own, pinned in its NOTICE (`pinned_commit()` reads the
NOTICE's `Commit` line: ScrapeX/tools/read_supabase_tokens.py:129-134; ScrapeX/design/supabase.NOTICE.txt:20).
That is one piece of knowledge in two copies, and a re-pin of either would leave Xadd-in and ScrapeX on
different Supabase commits with nothing to notice; the linkage plan named the same coupling the other way
round, "a ScrapeX re-pin would silently re-pin Xadd-in" (MBI-SKILLS-LINKAGE.md:433-434). The interim rule:
- `sources/register.json` records the pin ScrapeX's NOTICE holds, as a pinned citation
  (`ScrapeX@<sha>:design/supabase.NOTICE.txt:<line>`, which 2.5 allows), and an offline test fails when it
  differs from `system.json`'s pin;
- a re-pin of Supabase in Oxygen opens a ScrapeX issue (or waits for ScrapeX's own session), and the
  recorded row moves only when ScrapeX holds the same pin, or when the owner rules the divergence in a
  `decisions/` file;
- the end state is 8.4 step 4, where ScrapeX's readers retire into Oxygen's and Supabase is read in one
  place (R20).

**A second system** repeats the steps with its own reader and derive step, or none when its upstream
publishes literal values. Its licence is read from its own repository at the pinned commit, never
guessed (facts-precedents §7 q5). A role it lacks is filled under the gap rule, and **nothing is filled
from another system in silence**: a fill that borrows Supabase's value is a gap row naming Supabase,
and the review sees it. Until every role resolves in every theme it offers, the system is refused
whole. There are no declared role defaults: flexible's `"default": "{color.ring}"` would ship a borrowed
value that is reported but not refused, and would bring alias resolution back into the format (judge F6),
so a role a system never designed is a gap row or a refusal. A concept the second system has and Supabase
lacks enters the contract only when a product consumes it; then every system maps or fills it.

**The build composes in a fixed and guarded order, from literal files only** (judge G3): derived or
published values, then fills (only for roles the map leaves empty), then mandates (each names the role,
the value it replaces and its decision), then a palette's overrides (colour roles only). Token files
never carry curly-brace aliases, JSON Pointer `$ref` or `$extends`. A role defined twice in one layer, a
fill for a mapped role, a mandate equal to the value it replaces, or a palette key outside the colour
family fails the build, so no layer ever wins on order in silence (facts-precedents X6, mbi-skills #3).

### 3.4 Themes ("modes"), palettes, hybrids and packs

- **Themes.** A theme is the system's own: Supabase `light` and `dark` in v0.1; `classic-dark` arrives
  with ScrapeX (T5) as an explicit choice only. Xadd-in does not use it: "Supabase's classic-dark is not
  used" (XADDIN-DESIGN-REFERENCE.md:2154), and its field reads 1.00:1 on its canvas (:2158). Oxygen says
  "theme" because ScrapeX's stored `mode` already means device or manual (ScrapeX/design/appearance.js:151-152).
- **Follow.** A product never stores "dark". It stores `follow` or a theme id. `follow` takes the host's
  appearance (Office on Xadd-in, the OS or browser on the web) and picks the system's default theme for
  that appearance, as `system.json` declares it.
- **Palettes** live in `palettes/<system>/<id>.tokens.json` as colour overrides for that one system's
  themes. The pack `supabase.dark+<id>` is the theme's complete set with those colours replaced, proven
  as a pack of its own; it inherits no departure. Palettes are literal. Flexible's parametric palettes
  are not adopted: the stepped scales are per-theme literals that the formulas do not move, and R-79
  measured the wrong ink for saturated blues (judge F7; ScrapeX/docs/archive/RULINGS.md:3313-3317).
- **Hybrids** are manifests, not new values:
  `{ "id": "calm", "families": { "color": "supabase", "radius": "<system>", "motion": "<system>" }, "admittedBy": "decisions/00NN-calm.json" }`.
  Each family comes whole from one admitted system; the result must be complete; its departures are its
  own, because a focus ring from one system drawn on another system's surfaces is a pair nobody measured.
- **Pack ids are stable and grammatical**, `<system>.<theme>` or `<system>.<theme>+<palette>`. Labels are
  separate keys, so a product shows a neutral name while the stored id never changes (#740: id `supabase`,
  label "ScrapeX", ScrapeX/design/appearance.js:34-41).
- **Retired ids are aliases**, never unknowns: `dist/registry.json` carries them and every normaliser maps
  them before it falls back (ScrapeX/design/appearance.js:53-61, :143-146).

Illustrative pack fragment (fact B-009: dark `oklch(0.19 0.0025 159)` = `#131413`):

```json
{ "color": { "background": {
    "$type": "color",
    "$value": { "colorSpace": "oklch", "components": [0.19, 0.0025, 159], "hex": "#131413" },
    "$extensions": { "<reverse-domain key, Decision 6>": {
        "provenance": "derived",
        "formula": "supabase/packages/ui/build/css/source/semantic.css@86c813ec:145",
        "inputs": "supabase/packages/ui/build/css/themes/dark.css@86c813ec:1-13" } } } } }
```

`$extensions` is where DTCG lets "tools ... add proprietary, user-, team- or vendor-specific data"
(Format 2025.10 §5.2.3, facts-standards §1.2). Provenance is `published`, `derived`, `gap` or `mandate`,
as ScrapeX marks every colour today (ScrapeX/design/tokens.css:102-109).

### 3.5 The switch a user sees

**The product decides what it offers; Oxygen decides what is possible.** A product's declaration
(`oxygen.json`, 5.1) names the systems, themes and palettes it offers, its default, what `follow`
follows, and which families a switch may move.

**The controls**, one "Appearance" setting with up to three choices, each drawn only when it has two or
more options (a control with one option is the defect #1571 found, facts-precedents X4):

| Control | Options | Drawn when |
|---|---|---|
| Style (system) | the complete systems the product offers, under neutral labels from its copy layer | the product offers two or more complete systems |
| Theme | Follow (the host), then each explicit theme of the active system the product offers | the product offers an explicit theme beside Follow |
| Colour (palette) | None, then the palettes that apply to the active system and theme | two or more apply |

The option list is generated data (the product's emitted registry); the control is product code; the
words come from the product's copy layer and carry no trademark (#740; facts-precedents X13). Contrast
themes and reduced motion never appear on this screen: they belong to the operating system. Reduced motion
outranks every choice; a contrast theme does in a product whose declaration opts in (rule 1 below).

**Precedence, written once as data** (`contract/signals.json`, judge G12):
1. the platform's contrast override, **where the product's declaration opts in** (`"contrast": "platform"`,
   5.1): a Windows contrast theme (`SystemInformation.HighContrast`) or the web's `forced-colors`; no pack
   applies. A product that has not opted in skips this rule. Neither first product has decided: Xadd-in's
   D8 has three options and no ruling (XADDIN-DESIGN-REFERENCE.md:2162-2174; Q7), and ScrapeX still lists
   `forced-colors` as a gap under study (ScrapeX/docs/DESIGN-SYSTEM-SOURCES.md:214, #724);
2. the user's stored choice, normalised against the product's offers;
3. `follow`: the host's appearance through the system's default theme;
4. the product's declared default;
5. Oxygen's default: `supabase`, `follow`, no palette.
Overlays apply last: reduced motion when the platform reports it.

**The stored choice** (arrives at T2): one record on every platform,
`{ "version": 1, "system": "supabase", "theme": "follow", "palette": null, "updatedAt": 1795996800000 }`,
read through one normaliser contract held as vectors in `contract/preference.vectors.json`: an alias
first; an unknown or absent system becomes the product's default; a theme of another system becomes the
resolved system's theme with the same appearance, else `follow`; a palette of another system becomes
`null`; a newer `version` is read for the fields it knows; wrong types, `null`, a number id or an empty
object give the defaults; `updatedAt` must be a finite number of at least 0. Always against the
product's offers, never Oxygen's whole registry. Every product's normaliser runs every vector in its own
suite. That is the cure for the defect still live in ScrapeX, where the server requires `deviceColors`,
which the client stopped sending, so every real save is refused with HTTP 400 while tests that add the
key by hand stay green (ScrapeX/scrapex/webui/app.py:266, :277-278 against
ScrapeX/design/appearance.js:148-165; facts-precedents §1.6). Where the record is kept is the product's
call; for Xadd-in, a JSON file under its roaming root survives ClickOnce version isolation
(Xadd-in/mbiXaddin/Core/Paths.cs:28-34; facts-runtime §1.5), and "Follow Office" needs no storage at all.

**What a switch may change, per platform** (`contract/families.json` holds this as data, with each
class's source; a product narrows it in its declaration):

| Family | Web | WinForms, native controls | WinForms, owner-drawn | Source of the class |
|---|---|---|---|---|
| Colour | live | live for `BackColor` and `ForeColor`, which are ambient; Windows keeps drawing the `FlatStyle.System` controls, 8 assignments in Xadd-in (4 on buttons and 4 on DropDownList ComboBoxes, so 6 buttons and 5 ComboBoxes at run time through two factory methods: R3), and the scroll bars; title bars stay Windows' unless the DWM dark flag is requested (Windows 11 build 22000+) | live, when painters read the current pack in `OnPaint` | "An ambient property is a control property that, if not set, is retrieved from the parent control" (https://learn.microsoft.com/en-us/dotnet/api/system.windows.forms.control.backcolor?view=netframework-4.8); with `FlatStyle.System` "the Control.BackColor property will be ignored for button controls" (https://learn.microsoft.com/en-us/dotnet/api/system.windows.forms.flatstyle?view=netframework-4.8), which Microsoft says of buttons only, so the ComboBoxes are a screenshot check (Q5); the dark title bar attribute "is supported starting with Windows 11 Build 22000" (https://learn.microsoft.com/en-us/windows/win32/api/dwmapi/ne-dwmapi-dwmwindowattribute); facts-runtime §1.3 |
| Radius | live | none: Windows draws native corners | live (`RoundRect`, Xadd-in/mbiXaddin/Infrastructure/UI/DialogTheme.cs:140-150) | facts-runtime §4.2 |
| Motion | live | Windows' own | live once the fade reads its timing (Xadd-in/mbiXaddin/Infrastructure/UI/FluentDialog.cs:102-107) | facts-runtime §4.2 |
| Type size, spacing, control heights | live | at the next open of a surface: layout runs through `Scale(px)` at construction (DialogTheme.cs:35-43) | at the next open | facts-runtime §4.2 |
| Type family | live if the font is loaded | never in Xadd-in: static Segoe UI is decided (XADDIN-DESIGN-REFERENCE.md:2178), and a private font loads into EXCEL.EXE | never in Xadd-in | facts-runtime §4.2 |
| Elevation | live | the DWM shadow only | live between systems that share an elevation model | facts-runtime §4.2 |
| Icons | a data swap with a coverage test | ribbon images are Office's | a data swap | facts-runtime §4.2 |
| Anatomy, behaviour, words | **never** | **never** | **never** | "It is X's look, not X" (facts-runtime §4.3) |
| Pinned values, the contrast override | **never** | **never** | **never** | facts-precedents U4; facts-runtime §5.3 |

Mobile follows the web column (MAUI `DynamicResource`, Flutter `ThemeData`), with type and spacing at the
next layout (facts-runtime §3, §4.2). A declaration that promises an impossible switch (for example a
WinForms product declaring type family as live) fails the product's offline check, with the reason and
its source.

**What "switch to system X" honestly means in Xadd-in**: X's colours, radius and motion on the add-in's
own painted surfaces; X's colours on native controls where Windows allows; Windows' anatomy, behaviour
and button order everywhere. "It is X's look, not X" (facts-runtime §4.3). The partly dark add-in
(dark dialogs, light native buttons and scroll bars) is a cost native-first accepts and names (facts-runtime §1.3).

**The mechanism per platform**, all product code that reads the generated packs:
- **WinForms (Xadd-in).** One `ThemeService.Current` holding an immutable pack and a `ThemeChanged`
  event; build and validate the new pack, then swap, so a failure leaves the old one painting; set
  `BackColor`, `ForeColor` and `Font` on each host; `Invalidate(true)`; hand controls new fonts and
  dispose the old; rebuild the IE inspector's CSS string from the current pack, since it takes no CSS
  variables (Xadd-in/mbiXaddin/UI/TaskPane/EtlStyles.cs:24); read Office's theme when a dialog opens and
  when a pane activates (D7; facts-runtime §1.2). Today's `static readonly` colours cannot switch by
  construction: "You can't assign a readonly field after the constructor finishes"
  (https://learn.microsoft.com/en-us/dotnet/csharp/language-reference/keywords/readonly; DialogTheme.cs:45-64).
- **Web (T5).** `data-system` and `data-theme` on `<html>`, set by a classic script in `<head>` before the
  stylesheets; one generated block per offered pack; `color-scheme` from the pack's appearance, so native
  scroll bars and form controls follow (facts-runtime §2.1-2.2).
- **Mobile (T7).** One MAUI `ResourceDictionary` per pack "using identical key values", consumed by
  `DynamicResource`; Flutter `ThemeData` plus a `ThemeExtension` (facts-runtime §3).

### 3.6 Adding, changing and removing a look

| The owner wants to | What is edited | Release | What only he decides | What proves it |
|---|---|---|---|---|
| change a colour everywhere, on purpose | one row in `sources/mandates.json` and its `decisions/` file; never the derived file | MINOR | the mandate | the contrast of every pack the role touches, posted on the pull request |
| follow Supabase to a newer commit | `oxygen.py read-upstream supabase --ref <40-hex>` rewrites `upstream/`; the build rewrites the packs; the diff shows every value that moved | MINOR (PATCH when it only restores a cited value) | the re-pin: "The basis moves only by a deliberate re-pin, never by following master" (ScrapeX/docs/DESIGN-SYSTEM-SOURCES.md:20) | the fixture check, the goldens; every departure resting on the old values re-opened, as design-the-experience requires (mbi-skills/skills/design-the-experience/SKILL.md:61-62); until ScrapeX joins, the cross-pin test of 3.3 fails until ScrapeX holds the same pin or he rules the divergence, and the re-pin opens a ScrapeX issue |
| offer users a colour variant | `palettes/<system>/<id>.tokens.json` and the admitting decision | MINOR | admission; the new packs' departures | the colour-only guard; contrast of each new pack |
| offer users a different system | `systems/<id>/` (reader, map, fills, NOTICE, departures) and the admitting decision | MINOR | admission; his rulings on Decision 1; the new departures | completeness, provenance, contrast; the licence read at the pinned commit |
| compose a hybrid | `hybrids/<id>.json` and the admitting decision | MINOR | admission | one source per family; completeness; contrast |
| add a role components can read | `contract/roles.json`; every system maps or fills it | MINOR | merging the pull request that consumes it | completeness; the new pairs' contrast |
| give one product another default or offer | that product's `oxygen.json` only | none in Oxygen | that product's pull request | the product's offline check validates the declaration |
| remove a look | `status: deprecated` with a replacement and a removal version (hidden from new choices, still loads for those who chose it); then removal, its id kept as an alias | MINOR, then MAJOR at least one minor later | both steps | alias tests and vectors; no stored-preference migration, as R-85's deletion of three palettes needed none (ScrapeX/docs/archive/RULINGS.md:3802-3810) |
| rename or remove a role | `"$deprecated": "Use <role>; removal in <version>"`; C# `[Obsolete]` (warning CS0618); then removal | MINOR, then MAJOR | both steps | the computed bump refuses a lower kind; the compiler names every use |

When a user's chosen look is removed, the product says so once, with the one control that picks another
look (memory/automate-the-obvious.md:13).

### 3.7 How each piece is proven

Every parametrised test asserts that it found at least a floor of items, because "a glob that matches
nothing turns the whole file green" (mbi-skills/tests/test_skills.py:25-27), and `tools/break_guards.py`
breaks each guard on purpose and fails on "NOTHING — THE GUARD IS BLIND", as mbi-skills' own does
(mbi-skills/tools/break_guards.py:82). Test cases are read from the source files, never from a third
hand-written list (ScrapeX/tests/test_the_appearance_registry_agrees_across_both_surfaces.py:31-33).

**Values against their sources**

| Test | Proves |
|---|---|
| the upstream fixture is what the pin says (needs the network; runs when the reader or the fixture changes) | the stored raw declarations equal Supabase's files at the SHA in `system.json`; any other ref is refused (ScrapeX/tools/read_supabase_tokens.py:413-421) |
| the derivation reruns offline | the packs regenerate byte for byte from the fixture, with no network |
| the derivation reproduces the reference | every derived role, light and dark, equals the design reference's verified hex (facts B-009 to B-028, B-M1-001, B-M1-002, method B-001), copied into `tests/fixtures/goldens/`. Each golden describes itself, because the drafts folder is in no repository (Decision 11): role, theme, expected hex, the formula's line (`supabase/packages/ui/build/css/source/semantic.css@86c813ec:<line>`), the inputs' lines in the theme file, and the method written out (OKLCH clamped, Ottosson's matrices, out-of-gamut channels clipped, round half up, translucent roles composited from unrounded channels and rounded once). So a golden rests on Supabase at the pin; its fact id is a label, never its proof |
| every value says where it came from | provenance is `published`, `derived`, `gap` or `mandate`; a derived value names its formula's line at the pin; a gap or mandate names its register row |
| one pin everywhere | the SHA in `system.json` equals the NOTICE's `Commit` line and every `@<sha>` citation in Oxygen (ScrapeX/tools/read_supabase_tokens.py:129-134) |
| the NOTICE lists exactly the files the reader reads | the attribution covers every file read (ScrapeX/design/supabase.NOTICE.txt:38-39) |

Named edge cases, one test each, all measured at the pin: lightness above 1 clamps to white in light
(B-012 to B-014); an on-colour ink slightly outside sRGB is clipped (B-028); translucent roles composite
from unrounded channels, where rounding first moves 19 composites by one unit (B-001); an input a theme
omits falls back to `:root` (B-M1-002); `:root` does not equal dark (B-006); `--warning-default` is
commented out in light (B-039); `--color-brand` is not `--primary` (B-044) (facts-standards §3.5, §4.5).

**Contrast** (WCAG 2.2 is the gap source, since Supabase states no threshold: facts-runtime §0, §5.1)

- For every pack in the registry and every pair the contract declares: text at least 4.5:1, large text
  3:1, non-text and focus 3:1 (SC 1.4.3, SC 1.4.11, "W3C Recommendation 12 December 2024",
  https://www.w3.org/TR/WCAG22/), with the ratio "(L1 + 0.05) / (L2 + 0.05)" on the rounded 8-bit hex.
  A translucent role is composited over every backdrop it is drawn on and the worst result counts ("a
  translucent fill is held to the backdrop it reads worst on", ScrapeX/tests/test_panel_dom.py:1322-1329).
- **Or** a composition of the system's own values that passes, recorded as a mandate row, or a departure
  row for that exact pack and pair, at its measured value, with the owner's ruling (Decision 3). A
  departure is never inherited by another pack or system (facts-runtime §5.2). A fall below its measured
  value fails. What a rise does is his choice, Decision 3 part 2: under ScrapeX's ruled precedent the
  measured value is a floor, "A move upward passes: the floors stay floors (#710), and raising a ruled value
  is his call, not a failure" (ScrapeX/tests/test_panel_dom.py:1508-1511), and the pull request lists the
  rise for him; under judge G11 a departure "is re-ruled whenever its measured value moves, worse or better"
  (judge G11), so a rise fails as stale until he re-rules it. A pending row blocks the release; a deleted
  assertion is never the fix, because "a deleted assertion is a number nobody can find again"
  (ScrapeX/tests/test_panel_dom.py:1504-1530).
- A decorative pair (a hairline that is not the only mark of a boundary) is measured and reported, never
  asserted, and a change of class shows in the pull request (XADDIN-DESIGN-REFERENCE.md:1788).
- Known before v0.1 is written: Supabase's own light focus ring measures 1.47:1 on the background (dark
  3.55:1), and every control boundary is under 3:1 in both themes, for example input over field at
  1.44 light and 1.38 dark (facts-runtime §5.2). Text pairs fail too: in light the warning hue as text
  (T21, 2.89:1) and on its tint (T35, 2.73:1) and brand-default as text (T24, 1.96:1), and menu shortcut
  text in both themes (T39, 3.19:1 light, 4.02:1 dark) (XADDIN-DESIGN-REFERENCE.md:1763, :1766, :1777, :1781,
  :1823-1829). Whichever of those pairs the contract keeps need Decision 3 before the first tag.

**Focus.** The ring is one role per pack, measured against every backdrop it meets at 3:1 or a ruled
floor. Supabase's accessibility page sets one shared focus colour that variants never change, and
says "Do not animate the focus indicator" (supabase/apps/design-system/content/docs/accessibility.mdx@86c813ec:28,
:77-78; facts-runtime §0, §2.2), so the contract has no per-variant ring role. Focus geometry (width, offset) arrives
with the non-colour families (T1). A native control left as the platform draws it falls under WCAG's
user-agent exception; once a pack recolours it, its contrast is the pack's (facts-runtime §5.1).

**Reduced motion** (arrives with the first motion role, T1). Every motion role carries its reduced value
in the contract; a test asserts that every motion role in every pack has one, no longer than its normal
value, and that the platform's setting outranks every choice. The source is a gap: Supabase only turns its
shimmer off (supabase/packages/config/css/utilities.css@86c813ec:176-182), so WCAG 2.2 SC 2.3.3 and the
platform settings govern (`prefers-reduced-motion`; `SPI_GETCLIENTAREAANIMATION`; facts-runtime §5.3).
How Xadd-in's own motions obey is its decision D37, still open (XADDIN-DESIGN-REFERENCE.md:2590).

**Structure, and N systems proven before a second exists**

| Guard | Fails when |
|---|---|
| every pack fills every role | a pack lacks a role or carries a key outside the contract |
| a palette may change nothing but colour | a palette touches another family (R-74's guard, carried over in meaning) |
| a hybrid takes each family from one admitted system [T4] | a family has no source or two |
| pinned values are identical in every pack | any pack moves one |
| every system, palette and hybrid has an admitting decision | its `decisions/` file is missing (this makes his decision visible in the pull request; it is not a lock, judge A13) |
| one governing source per part per system | a part has none or two |
| every licence says where it was read | a licence has no location, or an ambiguous one names a single candidate |
| no product name or path in portable files | outside the exemptions of 2.5; the names are read from `consumers/registry.json` |
| ids are unique and aliases resolve | an id is defined twice, an alias points at nothing, or aliases form a cycle |
| labels carry no trademark | a system's trademark word appears in a label key or fallback (#740) |
| only Oxygen's DTCG subset | a token file uses an alias, `$ref` or `$extends` |
| `dist/` is current; every generated body says it is generated | `build --check` differs after CRLF → LF; a body lacks its header (ScrapeX/tests/test_design_system.py:21-83) |
| the bootstrap's declaration check agrees with the schema | the bootstrap's standard-library validator and jsonschema disagree on any declaration in `tests/fixtures/declarations/` (valid ones, and invalid ones that each break one rule); or the declaration schema uses a keyword outside the subset the standard-library validator implements, so the build refuses to embed it (5.3) |

**Probe packs** in `tests/fixtures/packs/` (judge G9) run against a probe contract that has a colour role
and a non-colour role. v0.1 holds judge G9's four: a second complete system (resolves, and a probe
declaration offering both gets a two-entry Style list); a palette on Supabase (resolves as its own pack,
contrast-tested); a system missing one role (refused whole, not merged role by role); a palette with a
radius key (refused). It adds one probe G9 does not list, a system without an admitting decision
(refused), because it exercises the admission guard v0.1 already has on a second system and needs no new
machinery. The hybrid probe, a hybrid with one family from two systems (refused), arrives with hybrids at
T4, so v0.1 builds no hybrid composition. A guard asserts that no probe ever reaches `dist/` or a product.
So the system and palette axes are tested in v0.1 while every product still offers one look.

**In each product** (only what the product alone can prove; value correctness and contrast are proved
once, in Oxygen): its offline and online checks (5.3); its normaliser against every vector (T2); its
picker lists exactly the complete packs its declaration offers, and no control has one option; its host
signals (for Xadd-in, Office's `UI Theme` absent, 0, 3, 4, 5, 6, 99 and a non-DWORD: facts-runtime §1.6);
where its declaration opts in (5.1), the contrast override wins over every choice, and where it does not,
the test asserts what the product declared instead (the packs still paint under a contrast theme), so the
behaviour is tested either way and changes only with the declaration; no view writes a literal colour or
size (the reference's literal guard, XADDIN-DESIGN-REFERENCE.md:1639-1646).

**The matrix cost, stated before it grows.** Packs = for each offered system, its offered themes × (1 +
its offered palettes). v0.1 has two packs; the reference records 40 text pairs and 32 non-text pairs
(XADDIN-DESIGN-REFERENCE.md §8.2 T1-T40, §8.3 N1-N32), so at most 144 checks, computed in milliseconds.
The real cost is the owner's rulings and a screenshot review per new pack; every added choice multiplies
both, as R-85 measured: "168 executions over 8 states → 21 over 2" (ScrapeX/docs/archive/RULINGS.md:3810).

### 3.8 R-74 and R-85, put to the owner as a decision

The owner asked that this history be put to him, "don't overturn or keep it silently"
(memory/oxygen-design-hub.md:15). This blueprint decides nothing on his behalf.

| Ruling | What it decided | His words, as recorded | Status today |
|---|---|---|---|
| R-73 (2026-08-28) | an appearance is a WHOLE design system, tokens plus component rules | «ولكن لن يكون الوان فقط بل design system كامل»; «الكامل: التوكنز + قواعد المكونات» (ScrapeX/docs/archive/RULINGS.md:2837-2838, :2859-2860) | its per-palette design axis was superseded the same day by R-74 (:2867-2875) |
| R-74 (2026-08-28, general) | the Supabase design system is THE design system; "The only thing a user chooses is COLOUR"; colour themes "must not change the design system" (:2952-2963) | «واى تعارض معاها يلغى»; «whatsapp, github الوان theme يمكن اختيارها بواسطة المستخدم فتعدل على الالوان فقط لا تعدل على design system» (:2939-2946) | part 1 stands through #1040; parts 2-4 superseded by R-85; its guard "A palette entry may contain nothing but colour" still stands (ScrapeX/docs/DESIGN-SYSTEM.md:39-40) |
| R-85 (2026-08-31, general) | Supabase exactly; `supabase` the only colour choice; "exact" means the value layer, Arabic exempt | «عدل اى قرار يتعارض مع هذا النظام»; «احذف الثلاثة وابق supabase وحده» (:3766-3770); «القيم فقط، والعربية استثناء» (:3868) | corrected by #1040 (values and components; Arabic a gap), but "There is one colour choice" still stands (ScrapeX/docs/DESIGN-SYSTEM.md:35-38) |

**What R-74 measured, and what it ruled.** On R-73's engine `supabase` received the design system
and the other three choices "fell back to `design/tokens.css` — which still held the pre-Supabase shape and
type" (ScrapeX/docs/archive/RULINGS.md:2965-2970). R-74 has two halves, and both are on the record. It
reacted to that measured failure: "Three of the four colour choices lost the design system entirely ...
That is precisely what part 3 forbids, and it is why this ruling exists" (:2979-2981). And it ruled the
system itself out of the user's choice: "The Supabase design system is THE design system. Not an option, not
a palette, not one entry among three" (:2954-2955), in his words «يعنى design system هو supabase ولكن قد
ضفنا له استثناء 3 palette الوان واتساب وجت هب و device» (:2945-2946). Decision 1's option A keeps the first
lesson (a pack is complete or refused, P4) and reverses the second (a system becomes a choice, against
part 1, which the table above shows still standing through #1040); only he can say which half he still
holds.

**How the requirement of 2026-11-30 collides with them**, in his words «اعمل option فى كل برنامج ابنيه ان
المستخدم يقدر يغير طريقة العرض ل نظام مختلف»:
- it **reverses R-85's single choice**: more than one choice exists again;
- it goes **past R-74, not back to it**: a user-selectable SYSTEM is the axis R-73 built and R-74 removed;
- it **collides with #1040 rule 3** and its Barred line, "Carbon, Material 3, Polaris, Atlassian, GOV.UK
  and Office cannot govern anything Supabase covers" (ScrapeX/docs/DESIGN-SYSTEM-SOURCES.md:260), the
  moment a second system is offered;
- it needs **R-59 decision 5 superseded**, "Shared inside ScrapeX is not a global mbiX contract"
  (ScrapeX/docs/archive/RULINGS.md:2438-2439), before ScrapeX's design layer becomes Oxygen output.

**No design satisfies the new requirement, R-74 parts 2-3 and R-85's single choice at once.** A design
that claims to is hiding one of them.

**What this blueprint does until he rules.**
1. It keeps R-74's protection twice: palettes stay colour-only (3.4), and a pack is complete or refused
   (P4), so no user can ever land on "the old 9px radius".
2. It makes the unit of choice a pack, so a system switch replaces every role at once, never some: R-73's
   "not colours only" made safe by R-74's lesson. It cannot deliver R-73's "component rules" half: under
   native-first a switch never changes anatomy or behaviour (3.5).
3. It behaves like R-85: v0.1 admits one system, every product offers one, no picker is drawn (X4).
4. It cannot re-scope #1040 for him and does not route around it: no second system enters Oxygen
   without an admitting decision file that only his merge adds.
5. It touches nothing in ScrapeX. R-74's guard lives in ScrapeX's test file, and "the ruling has to
   change in that file, by the owner's decision, not around it" (facts-runtime §4.4). `decisions/` in
   Oxygen records R-59 decision 5, R-74, R-85 and #1040 as pointers to their originals, each with the
   status "not yet ruled for Oxygen", never restated.

**The decision itself is Decision 1 in section 9**: whole-system packs offered per product (recommended),
the same systems in every product, or colours only; and, whichever he picks, the follow-on rulings each
waits for its trigger.

## 4. Formats, tools and platform outputs

### 4.1 Formats

| Format | Used for | Status or licence, as published | Source |
|---|---|---|---|
| DTCG Format and Color modules 2025.10 | every token file: packs, palettes, fills | "Final Community Group Report"; "It is not a W3C Standard nor is it on the W3C Standards Track"; "This specification is considered stable"; under the W3C Community Final Specification Agreement, it "can be freely implemented ... without licensing barriers" | https://www.w3.org/community/reports/design-tokens/CG-FINAL-format-20251028/ ; https://www.designtokens.org/tr/2025.10/color/ ; https://www.designtokens.org/faq/ (facts-standards §1.1) |
| DTCG Resolver module 2025.10 | not authored; a generated export at T6 | the same status; `"version"` must be `"2025.10"` (the official schema's `"const"`) | https://www.w3.org/community/reports/design-tokens/CG-FINAL-resolver-20251028/ ; https://www.designtokens.org/schemas/2025.10/resolver.json (facts-standards §1.6) |
| DTCG JSON Schemas 2025.10 | validating every token file in CI | fetched from the official URL, checked against a SHA-256 recorded in `sources/register.json`, never vendored: the repository's LICENSE.md licenses reports under "the W3C Software and Document License" and says "Contributions to Test Suites and Other Software are made under the W3C 3-clause BSD License", and does not say which covers `schemas/` | https://www.designtokens.org/schemas/2025.10/format.json ; https://raw.githubusercontent.com/design-tokens/community-group/main/LICENSE.md (read in this run: proposal-lean W5, proposal-automated N14) |
| JSON and JSON Schema draft-07 | Oxygen's own files and each product's declaration | draft-07 is the draft the official DTCG schemas use | facts-standards §1.6 |
| C# 7.3 | generated data for .NET Framework 4.8 products | ".NET Framework \| all \| C# 7.3" is the default; "Don't set the LangVersion element to latest" | https://learn.microsoft.com/en-us/dotnet/csharp/language-reference/language-versioning ; https://learn.microsoft.com/en-us/dotnet/csharp/language-reference/configure-language-version (judge §2; proposal-automated N14) |
| CSS custom properties (T5) | one block per offered pack | "W3C Candidate Recommendation Snapshot, 16 June 2022" | https://www.w3.org/TR/css-variables-1/ (facts-runtime §2.1) |
| SemVer 2.0.0; Keep a Changelog 1.1.0 | versions; `CHANGELOG.md` | MINOR "MUST be incremented if any public API functionality is marked as deprecated"; "Keep an Unreleased section at the top" | https://semver.org/ ; https://keepachangelog.com/en/1.1.0/ (facts-distribution E19, E20) |

### 4.2 The part of DTCG Oxygen writes

- **Used:** `$value`, `$type`, `$description`, `$deprecated`, `$extensions`; groups by family; colours as
  `colorSpace`, `components`, optional `alpha`, and `hex`, which "MUST be formatted in 6 digit CSS hex
  color notation" (facts-standards §1.3); `dimension` and `duration` objects; `cubicBezier`; `number`.
- **Not used:** curly-brace references, JSON Pointer `$ref`, `$extends`, authored resolver documents.
  Every value is a literal (judge G3).
- **Why that makes an own generator safe here.** facts-standards rated an own generator "High" risk
  because it "re-implements alias resolution (curly braces and JSON Pointer), `$extends`, resolver order
  and validation" (facts-standards §4.3, B3). Oxygen removes those features from its files instead of
  re-implementing them, and the official schema checks every file in CI (judge L6, S1). Any DTCG tool can
  read the packs as they are, so a later move to Terrazzo or Style Dictionary costs only the emitters.
- **Colour.** `colorSpace` is the upstream's own (`oklch` for Supabase's derived roles, `hsl` for its
  stepped scales); `hex` is what every emitter uses; `alpha` carries translucency.
- **`$extensions`** uses one reverse-domain key, as the format recommends ("The reverse domain name
  notation is recommended for this purpose", Format §5.2.3, proposal-lean W2); which key is part of
  Decision 6.

### 4.3 Tools, with licences as read

Nothing below ships inside a product; products receive generated files only.

| Tool | Role in Oxygen | Version | Licence, read from the source | Runs |
|---|---|---|---|---|
| CPython | every Oxygen tool and the bootstrap; the standard library only on every path a product runs | 3.14 in Oxygen's CI, as `ScrapeX/.python-version:1` and the owner's 3.14.10 (judge §2); the bootstrap and the emitters are also tested on 3.12, which GitHub's images ship ("Python 3.12.10" on Windows 2022, "Python 3.12.3" on Ubuntu 24.04) | "Python software and documentation are licensed under the Python Software Foundation License Version 2" (https://docs.python.org/3/license.html) | the owner's PC; CI |
| pytest | Oxygen's test suite | 9.1.1, pinned exactly as ScrapeX pins it (ScrapeX/.github/workflows/ci.yml:123) | "The MIT License (MIT)" (https://raw.githubusercontent.com/pytest-dev/pytest/main/LICENSE) | Oxygen CI |
| jsonschema | validating files against the DTCG and Oxygen schemas | 4.26.0 | `license_expression: MIT` (https://pypi.org/pypi/jsonschema/json); COPYING: "Copyright (c) 2013 Julian Berman. Permission is hereby granted, free of charge" | Oxygen CI only |
| .NET SDK | compiling the generated C#: `net48` at LangVersion 7.3, and `net8.0` | the SDK on the runner image, through actions/setup-dotnet | "The MIT License (MIT)" (https://raw.githubusercontent.com/dotnet/sdk/main/LICENSE.TXT) | Oxygen CI |
| Microsoft.NETFramework.ReferenceAssemblies | lets the `net48` compile run on a hosted runner: "In scenarios where the matching developer pack can't be installed on the computer, you can build against reference assemblies distributed via a NuGet package instead", and "SDK-style projects include this reference by default" (https://learn.microsoft.com/en-us/dotnet/framework/migration-guide/reference-assemblies, read in this run) | 1.0.3 | its licence link (https://www.nuget.org/packages/Microsoft.NETFramework.ReferenceAssemblies.net48/1.0.3/License) points to https://github.com/Microsoft/dotnet/blob/master/LICENSE, which reads "The MIT License (MIT)", "Copyright (c) 2019 Microsoft" (read in this run) | Oxygen CI only |
| GitHub CLI | releases (`gh release create --verify-tag --notes-file`), pull requests (`gh pr create -R`), issues | preinstalled on both images (2.105.0) | "MIT License Copyright (c) 2019 GitHub Inc." (https://raw.githubusercontent.com/cli/cli/trunk/LICENSE) | CI; sessions |
| actions/checkout, actions/setup-python, actions/setup-dotnet | workflow steps both products already use (ScrapeX/.github/workflows/ci.yml:92) | pinned per workflow | each "The MIT License (MIT)" (the raw LICENSE of each repository) | CI |
| actions/create-github-app-token (T3) | one-hour tokens for the update bot ("The installation access token will expire after 1 hour", facts-distribution E30) | pinned | "The MIT License (MIT)" (https://raw.githubusercontent.com/actions/create-github-app-token/main/LICENSE) | Oxygen's release workflow |

Each licence above was read on 2026-11-30 from the URL given: by this blueprint where it says "read in this
run", otherwise by the proposals' authors in this same run (proposal-automated, Sources; proposal-lean, W3-W5).

**Not chosen now, each with the trigger that re-opens it**

| Tool | Licence (sourced) | Why not now | Re-open at |
|---|---|---|---|
| Terrazzo 2.11.0 | MIT, "MIT License Copyright (c) 2021 Drew Powers" (facts-standards §2.0) | it brings Node.js, which is not installed on the owner's machine (judge F1); its strength is the resolver, which Oxygen does not author; a C# output would still be Oxygen's own plugin | T5 or T6: a web product wants its CSS or Tailwind plugins, or a resolver-reading tool is adopted; first as a `tz check` oracle ("Validate a given tokens JSON meets the DTCG specification", facts-standards §2.2) |
| Style Dictionary 5.8.0 | Apache-2.0 (facts-standards §2.0) | Node.js 22 or later, while ScrapeX's CI sets Node 20 (ScrapeX/.github/workflows/ci.yml:107-109); the resolver is not in core (issue #1590); no C# format | T7: a mobile product needs its built-in Android, Compose, Swift or Flutter formats, fed with Oxygen's literal packs |
| Tokens Studio | plugin MIT; "Themes management" is a paid feature (facts-standards §2.3) | nobody authors tokens in Figma | a designer who does not write code joins |
| TokenScript | MPL-2.0; "This is an early public release" (facts-standards §2.3) | not part of DTCG | not advised |
| Penpot | MPL-2.0 (facts-standards §2.4) | an authoring tool, not a generator | a designer joins |
| Json.NET Schema | "GNU Affero General Public License" or commercial (facts-runtime §1.1) | must never ship in a product | never in a product; CI validates with jsonschema |
| Renovate, Dependabot | Renovate AGPL-3.0, used as a service (facts-distribution E25); Dependabot has no custom-file ecosystem (E27) | neither moves a pin file and regenerates the outputs in one pull request (facts-distribution §2.2) | the owner prefers a pull bot to the push bot |

### 4.4 The one CLI and the bootstrap

`python -I tools/oxygen.py <command>` inside Oxygen. Every command a workflow runs is tested as a process
that must exit non-zero on failure ("A script a workflow runs gets a test that runs it as a process and
sees it exit non-zero", ScrapeX/CLAUDE.md:104). Marks as in 2.2: an unmarked command is in v0.1; a
**[Tn]** command or kind arrives at its trigger, so v0.1 builds only what Xadd-in's first need uses.

| Command | Does | Refuses (non-zero exit) |
|---|---|---|
| `read-upstream <system> [--ref <40-hex>]` | fetches the pinned files and rewrites `systems/<id>/upstream/` | a ref that is not a full SHA; a cache left at another commit or half filled (ScrapeX/tools/checkout_supabase_pin.py:73-75, :80-88) |
| `upstream-checkout <system> [--path <p>]...` | checks the system's upstream out for a design study to search: blobless, sparse, one commit deep, at the pin `system.json` records, holding the study paths `system.json` lists plus any `--path`, into `~/.cache/oxygen/upstream/<system>-<sha12>`, outside every repository "so a checkout can never be committed by accident"; ported from ScrapeX's tool, its header naming the origin `ScrapeX@<sha>:tools/checkout_supabase_pin.py` (ScrapeX/tools/checkout_supabase_pin.py:1-12, :40-55) | a pin that is not a full SHA; a cache at another commit or half filled (ScrapeX/tools/checkout_supabase_pin.py:73-75, :80-88) |
| `derive <system>` | evaluates the ported formulas per theme | an input a theme omits with no `:root` fallback; a formula without its citation |
| `build [--check]` | writes `dist/`; with `--check`, regenerates in memory and compares after CRLF → LF | any difference; a lost README marker (ScrapeX/tools/sync_design_assets.py:212-220) |
| `emit --declaration <file> --out <dir>` | writes exactly what one declaration offers: what a product's `sync` runs | a declaration that fails its schema or promises an impossible switch class |
| `check` | every guard, locally, exactly as CI runs them | any guard red |
| `intent --kind patch\|minor\|major [--to 0.1.0\|1.0.0] --summary <text>` | writes a ledger entry with the kind, sets `ledger/version.json` from `main`'s version by the rules of 7.4 (at 0.0.0 the number stays until `--to 0.1.0`; while the major is 0, a MAJOR raises the middle number and a MINOR or PATCH the last; `--to 1.0.0` leaves 0.y.z), re-renders `CHANGELOG.md` | a kind lower than the one computed from the `dist/api.json` diff against `main`; `--to 0.1.0` from any version but 0.0.0; `--to 1.0.0` in a pull request that does not add a second product to `consumers/registry.json` |
| `scaffold role\|gap\|system`; `palette\|hybrid` [T4]; `pattern` [T9]; `mandate` [T11, or v0.1 if Decision 3 D yields a composition]; `output` [T5, T7: a new emitter] | creates the entry with every required field empty and marked | (the fields stay red until filled) |
| `impact` | per output, every generated name whose value changed; per product at T3 | — |
| `find <words>` | searches roles, registers and patterns at a pin | — |
| `feedback` | files an `oxygen-feedback` issue, or writes `~/.claude/oxygen-inbox/` when GitHub is unreachable | — |
| `triage` [the first time the owner asks for a triage, 6.4] | prints open issues and inbox items as one table for the owner | — |
| `onboard <product>` | prints the declaration skeleton, the bootstrap, the CI job and the profile template a session adds to a new product, in that product's own pull request | a declaration that fails its schema |
| `release --dry-run` | prints what the release would tag | a pending departure; ledger entries after the last tag while `version.json` still equals it (judge A14 fix); the version 0.0.0 |
| `propagate --dry-run` [T3] | prints the pull requests the bot would open | — |
| `break-guards` | breaks each guard in a scratch copy and names the test that caught it | a blind guard; being run in the clone a session reads (facts-precedents §3.5) |

**Why `upstream-checkout` is Oxygen's.** A design study greps the upstream's components, docs and
application sources, which a fixture does not hold (ScrapeX/tools/checkout_supabase_pin.py:3-7), and Oxygen
stores only the reader's declarations in `upstream/`. ScrapeX's tool already takes `--commit` (:103), so a
session could hand it Oxygen's pin, but by default it reads ScrapeX's own NOTICE (:33, :109) and caches
under `~/.cache/scrapex` (:52-55): option (a) of the linkage plan, whose cost it names, "a ScrapeX re-pin
would silently re-pin Xadd-in" (MBI-SKILLS-LINKAGE.md:432-436). Read from `system.json`, the pin a study
uses is the one at the project's own Oxygen pin, in every project.

**The bootstrap** `tools/oxygen/oxygen_pin.py`, in each product, standard library only, so a C#
repository needs no package install. Four commands: `fetch` (Oxygen at the pin into
`~/.cache/oxygen/<sha12>`, outside every repository "so a checkout can never be committed by accident",
blobless, sparse and one commit deep: ScrapeX/tools/checkout_supabase_pin.py:9-12, :52-55);
`check --offline|--online` (5.3); `sync` (runs the pinned Oxygen's `emit` with the product's declaration
and writes each header); `pin --tag <vX.Y.Z> | --sha <40-hex>`. Everything else a session needs runs from
Oxygen's own CLI at the pin, so the code copied into products stays four commands long, and the online
check proves even that copy equals Oxygen's.

### 4.5 Colour and contrast arithmetic, each with its reference

- **OKLCH to sRGB.** Ottosson's OKLab: "The code is available in public domain ... It is also available
  under an MIT licensee" (https://bottosson.github.io/posts/oklab/). CSS Color 4, a "W3C Candidate
  Recommendation Draft, 23 November 2026", carries "§ 19 Sample code for Color Conversions" under
  "permissive document license rules", the W3C Software and Document License
  (https://www.w3.org/TR/css-color-4/). `tools/oxygen/color.py` implements the reference's method B-001
  once and is golden-tested against the reference's verified hexes.
- **A known uncertainty, carried as a test.** B-001 clips out-of-gamut channels, while CSS Color 4 maps
  gamut by "constant-lightness, constant-hue chroma reduction in the OkLCh color space" (proposal-flexible
  §17.3). One role is out of gamut at the pin (B-028). Whether Ottosson's matrices and CSS Color 4's
  "recalculated for 64bit precision" ones ever round a channel differently is unverified; the goldens
  decide, and `color.py` names the set it uses (proposal-lean §5.2; judge R8).
- **Contrast.** "(L1 + 0.05) / (L2 + 0.05)" with WCAG 2.2's sRGB linearisation
  (https://www.w3.org/TR/WCAG22/, facts-runtime §5.1), as ScrapeX implements it
  (ScrapeX/tests/test_panel_dom.py:1247-1257).
- **Rounding.** CSS rounds half away from zero and Python ties to even, measured on real literals
  (ScrapeX/tools/read_supabase_tokens.py:153-198). B-001's round half up agrees for positive channels;
  Python's `round()` is never used for a channel.

### 4.6 Platform outputs

**WinForms, for Xadd-in (v0.1).**

| Output | Holds | Why this shape |
|---|---|---|
| `OxygenTokens.g.cs` | namespace `Oxygen.Tokens`: a `ThemeColors` class with one read-only member per colour role, ARGB as `uint`; a `Pack` per offered pack (id, system, theme, appearance, label key, colours); the registry of offered packs, the default and the aliases | pure data with no `System.Drawing`, so the net8 test projects can file-link it exactly as they link pure sources today (Xadd-in/tests/UI.Tests/UI.Tests.csproj:42-58); immutable instances, which `ThemeService.Current` swaps |
| `OxygenTokens.WinForms.g.cs` | a thin adapter from each `uint` to `System.Drawing.Color` | painters receive the type they use; member names come from the same grammar |
| `supabase-NOTICE.txt` | the NOTICE, byte for byte | the attribution travels with the values it covers, as ScrapeX's guard requires (ScrapeX/tests/test_design_system.py:239) |

- **Stable file names.** The add-in lists every source file explicitly: 166 `<Compile Include>` items
  and no wildcard (judge §2; Xadd-in/mbiXaddin/mbiXaddin.csproj:318 is DialogTheme.cs). The generated files
  are added to the project once and never renamed, so an update touches only generated files and never
  the project file (judge A4).
- **Compiled where the add-in compiles.** Oxygen's CI builds both files in an SDK-style project targeting
  `net48` with `<LangVersion>7.3</LangVersion>` (against the reference-assemblies package, 4.3), and in a
  `net8.0` project as the products' test projects use them (Xadd-in/tests/UI.Tests/UI.Tests.csproj:4, :8).
  A Python test then parses every ARGB constant from the generated text and compares it with the pack's
  hex. This closes a real trap: Xadd-in's hosted CI "does not build the add-in itself"
  (Xadd-in/.github/workflows/ci.yml:11-14), so a C# 8 construct would pass every hosted check and break
  at release on the self-hosted runner (judge L5, A3). The add-in sets no `LangVersion`
  (Xadd-in/mbiXaddin/mbiXaddin.csproj:29 targets v4.8), so it compiles at 7.3.
- **Translucent roles** are emitted as ARGB in v0.1. Whether Oxygen should also emit the opaque
  composites over each declared backdrop, so compositing has one implementation, is open (10.2, Q6).
- **The IE inspector** stays product code: Xadd-in formats hex literals from the current pack into its
  CSS string, because that host takes no CSS variables (Xadd-in/mbiXaddin/UI/TaskPane/EtlStyles.cs:24).

**Web (T5, with ScrapeX).** One CSS block per offered pack under `[data-system="…"][data-theme="…"]`,
`color-scheme` from each pack's appearance. ScrapeX's hand-kept second dark block
(ScrapeX/design/tokens.css:638-642) then becomes generator output: either a head script that always
writes a resolved `data-theme`, or generated device blocks (facts-runtime §2.1, options a and c), chosen
in ScrapeX's own session. ScrapeX's sync tool keeps copying into `extension/` and
`scrapex/webui/static/` as it does today (ScrapeX/tools/sync_design_assets.py:23-148).

**Mobile (T7).** One MAUI `ResourceDictionary` per pack with identical keys and `DynamicResource`, or
Flutter `ThemeData` with a `ThemeExtension` (facts-runtime §3), written by an Oxygen emitter or by Style
Dictionary fed with the literal packs, which need no resolver support.

## 5. How projects read Oxygen and receive improvements

The mechanism is facts-distribution's option 1.4b: a pin, committed generated files, and checks; the
update bot comes at T3. Submodules are rejected because they fail ScrapeX's public clones (facts-distribution
L20, §1.1); a subtree or a junction breaks one source of truth (§1.2, §1.5; a junction inside a repository
is committed as an ordinary folder, measured in L18); packages answer a later question, shared compiled
code (T8; §1.3).

### 5.1 What a product holds

| File | Holds | Written by |
|---|---|---|
| `oxygen.json` (path chosen by the product) | the pin (tag and full 40-hex SHA), the platform, the outputs and where they land, the looks it offers, its default, what `follow` follows, the families a switch may move, and, optionally, `contrast` (below) | the product's session; the bot (T3) only moves the pin |
| the generated files, at stable paths | Oxygen's output bodies under a product-side header (5.2) | `oxygen_pin.py sync` only |
| `tools/oxygen/oxygen_pin.py` | the bootstrap, itself a generated output | `oxygen_pin.py sync` only |
| `.claude/oxygen-profile.md` | what a session needs beyond the machine-readable files: where the runtime engine lives, how the checks run, the secret's name, where needs are recorded (6.2). It points at `oxygen.json` and never restates it | the product's session; Xadd-in's `.gitignore` line `.claude/` becomes `.claude/*` plus `!.claude/oxygen-profile.md`, because "a negation under an ignored directory has no effect" (Xadd-in/.gitignore:367-368; mbi-skills/skills/design-the-experience/profile-template.md:6-8) |

Illustrative declaration for Xadd-in (the paths are that session's choice; the folder follows the
reference's proposed `Core/UI/DesignSystem/`, XADDIN-DESIGN-REFERENCE.md:1587):

```json
{ "oxygen":    { "tag": "v0.1.0", "commit": "<40 hexadecimal characters>" },
  "platform":  "winforms-net48",
  "outputs": [
    { "from": "csharp/OxygenTokens.g.cs",          "to": "mbiXaddin/Core/UI/DesignSystem/Generated/OxygenTokens.g.cs" },
    { "from": "csharp/OxygenTokens.WinForms.g.cs", "to": "mbiXaddin/Core/UI/DesignSystem/Generated/OxygenTokens.WinForms.g.cs" },
    { "from": "notices/supabase-NOTICE.txt",       "to": "mbiXaddin/Core/UI/DesignSystem/Generated/supabase-NOTICE.txt" },
    { "from": "tools/oxygen_pin.py",               "to": "tools/oxygen/oxygen_pin.py" } ],
  "offers":     { "supabase": { "themes": ["light", "dark"], "palettes": [] } },
  "default":    { "system": "supabase", "theme": "follow", "palette": null },
  "follow":     "office",
  "switchable": ["color"] }
```

A family a product does not list in `switchable` is held at its default system's values in every pack
it offers: a product-level pin, never a colour, so no contrast pair moves. Each listed family must have a
switch class on the product's platform (3.5), or the offline check refuses the declaration.

**`contrast`**, optional. `"platform"` opts the product into rule 1 of the precedence (3.5): under a
contrast theme no pack applies and the platform's colours paint, as Xadd-in's D8 option A would (on
WinForms through `platforms/winforms/contrast-map.json`). Left out, the product has not decided: rule 1 is
skipped, the packs keep painting, and the product's own test asserts that (3.7). Xadd-in's declaration
leaves it out until the owner rules D8 (Q7).

**"Available, not offered"** (judge G10). `sync` emits exactly what the declaration offers. A pack Oxygen
adds and the product does not offer never changes the product's files; offering it is one line in the
declaration, in the product's own pull request. The online check therefore compares against a
regeneration from the declaration, not against a plain copy of `dist/`.

### 5.2 Anatomy of a generated file

```
// GENERATED by Oxygen. Do not edit: run tools/oxygen/oxygen_pin.py sync.
// oxygen: v0.1.0 · commit 0123456789abcdef0123456789abcdef01234567 · output csharp/OxygenTokens.g.cs
// body-sha256: <hash of the body below, after CRLF -> LF>   notice-sha256: <hash of the NOTICE beside it>
// ---- body ----
namespace Oxygen.Tokens { ... }
```

- **Oxygen's `dist/` holds bodies under a header without a version**, because a version is known only at
  release; the product-side header adds the tag, commit and hashes at `sync`. Oxygen never needs a bot
  commit to stamp a version (proposal-automated §4.2).
- **Line endings.** Both products store LF and check out CRLF on Windows, so every hash and every
  comparison normalises CRLF to LF first (P7). A BOM added by an editor is a hand edit and fails.
- **Self-verifying.** The body hash lets a product detect a hand edit with no network and no credential.
  The NOTICE carries no header of its own (it is copied byte for byte); its hash rides in the header of
  the file it travels with (proposal-lean §6.2).
- **The licence line is the owner's decision** (Decision 10, 7.7). Under its recommended option the header
  gains one line, "Covered by the licence of the repository that holds it"; under option B it names the
  licence he gives Oxygen. Either way a test holds every header to the same line.

### 5.3 Two checks in each product, and the product's own tests

| Check | Runs | Needs | Proves |
|---|---|---|---|
| `oxygen_pin.py check --offline` | in the product's ordinary test job, on every push and pull request | nothing | every declared output exists; each header names the pinned tag and commit; each body (and the NOTICE) hashes to its header after CRLF → LF; the pin is a full 40-hex SHA; the declaration passes the rules the bootstrap carries for its release. Those rules are the declaration schema from `schemas/oxygen/` and the switch classes from `contract/families.json`, embedded in the bootstrap by the build as data, so they have one writer (P1); the bootstrap applies them with a standard-library validator that Oxygen's CI holds equal to jsonschema on shared fixtures (3.7) |
| `oxygen_pin.py check --online` | its own job, on every push and pull request from the repository itself | the reader credential (5.5) | the tag points at the pinned commit; **the pin is a released tag**, so the check is red on an unreleased Oxygen commit by design (it blocks the merge only where branch protection requires the check and applies it to administrators: 6.1 step 6, Q1); every output equals a regeneration from the declaration at that commit; the bootstrap equals Oxygen's copy |
| the product's own tests | its suite | nothing | what only the product can prove (3.7): the picker lists exactly what the declaration offers; the host signals; the contrast override where the declaration opts in, and otherwise that the packs keep painting; the literal guard; at T2 the normaliser against every vector |

A missing or expired secret fails the online job with the name of the secret to create, as ScrapeX's
workflows already do (ScrapeX/.github/workflows/publish-docs.yml:208-217). For Xadd-in, both checks run on
the hosted `windows-2022` image it already uses (Xadd-in/.github/workflows/ci.yml:35), which ships
"Python 3.12.10" and Git (proposal-automated N14), with no package to install. Python in a C# repository's
CI is accepted deliberately: a PowerShell copy of the check would be a second procedure for one piece of
knowledge (proposal-automated §9.2 risk 14), and the bootstrap never enters the add-in.

### 5.4 Receiving improvements

**From v0.1: the release tags only what passed.** `release.yml` runs on `workflow_run` after CI concludes
green on `main`, and tags the exact SHA CI ran on, as ScrapeX's chain does: "IT TAGS WHAT PASSED, NOT WHAT
IS NEWEST" (ScrapeX/.github/workflows/tag-the-release.yml:8-12). Its rules are in 7.4.

**From v0.1 until T3: the session re-pins.** "No bot yet: the session that changes Oxygen re-pins Xadd-in
in the same work" (facts-distribution §5.1, phase 0). After the owner merges an Oxygen pull request and
the release tags it, that session runs `oxygen_pin.py pin --tag vX.Y.Z` and `sync` in the product's pull
request; the online check turns green; the owner merges.

**From T3: the same release run opens one pull request in every product.**
1. **Propagate in the same run.** A tag pushed with `GITHUB_TOKEN` starts no other workflow (facts-distribution
   E8; ScrapeX/.github/workflows/tag-the-release.yml:14-19), so propagation is a later job of the same run.
2. **Per product, from `consumers/registry.json`:** mint a one-hour token for that repository only; check
   out the product; run the new release's bootstrap `sync`; commit to `oxygen/vX.Y.Z`; push;
   `gh pr create -R <owner>/<product> -l oxygen -F body.md` (facts-distribution E43).
3. **The body is computed from the product's own pin**, not from the last release: the changelog range;
   the generated names that changed and that its sources use; the contrast table of the packs it offers;
   every deprecated name it still uses, with the removal version; one line on "not now" (close the pull
   request; the next release carries everything since the pin).
4. **Rails.** One major version per pull request; one concurrency group per product, as Xadd-in's delivery
   lanes do (Xadd-in/.github/workflows/publish-data-assets.yml:40-42); a re-run updates the same branch; a
   product already at the version is skipped and older bot pull requests are closed as superseded; text
   from pull-request bodies reaches scripts only through environment variables
   (ScrapeX/.github/workflows/version-intent.yml:48-54); manual dispatch defaults to a dry run
   (ScrapeX/.github/workflows/tag-the-release.yml:130-133); generated files never go under a product's
   `.github/`, so the bot needs no workflow permission (facts-distribution §2.1).
5. **Loud, not silent.** The job checks that the pull request exists and that the product's CI started,
   or fails with what to do by hand (ScrapeX/.github/workflows/tag-the-release.yml:136-160).
6. **The owner merges.** Nothing auto-merges (facts-distribution §2.3).

### 5.5 CI access, credentials and offline work

- **Builds never touch the network.** The generated files are committed; a fresh clone builds offline.
  Only the online check and the bot need Oxygen.
- **Credentials, staged.** From v0.1: a fine-grained personal access token with Contents: read on Oxygen
  only, stored as a secret in each product, the pattern the owner already runs (`PUBLIC_SITE_TOKEN`,
  `DELIVERY_REPO_TOKEN`; facts-distribution L11). From T3: two private GitHub Apps, a reader installed on
  Oxygen and a writer with Contents: write and Pull requests: write on the products whose key stays in
  Oxygen's secrets, "so a leak in one consumer cannot write to another" (facts-distribution §5.1 item 4,
  E30-E32). Falling back from the bot costs one deleted secret (judge A11).
- **Oxygen itself stores no credential in v0.1.** Its CI checks `consumers/registry.json` offline only;
  the online check that each entry's declaration exists and validates waits for T3, when the writer App
  is installed on the products (2.3). The alternative, a second fine-grained token with Contents: read on
  every consumer, created by the owner and stored in Oxygen, would bring that check forward at the cost of
  one more secret to keep alive; it is not planned, because each product's own checks already validate its
  declaration (5.3).
- **The owner creates every credential and secret himself**, in his own browser; a session only states
  which permission on which repository.
- **Public ScrapeX.** Pull requests from forks run the offline check only: "With the exception of
  GITHUB_TOKEN, secrets are not passed to the runner when a workflow is triggered from a forked
  repository" (https://docs.github.com/en/actions/how-tos/write-workflows/choose-what-workflows-do/use-secrets,
  read in this run, proposal-automated §4.3).
- **What a session reads.** The whole Oxygen tree at the product's pin, in the cache
  `~/.cache/oxygen/<sha12>`, exactly as sessions read Supabase at its pin today
  (memory/xaddin-design-system-supabase.md:20). A local Oxygen clone at another version never counts. On
  this PC a sandboxed shell's writes outside the working folder may be virtualised; that is harmless for a
  cache the same session reads back, and anything another program must see is done from the real Terminal
  (memory/sandboxed-shell-writes.md:11-18).

### 5.6 What can never break a project silently

| Failure | What catches it | Where, and when |
|---|---|---|
| a hand edit to a generated file | the body hash in its header | offline check, every push, no network |
| a generated file left stale after a re-pin | the header names another commit; the regeneration differs | offline and online checks |
| a product pinned to an unreleased Oxygen commit | "the pin is a released tag" | online check: red by design until the tag exists; it blocks the merge only where branch protection requires the check and applies it to administrators (Q1), otherwise it is a stop sign the owner must not merge past |
| a moved tag | the pin holds the full SHA; the online check verifies the tag points at it | online check |
| a CRLF checkout or a BOM | normalised before every hash; a BOM is an edit | both checks |
| a C# 8 construct in generated code | the `net48` compile at LangVersion 7.3 | Oxygen's CI, before any release |
| an incomplete pack, a palette that moves radius | completeness and family guards | Oxygen's CI; nothing incomplete is ever released |
| a contrast regression | the gate, and departures that fail when their measured value falls (a rise is listed, or fails, as Decision 3 part 2 rules) | Oxygen's CI; the release refuses a pending departure |
| a new look added to Oxygen | "available, not offered": the product's files do not change | `sync` emits only what the declaration offers |
| a role removed or renamed | `[Obsolete]` (CS0618) at least one minor release before; the MAJOR is computed, never guessed; the update pull request lists every use | Oxygen's CI; the product's build |
| a look removed | its id becomes an alias; stored choices resolve; the product shows one card with one control | the product's normaliser and its vectors |
| a declaration promising an impossible switch | the switch classes of `families.json` | offline check |
| the bootstrap edited by hand | it must equal Oxygen's copy | online check |
| a missing or expired reader secret | the job fails and names the secret | online check |
| GitHub or the network down | builds are offline; only the checks and the bot wait, and say why | everywhere |
| an update merged unseen | nothing auto-merges; the product's CI runs on every update pull request | the owner merges |
| the hosted CI of Xadd-in never compiles the add-in | Oxygen compiles the generated files at 7.3; a removed name is deprecated a minor release first; the update pull request lists the uses. What remains is named in 10.1 (R13) | Oxygen's CI; the update pull request |

## 6. How Oxygen grows from project work

Oxygen has no roadmap of its own: "It is not developed on its own. When a project needs something Oxygen
lacks, the need is met and recorded in Oxygen from inside that project, so the next project finds it
instead of starting over" (memory/oxygen-design-hub.md:13). Its first pull request is opened by the
Xadd-in session that needs D1 and D7, not by a session working on Oxygen for its own sake (judge G1, A15).

### 6.1 The loop, as one session runs it

| Step | The session does | Automated by | Refused when |
|---|---|---|---|
| 0. Start | `python -I tools/oxygen/oxygen_pin.py check --offline` in the product | the bootstrap | a generated file was edited, a header names another pin, the declaration is invalid |
| 1. Look | `oxygen_pin.py fetch`, then `python -I ~/.cache/oxygen/<sha12>/tools/oxygen.py find "<need>"`, at the product's pin only | the CLI | the cache is at another commit, or half filled |
| 2. Hit | consume the roles: never a raw value, never a system or pack id | the product's literal guard (XADDIN-DESIGN-REFERENCE.md:1639-1646) | a view gains a literal |
| 2'. Miss | classify the need (table below) | — | — |
| 3. Design | follow `design-the-experience`: Supabase at its pin first, searched in the checkout `python -I ~/.cache/oxygen/<sha12>/tools/oxygen.py upstream-checkout supabase` makes at the pin `system.json` records (the design profile's section 1 asks for "the command that checks it out for searching", mbi-skills/skills/design-the-experience/profile-template.md:30-34); where it is silent, the best open-source reference, with its source, its licence as read and the reason; the owner chooses from pictures before anything is built | `upstream-checkout` | a checkout at another commit or half filled |
| 4. Portability | "would it read the same in any repository?" Yes: Oxygen. No: the product's own record | — | — |
| 5. Record in Oxygen, in the same piece of work | in the local Oxygen clone, a worktree branch `from/<product>/<need>`; `oxygen.py scaffold <kind>`; fill the source, the licence as read with where it was read, the reason; `build`, `check`, `intent --kind <k>`; check the git identity and never write it (memory/git-identity-this-machine.md:15); commit; push; `gh pr create` from the template, labelled `from-project`, linking the product pull request, with `GH_TOKEN` scoped to the repository's owner in that one process (ScrapeX/CLAUDE.md:159-163) | scaffold, build, check, intent, impact, the pull-request body | a field without a source; a licence without where it was read; a kind lower than computed; any guard red |
| 6. Use it at once, safely | in the product, `oxygen_pin.py pin --sha <Oxygen pull request head>` then `sync`, so the product's pull request shows the real generated diff | the bootstrap | the product's online check stays red ("the pin is not a released tag") by design. It blocks the merge only where branch protection requires the check and applies it to administrators: "all required status checks must pass before collaborators can merge changes into the protected branch", but "By default, the restrictions of a branch protection rule don't apply to people with admin permissions to the repository" (https://docs.github.com/en/repositories/configuring-branches-and-merges-in-your-repository/managing-protected-branches/about-protected-branches, read 2026-12-01), and protected branches in a private repository such as Xadd-in come with GitHub Pro (facts-distribution E46; Q1). Otherwise it is a visible stop sign the owner must not merge past |
| 7. Release | the owner merges the Oxygen pull request; the release tags it (at T3 the bot opens a pull request in every product); in the originating product pull request the session runs `pin --tag vX.Y.Z` and `sync`, and the check turns green | release; propagate at T3 | the bot's pull request to the originating product finds it at the version and closes as superseded |
| 8. Cannot do it now | an owner decision is needed first, or it is out of scope: `oxygen.py feedback` files an `oxygen-feedback` issue (search first; comment on a duplicate; reopen a closed one) or writes `~/.claude/oxygen-inbox/` when GitHub is unreachable; one line to the owner; carry on with the task | the CLI | — |
| 9. The skill itself was wrong | record it with `skill-feedback` (the owner's global rule, ~/.claude/CLAUDE.md) and carry on | — | — |

**Where a need lands** (proposal-flexible §9.1):

| Need | Lands in | Typical release |
|---|---|---|
| a value is wrong against its source | the system's reader or derive step | PATCH |
| the owner wants a value changed on purpose | `sources/mandates.json` and a decision | MINOR |
| a component needs a role that does not exist | `contract/roles.json`, mapped or filled by every system | MINOR |
| a new look for users | `systems/`, `palettes/` or `hybrids/`, with an admitting decision | MINOR |
| a platform lever, a host signal, a native limit | `platforms/<platform>/` or `contract/families.json` | MINOR or PATCH |
| how a component is built native-first, portable across projects | `patterns/` (T9) | MINOR |
| a fact true only for this product | the product's own record, never Oxygen | none |

**Why a project session may edit Oxygen** when a `skill-feedback` session "does not edit a shared skill"
(mbi-skills/skills/skill-feedback/SKILL.md:69): a skill is live the moment its file changes behind the
junction (mbi-skills/README.md:30-33), while nothing in Oxygen is live until the owner merges it and a
product re-pins to a released tag (facts-distribution §4).

### 6.2 The shared skill that drives it: `oxygen`, in mbi-skills

- **Why a skill, and why its own.** "How to contribute to Oxygen" is a method that reads the same in every
  project, so it lives in mbi-skills (memory/all-skills-in-mbi-skills.md:11). It is not folded into
  `design-the-experience`: that skill decides WHAT the user sees, and its review shows gaps and departures
  as pictures before anything is built; `oxygen` says WHERE the answer lives and how it reaches every
  product. They change for different reasons, the owner's test for keeping two things apart: "Merge two
  things only if they hold the same knowledge and would change for the same reason" (ScrapeX/CLAUDE.md:26-28).
- **Method only.** Commands, flags, file names and pull-request fields change with Oxygen's tools, so they
  live in Oxygen's `CONTRIBUTING.md` and a session reads them at its product's pin; a product pinned to
  v0.3 reads v0.3's commands, never the junction's newest (judge G5; proposal-lean §7.2).
- **Sketch**, held to mbi-skills' guards on `main`: no BOM, a name equal to its directory, a description,
  no `file:line`, no path from one machine, a numbered template (mbi-skills/tests/test_skills.py:45, :63,
  :77, :107, :148, :180):

```
---
name: oxygen
description: How a project reads Oxygen, the shared design reference, and how it grows it. Use before
  typing any colour, size, duration, font or theme value; whenever a role, a look, a pattern or the source
  behind a design decision is needed; when Oxygen lacks something; and when an Oxygen update pull request arrives.
---
# Reading and growing Oxygen
## The pin is the only Oxygen          (the cache at the product's pin; a clone at another version never counts)
## Look before you add                 (find; consume roles; never raw values; never system ids)
## When Oxygen lacks it                (design-the-experience decides what; the portability test; record in the same work)
## Recording it                        (a worktree branch; the mechanics are CONTRIBUTING.md at the pin)
## Using it before it is released      (pin the pull request head; the online check stays red until the tag exists, a stop sign never merged past, a lock only where branch protection makes it one; re-pin to the tag)
## When it cannot be done now          (an oxygen-feedback issue or the inbox; carry on)
## An update pull request              (read its body; run the product's suite; the owner merges)
## What this skill never does          (merge; re-pin an upstream; admit a system; rule a departure; edit a generated file)
```

- **Its `profile-template.md`**, numbered so the sweep can compare headings, "None" with the reason where a
  section does not apply: 1. The pin and the declaration file, and the command that checks each design
  system out at that pin for a study (`upstream-checkout`, 4.4) · 2. Outputs, and the project files that list
  them · 3. The runtime engine and the switch · 4. How Oxygen's checks run here, and the secret's name ·
  5. Where needs are recorded · 6. Product rulings that narrow Oxygen (pointers only: for Xadd-in D7 and D9;
  barred sources stay in the design profile's section 2).
- **One sentence for `design-the-experience`**, in a skills-session pull request: where a project pins
  Oxygen, the design system's pin is the one Oxygen's `system.json` records at the project's Oxygen pin,
  a study searches it in the checkout Oxygen's `upstream-checkout` makes (never through another product's
  tool), and a gap row that would read the same in another project is recorded in Oxygen through the
  `oxygen` skill. Its template already allows it: "Where another project owns the pin, say which, and
  whether this project follows it or holds its own", and it asks for "the command that checks it out for
  searching" (mbi-skills/skills/design-the-experience/profile-template.md:30-34).
- **How it reaches sessions.** The loop, the template guards and `design-the-experience` are on mbi-skills
  `main` since 2026-11-30, so the skill can be written against merged machinery (an improvement on the
  fact files' "unmerged"). The junction is still off on purpose and returns only on the owner's word,
  after ScrapeX #2036 and #2075 merge (memory/junction-off-until-issue-3.md:15-22). Until then a session
  reads the skill by path, as the skills session reads skill-steward (memory/skills-session-role.md:16),
  and Decision 8 settles whether Xadd-in gets a one-line pointer.

### 6.3 How the owner reviews an Oxygen pull request

The template asks; CI posts what a machine can compute (marked CI).

| Field | Question |
|---|---|
| Need | which product and pull request needed it, and what Oxygen lacked |
| Native-first translation | which native control on each platform, and which roles make it look right |
| Source | `repo/path@sha:line` or an official URL with the quoted snippet, for every value and rule |
| Licence and reason | the licence as the source writes it, where it was read, and why this source (the gap rule) |
| Portability | would it read the same in any project; the project's facts left in the project |
| Version impact (CI) | the computed kind and the declared kind |
| Product impact (CI) | per output, the generated names whose values change; per product from T3 |
| Contrast (CI) | for every changed pack: each pair, its ratio, its threshold or ruled floor |
| Matrix impact (CI) | packs added or removed, checks added, departures that need his ruling (judge G13) |
| Switch impact | which products' users would see a new or changed choice, and from which release (judge G13) |
| Owner decision needed? | an admission, a mandate, a departure ruling: each becomes a `decisions/` file quoting him |

The owner merges every Oxygen pull request and every product update. On a personal account this review is
a process, not a lock: protected branches, code owners and required reviewers in private repositories come
with GitHub Pro (facts-distribution E46), and his plan was not checked. The admission guard proves that a
decision file exists, not that he said it; its value is that every admission becomes a visible, quoted
file in the pull request he merges (judge A13).

### 6.4 Triage without a steward

The `oxygen-feedback` queue drains two ways: the next product session that meets the same need finds the
open issue at step 1 and takes it; and a triage the owner starts when he wants one, where `oxygen.py
triage` prints the open issues and inbox items as one table that is put to him "before writing anything",
as skill-steward does (mbi-skills/.claude/skills/skill-steward/SKILL.md:104-105).

## 7. Governance

### 7.1 One governing source per part, across every repository

| Part | The one place it lives | Decided by | Enforced by |
|---|---|---|---|
| the role vocabulary and its contrast pairs | Oxygen `contract/roles.json` | the owner, by merging the project pull request that consumes the role | completeness and pair tests |
| what a switch may change, per platform | Oxygen `contract/families.json`, each class with its platform source (Microsoft's pages for WinForms) | the platform's documentation | the declaration check |
| the names generated on each platform | Oxygen `contract/names.json` | the owner, by merge | compile and snapshot tests; the computed bump |
| a system's values | its upstream at the pin (`system.json` and the NOTICE's `Commit` line), derived by the tool, never typed | the owner, by merging the re-pin | offline re-derivation, the goldens, the online fixture check |
| a deliberate change to a system's value | Oxygen `sources/mandates.json`, with a decision | the owner | every mandate names a decision; a mandate equal to the value it replaces fails as stale |
| a part the system does not cover | Oxygen `sources/gaps.json` and the system's fills | the owner, by merge | every fill names a row; every row says where its licence was read |
| the contrast floor | WCAG 2.2 AA, as a gap row (Supabase states no threshold) | the gap rule | the contrast gate |
| a pair below the floor | a composition recorded as a mandate row, or `systems/<id>/departures.json`, each with a decision | the owner, per pack and pair (Decision 3) | the gate; a pending row blocks the release; a fallen value fails; a risen one is listed or fails, as Decision 3 part 2 rules |
| licences and attribution | `systems/<id>/NOTICE.txt` and `sources/register.json`; the NOTICE travels as an output | a re-pin or a new system | the NOTICE lists exactly the files read; the product's hash check |
| the admission of a system, palette or hybrid | Oxygen `decisions/` | the owner | the admission guard, which makes his decision visible (it is not a lock) |
| cross-product rulings | Oxygen `decisions/`, as pointers to where he ruled, never restated | the owner only; a session may draft one with his quote for him to approve | process |
| versions and history | `ledger/`, rendered to `CHANGELOG.md`; tags made by `release.yml` | the tool computes the kind; the owner approves the bump by merging, never its number | 7.4 |
| how to run the tools | Oxygen `CONTRIBUTING.md` and `tools/`, read at the product's pin | an Oxygen pull request | process tests |
| when and why to contribute | the `oxygen` skill in mbi-skills | the skills session's pull request; the owner merges | mbi-skills' guards |
| which looks a product offers, its pin, its outputs | the product's `oxygen.json` | the product's pull request | the offline and online checks |
| how a product switches at run time | the product's code | the product's pull request | its tests, and the vectors from T2 |
| barred sources | the product's design profile, section 2 | the owner | the product's guards |
| labels and words | the product's copy layer | the product | its tests |

**Within a system, that system governs what it covers; where it is silent, the gap source governs.** This
is #1040 rule 1 made per system (facts-precedents V5). **Bars belong to products**: ScrapeX bars Office from
governing what Supabase covers (ScrapeX/docs/DESIGN-SYSTEM-SOURCES.md:260) while Xadd-in follows Office's
theme, and both are right for their product; on Xadd-in, Office's theme chooses only light or dark, never a
system's values (facts-precedents V8).

### 7.2 The registers

| Register | One row says | Its guard |
|---|---|---|
| `sources/register.json` | id; URL or `repo@sha`; the licence exactly as the source writes it; the file or page it was read from; the date read; what it governs | no licence without its location; an ambiguous licence lists every candidate, as Supabase's does (ScrapeX/design/supabase.NOTICE.txt:71-84) |
| `sources/gaps.json` | id; the part; its scope (a system, a platform, or Oxygen-wide); the evidence the system is silent (what was searched, at which pin); the chosen source with its quoted snippet; the licence as read; the reason; who decided (a study or a ruling); status `adopted` or `studied, not adopted` | every fill names a row; every row is used or marked studied; a row with no source chosen yet cannot enter (it stays an open decision) |
| `sources/mandates.json` (T11, or v0.1 when Decision 3 D yields a composition) | the request; the reason; the source; the scope; the decision file; ScrapeX's one-row form "request · reason · source · scope · issue" (ScrapeX/docs/DESIGN-SYSTEM-SOURCES.md:232-258) | every mandate names a decision; a count per system of the roles mandates move, so "Supabase exact" stays a number |
| `systems/<id>/departures.json` | pack; pair; measured ratio; floor; the owner's ruling; the date | a pending row blocks the release; a row never transfers to another pack or system; a fallen value fails until re-ruled; a risen value passes and is listed for him to raise (ScrapeX's #710) or fails until re-ruled (judge G11), as Decision 3 part 2 rules |
| `decisions/*.json` | the owner's words quoted as he wrote them (in Arabic where he wrote Arabic); where (issue or comment URL); what it changes; what it supersedes | every admitted system, mandate and departure ruling points to one; a superseded decision stays, marked, as ScrapeX's rule C4 keeps them (ScrapeX/docs/archive/RULINGS.md:16-21) |

v0.1 seeds the gap register with one row, the contrast floor from WCAG 2.2, because Supabase's
accessibility page states no threshold (facts-runtime §0, §5.1). Later rows can be seeded from records that
already exist: the reference's register for WinForms (XADDIN-DESIGN-REFERENCE.md:2758 onwards) and
ScrapeX's gap table for the web (ScrapeX/docs/DESIGN-SYSTEM-SOURCES.md:207-230), each when a product
first needs the part. The reference's register must first reach a repository: a row seeded from a draft
on one machine would cite what no one else can open (Decision 11).

### 7.3 Admission: the one thing automation must never make easy

Automation makes adding a system cheap, which is exactly why a system needs the owner's decision to exist:
a `systems/<id>/`, `palettes/` or `hybrids/` entry without its admitting `decisions/` file fails CI, and only
a pull request he merges adds that file. The guard proves a file exists, not that he said it; its value is
that every admission becomes a visible, quoted file in the pull request he merges (judge A13).

### 7.4 Versioning

- **The public API**: role ids and types; family switch classes; pack, system, theme and palette ids and
  their aliases; the generated names on each platform; the schemas of the declaration and of the stored
  choice, and the vectors; the bootstrap's command line (facts-distribution §3.1, extended).
- **Computed, not guessed.** `dist/api.json` is diffed against `main`. A removed or renamed public name, or a
  changed type, is MAJOR; an addition, a deliberate value change within a role, or a deprecation is MINOR
  (SemVer: MINOR "MUST be incremented if any public API functionality is marked as deprecated", E19); a
  value restored to its cited source, or byte-identical tooling, is PATCH. CI fails when the declared kind
  is lower than the computed one.
- **While the major is 0, the kind moves the number one place down** (Decision 9 A), the convention Cargo
  documents: "Initial development releases starting with "0.y.z" can treat changes in "y" as a major
  release, and "z" as a minor release" (https://doc.rust-lang.org/cargo/reference/semver.html, read
  2026-12-01). So a computed MAJOR raises the middle number (0.1.0 → 0.2.0) and a computed MINOR or PATCH
  raises the last (0.1.0 → 0.1.1). The ledger entry keeps the computed kind, so the changelog still names a
  breaking change as breaking, and the "one major version per pull request" rail of 5.4 reads the middle
  number as the major while it is 0. The same page treats every 0.0.z release as a major change, so no
  0.0.z is ever released: while `version.json` reads 0.0.0, `intent` records each entry and leaves the
  number alone, and the last v0.1 pull request declares `--to 0.1.0` (8.3 step 6).
- **The two milestones are declared, never computed.** `intent --to 0.1.0` is accepted only from 0.0.0.
  `intent --to 1.0.0` is accepted only in the pull request that adds a second product to
  `consumers/registry.json`, so the release a second product first pins is 1.0.0 (Decision 9 A, 8.4 step 3);
  from then on the kinds map as SemVer says. Under Decision 9 B the first release is 1.0.0 and the 0.y.z
  rule never applies.
- **The number is written by the tool.** `oxygen.py intent` sets `ledger/version.json` from `main`'s version,
  never typed by an author, because the owner "approves each bump, not its number" (ScrapeX/CLAUDE.md:72-75),
  and because "A rebase drops a VERSION commit silently" (ScrapeX/.github/workflows/version-intent.yml:3-8).
  CI fails when a rebase dropped the bump.
- **Release on green.** `release.yml` tags the version in `ledger/version.json` on the exact SHA whose CI
  passed on `main`, and creates the release with `gh release create --verify-tag --notes-file`, the notes
  being that version's rendered changelog section. An existing tag is a no-op. It refuses, loudly, when
  ledger entries exist after the last tag while `version.json` still equals it, because two pull requests
  that bumped from the same `main` would otherwise ship under one number (judge A14 fix, R12).
- **Before the first release** `version.json` reads 0.0.0: pull requests add ledger entries, nothing is
  tagged, and the bump check is off. The last v0.1 pull request runs `intent --to 0.1.0`, and its green
  merge is the first release (8.3).
- **0.y.z while Xadd-in is the only product**, 1.0.0 when a second product pins Oxygen (Decision 9;
  facts-distribution §3.1), by the two rules above.
- **The SHA is the guarantee.** Products pin the tag and its SHA. Whether GitHub's immutable releases are
  available for a private repository on the owner's plan is unverified (facts-distribution E48).

### 7.5 Deprecation and removal

| What | Step 1 (MINOR) | In the outputs | Step 2 (MAJOR, at least one minor release later) |
|---|---|---|---|
| a role or a generated name | `"$deprecated": "Use color.x; removal in 2.0.0"`, the DTCG string form (facts-distribution E38) | C# `[Obsolete("...")]`, warning CS0618 at every use on .NET Framework 4.8 (https://learn.microsoft.com/en-us/dotnet/api/system.obsoleteattribute, E53); CSS keeps the variable aliased, with a comment; the update pull request lists each use in that product | the member and the variable disappear; the compiler forces the change |
| a theme, system or palette | `status: deprecated`, `replacement`, `removal` in its manifest | products keep loading it for users who chose it and hide it from new choices; each update pull request names the products still offering it | its id becomes an alias of the replacement or the default; the product shows one card with the one control that switches (memory/automate-the-obvious.md:13) |

### 7.6 Upstream pins move only on purpose

At T3, `upstream-watch.yml` reads each upstream's default branch, read-only, on a schedule, and keeps one
issue per system up to date with how far the pin is behind and which pinned files changed. It never opens a
re-pin pull request: "The basis moves only by a deliberate re-pin, never by following master"
(ScrapeX/docs/DESIGN-SYSTEM-SOURCES.md:20). When the owner asks for a re-pin, `read-upstream --ref <40-hex>`
rewrites the fixture, the pull request shows every value that moved, and every departure resting on the old
values is re-opened (mbi-skills/skills/design-the-experience/SKILL.md:61-62). Until ScrapeX joins, a re-pin
of Supabase also opens a ScrapeX issue, and the cross-pin test of 3.3 stays red until ScrapeX holds the same
pin or the owner rules the divergence (R20).

### 7.7 Licences and notices

- **Every licence is read from the source, never guessed**, with where it was read; an ambiguous one names
  every candidate. Supabase's NOTICE names both licences, because the repository root is Apache-2.0 while
  `packages/ui` and `packages/config` declare MIT in `package.json` with no licence text
  (ScrapeX/design/supabase.NOTICE.txt:71-84).
- **A NOTICE per upstream**, built on ScrapeX's structure: the pin, the files read (held equal to the
  reader's list by a test), the licences, an Apache-2.0 §4(b) statement of changes ("RESOLVED, NOT COPIED",
  ScrapeX/design/supabase.NOTICE.txt:149-152), and the brand boundary (Supabase's marks, wordmark and
  Circular are not used, :288-292). It travels with the values into every product as an output.
- **Neutral labels.** A selectable look never shows another company's trademark in product UI: #740
  renamed the tile "ScrapeX" while the id stays `supabase` and the credit stays in the NOTICE
  (https://github.com/muhammadbayoumi/ScrapeX/issues/740#issuecomment-5798380742; facts-precedents X13).
- **Copy nothing whose licence is unstated.** The DTCG schemas are fetched by URL and checked by SHA-256,
  never vendored (judge G6).
- **Never ship a licence a product cannot carry.** Json.NET Schema (AGPL-3.0 or commercial) never enters a
  product; products validate in code against the compiled role list (facts-runtime §1.1).
- **Ported code names its origin**: `ScrapeX@<sha>:tools/<file>` in the header of every port, so the code
  itself has a reference (memory/xaddin-design-system-supabase.md:13). ScrapeX is the owner's own code
  under ScrapeX/LICENSE:1, "MIT License".
- **Oxygen's own licence: the owner's decision (Decision 10).** While Oxygen is private and the owner's
  own, it needs none for his own use: unverified (general knowledge) as a legal reading. GitHub's page says
  only that "You're under no obligation to choose a license" and that "without a license, the default
  copyright laws apply, meaning that you retain all rights to your source code"
  (https://docs.github.com/en/repositories/managing-your-repositorys-settings-and-features/customizing-your-repository/licensing-a-repository,
  read 2026-12-01). Being private does not settle the question, because code written in Oxygen leaves it:
  every product commits the bootstrap `tools/oxygen/oxygen_pin.py` (5.1) and generated files under Oxygen's
  header (5.2), and not only values. Xadd-in is private and has no `LICENSE` at its root (checked
  2026-11-30), so v0.1 does not force the question. ScrapeX does, from T5: it is public (facts-distribution
  L20) under "MIT License" (ScrapeX/LICENSE:1). What Oxygen's files carry there is not guessed here; it is
  Decision 10, to be ruled before ScrapeX joins. The NOTICE beside the values is Supabase's licence for
  Supabase's values, a separate matter this bullet does not change.

## 8. The first version

The first version moves in only what exists today and what Xadd-in's first need consumes: D7, "follow
Office's theme" (XADDIN-DESIGN-REFERENCE.md:2148), which needs colour only. There is one deliberate
exception: judge G9's four probe packs, which build and test the system and palette axes before a second
look exists (3.7), priced in Decision 2 A. Everything else waits for its trigger (2.4), including the CLI's
scaffold kinds for palettes, hybrids, patterns, mandates and outputs, `triage`, and the hybrid probe (4.4,
3.7). **v0.1 offers users no choice; it proves the machinery**: no product shows a setting, and with
Decision 7 B Xadd-in alone would offer Follow Office, Light and Dark at once. This is the recommendation of
Decision 2; options B and C there move more.

### 8.1 Oxygen v0.1.0, exactly

| In | Content | Comes from |
|---|---|---|
| `contract/roles.json` | the 47 colour roles of 3.2, each with the pairs it is drawn on, among those roles | XADDIN-DESIGN-REFERENCE.md:1600-1611 (roles); §8.2 rows T1-T40 and §8.3 rows N1-N32 (pairs) |
| `contract/families.json` | the colour family: its axes (system, theme, palette) and its switch class on WinForms, with Microsoft's sources | facts-runtime §1.3, §4.2 |
| `contract/names.json` | the C# grammar: `ThemeColors.<PascalCase>`, ARGB as `uint` | XADDIN-DESIGN-REFERENCE.md:1594-1611 |
| `contract/signals.json` | the precedence of 3.5, whose first rule, the contrast override, applies only to a product whose declaration opts in (5.1) | judge G12; XADDIN-DESIGN-REFERENCE.md:2162-2174 (D8 undecided) |
| `systems/supabase/` | `system.json` (pin `86c813ec03e340ffbe4aeb97cd0c5bee7a0ead94`, themes `light` and `dark` with their appearance, both licences, label key, trademark words, admitting decision, study paths); `NOTICE.txt`; `upstream/`; `map.json`; `departures.json` with one ruled row per sub-floor pair that no chosen composition passes (Decision 3) | ScrapeX/design/supabase.NOTICE.txt (structure); ScrapeX's two readers, ported with their origin; Decision 3 |
| `platforms/winforms/signals.json` | Office's `UI Theme` values 0, 3, 4, 5 with their standing ("a Microsoft employee's answer on Microsoft Q&A, not product documentation"); "use system setting" unknown; an absent value means "not known" | facts-runtime §1.4 |
| `platforms/winforms/contrast-map.json` | role → `SystemColors` name; no alpha | only if the owner decides D8 (XADDIN-DESIGN-REFERENCE.md:2168) before v0.1 |
| `sources/` | `register.json` with the sources v0.1 uses (Supabase at the pin, WCAG 2.2, the Microsoft pages behind the WinForms class, the DTCG schemas with their SHA-256, OKLab, CSS Color 4, Microsoft's language-versioning and reference-assemblies pages) and the pinned row recording ScrapeX's NOTICE pin (3.3); `precedence.json`; `gaps.json` with its one row (the contrast floor); `mandates.json` only if a composition is chosen under Decision 3 D | sections 3.3, 4 and 7 |
| `decisions/` | Supabase admitted as the first system; the contrast-floor ruling (Decision 3); the founding direction of 2026-11-30 in his words; pointers to R-59 decision 5, R-74, R-85 and #1040, each "not yet ruled for Oxygen" | memory/oxygen-design-hub.md:11-15; ScrapeX/docs/archive/RULINGS.md |
| `consumers/registry.json` | one entry: Xadd-in and the path of its declaration | 5.1 |
| `dist/` | `packs/supabase.light.tokens.json`, `packs/supabase.dark.tokens.json`, `registry.json`, `api.json`, the two C# files, `notices/supabase-NOTICE.txt`, `tools/oxygen_pin.py` | `oxygen.py build` |
| `ledger/`, `CHANGELOG.md` | 0.1.0 and its section | `oxygen.py intent` |
| `tools/`, `schemas/oxygen/`, `tests/` | the CLI of 4.4 as marked for v0.1 (with `upstream-checkout`; without `propagate`, `triage` or the staged scaffold kinds); the schemas; every test of 3.7 and 5.6 not marked for a trigger; the probe contract and G9's four probe packs plus the no-decision probe; the self-describing goldens; the shared declaration fixtures; the compile harness | sections 3, 4, 5 |
| `.github/` | `ci.yml` (Windows and Ubuntu; the bootstrap on Python 3.12 and 3.14), `release.yml`, the pull-request template, the `oxygen-feedback` form | sections 5, 6 |
| root files | `README.md`, `CONTRIBUTING.md`, `CLAUDE.md`, `.python-version`, `.gitattributes` | section 2 |

Out of v0.1, each with its trigger in 2.4: the non-colour families and reduced motion (T1); the stored
choice and its vectors (T2, or Decision 7 B); the update bot, the writer App and the upstream watch (T3);
a second system, palettes and hybrids (T4, after Decision 1); CSS, `classic-dark` and the web column (T5);
the resolver export and `tz check` (T6); mobile (T7); engine code (T8); patterns (T9); run-time delivery
(T10); fills, and mandates unless a composition chosen under Decision 3 D brings the first one (T11).

### 8.2 Xadd-in, the first consumer, in its own pull request

An Xadd-in session does this; Oxygen holds none of it. The owner merges.
- `oxygen.json` (5.1), pinned first to the Oxygen pull request's head and then to v0.1.0; the generated
  files at stable paths, added to `mbiXaddin.csproj` once; the NOTICE beside them; the bootstrap.
- The offline check in the existing test job; the online check as its own job, with the reader secret.
- `.claude/oxygen-profile.md` from the template, with the `.gitignore` change of 5.1.
- The runtime the reference already designed, with its values now from Oxygen: `ThemeService.Current`
  holding the current pack and a `ThemeChanged` event; D7's resolver; the dialogs migrated first, with
  `DialogTheme` keeping only WinForms work (Scale, fonts, RoundRect, DWM). This refactor is D1's option A
  minus its hand-written table, and D7 needs it with or without Oxygen: "DialogTheme has 221 references in 7
  files, ViewerTheme 102 in 1, EtlStyles 236 in 5, most of them helpers rather than colours"
  (XADDIN-DESIGN-REFERENCE.md:2064). `ViewerTheme` and `EtlStyles` follow in later sessions, surface by
  surface.
- The literal guard of the reference's §7.11, so the packs become the only colour source in views (the
  reference's D3 is the owner's; XADDIN-DESIGN-REFERENCE.md:2086-2098).
- No visible switch: one system, and D7 decided "follow Office" (Decision 7). Users get their first real
  choice through the path of T4 (2.4).
- Oxygen also answers the reference's open D2, "where the pin is recorded"
  (XADDIN-DESIGN-REFERENCE.md:2072-2084), in the shape of its option A, with the NOTICE generated from
  Oxygen rather than authored in Xadd-in; D2 stays the owner's to confirm.

### 8.3 The steps in order, each with its test

| # | Step | Who | The test that proves it |
|---|---|---|---|
| 1 | Approve or change this blueprint; rule Decisions 2 to 6 (Decision 3 blocks the first tag); rule Decision 11 as early as he can, since the drafts sit on one machine; Decisions 1, 7, 8, 9 and 10 may follow (10 before ScrapeX joins) | the owner | his answers land as `decisions/` files quoting him, in pull request 1; the guard that every admission and ruling names a decision finds them |
| 2 | Create the private repository under the name of Decision 6; create the reader token and store it as a secret in Xadd-in. Oxygen itself needs no secret in v0.1: its registry check is offline until T3 (2.3, 5.5) | the owner, in his browser: no session creates a repository or a credential | a session confirms read-only: `gh repo view` shows it private; `gh secret list` in Xadd-in shows the secret's name |
| 3 | Oxygen pull request 1, **skeleton under guards**: root files, `schemas/oxygen/`, the structure guards with floors, `break_guards.py`, the ledger tool at 0.0.0, `ci.yml`, `release.yml`, the pull-request template and issue form, `decisions/` (the founding direction and the four pointers) | the Xadd-in session that needs D1 and D7 (judge G1) | CI green on Windows and Ubuntu; `break-guards` names a catching test for every guard; every CLI command a workflow runs exits non-zero on its failure input; `release --dry-run` prints "nothing to tag" at 0.0.0 |
| 4 | Pull request 2, **Supabase at the pin**: `system.json` (with its study paths), `NOTICE.txt`, the reader and its `upstream/` fixture, `upstream-checkout`, `derive/supabase.py` (each formula citing its line), `color.py`, the self-describing goldens (3.7), the pinned row of ScrapeX's NOTICE pin (3.3) | the same session | the fixture equals Supabase at `86c813ec` (online job); the derivation reruns offline byte for byte; every golden matches and names its formula line, its inputs and the method; every named edge case of 3.7; one pin everywhere; the cross-pin test against ScrapeX's recorded pin; the NOTICE lists exactly the files read; `upstream-checkout`, driven against a local repository as ScrapeX's test does, exits non-zero on a short SHA, a cache at another commit and a half-filled cache |
| 5 | Pull request 3, **contract and packs**: `roles.json`, `families.json`, `names.json`, `signals.json`, `map.json`, the registers, `decisions/` admitting Supabase, `departures.json` (and `mandates.json` if a composition is chosen), the two packs, `registry.json`, `api.json`; the probe contract and packs; the shared declaration fixtures | the same session; the owner chooses, from pictures, a composition or a departure for each failing pair (Decision 3) | completeness; the map fills every role exactly once; the contrast gate over both packs (at most 144 checks); `release --dry-run` refuses while a departure is pending; a departure fails when its value falls, and a rise is listed or fails as Decision 3 part 2 rules; every probe behaves as 3.7 says; no probe reaches `dist/`; both declaration validators agree on every fixture |
| 6 | Pull request 4, **C# output and the bootstrap**: `emit_csharp`, the WinForms adapter, the NOTICE output, the `net48` (LangVersion 7.3) and `net8.0` compile harness, the ARGB round-trip, `oxygen_pin.py`, `consumers/registry.json`; then `intent --kind minor --to 0.1.0` sets 0.1.0 | the same session | both compiles green; every ARGB constant equals its pack hex; the bootstrap, as a process on Python 3.12 and 3.14 and on Windows and Ubuntu, exits non-zero on a stale body, an edited body with its old hash, a header naming another pin, a short SHA, a tag not pointing at the SHA, an unreleased SHA, a missing secret, a dirty cache, a cache at another commit and an impossible switch class, and exits zero on a correct file checked out with CRLF |
| 7 | The owner merges pull request 4; CI passes on `main`; `release.yml` tags v0.1.0 and creates the release | the owner, then automatic | the tag points at the SHA CI passed; the release notes equal the 0.1.0 section; a second run is a no-op |
| 8 | Xadd-in's adoption pull request (8.2), opened alongside pull requests 2 to 4 on the Oxygen head, re-pinned to v0.1.0 after step 7 | the Xadd-in session; the owner merges | both checks green at v0.1.0; Office's `UI Theme` absent, 0, 3, 4, 5, 6, 99 and a non-DWORD resolve as `platforms/winforms/signals.json` says, "not known" falling back to Windows' app mode, then light; with a contrast theme on, no pack colour reaches a custom surface (only if the owner rules D8 A and the declaration opts in; until then the test asserts the packs keep painting, 5.1); the literal guard's counts only fall; `EtlStatusVisualTests` asserts the role, not `#0078D4` (Xadd-in/tests/UI.Tests/EtlStatusVisualTests.cs:50; facts-precedents X8); a screenshot review of light and dark names the native parts that stay light, the six `FlatStyle.System` buttons and five ComboBoxes by name among them (R3, Q5) |
| 9 | The `oxygen` skill, its profile template, and the one sentence for `design-the-experience`, as an mbi-skills pull request (it can start alongside step 3) | the skills session; the owner merges | mbi-skills' guards on `main`; a cold read by an Xadd-in session that follows it end to end |
| 10 | Later Xadd-in sessions migrate `ViewerTheme`, `EtlStyles` and the sizes; the first size or motion is an addition, so under 7.4's 0.y.z rule it arrives as a 0.1.z release (T1) | Xadd-in sessions, through the loop | the same gates; the new families' switch classes; every motion role's reduced value |

### 8.4 ScrapeX, later, in its own session

**Preconditions**, none of which v0.1 settles: the owner's Decision 1 and its follow-on rulings on #1040
rule 3 and R-59 decision 5 (3.8); the `deviceColors` refusal fixed in ScrapeX with a contract test driven
by the payload the real client sends (facts-precedents §1.6, §7 q1); #1055's four theme cards (decided
2026-10-31, unbuilt: ScrapeX/design/appearance.js:22 still has two schemes) built once, as Oxygen's theme
axis, rather than in ScrapeX first and again in Oxygen (facts-precedents V11); Decision 10, what Oxygen's
own files carry in a public MIT repository.

**Then, through the loop, in this order:**
1. An equivalence check first: Oxygen's CSS output against ScrapeX's current `tokens.css`, before ScrapeX
   switches, so nothing moves by accident (judge G8). It will show the 19 one-unit composite differences of
   B-001, such as `#3d3f3e` and `#2f7a57` where the expression gives `#3e3f3e` and `#2e7a57`
   (ScrapeX/design/tokens.css:566, :588, and again in the device block at :648, :661; fact B-001 and
   proposal-automated N6 cite :558 and :580, which at 5922369c hold a comment and `--accent-ink`), for the
   owner to accept or reject.
2. Oxygen gains the CSS emitter, `classic-dark` and the web column of `families.json` (additions, so 0.y.z
   releases under 7.4).
3. ScrapeX pins Oxygen for the first time. The Oxygen pull request that adds ScrapeX to
   `consumers/registry.json` runs `intent --to 1.0.0`, so the release ScrapeX first pins is 1.0.0 (Decision 9 A,
   7.4); this is T3's trigger. ScrapeX's theme blocks in `tokens.css` become generated output; its hand-kept
   second dark block becomes generator output; `appearance.js` reads its registry from Oxygen's.
4. ScrapeX's Supabase readers (ScrapeX/tools/read_supabase_tokens.py, read_supabase_values.py) retire into
   Oxygen's derive step, so Supabase is read in one place. This is the end state of 3.3's interim rule: the
   cross-pin row and its test retire with them (R20).
5. ScrapeX-only values stay in ScrapeX, outside every pack: Google's sign-in colours
   (ScrapeX/design/tokens.css:524-536) and its own departures such as `--line-strong` (:115-125).
6. The update bot goes live with T3's other arrivals (the writer App, `propagate.yml`, `upstream-watch.yml`,
   the registry's online check) and opens update pull requests in both products. 1.0.0 was cut at step 3,
   the release ScrapeX first pinned (Decision 9).

ScrapeX is public, so Oxygen's generated values become public there, as its values already are
(facts-distribution L20). Oxygen's own code goes with them, the bootstrap and the generated headers, and
which licence that code carries in a public MIT repository is Decision 10, ruled before step 3.

## 9. Decisions for the owner

Each decision lists its options with the recommended one first, then effort, risk, impact and
maintenance (S, M, L and Low, Medium, High are judgements built on the cited facts, not measurements),
then a before and after.

**All eleven were ruled on 2026-12-01.** Each decision below opens with its ruling; his words and what
each ruling changes are in "The owner's rulings" at the top of this file.

| # | Decision | Recommended | Blocks |
|---|---|---|---|
| 1 | User-visible switching, given R-74 and R-85 | A: whole-system packs, offered product by product | any second look; nothing in v0.1 |
| 2 | What moves in first | A: Xadd-in's 47 colour roles, Supabase light and dark, C#, the checks | v0.1 |
| 3 | The contrast floor for Oxygen's packs, and what a moved departure does | D: composition first per failing pair, a ruled departure only where none passes or he keeps Supabase exact; part 2 (a): a departure's measured value is a floor, as ScrapeX's #710 | the first tag |
| 4 | How products consume Oxygen | A: pin, committed files, offline and online checks; the bot at T3 | v0.1 |
| 5 | The token format and the generator | A: literal DTCG 2025.10 and Oxygen's own Python generator | v0.1 |
| 6 | The name, the visibility and the home of the repository | A: "Oxygen", private, beside mbi-skills | creating it |
| 7 | A visible choice in Xadd-in's first version | A: Follow Office only, as D7 decided | Xadd-in's adoption |
| 8 | How a session learns the loop while the junction is off | A: one pointer line in Xadd-in | the loop's reach |
| 9 | When Oxygen leaves 0.y.z | A: 1.0.0 when a second product pins it; until then the kind moves the number one place down (7.4) | nothing now |
| 10 | Oxygen's own licence, and what its files carry in a public product | A: Oxygen unlicensed while private; a file it writes into a product is covered by that product's licence, said in the header | ScrapeX joining (T5) |
| 11 | Where the design reference drafts are versioned | A: everything into Xadd-in first, as one pull request; portable parts move to Oxygen when a project first needs them | nothing in Oxygen (the goldens describe themselves); urgent, because the drafts sit on one machine |

### Decision 1. User-visible switching, given R-74 and R-85

**Ruled on 2026-12-01: A, in his framing.** The capability is built; each product enables a switch or not;
one system, Supabase, until it is complete and stable; IBM Carbon named as a possible later system.

What may a user of a product choose, and who decides what each product offers? (Background in 3.8.)

| Option | What it means | Effort | Risk | Impact | Maintenance |
|---|---|---|---|---|---|
| **A. Whole-system packs, offered product by product (recommended)** | Oxygen may hold several complete systems and colour-only palettes inside a system. Each product's declaration offers what the owner admits for it; a control appears only with two complete options. R-74's guard stays, as the rule for palettes; R-85's "one colour choice" becomes "each product offers the complete packs its owner chose; Supabase is the default" | none in v0.1 beyond what is built anyway (the `system` field, the admission guard, the picker rule and the probe packs are small, because light and dark are already two packs: proposal-automated §10.3); M per later system | Medium: it reopens the door R-73 opened, kept shut by completeness (P4) and the two-option rule; the partly dark add-in; every pack multiplies the matrix and the rulings | meets the requirement, product by product | per system: a pin, a reader, a map, gap rows, departures; per palette about 31 to 36 colour cells per theme, R-85's measured cost for `brand` and `blue` (ScrapeX/docs/archive/RULINGS.md:3802-3810), plus rulings |
| B. Whole-system packs, the same set in every product | as A, but every admitted system appears in every product on the same release | as A | Medium-High: one admission changes every product's interface at once, including a product whose native boundary or barred sources do not fit that system | uniform across products | as A, in every product at every release |
| C. Colours only (R-74's model) | Supabase stays the only system; users may choose colour palettes; R-85's single choice is relaxed to several palettes | S per palette: the registry, allowlist and guard exist in ScrapeX (ScrapeX/design/appearance.js:33-146) | Low | does not meet "a different system" | per palette, as above |

If he chooses none, Oxygen behaves as R-85 for good: one system, light and dark only, and nothing built in
v0.1 has to be removed.

**What A or B needs him to rule, each at its trigger** (ScrapeX's rules change in ScrapeX's own session):
- R-74's guard stays as the rule for palettes inside a system; it lives in
  ScrapeX/tests/test_a_palette_may_change_nothing_but_colour.py:48-63 and changes only there, by his ruling.
- #1040 rule 3 and its Barred line re-scoped to "while system S is active, S governs what S covers", with
  bars kept in each product's profile: before a second system is offered anywhere (facts-precedents V4).
- R-59 decision 5 superseded for the design layer: before ScrapeX's design layer becomes Oxygen output.
  This stays open for him. A related signal, not a ruling on it: asked "Does #1040 reach ScrapeX's pages
  on mbiXsite?", he answered «حاليا لا تتبع النظام ولكن سنعممه», recorded as "not now, but it will be
  extended later" (https://github.com/muhammadbayoumi/ScrapeX/issues/1040#issuecomment-5810579879,
  2026-09-24). The question was about #1040 and mbiXsite, not about a global design contract.
- The words users see for each system: neutral labels from each product's copy layer, the credit in the
  NOTICE (#740): before the first picker.

**Before and after.**
- *Before.* ScrapeX's appearance panel offers a "Colour style" with one tile, "ScrapeX" (#1571;
  ScrapeX/design/appearance.js:33-43, the label at :290); Xadd-in offers nothing; and the last time an appearance choice could
  carry a whole design system (R-73), three of four choices painted "the old 9px radius, 14px body, 400/700 weights, Segoe UI"
  (R-74's measurement, ScrapeX/docs/archive/RULINGS.md:2965-2981).
- *After A*, once a second system is admitted and Xadd-in's declaration offers it: Xadd-in's Appearance
  setting shows Style with two neutral tiles; choosing the second repaints the add-in's own dialogs with
  that system's colours, radius and motion, gives native controls its colours where Windows allows, and
  keeps Windows' button order. ScrapeX shows nothing new until its own declaration offers it.
- *After B*, both products show the new tile on the same release. *After C*, users pick among Supabase
  palettes; shape, type and motion never move.

### Decision 2. What moves in first

**Ruled on 2026-12-01: A.**

| Option | What it means | Effort | Risk | Impact | Maintenance |
|---|---|---|---|---|---|
| **A. Xadd-in's first need only (recommended)** | 8.1: the 47 colour roles, Supabase light and dark, the C# output, both checks, the ledger and release, `upstream-checkout`, and judge G9's four probe packs with the no-decision probe; the scaffold kinds, `triage` and the hybrid probe wait for their triggers (4.4, 3.7) | M in Oxygen (four pull requests). Of that, the system and palette axes the probes exercise are the one part no product consumes yet: S, a judgement. Proposal-automated counts "the admission guard, the picker rule, the `system` field" as small "because light and dark are already two packs" (§10.3 item 3); the palette step of the build and the probe fixtures come on top. Xadd-in's side is the D1 refactor D7 needs anyway | Low-Medium | Xadd-in's dialogs follow a dark Office from one source; the N-system machinery is tested; users see no choice yet (T4) | Low |
| B. A, plus the non-colour families and the stored choice now | radius, spacing, type sizes, control heights, dialog widths and motion with reduced values (XADDIN-DESIGN-REFERENCE.md:1612-1619); the preference schema and vectors | M+ | Medium: values ahead of Xadd-in's migration, which its literal guard spreads over many sessions; the reduced-motion policy is still open (D37) | sizes are ready the day Xadd-in wants them | outputs nobody reads must stay green |
| C. A, plus ScrapeX's needs now | the CSS emitter, `classic-dark`, the equivalence check, ScrapeX's readers retired | L | Medium-High: builds for a product whose rulings (Decision 1) are not made, and may be redone if he keeps R-74 and R-85 | ScrapeX can join sooner | a second emitter and theme with no consumer |

**Before and after.**
- *Before.* With Excel in Black, an update error opens a white dialog, `#FFFFFF` plate and `#323232` text,
  because the colours are `static readonly` fields fixed when the type loads
  (Xadd-in/mbiXaddin/Infrastructure/UI/DialogTheme.cs:45-64).
- *After A.* The dialog opens on the `supabase.dark` pack: plate `#131413` (fact B-009) with `#edefee` text at
  15.99:1 (XADDIN-DESIGN-REFERENCE.md:2160), from one generated file; its sizes stay Xadd-in's own until T1.

### Decision 3. The contrast floor for Oxygen's packs, and what a moved departure does

**Ruled on 2026-12-01: part 1 B, strict WCAG 2.2 AA in every pack**, each new value chosen from pictures,
with his general rule that where a source is imprecise Oxygen sets its own exact limit; ScrapeX follows when
it joins. **Part 2 was not asked**: with no departure allowed, it is moot.

Supabase's own values fail strict WCAG 2.2 AA. For non-text, the light focus ring measures 1.47:1 on the
background, and every control boundary is under 3:1 in both themes (facts-runtime §5.2); for text, the
pairs listed in 3.7 fail (T21, T24 and T35 in light, T39 in both). The gate needs his answer before the
first tag.

**What he has ruled before, in full.** ScrapeX's record holds two answers, one for each kind of pair, and
the shared skill now adds a rule for both.
- *Non-text pairs: Supabase's value, kept as a ruled floor.* Under R-85 (2026-08-31) two non-text pairs went
  below the floor they ask for and stayed there, each at its measured value: the light focus ring at
  1.466:1 and `lineStrong` on surface at 1.542:1, and "He was given 1.47:1 before he ruled"
  (ScrapeX/tests/test_panel_dom.py:1505-1520; ScrapeX/design/tokens.css:218-227). #1040 then answered "A
  Supabase value below the WCAG 2.2 AA floor: Supabase, for now" (facts-precedents V9).
- *Text pairs: Supabase's values, composed differently.* Twice he granted a mandate that kept every value
  Supabase's and changed the pairing. Warning words, where "`warning-600` on white is ≈3.05:1": the icon
  keeps the hue and the words take the foreground colour, "Supabase's values only, composed differently"
  (#1542; ScrapeX/docs/DESIGN-SYSTEM-SOURCES.md:244). Classic dark placeholders, chosen from pictures on
  2026-10-31, drawn in `--muted` at 7.643:1 instead of Supabase's `--text-subtle` at 4.253:1: "Every value
  stays Supabase's and one pairing departs, so the PR that builds it adds a mandate row, as #1542 did for
  warning text" (https://github.com/muhammadbayoumi/ScrapeX/issues/1055#issuecomment-6540973897;
  facts-precedents V9).
- *The shared skill, merged on mbi-skills `main`, puts composition first for every failing value*: "A
  design-system value that fails a WCAG criterion is not quietly replaced. First look for a composition that
  keeps the system's values and passes; only then offer a departure"
  (mbi-skills/skills/design-the-experience/SKILL.md:120-122). Xadd-in's reference already proposes
  compositions for the warning hue (DC-A1 option A, XADDIN-DESIGN-REFERENCE.md:1920-1924) and the close X
  (DC-C4 option A, :1828), and for the light ring it shows `--brand-link` #0a844e at 4.67:1 beside Supabase
  exact (DC-F5 option B, :430), while recommending Supabase exact there because he ruled that very trade-off
  for ScrapeX (:433).

**Part 1: the floor.** The recommended option is listed first; the letters are kept as the options were
first written.

| Option | What it means | Effort | Risk | Impact | Maintenance |
|---|---|---|---|---|---|
| **D. Composition first, pair by pair (recommended)** | for each failing pair, a picture of Supabase exact beside each composition of the system's own values that passes; he chooses. A chosen composition is a mandate row: the pairing changes and no value is invented, so the role's `pairs` in `roles.json` change with it, and where a component draws another role, the product's code changes too. Supabase exact, or a pair no composition passes, becomes a departure row as in A | S-M: the reference has already drawn candidates for most failing pairs (DC-A1, DC-C4, DC-F5); `sources/mandates.json` arrives in v0.1 (T11) if he picks a composition | Low-Medium: each composition departs from Supabase's own pairing and is re-opened at every re-pin (ScrapeX/docs/DESIGN-SYSTEM-SOURCES.md:239; mbi-skills/skills/design-the-experience/SKILL.md:61-62); control boundaries will likely stay departures, since no Supabase border reaches 3:1 and raising `--contrast` flattens the text tiers (XADDIN-DESIGN-REFERENCE.md:425, :431, :1827) | what ScrapeX did for its text pairs and what the shared skill asks for every failing value; no value from outside the system | a mandate row per composition, re-opened at a re-pin; departures as in A |
| A. Carry #1040's answer into Oxygen, pack by pack | his ScrapeX ruling, "A Supabase value below the WCAG 2.2 AA floor: Supabase, for now" (facts-precedents V9), applied to Oxygen: each sub-floor pair is a departure row for that pack at its measured value, citing his ruling; never inherited by another pack or system; what a moved value does is part 2; a pending row blocks the release | S | Low for the build; for users, the light ring at 1.47:1, boundaries under 3:1 and the failing text pairs stay as Supabase ships them | Supabase exact. It is what ScrapeX did for its two non-text pairs under R-85 (ScrapeX/tests/test_panel_dom.py:1505-1520), not what it did for text pairs (#1542, #1055), and it skips the composition step the shared skill asks for | a row per pair, re-checked as part 2 rules |
| B. Strict WCAG 2.2 AA in every pack | mandates move the ring and every control boundary to at least 3:1, and any text pair to 4.5:1; each value designed from pictures | M | Medium: departs from Supabase in many roles; Xadd-in and ScrapeX disagree until ScrapeX adopts the same mandates | the strongest accessibility | mandates to re-check at every re-pin |
| C. AA for focus only | a mandated ring of at least 3:1 against every backdrop it meets, in every pack; control boundaries as departures, as in A | S-M | Low-Medium: one departure from Supabase, in the role keyboard users depend on (focus indicators fall under SC 1.4.11; SC 2.4.7 asks that focus be visible: facts-runtime §5.1) | keyboard focus visible in every pack | one mandate per system |

**Part 2: what a ruled departure does when its measured value moves** (after a re-pin, a mandate or a
change of pairs). The evidence does not settle this; ScrapeX's own rule and the judge's graft disagree.

| Option | What it means | Effort | Risk | Impact | Maintenance |
|---|---|---|---|---|---|
| **(a) ScrapeX's #710 rule (recommended)** | the measured value is a floor. A fall below it fails until he re-rules; a rise passes, and the pull request lists it for him to raise the floor, or to delete the row once the pair meets WCAG: "A move upward passes: the floors stay floors (#710), and raising a ruled value is his call, not a failure" (ScrapeX/tests/test_panel_dom.py:1508-1511) | S | Low: a row may understate its pair until he raises it, never overstate it | his own ruled precedent, carried over; an improvement never turns CI red | a listed rise to look at after a re-pin |
| (b) Judge G11 | any move fails as stale until he re-rules it: "A departure is re-ruled whenever its measured value moves, worse or better" (judge G11). Flexible, which proposed it, cites ScrapeX/tests/test_panel_dom.py:1464-1550 for "worse OR better" (proposal-flexible §11.1, row G6), and those lines say the opposite (:1510-1511) | S | Medium: a re-pin that improves a pair turns Oxygen's CI red, and nothing is released until he rules | every row always equals its measurement ("a stale record is a wrong record", judge G11) | a ruling per moved row after every re-pin |

A middle form exists in proposal-automated: a rise passes until the pair meets its threshold, and then
fails until the row is deleted, "so a fixed failure cannot come back" (proposal-automated §7.2,
`test_a_departure_is_ruled_and_still_needed`). It is (a) with the listed deletion made compulsory.

**Before and after.**
- *Before.* ScrapeX ships a light focus ring at 1.466:1, accepted by his ruling (ScrapeX/design/tokens.css:218-227),
  and its warning words and Classic dark placeholders as compositions of Supabase's values (#1542, #1055);
  a strict gate would refuse Supabase's own light theme, and nothing stops a second system inheriting
  Supabase's acceptance.
- *After D.* Before the first tag he sees, for the light ring, Supabase's #98e3c0 at 1.47:1 beside
  `--brand-link` #0a844e at 4.67:1 (XADDIN-DESIGN-REFERENCE.md:430), and for warning text the words in the
  foreground colour beside the warning glyph (DC-A1). Each choice becomes a mandate row or a departure row;
  the boundaries no composition passes stay departures. A second system starts with no departure and no
  mandate, and must earn each one.
- *After A.* Oxygen's `supabase.light` pack carries the row "ring on background, 1.47:1, ruled under
  #1040"; a second system starts with no departure and must earn each one. *After C*, a keyboard user in a
  light dialog sees a ring of at least 3:1, while input borders stay Supabase's.
- *A re-pin, under part 2.* Suppose a newer Supabase raises the light ring from 1.47:1 to 1.80:1 and lowers
  input over field from 1.44:1 to 1.40:1 (illustrative numbers). Under (a) the ring passes, the pull
  request lists "ring on background 1.47 → 1.80: raise the floor?", and the input pair fails until he
  re-rules it. Under (b) both rows fail as stale, and nothing is released until he re-rules both.

### Decision 4. How products consume Oxygen

**Ruled on 2026-12-01: A**, with his principle that products share every value, with no difference between
them, even a slight one.

| Option | What it means | Effort | Risk | Impact | Maintenance |
|---|---|---|---|---|---|
| **A. Pin, committed generated files, offline and online checks (recommended)** | section 5: release on green; the session re-pins until T3; the bot from T3; a fine-grained read token per product now, two GitHub Apps at T3 | M | Low: builds offline; one writer; the released-tag proof; CRLF handled (judge A5, A9) | High | Low-Medium: one secret per product; the bot only at T3 |
| B. The same pin and files, offline stamp check only (proposal-lean) | re-pins by hand; no credential, no online check | S | Medium: offline, a stamp naming a tag at an unreleased commit passes, and nothing proves a file equals Oxygen at a release (judge L4) | High for one product, the weakest propagation | Low |
| C. Packages per platform through GitHub Packages | NuGet `lib/net48`, npm | L: a packaging lane per platform and a .NET Framework lane (facts-distribution §5) | Medium: a classic token on disk, since fine-grained tokens cannot read Packages (E13, E33); private quotas (E41); `packages.config` copies content files in as editable files (E17, E18) | Medium: sessions cannot read Oxygen's reasons from a package | Medium-High |

**Before and after.**
- *Before.* The warning colour lives three times with two values in Xadd-in alone:
  `Color.FromArgb(240, 164, 0)` in Xadd-in/mbiXaddin/Infrastructure/UI/DialogTheme.cs:118 and
  Xadd-in/mbiXaddin/UI/TaskPane/Views/LogViewerPanel.cs:85, `#FFB900` in
  Xadd-in/mbiXaddin/UI/TaskPane/EtlStyles.cs:28 (facts-standards §4.4); ScrapeX keeps its own.
- *After A.* A session adds one mandate row in Oxygen; CI posts the contrast table; the owner merges; the
  release tags it; the session (the bot from T3) opens "Oxygen v0.x" in Xadd-in; its checks prove the files
  equal Oxygen at that tag; the owner merges. Nobody edits a product file by hand.

### Decision 5. The token format and the generator

**Ruled on 2026-12-01: A, chosen for him** by his criteria (practical, scalable, most sustainable), since he
left the choice to the session.

| Option | What it means | Effort | Risk | Impact | Maintenance |
|---|---|---|---|---|---|
| **A. Literal DTCG 2025.10 and Oxygen's own Python generator (recommended)** | sections 4.1-4.4: the Format and Color modules with no aliases, validated against the official schemas; one Python package reads, derives, composes, emits, checks and releases; the standard library on every path a product runs | M | Low-Medium: drift from the spec is bounded by the subset and the official schema (judge L6, S1) | one language with the owner's existing tools; no Node.js, which is not installed on this machine (judge F1) | Low |
| B. DTCG with an authored resolver; Terrazzo 2.11 generates, with Oxygen plugins for C# and literal CSS | facts-standards' recommendation B1 | M | Medium: Node.js on every Oxygen change and in every contributing session; its Swift and Android plugins are experimental (facts-standards §2.2) | resolver semantics from a maintained tool | plugin API upgrades |
| C. Style Dictionary 5.8 with custom formats and an Oxygen resolver layer | until its issue #1590 ships | M+ | Medium: the layer is thrown away when core support lands; Node.js 22 or later, against ScrapeX's Node 20 | the most built-in mobile outputs | Medium |

The derive step and the C# emitter are Oxygen's own code in every option, since DTCG has no formulas and
"No tool or package outputs C# (WinForms)" (facts-standards Summary, §4.1 items 3-4).

**Before and after.**
- *Before.* Supabase's roles are formulas that a browser evaluates and WinForms cannot (facts-standards §3.6),
  and no tool writes C# for WinForms.
- *After A.* `python -I tools/oxygen.py build` writes literal packs and the C# file; CI validates every pack
  against the official schema; the day a mobile app arrives, Style Dictionary can read those packs with no
  resolver at all.

### Decision 6. The name, the visibility and the home of the repository

**Ruled on 2026-12-01: A.** "Oxygen", private, beside mbi-skills; `$extensions` key
`io.github.muhammadbayoumi.oxygen`.

| Option | What it means | Effort | Risk | Impact | Maintenance |
|---|---|---|---|---|---|
| **A. "Oxygen", private, beside mbi-skills (recommended)** | the owner creates it himself; the clone lives at `C:/Users/Muham/Desktop/mbi/Oxygen`; project sessions may open worktrees in it, as the skills session does in mbi-skills; the `$extensions` key is built from a name he controls (for example `io.github.<account>.oxygen`) | none | Low: every product's online check needs a read secret; fork pull requests of public ScrapeX run the offline check only; protections on a private repository depend on his plan (E46) | his quoted decisions, the product registry and the private product's name stay private | one secret per product |
| B. "Oxygen", public | as A, but anyone can read it | none | Medium: his quoted decisions, the private Xadd-in's name and paths, and links to private issues become public; every published value needs its NOTICE (already done for ScrapeX's) | no read secret anywhere; fork pull requests can run the online check | less secret upkeep, more care with every word written |
| C. Another name, chosen now | — | S now; L later | Low now; a rename after v0.1 is a MAJOR in every product, because the name is in the generated namespace (`Oxygen.Tokens`), the file names (`oxygen.json`, `oxygen_pin.py`), the skill's name and the `$extensions` key | none | none |

**Before and after.**
- *Before.* D1 is answered "Oxygen" and nothing exists (XADDIN-DESIGN-REFERENCE.md:2058); the memory forbids
  creating it before his approval (memory/oxygen-design-hub.md:20).
- *After A.* He creates the private repository; Xadd-in's CI holds one read secret; a session clones it
  beside mbi-skills and works in worktrees; generated code reads `Oxygen.Tokens.ThemeColors.MutedForeground`.

### Decision 7. A visible choice in Xadd-in's first version

**Ruled on 2026-12-01: A.**

| Option | What it means | Effort | Risk | Impact | Maintenance |
|---|---|---|---|---|---|
| **A. Follow Office only (recommended)** | D7 as decided on 2026-11-30 (XADDIN-DESIGN-REFERENCE.md:2148); no setting, no stored record | none | Low | a dark Office gives dark dialogs by itself; no user choice yet | none |
| B. Follow Office by default, plus Light and Dark overrides | D7's set-aside option C (:2156): a menu, a JSON record under the add-in's roaming root, the stored-choice schema and vectors in Oxygen v0.1 (T2 now) | S (proposal-lean §11.2 D2) | Low, but it re-opens a decision taken the same day; one more setting to explain | "an option in every program" is visible at once, with two real choices | a persisted setting and its vectors |

**Before and after.**
- *Before.* Excel in Black, a white dialog; no setting anywhere.
- *After A.* The dialog follows Office: dark in Black or Dark Gray, light in Colorful or White.
- *After B.* A user who wants light dialogs in a black Excel chooses Light once; the choice survives
  ClickOnce updates because it lives under the roaming root (facts-runtime §1.5).

### Decision 8. How a session learns the loop while the junction is off

**Ruled on 2026-12-01: A.**

| Option | What it means | Effort | Risk | Impact | Maintenance |
|---|---|---|---|---|---|
| **A. One pointer line in Xadd-in (recommended)** | a line in a file every Xadd-in session loads (Xadd-in has no `CLAUDE.md` today): before typing a design value, read the `oxygen` skill and this repository's `oxygen.json` | S | Low; a new rules file in Xadd-in is his call | sessions follow the loop from the first Xadd-in pull request | one line to keep true |
| B. Restore the junction first, by the agreed order | ScrapeX #2036 and #2075 merge, then his word, from the real Terminal (memory/junction-off-until-issue-3.md:15-22); then rely on the skill alone | S, but gated on two ScrapeX pull requests | Medium: a live junction is the shadowing hazard of mbi-skills #3; personal skills do not reach cloud sessions (memory/all-skills-in-mbi-skills.md:22) | every project gets every skill | none beyond the junction |
| C. No carrier | Oxygen's README, its template and its CI carry the loop; sessions read the skill when told | none | Medium-High: sessions may never learn the loop (judge R6) | the weakest | none |

**Before and after.**
- *Before.* A session that needs a hover colour types a literal; one hover grey already lives in four places
  under four names, `#F0F0F0`, `#EAEAEA`, `#F5F5F5`, `#EBEBEB` (XADDIN-DESIGN-REFERENCE.md:2070).
- *After A.* The session reads the pointer, finds `color.accent` at the pin and uses it; had Oxygen lacked
  it, the session would have recorded it in Oxygen in the same work.

### Decision 9. When Oxygen leaves 0.y.z

**Ruled on 2026-12-01: A.**

| Option | What it means | Effort | Risk | Impact | Maintenance |
|---|---|---|---|---|---|
| **A. 1.0.0 when a second product pins Oxygen (recommended)** | SemVer: "Major version zero (0.y.z) is for initial development. Anything MAY change at any time" (facts-distribution E19). Until then the computed kind moves the number one place down, Cargo's documented convention for 0.y.z: a MAJOR raises the middle number, a MINOR or PATCH the last (7.4); `intent --to 1.0.0` cuts 1.0.0 in the pull request that registers the second product | S: the mapping in `intent` and its tests | Low: one product, whose session re-pins in the same work, absorbs early changes; the ledger still marks each breaking change as MAJOR | the contract settles against two products | none beyond the rule's tests |
| B. 1.0.0 with the first release | every breaking change is a MAJOR from day one | none | Low-Medium: each rename while the contract settles becomes a MAJOR | an early promise of stability | more major releases |

**Before and after.** *Before*: no version exists. *After A*: Xadd-in pins v0.1.0; the sizes arrive as an
addition, v0.1.1; the first breaking change, say a renamed role, is v0.2.0, its ledger entry marked MAJOR;
the release that registers ScrapeX is 1.0.0 and is ScrapeX's first pin (8.4 step 3); every later breaking
change is a MAJOR the computed bump enforces. *After B*: v1.0.0 first, and the renamed role is v2.0.0.

### Decision 10. Oxygen's own licence, and what its files carry in a public product

**Ruled on 2026-12-01: A.**

Oxygen's code reaches products in two forms: the bootstrap `oxygen_pin.py`, which every product commits
(5.1), and the generated files under Oxygen's header (5.2), whose values come from Supabase under the
NOTICE (7.7). Xadd-in is private and has no `LICENSE` at its root; ScrapeX is public under "MIT License"
(ScrapeX/LICENSE:1; facts-distribution L20) and commits Oxygen's files from T5. What Oxygen's own code
carries there is his to say. Nothing below is legal advice: whether each option has the effect described
is unverified (general knowledge). A repository without a licence keeps every right with its owner:
"without a license, the default copyright laws apply, meaning that you retain all rights to your source
code" (https://docs.github.com/en/repositories/managing-your-repositorys-settings-and-features/customizing-your-repository/licensing-a-repository,
read 2026-12-01).

| Option | What it means | Effort | Risk | Impact | Maintenance |
|---|---|---|---|---|---|
| **A. Oxygen stays unlicensed while private; a file it writes into a product is covered by that product's licence, said in the header (recommended)** | Oxygen has no `LICENSE`. Every generated header, the bootstrap's included, gains one line: "Covered by the licence of the repository that holds it". In ScrapeX that is MIT; in Xadd-in, which has no `LICENSE`, every right stays his | S: one header line and its test | Low-Medium: the bootstrap and the generated files become reusable under MIT by anyone who reads public ScrapeX, while Oxygen's generators, registers and decisions, which never leave it, keep all rights; that one header line suffices is a legal reading, unverified | each repository stays under one licence, so public ScrapeX holds no file under other terms | none beyond the header test |
| B. Oxygen takes a licence of his choice now, named in every header | a `LICENSE` in Oxygen with the licence he picks; every generated header and the bootstrap name it | S, plus his choice of licence | Low: each file states its terms wherever it lands; but if he picks anything other than MIT, public ScrapeX holds files under terms other than its own | the clearest provenance per file | a header line, held equal in every file by a test |
| C. The bootstrap stays out of public products; their CI fetches it at the pin | ScrapeX commits only generated files; its workflows fetch `oxygen_pin.py` from Oxygen at the pinned commit, with the read secret, before running it | M: a fetch step and a cache in each workflow | Medium: Oxygen is private, so the fetch needs the secret, which fork pull requests never receive (5.5); they would lose even the offline check, and a fresh clone could not check itself offline | public ScrapeX holds no Oxygen code, only generated values | a fetch step per workflow |

B suits him if he wants every file to name one licence everywhere; C only if no line of Oxygen's code may
ever be public.

**Before and after, for ScrapeX's public repository.**
- *Before.* ScrapeX holds no Oxygen file; its MIT licence covers everything it holds (ScrapeX/LICENSE:1-13).
- *After A.* `tools/oxygen/oxygen_pin.py` and the generated CSS sit in ScrapeX, each header saying it is
  covered by the repository's licence, so a reader of the public repository may reuse them under MIT, while
  Oxygen itself stays closed.
- *After B.* The same files, each naming the licence he chose for Oxygen; if it is not MIT, ScrapeX's README
  or NOTICE names that second licence beside Supabase's.
- *After C.* Only the generated CSS is in ScrapeX. Its offline check must first fetch the bootstrap with
  the read secret, so a fork's pull request runs no Oxygen check at all.

### Decision 11. Where the design reference drafts are versioned

**Ruled on 2026-12-01: into Oxygen, not Xadd-in, as old drafts, as they stand**, under `drafts/`; neither A nor
B as offered. This blueprint's folder goes with them.

The largest body of reference material made so far lives in C:/Users/Muham/Desktop/mbi/out/design-reference-drafts,
in no repository, on a machine that loses power without warning (memory/xaddin-design-system-supabase.md:17):
XADDIN-DESIGN-REFERENCE.md (2,974 lines), XADDIN-DESIGN-SYSTEM-SOURCES.md (515), MBI-SKILLS-LINKAGE.md
(703), the reference's nine parts, three issue drafts, the 1,172 facts in `facts/` and their three tools in
`tools/` (directory listing and line counts, 2026-12-01). The reference warns that the scratchpad holding
its facts "is temporary: anything worth keeping should move somewhere durable" (XADDIN-DESIGN-REFERENCE.md:109),
and its query commands still name a temporary scratchpad path (:104-106). Each fact already carries a
`scope` (platform-agnostic, web-specific, scrapex-specific or xaddin-specific, a field of the fact files),
which answers the portability question of 6.1 step 4 in advance.

| Option | What it means | Effort | Risk | Impact | Maintenance |
|---|---|---|---|---|---|
| **A. Everything into Xadd-in first, in one pull request (recommended)** | the folder as it stands goes under Xadd-in's `docs/design-system/`, beside the audit and the global mapping already there (Xadd-in/docs/design-system/MBIXADDIN_GLOBAL_MAPPING.md, MBIXADDIN_UI_AUDIT.md), with the scratchpad paths in its query commands corrected. Afterwards each portable part (a Supabase fact, a WinForms platform fact, a gap row that reads the same in any WinForms product) moves to Oxygen's `sources/` or `platforms/winforms/` in the pull request of the project that first needs it, through the loop, leaving a pointer behind | S: one Xadd-in pull request, no rewriting | Low-Medium: portable knowledge sits in a product repository for a while; Xadd-in is private, so his quoted decisions stay private | the material is safe at once, and D6, D7 and D9 land in Xadd-in's record, where 2.5 puts them | one pull request per later move, made only when needed |
| B. Split now: portable parts into Oxygen, Xadd-in's own into Xadd-in | by each fact's `scope` and each section's subject: Supabase facts, the WinForms platform facts and the gap register (XADDIN-DESIGN-REFERENCE.md:2758 onwards) into Oxygen's `sources/` and `platforms/winforms/`; the D-decisions, surfaces and Xadd-in facts into Xadd-in's `docs/design-system/` | M-L: 1,172 facts and a 2,974-line document to divide; Oxygen must exist first | Medium: a split document loses cross-references, and the split front-loads work the loop spreads over sessions, "each part is verified when a screen first uses it" (memory/xaddin-design-system-supabase.md:17) | Oxygen opens with its WinForms facts | two homes kept consistent from day one |
| C. Leave the drafts where they are | nothing moves | none | High: one machine that loses power; versioned tests would carry the fact ids of a folder no one else can open | none | none, until the loss |

**Before and after.**
- *Before.* The reference, its sources, the linkage plan and the fact store exist only in
  `out/design-reference-drafts`; the goldens of v0.1 would cite fact ids that no repository holds.
- *After A.* One Xadd-in pull request versions the folder. Oxygen's goldens still describe themselves (3.7),
  and their fact ids can be looked up in a versioned file. When Xadd-in's first dark dialog needs the
  WinForms contrast facts, that session moves those rows into Oxygen and leaves a pointer.
- *After B.* Oxygen opens with `platforms/winforms/` and a seeded gap register; Xadd-in's docs hold only its
  decisions, surfaces and facts.

## 10. Risks and open questions

### 10.1 Risks

| # | Risk | Evidence | What contains it | What remains |
|---|---|---|---|---|
| R1 | No design satisfies the new requirement together with R-74 parts 2-3, R-85's single choice and #1040's Barred line; a second look waits for his rulings | 3.8; ScrapeX/docs/DESIGN-SYSTEM.md:35-40; ScrapeX/docs/DESIGN-SYSTEM-SOURCES.md:260 | Decision 1; v0.1 behaves as R-85; nothing in ScrapeX changes | none, by design: the rulings are his |
| R2 | Contrast debt: Supabase's own values fail strict AA for non-text, and every added pack multiplies the checks, the rulings and the screenshot reviews | facts-runtime §5.2; "168 executions over 8 states → 21 over 2" (ScrapeX/docs/archive/RULINGS.md:3810) | Decision 3 before the first tag: compositions first, then departures per pack, never inherited, failing when their value falls, a rise listed or failing as Decision 3 part 2 rules; the Matrix impact field; a look is offered only by an owner decision | the owner's time per new pack |
| R3 | A partly dark add-in. Windows keeps drawing 8 `FlatStyle.System` assignments: 4 on buttons (Xadd-in/mbiXaddin/UI/TaskPane/Views/LogViewerPanel.cs:672 in the `MakeButton` factory, called at :645, :648 and :651; :1081; :1092; Xadd-in/mbiXaddin/UI/TaskPane/Views/UpdateRequiredView.cs:206) and 4 on DropDownList ComboBoxes (Xadd-in/mbiXaddin/UI/TaskPane/Views/DataExplorerPanel.cs:90; LogViewerPanel.cs:641; :853 in the `MakeFilterCombo` factory, called at :794 and :798; Xadd-in/mbiXaddin/UI/TaskPane/Views/UserGuideView.cs:56), so 6 buttons and 5 ComboBoxes at run time. Scroll bars stay light, and title bars too unless the DWM dark flag is requested. How those ComboBoxes and TabControl render under a dark `BackColor` is unverified | facts-runtime §1.3 (which counts the 8 assignments), §7 q11; judge S6; `git grep` at Xadd-in b3a4b11 | named to the owner here; a screenshot review per pack that covers the five ComboBoxes by name (Q5); the DWM dark title bar where Windows 11 build 22000+ allows it | the native parts stay light: native-first's accepted cost |
| R4 | Machinery that outgrows one consumer | proposal-automated §9.2 risk 1 | staging by triggers (2.4): no bot, no writer and no upstream watch before T3; the writer is switched off by deleting one secret (judge A11) | the ledger and the two checks from v0.1 |
| R5 | Review is a process, not a lock; the admission guard proves a file, not consent; and the red online check on an unreleased pin (6.1 step 6) blocks a merge only where branch protection requires it and applies it to administrators, since by default its restrictions "don't apply to people with admin permissions to the repository" | facts-distribution E46; judge A13; https://docs.github.com/en/repositories/configuring-branches-and-merges-in-your-repository/managing-protected-branches/about-protected-branches | the owner merges everything; computed checks carry the weight; a red check is a stop sign he does not merge past; the bot's identity (T3) separates its pull requests | depends on his GitHub plan (Q1) |
| R6 | The loop has no automatic carrier: the junction is off, and Xadd-in has no `CLAUDE.md` | memory/junction-off-until-issue-3.md:15-22; checked 2026-11-30 | the skill machinery is merged on mbi-skills `main` since 2026-11-30; Decision 8; the template and CI enforce the result either way | until Decision 8 or the junction, a session must be told |
| R7 | Credentials: each product's online check needs a read secret; a missing or expired one turns it red; fork pull requests of public ScrapeX run offline only | facts-distribution L11, §1.6; proposal-automated §4.3 | the job names the secret to create; the offline check needs none | a secret per product to keep alive |
| R8 | Derivation fidelity: B-001 clips where CSS Color 4 maps gamut; whether the two matrix sets ever round a channel differently is unverified; ScrapeX's shipped composites differ by one unit in 19 places | facts-standards §4.5; proposal-lean §5.2; proposal-automated N6 | goldens against the reference's verified hexes; one method, named in `color.py`; the 19 differences ruled when ScrapeX joins | a role the reference never computed |
| R9 | Office's theme signal is undocumented: values 0, 3, 4, 5 come from a Microsoft Q&A answer, "use system setting" is unknown, and the value may be absent | facts-runtime §1.4 | "not known" falls back to Windows' app mode, then light, under a test per value; `platforms/winforms/signals.json` records each source's standing | Q2 |
| R10 | Two Python versions: 3.14.10 on the owner's machine, 3.12 on GitHub's images | judge R10 | the standard library only on every product path; the bootstrap tested on both | none known |
| R11 | ScrapeX's live `deviceColors` refusal (HTTP 400 on every real appearance save) persists until a ScrapeX session fixes it | facts-precedents §1.6 | the stored-choice vectors prevent it in Oxygen's products once each adopts them | a ScrapeX issue, outside this run (read-only) |
| R12 | Two pull requests that bump from the same `main` could ship under one number; the mechanism rests on the changelog conflicting, not on `version.json` | judge A14; git's identical-change merge is unverified (general knowledge) | the release refuses when ledger entries exist after the last tag while `version.json` still equals it | none, once that refusal exists |
| R13 | Xadd-in's hosted CI never compiles the add-in, so a removed generated name that the add-in uses surfaces only at release, on the self-hosted runner | Xadd-in/.github/workflows/ci.yml:11-14; Xadd-in/.github/workflows/release.yml:63 | deprecation a minor release first (CS0618); the update pull request lists every use; pure consuming code file-linked into the net8 tests fails there | a MAJOR update may need a local or self-hosted build before merge (Q12) |
| R14 | Roles named after Supabase fit a second system badly | facts-runtime §4.1 (Material Web: no warning, success or info role) | the gap rule; roles enter only by need | a real cost at the second system, accepted by design |
| R15 | A re-pin moves many values at once and re-opens departures | proposal-lean §12.2 R10; mbi-skills/skills/design-the-experience/SKILL.md:61-62 | a MINOR release; the diff lists every moved role; departures re-checked automatically | the owner's time |
| R16 | The portability guard could block honest citations: ported code names ScrapeX as its origin | 2.5 | the guard exempts pinned citations (`Repo@sha:path:line`), `decisions/` and `consumers/registry.json` | the exemption list must stay short; a test lists it |
| R17 | CRLF in a Windows working tree, or an editor's BOM, breaks byte comparisons | P7; ScrapeX/CLAUDE.md:165-166 | every comparison normalises CRLF to LF; the generator writes LF without a BOM; CI runs on Windows and Ubuntu | none known |
| R18 | On this PC a sandboxed shell hides machine-level writes | memory/sandboxed-shell-writes.md:11-18 | caches are read back by the same session; secrets, the junction and anything another program needs are done by the owner or from the real Terminal | none known |
| R19 | Goldens rest on facts that are verified for colour but only "gathered" for Xadd-in's code (F-029 to F-124) | facts-standards §5 q7; proposal-automated §9.2 risk 13 | v0.1 uses only the verified colour facts (B-009 to B-028, B-M1-001, B-M1-002) as goldens | each later part is verified when a screen first uses it (memory/xaddin-design-system-supabase.md:17) |
| R20 | Until ScrapeX joins, Supabase is read in two places, Oxygen's ported readers and ScrapeX's own, so a re-pin of either would leave Xadd-in and ScrapeX on different Supabase commits with nothing to notice | ScrapeX/tools/read_supabase_tokens.py:129-134; ScrapeX/design/supabase.NOTICE.txt:20; MBI-SKILLS-LINKAGE.md:433-434 | the interim rule of 3.3: the pinned row of ScrapeX's NOTICE pin and its offline test; an Oxygen re-pin opens a ScrapeX issue; the end state is 8.4 step 4 | a re-pin made inside ScrapeX shows only when a session next refreshes the pinned row; until then the test compares against the last ScrapeX commit recorded |
| R21 | The design reference, its sources, the linkage plan and the 1,172 facts are in no repository, on a machine that loses power without warning | memory/xaddin-design-system-supabase.md:17; XADDIN-DESIGN-REFERENCE.md:109 | Decision 11; goldens that describe themselves, so no Oxygen test rests on the folder (3.7) | the drafts can be lost until Decision 11 is carried out |

### 10.2 Open questions

Each needs the owner, or a measurement on his machine.

| # | Question | Why it matters | Where it is answered |
|---|---|---|---|
| Q1 | Which GitHub plan is the account on? | protected branches, code owners and required reviewers on private repositories come with Pro (facts-distribution E46). Without protected branches, a red check in private Xadd-in, the online check on an unreleased pin included (6.1 step 6), blocks nothing by itself, so each is a stop sign the owner must not merge past (whether repository rulesets offer another route on his plan is unverified); and even with Pro a required check binds him only if the rule applies to administrators, since by default it does not (https://docs.github.com/en/repositories/configuring-branches-and-merges-in-your-repository/managing-protected-branches/about-protected-branches). Whether immutable releases cover a private repository is unverified (E48) | the owner |
| Q2 | Which `UI Theme` value does Office write for "use system setting"? | Microsoft's sources give only 0, 3, 4 and 5 (facts-runtime §1.4) | read `HKCU\Software\Microsoft\Office\16.0\Common\UI Theme` with each Office theme selected, from the real Terminal (facts-runtime §7 q5) |
| Q3 | Windows' app mode on .NET Framework 4.8: the documented `UISettings` route needs the `Microsoft.Windows.SDK.Contracts` package; the registry read is undocumented | it runs only when Office says "use system setting" (facts-runtime §1.4a) | the owner, in Xadd-in's adoption |
| Q4 | If Decision 7 B: where does Xadd-in keep the override? | a JSON file under the roaming root survives ClickOnce version isolation; `user.config` migration for a VSTO add-in is unverified (facts-runtime §1.5) | Xadd-in's session; recommended: the roaming root |
| Q5 | How do the `FlatStyle.System` DropDownList ComboBoxes (DataExplorerPanel.cs:90, LogViewerPanel.cs:641 and :853, UserGuideView.cs:56: five at run time, R3) and TabControl render under a dark `BackColor`? | part of the partly dark add-in (R3); Microsoft's "BackColor will be ignored" sentence is about buttons only | a screenshot check in Xadd-in's adoption that names each of them |
| Q6 | Translucent roles in C#: ARGB only, or should Oxygen also emit the opaque composites over each backdrop the contract declares? | TextRenderer (D9's one text path) draws opaque text, and a native `BackColor` takes no transparency (facts-runtime §1.3); emitting composites keeps one implementation of compositing, Oxygen's | recommended: composites for the declared pairs, decided in Xadd-in's adoption with the owner (proposal-lean §14 q6) |
| Q7 | Is D8, one `SystemColors` palette under a Windows contrast theme, decided before v0.1? | it decides whether `platforms/winforms/contrast-map.json` is in v0.1 and whether Xadd-in's declaration opts into the contrast rule of 3.5 (XADDIN-DESIGN-REFERENCE.md:2162-2174). Until he rules, the declaration leaves `contrast` out, rule 1 is skipped for Xadd-in, and its test asserts that the packs keep painting (5.1), so D8 B or C breaks no Oxygen contract | the owner |
| Q8 | Which reverse-domain key goes into `$extensions`? | it is in every pack, so changing it later is a MAJOR | Decision 6 |
| Q9 | Does `tz check` accept a resolver document? | only relevant at T6 | a test when T6 arrives (unverified today) |
| Q10 | Which system is second, and under which licence? | read from its own repository at a pinned commit, never guessed (facts-precedents §7 q5) | the owner, at T4 |
| Q11 | Is the user's choice per product, or one preference across all his products? | one preference needs a store no product has (facts-precedents §7 q3) | out of scope until he asks |
| Q12 | Must a MAJOR Oxygen update pass a self-hosted or local build of the add-in before it merges? | R13 | the owner, at the first MAJOR |
| Q13 | Does Xadd-in ship the Supabase NOTICE inside the add-in? | a legal reading; ScrapeX takes the cautious one (XADDIN-DESIGN-REFERENCE.md:2078) | the owner, with D2 |
| Q14 | What does a project call "follow" on the web: "System", as Supabase's picker says, or "Device", as ScrapeX says? | one word for all products (facts-precedents V11; #1571 is open) | ScrapeX's session, at T5 |

## Sources

**Inputs, read whole (2026-11-30), in this folder:** `judge.md` (290 lines), `proposal-automated.md`
(1,162), `proposal-lean.md` (1,115), `proposal-flexible.md` (1,198), `facts-precedents.md` (584),
`facts-standards.md` (351), `facts-runtime.md` (408), `facts-distribution.md` (762). Claims taken from them
keep their citations and are marked with the file and section or finding id.

**Repository lines re-checked by this blueprint (read-only):** Xadd-in/.gitattributes:4;
ScrapeX/.gitattributes:3; ScrapeX/CLAUDE.md:26-28, :72, :104, :136-139, :159-163, :165-166;
Xadd-in/mbiXaddin/mbiXaddin.csproj:29, :476-484 (three `EmbeddedResource` items), 166 `<Compile Include>`
items; Xadd-in/tests/UI.Tests/UI.Tests.csproj:4, :8; Xadd-in/.github/workflows/ci.yml:11-14, :35;
Xadd-in/tests/Core.Tests/VersionConsistencyTests.cs:20-23; Xadd-in/.gitignore:367-368; no `CLAUDE.md` or
`LICENSE` at Xadd-in's root; ScrapeX/LICENSE:1; ScrapeX/docs/DESIGN-SYSTEM.md:10-18, :35-43;
ScrapeX/docs/DESIGN-SYSTEM-SOURCES.md:20, :260; ScrapeX/docs/archive/RULINGS.md:1-10, :2438-2439,
:2939-2972, :3766-3770, :3802-3810, :3868; ScrapeX/.github/workflows/ci.yml:92, :107-109, :123;
ScrapeX/.python-version; ScrapeX/.github/workflows/tag-the-release.yml:8-25, :130-133;
mbi-skills `git log` (head 66ea77c; #2, #8, #10, #12, #14 merged); mbi-skills/README.md:30-33, :84-97;
mbi-skills/tests/test_skills.py:25-27, :35-180 (test names); mbi-skills/tools/break_guards.py:82;
mbi-skills/skills/design-the-experience/profile-template.md:6-8, :28-41, :80;
mbi-skills/skills/design-the-experience/SKILL.md:61-62; mbi-skills/skills/skill-feedback/SKILL.md:62-72;
mbi-skills/.claude/skills/skill-steward/SKILL.md:104-105; no `skills` entry under `~/.claude`;
XADDIN-DESIGN-REFERENCE.md:1581-1667, :1786-1790, :2056-2190; the owner's memory files named above.

**Outside sources opened by this blueprint (2026-11-30):**
- https://learn.microsoft.com/en-us/dotnet/framework/migration-guide/reference-assemblies : "In scenarios
  where the matching developer pack can't be installed on the computer, you can build against reference
  assemblies distributed via a NuGet package instead"; "SDK-style projects include this reference by default".
- https://www.nuget.org/packages/Microsoft.NETFramework.ReferenceAssemblies : latest 1.0.3; the net48
  package's licence page https://www.nuget.org/packages/Microsoft.NETFramework.ReferenceAssemblies.net48/1.0.3/License
  links https://github.com/Microsoft/dotnet/blob/master/LICENSE, whose raw text begins "The MIT License (MIT)",
  "Copyright (c) 2019 Microsoft".

Every other outside source is cited through the fact file or proposal that opened it in this run, where its
URL and the quoted snippet are recorded.

**Opened by the revision of 2026-12-01, against the review findings:**
- https://doc.rust-lang.org/cargo/reference/semver.html : "Initial development releases starting with
  "0.y.z" can treat changes in "y" as a major release, and "z" as a minor release. "0.0.z" releases are
  always major changes." (7.4, Decision 9).
- https://docs.github.com/en/repositories/managing-your-repositorys-settings-and-features/customizing-your-repository/licensing-a-repository :
  "You're under no obligation to choose a license"; "without a license, the default copyright laws apply,
  meaning that you retain all rights to your source code" (7.7, Decision 10).
- https://docs.github.com/en/repositories/configuring-branches-and-merges-in-your-repository/managing-protected-branches/about-protected-branches :
  "all required status checks must pass before collaborators can merge changes into the protected branch";
  "By default, the restrictions of a branch protection rule don't apply to people with admin permissions to
  the repository". The page as fetched did not state which plans include protected branches; that rests on
  facts-distribution E46 (6.1 step 6, R5, Q1).
- ScrapeX issue comments, read from this run's saved copies (`work/issue-1040.json`, `work/issue-1055.json`):
  https://github.com/muhammadbayoumi/ScrapeX/issues/1040#issuecomment-5810579879 (the mbiXsite question and
  its answer, Decision 1) and https://github.com/muhammadbayoumi/ScrapeX/issues/1055#issuecomment-6540973897
  (the Classic dark placeholder mandate, Decision 3).

**Re-read by the revision (read-only, at the same pins):** ScrapeX/LICENSE:1-13;
ScrapeX/tests/test_panel_dom.py:1464-1598; ScrapeX/docs/DESIGN-SYSTEM-SOURCES.md:200-262;
ScrapeX/docs/archive/RULINGS.md:2935-2985; ScrapeX/tools/checkout_supabase_pin.py (whole);
ScrapeX/tools/read_supabase_tokens.py:125-136; ScrapeX/design/supabase.NOTICE.txt:20;
ScrapeX/design/tokens.css:113-126, :556-590, :644-663; every `FlatStyle.System` assignment in Xadd-in
(`git grep` at b3a4b11) and the factory call sites; Xadd-in/docs/design-system/ (listing);
mbi-skills/skills/design-the-experience/SKILL.md:52-70, :114-128 and profile-template.md:1-45;
XADDIN-DESIGN-REFERENCE.md:3-14, :99-110, :425-434, :1821-1847 and the failing rows of its §8.2-8.3,
:1916-1925, :2142-2182 and its headings; MBI-SKILLS-LINKAGE.md:418-440; the facts' `scope` field (all 26
fact files); the Supabase checkout at 86c813ec for every `supabase/...@86c813ec` line cited here. Then every
repository citation in this file, every citation of the reference, the linkage plan and the memory files,
and every Supabase citation was re-read mechanically, and each quotation followed by a repository citation
was compared with the cited lines. Corrected: ScrapeX/design/tokens.css:558, :580 to :566, :588 (8.4); the stepped-scale ranges
of light.css and dark.css (3.3); the "Colour style" label's line (Decision 1); two quotations that were not
verbatim (2.3; P4 and Decision 1, "400/700 weights").
