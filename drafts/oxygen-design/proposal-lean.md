# Oxygen, the lean proposal

Status: complete (2026-11-30)

Author role: the 'lean' architect, one agent of a workflow run. Every repository was read, never
changed. Inputs: the four fact files beside this one (`facts-precedents.md`, `facts-standards.md`,
`facts-runtime.md`, `facts-distribution.md`), the repository lines they cite (several re-checked
in this run, listed in Sources), and a few outside sources looked up in this run (Sources, W1-W5).

Citation form: repository files as `Repo/path:line`; a fact taken from a fact file is cited to
the repository line that file cites, or to its row id (for example "facts-distribution E19").
Outside the repositories: official URL with a short quote. A claim without a source is marked
"unverified (general knowledge)". Effort figures are estimates unless a measured precedent is
named.

## 0. Answer first

1. **Oxygen v0.1.0 is one repository with six root files, one pack folder, one tool and its
   tests.** `roles.json` is the closed vocabulary products consume; `packs/supabase/` holds
   Supabase's values at the pin, derived by the tool and never typed; `tools/oxygen.py` derives,
   checks, generates and updates; `GAPS.md`, `DECISIONS.md`, `CHANGELOG.md`, `README.md` and
   `CONTRIBUTING.md` carry the sources, the rulings, the history and the method (section 3).
2. **One idea carries the owner's "dynamic" requirement: the pack.** A pack is a complete set of
   role values, generated whole, in each mode it offers (light, dark). A product switches pack and
   mode at run time and never touches a component. A colour variant (what R-74 called a colour
   theme), a whole design system and a hybrid are three kinds of pack, declared in data and
   proven by tests (section 4).
3. **v1 builds only what Xadd-in needs first:** Supabase's colour roles in light and dark, one C#
   writer, one guard in the product. That is the smallest step that lets Xadd-in's own surfaces
   follow a dark Office (its decision D7). The pack axis exists as data (a registry of one), and
   no product shows a style picker until it offers two complete packs (section 10).
4. **Updates are manual but guarded.** A product pins an Oxygen tag and full SHA in
   `oxygen.json`, commits the generated files with a stamp, and a test in the product refuses a
   hand edit and an unreleased pin. v1 needs no credential, bot or package; each arrives at a
   named trigger (section 6).
5. **R-74 and R-85:** v1 contradicts neither. The design re-opens what they closed (more than one
   choice, and a choice beyond colour), so three rulings go to the owner before the first second
   pack merges, not before v1. If he refuses them, nothing in v1 has to be removed (section 2).

## 1. Goals this proposal must meet

| # | Goal | Where it comes from | Met by | In v1? |
|---|---|---|---|---|
| G1 | A reference hub: design systems, hybrids, tokens, patterns, the source behind every decision | owner, 2026-11-30 (memory `oxygen-design-hub.md:11`) | packs with a NOTICE each, `GAPS.md`, `DECISIONS.md`, per-value provenance; `patterns/` and hybrid packs when first needed | tokens and sources: yes. Hybrids, patterns: at first need |
| G2 | Every project reads it; improving it reaches every project | same, `:11` | a pin per product, committed generated files, a stamp guard, an update run by a session; a staleness issue from the second product on | yes, for the one product that exists |
| G3 | Not developed on its own: a project's need is met and recorded in Oxygen from inside that project | same, `:13` | the contribution loop (section 7); no roadmap in Oxygen | yes |
| G4 | Colours may change; a user may switch to a different system; adding, changing, removing is easy | owner's request in this run; memory `oxygen-design-hub.md:15` | the pack model, the completeness rule, aliases, deprecation (sections 4, 8) | the model: yes. A second pack: when a product asks |
| G5 | Native first: customise native controls to look like the system, never rebuild its components | memory `design-system-native-first.md:11-15` | roles feed native colour properties and owner-drawn painters; a per-platform table of what a pack may change (section 4.7) | yes |
| G6 | Gap rule: every piece of code has a reference | memory `xaddin-design-system-supabase.md:13` | `GAPS.md`; provenance on every value; every tool function cites its source | yes |
| G7 | DRY: one source of truth per piece of knowledge, merging only what changes for the same reason | `Xadd-in/mbiXaddin/GUIDE/DRY.md:18` ("Every important piece of knowledge should have a clear single source of truth.") | one governing source per part (section 8.1) | yes |
| G8 | Tests are non-negotiable | owner's rules (this run's context) | section 9 | yes |
| G9 | Options with effort, risk, impact, maintenance, a recommendation and a before/after | owner's rules | sections 11 and 13 | n/a |

## 2. The owner's prior rulings R-74 and R-85, honestly

### 2.1 What they decided

Both live in ScrapeX's frozen register. The live rule is #1040, which restates the parts that
still stand.

- **R-74 (2026-08-28)**, declared general («واى تعارض معاها يلغى»), in four parts
  (`ScrapeX/docs/archive/RULINGS.md:2952-2963`):
  1. "The Supabase design system is THE design system", «كاملة بكل جوانبه وفروعه»;
  2. "The only thing a user chooses is COLOUR": `supabase` (default), `whatsapp`, `github`,
     `device`;
  3. those colour themes «لا تعبر عن brand» and "must not change the design system";
  4. `device` is on the same footing.

  Its reason was measured: R-73's per-palette design axis gave the system to one choice of
  four, and the other three "fell back to `design/tokens.css` — which still held the pre-Supabase
  shape and type" (`ScrapeX/docs/archive/RULINGS.md:2965-2970`). Its guard still runs: "A palette
  entry may contain nothing but colour" (`ScrapeX/docs/DESIGN-SYSTEM.md:39-40`).
- **R-85 (2026-08-31)**, declared general («عدل اى قرار يتعارض مع هذا النظام»):
  «احذف الثلاثة وابق supabase وحده» (`ScrapeX/docs/archive/RULINGS.md:3766-3770`); scope
  «القيم فقط، والعربية استثناء» (`:3868`). Its cost was measured before it was built: 134
  palette cells and 120 registry lines removed, "stored-preference migration needed: none", and a
  contrast matrix of "168 executions over 8 states → 21 over 2" (`:3802-3810`). It still stands
  as "There is one colour choice" (`ScrapeX/docs/DESIGN-SYSTEM.md:35-38`).

### 2.2 Whom they bind today

ScrapeX only. R-59 decision 5 says that what is shared inside ScrapeX "is not a global mbiX
contract" (`ScrapeX/docs/archive/RULINGS.md:2438-2439`, facts-precedents V6). Xadd-in never
adopted R-74 or R-85: its audit still describes the earlier registry, with "New palettes can be
added without changing component contracts" and "Applying any alternative palette to the Add-in
requires a future explicit decision" (`Xadd-in/docs/design-system/MBIXADDIN_GLOBAL_MAPPING.md:42-49`).
But Oxygen exists to be the cross-product layer, so it can neither inherit these rulings silently
nor drop them silently. The memory of this direction says the same: "Put that history to the
owner as a decision; don't overturn or keep it silently" (memory `oxygen-design-hub.md:15`).

### 2.3 Where the new requirement collides with them

- «اعمل حساب انى ممكن اغير الالوان» ("plan for my possibly changing the colours") re-opens more
  than one colour choice. R-85 deleted exactly that.
- «ان المستخدم يقدر يغير طريقة العرض ل نظام مختلف» ("the user can switch the display to a
  different system") goes past R-74 part 2. A choice that moves shape, type, spacing or motion is
  the axis R-73 built and R-74 removed the same day.
- #1040's bar, "Carbon, Material 3, Polaris, Atlassian, GOV.UK and Office cannot govern anything
  Supabase covers" (`ScrapeX/docs/DESIGN-SYSTEM-SOURCES.md:260`), forbids any second system a user
  could select, unless it is re-scoped.
- The wording matters, and lean builds on it: «اعمل حساب ... ممكن» asks to plan for a
  possibility. The door must be open and cheap. No product has yet asked for a second pack.

### 2.4 What the lean design does about it

| Ruling, part | v1 (what ships) | The design (what the slots allow later) |
|---|---|---|
| R-74 part 1: Supabase is the system | holds: Supabase is the only pack | holds as "Supabase is the default and the reference" |
| R-74 parts 2-3: only colour is chosen; a colour theme never moves the system | holds: Xadd-in offers no choice in v1, it follows Office's light or dark (D7), and a scheme is not a palette | a colour pack keeps R-74's guard exactly (colour only, tested, section 9.3). A system pack moves more than colour, which contradicts part 2 and needs ruling O-1 |
| R-74's reason: a partial option falls back to stale values | n/a | answered by construction: packs are generated complete, a product only ever receives complete packs, and a pack missing one role fails the build (section 9.3) |
| R-85: one choice | holds in fact: one pack | a product may list more packs. That contradicts R-85's letter and needs O-1 |
| R-85's reason: every choice multiplies the test matrix (168 against 21) | n/a | answered by policy: a pack enters only when a product asks for it, a picker appears only at two complete packs (facts-precedents X4), and every pack's matrix runs in CI |
| #1040's bar on other sources | untouched: Xadd-in uses Office only to choose light or dark, never a value (facts-precedents V8) | needs O-2 before a second system pack merges |
| R-85's deletion of the device (OS accent) colours | untouched | not supported by the pack model, because packs are generated before run time. If it is ever asked for, R-79's two measured facts bind it: sit below both dark blocks, and derive the ink rather than trust the system's (`ScrapeX/design/tokens.css:698-712`) |

### 2.5 What the owner decides, and when

Not before v1: v1 needs no ruling. The rulings are needed **before the first second pack merges
into Oxygen, or before ScrapeX becomes a consumer, whichever comes first.** Three proposed
rulings, for him to accept, change or refuse:

- **O-1.** "A product may let its user choose among the packs that product offers. Every pack is
  complete and tested; the default is Supabase. A colour pack changes colour only (R-74's guard,
  kept). A system pack replaces values in every family the product lets a pack change." This
  supersedes R-85's "one colour choice" and R-74 part 2 for products that offer more than one
  pack. R-74 part 1 becomes "Supabase is the default and the reference".
- **O-2.** #1040's bar re-scoped: "No other source governs what Supabase covers while Supabase is
  the active pack. Each pack is governed by its own source table" (facts-precedents V4).
- **O-3.** R-59 decision 5 superseded for the design layer: Oxygen is the cross-product contract
  (facts-precedents V6). He already pointed this way on #1040: «حاليا لا تتبع النظام ولكن
  سنعممه» (https://github.com/muhammadbayoumi/ScrapeX/issues/1040#issuecomment-5810579879, cited
  in facts-precedents V6).

**If he refuses O-1, nothing in lean has to be removed.** The pack axis stays at one entry, no
picker is ever drawn, and R-74 and R-85 become Oxygen's rules through one entry in
`DECISIONS.md`. Lean is neutral to the ruling. That is the reason to build the slot now and not
the second entry.

**Precisely what v1 contains of what R-74 removed: nothing.** R-74 removed a per-palette design
axis (`DESIGN_PROPERTIES` and `designFor()`, facts-precedents 1.7). v0.1.0 holds colour roles
only. v0.2.0 adds sizes, type and motion, but with one pack they are the baseline, not a choice.
The axis that moves non-colour values exists the day a second system pack exists, and not
before; that day is gated by O-1.

**Recorded where.** In Oxygen's `DECISIONS.md`, which points at the original ruling and records
its status in Oxygen without restating it. A superseded ruling stays there, marked, as ScrapeX's
register does under its rule C4 (`ScrapeX/docs/archive/RULINGS.md:16-21`).

## 3. Repository structure

### 3.1 The tree at v0.1.0

```
Oxygen/
├── README.md               the map: what each file governs, the four rules, how to read Oxygen at a pin
├── CONTRIBUTING.md         the version-bound mechanics: tool commands, pull-request fields, cutting a release
├── DECISIONS.md            the owner's cross-product rulings: each points at where he said it, and its status here
├── GAPS.md                 the gap register: one table, one row per part the pack's own system does not cover
├── CHANGELOG.md            Keep a Changelog: "Unreleased" on top, one section per tag
├── roles.json              the role contract: names, types, meaning, contrast pairs
├── packs/
│   └── supabase/
│       ├── pack.json           id, neutral label, kind, modes and their OS appearance, status, aliases
│       ├── NOTICE.txt          pin, files read, every licence that may govern, statement of changes, brand boundary
│       ├── light.tokens.json   colour roles, light   (written by `oxygen.py derive`, committed)
│       ├── dark.tokens.json    colour roles, dark    (written by `oxygen.py derive`, committed)
│       └── departures.json     pairs below their floor that the owner accepted, per mode
├── tools/
│   ├── oxygen.py           the one entry point: derive, check, generate, update, status
│   ├── supabase.py         reads Supabase at the pin; one function per formula, each citing its line
│   ├── colour.py           colour conversion and WCAG contrast, each citing its source
│   └── write_csharp.py     the one writer v1 needs
├── tests/                  pytest (section 9)
└── .github/
    ├── workflows/ci.yml        the tests, on every push and pull request
    ├── workflows/release.yml   a button the owner presses to cut a tag (manual, guarded: section 6.4)
    └── pull_request_template.md
```

Three folders hold content (`packs/`, `tools/`, `tests/`). There is one token source per pack
(its token files, derived from its upstream), one generator (`tools/oxygen.py`), and one place
for each kind of knowledge (section 8.1).

### 3.2 What each file governs

| File | Governs | Authored or generated | Changed by |
|---|---|---|---|
| `roles.json` | which roles exist, their type and meaning, which pairs must contrast | authored | a project pull request that consumes the role |
| `packs/<id>/pack.json` | the pack's identity in every product: id, default label, kind, modes, status, retired ids | authored | the pull request that adds, deprecates or renames the pack |
| `packs/<id>/NOTICE.txt` | the pin (one `Commit <sha>` line), files read, licences, statement of changes, brand boundary | authored | a re-pin pull request |
| `packs/<id>/*.tokens.json` | the pack's values | **generated** from the upstream at the pin by `oxygen.py derive`; authored only for a pack whose upstream has no machine-readable source | a re-pin, or the pull request that adds the pack |
| `packs/<id>/departures.json` | pairs below their floor that the owner accepted, with the measured ratio and his ruling | authored, from his words | the owner's ruling |
| `GAPS.md` | every part a pack's own system does not cover: source, licence as read, reason | authored | the project pull request that meets the gap |
| `DECISIONS.md` | the owner's rulings that bind Oxygen, each pointing at its origin | authored | the owner only, quoted |
| `CHANGELOG.md` | what changed in each version, for people | authored in each pull request | every pull request that changes a public name or value |
| `CONTRIBUTING.md` | how to run the tool, open a pull request, cut a release | authored | the pull request that changes the tool |
| `tools/` | how values are derived, checked and written | authored | an Oxygen pull request |

The generated token files are committed, for three reasons: a re-pin shows the owner every role
value that moved, in one diff; products and other tools read them without a network; and a
hand-made pack has the same shape as a derived one, so the writers never care how a pack was made.

### 3.3 What arrives only on a trigger

| Arrives | Trigger | Why not in v0.1.0 |
|---|---|---|
| `packs/supabase/base.tokens.json`: radius, spacing, type sizes, control heights, dialog widths, motion | Xadd-in migrates its first sizes. The reference's literal scan counts 134 `Scale(<number>)` and 38 font sizes (`XADDIN-DESIGN-REFERENCE.md`, §7.11) | the first user-visible goal, Xadd-in's own surfaces following a dark Office (D7), needs colour only |
| a third mode file, such as Supabase's classic-dark | a product offers it (ScrapeX decided Studio's four cards on #1055, facts-precedents 1.6b) | Xadd-in's D7 says "Supabase's classic-dark is not used" (`XADDIN-DESIGN-REFERENCE.md:2154`) |
| `packs/<second>/` | a product asks for a second pack, and O-1 and O-2 are ruled | never draw a control that can do nothing (facts-precedents X4) |
| `packs/supabase/mandates.json` | the owner's first mandate on a Supabase value inside Oxygen | none exists yet |
| `patterns/`, one Markdown file per pattern | the first pattern a project designs that would read the same in another project | no pattern is verified yet; the reference's parts are verified "when a screen first uses it" (memory `xaddin-design-system-supabase.md:17`) |
| `vectors/stored-choice.json` | the first product that stores a user's choice | Xadd-in v1 follows Office and stores nothing (D7 option A) |
| `tools/write_css.py` | ScrapeX becomes a consumer, in its own session | no web consumer in v1 |
| `oxygen.resolver.json`, generated from the folders, never authored | the first tool that reads DTCG resolvers is adopted (Terrazzo, a Penpot import) | no such tool in v1 |
| `consumers.json` and an update workflow | the third consumer, or the first update that was missed | one or two products are re-pinned by the session that changes Oxygen |
| a NuGet or npm package | two products need the same compiled code (facts-distribution 5.1, phase 2) | tokens need no package |

### 3.4 What never goes in Oxygen

- A product's runtime code (Xadd-in's theme holder and Office-theme resolver) and a product's own
  decisions (Xadd-in's D6, D7, D9 stay in Xadd-in's record).
- A project's paths, a project's `file:line`, a path from one machine, a secret (mbi-skills'
  sharing rules, `mbi-skills/README.md:36-44`; facts-precedents X7).
- Anything that would not read the same for another product. This is mbi-skills' own test, "A
  skill belongs here when it would read the same in any repository" (`mbi-skills/README.md:48`),
  applied to references.

## 4. Token model

### 4.1 Three layers, and products see only the middle one

| Layer | What it is | Where it lives | Who reads it |
|---|---|---|---|
| Source values | what an upstream defines: Supabase's dozen inputs per theme, its stepped HSL scales, its sizes (facts-standards 3.1-3.2) | upstream, at the pin; copied as raw text into each token's provenance | only Oxygen's derive step and its tests |
| Roles | Oxygen's closed vocabulary: `background`, `muted-foreground`, `ring`, `brand-200` | names in `roles.json`, values per pack in `packs/<id>/*.tokens.json` | every product, through generated files |
| Components | the product's native controls and owner-drawn painters | the product | the product |

A component reads a role, never a raw value and never a pack id. This is R-59 decision 4, still
binding in ScrapeX (`ScrapeX/docs/DESIGN-SYSTEM.md:41-43`), and implication 4 of Xadd-in's audit
(`Xadd-in/docs/design-system/MBIXADDIN_GLOBAL_MAPPING.md:45`). Material Web states the same
three tiers: "Each component token maps to a system token, which has a concrete reference value"
(facts-runtime 4.1). Oxygen has no component-token layer until two products need the same
component-level value. Until then a component's own metrics stay in the product, which Xadd-in's
audit already classifies as "product-specific" (`MBIXADDIN_GLOBAL_MAPPING.md:11-25`).

### 4.2 The role contract, `roles.json`

- **Names are Supabase's own semantic names**, kebab-case, without `--`: `background`,
  `muted-foreground`, `border-control-hover`, `brand-200`. Three reasons. The first pack then
  needs no mapping at all. Xadd-in's planned C# names are already these names in PascalCase
  (`ThemeColors.MutedForeground`: `XADDIN-DESIGN-REFERENCE.md:1594-1622`). And a documented
  upstream vocabulary is a reference, where an invented one is not (gap rule). The cost: a second
  system maps onto Supabase's words (4.5). The names are frozen at the pin they were taken from: a
  later upstream rename changes only the reader's mapping, and renaming a role is a deliberate
  MAJOR (8.3).
- **Each role records** its DTCG type (`color`, `dimension`, `duration`, `cubicBezier`, `number`,
  `typography`), its family (colour, radius, spacing, type, size, motion), its meaning in one
  sentence with the upstream line, and the version it arrived in.
- **Pairs** are the contrast contract between roles: the foreground role, the backdrops it is
  drawn on, text or non-text, and the floor. ScrapeX keeps the same contract as 19 text pairs and
  13 non-text pairs (`ScrapeX/tests/test_panel_dom.py:1464-1550`); the reference keeps Xadd-in's
  as §8.2 and §8.3. Pairs live beside the roles because they change when the roles change.
- **Closed.** A pack defines every role and no other (section 9.3).
- **A role enters only when a product consumes it.** The pull request names the product change
  that reads it. skill-steward already refuses "A rule added because it sounds right"
  (facts-precedents 3.4); a role added because it sounds right is the same defect.
- **A role leaves** by deprecation in a MINOR and removal in the next MAJOR (8.4).
- **v0.1.0 holds 47 colour roles**, counted from the rows of the reference's §7.10 table that
  replace something in Xadd-in today (`XADDIN-DESIGN-REFERENCE.md:1598-1622`):
  - 29 derived roles: `background`, `foreground`, `foreground-contrast`, `card`, `popover`,
    `secondary`, `muted`, `accent`, `tertiary`, `muted-foreground`, `tertiary-foreground`,
    `field`, `control-raised`, `primary`, `primary-foreground`, `ring`, `warning`,
    `warning-foreground`, `destructive`, `destructive-foreground`, `info`, `info-foreground`,
    `border`, `input`, `border-control-hover`, `border-warning`, `border-destructive`,
    `border-info`, `border-brand`;
  - 18 stepped roles: `brand-default`, `brand-link`, `brand-200` to `brand-600`, `warning-200` to
    `warning-600`, `destructive-default`, `destructive-200` to `destructive-600` (the reader
    confirms the exact steps at the pin).
  - Left out: the two compat-only roles (`border-overlay`, `border-stronger`), whose row replaces
    nothing today, and the five derived roles the table does not map (`card-foreground`,
    `popover-foreground`, `secondary-foreground`, `accent-foreground`, `control`;
    facts-standards 3.3 lists all 34).

### 4.3 Packs, modes and files

- **A pack** is a folder `packs/<id>/`: `pack.json`, `NOTICE.txt`, one `<mode>.tokens.json` per
  mode for the colour family, and from v0.2.0 one `base.tokens.json` for the families that do not
  change with the mode. Every token file is DTCG Format 2025.10 holding plain values only (5.2).
- **A mode** is light, dark, or a named extra mode (Supabase's classic-dark). Each mode declares
  its OS appearance, light or dark, as Supabase's theme files do with `--helpers-os-appearance`
  (`supabase/packages/ui/build/css/themes/light.css:3`, `dark.css:3` at the pin; facts-standards
  3.2). "Follow" uses that appearance to pick the mode.
- **Resolution of pack × mode** is `base` plus `<mode>`. A role may sit in only one of the two,
  so nothing wins on order in silence (facts-precedents X6). A colour or hybrid pack starts from
  its base pack's resolution and lays its own files over it.
- **The generator materialises every resolution to literals.** No product merges, inherits or
  falls back at run time. This is the property that makes R-73's measured failure, three choices
  of four painting stale values, impossible by construction.
- This folder rule is the resolver. It has the shape of the DTCG Resolver Module (a set per pack,
  a modifier per mode, "the last occurrence of a token in the array produces the final value":
  facts-standards 1.6) without an authored resolver file. The module's open 2-D question, "How
  to model a true 2-dimensional modifier (brand × theme)" because "modifiers are not allowed to
  reference other modifiers" (issue #381, facts-standards 1.6), does not arise: Oxygen
  materialises each pack × mode pair itself.

### 4.4 Three kinds of pack, one mechanism

| Kind | What `pack.json` says | May change | Proven by |
|---|---|---|---|
| system | `kind: system`; no base; its upstream and pin are in its NOTICE | every family | complete on its own; every value re-derived from the pin |
| colour | `kind: colour`; `base: <system id>` | colour roles only | its files hold colour roles only: R-74's guard, moved from one ScrapeX test (`ScrapeX/tests/test_a_palette_may_change_nothing_but_colour.py:48-63`) into a check on every pack's declaration |
| hybrid | `kind: hybrid`; `base`; `changes: [families]`, with the source each family takes | the listed families | its files hold only the listed families; every borrowed value cites its source or a gap row |

All three kinds are complete after resolution, contrast-checked in every mode, carry a NOTICE for
every upstream they draw on, and show a neutral label. That last rule is #740 applied to every
pack: the Supabase tile is named after the product, the id stays, and the credit stays in the
NOTICE (https://github.com/muhammadbayoumi/ScrapeX/issues/740#issuecomment-5798380742, cited in
facts-precedents 1.7).

The words map onto the owner's: a colour pack is R-74's "colour theme"; a system pack is his "a
different system" (2026-11-30); a hybrid is "hybrids across them" (memory
`oxygen-design-hub.md:11`).

### 4.5 How a design system maps onto the roles

- **Supabase, pack 1: identity.** `tools/supabase.py` reads the theme inputs and the stepped
  scales at the pin and evaluates the formulas of
  `supabase/packages/ui/build/css/source/semantic.css:144-266` to literals, one function per
  role, each citing its line (facts-standards 3.3). Supabase's irregularities are carried, not
  hidden: in light, `--card`, `--popover` and `--secondary` compute above L 1 and clamp to white
  (B-012 to B-014); `--warning-default` is commented out in light (B-039); `:root` does not match
  dark (B-006) (facts-standards 3.5).
- **A second system** gets its own reader, or an authored file when it has no machine-readable
  source, producing values for Oxygen's role names. Every role it lacks is filled under the gap
  rule and cites a `GAPS.md` row. Material Web, for example, lists 23 colour roles and "no
  warning, success or info role" (facts-runtime 4.1). **Nothing is filled from Supabase in
  silence:** a fill that borrows Supabase's value is a gap row naming Supabase, and the review
  sees it.
- **A concept the second system has and Supabase lacks** enters `roles.json` only when a product
  consumes it. Every pack then fills it.

### 4.6 Provenance on every value

Each token carries, under one reverse-domain key in `$extensions`:

- `provenance`: `published` (the upstream's literal), `derived` (its formula evaluated), `gap` (a
  `GAPS.md` row id) or `mandate` (a `DECISIONS.md` id);
- `source`: `path@<pin>:line` in the upstream;
- `raw`: the upstream's own text (the declaration, or the formula's inputs), so CI re-derives
  every value offline.

DTCG allows this exactly: "each tool MUST use a vendor-specific key ... The reverse domain name
notation is recommended for this purpose", and tools "MUST preserve any extension data they do
not themselves understand" (Format 2025.10, 5.2.3; W2). It is ScrapeX's per-value provenance
(`PUBLISHED` or `derived` beside every colour, `ScrapeX/design/tokens.css:102-109`) and its
offline re-derivation (`ScrapeX/tools/read_supabase_tokens.py:26-31`, `:340-349`), moved into
data.

### 4.7 The switch a user sees, per product

**Two axes in every product.** Every platform studied separates them: the scheme (follow or force
light or dark) and the theme data (facts-runtime section 3).

| Axis | Values | Shown when | Default |
|---|---|---|---|
| Scheme | follow, light, dark, and any named mode the active pack offers | the product's `oxygen.json` says it offers a scheme choice | follow the host: Office for Xadd-in, the OS or browser on the web |
| Style (the pack) | the packs listed in the product's `oxygen.json` | the product lists two or more complete packs (facts-precedents X4) | the product's default pack |

**What a pack may change, by platform** (facts-runtime 4.2). A product narrows it with
`follow_pack` in its `oxygen.json`: a family not listed keeps the default pack's values, pinned
outside the switch, the way ScrapeX pins Google's sign-in colours outside every appearance
(`ScrapeX/design/tokens.css:524-536`).

| Family | Web | Xadd-in, native controls | Xadd-in, owner-drawn surfaces | Note |
|---|---|---|---|---|
| Colour | live | live through `BackColor` and `ForeColor`, which are ambient (facts-runtime 1.3) | live, when painters read the current instance at paint time | the 8 `FlatStyle.System` buttons and the scroll bars stay Windows' (facts-runtime 1.3) |
| Radius | live | none: Windows draws native corners | live | |
| Motion | live | Windows' own | live | reduced motion always wins |
| Spacing, sizes | live | at the next open | at the next open | a live re-layout is not worth its cost |
| Type sizes | live | at the next open | at the next open | fixed-width buttons clip (the reference's §4 Button row) |
| Type family | live if the font is loaded | out of scope: static Segoe UI (D9) | out of scope | a loaded font is loaded into EXCEL.EXE (facts-runtime 4.2) |
| Anatomy, behaviour, words | never a token | never | never | a pack is a system's look, not the system (facts-runtime 4.3) |

**Above every pack:** the operating system's contrast theme and reduced motion. No pack overrides
them. For Windows High Contrast the reference recommends one `SystemColors` palette (its D8, not
yet decided); on the web, `forced-colors`.

**The stored choice**, one shape on every platform (facts-runtime 1.5):
`{"version": 1, "pack": "<id>", "scheme": "follow|light|dark|<mode>", "updatedAt": <ms>}`.
A normaliser reads it: an unknown or retired pack resolves through the pack's aliases, then to
the product's default; an unknown scheme becomes follow; a newer version is read for the fields
it knows. **A stored id is a hint, never a contract.** That is ScrapeX's rule
(`ScrapeX/design/appearance.js:56-61`, `:143-146`), and it is why deleting three palettes needed
"stored-preference migration needed: none" (`ScrapeX/docs/archive/RULINGS.md:3809`). Where the
record is kept is the product's choice; for Xadd-in, a JSON file under its roaming root survives
ClickOnce version isolation (facts-runtime 1.5).

**One set of test cases for every normaliser.** The cases (stored input → expected choice) live in
Oxygen and are generated into each product, so every platform's normaliser passes the same ones.
This is the lesson of ScrapeX's `deviceColors` defect, where a schema copied by hand let the
server refuse every real save while the tests, which add the key by hand, stayed green
(facts-precedents 1.6 and X2). Built with the first product that stores a choice.

**Removing a pack.** It is deprecated in a MINOR (hidden from new choices, still loaded for users
who chose it) and removed in the next MAJOR. A user still on it falls back to the default with a
message that carries the one control that switches (memory `automate-the-obvious.md`;
facts-distribution 3.4).

### 4.8 What never switches

- **Component anatomy and behaviour**: button order, dismissal, focus order. Under native first,
  "switch to system X" means X's look on the product's own surfaces (facts-runtime 4.3).
- **Words.**
- **Third-party brand values and platform-owned surfaces**: Google's sign-in colours, the Ribbon,
  `SystemColors` panes, Excel's own grid. They sit outside every pack (facts-precedents U4).
- **Behaviour tokens** such as a dialog's action order: none until a second system needs one, and
  then one owner decision per token (facts-runtime 4.3).

## 5. Formats and tools

### 5.1 Chosen

| Piece | Used for | Version | Licence or status, as published | Source |
|---|---|---|---|---|
| DTCG Format Module 2025.10, with its Color Module | the pack token files | 2025.10, 28 October 2025 | "Final Community Group Report"; "It is not a W3C Standard nor is it on the W3C Standards Track"; "This specification is considered stable"; the W3C Community Final Specification Agreement | facts-standards 1.1 (https://www.w3.org/community/reports/design-tokens/CG-FINAL-format-20251028/) |
| Plain JSON | `roles.json`, `pack.json`, `departures.json`, each product's `oxygen.json` | n/a | n/a | n/a |
| Python 3, standard library only | `tools/` | the interpreter the owner's tools already use | nothing of it ships | ScrapeX's design tools are Python: `ScrapeX/tools/sync_design_assets.py`, `read_supabase_tokens.py`, `checkout_supabase_pin.py` |
| pytest | Oxygen's tests, never shipped | 9.2.0, uploaded 2026-10-27 | MIT: PyPI `license_expression` "MIT"; LICENSE begins "The MIT License (MIT) Copyright (c) 2004 Holger Krekel and others" | W3 |
| jsonschema (Python) | CI only: every token file against the official DTCG schema | 4.26.0, uploaded 2026-01-07 | MIT: PyPI `license_expression` "MIT"; COPYING begins "Copyright (c) 2013 Julian Berman. Permission is hereby granted, free of charge" | W4 |
| The official DTCG Format JSON Schema | the conformance test | `$id` https://www.designtokens.org/schemas/2025.10/format.json, JSON Schema draft-07 | **not stated for the schema files.** The repository's `schemas/` folder names no licence; its root LICENSE.md licenses Reports under the "W3C Software and Document License" and says "Contributions to Test Suites and Other Software are made under the W3C 3-clause BSD License". Which applies to the schema is not stated, so Oxygen does not copy it: CI fetches it from its official URL and checks a SHA-256 recorded in Oxygen | W5; facts-standards 1.6 |
| CSS Color Module Level 4, "Sample code for Color Conversions" | the reference that `tools/colour.py` ports (OKLCH to OKLab to linear sRGB to sRGB) | "W3C Candidate Recommendation Draft, 23 November 2026" | "permissive document license rules apply", linking to the "W3C Software and Document License" | W1 |
| WCAG 2.2 contrast ratio and relative luminance | `tools/colour.py` contrast | W3C Recommendation, 12 December 2024 | W3C Recommendation | facts-runtime 5.1 (https://www.w3.org/TR/WCAG22/) |
| Supabase at `86c813ec03e340ffbe4aeb97cd0c5bee7a0ead94` | pack 1's upstream | pinned commit of 2026-08-28 | both licences named, because which governs is ambiguous: the repository root is Apache-2.0, while `packages/ui` and `packages/config` declare MIT in package.json with no licence text | `ScrapeX/design/supabase.NOTICE.txt:71-84` (facts-precedents 1.5) |

### 5.2 The part of DTCG that Oxygen writes

- **Used:** `$value`, `$type`, `$description`, `$deprecated`, `$extensions`; groups by family;
  colour values as `colorSpace`, `components`, optional `alpha`, and `hex`; `dimension` and
  `duration` objects; `cubicBezier`; `number`.
- **Not used:** curly-brace references, JSON Pointer `$ref`, `$extends`, resolver files. Every
  value is a literal.
- **Why:** a file of plain values needs no alias resolution, so any DTCG tool reads it and a small
  generator cannot get resolution wrong (5.3).
- **Colour:** `colorSpace` is the upstream's own (`oklch` for Supabase's derived roles, `hsl` for
  its stepped scales); `hex` is the sRGB value every writer uses ("MUST be formatted in 6 digit
  CSS hex color notation", facts-standards 1.3); `alpha` carries translucency. `tools/colour.py`
  computes the hex with the design reference's method B-001: OKLCH to OKLab to linear sRGB, clip
  out-of-gamut channels, gamma-encode, multiply by 255, round half up; HSL through `colorsys`
  (fact B-001, `facts_query.py`).
- **A known uncertainty:** B-001 used "Ottosson's matrices", while CSS Color 4 publishes matrices
  "recalculated for 64bit precision" (W1). Whether the two sets ever round an 8-bit channel
  differently on Supabase's values is unverified. The golden test against the reference's
  computed hexes decides (9.1), and `colour.py` cites the set it uses.

### 5.3 The one generator: why Oxygen's own, and why that is safe here

facts-standards rated an own generator "High" risk because it "re-implements alias resolution
(curly braces and JSON Pointer), `$extends`, resolver order and validation" (facts-standards 4.3,
option B3). Lean removes those features from the files instead of re-implementing them:

1. **Nothing to resolve.** No aliases, no `$extends`, no resolver file: every value is a literal
   (5.2).
2. **The two hard pieces are Oxygen's code in every option.** DTCG has no formulas, so a derive
   step must compute Supabase's roles (facts-standards 1.5 and 4.1 item 3), and "No tool or
   package outputs C# (WinForms)" (facts-standards, Summary; 4.1 item 4).
3. **One language for the owner's design tooling.** No Node.js in Oxygen or in any product's CI.
4. **The way out is tested.** The files pass the official DTCG schema in CI, so a later move to
   Terrazzo or Style Dictionary costs only the writers.

**Size, estimated against measured precedents.** ScrapeX's two Supabase readers are 450 and 268
lines and its sync tool 395 (facts-precedents 1.3 and 1.4). Oxygen v0.1.0's tools are estimated
at 600 to 900 lines of Python: reader and formulas 300-450, colour 80-120, C# writer 120-200, the
command line 100-150 (estimate).

### 5.4 Not chosen now, each with the trigger that re-opens it

| Tool | Licence (sourced) | Why not now | Re-open when |
|---|---|---|---|
| Terrazzo 2.11 (`@terrazzo/cli`, `@terrazzo/parser`) | MIT (facts-standards 2.0) | its strength is the Resolver Module, which lean does not author; it brings Node.js; a C# output would still be an Oxygen plugin | a hybrid or a product needs resolver semantics the folder rule cannot express, or a resolver-reading tool is adopted |
| Style Dictionary 5.8 | Apache-2.0 (facts-standards 2.0) | no resolver in core yet (issue #1590); Node.js 22 or later; no C# format | a mobile product needs its built-in Android, Compose, Swift or Flutter formats (facts-standards 2.5) |
| An authored DTCG resolver document | Final Community Group Report (facts-standards 1.6) | the folder rule already describes every pack × mode; a second description could drift | generated, never authored, when a resolver-reading tool is adopted |
| Tokens Studio plugin and `sd-transforms` | MIT; theme management is a paid feature (facts-standards 2.3) | no one authors tokens in Figma today | a designer who does not write code joins |
| Penpot | MPL-2.0 (facts-standards 2.4) | same | same |
| Json.NET Schema | AGPL-3.0 or commercial (facts-runtime 1.1) | must never ship in a product | never in a product; CI validation uses `jsonschema` (MIT) |
| Renovate | AGPL-3.0, used as a service (facts-distribution E25) | the session moves the pin (6.4) | the owner prefers a pull bot to a push bot (facts-distribution 2.2) |
| GitHub Packages | private quotas depend on the plan (facts-distribution E16, E41) | tokens need no package | two products share compiled code |

## 6. How projects read Oxygen and receive updates

This is facts-distribution's recommendation 1.4b (a pin, committed generated files, a check) in
its phase-0 form, "No bot yet: the session that changes Oxygen re-pins Xadd-in in the same work"
(facts-distribution 5.1), with one change: the check that guards a product needs no network and
no credential.

### 6.1 The product's half: one file, `oxygen.json`

```json
{
  "oxygen":  { "tag": "v0.1.0", "commit": "<40 hexadecimal characters>" },
  "packs":   ["supabase"],
  "default": { "pack": "supabase", "scheme": "follow" },
  "offers":  { "scheme_choice": false, "style_choice": false },
  "outputs": [
    { "writer": "csharp", "path": "<product path>/ThemeColors.g.cs", "namespace": "<product namespace>" }
  ]
}
```

- `commit` is a full 40-character SHA, because "a branch or tag moves"
  (`ScrapeX/tools/checkout_supabase_pin.py:73-75`; facts-distribution L2).
- `follow_pack` (4.7) arrives with a second pack; `labels`, the names the product shows, arrive
  with the first picker.
- The file's schema is part of Oxygen's public API (facts-distribution 3.1 item 4), documented in
  Oxygen's README and checked by the product's guard.

### 6.2 The generated files

Every generated file starts with a stamp:

```
// <auto-generated>
// Oxygen v0.1.0 (commit 0123…cdef), writer csharp 1. Do not edit: regenerate from Oxygen.
// Values: packs/supabase, Supabase at 86c813ec…; see SUPABASE-NOTICE.txt beside this file.
// body-sha256: 9f2c…   notice-sha256: 41ab…
// </auto-generated>
```

- **The pack's NOTICE is itself an output**, copied byte for byte (so it carries no stamp of its
  own; its SHA-256 sits in the stamp of the file it travels with, and the guard checks both), so
  the attribution travels with the values. That is ScrapeX's rule, held there by
  `test_the_supabase_notice_travels_with_the_values_it_covers`
  (`ScrapeX/tests/test_design_system.py:239`; facts-precedents U7). It would also answer Xadd-in's
  open decision D2, where the pin is recorded (`XADDIN-DESIGN-REFERENCE.md`, D2), in the shape of
  its option A, with the notice generated from Oxygen instead of authored in Xadd-in. D2 is still
  the owner's to decide.
- **Generated files carry data only**: values and the pack registry (ids, labels, modes,
  aliases, default). No behaviour. Oxygen's Python CI can then prove them by snapshot without a
  .NET toolchain. Behaviour (the current-theme holder, the Office resolver, the normaliser) is
  product code under the product's tests.

### 6.3 How a session reads Oxygen

- Into a cache outside the repository, filled at the product's pin with ScrapeX's method: a
  blobless, sparse, one-commit fetch that refuses anything but a full SHA and refuses a cache left
  half-filled (`ScrapeX/tools/checkout_supabase_pin.py:9-12`, `:52-55`, `:73-75`, `:80-88`).
- The few `git` commands that do it are the same for every Oxygen version, so they sit in the
  shared skill (7.2), and no product carries a copy of a fetch script.
- A session reads roles, packs, gaps and decisions there, never in a local Oxygen clone at another
  version (facts-distribution 4.1, step 1).
- The cache is never placed inside a product repository: git treats a junction there as an
  ordinary folder and would commit Oxygen into the product (measured, facts-distribution L18).

### 6.4 The update: manual, guarded

**The steps.**

1. A session in the product (in v1, the session that changed Oxygen) fills the cache at the new
   tag.
2. It runs `python <cache>/tools/oxygen.py update --product <product root>`. The tool checks that
   the cache is clean and at a release tag, writes the declared outputs and the pin, and prints the
   changelog range and the roles whose values moved for this product.
3. The session opens the product's pull request. The owner merges.

**The guards.**

| Where | What it refuses |
|---|---|
| Oxygen's CI, on every push and pull request | everything in section 9 |
| The generator | stamping from a dirty tree, or from a commit that is not the tag it stamps. With `--pre-release` it stamps "pre-release" instead |
| The product's own test suite, offline, no credential | (a) a body whose SHA-256 differs from its stamp: a hand edit; (b) a stamp whose tag or commit differs from `oxygen.json`; (c) a pre-release stamp, so "no product ships an unreleased Oxygen" (facts-distribution 4.1, step 4); (d) a declared output that is missing or unstamped, with a floor so the guard can never pass on nothing (`mbi-skills/tests/test_skills.py:21-31`). For Xadd-in: one xUnit class in `tests/UI.Tests` (net8), which already file-links pure `Core/UI` code (`Xadd-in/tests/UI.Tests/UI.Tests.csproj:4`, `:49`) |
| The release button, `release.yml` (`workflow_dispatch`) | a version that is not the next SemVer step; a red CI on `main`'s head; a `CHANGELOG.md` without that version's section or with a non-empty "Unreleased". On success it creates the tag and the GitHub release. A tag made with `GITHUB_TOKEN` starts no other workflow (facts-distribution E8), which is fine: nothing else has to start in v1 |

**A residual risk, named.** A determined edit can change a generated body and recompute its hash.
The review then sees a generated file change with no Oxygen version change. The full
regenerate-and-compare check (6.5) closes it, at the cost of a credential and Python in the
product's CI.

### 6.5 What arrives, and when

| Capability | Arrives when | What it needs |
|---|---|---|
| A staleness notice | the second product pins Oxygen | a weekly workflow in each product compares its pin with Oxygen's latest tag and opens or updates one issue with the changelog range. It needs a read-only credential on Oxygen (a fine-grained PAT with Contents: read, the pattern the owner already runs: facts-distribution L11) and the product's own `GITHUB_TOKEN` for the issue |
| Regenerate-and-compare in the product's CI | the first hash bypass, or the first product whose outputs depend on product-only options | the same read credential, and Python in the product's CI (facts-distribution 1.4b) |
| A push bot that opens the update pull requests | the third product, or the first missed update | two GitHub Apps, a reader and a writer whose key stays in Oxygen (facts-distribution 5.1, item 4), and `consumers.json` |
| New packs without a product release | only if the owner asks | a load-time validator and contrast gate compiled into the product (facts-runtime 6.1, option C) |

**Rejected**, as facts-distribution 5 found: a submodule (it fails ScrapeX's public clones,
facts-distribution L20); a subtree or a junction (each breaks one source of truth); packages (a
later answer, for compiled code).

## 7. How Oxygen grows from project work

### 7.1 The loop

This is facts-distribution 4.1, kept to its smallest form.

1. **Look first,** in Oxygen at the product's pin (6.3).
2. **Meet the need, native first:** a native control plus Oxygen's roles. If Oxygen lacks the
   value or rule, Supabase at its pin; then the gap rule: the best open-source reference, its
   licence as read from it, and the reason it was chosen.
3. **Record it in Oxygen, in the same piece of work:** a worktree branch in the local Oxygen clone,
   named for the project and the need; the role, value, gap row or pattern with its source, its
   tests and an "Unreleased" changelog line; an Oxygen pull request from the template, labelled
   `from-project`, naming the product pull request that needs it.
4. **The product waits for a release, not a branch.** While both pull requests are in review, the
   product may pin the Oxygen branch's head with a pre-release stamp; its own guard stays red until
   it is re-pinned to a tag (6.4).
5. **The owner merges the Oxygen pull request** and presses the release button; the session
   re-pins the product to the tag; the owner merges the product's pull request.
6. **When the session cannot do it now**, because the owner must decide first: an issue on Oxygen
   labelled `need`, with the project, the need, the evidence and what was used meanwhile. Search
   first, and comment on an existing issue, because "A second occurrence in a second project is
   the strongest evidence the record can hold" (facts-precedents 3.4). Then carry on with the
   task. Oxygen has no roadmap: the queue is drained by the next session that meets the same need,
   or by a triage the owner starts.

### 7.2 The shared skill, split by reason to change

- **The method, in mbi-skills, as one small skill named `oxygen`.** It holds what does not depend
  on Oxygen's version: when to use it (designing or changing anything a user sees; a value or rule
  missing), the loop of 7.1, the `git` commands that fill the cache at a pin, and the refusals of
  7.4. It carries no project fact (`mbi-skills/README.md:36-55`).
- **The mechanics, in Oxygen's `CONTRIBUTING.md`, read at the product's pin.** Commands, flags,
  file names and pull-request fields change with Oxygen's tool, so they change in the same
  repository and the same version as the tool. A product pinned to v0.3 reads v0.3's commands.
  Put in the skill, they would reach every product live, including products pinned to an older
  Oxygen: the junction hazard again ("live in every project immediately ... it is also the
  hazard", `mbi-skills/README.md:23-26`).
- **No profile and no profile template.** The project's half is `oxygen.json`, which a machine
  reads and the product's test guards. mbi-skills' template guard applies to a skill that names a
  `.claude/<name>-profile.md` (facts-precedents 3.3), and this one names none.
- **One sentence added to design-the-experience** (mbi-skills PR #12, unmerged): "Where the project
  pins a design hub in `oxygen.json`, the design system at its pin is read from the hub, and a gap
  row that would read the same in another project is recorded there through the `oxygen` skill."
  Its template already allows "Where another project owns the pin, say which, and whether this
  project follows it or holds its own" (worktree `design-the-experience`,
  `skills/design-the-experience/profile-template.md:28-34`).
- **Until the junction is restored, no shared skill reaches any session.** It is off on purpose
  (mbi-skills issue #3; memory `junction-off-until-issue-3.md`). In the meantime the loop is
  driven by Oxygen's README, which a product points to from a file its sessions always load.
  Xadd-in has no `CLAUDE.md` today (checked 2026-11-30), so that pointer is the owner's call
  (section 14).

### 7.3 The pull-request template

The fields of facts-distribution 4.2, unchanged: need; native-first translation; source; licence
and reason; portability ("would it read the same in any project?"); version impact; product impact
(the writer snapshot's diff, which CI posts); tests.

### 7.4 What Oxygen refuses

After skill-steward's refusals (facts-precedents 3.4):

- a role, pack or pattern that no product consumes;
- a value typed by hand into a system pack. A hand-typed table of 43 entries against 607 literals
  made ScrapeX's provenance guard "not a smaller check but a WRONG one"
  (`ScrapeX/tools/read_supabase_tokens.py:3-10`);
- a part written for one project and called shared;
- an edit to a generated file;
- a pack without its NOTICE, its completeness and its contrast results;
- a pack labelled with another company's trademark in a product's interface (#740).

## 8. Governance

### 8.1 One governing source per part, across every repository

Section 3.2 says what each Oxygen file holds. This table adds who decides and what enforces it,
including the parts that live outside Oxygen.

| Part | The one place it lives | Decided by | Enforced by |
|---|---|---|---|
| The role vocabulary and the contrast pairs | Oxygen, `roles.json` | the owner merges the project pull request that needs the role | completeness and pair tests (9.2, 9.3) |
| A system pack's values | its upstream at the pin (the NOTICE's `Commit` line), written out by `oxygen.py derive` | the owner merges the re-pin | offline re-derivation and golden values (9.1) |
| Departures below a contrast floor | `packs/<id>/departures.json`, with the owner's words in `DECISIONS.md` | the owner | the contrast test (9.2) |
| Gaps and their sources | `GAPS.md` | the owner merges | the provenance test (9.1) |
| Licences and attribution | `packs/<id>/NOTICE.txt`, shipped as an output | re-pin or new pack | the NOTICE test (9.3) and the product's stamp guard |
| Cross-product rulings | `DECISIONS.md` | the owner only | process (8.6) |
| Versions and history | git tags and `CHANGELOG.md` | the owner presses the release button | the release checks (6.4) |
| How to run the tool | `CONTRIBUTING.md` and `tools/` | an Oxygen pull request | Oxygen's tests |
| When and why to contribute | the `oxygen` skill in mbi-skills | the skills session's pull request, the owner merges | mbi-skills' guards |
| Which packs a product offers, its pin, its outputs | the product's `oxygen.json` | the product's pull request | the product's stamp guard |
| How a product switches at run time | the product's code | the product's pull request | the product's tests, plus Oxygen's normaliser cases once a picker exists |
| A product's own design decisions (Xadd-in's D6, D7, D9) | the product's record | the owner | the product's guards |

### 8.2 The gap register, `GAPS.md`

- **Columns:** id; the part (a role, an aspect, a rule); the packs it serves; the source
  (`repo/path@sha:line` or an official URL); the licence as read from that source; the reason this
  source and not another; the date; who decided (an owner ruling or a study).
- **Rules:** one row per gap, not per value. A value with provenance `gap` names its row. A row
  without a licence fails CI. A row that nothing references is reported as unused.
- **v0.1.0 holds one row**, because only one gap is under a v0.1.0 value or test: the contrast
  floors. Supabase's accessibility page "states no contrast threshold: that is a gap, filled from
  WCAG" (facts-runtime, section 0), so the floors come from WCAG 2.2, SC 1.4.3 ("at least 4.5:1")
  and SC 1.4.11 ("at least 3:1 against adjacent color(s)") (facts-runtime 5.1).
- **Code references stay with the code, for now.** The colour conversion cites CSS Color 4 in
  `tools/colour.py`; the register is for the design system's gaps. ScrapeX has grown a second
  document for this, `docs/ENGINEERING-SOURCES.md` beside `docs/DESIGN-SYSTEM-SOURCES.md`, with
  each entry's key cited "at the line it governs" (`ScrapeX/CLAUDE.md:139-141`). Oxygen's tools
  have a handful of sources today, so a second document waits until the citations in the code
  outgrow it.

### 8.3 Versioning

- **SemVer**, as facts-distribution 3.1 proposes. The public API is five things: role names and
  types; pack ids, mode ids and aliases; the names each writer generates; the `oxygen.json`
  schema; the tool's command line.
- **PATCH:** a value restored to its cited source, a citation corrected, a tool fix with
  byte-identical output. **MINOR:** something added, a value deliberately changed within its
  role (a re-pin that moves a colour), something deprecated (SemVer: MINOR "MUST be incremented if
  any public API functionality is marked as deprecated", facts-distribution E19). **MAJOR:**
  something products name disappears or changes meaning.
- **0.y.z while Xadd-in is the only product**, 1.0.0 when a second product pins Oxygen (the
  owner's decision; facts-distribution 3.1).
- **Role names are frozen copies of Supabase's names at `86c813ec`.** If a later pin renames an
  upstream variable, the reader's mapping changes and the role does not. A role is renamed only by
  a deliberate MAJOR.

### 8.4 Deprecation

| What | How it is marked | What products see | Removed |
|---|---|---|---|
| A role | `"$deprecated": "Use <role>; removal in <version>"`, which DTCG allows ("This token is deprecated AND this is an explanation", Format 2025.10, 5.2.4; W2) | C# `[Obsolete("…")]`, warning CS0618 at every use (facts-distribution E53) | in the next MAJOR, after at least one MINOR that carried the deprecation (facts-distribution E19) |
| A pack or a mode | `pack.json`: `status: deprecated`, `replacement`, `removal` | hidden from new choices, still loaded for users who chose it | in the next MAJOR; a user still on it falls back with a message and one control (4.7) |

### 8.5 Decisions, `DECISIONS.md`

- Each entry: an id (`O-n`), the date, the owner's words quoted exactly (in Arabic where he wrote
  in Arabic), the scope, what it supersedes, and its status.
- Rulings made elsewhere (R-59 decision 5, R-74, R-85, #1040) are entered as a pointer to the
  original and their status in Oxygen, never restated.
- Only the owner adds or changes an entry. A session may draft one, with his quote, for him to
  approve. A superseded entry stays, marked, as ScrapeX's rule C4 requires
  (`ScrapeX/docs/archive/RULINGS.md:19-21`).

### 8.6 Review is a process, not a lock

The owner merges every Oxygen pull request and every product update; nothing merges itself
(facts-distribution 2.3). On a personal account, code owners and required reviewers on private
repositories come with GitHub Pro (facts-distribution E46), and his plan was not checked. Even
with them, his own sessions' pull requests could not require his own review. The rule is kept by
process, by the template (7.3), and by the tests.

## 9. Tests

Everything here lives in Oxygen's `tests/` and runs in `ci.yml` on every push and pull request,
unless the row says otherwise. Every parametrised test first asserts that it found at least a
floor of items, so a glob that matches nothing cannot turn it green
(`mbi-skills/tests/test_skills.py:21-31`).

### 9.1 Token values against their sources

| Test | Proves | Modelled on |
|---|---|---|
| Every derived value re-derives from its stored raw inputs, offline | the committed token files equal what the formulas give | ScrapeX's offline re-derivation (`ScrapeX/tools/read_supabase_tokens.py:26-31`) |
| Golden values: light and dark hexes equal the design reference's computed values (facts B-009 to B-028, B-M1-001, B-M1-002) | the port of the formulas and of the conversion is right, clamps (B-012 to B-014), clipping (B-028) and alpha (B-015 to B-017) included | facts-standards 4.5 |
| One pin: every token's `source` names the commit on the NOTICE's `Commit` line | the notice and the values cannot disagree | `pinned_commit()` (`ScrapeX/tools/read_supabase_tokens.py:129-134`) |
| Every token has a provenance; a `gap` names an existing `GAPS.md` row; a `mandate` names a `DECISIONS.md` entry | every value has a reference | ScrapeX's provenance markers (`ScrapeX/design/tokens.css:102-109`) |
| Conversion unit cases, starting with B-001's own check: `#ff0000` to `oklch(0.627955 0.257683 29.2339)` | the colour math on its own | fact B-001 |
| At a re-pin only, with the network, run by the session and not by CI: `oxygen.py derive --check` reads the upstream at the pin and compares | the stored raw text is still the upstream's | ScrapeX's `--check`, which refuses any ref but the pin (`ScrapeX/tools/read_supabase_tokens.py:413-421`) |

### 9.2 Contrast for every pack and every mode

- For every pack × mode, every pair in `roles.json` meets its floor: 4.5:1 for text, 3:1 for
  large text and for non-text (WCAG 2.2, SC 1.4.3 and 1.4.11). Ratios use the rounded 8-bit hex,
  as B-001 does. A translucent role is composited over every backdrop it is drawn on, and the
  worst result counts (ScrapeX: "a translucent fill is held to the backdrop it reads worst on",
  `ScrapeX/tests/test_panel_dom.py:1322-1329`).
- **Or** the pack has a departure row for that mode and pair, with the measured ratio as its floor
  and the owner's ruling. A departure is never deleted to make a test pass, because "a deleted
  assertion is a number nobody can find again" (`ScrapeX/tests/test_panel_dom.py:1504-1530`).
- **Departures are never inherited** from one pack by another (facts-runtime 5.2).
- **A departure whose pair now passes fails as stale**, so the register shrinks when values
  improve: the reference's "the frozen list only shrinks" (`XADDIN-DESIGN-REFERENCE.md`, §7.11).
- **Parametrised from the registry**, so a pack's assertions arrive the day the pack lands
  (`ScrapeX/tests/test_panel_dom.py:1358-1395`).
- **Known before v0.1.0 is written:** Supabase's own values fail strict AA for non-text. The light
  focus ring on the background measures 1.47:1 (dark 3.55:1), and every control boundary is under
  3:1 in both modes, for example input over field at 1.44 light and 1.38 dark
  (`XADDIN-DESIGN-REFERENCE.md`, §8.3 rows N2 to N10 and §8.4; facts-runtime 5.2). For ScrapeX the
  owner ruled "A Supabase value below the WCAG 2.2 AA floor: Supabase, for now" (#1040,
  facts-precedents V9). v0.1.0 enters these pairs as departures that point at that ruling, marked
  "to be confirmed for Oxygen", and the question goes to him (section 14).

### 9.3 Structure guards

| Guard | Fails when |
|---|---|
| Completeness | a role in `roles.json` is missing from any pack × mode resolution; a pack defines a role that `roles.json` does not have; a role sits in both `base` and a mode file |
| Kind | a colour pack's files hold anything but colour roles (R-74's guard); a hybrid's hold a family it did not declare |
| DTCG subset | a token file uses `$ref`, a curly-brace reference or `$extends`, or a key outside the subset (5.2) |
| DTCG conformance (a separate CI job, with the network) | a token file fails the official schema, fetched from its URL and checked against the SHA-256 recorded in Oxygen |
| Registry | pack ids collide; an alias points at no pack or equals a live id; the default pack is missing; a mode has no OS appearance; a deprecated pack names no replacement or removal version |
| NOTICE | a pack has none; its `Commit` line is not a full SHA; its list of files read differs from the reader's list (ScrapeX holds the same, facts-precedents 1.5) |
| Changelog | `roles.json` or `packs/` changed without a change under "Unreleased" (facts-distribution 4.3) |
| Writer snapshot | a writer's output differs from its committed snapshot under `tests/`. A pull request that moves values therefore shows its product impact as a snapshot diff |
| Determinism | two runs of the generator give different bytes |
| Portability | an Oxygen file names a product, a project path or a path from one machine (facts-distribution 4.3; `mbi-skills/README.md:36-44`) |
| The guards themselves | a script breaks each guard on purpose and reports which test caught it, or that none did. It runs in a scratch copy, never in the clone a session reads (`mbi-skills/tools/break_guards.py:1-52`; facts-precedents 3.5) |

### 9.4 In each product, and nothing twice

- **The stamp guard** (6.4), in the product's own suite.
- **The product's behaviour**, which only the product can test: for Xadd-in, the theme holder, the
  Office-theme resolver (the registry value absent, 0, 3, 4, 5, 6, 99, and a non-DWORD:
  facts-runtime 1.6), the contrast-theme override (D8) and the literal guard (D3).
- **The normaliser against Oxygen's cases**, once the product stores a choice.
- **Not repeated in products:** value correctness and contrast. Oxygen proves the values; the
  product proves that it uses roles and picks the right pack and mode.

### 9.5 Edge cases named in advance

- L above 1 clamps to white in light (B-012 to B-014).
- On-colour inks fall slightly outside sRGB and are clipped (B-028).
- Translucent composites are rounded once, from unrounded channels; compositing the rounded
  values instead "moves 19 of the composites in this slice by one unit" (B-001).
- `:root` differs from dark (B-006), so nothing is ever derived from `:root` alone.
- An input a theme omits falls back to `:root`: classic-dark keeps `:root`'s `--field-alpha` 0.015
  (B-M1-002). This binds the day classic-dark is added.
- `--warning-default` is commented out in light (B-039).
- A pack id equal to a retired alias; a stored choice of `""`, `null` or a number
  (facts-runtime 1.6).
- An empty `roles.json`, an empty pack folder, an empty departures file (the floors).

## 10. The first version

### 10.1 Oxygen v0.1.0, exactly

- `roles.json`: the 47 colour roles of 4.2 and their pairs, taken from the reference's §8.2 and
  §8.3.
- `packs/supabase/`:
  - `pack.json`: id `supabase`, kind `system`, modes `light` and `dark` with their OS appearance,
    a neutral default label;
  - `NOTICE.txt`, built on the structure of ScrapeX's notice (pin, files read, both possible
    licences, statement of changes, brand boundary: facts-precedents 1.5);
  - `light.tokens.json`, `dark.tokens.json`, derived;
  - `departures.json`, with the rows of 9.2 marked "to be confirmed for Oxygen".
- `GAPS.md` with its one row (8.2).
- `DECISIONS.md`:
  - **O-0**, the founding direction, in the owner's words of 2026-11-30;
  - pointers to R-59 decision 5, R-74, R-85 and #1040, each with "status in Oxygen: not yet
    ruled; O-1 to O-3 proposed".
- `tools/`: `oxygen.py` (derive, check, generate, update, status), `supabase.py`, `colour.py`,
  `write_csharp.py`.
- `tests/`, `CHANGELOG.md` (a 0.1.0 section), `README.md`, `CONTRIBUTING.md`, and `.github/`
  (`ci.yml`, `release.yml`, the pull-request template).

### 10.2 Xadd-in, the first product, in its own pull request

An Xadd-in session does this; Oxygen does none of it.

- `oxygen.json` pinned to v0.1.0, the generated `ThemeColors.g.cs` (47 roles in two modes and the
  registry of one), `SUPABASE-NOTICE.txt` beside it, and the stamp guard in `tests/UI.Tests`.
- The reference's D1 refactor with Oxygen as the source of the values: `DialogTheme` keeps only
  WinForms work, `ViewerTheme` goes, and `EtlStyles` formats its CSS from the current colours,
  surface by surface under the literal guard (`XADDIN-DESIGN-REFERENCE.md`, D1 option A, §7.11,
  D3).
- D7, decided: follow Office's light or dark (`XADDIN-DESIGN-REFERENCE.md:2148`). And, if the
  owner takes it, D8, recommended but not decided: one `SystemColors` palette under a Windows
  contrast theme. Both are product code that reads the generated instances.

### 10.3 Order of work, and who does each step

1. **The owner** reads this proposal against the others, answers the v1 questions of section 14,
   and creates the private repository (no agent creates repositories).
2. **An Xadd-in session** (the need is Xadd-in's) opens Oxygen's first pull request with the
   v0.1.0 contents. The owner merges it and presses the release button: v0.1.0.
3. **The same session** opens Xadd-in's pull request: `oxygen.json`, the generated files, the
   stamp guard, and the first surface migrated (the dialogs, under D7). The owner merges.
4. **The skills session** opens the mbi-skills pull request with the `oxygen` skill and the one
   sentence for design-the-experience (7.2). It becomes live only when the junction returns.
5. **Later Xadd-in sessions** migrate the remaining surfaces. The first one that migrates sizes
   brings v0.2.0 (`base.tokens.json`).

### 10.4 What v1 leaves out

The table in 3.3 lists each item with its trigger; it is not repeated here.

### 10.5 ScrapeX, later, in its own session

A sketch, not a plan:

- **First the rulings.** O-1 to O-3 come back to the owner before ScrapeX's tokens become Oxygen
  output (facts-distribution 5.1, phase 1; memory `oxygen-design-hub.md:15`).
- **What Oxygen gains then:**
  - `write_css.py`, writing custom properties in `[data-theme]` blocks. Both of ScrapeX's dark
    blocks then become output of one source; today they are kept equal by hand and pinned by a
    test (`ScrapeX/design/tokens.css:638-642`);
  - the classic-dark mode (#1055) and the non-colour families ScrapeX uses;
  - the staleness workflow, and version 1.0.0.
- **An equivalence check comes first:** Oxygen's CSS output against ScrapeX's current
  `tokens.css`, before ScrapeX switches, so nothing moves by accident.
- **ScrapeX's Supabase readers retire into Oxygen's derive step**
  (`ScrapeX/tools/read_supabase_tokens.py`, `read_supabase_values.py`), so Supabase is read in one
  place.
- **ScrapeX-only values stay in ScrapeX**, outside every pack: Google's sign-in colours, and its
  own departures such as `--line-strong`.
- **Its `deviceColors` defect** (facts-precedents 1.6) is ScrapeX's to fix; Oxygen's normaliser
  cases are what keep it from recurring in any product.

## 11. Options compared

Effort, risk, impact and maintenance are judgements built on the facts above (S, M, L; Low,
Medium, High). Sizes in lines are estimates unless a measured precedent is named.

### 11.1 The shape of Oxygen

| Option | What it is | Effort | Risk | Impact | Maintenance |
|---|---|---|---|---|---|
| **L. Lean (recommended)** | sections 3 to 10: DTCG plain values, the folder rule as the resolver, an own Python generator, one writer, manual and guarded updates, one pack | S-M for v0.1.0: 600-900 lines of tools plus tests (estimate, 5.3) | Low-Medium: own generator (held by the subset and the official schema), a forgotten update (none possible with one product; a staleness issue from the second), a hash bypass (named in 6.4) | meets every goal for the one product that exists; a second pack or product costs one step each, at its trigger | Low: one language, no secrets, no bots, no Node.js |
| M. Lean, made ready for ScrapeX now | L plus the CSS writer, classic-dark, the non-colour families and the normaliser cases | M: L plus an estimated 300-500 lines, and the equivalence check against `tokens.css` | Medium: builds for a product whose rulings (O-1 to O-3) are not made, and may be redone if the owner keeps R-74 and R-85 as they are | ScrapeX can join sooner | Medium: outputs no product reads must still be kept green |
| F. The full standard toolchain now | an authored DTCG resolver, Terrazzo with C# and CSS plugins, every Supabase theme, two GitHub Apps and a push bot (facts-standards 4.3 B1; facts-distribution 5.1) | M-L | Medium: Node.js in the build; a smaller community (Terrazzo: 499 stars, facts-standards 2.0); two app keys to keep alive; the derive step and the C# plugin are still Oxygen's own code | ready for many products and for designers using DTCG tools | Medium-High: more moving parts than there are products |

**Recommendation: L.** The owner's words ask to plan for a possibility (2.3), and one product
consumes Oxygen today. Each piece of F joins on its own trigger (3.3 and 6.5), so nothing in L
is thrown away when F's pieces arrive: the token files stay valid DTCG, and only the writers
move if the generator changes.

### 11.2 Four decisions inside L

**A. The generator**

| Option | Effort | Risk | Impact | Maintenance |
|---|---|---|---|---|
| **A1. Own Python, plain-value subset (recommended)** | M | Low-Medium | no Node.js; one language with the owner's other design tools | Low |
| A2. Terrazzo and Oxygen plugins | M | Medium | resolver semantics ready | Medium: Node.js, the plugin API |
| A3. Style Dictionary, custom formats and an own resolver layer | M+ | Medium | the most built-in outputs | Medium: the layer is thrown away when issue #1590 ships |

**B. The guard in each product**

| Option | Effort | Risk | Impact | Maintenance |
|---|---|---|---|---|
| **B1. Offline stamp and hash test (recommended)** | S | a deliberate hash recompute stays possible | no credential and no Python in the product's CI | Low |
| B2. Regenerate and compare in the product's CI | M | Low | the strongest proof | Medium: a credential and Python per product |
| B3. None; trust the review | none | High: an edit to a generated copy was reviewed and merged in ScrapeX on 2026-08-11, and the next sync would have erased it "with no diff, no failing test" (`ScrapeX/tests/test_design_system.py:30-52`) | none | none |

**C. The shared skill**

| Option | Effort | Risk | Impact | Maintenance |
|---|---|---|---|---|
| **C1. A thin `oxygen` skill, mechanics in `CONTRIBUTING.md` at the pin (recommended)** | S | Low; inert until the junction returns | the method and the tool change in one version | Low |
| C2. Everything in the skill | S | Medium: a live skill teaches the newest commands to products pinned to older versions | one file to read | Medium |
| C3. Folded into design-the-experience | S | Medium: two reasons to change in one file | one skill fewer | Medium |

**D. When a product shows a choice**

| Option | Effort | Risk | Impact | Maintenance |
|---|---|---|---|---|
| **D1. A style picker only at two complete packs (recommended)** | none now | none | follows facts-precedents X4 | none |
| D2. A scheme choice in Xadd-in now: Follow Office, Light, Dark | S: a menu, a stored record, the normaliser and its cases | Low | the owner's "an option in every program" is visible at once, with two real choices | Low; it re-opens D7, which set aside an in-add-in setting, so it is the owner's call (section 14) |
| D3. A style picker with one entry | S | High: "a Colour style picker with one option" is exactly what ScrapeX's #1571 study found (facts-precedents 1.6b) | none | some |

## 12. Effort, risks, and when lean is the wrong approach

### 12.1 Effort

| Piece | Size | Anchor |
|---|---|---|
| Oxygen v0.1.0 tools: derive, colour, writer, command line | M: 600-900 lines of Python (estimate) | ScrapeX's readers, 450 and 268 lines; its sync tool, 395 (facts-precedents 1.3, 1.4) |
| Oxygen's tests | M: 400-700 lines (estimate) | ScrapeX's palette and design-system tests (facts-precedents 1.6) |
| Oxygen's documents: README, CONTRIBUTING, NOTICE, GAPS, DECISIONS, CHANGELOG | S | ScrapeX's 315-line NOTICE as the model (facts-precedents 1.5) |
| CI and the release button | S: two workflow files | ScrapeX's "CI passed, then tag" chain (facts-distribution L12) |
| The `oxygen` skill | S: under 100 lines (estimate) | the shared `review` core is 133 lines (facts-precedents 3.2) |
| Xadd-in's side | M, but it is the D1 refactor, which exists with or without Oxygen: `DialogTheme` has 221 references in 7 files, `ViewerTheme` 102 in 1, `EtlStyles` 236 in 5 (`XADDIN-DESIGN-REFERENCE.md`, D1). Oxygen adds `oxygen.json`, one generated file and one test class | the reference's D1 |
| A second pack, later | M per pack: a reader or authored files, gap rows, departures, a NOTICE; the tests come with the registry | the closest measured precedent: adopting Supabase's whole token vocabulary was measured at "+124 declarations" (facts-precedents 6.1, option B) |

### 12.2 Risks

| # | Risk | Likelihood | Effect | Mitigation | What remains |
|---|---|---|---|---|---|
| R1 | The own generator drifts from DTCG | Low | the way out to standard tools fails | the plain-value subset; the official schema in CI | the schema job needs the network |
| R2 | An update is forgotten and a product keeps old values | Low with one product, Medium with two | an improvement does not reach a product | the session that changes Oxygen re-pins; a staleness issue from the second product; a push bot from the third | an issue can be ignored |
| R3 | A generated file is edited and its hash recomputed | Low | one product drifts | the header, the review, the skill's refusal; regenerate-and-compare at its trigger | until that trigger |
| R4 | The formula port is wrong in a corner | Medium | a wrong colour ships | golden values from the reference; offline re-derivation; the matrix set chosen by test (5.2) | values the reference did not compute |
| R5 | Roles named after Supabase fit a second system badly | Medium | many gap rows for pack 2 | the gap rule; roles enter only by need | a real cost at pack 2, accepted by design |
| R6 | The skill is inert while the junction is off | High today | sessions do not follow the loop | a pointer to Oxygen's README from a file sessions always load (the owner's call) | depends on that pointer |
| R7 | O-1 to O-3 are not ruled when a second pack is wanted | Medium | the second pack waits | the trigger is explicit (2.5) | none: by design |
| R8 | Lean moves ScrapeX's needs into one larger step later | Medium | ScrapeX's joining is a bigger pull request | the equivalence check first, in ScrapeX's own session | none |
| R9 | One maintainer, and review is a process, not a lock | Medium | a bad merge | tests, the template | depends on the GitHub plan |
| R10 | A re-pin moves many values at once | Medium | a large diff for the owner | a MINOR release; the diff lists every moved role; departures re-checked automatically | the owner's time |
| R11 | Departures marked "to be confirmed" keep CI green on values below the floor | Medium | they ship in Xadd-in before the owner confirms them for Oxygen | the question goes to him before v0.1.0 merges (section 14) | none, once he answers |

### 12.3 When lean is the wrong approach

| Signal | Why lean fails it | Do instead |
|---|---|---|
| The owner wants a user-visible system switch in a product within weeks | every deferral arrives at once: a second pack, its rulings, a picker, the normaliser cases | build option M, or F's pieces, now |
| Three or more products join in a short time | re-pinning by hand does not scale | start with the push bot and the two GitHub Apps (facts-distribution 5.1) |
| People who do not write code author tokens in Figma or Penpot | an authored resolver and a DTCG tool become the source | adopt Terrazzo or Style Dictionary as the source pipeline; keep the Supabase derive step |
| A mobile app is next | three native writers would be written by hand | Style Dictionary's built-in Android, Compose, Swift and Flutter formats (facts-standards 2.5) |
| New looks must reach users without a product release | build-time packs cannot | a load-time validator and contrast gate in each product (facts-runtime 6.1, option C) |
| Users compose their own hybrids at run time | build-time materialisation cannot serve it | a runtime resolver with a completeness gate in each product |
| The owner wants every piece of tooling to be a community tool | lean writes its own generator | option A2, Terrazzo |

## 13. Before and after

**(a) Xadd-in, Excel set to Black.**

- *Before.* An update error opens a white dialog (#FFFFFF plate, #323232 text) over black chrome,
  because `DialogTheme`'s colours are `static readonly` fields fixed when the type loads, commented
  "light theme — matches Office 365 / Win 11" (`Xadd-in/mbiXaddin/Infrastructure/UI/DialogTheme.cs:45-46`;
  facts-runtime 6.2). The warning colour is `Color.FromArgb(240, 164, 0)` in `DialogTheme` and the
  log viewer, and `#FFB900` in the inspector's CSS (facts-standards 4.4).
- *After v0.1.0 and Xadd-in's pull request.* The dialog opens on Supabase's dark plate with
  #edefee text, 15.99:1 (facts-runtime 6.2). Every hover reads `accent` (#f3f3f3 on the light
  canvas, #1e1f1e in dark) and every hairline `border` (#e9e9e9, #232524)
  (`XADDIN-DESIGN-REFERENCE.md`, D1). One warning value per mode comes from one generated file,
  which comes from Supabase at the pin. The task pane's `FlatStyle.System` button and the scroll
  bars stay light: Windows draws them, and native first accepts that (facts-runtime 1.3).

**(b) Changing a colour.**

- *Before.* Every copy is found by hand. One hover grey lives in four places under four names
  (#F0F0F0, #EAEAEA, #F5F5F5, #EBEBEB), and five border greys coexist
  (`XADDIN-DESIGN-REFERENCE.md`, D1).
- *After.* A value changes in Oxygen for one of three recorded reasons: a re-pin (the upstream
  changed), a mandate (the owner's words in `DECISIONS.md`), or a gap fill (a `GAPS.md` row). One
  Oxygen pull request shows each product's change as a writer-snapshot diff; a tag; one update
  pull request per product. Nothing is typed into a product.
- *Which mechanism, by intent.* A colour the owner changes for everyone is a mandate inside the
  pack (`mandates.json`, arriving with the first one: 3.3). A colour the user may choose is a
  colour pack (4.4), shown once a product offers two.

**(c) Adding a second system.**

- *Before.* "Offering a second system means rewriting every palette in every product"
  (facts-standards 4.4).
- *After.* With O-1 and O-2 ruled: a folder `packs/<id>/` with its NOTICE (pin, licences as read
  from the source), its reader or authored files, its gap rows and departures. The tests stay red
  until it is complete and every pair meets its floor or carries a ruling. A MINOR release. A
  product adds the id to `packs` in its `oxygen.json`, and its style picker appears, because it
  now has two complete packs, under a neutral label. No component changes.

**(d) Removing a pack.**

- *Before*, in ScrapeX: deleting three palettes removed 134 cells and 120 lines and needed no
  migration, because unknown ids already fell back (`ScrapeX/docs/archive/RULINGS.md:3802-3810`).
- *After*: the same, as data. `status: deprecated` in a MINOR, removal in the next MAJOR, the id
  kept as an alias of the default; a stored choice resolves with a message and one control.

**(e) A new project, on web or mobile.**

- *Before.* It starts from zero, or copies another project's values.
- *After.* It gets `oxygen.json`, the writer for its platform (written in Oxygen the first time a
  platform appears, from inside that project, so the next one finds it) and the stamp guard. It
  reads roles and packs at a pin from its first commit.

## 14. Open questions for the owner

**Before v0.1.0**

1. Take the lean shape as it stands, or take parts of it into another proposal?
2. Does #1040's "A Supabase value below the WCAG 2.2 AA floor: Supabase, for now" carry into
   Oxygen for the Supabase pack (9.2)? If not, which pairs move, and to what?
3. While the junction is off, where do sessions learn the loop: a pointer in a file every Xadd-in
   session loads (Xadd-in has no `CLAUDE.md` today), or does the loop wait for the junction (7.2)?
4. The repository: named `Oxygen`, private, cloned beside mbi-skills at
   `C:/Users/Muham/Desktop/mbi/Oxygen` (facts-distribution 6, question 6)? Only the owner creates
   it.
5. The reverse-domain key Oxygen uses in `$extensions` (4.6), for example one built from the
   GitHub account name.
6. Translucent roles in C#: ARGB only, with compositing done in Xadd-in, or should the writer also
   emit the opaque composites over `background` and `card` that the reference computed (B-001)?

**Later, each at its trigger**

7. O-1, O-2 and O-3 (2.5): before the first second pack merges, or before ScrapeX joins.
8. A visible choice in Xadd-in now: the scheme choice of 11.2 D2 (Follow Office, Light, Dark),
   which re-opens D7?
9. Version 1.0.0 at the second product, or earlier (8.3)?
10. Which system is second, and under which licence, read from its own repository at a pinned
    commit (facts-precedents 7, question 5)?
11. The words a user sees for the style axis and for each pack (#740's reasoning, applied to every
    pack).
12. For the staleness notice: a fine-grained PAT, as today, or a GitHub App (facts-distribution 6,
    question 2)?
13. The GitHub plan, which decides whether code owners and required reviewers exist on private
    repositories (facts-distribution E46).

## Sources

### Outside the repositories (read in this run, 2026-11-30)

| Id | Supports | Source and snippet |
|---|---|---|
| W1 | the colour-conversion reference; its status and licence | https://www.w3.org/TR/css-color-4/ : "W3C Candidate Recommendation Draft, 23 November 2026"; "permissive document license rules apply", linking to https://www.w3.org/copyright/software-license/ (title "W3C Software and Document License"); section "Sample code for Color Conversions" (`#color-conversion-code`): "// OKLab and OKLCH // https://bottosson.github.io/posts/oklab/ // XYZ <-> LMS matrices recalculated for consistent reference white ... recalculated for 64bit precision" |
| W2 | DTCG `$extensions` and `$deprecated` | https://www.designtokens.org/tr/2025.10/format/ (the copy saved in this folder, `web/format-dt.txt`), 5.2.3: "each tool MUST use a vendor-specific key ... The reverse domain name notation is recommended for this purpose. Tools that process design token files MUST preserve any extension data they do not themselves understand"; 5.2.4: a string value means "This token is deprecated AND this is an explanation" |
| W3 | pytest's version and licence | https://pypi.org/pypi/pytest/json : version 9.2.0, `license_expression` "MIT", uploaded 2026-10-27; https://raw.githubusercontent.com/pytest-dev/pytest/main/LICENSE : "The MIT License (MIT) Copyright (c) 2004 Holger Krekel and others" |
| W4 | jsonschema's version and licence | https://pypi.org/pypi/jsonschema/json : version 4.26.0, `license_expression` "MIT", uploaded 2026-01-07; https://raw.githubusercontent.com/python-jsonschema/jsonschema/main/COPYING : "Copyright (c) 2013 Julian Berman. Permission is hereby granted, free of charge, to any person obtaining a copy" |
| W5 | the DTCG schema's licence is not stated | https://raw.githubusercontent.com/design-tokens/community-group/main/LICENSE.md : "All Reports in this Repository are licensed by Contributors under the W3C Software and Document License"; "Contributions to Test Suites and Other Software are made under the W3C 3-clause BSD License". The schema sources are at `schemas/src/2025.10/format.json` (GitHub API, `repos/design-tokens/community-group/git/trees/main?recursive=1`), and `schemas/README.md` names no licence |

Every other outside fact is cited through its fact file, where its URL and snippet are recorded.

### Repository lines re-checked in this run

- ScrapeX at `5922369c`: `design/appearance.js:22`, `:33-43`, `:56-61`, `:143-146`;
  `docs/DESIGN-SYSTEM.md:35-43`; `docs/DESIGN-SYSTEM-SOURCES.md:260`;
  `docs/archive/RULINGS.md:16-21`, `:2436-2440`, `:2952-2970`, `:3766-3770`, `:3802-3810`,
  `:3868`; `design/tokens.css:698-712`; `tests/test_design_system.py:239`;
  `tests/test_panel_dom.py:1322-1329`, `:1358-1395`, `:1504-1530`;
  `tools/read_supabase_tokens.py:3-10`, `:26-31`, `:129`, `:413-421`;
  `tools/checkout_supabase_pin.py:9-12`, `:73-75`; `CLAUDE.md:136-140`.
- Xadd-in at `b3a4b11`: `mbiXaddin/Infrastructure/UI/DialogTheme.cs:5-9`, `:45-46`, `:117`;
  `mbiXaddin/UI/TaskPane/EtlStyles.cs:24`; `docs/design-system/MBIXADDIN_GLOBAL_MAPPING.md:42-49`;
  `mbiXaddin/GUIDE/DRY.md:18`; `tests/UI.Tests/UI.Tests.csproj:4`, `:49`;
  `tests/Core.Tests/VersionConsistencyTests.cs` (the comment on a generator step in the VSTO
  publish pipeline); `.github/workflows/ci.yml:1-60`; `.gitignore:368`; no `CLAUDE.md` at the root.
- mbi-skills at `0fca4d2`: `README.md:23-26`, `:46-55`; `tests/test_skills.py:21-31`; worktree
  `design-the-experience` (`28a8daf`): `skills/design-the-experience/profile-template.md:1-86`,
  `SKILL.md:1-80`.
- Design-reference drafts: `XADDIN-DESIGN-REFERENCE.md:1580-1622` (§7.9, §7.10), §7.11,
  `:2056-2100` (D1, D2, D3), `:2154` (D7 option A); facts B-001, B-006, B-009, B-012, B-028
  (`facts/foundations.part1.verified.json`).
- Memory: `oxygen-design-hub.md`, `design-system-native-first.md`,
  `xaddin-design-system-supabase.md`, `all-skills-in-mbi-skills.md`, `skills-session-role.md`.
