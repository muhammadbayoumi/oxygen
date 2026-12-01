# Oxygen proposal: the flexible architecture (runtime-switchable theme packs)

Status: complete (2026-11-30)

Author role: the 'flexible' architect (maximum runtime flexibility within native-first).
Date: 2026-11-30.

## 0. Reading notes (filled while reading the fact files)

All four fact files read in full on 2026-11-30 (facts-precedents 585 lines, facts-standards 352,
facts-runtime 409, facts-distribution 763). Fact ids below (U1, X1, V1, L1, E1, B-0xx) are the ids
those files use; a claim taken from them keeps their Repo/path:line or URL.

Citation conventions in this file: repository files as Repo/path:line; Supabase files as
`supabase/<path>:<line>` (or `<path>@86c813ec:<line>`), always at the pin
86c813ec03e340ffbe4aeb97cd0c5bee7a0ead94; `XADDIN-DESIGN-REFERENCE.md:<line>` is
`C:/Users/Muham/Desktop/mbi/out/design-reference-drafts/XADDIN-DESIGN-REFERENCE.md`, a draft outside
the repositories; `memory/<file>:<line>` is the owner's auto-memory under
`C:/Users/Muham/.claude/projects/C--Users-Muham-Desktop-mbi/memory/`. "facts-<name> N" points to a
section of a fact file beside this proposal.

- The engine shape already exists and works: a registry with stable ids, aliases for retired ids,
  unknown ids falling back to the default, per-axis allowlists, a complete baseline, generated
  copies with `--check` (facts-precedents U1-U5, U12).
- The failure to design out: an option that declares part of a system and inherits stale values
  (R-73 measured 1 of 4 choices complete; facts-precedents X1, U3).
- R-74: the user chooses COLOUR only, the system is Supabase's; its guard "a palette may contain
  nothing but colour" is still live under #1040. R-85: `supabase` is the ONLY colour choice; #1040
  keeps "one colour choice". The new requirement reverses R-85's single choice and goes past R-74
  (facts-precedents section 1.7, V1-V3).
- Standards: DTCG 2025.10 (Format, Color, Resolver) is a stable Final Community Group Report, not a
  W3C Standard; no formulas; themes are resolver modifiers whose count multiplies; a modifier cannot
  reference another modifier (facts-standards 1.1-1.6).
- No tool emits C# for WinForms; Oxygen writes that output whichever generator it picks
  (facts-standards 2.5). The two research files disagree on the generator: facts-standards
  recommends Terrazzo (MIT, Node); facts-runtime recommends a small Python generator in the house
  style. Resolved in section 7.
- Runtime: WinForms `static readonly` colours cannot switch; a current-theme instance plus repaint
  is the precondition; native parts (FlatStyle.System buttons, scroll bars) stay Windows'; JSON
  embedded in the assembly (C2), later downloaded packs validated at load time (C4)
  (facts-runtime 1.1-1.3).
- Accessibility: Supabase's own light focus ring is 1.47:1 and control boundaries are under 3:1, so
  a strict gate rejects Supabase light; a per-system, per-theme departure register is required
  (facts-runtime 5.2).
- Distribution: pinned fetch, committed generated files, drift check in CI (1.4b), push bot later,
  SemVer with `0.y.z` while Xadd-in is alone (facts-distribution 5.1).

## 1. Summary and recommendation

The owner's request (2026-11-30): «اعمل حساب انى ممكن اغير الالوان او اعمل option فى كل برنامج ابنيه ان
المستخدم يقدر يغير طريقة العرض ل نظام مختلف يعنى خلى الموضوع ديناميكى قابل للتعديل والاضافة والحذف
والتطوير بسهولة». This proposal answers it at the flexible end, inside native-first.

1. **Every look is a PACK; every component reads a ROLE.** Oxygen holds one closed role contract
   (Supabase's semantic names where Supabase names the role) and packs of values: whole systems,
   their themes, colour palettes, and overlays. A pack is a folder; adding a look is adding a
   folder, removing one is a status change with an alias. No code lists packs.
2. **Three axes, each with its own guard.** `system` (entries must be COMPLETE: every role in every
   resolution, or the pack is refused whole), `theme` (follows the host by scheme: Office on Xadd-in,
   the OS on the web), `palette` (colour only: R-74's guard, unchanged). Reduced motion and contrast
   are platform overlays that outrank every choice.
3. **Every pack is proven accessible per resolution**: WCAG 2.2 AA as the gap floor, departures
   recorded per resolution at their measured value with the owner's ruling, never inherited, stale
   when the value moves. A pack delivered at run time admits no departures.
4. **Products load resolved packs**: flat, literal, hashed JSON, one per (system, theme, palette).
   No formula engine, no parser, no network at run time. The picker and the normaliser read a
   generated index; a control is drawn only when it has two or more complete options.
5. **R-74 and R-85, honestly** (section 2): the design reverses R-85's single choice as a capability
   and goes past R-74 with a system axis. It keeps R-74's guard for palettes, R-74's lesson as the
   completeness gate, and R-85's migration-free removal and cost discipline. v0.1 changes nothing in
   ScrapeX; the owner rules first (reading (b) recommended).
6. **Formats and tools**: DTCG 2025.10 token files (a stable Community Group report, not a W3C
   Standard), Oxygen's own JSON manifests and schemas, a Python build (Node is not installed on the
   owner's machine; Python 3.14 is), `jsonschema` and `pytest` (both MIT), Terrazzo (MIT) named as the
   switch-over; Json.NET Schema (AGPL) never ships in a product.
7. **Distribution**: a pin file, committed generated outputs and a CI drift check per product
   (facts-distribution 1.4b); the product's declaration decides what it offers, so a new pack arrives
   "available, not offered" until one line offers it.
8. **Growth**: the session that meets a need changes Oxygen in the same piece of work, through a
   shared `oxygen` skill in mbi-skills; its reach waits for the junction (issue #3).
9. **v0.1**: Supabase light and dark, a reduced-motion overlay, the WinForms emitter, probe packs that
   prove the axes; Xadd-in as the first consumer with no new visible switch; ScrapeX later.

**Recommendation: option F2 (packs as build-time data), staged as v0.1; F3 (packs delivered at run
time) only on a real need and after the asset manifest carries a content hash; F4 (user-made
colours) not advised; F5 (switching components) never.** It is the wrong approach if the owner
keeps R-74 and R-85 as they are, if no product will ever offer a choice, or if "a different system"
is expected to change components rather than their look (section 15.3).

## 2. Owner's prior rulings R-74 and R-85, addressed

The owner asked that this history be put to him as a decision, "don't overturn or keep it
silently" (memory/oxygen-design-hub.md:15). This section does that before any design is shown,
because the flexible design is exactly the thing those rulings removed.

### 2.1 What they decided, in his words

| Ruling | What it decided | Why, as recorded | Status today |
|---|---|---|---|
| R-74 (2026-08-28), GENERAL, «واى تعارض معاها يلغى» | (1) The Supabase design system is THE design system, complete «كاملة بكل جوانبه وفروعه», not an option; (2) the only thing a user chooses is COLOUR, among `supabase`, `whatsapp`, `github`, `device`; (3) colour themes «لا تعبر عن brand» and must not change the design system (ScrapeX/docs/archive/RULINGS.md:2952-2963). His words: «whatsapp, github الوان theme يمكن اختيارها بواسطة المستخدم فتعدل على الالوان فقط لا تعدل على design system» (:2939-2946) | Measured on R-73's engine: `supabase` received 9 of 9 design properties and the other three choices received none, falling back to the old 9px radius, 14px body and Segoe UI (:2965-2981) | Part 1 stands through #1040; parts 2-4 superseded by R-85; its guard "a palette entry may contain nothing but colour" is live (ScrapeX/docs/DESIGN-SYSTEM.md:39-40; ScrapeX/tests/test_a_palette_may_change_nothing_but_colour.py:48-63) |
| R-85 (2026-08-31), GENERAL, «عدل اى قرار يتعارض مع هذا النظام» | Supabase EXACTLY, and `supabase` the only colour choice: «احذف الثلاثة وابق supabase وحده» (ScrapeX/docs/archive/RULINGS.md:3766-3770, :3790-3794); scope «القيم فقط، والعربية استثناء» (:3868) | Cost measured before building: 134 palette cells, 120 registry lines and 20 device declarations removed, with no stored-preference migration because unknown ids already fall back to the default (:3802-3810); test matrix 168 executions over 8 states down to 21 over 2 (:3810) | Corrected by #1040 (values AND components; the Arabic exemption became a gap), but "There is one colour choice" still stands (ScrapeX/docs/DESIGN-SYSTEM.md:5-8, :35-38) |

### 2.2 Where this proposal collides with them (stated plainly)

1. **It reverses R-85's single choice, as a capability.** Oxygen holds N complete systems and N
   colour palettes, and any product may offer them. R-85 deleted exactly that.
2. **It goes past R-74, not back to it.** A user-selectable SYSTEM is the second axis R-73 built and
   R-74 cancelled the same day (ScrapeX/docs/archive/RULINGS.md:2862-2875). R-74 part 1 ("Supabase is the design system,
   not an option") cannot stand unchanged in any product that offers a second system.
3. **It needs #1040 rule 3 re-scoped.** "Carbon, Material 3, Polaris, Atlassian, GOV.UK and Office
   cannot govern anything Supabase covers" (ScrapeX/docs/DESIGN-SYSTEM-SOURCES.md:260) bars every
   second system by its own wording, unless it reads "while Supabase is the active system"
   (facts-precedents V4).
4. **It needs R-59 decision 5 superseded for the design layer**: "Shared inside ScrapeX is not a
   global mbiX contract" (ScrapeX/docs/archive/RULINGS.md:2438-2439; facts-precedents V6). He already pointed that way:
   «حاليا لا تتبع النظام ولكن سنعممه» (https://github.com/muhammadbayoumi/ScrapeX/issues/1040#issuecomment-5810579879).

### 2.3 What this proposal keeps from them, as code and not as prose

| Kept | How it is enforced in Oxygen |
|---|---|
| R-74's protection: a colour choice never moves the design system | One level down, unchanged: the PALETTE axis may change the colour family only. It becomes data (`contract/families.json`) and a test that runs a probe palette carrying a non-colour key and asserts it is refused, the technique of ScrapeX/extension/tests/appearance-applies-only-colour.test.mjs:1-80 |
| R-74's lesson: no partial system | A system is admitted only if EVERY resolution defines EVERY role, with no fallback to another system's values (completeness gate, section 11). This is precisely what R-73's axis lacked |
| R-85's mechanics: removing a choice needs no migration | Stable ids, aliases for retired ids, unknown id falls back to the default (ScrapeX/design/appearance.js:56-61, :143-146) become Oxygen's runtime contract on every platform (section 6.5) |
| R-85's cost lesson: every choice multiplies the matrix (168 against 21) | Every pack carries its own proof, the gate runs per resolution, departures are ruled per resolution and never inherited, and no product shows a switch until it offers two complete options (facts-precedents X4) |
| R-85's "Supabase exactly" | While Supabase is active its values are exact: derived from the pin by a tool, never typed. Every owner change is a mandate in its own layer, counted by a test, so "how far from exact" is a number, not an opinion (section 10.3) |
| #740: no selectable system wears another company's mark | Labels are product copy; a pack manifest carries only a neutral fallback, and the credit stays in each NOTICE (https://github.com/muhammadbayoumi/ScrapeX/issues/740#issuecomment-5798380742) |

### 2.4 What v0.1 changes in ScrapeX: nothing

v0.1 holds one system (Supabase), two themes (light, dark) and zero palettes; Xadd-in is the only
consumer, and ScrapeX joins later in its own session (facts-distribution 5.1, phase 1). R-74 and
R-85 stay binding in ScrapeX until the owner rules there. The capability exists in Oxygen; no
product offers a second option until he decides it for that product.

### 2.5 The decision he is asked to make

| Reading | What it means | Consequence for this proposal |
|---|---|---|
| (a) Keep R-74 and R-85 as they are | Colours only, one choice | The system axis is dead weight: choose option F1 in section 13 and stop there |
| **(b) Two axes, both guarded (recommended)** | R-74's guard stays for palettes inside a system; a separate SYSTEM axis whose entries must be complete; R-85's "one choice" becomes "each product offers N complete, proven options, Supabase is the default and owns the role vocabulary"; #1040's bar re-scoped to the active system and to each product | This proposal as written |
| (c) Retire R-74's guard | Any pack may change anything | Rejected: it reopens the R-73 failure with nothing to stop it |

The honest risk of (b): R-73 became R-74 in ONE DAY because a multi-system axis left 3 of 4
choices on stale values. Reading (b) reopens that door. Two things keep it shut, and both must
exist before any second system is offered: the completeness gate, and "no switch with fewer than
two complete options".

## 3. Repository structure

The principle that shapes the tree: **data moves freely, vocabulary moves with releases,
behaviour moves with code.** A pack (values) can be added or removed as a folder; a role
(vocabulary) changes the public API and the generated names; an engine (behaviour) lives in code
and changes with a product release. Each folder holds one of the three, never two.

```
Oxygen/
  README.md                 the model in one page: roles, packs, axes; how a project reads Oxygen
  CHANGELOG.md              Keep a Changelog 1.1.0, an Unreleased section on top
  VERSION                   one line, e.g. 0.1.0; read by every tool, test and generated stamp
  contract/                 VOCABULARY: what components may ask for (product-neutral)
    roles.json              the closed role list: id, family, $type, description, optional declared default
    families.json           each family and the axes allowed to change it, with the reason per family
    pairs.json              contrast pairs: foreground role, backdrop roles, kind, WCAG floor
    axes.json               the axes (system, theme, palette), the overlays, the precedence of signals
    gaps.json               Oxygen-wide gaps (contrast floor, reduced motion, forced colours) with sources
    schemas/                JSON Schemas: pack manifest, product declaration, preference record, resolved pack
    fixtures/               shared fixtures every engine runs: preference normaliser, contrast ratios
  packs/                    DATA: one folder per pack; adding or removing a look is a folder change
    systems/supabase/       the governing system (v0.1)
      pack.json             manifest: id, status, themes, follow map, licences, pin, neutral label
      NOTICE.txt            pin, files read, every licence that may govern, statement of changes, brand boundary
      upstream/             raw declarations read at the pin (reader output, committed; CI re-derives offline)
      tokens/               DTCG 2025.10 files of literal values: base + one per theme (derive output, --check)
      gaps.json             what Supabase is silent on, filled by a named source
      mandates.json         the owner's deliberate departures from Supabase's values
      departures.json       contrast pairs below the floor, per resolution, with the owner's ruling
    palettes/               colour-only variants (R-74's shape); EMPTY in v0.1
    overlays/               platform-driven transforms with small allowlists (v0.1: reduced-motion)
  platforms/                HOW a platform consumes packs (one folder per platform)
    winforms/               emitter, native-boundary.json, signals.json (host -> theme), gaps.json (v0.1)
    web/                    emitter, head script, engine core (arrives with ScrapeX)
  patterns/                 native-first translations per component kind, with sources (grows from projects)
  tools/                    oxygen.py (read, derive, build, check, diff), colour.py, contrast.py,
                            break_guards.py, bootstrap/fetch_oxygen.py
  tests/                    the gates of section 11, plus fixtures/packs/ (probe packs, never shipped)
  templates/                product declaration, pull request template, oxygen-feedback issue form
  ops/consumers.json        the release bot's list of consumers (phase 2; the only file allowed to name products)
```

| Folder | Holds | Changed by | Governing source | Guarded by |
|---|---|---|---|---|
| `contract/` | role names, families, axes, pairs, schemas | a contract pull request (MINOR or MAJOR) | Supabase's semantic names where Supabase names the role; the owner for gap roles | schema, naming and completeness tests |
| `packs/systems/<id>/` | one complete design system | its reader and derive tools at a new pin; a mandate | that system's upstream at its pin | golden, provenance, completeness and contrast tests |
| `packs/palettes/<id>/` | colour overrides on named systems | a pack pull request | its stated source (a mandate, or the system's own inputs) | the colour-only guard (R-74), contrast |
| `packs/overlays/<id>/` | reduced motion; contrast-more (web, later) | a pack pull request | WCAG 2.2 and the platform setting | allowlist and monotonic tests |
| `platforms/<p>/` | emitter, what native controls let a pack change, host signals, platform gaps | a platform pull request | the platform's own documentation | snapshot and boundary tests |
| `patterns/` | per component kind: the native control, the roles it reads, the source | a project session, in the loop of section 9 | Supabase or the named gap source | source and licence fields present |
| `tools/`, `tests/` | the build and the gates | any pull request | — | `tools/break_guards.py` proves each guard can fail |
| `ops/consumers.json` | repository and declaration path per consumer | the owner | — | exempted by name from the "no product names" guard, and only it |

What is deliberately NOT in Oxygen: product copy and labels (they live in each product's copy
layer, as Xadd-in's commands already take their words from `CommandDialogCopy`, facts-runtime
4.2); work in progress, findings and plans (issues, as ScrapeX's rule "A reference is not a record"
already requires, ScrapeX/CLAUDE.md:136-140); and any product's engine code until two products on
one platform share it (section 8.4).

## 4. Token model

### 4.1 Three layers, and the one rule between them

Every system read in this run separates concrete values, named roles, and components that consume
roles (facts-runtime 4.1: Material's reference, system and component tokens; Supabase's inputs and
derived semantics, `supabase/packages/ui/build/css/source/semantic.css:4-7`). Oxygen keeps the same
three layers and one rule: **components read roles, never values and never a pack id.** That rule
is already binding as R-59 decision 4 (ScrapeX/docs/DESIGN-SYSTEM.md:41-43) and as Xadd-in's
"Add-in components must consume semantic roles, not palette identifiers"
(Xadd-in/docs/design-system/MBIXADDIN_GLOBAL_MAPPING.md:45). A switch replaces the values behind
the roles; it never renames a role and never touches a component. That is the only definition of
"switch system" under which native controls survive unchanged (facts-runtime 4.1).

### 4.2 The role contract (`contract/roles.json`)

One closed list. Each entry:

```json
{ "id": "color.muted-foreground", "family": "color", "$type": "color",
  "description": "2nd text tier: menu body, read-only text",
  "since": "0.1.0" }
```

- **Names.** A role takes Supabase's semantic name wherever Supabase names the role
  (`color.background`, `color.muted-foreground`, `color.ring`, `color.brand.400`, `radius.md`,
  `type.size.sm`, `control.height.small`, `motion.duration.200`). The governing system then maps
  onto the contract one to one, with no translation layer to maintain, and a search for a role
  lands on its Supabase source. A role Supabase does not name is a gap role: it gets an Oxygen
  name and an entry in `contract/gaps.json` with its source, licence and reason.
- **Families** group roles that change for the same reason: `color`, `shadow`, `radius`,
  `type.family`, `type.size`, `type.weight`, `space`, `control.height`, `border.width`,
  `focus.geometry`, `motion.duration`, `motion.easing`, `icon.set`. `contract/families.json` says
  which axes may change each family and why (section 4.4). The DRY test for a family: it merges
  only roles that would change for the same reason.
- **A declared default** lets a role be added without editing every existing system. Example:
  `{"id": "color.border-focus", "default": "{color.ring}"}`. The default is an alias to a role OF THE
  SAME RESOLUTION, so a system that does not define the new role gets its own ring colour, never
  another system's value. The completeness report lists every role met by a default, per system,
  so the owner sees it. A declared default is visible; an implicit inheritance (R-73's failure) is
  impossible because the resolver never reads across systems.
- **What is not a role.** Supabase's inputs (`--hue`, `--chroma`, `--surface`, ...) feed the derive
  step and stay inside the system pack; no component reads them. Words are never roles
  (facts-runtime 4.2: "Never switched by a theme"). Component anatomy and behaviour are never roles
  (facts-runtime 4.3).
- **v0.1's list is exactly what Xadd-in consumes**: the members of the design reference's lookup
  table (`out/design-reference-drafts/XADDIN-DESIGN-REFERENCE.md:1594-1622`), no speculative role.
  The list lives once, in `roles.json`; this document does not restate its count
  (facts-precedents X11).

### 4.3 How a design system maps onto the roles

| Case | Mapping | Where it is recorded |
|---|---|---|
| Supabase (governing) | Identity on names. Values: the 34 OKLCH formulas of `supabase/packages/ui/build/css/source/semantic.css:144-266` ported once, cited line by line, evaluated per theme from the inputs of each theme file; the stepped brand, warning and destructive scales taken as published HSL literals (`supabase/packages/ui/build/css/themes/light.css:28-59`, `supabase/packages/ui/build/css/themes/dark.css:15-43`) | `packs/systems/supabase/upstream/` (raw), `tokens/` (literal values with provenance) |
| Another system X | `map.json`: for every contract role, one of (i) X's token path at X's pin, (ii) a composition of X's tokens computed by a cited derive step, (iii) a gap fill with source, licence as read, and reason. An unmapped role is red | `packs/systems/X/map.json`, `gaps.json`, `NOTICE.txt` |
| A hybrid | Per FAMILY, exactly one source system: `"compose": {"color": "supabase", "radius": "X", "type.size": "X"}`. One governing source per part, by construction; every source's NOTICE travels with the hybrid | `packs/systems/<hybrid>/pack.json` |

A second system is never "another value file": Material's colour guide has 23 roles and no
warning, success or info role, against Supabase's 34 derived roles (facts-runtime 4.1). The
mapping is where that difference is resolved, once, with sources.

### 4.4 Axes, overlays, and what each may change

| Axis or overlay | Values | May change (families) | Chosen by |
|---|---|---|---|
| `system` | ids of complete system packs (v0.1: `supabase`) | every family the platform treats as a token | the user, where the product offers two or more |
| `theme` | `follow`, or a theme id the active system declares (Supabase: `light`, `dark`, later `classic-dark`) | `color`, `shadow` (Supabase's Dialog is shadow-md in light and shadow-xs in dark, `supabase/packages/ui/src/components/shadcn/ui/dialog.tsx:67`, facts in XADDIN-DESIGN-REFERENCE.md:333) | the host by default; the user where offered |
| `palette` | `null`, or a palette id that declares the active system | `color` only: R-74's guard, unchanged | the user, where the product offers two or more |
| `reduced-motion` overlay | on, off | `motion.duration` only (each motion role carries its reduced value) | the platform setting, never a product choice |
| `contrast-more` overlay (web, later) | on, off | `color` only, and only toward more contrast | the platform setting |
| forced colours / Windows contrast theme | — | not a pack: the platform's colours replace every colour role | the platform; it outranks everything |

The brief's "modes" are this proposal's `theme` axis, named with Supabase's own word: its picker
lists themes (`supabase/packages/ui/src/components/ThemeProvider/singleThemes.ts:6-11`) and selects
them with `data-theme` (facts-runtime 0). A "mode" word would collide with ScrapeX's stored `mode`,
which means device or manual (ScrapeX/design/appearance.js:151-152).

Every theme declares its `scheme`, `light` or `dark`, read from the upstream itself: each Supabase
theme file sets `--helpers-os-appearance: Light` or `Dark` (facts-standards 3.2). The scheme is what
native levers receive (CSS `color-scheme`, the DWM dark title bar) and what `follow` matches.

### 4.5 Resolution: from packs to one flat set of values

1. **Enumerate valid combinations from the manifests.** A palette declares the systems and themes it
   applies to; a theme belongs to one system. DTCG modifiers cannot say "palette P exists only for
   system S", because "a modifier MUST NOT reference any other modifier" (facts-standards 1.6, and
   the open question in issue #381 there). So the manifests are the registry, and the build
   enumerates only valid combinations.
2. **Merge in a fixed order**: system base, then theme, then palette, then the system's mandates,
   then overlays. The last value wins, as in the DTCG resolver ("the last occurrence of a token in
   the array produces the final value", facts-standards 1.6).
3. **Resolve aliases last**, as the resolver requires ("Aliases MUST NOT be resolved until this
   step"), with cycle detection.
4. **Check the allowlists** of section 4.4 before merging: a palette value outside `color` is refused,
   not merged.
5. **Write one resolved pack per combination**, and gate it (section 11).

### 4.6 The resolved pack: the unit every runtime loads

```json
{ "oxygen": "0.1.0", "id": "supabase.dark", "system": "supabase", "theme": "dark",
  "palette": null, "scheme": "dark",
  "roles": { "color.background": "#131413", "color.foreground": "#edefee",
             "color.muted": "#edefee08", "radius.md": 6, "type.size.sm": 13,
             "motion.duration.200": 200, "...": "..." },
  "reduced": { "motion.duration.200": 0 },
  "provenance": { "supabase": "86c813ec03e340ffbe4aeb97cd0c5bee7a0ead94" },
  "proof": { "complete": true, "pairs": 72, "departures": ["N2", "N3"] },
  "sha256": "<of the canonical roles object>" }
```

Values are literal: sRGB hex with alpha as a fourth byte where the role is translucent (the design
reference stores `--muted` as `#edefee08` in dark, XADDIN-DESIGN-REFERENCE.md:195), dimensions in CSS
px (WinForms converts: pt = px x 0.75, layout px through `Scale()`, XADDIN-DESIGN-REFERENCE.md:262),
durations in ms. A runtime needs no formula engine, no DTCG parser and no network: it reads a flat
map. That is what makes a pack swappable on platforms that cannot evaluate CSS (facts-standards 3.6).
Values above are the design reference's computed ones (XADDIN-DESIGN-REFERENCE.md:191-200); the
`proof` numbers are illustrative.

### 4.7 Who changes what

| The owner wants to | He edits | Release kind |
|---|---|---|
| change a colour everywhere, on purpose | a mandate row in `packs/systems/supabase/mandates.json` (request, reason, source, scope, issue), never the derived file | MINOR |
| follow Supabase to a new commit | the pin line in the NOTICE; the reader and derive tools rewrite `upstream/` and `tokens/`; the diff shows every moved value | MINOR (PATCH if only a mistyped value is restored) |
| offer users a new colour variant | a new folder under `packs/palettes/` | MINOR |
| offer users a different system | a new folder under `packs/systems/`, with its pin, NOTICE, map, gaps and departures | MINOR |
| give one product a different default look | one line in that product's declaration | none in Oxygen |
| remove a look | `status: deprecated` (MINOR), then `retired` with an alias (MAJOR) | MINOR, then MAJOR |
| add a role components can read | `contract/roles.json`, with a declared default if existing systems should not all be edited | MINOR |

## 5. Packs: palettes, themes, whole-system packs

A pack is a folder: a manifest, DTCG token files, its sources. The registry is the set of folders
the build finds, so adding a look is adding a folder and removing one is a status change. No code
lists the packs: products receive a generated index (section 6.1), the way ScrapeX's picker tiles
are generated from its registry (ScrapeX/design/appearance.js:253-302).

### 5.1 System pack

```json
{ "kind": "system", "id": "supabase", "status": "stable",
  "label": { "key": "appearance.system.supabase", "fallback": "Default" },
  "themes": { "light": { "scheme": "light", "tokens": "tokens/light.tokens.json" },
              "dark":  { "scheme": "dark",  "tokens": "tokens/dark.tokens.json" } },
  "base": "tokens/base.tokens.json",
  "follow": { "light": "light", "dark": "dark" },
  "upstream": { "repo": "supabase/supabase",
                "commit": "86c813ec03e340ffbe4aeb97cd0c5bee7a0ead94",
                "licences": ["Apache-2.0", "MIT"], "notice": "NOTICE.txt" } }
```

- Both licences are named because which one governs is ambiguous: the repository root is
  Apache-2.0 while `packages/ui` and `packages/config` declare MIT (ScrapeX/design/supabase.NOTICE.txt:71-84).
  Never guessed, never reduced to one.
- The commit is read from the NOTICE by every tool, never typed twice (ScrapeX/tools/read_supabase_tokens.py:129-134).
- `follow` says which theme answers a host's light or dark. Classic dark is absent from v0.1 on
  purpose (section 12); when it comes it is explicit-only, as in Supabase's own picker.
- The label is a neutral fallback only. #740 renamed the tile "ScrapeX" because Apache-2.0 §6
  grants no trade-name use; the real label comes from each product's copy layer.

### 5.2 Palette pack: two kinds

| Kind | What it holds | Example | Why it exists |
|---|---|---|---|
| Literal | colour role overrides, nothing else | `{"color.primary": "#...", "color.ring": "#...8c", ...}` | the R-74 shape; works for any system |
| Parametric | INPUT overrides for a system whose colours are formulas, re-derived by that system's derive step | `{"applies": "supabase", "inputs": {"primary-hue": 250}}` plus the stepped brand scale it needs | Supabase's own model: "Themes override the small set of inputs below; every semantic color is then derived from them" (`supabase/packages/ui/build/css/source/semantic.css:4-7`), and its stated reason for variables, "We could offer custom or additional themes in future" (`supabase/apps/design-system/content/docs/theming.mdx:26-30`). One or two numbers give a complete, coherent palette |

Two known traps the gate exists for, both measured already:
- The stepped brand, warning and destructive scales are per-theme literals, not formulas
  (facts-standards 3.1). A parametric palette that moves the hue must also supply its stepped scale,
  or the steps stay green while the primary turns blue. The completeness test cannot see that
  (every role is present); the manifest must declare which literal scales it replaces, and a test
  refuses a hue override with no scale override.
- R-79 measured that Supabase's OKLCH on-colour step picks the wrong ink for saturated blues
  (ScrapeX/docs/archive/RULINGS.md:3313-3317, facts-precedents 1.7). The contrast gate catches it per
  resolution; it is why a parametric palette is never admitted on arithmetic alone.

### 5.3 Overlay pack

Platform-driven, never offered as a choice. v0.1 has one: `reduced-motion`, which sets every motion
duration to its declared reduced value. Its source is a gap: Supabase's docs never mention reduced
motion and no Supabase overlay checks it (XADDIN-DESIGN-REFERENCE.md:600-602), so WCAG 2.2 SC 2.3.3
and the platform setting govern (facts-runtime 5.3). The product decides how its motions obey
(Xadd-in's DC-M2 is still open); Oxygen only guarantees every motion role HAS a reduced value.

### 5.4 Lifecycle of a pack

| Status | Offered to new users | Loads for users who chose it | Test matrix | Release |
|---|---|---|---|---|
| `fixture` (in `tests/fixtures/packs/`) | never | never | yes: proves the machinery | none |
| `stable` | yes, where a product declares it | yes | yes | adding: MINOR |
| `deprecated` (with `replacement`, `removal`) | no | yes, with a notice | yes | MINOR (SemVer: a deprecation is MINOR, facts-distribution 3.1) |
| `retired` | no | no: the id becomes an alias to its replacement | no | MAJOR |

Retiring is migration-free because a stored id is a hint, never a contract: an alias or an unknown
id resolves to a valid choice (ScrapeX/design/appearance.js:53-61, :143-146; R-85 needed no
migration to delete three palettes, ScrapeX/docs/archive/RULINGS.md:3802-3810). When a user's look is retired, the
product says so once and offers the one control that switches, following the owner's rule that
every problem card carries the control that fixes it (memory/automate-the-obvious.md:13).

### 5.5 Every pack is proven accessible, per resolution

- The floor is WCAG 2.2 AA, a gap source because Supabase states no contrast target
  (facts-runtime 5.1): text 4.5:1, large text 3:1, non-text and focus 3:1 (SC 1.4.3, 1.4.11).
- A pair below the floor passes only as a recorded departure for that exact resolution
  (system, theme, palette, pair) at its measured ratio, with the owner's ruling. Supabase needs
  them today: its light focus ring is 1.47:1 and its control boundaries are under 3:1
  (facts-runtime 5.2; XADDIN-DESIGN-REFERENCE.md:1784-1792).
- A departure is never inherited: a new palette on Supabase light does not inherit Supabase light's
  departures, and a new system inherits none (facts-runtime 5.2).
- A departure whose measured value changes, worse or better, fails until it is re-ruled: a stale
  record is a wrong record. ScrapeX keeps such floors "at the measured value" for the same reason
  (ScrapeX/tests/test_panel_dom.py:1504-1530).
- A pack delivered at run time (phase 3) admits NO departures: it must meet the floor outright,
  because no ruling can travel with a file nobody reviewed in a product release (section 6.6).
- Each pair records its kind with the reason: text, large text, non-text, focus, or decorative.
  A decorative separator is outside SC 1.4.11 (the design reference notes that a hairline "owes 3:1
  only where it alone marks a boundary", XADDIN-DESIGN-REFERENCE.md:1788), so it is measured and
  reported, never asserted. Because that label could hide a failure, every decorative pair is a
  reviewed row, and a change of kind shows in the pull request's Matrix impact.

## 6. The user-visible switch, per product

### 6.1 What the user sees

One "Appearance" setting with up to three controls, each drawn ONLY when it has two or more
options (facts-precedents X4: ScrapeX's "Colour style picker with one option", #1571):

| Control | Options | Drawn when |
|---|---|---|
| Style (`system`) | tiles of the offered systems, swatches read from each resolved pack, never retyped (the #740 tile test, ScrapeX/tests/test_a_palette_may_change_nothing_but_colour.py:211-241) | the product offers two or more complete systems |
| Theme (`theme`) | Follow (host), then each explicit theme of the active system the product offers | the product offers an explicit theme beside Follow |
| Colour (`palette`) | None, then the palettes that apply to the active system and theme | two or more apply |

Never on this screen: contrast themes and reduced motion. They belong to the operating system and
outrank every choice (section 6.2). The word for Follow is product copy: "Follow Office" in Xadd-in;
on the web Supabase says "System" where ScrapeX says "Device" (#1571), a word to settle once for all
products (facts-precedents V11).

Every product receives a generated `index.json` with exactly what its declaration offers: systems,
themes, palettes, default, aliases for retired ids, and each resolution's file and SHA-256. The
picker and the normaliser read the index; no product code names a pack.

### 6.2 Precedence of signals (one written order, `contract/axes.json`)

1. **The platform's contrast override.** A Windows contrast theme (`SystemInformation.HighContrast`)
   or the web's `forced-colors`: the platform's colours replace every colour role; no pack applies.
   On Xadd-in that is D8's SystemColors palette, still a decision candidate
   (XADDIN-DESIGN-REFERENCE.md:2162-2174).
2. **The user's stored choice**, normalised against the product's index (section 6.5).
3. **Follow.** The host gives `light` or `dark`; the active system's `follow` map picks the theme.
   Xadd-in reads Office's theme: Colorful (0) and White (5) light, Dark Gray (3) and Black (4) dark,
   per a Microsoft employee's answer on Microsoft Q&A, not product documentation; Office JS's
   `isDarkTheme` counts Black and Dark Gray as dark (facts-runtime 1.4). A missing or unknown value
   means "not known": fall back to Windows' app mode, then light. The web reads `prefers-color-scheme`.
4. **The product's declared default.**
5. **Oxygen's default**: `supabase`, `follow`, no palette.

Overlays apply last: `reduced-motion` when Windows' `SPI_GETCLIENTAREAANIMATION` reports animations
off, or the web's `prefers-reduced-motion` matches (facts-runtime 5.3).

### 6.3 What a switch may change, per platform

| Family | Web | WinForms, owner-drawn | WinForms, native controls | Mobile |
|---|---|---|---|---|
| `color` | live | live: painters read the current instance in `OnPaint` | live for `BackColor`/`ForeColor`, which are ambient; `FlatStyle.System` buttons (8 such assignments in Xadd-in, facts-runtime 1.3), scroll bars and title bars stay Windows' | live |
| `shadow` | live | Supabase's elevation is lightness steps, already in `color`; DWM draws window shadows | Windows' | live |
| `radius` | live | live: `RoundRect` takes the radius (Xadd-in/mbiXaddin/Infrastructure/UI/DialogTheme.cs:140-150) | none: Windows draws native corners | live |
| `motion.*` | live | live once the fade reads its timing from the theme (Xadd-in/mbiXaddin/Infrastructure/UI/FluentDialog.cs:102-107) | Windows' animations | live |
| `type.size`, `type.weight`, `space`, `control.height` | live, content reflows | next open of the surface: layout runs through `Scale()` at construction (Xadd-in/mbiXaddin/Infrastructure/UI/DialogTheme.cs:35-43), and fixed boxes clip ('Discard changes' needs 91 px in an 84 px button, XADDIN-DESIGN-REFERENCE.md §4) | next open | next open or relayout |
| `type.family` | live if the face is loaded | **frozen on Xadd-in**: static Segoe UI is decided (D9), and a private face would load into EXCEL.EXE (facts-runtime 4.2) | frozen | per app |
| `icon.set` | a per-system glyph manifest with a coverage test | the same | Office's own ribbon images | the same |

Never changed by any switch, on any platform: words; component anatomy and behaviour (button
order, dismissal rules, focus order); layout structure; third-party brand values pinned outside
every axis (the Google sign-in colours, ScrapeX/design/tokens.css:524-536); the platform's
accessibility overrides. In Xadd-in the honest summary is facts-runtime 4.3's: switching to system
X gives "X's look, not X". The partly dark add-in (dark dialogs, light native buttons and scroll
bars) is a known cost of native-first, named to the owner rather than hidden (facts-runtime 1.3).

A product may narrow this further, as data: its declaration lists `frozen` families (Xadd-in:
`type.family`), and `platforms/winforms/native-boundary.json` gives each family's apply timing
(`live` or `next-open`), with the Microsoft page behind each lever.

### 6.4 The platform adapters

**WinForms (Xadd-in, v0.1).** The minimum mechanism, each step from facts-runtime 1.2:
1. `ThemeEngine.Current`: an immutable `ThemeColors` + `DesignMetrics` built from one resolved pack,
   and a `ThemeChanged` event. Today's `static readonly` colours cannot switch by construction
   (Xadd-in/mbiXaddin/Infrastructure/UI/DialogTheme.cs:50-120; a static readonly field is assigned only in the static constructor,
   facts-runtime 1.1), so this instance is the precondition of every option, D7 included.
2. Resolve, build and validate the new instance, THEN swap: a failure leaves the old theme painting.
3. Native controls: set `BackColor`, `ForeColor` and `Font` on each host; re-apply a per-control role
   map to children whose designer code set their own colours.
4. Owner-drawn surfaces: invalidate each open host.
5. Fonts: hand each control a new `Font` and dispose the old; never call a font factory in `OnPaint`
   (Xadd-in/mbiXaddin/Infrastructure/UI/DialogTheme.cs:80-83; the Log Viewer's undisposed fonts, fact F-128).
6. The IE inspector: rebuild its CSS from `Current` and re-set `DocumentText` (Xadd-in/mbiXaddin/UI/TaskPane/Views/EtlInspectorView.cs:462),
   with the `Lazy<string>` cache (Xadd-in/mbiXaddin/UI/TaskPane/EtlStyles.cs:49-52) keyed by resolution id. That engine takes no CSS
   variables (Xadd-in/mbiXaddin/UI/TaskPane/EtlStyles.cs:24), which is one reason resolved packs carry literals.
7. The one standard window's title bar: `DWMWA_USE_IMMERSIVE_DARK_MODE`, best effort (Windows 11
   build 22000 and later).
8. When: on dialog open and pane activation (D7, no event needed); at once for the user's explicit
   choice; a contrast-theme change through `SystemEvents.UserPreferenceChanged`, attached in
   `ThisAddIn_Startup` and detached in `ThisAddIn_Shutdown` ("you must detach your event handlers ...
   or memory leaks will result", facts-runtime 1.4). All on Excel's UI thread.

Values arrive as generated, committed files (section 8): role names in `OxygenRoles.g.cs`, values in
embedded `packs/*.json`, read with Newtonsoft.Json 13.0.4, which the add-in already ships
(Xadd-in/mbiXaddin/packages.config:8; MIT per the GitHub API, facts-runtime 8). Json.NET Schema is
AGPL-3.0 or commercial and must not ship (facts-runtime 1.1): the add-in validates a pack in code
against its compiled role list, which is shorter anyway.

**Web (ScrapeX, later, in its own session).** One generated block per offered resolution, selected by
`data-system`, `data-theme` and `data-palette` on `<html>`, with `color-scheme` from the resolution's
scheme so native scroll bars and form controls follow (facts-runtime 2.1). The dark-twice problem
(ScrapeX/design/tokens.css:638-642) disappears from the SOURCE either way: a head script that always
writes a resolved `data-theme`, or generated device blocks (facts-runtime 2.1, options a and c); that
session chooses. The script runs first in `<head>`, as ScrapeX's web UI already does
(ScrapeX/scrapex/webui/templates/base.html:9-14), and transitions are off during a switch
(ScrapeX/tests/test_panel_dom.py:1612-1613). The engine is ScrapeX's `appearance.js` generalised: its
registry comes from the index instead of a literal `Map`.

**Mobile (when the first app exists).** .NET MAUI: one `ResourceDictionary` per resolution "using
identical key values", consumed by `DynamicResource`; Flutter: a `ThemeExtension` per resolution
(facts-runtime 3). Each is one more emitter over the same resolved packs.

### 6.5 Persisting the choice

**One record, one schema** (`contract/schemas/preference.schema.json`), extending facts-runtime 1.5's
shape with the palette axis:

```json
{ "version": 1, "system": "supabase", "theme": "follow", "palette": null, "updatedAt": 0 }
```

**One normaliser rule set**, written once as fixtures (`contract/fixtures/preference.json`: input,
product index, expected output) that every engine's tests run:
- not an object, or unreadable: the product default;
- a newer `version`: read the fields this engine knows;
- `system`: offered, kept; retired, its alias; anything else, the product default;
- `theme`: `follow`, or an offered theme of the resolved system, kept; a theme of ANOTHER system, the
  resolved system's theme with the same scheme (a user who chose Dark keeps dark after a style
  switch); anything else, `follow`;
- `palette`: offered for the resolved system and theme, kept; retired, its alias; otherwise `null`;
- `updatedAt`: a finite number of at least 0, else 0;
- always against the PRODUCT's index, never Oxygen's full registry: Xadd-in does not offer classic
  dark even after Oxygen holds it.

Why fixtures and not prose: ScrapeX's server still requires `deviceColors`, which its client stopped
sending at R-85, so a real save is refused with HTTP 400 while the tests, which add the key by hand,
stay green (facts-precedents 1.6, defect 1). A shared payload file is what every surface's test sends.

**Storage.** Xadd-in: "Follow Office" needs no storage at all; an override is a small JSON file under
`Paths.RoamingRoot` (Xadd-in/mbiXaddin/Core/Paths.cs:28-34), outside ClickOnce's version-isolated data
directory, while `user.config`'s migration for a VSTO add-in is unverified (facts-runtime 1.5). Web:
`localStorage` inside try/catch with a versioned key, last writer wins on `updatedAt`, cross-tab
`storage` events, engine sync (ScrapeX/design/appearance.js:19-20, :175-193, :350-437, :480-485).
One preference shared across all products needs a store no product has (facts-precedents open
question 3): out of scope.

### 6.6 Packs delivered at run time (phase 3, only on a real need)

The far end of flexibility: a new palette or system reaches users without a product release.

- **Channel.** Xadd-in already has one: "a JSON manifest naming the files", fetched and "checking at
  startup that what is installed matches what is published", and "This channel is delivery only.
  Whatever reads a downloaded file is a separate feature" (Xadd-in/mbiXaddin/Core/Assets/Assets.cs:5-29),
  published to the public mbiX-hub repository (Xadd-in/.github/workflows/publish-data-assets.yml:3-4).
  A delivered pack is public; values are already public through ScrapeX.
- **Preconditions.** A content hash in the asset manifest first (`AssetService.cs` has no hash or
  size check today, facts-runtime 1.1). The embedded packs remain the always-valid baseline (C4).
- **The load-time gate**, compiled into the product: shape checked in code against the compiled role
  list, completeness, types, and contrast at the strict floor with no departures. Its contrast code
  is a second implementation of WCAG's formula, held equal to Oxygen's by
  `contract/fixtures/contrast.json`.
- **The limit, stated.** A delivered pack can add VALUES over roles the product already compiles. A
  new ROLE needs a product release, because roles are compiled names.
- **Failure.** An invalid file is ignored, logged once and never offered; the embedded theme paints
  (facts-runtime 1.6).

## 7. Formats and tools (with licences)

### 7.1 What each format and tool does in Oxygen

| Piece | Role in Oxygen | Version and status | Licence, as published |
|---|---|---|---|
| DTCG Format + Color modules | the format of every token file in `packs/` (`$value`, `$type`, `$deprecated`, `$extensions`; colours as `oklch` objects with a `hex` fallback) | 2025.10, "Final Community Group Report", "not a W3C Standard nor ... on the W3C Standards Track", "considered stable" (https://www.w3.org/community/reports/design-tokens/CG-FINAL-format-20251028/; facts-standards 1.1) | W3C Community Final Specification Agreement; "can be freely implemented ... without licensing barriers" (https://www.designtokens.org/faq/) |
| DTCG Resolver module | an EXPORT, generated per system for other tools (phase 2); not the source of truth, because modifiers cannot express per-system palettes (section 4.5) | 2025.10, same status (https://www.w3.org/community/reports/design-tokens/CG-FINAL-resolver-20251028/); use `"version": "2025.10"`, as the official schema requires (facts-standards 1.6) | same |
| DTCG official JSON Schemas | CI validation of every token file | https://www.designtokens.org/schemas/2025.10/format.json and `.../resolver.json`, JSON Schema draft-07 (facts-standards 1.6) | the DTCG repository's licence is custom (`NOASSERTION`, facts-standards 2.0) and unread: until it is read, CI downloads the schemas and pins their SHA-256 instead of vendoring a copy |
| Oxygen's own JSON Schemas | manifests, declarations, preference record, resolved packs | Oxygen's, versioned with Oxygen | Oxygen's |
| Python | the build: read, derive, resolve, emit, gate | 3.14 (installed: 3.14.10, verified 2026-11-30; ScrapeX pins 3.14 in `ScrapeX/.python-version:1`) | PSF licence (unverified here, general knowledge) |
| `jsonschema` (Python) | runs the schemas in CI | 4.26.0; "Full support for Draft 2020-12, Draft 2019-09, Draft 7, Draft 6, Draft 4 and Draft 3" (https://python-jsonschema.readthedocs.io/en/stable/) | MIT: "Copyright (c) 2013 Julian Berman" (https://raw.githubusercontent.com/python-jsonschema/jsonschema/main/COPYING) |
| `pytest` | runs the gates | current | MIT: "Copyright (c) 2004 Holger Krekel and others" (https://raw.githubusercontent.com/pytest-dev/pytest/main/LICENSE) |
| OKLab maths | OKLCH to OKLab to linear sRGB in the derive step, exactly fact B-001's method (clip, gamma-encode, x255, round half up; composites from unrounded channels) | Björn Ottosson, "A perceptual color space for image processing", published 23 Dec 2020 (https://bottosson.github.io/posts/oklab/) | "The code is available in public domain, feel free to use it any way you please"; "It is also available under an MIT licensee [sic] if you for some reason can't or don't want to use public domain software" (same page) |
| CSS Color 4 | the definition browsers evaluate; its §19 sample code cross-checks the port | "W3C Candidate Recommendation Draft, 23 November 2026" (https://www.w3.org/TR/css-color-4/); §19 "This section is not normative" | "W3C Software and Document License" (same page) |
| WCAG 2.2 | the contrast floor and formula | "W3C Recommendation 12 December 2024" (https://www.w3.org/TR/WCAG22/; facts-runtime 5.1) | W3C document licence |
| Newtonsoft.Json | Xadd-in reads embedded packs | 13.0.4, already shipped (Xadd-in/mbiXaddin/packages.config:8) | MIT (GitHub API, `JamesNK/Newtonsoft.Json`, facts-runtime 8) |
| Json.NET Schema | NOT used in any product | — | "GNU Affero General Public License" or commercial (https://raw.githubusercontent.com/JamesNK/Newtonsoft.Json.Schema/master/LICENSE.md, facts-runtime 1.1) |
| Terrazzo | the named alternative generator, and the first choice the day a web or mobile consumer needs outputs Oxygen does not write | 2.11.0 (2026-11-27), implements the resolver (facts-standards 2.2) | MIT: "MIT License Copyright (c) 2021 Drew Powers" (facts-standards 2.0) |
| Style Dictionary | the fallback generator once its resolver ships (issue #1590) | 5.8.0; needs Node.js 22 or later; 2025.10 support partial (facts-standards 2.1) | Apache-2.0 (facts-standards 2.0) |

One known trap in the maths, carried as a test rather than hidden: CSS Color 4 defines its gamut
mapping as "constant-lightness, constant-hue chroma reduction in the OkLCh color space" (§14), while
fact B-001 clips. The only out-of-gamut role found at the pin is an ink slightly outside sRGB
(fact B-028, facts-standards 4.5). Oxygen records which method produced each value; the day a web
consumer joins, a browser read-back of that role (ScrapeX already reads used values in a real
browser, ScrapeX/tests/test_panel_dom.py:1397-1407) settles whether browsers clip or map there.

### 7.2 The generator: the two research files disagree, and this proposal picks Python

facts-standards 4.3 recommends Terrazzo (Node) with Oxygen plugins; facts-runtime 6.1 recommends "a
small generator in the house style (Python, `--check`)". Measured facts decide it here:

1. **Node.js is not installed on the owner's machine** (`Get-Command node` finds nothing,
   2026-11-30), while Python 3.14 is. The contribution loop (section 9) needs every project session
   to run Oxygen's build and gates locally before it opens a pull request; a Node generator adds a
   toolchain to every machine and every session.
2. **The hard parts are Oxygen's own code in every option**: the derive step (Supabase's formulas,
   since DTCG has no expressions, facts-standards 1.5), the C# emitter (no tool emits C# for
   WinForms, facts-standards 2.5) and the contrast gate. The owner's precedents for each are Python:
   ScrapeX's reader with its exact CSS rounding and alpha (ScrapeX/tools/read_supabase_tokens.py:153-216),
   ScrapeX's WCAG maths (ScrapeX/tests/test_panel_dom.py:1247-1257), and the design reference's
   evaluation of the 34 roles, "computed with python -I" (fact B-001).
3. **What Terrazzo would add is the resolver**, which section 4.5 shows Oxygen must wrap with its own
   manifests anyway, and output plugins for CSS, Swift and Compose, which v0.1 does not need.
4. **The Node version trap is real**: Style Dictionary 5 needs Node 22 or later, while ScrapeX's CI
   sets Node 20 (ScrapeX/.github/workflows/ci.yml:107-109).

So: a Python build over DTCG files, validated against DTCG's official schemas, with Terrazzo named
as the switch-over the day a consumer needs its outputs. The source stays tool-neutral (plain DTCG
plus manifests), so that switch costs the emitters only. The risk facts-standards rates for an
own generator ("drift from the spec, no community") is real, and is met by validating every file
against the official schema in CI, plus an optional `tz check` cross-check when Node is present.
Trade-off accepted: Oxygen carries its own alias resolution and merge order, a small amount of code
(a production team reports "Around 180 lines with validation" for a resolver layer, facts-standards 2.1).

### 7.3 Every piece of Oxygen's code, and the reference it follows

The owner's gap rule asks that every piece of code have a reference
(memory/xaddin-design-system-supabase.md:13). Oxygen's own code, piece by piece:

| Code | Follows | Licence of the reference |
|---|---|---|
| Supabase reader (`tools/oxygen.py read`) | ScrapeX/tools/read_supabase_tokens.py and read_supabase_values.py: full-SHA pin only, raw declarations stored, CSS rounding half away from zero, alpha as a fourth byte | the owner's own code |
| Derive step | `supabase/packages/ui/build/css/source/semantic.css:144-266`, line by line; OKLab matrices from Ottosson; CSS Color 4 §19 as a cross-check | Apache-2.0 / MIT (Supabase, both named); public domain or MIT (Ottosson); W3C Software and Document License |
| Resolver (merge order, aliases) | DTCG Resolver 2025.10 §4.1.5.1, §4.1.6 and §6.3 (facts-standards 1.6): ordered sources, last occurrence wins, aliases resolved last | W3C Community Final Specification Agreement |
| Contrast gate | WCAG 2.2 relative luminance and contrast ratio; ScrapeX's `_lowest_ratio` and `_assert_legible` for worst-backdrop reporting (ScrapeX/tests/test_panel_dom.py:1464-1502, :1581-1598) | W3C; the owner's own code |
| Normaliser (reference implementation) | ScrapeX/design/appearance.js:143-165 (resolve or fall back; read every historical shape) | the owner's own code |
| Generated-file check | ScrapeX/tools/sync_design_assets.py:345-391 and ScrapeX/tests/test_design_system.py:21-83 | the owner's own code |
| C# emitter names | the design reference's naming grammar (XADDIN-DESIGN-REFERENCE.md:1594-1622) | the owner's own draft |
| Bootstrap fetch | ScrapeX/tools/checkout_supabase_pin.py (blobless, sparse, single commit, cache outside the repository, partial fetch refused) | the owner's own code |
| Guard-breaker and guard floors | mbi-skills/tools/break_guards.py:1-52; mbi-skills/tests/test_skills.py:21-31 | the owner's own code |
| WinForms engine (in Xadd-in) | the Microsoft pages behind each step of section 6.4 (facts-runtime 1.2-1.4, 8) | Microsoft documentation |

## 8. How projects read Oxygen and receive updates

This proposal adopts facts-distribution's recommendation 1.4b unchanged in mechanism (pinned fetch,
committed generated files, drift check) and adds what runtime flexibility needs on top: the
product's declaration decides WHICH packs are generated for it.

### 8.1 What a product keeps

| File (repository-relative) | Holds | Written by |
|---|---|---|
| `oxygen.pin` | the Oxygen tag and its full 40-character SHA, one fact per line ("a branch or tag moves", ScrapeX/tools/checkout_supabase_pin.py:73-75) | the session or the bot that re-pins |
| `oxygen.json` (the declaration) | platform outputs and where they go; the systems, themes and palettes it OFFERS; its default; its `frozen` families; label keys into its copy layer | the product (one line to offer or withdraw a look) |
| generated files | Xadd-in: `OxygenRoles.g.cs`, `packs/*.json`, `index.json`; each stamped "generated from Oxygen vX.Y.Z (sha); do not edit" | Oxygen's generator, never by hand |
| `tools/fetch_oxygen.py` | the bootstrap that fetches Oxygen at the pin, generalised from ScrapeX/tools/checkout_supabase_pin.py (blobless, sparse, single commit, cache outside the repository) | copied from Oxygen; the check compares it with Oxygen's copy at the pin |
| `.claude/oxygen-profile.md` | what a session needs that no machine-readable file says (section 9.3) | the product; Xadd-in needs a `.gitignore` exception line (Xadd-in/.gitignore:367-368) |

Example declaration for Xadd-in v0.1 (illustrative; `AppearanceCopy` stands for wherever its copy layer puts these labels, as `CommandDialogCopy` holds command words today, Xadd-in/mbiXaddin/Core/UI/CommandDialogCopy.cs:13-30):

```json
{ "oxygen": "0.1.0",
  "platforms": { "winforms": { "out": "mbiXaddin/Core/UI/DesignSystem/Generated" } },
  "offer": { "supabase": { "themes": ["light", "dark"], "palettes": [] } },
  "default": { "system": "supabase", "theme": "follow", "palette": null },
  "follow": "office",
  "frozen": ["type.family"],
  "labels": "Core/UI/AppearanceCopy" }
```

### 8.2 Build, check, update

- **Builds never touch the network.** The generated files are committed, so offline builds and
  public clones work; ScrapeX's token values are public already (facts-distribution 1.4b).
- **CI's check job** fetches Oxygen at the pin, regenerates from the declaration, and fails on any
  difference: ScrapeX's `--check` (ScrapeX/tools/sync_design_assets.py:345-391) across repositories. A
  hand edit to a generated file fails it, so there stays one writer. This is also why Xadd-in's
  stated preference holds: "a generator step in the VSTO publish pipeline is riskier"
  (Xadd-in/tests/Core.Tests/VersionConsistencyTests.cs:20-23); nothing generates during publish.
- **An unreleased pin cannot merge**: a check refuses a pin whose SHA is not a release tag
  (facts-distribution 4.1 step 4).
- **Updates.** Phase 0: the session that changes Oxygen re-pins Xadd-in in the same work. Phase 1, with
  the second consumer: every Oxygen release opens one pull request per consumer through a private
  GitHub App, with the pin moved, the files regenerated, the changelog range and the consumer's own
  token diff; the owner merges, nothing auto-merges (facts-distribution 2.1, 2.3).
- **A new pack reaches a product as "available, not offered".** The update pull request regenerates
  only what the declaration asks for, so a new palette changes nothing in a product until a
  one-line declaration change offers it. Offering a look is a product decision, made explicitly.

### 8.3 Credentials

Phase 0 may use a fine-grained token with Contents: read on Oxygen, the pattern the owner already
runs for `PUBLIC_SITE_TOKEN` and `DELIVERY_REPO_TOKEN` (facts-distribution L11). Phase 1 moves to two
private GitHub Apps: a reader installed on Oxygen only, and a writer whose key lives only in Oxygen,
so a leak in one consumer cannot write to another (facts-distribution 5.1 item 4).

### 8.4 Where engine code lives (DRY across products)

Oxygen holds the runtime CONTRACT every engine must agree on: the preference schema, the normaliser
and contrast fixtures, the precedence of signals, the resolved-pack schema. Engine CODE stays in the
product while one product uses it (Xadd-in's `ThemeEngine` in v0.1). The day two products share a
platform, the engine moves into `platforms/<p>/engine/` and reaches them as a generated copy with
the same stamp and check (web), or as a NuGet package in `lib/net48` (.NET, facts-distribution 5.1
phase 2). One place per piece of knowledge, at every stage.

## 9. How Oxygen grows from project work (contribution loop and the shared skill)

The owner's rule: Oxygen "is not developed on its own. When a project needs something Oxygen
lacks, the need is met and recorded in Oxygen from inside that project" (memory/oxygen-design-hub.md:13).

### 9.1 The loop (one need, one piece of work)

1. **Look first, at the pin.** The session reads Oxygen in the fetched cache at the product's pin;
   a clone at another version does not count (facts-distribution 4.1 step 1).
2. **Classify the need**, because each kind has its own home and its own release impact:

   | Need | Lands in | Typical release |
   |---|---|---|
   | a value is wrong against its source | `packs/systems/<id>/` via the reader or derive tool | PATCH |
   | the owner wants a value changed on purpose | `mandates.json` | MINOR |
   | a component needs a role that does not exist | `contract/roles.json` (+ declared default) | MINOR |
   | a new look for users | `packs/palettes/` or `packs/systems/` | MINOR |
   | a platform lever, host signal or native limit | `platforms/<p>/` | MINOR or PATCH |
   | how a component is built native-first | `patterns/` | MINOR |

3. **Meet it native-first, with a source.** Native control plus Oxygen's roles
   (memory/design-system-native-first.md:15). Where Oxygen has nothing: Supabase at its pin, then
   the best open-source reference, recording the source, the licence as read from that source and
   the reason (memory/xaddin-design-system-supabase.md:13).
4. **Change Oxygen in the same piece of work.** A worktree branch in the Oxygen clone named for the
   project and the need; data, source, tests and an "Unreleased" changelog line; `oxygen check`
   green locally; a pull request from the template (section 9.4), labelled `from-project`, naming
   the product pull request that needs it.
5. **The product pins the Oxygen pull request's head SHA** while both are in review, and cannot merge
   until the pin is a release tag (section 8.2).
6. **The owner merges Oxygen; the release re-pins every consumer** (by hand in phase 0, by the bot in
   phase 1).
7. **When it cannot be done now** (the owner must decide first): an `oxygen-feedback` issue on Oxygen,
   searched first, commented if it exists, written to a local inbox when GitHub is unreachable, and
   the session carries on with its task (the `skill-feedback` model, facts-precedents 3.4).

Why a project session may edit Oxygen itself, when mbi-skills' recording sessions never edit a shared
skill: nothing in Oxygen is live until the owner merges AND a consumer re-pins, while a shared skill
is live the moment a file changes behind the junction (facts-distribution 4, citing
mbi-skills/README.md:23-26).

### 9.2 The shared skill that drives it: `oxygen`, in mbi-skills

- **Why a skill, and why its own.** "How to contribute to Oxygen" is a method that reads the same in
  every project, so it belongs in mbi-skills (memory/all-skills-in-mbi-skills.md:11; mbi-skills holds
  methods, Oxygen holds references, memory/oxygen-design-hub.md:20). It is a separate skill from
  `design-the-experience` because the two change for different reasons: the design method, and
  Oxygen's structure.
- **What it holds** (portable, no project fact, no `file:line`, no machine path, per
  mbi-skills/README.md:36-44): the loop of 9.1; the classification table; recipes for "add a
  system", "add a palette", "retire a pack", "change a value on purpose", "add a role", "add a
  platform"; the pull-request fields; and its refusals: never edit a generated file in a product,
  never merge a product on an unreleased pin, never add a pack without its proof, never name a
  product in Oxygen's portable folders.
- **Its template**: `skills/oxygen/profile-template.md` beside it, numbered sections, "None" with a
  reason where a section does not apply, held by the same guards PR #8 adds for templates
  (facts-precedents 3.3).
- **A consequence for `design-the-experience`** (mbi-skills PR #12, open): its template's section 1
  ("The design system and its pin"), section 2 ("Its sources, in order, and the record of
  departures") and section 7 ("Gap sources for this platform")
  (mbi-skills worktree `design-the-experience`, skills/design-the-experience/profile-template.md:28, :36, :80)
  would restate what Oxygen holds. Once Oxygen exists they should point to it. That is a change to
  another skill, so it goes through skill-feedback and an mbi-skills pull request, not here.
- **Reach, stated honestly.** No shared skill is live in any project today: the junction is off
  until mbi-skills issue #3 is resolved (memory/junction-off-until-issue-3.md:11), and mbi-skills'
  `main` holds one commit with PRs #2, #8, #10 and #12 open (verified 2026-11-30 with
  `gh pr list`). Until the junction returns, the skill text is read on purpose from the mbi-skills
  clone; Oxygen's README states the loop in one paragraph and names the skill as the full method,
  without copying its steps.

### 9.3 The product's profile (`.claude/oxygen-profile.md`), thin by design

The declaration (`oxygen.json`) is the machine-readable truth; the profile never restates it.
Proposed sections: 1. Where Oxygen is read here (pin file, declaration, generated folders, all
repository-relative); 2. The platform and where its engine lives; 3. The tests that consume Oxygen
and how to run them; 4. Product rulings that narrow Oxygen, each pointing to its record (Xadd-in: D7
follow Office, D9 static Segoe UI); 5. Where this product records Oxygen needs (the issue label).

### 9.4 What the owner reviews in an Oxygen pull request

facts-distribution 4.2's template, plus two fields runtime flexibility needs:

| Field | The question it answers |
|---|---|
| Need | which product and pull request needed it |
| Native-first translation | which native control on each platform, which roles make it look right |
| Source | `repo/path@sha:line` or an official URL, for every value and rule |
| Licence and reason | the licence as written by the source; why this source (gap rule) |
| Portability | would it read the same in any project? |
| Version impact | PATCH, MINOR or MAJOR, with the reason |
| **Matrix impact** | resolutions added or removed, contrast checks added, departures needing his ruling |
| **Switch impact** | which products' users would see a new or changed option, and from which release |
| Consumer impact | per consumer, what its generated files would change (posted by CI) |
| Tests | the gates touched |

## 10. Governance

### 10.1 One governing source per part

| Part | Governs | Recorded in Oxygen |
|---|---|---|
| Role names and families | Supabase's semantic names where Supabase names the role; the owner for gap roles | `contract/roles.json`, `contract/gaps.json` |
| A system's values | that system's upstream, at its pinned commit, never by following master (ScrapeX/docs/DESIGN-SYSTEM-SOURCES.md:20) | `packs/systems/<id>/NOTICE.txt`, `upstream/` |
| A deliberate change to a system's values | the owner's mandate, one row per request | `packs/systems/<id>/mandates.json` |
| A hybrid's family | exactly one source system per family | the hybrid's `compose` map |
| What a choice may change | the axis allowlists (R-74's guard for palettes) | `contract/families.json` |
| Contrast floor | WCAG 2.2 AA, because Supabase states no target (gap) | `contract/pairs.json`, `contract/gaps.json` |
| A pair below the floor | the owner's ruling, per resolution | `packs/systems/<id>/departures.json` |
| What a native control lets a pack change | the platform's documentation (Microsoft for WinForms, facts-runtime 1.3) | `platforms/<p>/native-boundary.json` |
| Host signals | Microsoft sources, each marked documented or not (Office's registry value is not product documentation, facts-runtime 1.4) | `platforms/winforms/signals.json` |
| Contrast themes, forced colours | the platform (Windows SystemColors; CSS forced colours) | `platforms/<p>/gaps.json` |
| The stored preference | Oxygen's contract | `contract/schemas/preference.schema.json` and fixtures |
| Token file format | DTCG 2025.10 | official schemas, run in CI |
| Labels and words | each product's copy layer | not in Oxygen |
| Versions and changelog | SemVer 2.0.0; Keep a Changelog 1.1.0 (facts-distribution E19, E20) | `VERSION`, `CHANGELOG.md` |

Per active system (facts-precedents V5): while system X is active, X governs what it covers, the
Oxygen-wide gap sources fill what it does not, and the owner's mandates for X sit on top. A barred
list, such as ScrapeX's, is a product-profile setting, never Oxygen-wide (facts-precedents V8;
memory/all-skills-in-mbi-skills.md:20: "barred sources belong in each profile, never in the core").

### 10.2 The gap register

Three scopes, each gap in exactly one: a system's (`packs/systems/<id>/gaps.json`), a platform's
(`platforms/<p>/gaps.json`), Oxygen-wide (`contract/gaps.json`). One row:

```json
{ "id": "G-contrast-floor", "missing": "a contrast target", "scope": "oxygen",
  "source": "https://www.w3.org/TR/WCAG22/", "quote": "at least 4.5:1",
  "licence": "W3C document licence", "reason": "Supabase states no contrast threshold",
  "ruling": "owner, <date>, <issue>", "since": "0.1.0" }
```

Seeds for v0.1 come from records that already exist: the design reference's register
(XADDIN-DESIGN-REFERENCE.md:2762-2867, classes G and N) for WinForms, and ScrapeX's gap table
(ScrapeX/docs/DESIGN-SYSTEM-SOURCES.md:207-230) for the web, when ScrapeX joins. An "N" row (no source
chosen yet) cannot enter Oxygen: it stays an open decision until the owner settles it.

### 10.3 Mandates, and keeping "Supabase exact" measurable

A mandate is the owner's deliberate departure from a system's value, in ScrapeX's one-row form:
"request · reason · source · scope · issue" (ScrapeX/docs/DESIGN-SYSTEM-SOURCES.md:232-258). Mandates
sit in their own layer above the derived values, so the derived files stay pure and every mandate
is reversible by deleting one row. A test reports, per system, how many roles a mandate moves: R-85's
"Supabase exactly" stays a number. Precedent: #1055's Classic dark placeholders, moved from 4.253:1
to 7.643:1 by mandate (facts-precedents 1.6b).

### 10.4 Versioning

SemVer, with a declared public API (facts-distribution 3.1) extended for packs:

| Public API item | MINOR | MAJOR |
|---|---|---|
| role ids and `$type` | a role added (with a declared default, or every system defines it) | a role removed, renamed, or its type changed |
| pack ids (system, theme, palette, overlay) | a pack added; a pack deprecated | a pack retired (its id becomes an alias) |
| generated names per platform (CSS properties, C# members) | added | removed or renamed |
| schemas: declaration, preference record, resolved pack | an optional field added | a field removed or its meaning changed |
| the `oxygen` command line | an option added | an option removed |

`0.y.z` while Xadd-in is the only consumer; `1.0.0` when a second product pins Oxygen (SemVer:
"Major version zero (0.y.z) is for initial development"; facts-distribution 3.1, the owner's call).
Tags are cut by a workflow after CI passes; consumers pin tag AND SHA.

### 10.5 Deprecation

- **A role**: `"$deprecated": "Use color.accent; removal in 2.0.0"` (DTCG allows an explanatory
  string, facts-distribution E38) becomes C# `[Obsolete("...")]`, warning CS0618 at every use on
  .NET Framework 4.8 (facts-distribution E53); the CSS variable stays, aliased to its replacement;
  removal only after "at least one minor release that contains the deprecation" (E19).
- **A pack**: `deprecated` with `replacement` and `removal` (hidden from new choices, still loads),
  then `retired` (alias), as in section 5.4. The update pull request lists every product whose users
  hold the deprecated id in their default or offer.

### 10.6 Who decides

The owner merges every Oxygen pull request and every product's update pull request; nothing
auto-merges. On a personal account, code owners and required reviewers on private repositories are
GitHub Pro features and his plan was not checked (facts-distribution E46), so review is a process
backed by CI, not a lock.

## 11. Tests

Every gate parametrizes over what the build FINDS (packs, resolutions, pairs), so adding a pack adds
its assertions the day it lands, as ScrapeX's contrast test does ("adding a palette AUTOMATICALLY
adds 17 assertions in each scheme", ScrapeX/tests/test_panel_dom.py:1358-1395). Every gate has a
FLOOR, because "a glob that matches nothing turns the whole file green" (mbi-skills/tests/test_skills.py:21-31).

### 11.1 Gates in Oxygen

| Gate | Asserts | Edge cases it must name | Precedent |
|---|---|---|---|
| G1 Format | every token file validates against DTCG's official 2025.10 schema; every manifest, declaration, preference and resolved pack against Oxygen's schemas | the schema download fails (CI fails loudly, never skips); its SHA-256 changed (fails until re-pinned); `"version": "2025.10"`, not the archive copy's dates (facts-standards 1.6) | facts-standards 4.5 |
| G2 Values against their sources | reader output regenerated at the pin equals `upstream/`; derive(upstream) equals `tokens/` byte for byte; derived hexes equal the design reference's verified facts for light and dark (B-009..B-028), copied into Oxygen's test fixtures with their fact ids because the drafts folder is in no repository; the pin is one line, and every `@<sha>` citation in Oxygen is a prefix of it | lightness above 1 clamps to white in light (B-012..B-014); translucent roles composite from unrounded channels, so dark `--ring` over the canvas is #2e7a57, not the #2f7a57 a composite of rounded hex gives (B-001); an input a theme omits falls back to `:root` (B-M1-002); `:root` does not mirror dark (B-006); `--warning-default` is commented out in light (B-039) | ScrapeX/tools/read_supabase_tokens.py:413-421; ScrapeX/tests/test_the_design_docs_cite_supabase_at_the_pin.py:133-158 |
| G3 Provenance | every value says `published`, `derived` (with its formula line), `gap` or `mandate`, and names its source | a `derived` marker on a value Supabase publishes outright is a false statement in the Apache §4(b) record (ScrapeX/tools/read_supabase_tokens.py:3-10) | ScrapeX/design/tokens.css:102-109 |
| G4 Completeness | every valid resolution defines every contract role; no unresolved alias; no key outside the contract; roles met by a declared default are listed per system | the probe system in `tests/fixtures/packs/` that misses a role is rejected WHOLE, not merged role by role (facts-runtime 1.6); the parse found at least one system and found `supabase` | ScrapeX/tests/test_a_palette_may_change_nothing_but_colour.py:41-44, :66-74 |
| G5 Axis allowlists | a palette carries colour roles only; a theme only theme-allowed families; an overlay only its family; `families.json` names every family once | the probe palette with a radius key is refused; a parametric palette that moves a hue without its stepped scale is refused (section 5.2) | R-74's guard; ScrapeX/extension/tests/appearance-applies-only-colour.test.mjs:1-80 |
| G6 Contrast | every resolution x every pair in `pairs.json` x every backdrop, translucent roles composited over each backdrop, WORST reported; at the floor, or a departure for that exact resolution and pair at its measured value | a departure on another resolution does not count; a departure whose measured value moved (worse OR better) fails as stale; ratios on the rounded 8-bit hex (B-001); the contrast-more overlay never lowers a pair | ScrapeX/tests/test_panel_dom.py:1464-1550, :1581-1598 |
| G7 Motion | every motion role has a reduced value; with `reduced-motion` on, no non-essential duration is above 0 | colour, blur and opacity changes are not "motion animation" under WCAG's glossary (XADDIN-DESIGN-REFERENCE.md:607) | ScrapeX/tests/test_every_duration_and_curve_is_a_token.py:165-190 |
| G8 Preference contract | the schema, and `contract/fixtures/preference.json` run through Oxygen's reference normaliser | stored ids `""`, `null`, a number, an array, a retired id, a theme of another system, a theme the product does not offer, a newer `version`, missing fields, extra fields | facts-runtime 1.6; facts-precedents 1.6 defect 1 |
| G9 Generated outputs | every sample declaration in `templates/` generates; every generated file carries its stamp; `--check` fails a stale copy; a lost marker raises; two runs give identical bytes (stable order, LF, no BOM) | the 2026-08-11 incident: an edit written into a generated copy, which the next sync would have erased "with no diff, no failing test" | ScrapeX/tests/test_design_system.py:21-83 |
| G10 Structure | no product name or path in `contract/`, `packs/`, `platforms/`, `patterns/` (only `ops/consumers.json` may name products); no machine-bound path; no BOM; every pack with an upstream ships its NOTICE; every licence value is on the owner's approved list; every gap row is complete; a change under `contract/` or `packs/` without an Unreleased changelog line is red | `C:\Users\sapac\...` in mbi-skills/tools/break_guards.py:7 is the incident class | mbi-skills/README.md:36-44; facts-distribution 4.3 |
| G11 Guard-breaker | `tools/break_guards.py` breaks each guard on purpose in a temporary copy and prints which test caught it, or "THE GUARD IS BLIND" | refuses to run in a live clone | mbi-skills/tools/break_guards.py:1-52 |

The probe packs in `tests/fixtures/packs/` (a second system, a palette, a broken system, a
non-colour palette) prove the system and palette axes work in v0.1 without shipping a second look.
They are never generated into a product, and G10 asserts it.

### 11.2 Tests in each product (Xadd-in in v0.1)

| Test | Asserts |
|---|---|
| Embedded packs | each embedded resolved pack loads, and its SHA-256 equals the index |
| Role names | `OxygenRoles.g.cs` is generated and checked; a removed role fails to compile; a deprecated one warns (CS0618) |
| Contrast, product view | the gate re-run on the product's own resolutions with its `frozen` families applied, in the net8 `UI.Tests` project over the pure `ThemeColors`, where the design reference already places ContrastTests (XADDIN-DESIGN-REFERENCE.md:1592) |
| Normaliser | `contract/fixtures/preference.json`, the same file Oxygen runs |
| Office signal | registry value absent, 0, 3, 4, 5, 6, 99 and a non-DWORD map to light, dark or "not known" exactly as `signals.json` says; "not known" falls through to Windows' app mode, then light |
| Contrast theme | with `HighContrast` on, no pack colour reaches a custom surface, and every colour role maps to a SystemColors pair (D8's map, once decided). The user's contrast theme supplies the values, so their contrast is the platform's, as WCAG exempts appearance "determined by the user agent and not modified by the author" (facts-runtime 5.1); only the map's completeness is asserted |
| Atomic swap | a pack that fails validation leaves the previous theme painting, with one log line |
| Leaks | handlers attached once per add-in lifetime; the GDI object count is stable across 100 switches (method unverified, general knowledge, facts-runtime 1.6) |
| No literals | the design reference's literal guard keeps views from writing colours or sizes (XADDIN-DESIGN-REFERENCE.md:1639-1646) |
| Native partial dark | screenshot review per resolution, not an assertion: `FlatStyle.System` buttons and scroll bars stay light by design (facts-runtime 1.6) |

One existing test changes meaning: `Xadd-in/tests/UI.Tests/EtlStatusVisualTests.cs:50` pins
`#0078D4` in an expected string. Under switchable packs it must assert the ROLE, or a correct
theme change turns it red (facts-precedents X8).

### 11.3 What the matrix costs, so nothing is a surprise

Resolutions = for each offered system, its offered themes x (1 + its offered palettes). Xadd-in v0.1:
1 system x 2 themes x 1 = 2 resolutions; with the design reference's 40 text pairs and 32 non-text
pairs (XADDIN-DESIGN-REFERENCE.md §8.2 rows T1-T40, §8.3 rows N1-N32, counted 2026-11-30), that is
144 contrast checks, computed in milliseconds. The real cost is not compute: it is the owner's
rulings on each new departure and the screenshot review of each new resolution. One more palette on
two themes adds 144 checks and, for Supabase-like values, a handful of rulings.

## 12. First version (v0.1.0): only what exists today

Nothing in v0.1 is speculative: every role, value and rule in it is already measured and cited in
the design reference or the fact files. Flexibility in v0.1 is in the FORMAT and the GATES, proven
by probe packs, not in looks nobody asked for.

### 12.1 In Oxygen

| Item | Content | Comes from |
|---|---|---|
| `contract/roles.json` | the roles Xadd-in consumes: the lookup table's members | XADDIN-DESIGN-REFERENCE.md:1594-1622 |
| `contract/pairs.json` | 40 text pairs and 32 non-text pairs | XADDIN-DESIGN-REFERENCE.md §8.2, §8.3 |
| `contract/families.json`, `axes.json` | sections 4.2 and 4.4 | this proposal |
| `contract/schemas/`, `fixtures/` | pack, declaration, preference, resolved pack; normaliser and contrast fixtures | sections 6.5, 4.6 |
| `packs/systems/supabase/` | pin `86c813ec03e340ffbe4aeb97cd0c5bee7a0ead94`; themes `light` and `dark`; NOTICE with both licences; reader and derive output; gaps; departures for every sub-floor pair in light and dark | ScrapeX/design/supabase.NOTICE.txt (structure); ScrapeX's two readers, ported; XADDIN-DESIGN-REFERENCE.md §2, §8 (values, pairs) |
| `packs/overlays/reduced-motion/` | a reduced value for every motion role | XADDIN-DESIGN-REFERENCE.md:596-624 |
| `packs/palettes/` | empty, with a README of what a palette may hold | — |
| `platforms/winforms/` | the C# emitter (role names, §7.10's grammar), `native-boundary.json`, `signals.json` (Office and Windows mapping with each source's standing), `gaps.json` | facts-runtime 1.2-1.4; XADDIN-DESIGN-REFERENCE.md:1594-1622, :2758-2974 |
| `tools/`, `tests/` | sections 7 and 11; probe packs | ScrapeX's tools as the port source |
| `templates/` | declaration, pull request, `oxygen-feedback` issue | section 9.4 |

Deliberately absent from v0.1, each with the reason:
- **Classic dark.** Xadd-in does not use it (D7: "Supabase's classic-dark is not used",
  XADDIN-DESIGN-REFERENCE.md:2154), and its field reads 1.00:1 on its canvas (:243), which needs a
  ruling nobody needs yet. It arrives with ScrapeX, whose owner decision of 2026-10-31 already wants
  Studio's four cards and a mandate for its placeholders (facts-precedents 1.6b).
- **`contrast-more`.** Windows has no such setting; it is a web overlay and arrives with ScrapeX.
- **The web emitter and engine.** No web consumer yet.
- **A second system, any palette, any run-time delivery.** No product has asked; probe packs prove
  the machinery.
- **The bot and the GitHub Apps.** Phase 1, with the second consumer (facts-distribution 5.1).

### 12.2 In Xadd-in (its own sessions; the owner merges)

1. `oxygen.pin`, `oxygen.json` (offer: Supabase light and dark; default follow Office; frozen
   `type.family`), the generated files, and the CI check with a fine-grained read token.
2. `ThemeEngine`, and the three palettes collapsed into one `ThemeColors` instance read by every
   painter. This is the refactor D1 and D7 already require: DialogTheme has 221 references in 7
   files, ViewerTheme 102 in 1, EtlStyles 236 in 5, "most of them helpers rather than colours"
   (XADDIN-DESIGN-REFERENCE.md:2064). Oxygen does not add it; it changes where the values come from.
3. The Office resolver of D7, the contrast-theme path if D8 is decided, the stored override if the
   owner wants one.
4. **No visible switch in v0.1**, unless the owner asks for one: with one system and no palette, only a
   Theme override (Follow Office, Light, Dark) could be drawn, and D7 set that aside as option C
   ("A theme setting inside the add-in", XADDIN-DESIGN-REFERENCE.md:2156). The new requirement may
   revive it; that is his call (section 16).
5. `.claude/oxygen-profile.md`, with the `.gitignore` exception (Xadd-in/.gitignore:367-368).

### 12.3 ScrapeX (later, in its own session)

Not touched by v0.1. When it joins: the owner rules on R-74 and R-85 first (section 2); `tokens.css`
becomes generated output; classic dark and `contrast-more` enter Oxygen; the web emitter and the
generalised `appearance.js` move into `platforms/web/`; the shared preference schema replaces the
two hand-copied ones, which also ends the `deviceColors` refusal (facts-precedents 1.6); its known
one-unit composite differences (#3d3f3e and #2f7a57 where the expression gives #3e3f3e and #2e7a57,
fact B-001) show up in its first update pull request as expected changes; Oxygen cuts `1.0.0`.

## 13. Options with effort / risk / impact / maintenance

Ordered from least to most runtime flexibility. Sizes are S, M, L judged from the measured
precedents named in each row, not hours.

| Option | What users can switch | Effort | Risk | Impact | Maintenance |
|---|---|---|---|---|---|
| F1. Follow the host only | nothing; light or dark follows Office or the OS | S beyond D1 and D7, which Xadd-in needs anyway | Low | Does NOT meet "a different system" | Low |
| **F2. Packs as build-time data (this proposal, staged)** | style, theme and colour, each drawn only with two or more complete options; v0.1 ships one system and draws nothing new | M to L for Oxygen v0.1: ports of ScrapeX's readers (450 and 268 lines, facts-precedents 1.4) and sync check (395 lines, 1.3), a C# emitter, the gates; S to M for Xadd-in beyond the D1 and D7 refactor | Medium: partial systems (closed by G4), the rulings collision (section 2), native partial dark (named) | Meets the requirement: a look is added, changed or removed as data, proven by the gates, reaching every product by one pull request each | Per system: a pin, a reader, a map, gaps, departures. Per palette: about 31 to 36 cells per theme, the cost R-85 measured for `brand` and `blue` (ScrapeX/docs/archive/RULINGS.md:3802-3810: 134 cells for `brand` 36+36 and `blue` 31+31, facts-precedents 6.1), plus rulings |
| F3. F2 plus packs delivered at run time | as F2, and new looks arrive without a product release | F2 + M: a content hash in Xadd-in's asset manifest, a compiled load-time gate, a C# contrast port held to the shared fixtures | Medium: malformed, stale or hostile files; offline first start (facts-runtime 1.6) | Highest useful flexibility: a look can be fixed or added for every installed copy within a sync | A load-time gate as strict as CI; manifest versions |
| F4. F3 plus user-made colours | users pick an accent; a parametric palette is computed on the device and gated live | F3 + M: an on-device derive step per system, live contrast enforcement, a picker that explains refusals | High: a choice the gate rejects in front of the user; support load; R-79 showed saturated blues pick the wrong ink | Maximal | High: every system's derive step runs in every product |
| F5. Systems that also switch anatomy and behaviour | components themselves | L, unbounded: R-85 measured 351 .ts/.tsx files, 26 npm dependencies and 13 "structurally impossible" components for Supabase alone (ScrapeX/docs/archive/RULINGS.md:3826-3833) | High: breaks products, doubles test matrices | Highest on paper | Unbounded |

**Recommendation: F2 now, staged; F3 only when a real need appears; F4 not advised; F5 never.**
- F2 is the smallest design that makes "switch to a different system" true without breaking
  native-first: what switches is exactly what tokens can carry (facts-runtime 4.2), and every
  addition is proven before any user sees it.
- v0.1 builds F2's format, gates and engine with one system, so the second system costs one pack
  folder and passes the same tests, while no product shows a control that does nothing.
- F2's format is already F3-ready: a resolved pack is a self-contained, hashed JSON file. Moving to
  F3 is a delivery change, not a redesign, and it waits for a content hash in the asset manifest.
- F4 is listed because it is the far end the brief asks about. Its live refusals and support cost
  outweigh its value until a product actually needs user-made colours.

## 14. Before / after scenarios

**A. A user with Excel set to Black.**
- Before (today): an update error opens a #FFFFFF dialog with #323232 text over black chrome; the
  colours are `static readonly` fields fixed when the type loaded (Xadd-in/mbiXaddin/Infrastructure/UI/DialogTheme.cs:45-64;
  XADDIN-DESIGN-REFERENCE.md:2160). The log viewer and the ETL inspector each carry their own palette.
- After v0.1: `ThemeEngine` reads Office's theme as the dialog opens, picks `supabase.dark`, and the
  dialog opens on #131413 with #edefee text at 15.99:1 and #232524 hairlines (the design reference's
  computed values, XADDIN-DESIGN-REFERENCE.md:2160). The log viewer and inspector read the same
  instance. The task pane's `FlatStyle.System` button and the scroll bars stay light: native-first's
  known cost, named.

**B. The owner decides a colour must change everywhere.**
- Before: in Xadd-in alone the warning role is `Color.FromArgb(240, 164, 0)` in two files and `#FFB900`
  in a third (facts-standards 4.4), and ScrapeX keeps its own copy in `tokens.css`. A fix lands in one
  product; "one question has two answers" (facts-distribution 4.4).
- After: one mandate row in `packs/systems/supabase/mandates.json` with request, reason and source;
  the gate re-measures every pair the role touches in every resolution; the owner merges; each
  product gets one pull request with the regenerated packs; its CI re-runs contrast; he merges each.

**C. The owner wants users to be able to pick a second look.**
- Before: impossible without rewriting palettes in every product; ScrapeX deleted its alternatives
  and keeps a one-option picker (#1571).
- After: a session adds `packs/systems/<x>/` (pin, NOTICE, map onto the roles, gaps with sources) or
  `packs/palettes/<p>/`. The gates show missing roles, allowlist breaches and each sub-floor pair;
  the owner rules the departures and merges. Each product receives "available, not offered"; one
  declaration line offers it, and the Style or Colour control appears by itself because two
  complete options now exist. No component code changes.

**D. The owner removes a look.**
- Before: dead values linger in some products; nothing tells a product its copy is stale
  (facts-distribution 5.2).
- After: `deprecated` in a MINOR release (hidden from new choices, still loads for those who chose it),
  then `retired` with an alias in a MAJOR. Users on it fall back to the alias with one notice and a
  one-click switch; no stored preference is migrated, exactly as R-85's deletion of three palettes
  needed none (ScrapeX/docs/archive/RULINGS.md:3802-3810).

**E. A Xadd-in session needs something Oxygen lacks** (say, the colour of a selected grid row).
- Before: the session invents a local colour and the next project starts from zero.
- After: it finds no role at the pin, finds Supabase's selection role (`--accent`, "hover and
  selection", XADDIN-DESIGN-REFERENCE.md:196), and either uses it or adds a role with a declared default
  and a source, in an Oxygen pull request opened from the same work; Xadd-in pins that pull
  request's SHA until the owner merges and the release tag replaces it.

## 15. Effort, risks, and when this approach is the wrong one

### 15.1 Effort

| Work | Size | Basis |
|---|---|---|
| Oxygen v0.1: contract, schemas, Supabase reader and derive (port), resolver, C# emitter, gates, guard-breaker, bootstrap | M to L | ports, not inventions: ScrapeX's readers (450 and 268 lines), sync and check (395 lines), contrast helpers; the 34 formulas are already evaluated by hand with verified results (fact B-001) |
| Xadd-in adoption | M, of which most is D1 and D7 work Xadd-in needs anyway (221 + 102 + 236 references, XADDIN-DESIGN-REFERENCE.md:2064); the Oxygen-specific part (pin, declaration, pack loader, check) is S to M | the design reference's own sizing |
| The `oxygen` skill and template in mbi-skills | S, but its reach waits for the junction (section 9.2) | mbi-skills' template guards (PR #8) |
| ScrapeX adoption (later) | M, after the owner's rulings | its engine already has the registry shape (facts-precedents U1-U5) |
| Each later system | M: pin, reader, map, gaps, NOTICE, rulings | R-85's "SYSTEM" reading measured +124 declarations and 144 hand-picked cells for one vocabulary (facts-precedents 6.1) |
| Each later palette | S plus rulings | about 31 to 36 cells per theme (R-85 §2) |

### 15.2 Risks

| Risk | What would happen | Mitigation in this design |
|---|---|---|
| A partial system reaches users (R-73) | a look with stale radius, type or colours | G4 rejects the whole pack; declared defaults only, within one resolution |
| Rulings collide (R-74, R-85, #1040) | a product offers what its own rule forbids | section 2: nothing in ScrapeX changes until he rules there |
| The matrix outgrows review | rulings and screenshots become the bottleneck | "available, not offered"; offers per product; the Matrix impact field in every pull request |
| Departures accumulate | Supabase-like values ship under the floor indefinitely | each departure per resolution, at its measured value, listed in every update pull request; stale ones fail |
| Own generator drifts from DTCG | files other tools misread | official schemas in CI; optional `tz check`; Terrazzo named as the switch |
| Undocumented Office signal changes | a dark Excel with a light add-in | "not known" falls back to Windows' app mode, then light, under a test per value |
| Native partial dark disappoints | dark dialogs, light native buttons and scroll bars | named in every before/after; screenshot review per resolution |
| Too many options confuse users | a busy settings page | X4: no control with fewer than two options; the owner decides each offer |
| A trademark in the UI | a tile reading "Supabase" | labels are product copy (#740) |
| A delivered pack is hostile (F3) | unreadable text in every copy | not in v0.1; hash first; strict floor; embedded baseline |
| The skill is not loaded | sessions do not follow the loop | until the junction returns, sessions read the skill on purpose; the PR template and CI guards enforce the result either way |
| GDI or event leaks on switching | Excel slows over a day | the leak tests of section 11.2 |

### 15.3 When this approach is the wrong one

1. **If the owner keeps R-74 and R-85 as they are** (reading a), the system axis is dead weight. Choose
   F1, keep R-74's palette axis, and stop.
2. **If no product will ever show users a choice**, the switch machinery (index, normaliser, Style and
   Colour controls) is overhead. Oxygen as a DRY source of values is still right; F1 is enough.
3. **If "a different system" must change components or behaviour** (Material's ripple, floating labels,
   another button order), token packs cannot deliver it and native-first forbids rebuilding it
   (facts-runtime 4.3). The expectation must be reset first: "X's look, not X".
4. **If the second complete system never comes**, v0.1's manifests, axes and probe packs are a small
   but real ceremony around one system. Stop at v0.1 and do not build F3.
5. **If a look must change the type family in Xadd-in**, it collides with D9 and loads fonts into
   EXCEL.EXE (facts-runtime 4.2). That needs D9 reopened, not a pack.
6. **If looks must reach installed copies before the asset channel verifies content**, F3 is wrong now.
7. **If many looks across many products are the goal**, the owner's rulings and screenshot reviews
   dominate the cost. A policy of "few, complete, proven looks" serves better than "many".
8. **If Oxygen is meant to hold documents only, with no tooling**, this proposal is too heavy:
   the flexibility here rests on generators and gates.

## 16. Decisions for the owner

Each has a recommendation; nothing below is assumed decided.

| # | Decision | Recommendation | Why |
|---|---|---|---|
| 1 | R-74 and R-85: reading (a), (b) or (c) of section 2.5 | (b) | keeps R-74's guard and R-85's mechanics, adds a guarded system axis |
| 2 | #1040 rule 3 and its Barred list (a ScrapeX decision, in a ScrapeX session) | "while Supabase is the active system", and barred lists kept per product | otherwise every second system is barred by the rule's wording |
| 3 | R-59 decision 5 for the design layer | superseded | Oxygen makes the design layer shared by definition |
| 4 | WCAG for Oxygen's Supabase pack | extend #1040's answer ("Supabase, for now") to Oxygen, each sub-floor pair recorded as a departure at its measured value and listed in the v0.1 pull request | the gate cannot pass Supabase light otherwise (focus ring 1.47:1), and a pending state would be a hole in rule 4 |
| 5 | The generator | Python now; Terrazzo when a web or mobile consumer needs its outputs | section 7.2 |
| 6 | A visible switch in Xadd-in v0.1 | none; Follow Office only | one system and no palette; a Theme override revives D7's set-aside option C |
| 7 | Where Xadd-in stores an override | a JSON file under `Paths.RoamingRoot` | outside ClickOnce's version isolation; `user.config` migration unverified |
| 8 | Windows' app mode on .NET Framework 4.8 | the owner's choice: the documented `UISettings` route needs `Microsoft.Windows.SDK.Contracts`; the registry read is undocumented (facts-runtime 1.4a) | only used when Office says "use system setting" |
| 9 | D8, the contrast-theme palette | decide before Xadd-in ships v0.1 | it is step 1 of the precedence order |
| 10 | The word for Follow on the web | Supabase's "System" | Supabase's own picker says System (`supabase/packages/ui/src/components/ThemeProvider/singleThemes.ts:6-11`), and #1040 rule 1 lets Supabase govern what it covers at the component layer; #1571 is open |
| 11 | Labels when a second system arrives | neutral names from each product's copy layer | #740 |
| 12 | Version line | `0.y.z` until ScrapeX pins Oxygen, then `1.0.0` | facts-distribution 3.1 |
| 13 | Run-time delivered packs (F3) | later, and only after the asset manifest carries a content hash | section 6.6 |
| 14 | The `oxygen` skill | create it in mbi-skills by pull request, after PR #2 and PR #8 (the loop and the template guards) merge | it reuses both |
| 15 | Where the Oxygen clone lives, and whether every project session may open worktrees in it | beside mbi-skills; yes, as the skills session does there | facts-distribution open question 6 |

## 17. Sources

### 17.1 Inputs read (local, read-only)

- The four fact files beside this proposal: `facts-precedents.md`, `facts-standards.md`,
  `facts-runtime.md`, `facts-distribution.md` (each read in full, 2026-11-30). Claims taken from them
  keep their Repo/path:line or URL, and their fact ids (U, X, V, L, E, B, F).
- `XADDIN-DESIGN-REFERENCE.md` means `C:/Users/Muham/Desktop/mbi/out/design-reference-drafts/XADDIN-DESIGN-REFERENCE.md`
  (not a repository; cited by line): §2.1-2.10 (:162-360), §3.7 (:596-624), §7.9-7.12 (:1581-1667),
  §8.2-8.3 (:1737-1820), D1 and D6-D10 (:2056-2204), §10 (:2758-2974).
- Fact B-001 read with `python -I C:/Users/Muham/Desktop/mbi/out/design-reference-drafts/tools/facts_query.py --id B-001 --full`.
- The owner's memory files: `memory/oxygen-design-hub.md`, `design-system-native-first.md`,
  `xaddin-design-system-supabase.md`, `all-skills-in-mbi-skills.md`, `junction-off-until-issue-3.md`,
  `automate-the-obvious.md` (under `C:/Users/Muham/.claude/projects/C--Users-Muham-Desktop-mbi/memory/`).
- mbi-skills: `skills/design-the-experience/profile-template.md` in the `design-the-experience`
  worktree (headings at :28, :36, :43, :59, :69, :74, :80).

### 17.2 Checks run in this session (2026-11-30)

| Check | Result |
|---|---|
| `Get-Command node` (PowerShell) and `node --version` (Git Bash) | not on PATH; no `C:\Program Files\nodejs\node.exe` |
| `python --version` | Python 3.14.10 |
| `ScrapeX/.python-version` | `3.14` |
| ScrapeX CI Node version | `node-version: "20"` (ScrapeX/.github/workflows/ci.yml:107-109) |
| `gh pr list -R muhammadbayoumi/mbi-skills --state open` | #2, #8, #10, #12 open; `main` at `0fca4d2` (`git log`) |
| Design reference pair rows | 40 rows `T1`..`T40` in §8.2, 32 rows `N1`..`N32` in §8.3 (grep) |

### 17.3 External sources opened in this session (beyond those the fact files cite)

| Source | Supports | Snippet |
|---|---|---|
| https://www.w3.org/TR/css-color-4/ | status and licence of CSS Color 4; §19 sample code; §14 gamut mapping | "W3C Candidate Recommendation Draft, 23 November 2026"; "W3C Software and Document License"; §19 "This section is not normative"; "All three CSS gamut mapping algorithms aim at constant-lightness, constant-hue chroma reduction in the OkLCh color space" |
| https://bottosson.github.io/posts/oklab/ | the OKLab matrices fact B-001 used, and their licence | "The code is available in public domain, feel free to use it any way you please."; "It is also available under an MIT licensee if you for some reason can't or don't want to use public domain software." (sic) |
| https://raw.githubusercontent.com/python-jsonschema/jsonschema/main/COPYING | `jsonschema` licence | "Copyright (c) 2013 Julian Berman" followed by the MIT permission text |
| https://python-jsonschema.readthedocs.io/en/stable/ | drafts supported, version | "Full support for Draft 2020-12, Draft 2019-09, Draft 7, Draft 6, Draft 4 and Draft 3."; "jsonschema 4.26.0 documentation" |
| https://raw.githubusercontent.com/pytest-dev/pytest/main/LICENSE | `pytest` licence | "The MIT License (MIT)"; "Copyright (c) 2004 Holger Krekel and others" |

Unverified (general knowledge), each marked where used: Python's PSF licence; the GDI-count
method; whether browsers clip or gamut-map fact B-028's ink.
