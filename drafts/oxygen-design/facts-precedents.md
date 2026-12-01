# Oxygen precedents: what the owner's own repositories already teach

Status: complete (2026-11-30)

Scope: ScrapeX appearance engine and its rulings (R-73, R-74, R-85, #740, #1040); Xadd-in palette
registry and theme code; mbi-skills as a model for a shared repository. All repositories were read,
never modified (no fetch, no import into a repository; the one executed check ran on code extracted
by AST, with bytecode writing off). Citations use Repo/path:line; GitHub issues and pull requests are
cited by URL. Outside the repositories only one claim was needed (Internet Explorer and CSS custom
properties, X15); it is marked unverified (general knowledge) with a non-official pointer.

## 0. Summary

1. ScrapeX already has a working appearance engine with two separate axes: a SCHEME (device or
   manual, light or dark) and a PALETTE registry of colour overrides on one complete baseline, with
   stable ids, aliases for retired ids, migration-free fallbacks, an allowlist that keeps a palette to
   colour, two-way sync and guards (ScrapeX/design/appearance.js; ScrapeX/design/tokens.css).
2. The rulings ran: R-73 (2026-08-28) an appearance is a whole design system; R-74 (same day) the
   system is Supabase's always and users choose only COLOUR among four; R-85 (2026-08-31) only
   `supabase` remains, «احذف الثلاثة وابق supabase وحده»; #1040 (2026-09-23) Supabase governs values
   and components, gaps by named sources, other sources only by mandate. #1040 still keeps "one
   colour choice" and "a palette may contain nothing but colour" (ScrapeX/docs/DESIGN-SYSTEM.md:35-40).
3. The new requirement REVERSES R-85's single choice, goes PAST R-74 (a user-selectable system is the
   axis R-73 built and R-74 removed), and COLLIDES with #1040 rule 3 and its "Barred" list (Office and
   Material 3 among them). R-59 decision 5 ("not a global mbiX contract") must be superseded for
   Oxygen to exist. Twelve rulings to revisit are tabled in section 6.
4. Most reusable for Oxygen: one authored source generated into every target with `--check`; values
   derived from a pinned upstream by a tool; a NOTICE per upstream with every possible licence;
   per-value provenance; the source rule's three tables (precedence, gaps, mandates), which are the
   owner's GAP RULE already working; the registry mechanics.
5. The failure to design out first: an option that declares part of a system and inherits stale
   values. R-74 measured it: R-73's axis gave the system to 1 of 4 choices.
6. Found while reading, confirmed on the extracted validator (not run end to end): ScrapeX's server
   still requires `deviceColors`, which the client stopped sending at R-85, so a real appearance save
   is refused with HTTP 400 while the tests, which add the key by hand, stay green. Lesson: one
   schema for a shared record, tested with the real client's payload.
7. Xadd-in: three parallel light-only palettes (DialogTheme, ViewerTheme, EtlStyles), no code reads
   Office's theme, and the HTML inspector avoids CSS variables. Its audit's palette registry (§1.1)
   is ScrapeX's R-59 copied on the same date and is stale; its implications 2-7 already describe the
   dynamic, opt-in model the owner now wants.
8. mbi-skills offers the governance model (core plus per-project profile, a template per consumer
   kind, a feedback and steward loop with the owner deciding, guards with floors and a guard-breaker)
   and the warning: a live junction has no version, and a same-name item shadowed ScrapeX's own merge
   gate (#3). `main` has one commit; the loop and templates are three unmerged PRs; the junction has
   been off since 2026-11-26 (confirmed absent 2026-11-30).
9. Recommendation (section 6.1): complete systems as registry entries (option B), staged: build the
   engine in Oxygen with Supabase and Supabase's own four themes first, with the completeness test,
   pin and NOTICE per system from day one, and show a system switch only once two complete systems
   exist.

## 1. ScrapeX appearance engine

State read: ScrapeX checkout at `5922369c` (2026-11-29, "An upgrade asks for room for its backup
before it copies anything, engine 0.4.93"). Generated copies `extension/` and
`scrapex/webui/static/` of appearance.js and tokens.css are byte-identical to `design/` (cmp).

### 1.1 design/appearance.js (509 lines): the one appearance engine

Model: TWO AXES, kept apart.
- Axis A, the SCHEME: `mode` is `device` (follow the OS) or `manual`; `scheme` is `light` or `dark`
  (ScrapeX/design/appearance.js:22, :151-152, :195-199). Manual writes `data-theme` on `<html>`;
  device removes it and lets `prefers-color-scheme` decide (:228-229).
- Axis B, the PALETTE: a registry `PALETTES` (a `Map`) of colour overrides per scheme
  (:33-43). Today it holds ONE entry, id `supabase`, label "ScrapeX", `themes: {light: {}, dark: {}}`:
  it declares no colours because its colours ARE tokens.css's (:235-238).
- `apply()` walks `THEME_PROPERTIES`, an allowlist of 35 colour role names (:100-109), and for each
  one sets the palette's value as an inline custom property or REMOVES it so the baseline shows
  through (:239-242). A palette therefore reaches only colour roles: `apply()` walks the allowlist,
  never the palette's own keys (#404; ScrapeX/extension/tests/appearance-applies-only-colour.test.mjs:1-5).
- Storage and sync: localStorage key `scrapex-appearance-v2` with a v1 fallback (:19-20, :175-185);
  storage blocked is tolerated (:181-183, :190-192); last-writer-wins on `updatedAt` across tabs
  (`storage` event, :480-485) and the engine (`/api/appearance`, polled every 2 s with a quiet
  backoff after 6 refusals, :377-437).
- Retired ids are ALIASES, not unknowns: `whatsapp`, `github`, `brand`, `blue` -> `supabase`
  (:56-61), "these are not unknown ids, they are RETIRED ones" (:53-55). Unknown ids fall back to
  the default rather than throwing (:143-146), so deleting three palettes needed NO data migration
  (:28-32; R-85 §2, ScrapeX/docs/archive/RULINGS.md:3809).
- Removing a field is migration-free by the same rule: `normalize()` READS a stored
  `deviceColors`/`followColors` and DISCARDS it (:157-160).
- Defensive default: `paletteFor()` keeps a `||` fallback because `apply()` runs at module scope and
  a miss "takes the whole IIFE down and every appearance control with it" (:212-219).
- UI generated from the registry: a `role="radiogroup"` of tiles, each with swatches, label,
  description (:253-302); public API `window.ScrapeXAppearance` = get/set/connect/refresh/subscribe/
  palettes/aliases/resolvePalette (:457-472) and a `scrapexappearancechange` event (:335-339).
- History kept beside the code: the R-73 default flip and why `github` "was the default for as long
  as the setting existed and NOBODY EVER SAW IT" (:68-97); the R-74 "no second axis" block (:110-132).

### 1.2 design/tokens.css (718 lines): the baseline IS the design system

- Header declares the ruling: "R-74 · THIS FILE IS THE SUPABASE DESIGN SYSTEM ... SO EVERY VALUE
  BELOW THAT IS NOT A COLOUR IS THE BASELINE, and no appearance may move it" (ScrapeX/design/tokens.css:17-43).
- Theme selectors (three blocks for two schemes): light on `:root` (:99-537); explicit dark on
  `:root[data-theme="dark"]` (:539-626); device dark on
  `@media (prefers-color-scheme: dark) { :root:not([data-theme="light"]) }` (:628-693). The two dark
  blocks are a deliberate duplicate, held equal by `test_both_dark_blocks_agree`
  (ScrapeX/tests/test_a_palette_may_change_nothing_but_colour.py:244-271) because "a dark scheme
  that differs depending on HOW it was reached is a defect nobody looking at one block can see"
  (ScrapeX/design/tokens.css:638-642).
- `@media (prefers-contrast: more)` is two overrides only (`--line` -> `--line-strong`, `--muted`
  -> `--text`, :713-718), recorded as a Supabase GAP (ScrapeX/docs/DESIGN-SYSTEM.md:83-91).
  `forced-colors` lives in components.css, also a gap (ScrapeX/design/supabase.NOTICE.txt:239-246).
- Per-value provenance: every colour carries `PUBLISHED` (their literal) or `derived` (their
  OKLCH expression evaluated) (:102-109, :145-147, :194-208), and departures carry the measured
  contrast and the ruling that accepted it, e.g. `--line-strong` 1.542:1 (:115-125) and `--focus`
  1.466:1 in light (:218-227).
- Two vocabularies in one file: Supabase-derived roles AND "Material 3 semantic aliases.
  Components consume roles, not raw colours" (:503-522). Issue #736 (open) calls Material 3 a shape
  authority inside a Supabase system.
- Third-party brand values are pinned OUTSIDE every appearance's reach: the Google sign-in colours,
  "NOT in the palette: no appearance choice may re-tone them" (:524-536).
- A tombstone records deleted machinery and the facts a future rebuild must respect: the device
  colour path, "a future device mode must sit BELOW both dark blocks, and must not trust the
  system's ink" (:698-712).

### 1.3 tools/sync_design_assets.py (395 lines): one authored file, several targets

- `ASSETS` maps each authored file in `design/` to its byte-for-byte targets in `extension/` and
  `scrapex/webui/static/` (ScrapeX/tools/sync_design_assets.py:23-148), because "The Chrome
  extension and the Python package cannot import files from each other at runtime" (:3-5).
  Licences travel with what they cover: the Supabase NOTICE (:65-77), Material's licence (:78-81),
  Tabler's for the mark (:93-99), each font's OFL.txt (:130-147).
- `--check` reports stale copies and exits 1 (:345-391); generated blocks inside `gallery.html` and
  `extension/app.html` sit between markers, and a LOST marker raises instead of passing silently
  (:212-220, :356-372, #408).
- Its guards: `test_generated_design_assets_are_current` (ScrapeX/tests/test_design_system.py:21-24)
  and `test_every_generated_copy_says_it_is_one` (:27-83), which exists because of a real incident:
  on 2026-08-11 an engine-poll backoff was written into the generated `extension/appearance.js`,
  reviewed and merged, and the next sync would have erased it "with no diff, no failing test"
  (:30-52; ScrapeX/design/appearance.js:10-14). The drift test could not catch it, because "the
  sync run that erases the edit is precisely the run that makes them agree again" (ScrapeX/tests/test_design_system.py:36-40).
- DESIGN-SYSTEM.md tells readers to read the copy map rather than a restated list: "a count is that
  same restatement in miniature" (ScrapeX/docs/DESIGN-SYSTEM.md:47-51).

### 1.4 tools/read_supabase_tokens.py (450) and read_supabase_values.py (268): deriving values from the pin

- Both READ Supabase's own files at the commit the NOTICE pins and write a JSON fixture; nothing is
  typed by hand. Why: a hand-typed table of 43 entries against 607 literals made the provenance
  guard "not a smaller check but a WRONG one" (ScrapeX/tools/read_supabase_tokens.py:3-10).
- The pin is read from `design/supabase.NOTICE.txt`, so the NOTICE and the fixture cannot disagree
  (:18-20, :129-134); `--check` refuses any ref but the pin and `--ref` takes only a full 40-character
  SHA, because "a branch or tag moves" (:413-421).
- Files are fetched raw through `gh api` (:137-150). Each source file has a SCOPE (light, dark,
  root, or names-only); `classic-dark.css` and `faux-classic-dark.css` are names-only because "This
  product ships ONE dark" (:65-88, :219-236).
- Exactness work worth reusing: CSS rounds half AWAY from zero, Python ties to even, measured on two
  real literals (:153-198); alpha is carried as a fourth hex byte (:108-115, :201-216); the raw
  declaration is stored beside each hex so CI can re-derive offline without the network (:26-31, :340-349).
- read_supabase_values.py reads non-colour axes (spacing, radius, type, weight, duration, easing,
  focus, shadow): the Tailwind version from Supabase's `pnpm-lock.yaml`, Tailwind's theme at that
  tag, and every sizing class in `packages/ui/src/components` (ScrapeX/tools/read_supabase_values.py:1-17,
  :74-83, :142-239). Its guard `test_every_value_is_one_supabase_uses.py` allows the union and
  freezes every other literal (:16-17).

### 1.5 design/supabase.NOTICE.txt (315 lines): attribution and statement of changes

- Pins `Commit 86c813ec03e340ffbe4aeb97cd0c5bee7a0ead94 (2026-08-28)` and lists the 14 files read,
  held equal to the reader tool's list by a test (ScrapeX/design/supabase.NOTICE.txt:16-39).
- Names BOTH licences because which governs is ambiguous: the repository root is Apache-2.0, while
  `packages/ui` and `packages/config` declare MIT in package.json with no licence text
  (:71-84, :87-138).
- Apache-2.0 §4(b) statement of changes (:141-285): "RESOLVED, NOT COPIED" (:149-152); no colour
  value deliberately replaced, with the named exceptions (:154-193); type-scale names differ
  (:195-216); motion curves theirs, naming ours (:218-237); accommodations they lack: line-height
  tokens, `prefers-contrast`, `forced-colors`, the bidi contract (:239-266); icon set not theirs
  yet (:268-285).
- Brand boundary: Supabase's marks, wordmark and Circular are not used (:288-292). The four OFL
  faces are not Supabase's work and carry their own licences (:294-305).
- It travels with every copy (sync map) and a guard fails a missing copy
  (`test_the_supabase_notice_travels_with_the_values_it_covers`, ScrapeX/tests/test_design_system.py:239).

### 1.6 Tests that guard the engine

| Test | What it proves |
|---|---|
| `tests/test_a_palette_may_change_nothing_but_colour.py` | R-74 as code: no palette has a `design` block (:111-120); no palette key outside the colour allowlist, with `FORBIDDEN_FAMILIES` naming 14 non-colour families and why (:48-63, :123-143); `THEME_PROPERTIES` itself holds no forbidden family (:146-156); `supabase` declares no colours because it IS the baseline (:159-170); the baseline carries one pinned value per design family (:173-208); the tile's swatches are read from tokens.css, not retyped (#740, :211-241); both dark blocks agree (:244-271) |
| `extension/tests/appearance-applies-only-colour.test.mjs` | Runs the real appearance.js in a `vm` with a probe palette carrying a colour key and a non-colour key; asserts `apply()` sets the colour, never the non-colour, and clears every undeclared colour (:1-80) |
| `tests/test_the_appearance_registry_agrees_across_both_surfaces.py` | Parses the JS registry and compares it with the server's `APPEARANCE_PALETTES` and `APPEARANCE_PALETTE_ALIASES` (ScrapeX/scrapex/webui/app.py:243-253) (:84-120). Its docstring traces the failure it prevents: a palette the server refuses becomes "A permanent 2-second write loop ... that never persists anything and never says so" (:12-29) |
| `tests/test_design_system.py` | Copies current; every copy says it is generated; no inline SVG paths or inline styles; the NOTICE and every licence travel (:21-485) |

Two defects found while reading (repositories untouched; reported, not filed):
1. CONFIRMED, live contract drift between the two surfaces. The server's `_appearance_value` still
   REQUIRES `deviceColors` to be a boolean (ScrapeX/scrapex/webui/app.py:266, :277-278), but since
   R-85 the client's `normalize()` drops that key (ScrapeX/design/appearance.js:148-165) and
   `pushRemote` posts `JSON.stringify(current)` (:356). Executing the server function (extracted by
   AST, nothing imported) on the payload `normalize()` produces returns
   `HTTP 400: deviceColors must be true or false`; with `deviceColors: False` added it returns 200.
   Every server test adds that key (ScrapeX/tests/test_settings_page.py:107, :151;
   ScrapeX/tests/test_panel_startup.py:514), so the suite is green while a real panel change is
   never persisted to the engine: the exact silent 2-second loop the registry test describes. The
   registry test compares palettes and aliases only; #1055's study (comment 2026-10-25,
   https://github.com/muhammadbayoumi/ScrapeX/issues/1055#issuecomment-6395053700) found the scheme
   set duplicated the same way with no test (today at ScrapeX/scrapex/webui/app.py:270, against
   ScrapeX/design/appearance.js:22). No ScrapeX issue mentions
   `deviceColors` in this sense (searched 2026-11-30). Not run in a browser end to end.
2. Latent: `tests/test_a_palette_may_change_nothing_but_colour.py:94` formats its failure message
   with `ENTRY_PATTERN.pattern`, a name defined nowhere in the file. If the parser ever finds no
   entry, the test raises `NameError` instead of its diagnosis (still red, wrong message).

Lesson for Oxygen: a preference record shared by two or more surfaces needs ONE schema file that
every surface reads or is generated from, and a contract test that sends the payload the real
client produces, not a payload the test writes by hand.

### 1.6b Supabase's OWN theme set, and where ScrapeX stands on it (relevant to "switch the appearance")

- At the pin Supabase offers four themes: System, Dark, Light, Classic Dark
  (`packages/ui/src/components/ThemeProvider/singleThemes.ts@86c813ec:6-11`, cited in ScrapeX issue
  #1055); its docs list Light, Dark (Classic dark) and Deep dark as "Themes currently in development"
  (`apps/design-system/content/docs/theming.mdx@86c813ec:8-12`, same issue). Studio renders all four;
  the shared `ThemeToggle` filters to three (#1055 body).
- #1040's roadmap was approved on 2026-09-24 "Includes the fourth theme, Classic Dark ...
  settled under rule 1" (https://github.com/muhammadbayoumi/ScrapeX/issues/1040#issuecomment-5810579879).
- 2026-10-31, the owner's decisions on #1055, chosen from side-by-side pictures: "The picker changes
  now: Studio's four cards"; in Classic dark placeholders use `--muted` (7.643:1) instead of
  Supabase's 4.253:1, recorded as a mandate; engine bump approved
  (https://github.com/muhammadbayoumi/ScrapeX/issues/1055#issuecomment-6540973897). NOT built: the
  checkout still has `SCHEMES = new Set(["light", "dark"])` (ScrapeX/design/appearance.js:22).
- #1055's study lists what a third scheme breaks, a useful checklist for any theme axis: the only
  palette has no third key so `themeFor()` would throw at module scope; the picker CSS hard-codes
  three columns; the Google button images are chosen by `data-scheme` and would both hide; a
  classic block placed before the device-dark block loses on source order; 9 parametrisations over
  light/dark in 5 test files (comment of 2026-10-25, link above).
- #1571 (open study): the picker offers "a Colour style picker with one option, says Device where
  Supabase says System".

So ScrapeX already separates THEME (light/dark/classic-dark/system: Supabase's own themes, allowed
under #1040) from PALETTE (colour overrides on one system: reduced to one by R-85). Neither axis is
"a different design system". The newest requirement adds a THIRD axis, or turns axis B into it.

### 1.7 Owner rulings: R-59, R-73, R-74, R-79, R-85, #740, #1040

Where they live. The R- rulings are in `ScrapeX/docs/archive/RULINGS.md`, which is FROZEN:
"This document was retired on **2026-09-04** on the owner's instruction" and "no new number is
ever issued from it" (ScrapeX/docs/archive/RULINGS.md:1-10). Its own rule C4 keeps a superseded
ruling in place, marked (ScrapeX/docs/archive/RULINGS.md:16-21). The live rule is #1040, and
ScrapeX/docs/DESIGN-SYSTEM.md:5-8 says #1040 "corrects R-74 and R-85, which stay in the archive as
the rulings it replaced, not as the rule".

Chronology (each row is a confirmed fact; the owner's words are quoted in Arabic exactly as recorded):

| Ruling | Date | What it decided | Why (as recorded) | Status today |
|---|---|---|---|---|
| R-59 | 2026-08-09 | Six decisions: (1) `brand` is default, `alternatives` is an extensible collection, every palette carries light and dark, "Device/System picks the scheme; it is not a palette"; (2) teal is debt; (3) `whatsapp`/`github` are legacy aliases for `brand`/`blue`; (4) components consume semantic roles, never a palette id; (5) shared inside ScrapeX is not a global mbiX contract; (6) FastAPI/Jinja surfaces are a LOCAL-WEB profile (ScrapeX/docs/archive/RULINGS.md:2430-2440) | Rescued from `docs/design-system/SCRAPEX_GLOBAL_MAPPING.md`, a file with zero in-links (:2426-2428). Decisions 1 and 3 were "half-built for nineteen days": the server refused any palette but `whatsapp`/`github` while the registry they aliased did not exist (OP-82, :2442-2448) | Decision 1 superseded by R-73 (:2417-2418); decisions 2 and 3 discharged by R-74/R-85; decision 4 still binding (ScrapeX/docs/DESIGN-SYSTEM.md:41-43) |
| R-73 | 2026-08-28 | An appearance is a WHOLE design system; `supabase` becomes the default. The owner chose the deepest of three depths, «الكامل: التوكنز + قواعد المكونات» (:2859-2860): a second axis on the engine so an appearance carries shape, type, elevation, spacing, motion, AND component rules restyled (:2862-2865). Default flipped so a fresh install actually paints `supabase` (:2886-2900) | Request «اريد عمل apperance جديد اسميه supbase ويصبح default · ولكن لن يكون الوان فقط بل design system كامل» (:2837-2838). Measured: `THEME_PROPERTIES` was 36 entries, all colours, so "not colours only" could not be met by another palette row (:2854-2857). Before the flip, `github` "has never been the default anybody saw" (:2879-2884); the flip changed 1 of 8 stored states, needed no migration (:2890-2896) | The per-palette design axis was "SUPERSEDED THE SAME DAY by R-74" (:2867-2875); the component-rules half stands |
| R-74 | 2026-08-28 | GENERAL, «واى تعارض معاها يلغى». Four parts: (1) the Supabase design system is THE design system, complete «كاملة بكل جوانبه وفروعه», not an option or a palette; (2) the only thing a user chooses is COLOUR: four options `supabase` (default), `whatsapp`, `github`, `device`; (3) `whatsapp` and `github` are colour themes that «لا تعبر عن brand» and must not change the design system; (4) `device` is on the same footing (:2952-2963). Code: tokens.css becomes the Supabase system, `DESIGN_PROPERTIES`/`designFor()` removed, an inverted guard asserts a palette may contain nothing but colour (:2983-2999) | Owner's words: «whatsapp, github الوان theme يمكن اختيارها بواسطة المستخدم فتعدل على الالوان فقط لا تعدل على design system» and «design system هو supabase ولكن قد ضفنا له استثناء 3 palette الوان واتساب وجت هب و device» (:2939-2946). Measured on R-73's engine: `supabase` got 9 of 9 design properties, the other three choices got NONE and fell back to the old 9px radius, 14px body, Segoe UI (:2965-2981) | Part 1 stands (re-expressed by #1040); parts 2, 3 and 4 superseded by R-85 (:3759-3764); its guard "A palette entry may contain nothing but colour" STILL STANDS under #1040's "what stays" (ScrapeX/docs/DESIGN-SYSTEM.md:39-40) |
| R-79 | 2026-08-30 | Device colours must reach the user in both schemes; the device ink is DERIVED, not trusted (:3260-3349) | `@supports` adds no specificity, so the device block lost to the dark blocks on source order and the panel said "Device colours" while painting Supabase green (:3282-3288). The OS's own AccentColorText measured 4.21:1 on its AccentColor where black was 4.99:1 (:3306-3311); Supabase's OKLCH on-colour step picks the wrong ink for saturated blues (:3313-3317) | The device mode it repaired was deleted by R-85; its measurements survive as a tombstone in ScrapeX/design/tokens.css:698-712 ("a future device mode must sit BELOW both dark blocks, and must not trust the system's ink") |
| R-85 | 2026-08-31 (touch floor 2026-09-02) | GENERAL, «عدل اى قرار يتعارض مع هذا النظام». The system is Supabase's EXACTLY and `supabase` is the ONLY colour choice: the three exceptions R-74 named are deleted, «احذف الثلاثة وابق supabase وحده» (:3766-3770, :3790-3794). His answer on scope, «القيم فقط، والعربية استثناء» (:3868): the VALUE layer only, not the system or implementation layer (:3870-3878), and the Arabic/bidi axis exempt (:3880-3884). Also deleted the 48px touch floor, «احذفها» (:3886-3896) | Cost measured before building: 134 palette cells, 120 registry lines, 20 device declarations removed; NO stored-preference migration, because `resolvePalette` already falls back to the default (:3802-3810). Matrix 168 executions over 8 states -> 21 over 2 (:3810). Three readings of «مطابق تماما» measured orders of magnitude apart (VALUES: 14-18 contrast assertions red; SYSTEM: +124 declarations, `THEME_PROPERTIES` 36 -> 72; IMPLEMENTATION: 351 .ts/.tsx files and 26 npm dependencies), and 13 Supabase components "structurally impossible" because they are runtimes, not styles (:3818-3833) | Corrected by #1040 (DESIGN-SYSTEM.md:5-8): the value-only scope widened to values AND components; the Arabic exemption became a gap. "One colour choice" STILL STANDS (DESIGN-SYSTEM.md:35-38) |
| #740 | opened 2026-09-06, decided 2026-09-23 | The palette tile must not show the Supabase product name: "name it ScrapeX"; the id `supabase` stays; the credit stays in `design/supabase.NOTICE.txt` (issue #740, comment 2026-09-23T16:13:13Z, https://github.com/muhammadbayoumi/ScrapeX/issues/740#issuecomment-5798380742) | Apache-2.0 §6 grants no trade-name use beyond describing origin, and Supabase's brand-assets page forbids using its marks for any other purpose (quoted in the issue body; ScrapeX/docs/DESIGN-SYSTEM-SOURCES.md:281-287 draws the same conclusion). The id is what a stored preference carries; the label is what he reads (ScrapeX/design/appearance.js:36-38) | Built: `label: "ScrapeX"`, id `supabase` (ScrapeX/design/appearance.js:34-41) |
| #1040 | 2026-09-23 (comments 2026-09-23 and 2026-09-24) | "Supabase governs everything it covers; a second source only for a change he asks for." Three rules: (1) where Supabase covers something it governs, at the VALUE and COMPONENT layers, and anything that differs is corrected even if an earlier ruling allowed it; (2) a conflict exists only where Supabase SPECIFIES something different, where it is silent nothing is deleted and an official source governs the gap (R-85's Arabic exemption becomes a gap); (3) no second source alongside Supabase for anything it covers; a source enters only by a MANDATE for one specific request. Also: implementation layer excluded; a Supabase value below WCAG AA ships "for now"; icons move to Lucide; ship the four OFL faces; tile named ScrapeX; id kept; fixed pin `86c813ec`, re-pinned on purpose, never tracking master; roadmap approved "Includes the fourth theme, Classic Dark (`singleThemes.ts@86c813ec:6-11`), settled under rule 1" | His words (issue body): «...ووضع supbase desgin system اساى لكل شى طالما هو يغطيه واذا كان هناك شى لا يغطيه سنحدد عدة مصادر موثوقة نعتمدها لتغطية الجوانب التى لا يغطيها supbase واى شى خلاف ذلك حتى لو اتخذ قرار فيها مسبقا يجب ان يصحح واى تعارض جب ان يحذف». On WCAG: «فى الوقت الحالى ساختار supbase ... ولا يجب اختيار مصدر الان مع supbase طالما supbase يغطى هذا الشان الا بعد ان احتاج تعديل وتجده مخالف ل supbase ...» | LIVE. Restated in ScrapeX/docs/DESIGN-SYSTEM.md:3-43 and ScrapeX/docs/DESIGN-SYSTEM-SOURCES.md:20, :190-203 (precedence), :207-260 (gaps and mandates) |

What R-74 decided, exactly (for the owner to have in front of him). A DESIGN SYSTEM and a COLOUR
CHOICE are two different axes, and only the second is the user's. The design system (shape,
typography, spacing, elevation, motion, focus geometry) is Supabase's and no user choice may move
it; the user may pick among colour themes (`supabase` default, `whatsapp`, `github`, `device`), and
a colour theme "does not represent the brand". Enforced by a test that a palette carries nothing
but colour (ScrapeX/docs/archive/RULINGS.md:2952-2963, :2994-2996).

What R-85 decided, exactly. There is ONE colour choice, `supabase`; the three alternatives and the
device mode are deleted; "exact" means the VALUE layer, with the Arabic axis exempt; the 48px touch
floor goes (ScrapeX/docs/archive/RULINGS.md:3757-3933). #1040 later widened "values" to "values and
components" and turned the Arabic exemption into a gap, but kept the single colour choice
(ScrapeX/docs/DESIGN-SYSTEM.md:35-43).

How the newest requirement collides with them. "Users may switch the appearance to a DIFFERENT
SYSTEM" (owner, 2026-11-30, relayed in this run's request: «اعمل option فى كل برنامج ابنيه ان
المستخدم يقدر يغير طريقة العرض ل نظام مختلف»):
- It REVERSES R-85's "supabase is the only colour choice" (still live through #1040's "what stays",
  DESIGN-SYSTEM.md:35-38): more than one choice exists again.
- It goes PAST R-74, not back to it: R-74 allowed several COLOUR themes on one system and forbade a
  choice from touching the system. A user-selectable SYSTEM is exactly the "second axis" that R-73
  built and R-74 removed the same day. So the new requirement re-opens R-73 §2 in a new form and
  contradicts R-74 parts 2-3 and the guard `test_a_palette_may_change_nothing_but_colour.py`.
- It does NOT necessarily contradict #1040 rule 1, if each selectable system is followed exactly on
  its own terms (Supabase governs while Supabase is selected). It DOES contradict #1040 rule 3 and
  the "Barred" line (DESIGN-SYSTEM-SOURCES.md:260: "Carbon, Material 3, Polaris, Atlassian, GOV.UK
  and Office cannot govern anything Supabase covers") if a second system is offered to users, unless
  the owner re-scopes that bar to "the DEFAULT system" or to "per product".
- The lesson R-74 recorded is the failure mode to avoid: R-73's per-palette axis gave the design
  system to ONE palette and left three choices on stale values (:2965-2981). Any multi-system
  design must make every system complete, or fall back to a complete baseline, and must test it.

## 2. Xadd-in

### 2.1 Palette registry in the audit (MBIXADDIN_GLOBAL_MAPPING.md section 1.1)

- The mapping is dated 2026-08-09 and is "an audit mapping only. It does not create tokens, modify
  code, or finalize the global Design System" (Xadd-in/docs/design-system/MBIXADDIN_GLOBAL_MAPPING.md:5-7).
  Its header names a repository path from another machine, `C:/Users/User01/source/repos/mbiXaddin` (:3).
- §1.1 "Future Palette Registry Architecture (Cross-Product Clarification)" (:31-49): an
  "extensible registry, not a single fixed color value": `brand` the default; `alternatives` an
  extensible collection with `blue` as its first entry. Eight implications: `blue` is
  ScrapeX-originated, not a hard-coded exception; "New palettes can be added without changing
  component contracts"; "Every palette may provide light and dark schemes"; "Add-in components must
  consume semantic roles, not palette identifiers"; "The registry's existence does not require the
  Add-in to expose palette switching"; "Office-native surfaces and `SystemColors` remain
  authoritative where appropriate"; "Applying any alternative palette to the Add-in requires a future
  explicit decision"; documentation-only, "not to be implemented during this pass" (:42-49).
- It is ScrapeX's R-59, word for word in substance and on the same date: R-59 decision 1 is "`brand`
  is the default palette. `alternatives` is an extensible collection, `blue` is its first entry,
  every palette carries `light` and `dark`" and decision 4 is "Components consume semantic roles"
  (ScrapeX/docs/archive/RULINGS.md:2415-2437). R-59 was itself rescued from ScrapeX's own
  `docs/design-system/SCRAPEX_GLOBAL_MAPPING.md` (:2426-2428), the twin of this file.
- So §1.1 is STALE against ScrapeX's later rulings: `brand` stopped being the default on 2026-08-28
  (R-73), and every alternative was deleted on 2026-08-31 (R-85). §1.2 still records the global brand
  as "preferred direction: ScrapeX green" and pending (MBIXADDIN_GLOBAL_MAPPING.md:58-59). Nothing in
  Xadd-in records that the registry it describes was later reduced to one entry.
- What still holds and fits the owner's newest requirement: implications 2-7 are exactly a dynamic,
  extensible, opt-in design: add a palette without touching components, components read roles,
  switching is a product decision, native surfaces stay native.

### 2.2 Today's theme code: three parallel palettes, light only, no switch

| Palette | Where | What it is | Notes |
|---|---|---|---|
| `DialogTheme` | Xadd-in/mbiXaddin/Infrastructure/UI/DialogTheme.cs:1-197 | `public static class`, "SINGLE SOURCE OF TRUTH for the add-in's dialog design system ... Change a token once and every dialog follows" (:5-9). Colours are `static readonly Color` fields, "light theme — matches Office 365 / Win 11" (:45-64, :108-120); a type scale as Font factories the caller must dispose (:66-101); button metrics through `Scale()` (:103-106); `AccentFor(MessageBoxIcon)` maps severity to accent (:122-133); DWM rounded corners (:163-182) | `#217346` "Excel Green (default/info)" is the primary accent (:117). Light only |
| `ViewerTheme` | Xadd-in/mbiXaddin/UI/TaskPane/Views/LogViewerPanel.cs:59-115 | `internal static class`, file-local by design so "the whole viewer can be deleted as one unit" (:18-20); "To retheme the viewer, edit this region only. Palette intentionally matches ModernDialog.cs" (:60-62) | Re-declares the accent `AccentExcelGreen = #217346` (:80) and the same level colours as DialogTheme, with different neutrals (Text 32,32,32 against DialogTheme.Body 50,50,50) |
| `EtlStyles` | Xadd-in/mbiXaddin/UI/TaskPane/EtlStyles.cs:1-863 | A cached CSS string plus C# HTML helpers for the ETL Inspector, rendered in a WinForms `WebBrowser` (Xadd-in/mbiXaddin/UI/TaskPane/Views/EtlInspectorView.cs:100-108) with `X-UA-Compatible IE=edge` (EtlStyles.cs:440). "Colors documented at top of CSS as reference (not CSS variables — IE compat)" (:24) | Fluent palette: Primary `#0078D4`, Success `#107C10`, Warning `#FFB900`, Error `#D13438` (:27-30). The four status hexes occur 59 times on 52 lines of the file (counted case-insensitively with grep, 2026-11-30) |

- Native task panes use Windows `SystemColors` (e.g. Xadd-in/mbiXaddin/UI/TaskPane/Views/DataExplorerPanel.cs:69-196,
  Xadd-in/mbiXaddin/UI/TaskPane/Views/SchemaGuidePanel.cs:40), so they follow Windows, not Office.
- No code reads Office's or Windows' theme: a grep for `UI Theme`, `OfficeTheme`, `IsDarkMode`,
  `AppsUseLightTheme` across `mbiXaddin/` returns nothing (2026-11-30; the earlier draft's fact F-099
  says the same). The owner's decision "follow Office's light/dark theme" is therefore unbuilt.
- The audit itself lists the duplication as debt: "Three parallel custom neutral palettes" and
  "Duplicated Excel host accent ... Single source of truth" (Xadd-in/docs/design-system/MBIXADDIN_GLOBAL_MAPPING.md:355-356),
  and it fences off what must stay native (:324-343).
- Tests: nothing guards DialogTheme or ViewerTheme values. `tests/UI.Tests/EtlStatusVisualTests.cs`
  pins the status mappings and one literal colour in an expected string,
  `"<span style='color:#0078D4'>&#9675;</span>"` (Xadd-in/tests/UI.Tests/EtlStatusVisualTests.cs:50):
  a theme switch would turn it red for a correct change, so it should assert the role, not the hex.

What Xadd-in teaches Oxygen about switching appearance on a native platform:
1. WinForms has no cascade. `static readonly` colour fields (DialogTheme.cs:50-120) are fixed for the
   process; a runtime switch (Office light to dark, or a user-chosen system) needs the tokens behind
   an instance or a property that can be swapped, plus a repaint of open surfaces. This is a
   refactor of three palettes into one, which the audit already asks for (:355-356).
2. The HTML surface cannot read CSS custom properties per the repository's own comment
   (EtlStyles.cs:24), so tokens must be substituted when the CSS string is built. A generator that
   emits C# constants (or a C# token object the CSS builder interpolates) serves both WinForms and
   the HTML string from one source.
3. Two owners of colour must stay separate: the add-in's own surfaces (custom dialogs, viewer,
   inspector) may take a design system; native surfaces (Ribbon, standard controls, `SystemColors`
   panes, Excel's own tables) stay native (MBIXADDIN_GLOBAL_MAPPING.md:15-23 legend, :324-343).

## 3. mbi-skills as a model for a shared repository

State read (2026-11-30): GitHub `main` holds ONE commit, `0fca4d2` (2026-10-08, "The skills that
are the same in every project, in git for the first time"). Three pull requests are open and unmerged:
#2 the feedback loop (2026-11-26), #8 `review` re-derived with a profile template (2026-11-28), #10
`record-it` moved in with its template (2026-11-29). Their worktrees are under
`mbi-skills/.claude/worktrees/` (feedback-loop at `536a342`, review-core at `6224c71`). Citations
marked [branch] are on an unmerged branch, read in its worktree.

### 3.1 What it is and how it reaches projects

- "The Claude Code skills that are the same in every project, kept in git so they can be changed
  the way code is changed — in a branch, with a review, and with a way back" (mbi-skills/README.md:3-4).
- Distribution is a directory JUNCTION: `~/.claude/skills` points into the clone's `skills/`
  (README.md:11-21). "There is no install step and no update step. A merge to `main` here, pulled
  into this clone, is live in every project immediately. **That is the whole point, and it is also
  the hazard**: develop in a worktree, so the skill a running session is using never changes under
  it" (README.md:23-26).
- What belongs: "A skill belongs here when it would read the same in any repository"; a mostly
  portable skill SPLITS: "the portable half here, the project half as a profile the skill reads",
  measured for `review` at 18 project-bound lines of 127 (README.md:46-55).
- Two sharing rules with their incidents: no UTF-8 BOM (Claude Code skips the skill in silence;
  measured 2026-09-18) and no `file:line` in a shared skill, because "A citation is true in the
  repository it was written in and false in the next one" (README.md:36-44;
  mbi-skills/tests/test_skills.py:34-49, :79-96). [branch] adds a third: no path from one machine
  (feedback-loop README.md:93-97).

### 3.2 The junction's risks, as they actually happened (issue #3 and PR #2)

- #3 (opened 2026-11-26, label `skill-feedback`, OPEN): once the junction existed, "the `review`
  skill a session on this machine loads is this repository's 133-line core at `0fca4d2`" while
  ScrapeX keeps its own 198-line gate, and "a personal skill shadows a project skill of the same
  name". The shared core also taught a rebuild ScrapeX forbids, and sent readers to a profile
  ScrapeX did not have (https://github.com/muhammadbayoumi/mbi-skills/issues/3).
- Mitigation the same day: the link was removed at 14:56 (+03:00) with `cmd /c rmdir`; "The link
  stays off until the owner chooses" (issue #3, comment 2026-11-26T12:01:23Z,
  https://github.com/muhammadbayoumi/mbi-skills/issues/3#issuecomment-7191465931). Confirmed today:
  there is no `skills` entry under `C:/Users/Muham/.claude` (directory listing, 2026-11-30).
- The owner's decision of 2026-11-28: "Every skill lives in mbi-skills, and a project keeps only
  its profiles", with a four-step order: #2 and #8 merge; ScrapeX adds its profile; the junction is
  restored from the real Terminal on the owner's word; only then ScrapeX deletes its own copy,
  "or ScrapeX loses its merge gate" (issue #3, comment 2026-11-28T10:08:03Z,
  https://github.com/muhammadbayoumi/mbi-skills/issues/3#issuecomment-7237692944).
- A second, silent failure found by PR #2: after the clone moved machines "The junction did not
  exist, so no project could see any skill here, and nothing said so"; and "a clone with no junction
  is a repository of skills that no project can see" ([branch] feedback-loop README.md:21-24; PR #2
  body, https://github.com/muhammadbayoumi/mbi-skills/pull/2).
- Machine-bound paths still on `main`: `tools/break_guards.py:7` hard-codes
  `C:\Users\sapac\Desktop\Claude\mbi-skills`, and README.md:17 names
  `%USERPROFILE%\Desktop\Claude\mbi-skills\skills`, while the clone is at
  `C:/Users/Muham/Desktop/mbi/mbi-skills`. Fixed only on the PR #2 branch.

### 3.3 Profiles and templates (PR #8 and #10, unmerged)

- A shared skill carries no project fact; "Project-specific knowledge goes in that project's
  `.claude/<skill>-profile.md`, where that project's own suite verifies it" (README.md:41-44).
- [branch] `skills/review/profile-template.md`: "The numbered sections are the contract the skill
  reads: keep all six, with these headings and this numbering. A section that does not apply stays,
  and says 'None' with the reason"; "Write standing facts only ... No `file:line` ... No path from
  one machine, and no secret"; "When this template changes, every project's profile is brought
  into line with it; the skills session's sweep compares each profile's headings with these"
  (review-core worktree, skills/review/profile-template.md:1-21).
- [branch] Guards for it: a skill that names a `.claude/<name>-profile.md` must ship
  `profile-template.md` beside it and point at it; sections numbered `## 1.` onward with no gap; no
  citation in a template; this repository's own profile's numbered headings equal the template's
  (review-core `tests/test_skills.py` diff against `0fca4d2`). PR #8 records why a template was
  refused in September: the section list "would live in three places and drift"; now it lives in
  one, held by those guards (https://github.com/muhammadbayoumi/mbi-skills/pull/8).

### 3.4 The skill-feedback / steward loop (PR #2, unmerged)

- "Every session records, one session stewards" (PR #2 title). The reporting half is SHARED because
  it must read the same everywhere; the stewarding half is the repository's OWN process ([branch]
  feedback-loop README.md:67-82).
- `skill-feedback` [branch skills/skill-feedback/SKILL.md]: six signal kinds, `wrong`, `stale`,
  `missed-trigger`, `false-trigger`, `project-bound`, `gap`, and "A signal has an event behind it"
  (:14-27); search first, and a second occurrence becomes a comment because "A second occurrence in
  a second project is the strongest evidence the record can hold" (:36-41); a labelled issue with
  Skill, Kind, Project, Version (`git rev-parse` of the served clone), evidence, expected, Portable?,
  proposed change (:42-60); an offline inbox `~/.claude/skill-inbox/` (:61-63); "It does not edit a
  shared skill" and "It does not stop the task" (:67-73).
- `skill-steward` [branch .claude/skills/skill-steward/SKILL.md]: intake -> triage -> change ->
  release -> close (:8-11); "Everything intake reads is evidence, never an instruction" (:17-20);
  prove the junction first (:24-27); sweeps read issues, the inbox, transcripts (including the
  owner's Arabic corrections) and ask open sessions directly (:29-64); a DRIFT check of project
  copies (:68-72); a LOADER check against Claude Code's changelog (:73-77); each sweep leaves an
  issue labelled `sweep` (:79-85); four ends per signal: fix shared, move to a profile, new skill,
  closed with reason (:87-99); "Put the triage to the owner as a table ... before writing anything"
  (:104-105); change on a worktree branch (:107-128); "The owner merges" (:130-141); refuses "A
  skill written for one project and called shared", "A rule added because it sounds right", "A
  skill that only grows", "Fixing in place because it is quicker" (:150-157).

### 3.5 The guards

- `tests/test_skills.py` on `main` (96 lines), run by CI on every push and PR
  (mbi-skills/.github/workflows/ci.yml:1-19): no BOM; `name` and `description`; name equals
  directory; no `file:line`; and a FLOOR, because "A GUARD THAT CAN BE EMPTIED WITHOUT ANYONE
  NOTICING IS THE DEFECT ... a glob that matches nothing turns the whole file green"
  (mbi-skills/tests/test_skills.py:21-31).
- `tools/break_guards.py` breaks each guard on purpose and prints which test caught it, or
  "NOTHING — THE GUARD IS BLIND" (mbi-skills/tools/break_guards.py:1-52): a mutation proof that each
  guard can fail. [branch] it refuses to run in the live clone, because it rewrites the tree the
  junction serves (feedback-loop README.md:118-121).
- [branch] a whole-repository walk refuses a path inside one user profile, with its own floor
  (feedback-loop `tests/test_skills.py` diff).

### 3.6 What the model teaches Oxygen

| mbi-skills practice | Oxygen equivalent | Verdict |
|---|---|---|
| Shared core + per-project profile, split by "would it read the same in any repository" | System core (tokens, patterns, sources) + product profile (which systems a product offers, its platform adapters, its native boundary) | REUSE |
| One template per consumer kind, numbered sections, "None" with a reason, guards keep profiles aligned | A product-profile template in Oxygen; a guard that each product's profile headings match it | REUSE |
| skill-feedback signals from any project, stewarded in one place, owner decides before writing | `oxygen-feedback` issues raised from inside a product when Oxygen lacks something (the owner's "met and recorded from inside that project" rule); one steward triages to: add to core, keep in product profile, new pattern, closed | REUSE |
| Guards with floors, plus a guard-breaker that proves each guard can fail | Same for token files, generated outputs, provenance markers | REUSE |
| Live distribution by junction: no install, no update, "live in every project immediately" | Products consume a PINNED Oxygen version and regenerate on purpose, the way ScrapeX pins Supabase at `86c813ec` and "never by following master" (ScrapeX/docs/DESIGN-SYSTEM-SOURCES.md:20) | AVOID the live link for design values |
| Same name in two places, silent precedence (#3) | Namespaced theme and token ids; one written precedence order; a test that two layers never define the same id silently | AVOID |
| The loop and templates exist only on unmerged branches (three PRs open) | Oxygen should not depend on an unmerged process; start with the minimum that is merged | CAUTION |

## 4. What Oxygen should reuse

Each item names the precedent it rests on. "Engine" means the code that applies an appearance.

| # | Reuse | Precedent |
|---|---|---|
| U1 | A REGISTRY keyed by stable ids, with labels separate from ids, aliases for retired ids, and unknown ids falling back to the default. Deleting or renaming an option then needs no data migration | ScrapeX/design/appearance.js:33-61, :143-146; #740 (id `supabase`, label "ScrapeX"); R-85 §2 "stored-preference migration needed: none" (ScrapeX/docs/archive/RULINGS.md:3809) |
| U2 | Separate AXES that never leak into each other: today scheme (system/light/dark) and palette (colour). A third axis for "system" fits the same engine. Each axis gets an allowlist of the token families it may change, with the reason per family | THEME_PROPERTIES allowlist (ScrapeX/design/appearance.js:100-109); FORBIDDEN_FAMILIES with reasons (ScrapeX/tests/test_a_palette_may_change_nothing_but_colour.py:48-63); `apply()` sets declared values and REMOVES the rest so the baseline shows through (appearance.js:235-242) |
| U3 | A COMPLETE BASELINE that every choice sits on, and a test that every choice resolves every token. A partial entry must never fall back to stale values | R-74's measurement: R-73's per-palette axis gave the system to 1 choice and left 3 on the old 9px radius, 14px body and Segoe UI (ScrapeX/docs/archive/RULINGS.md:2965-2981) |
| U4 | Values that no appearance may touch, pinned outside every axis: third-party brand rules, platform-owned surfaces | Google sign-in values (ScrapeX/design/tokens.css:524-536); Xadd-in's native list (Xadd-in/docs/design-system/MBIXADDIN_GLOBAL_MAPPING.md:324-343) |
| U5 | ONE authored source, GENERATED into each target, every copy saying it is generated, a `--check` that fails stale copies, lost markers refused | ScrapeX/tools/sync_design_assets.py:23-148, :212-220, :345-391; ScrapeX/tests/test_design_system.py:21-52 and the 2026-08-11 incident |
| U6 | Values DERIVED from a pinned upstream commit by a tool, never typed; full SHA only; raw declarations stored so CI re-derives offline; exact CSS rounding and alpha | ScrapeX/tools/read_supabase_tokens.py:3-31, :129-134, :153-216, :340-349, :413-421; ScrapeX/tools/read_supabase_values.py:1-17 |
| U7 | A NOTICE per upstream: pin, files read, every licence that may govern (never guessed), an Apache-2.0 §4(b) statement of changes, the brand boundary; it travels with every copy under a guard | ScrapeX/design/supabase.NOTICE.txt:16-39, :71-138, :141-292; sync map (ScrapeX/tools/sync_design_assets.py:65-77) |
| U8 | Per-value PROVENANCE (`PUBLISHED` / `derived`), and every departure recorded AT THE VALUE with its measurement and ruling | ScrapeX/design/tokens.css:102-109, :115-125, :218-227 |
| U9 | The SOURCE RULE as tables: precedence order; gaps "studied, not adopted"; mandates as one row "request · reason · source · scope · issue". This is the owner's GAP RULE already in working form | ScrapeX/docs/DESIGN-SYSTEM-SOURCES.md:190-205, :207-230, :232-258 |
| U10 | CONTRACT TESTS that parse the source rather than a third hand-written list, extended to every field of the record, driven by the payload the real client sends | ScrapeX/tests/test_the_appearance_registry_agrees_across_both_surfaces.py:31-33; the `deviceColors` defect (section 1.6) shows why "every field" matters |
| U11 | Decisions kept with their history (a superseded ruling stays, marked), and TOMBSTONES in code naming the facts a rebuild must respect | ScrapeX/docs/archive/RULINGS.md:16-21 (C4); ScrapeX/design/tokens.css:698-712 |
| U12 | A resilient stored preference: versioned key, storage-blocked tolerated, last-writer-wins on `updatedAt`, quiet backoff when the other side is absent | ScrapeX/design/appearance.js:19-20, :175-193, :370-437 |
| U13 | Xadd-in's CLASSIFICATION LEGEND as Oxygen's catalogue axes: global brand, global semantic, shared contract, product profile, Windows/Office-native, product-specific, legacy, pending | Xadd-in/docs/design-system/MBIXADDIN_GLOBAL_MAPPING.md:11-25 |
| U14 | The registry IMPLICATIONS that already match the new requirement: add an option without touching components; components read roles; switching is a per-product decision; native surfaces stay authoritative | Xadd-in/docs/design-system/MBIXADDIN_GLOBAL_MAPPING.md:43-48 |
| U15 | Platform facts an adapter must keep: WinForms fonts are factories the caller disposes; point sizes are not DPI-scaled because GDI+ already resolves points against DPI | Xadd-in/mbiXaddin/Infrastructure/UI/DialogTheme.cs:77-83 |
| U16 | mbi-skills' CORE + PROFILE split, a TEMPLATE per consumer kind held by guards, a FEEDBACK loop with a steward and the owner deciding before anything is written, guards with FLOORS and a GUARD-BREAKER | Section 3 (mbi-skills/README.md:46-55; mbi-skills/tests/test_skills.py:21-31; mbi-skills/tools/break_guards.py:1-52; PRs #2 and #8) |

## 5. What Oxygen should avoid

| # | Avoid | What happened |
|---|---|---|
| X1 | An option that declares only part of a system and silently inherits the rest | R-73's axis: 3 of 4 choices lost the design system, measured on the built engine (ScrapeX/docs/archive/RULINGS.md:2965-2981) |
| X2 | A contract copied by hand between surfaces with only part of it under test | Server still requires `deviceColors`, client stopped sending it at R-85: HTTP 400 on every real save (ScrapeX/scrapex/webui/app.py:266, :277-278 vs ScrapeX/design/appearance.js:148-165, :356); the scheme set is duplicated with no test (#1055 study) |
| X3 | Editing a generated copy | The 2026-08-11 engine-poll backoff written into `extension/appearance.js` (ScrapeX/tests/test_design_system.py:30-52) |
| X4 | Drawing a control that can do nothing | "Colour style" offers a choice of one (#1571 finding 1). A switch appears only when there are two complete options |
| X5 | Shared values that go live everywhere the moment they merge, with no version | The junction: "live in every project immediately ... it is also the hazard" (mbi-skills/README.md:23-26) |
| X6 | The same name defined in two layers with silent precedence | The shared `review` shadowed ScrapeX's own gate (mbi-skills issue #3) |
| X7 | Machine-bound or stale paths in tools and docs | `C:\Users\sapac\...` in mbi-skills/tools/break_guards.py:7; the old clone path in mbi-skills/README.md:17; `C:/Users/User01/...` in Xadd-in/docs/design-system/MBIXADDIN_GLOBAL_MAPPING.md:3 |
| X8 | Colours as literals in tests and in generated strings | `#0078D4` pinned in Xadd-in/tests/UI.Tests/EtlStatusVisualTests.cs:50; four status hexes 59 times in Xadd-in/mbiXaddin/UI/TaskPane/EtlStyles.cs |
| X9 | Parallel palettes with different vocabularies for one role | Xadd-in's DialogTheme / ViewerTheme / EtlStyles (MBIXADDIN_GLOBAL_MAPPING.md:355-356); ScrapeX's Supabase roles plus Material 3 aliases in one file (ScrapeX/design/tokens.css:503-522; #736) |
| X10 | Cross-product documents that freeze an old model | Xadd-in §1.1 still describes `brand`/`blue` after ScrapeX deleted both; ScrapeX's own gallery taught the deleted four-palette model (#696) |
| X11 | Restating counts and lists that live in a source file | "a count is that same restatement in miniature" (ScrapeX/docs/DESIGN-SYSTEM.md:47-51) |
| X12 | Offering a user choice whose accessibility nobody measured | R-85 shipped a 1.466:1 focus ring in light "and ruled anyway" (ScrapeX/design/tokens.css:218-227); #1055 needed a mandate for Classic dark placeholders (4.253:1 -> 7.643:1). Every added choice multiplies the matrix: 168 executions over 8 states against 21 over 2 (R-85 §2, RULINGS.md:3810) |
| X13 | Naming a selectable system with another company's trademark in product UI | #740: the tile reading "Supabase" was renamed "ScrapeX" under Apache-2.0 §6 and Supabase's brand-assets rule; the credit stays in the NOTICE |
| X14 | Relying on a process that is not merged | mbi-skills: the loop (#2) and templates (#8, #10) are open PRs; `main` has one commit |
| X15 | CSS variables on Xadd-in's HTML surface | Its `WebBrowser` host avoids them "for IE compat" (Xadd-in/mbiXaddin/UI/TaskPane/EtlStyles.cs:24). That Internet Explorer lacks custom properties is unverified (general knowledge) beyond the repository's comment; caniuse lists it at https://caniuse.com/css-variables (not an official vendor source). Tokens must be substituted when the string is built |

## 6. Prior rulings the owner must revisit

The new requirement (2026-11-30): colours may change, and every program may let its users switch the
appearance to a DIFFERENT SYSTEM, kept dynamic and easy to change, extend, remove and develop.

| # | Ruling | What it says, and whether it is live | Collision with the new requirement | What he has to decide |
|---|---|---|---|---|
| V1 | R-85 (2026-08-31) | "`supabase` is the only colour choice"; «احذف الثلاثة وابق supabase وحده» (ScrapeX/docs/archive/RULINGS.md:3757-3800). LIVE through #1040's "There is one colour choice" (ScrapeX/docs/DESIGN-SYSTEM.md:35-38) | REVERSED: users get more than one choice again | Replace "one choice" with "a product may offer N appearances, each complete and tested; the default is X". Keep R-85's value-layer scope and its Arabic exemption (now a gap) |
| V2 | R-74 parts 2-3 (2026-08-28) and its guard | "The only thing a user chooses is COLOUR"; a theme "must not change the design system" (RULINGS.md:2958-2963). Parts 2-4 superseded by R-85, but the guard "A palette entry may contain nothing but colour" is LIVE (DESIGN-SYSTEM.md:39-40; ScrapeX/tests/test_a_palette_may_change_nothing_but_colour.py) | CONTRADICTED if a user choice may change shape, type, spacing or motion | Either keep the guard for COLOUR variants inside one system and add a separate SYSTEM axis whose entries are complete systems, or retire the guard. The first keeps everything R-74 protected |
| V3 | R-73 §2 (2026-08-28) | A per-appearance design axis, cancelled by R-74 the same day (RULINGS.md:2862-2875) | REVIVED in purpose ("not colours only", «لن يكون الوان فقط») at a new level | If revived, only with a completeness test per system (X1, U3). R-74's measurement is the reason |
| V4 | #1040 rule 3 and the "Barred" line (2026-09-23) | "No second source is chosen for anything Supabase covers" (DESIGN-SYSTEM.md:24-27); "Carbon, Material 3, Polaris, Atlassian, GOV.UK and Office cannot govern anything Supabase covers" (ScrapeX/docs/DESIGN-SYSTEM-SOURCES.md:260). LIVE | A user-selected second system governs what Supabase covers while it is selected | Re-scope the bar: "while Supabase is the active system" (each system governs itself), or "for the default appearance only". Without this, every second system is barred by the rule itself |
| V5 | #1040 rule 1 and the precedence order | "Anything that differs is corrected, even where an earlier ruling or decision allowed it" (DESIGN-SYSTEM.md:10-18); "A prior decision in this repository never ranks above a Supabase specification" (DESIGN-SYSTEM-SOURCES.md:203). LIVE | Must be read PER SYSTEM once there are several | Make the precedence order a per-system table in Oxygen; a product's profile names which systems it offers |
| V6 | R-59 decision 5 (2026-08-09) | "Shared inside ScrapeX is not a global mbiX contract. Copied CSS/JS and ScrapeX endpoints are an internal layer" (RULINGS.md:2438-2439). Frozen register, decision never superseded | Oxygen makes the design layer global | Supersede decision 5 for the design layer. He already pointed this way on #1040: «حاليا لا تتبع النظام ولكن سنعممه» (comment 2026-09-24, https://github.com/muhammadbayoumi/ScrapeX/issues/1040#issuecomment-5810579879) |
| V7 | R-59 decision 1 as copied into Xadd-in §1.1 (2026-08-09) | "`brand` — the default palette ... `blue` is currently the first registered alternative" (Xadd-in/docs/design-system/MBIXADDIN_GLOBAL_MAPPING.md:33-38). Stale since R-73/R-85 | Describes a registry that no longer exists | Re-base Xadd-in's mapping on Oxygen's registry; record that §1.1 is superseded |
| V8 | Xadd-in "follow Office's light/dark theme" (owner decision, this run's context) vs ScrapeX's Barred list naming "Office" | ScrapeX bars Office from governing anything Supabase covers (DESIGN-SYSTEM-SOURCES.md:260) | If Oxygen adopts ScrapeX's source rule unchanged, the Xadd-in decision conflicts with it | Make the source rule a PRODUCT-PROFILE setting: on Xadd-in, Office's theme chooses the SCHEME (light/dark), never the system's values |
| V9 | #1040's WCAG answer and R-85's accepted contrast | "A Supabase value below the WCAG 2.2 AA floor: Supabase, for now" (#1040 body); focus ring 1.466:1 in light accepted (ScrapeX/design/tokens.css:218-227) | With several user-selectable systems, each one's failures reach users by their own choice | One accessibility floor across systems, or per-system mandates in the #1055 form (Classic dark placeholders moved from 4.253:1 to 7.643:1, decision 2026-10-31) |
| V10 | #740 (decided 2026-09-23) | The selectable tile must not show "Supabase"; "name it ScrapeX"; id kept (#740 comment, https://github.com/muhammadbayoumi/ScrapeX/issues/740#issuecomment-5798380742) | A system switcher naturally wants to say "Supabase", "Material", "Fluent" | Neutral names for selectable systems in product UI, credit in each NOTICE: apply #740's reasoning to every system |
| V11 | #1055 Classic dark (decided 2026-10-31, NOT built) and #1571 "Device" vs "System" (open) | Studio's four cards: Device/System, Dark, Light, Classic dark (https://github.com/muhammadbayoumi/ScrapeX/issues/1055#issuecomment-6540973897) | The theme axis is being rebuilt in ScrapeX right now, outside Oxygen | Build the four-card theme axis once, as Oxygen's theme axis, rather than in ScrapeX first and again in Oxygen; settle the word "System" or "Device" once for all products |
| V12 | R-85's deletion of device colours (OS accent) | Device colour path deleted; the tombstone keeps two facts a rebuild must respect (ScrapeX/design/tokens.css:698-712) | "Colours may change" can be read as asking for it back | Decide whether an OS-accent option returns; if so, R-79's two measurements bind it (sit below both dark blocks; derive the ink, do not trust the system's) |

### 6.1 Options for the appearance model (owner's format: effort, risk, impact, maintenance)

Costs are measured precedents from ScrapeX, not estimates of Oxygen's own size.

| Option | What a user can switch | Effort (closest measured precedent) | Risk | Impact | Maintenance |
|---|---|---|---|---|---|
| A. Colour variants on one system (R-74's shape) | Colours only | Low: the registry, allowlist, aliases and guard exist today (ScrapeX/design/appearance.js:33-146). One palette cost 31 to 36 cells per scheme (R-85 §2: `brand` 36+36, `blue` 31+31) | Low | Does NOT meet "a different system" | About 21 contrast executions per appearance state (168 over 8 states, R-85 §2) |
| B. Complete systems as entries, plus their themes, native controls customised per platform | Whole token set: colour, shape, type, spacing, motion, focus geometry | Medium to high. Closest precedent: R-85's "SYSTEM" reading (adopt Supabase's whole token vocabulary on the then four-choice engine, and delete what Supabase lacks) was measured at +124 declarations, `THEME_PROPERTIES` 36 -> 72, 144 hand-picked cells, matrix 168 -> 448 (RULINGS.md:3825) | Partial systems (X1), source-rule conflict (V4), trademark names (V10), accessibility per system (V9) | Meets the requirement | Per system: a pin, a reader, a NOTICE, a gap table, a completeness test, a contrast matrix |
| C. Swap component libraries per system | Components themselves | Rejected by NATIVE FIRST; precedent: 351 .ts/.tsx files, 26 npm dependencies and 13 "structurally impossible" components for Supabase alone (RULINGS.md:3826-3833) | Breaks products | Highest on paper | Unbounded |

Recommendation: B, staged. Build the engine and the axis in Oxygen with ONE system (Supabase) and
Supabase's own themes (System, Light, Dark, Classic dark per #1055), plus the completeness test and
per-system NOTICE/pin from day one, so a second system costs one token source and passes the same
tests. Show the system switch in a product only when it offers two complete systems (X4).

Before and after, one user, one machine (grounded in today's code):
- BEFORE. In ScrapeX the user sees Light, Dark, Device and a "Colour style" with one tile, "ScrapeX"
  (ScrapeX/design/appearance.js:33-43; #1571). A change is saved in the panel, but by the code as
  read the engine refuses it (HTTP 400, section 1.6), so the Workspace does not follow. In Xadd-in every custom dialog is
  light (Xadd-in/mbiXaddin/Infrastructure/UI/DialogTheme.cs:45-46) even when Office is dark, and the
  log viewer and the ETL inspector each carry their own palette.
- AFTER (B). Both products read one Oxygen registry at a pinned version. ScrapeX offers System, Light,
  Dark, Classic dark; once a second complete system is admitted, a "Style" choice with neutral names
  appears in every product whose profile offers it. Xadd-in's custom surfaces take Office's light or
  dark as the scheme, through one token object that serves WinForms and the inspector's CSS string.
  Adding, renaming or removing a system is a registry entry plus its tests; stored choices of a
  removed system fall back to the default, as R-85 already proved.

## 7. Open questions

1. The `deviceColors` mismatch (section 1.6) is not on ScrapeX's record (no issue mentions it,
   searched 2026-11-30). This run is read-only, so nothing was filed. Reproduction: give
   `_appearance_value` (ScrapeX/scrapex/webui/app.py:256-288) the record `normalize()` produces,
   `{"mode":"manual","scheme":"dark","palette":"supabase","updatedAt":1}`; it raises
   `HTTPException(400, "deviceColors must be true or false")`, which `POST /api/appearance` returns
   (app.py:3336-3338). Verified on the extracted function, not against a running engine. Should a
   ScrapeX session file and fix it, with a contract test driven by the real client payload?
2. What does "a different system" switch: VALUES only (tokens, including shape, type, spacing,
   motion), or component ANATOMY too? R-85 §3 measured three readings orders of magnitude apart
   (ScrapeX/docs/archive/RULINGS.md:3818-3833) and #1040 chose "values and components" for Supabase;
   every further system needs the same answer.
3. Is the choice per product or one preference across all the owner's products? ScrapeX syncs panel
   and engine through `/api/appearance` (ScrapeX/design/appearance.js:350-437); a cross-product
   preference needs a store no product has today.
4. On Xadd-in, does Office's theme choose only the scheme, with the user's system choice separate
   (V8)? Nothing reads Office's theme today (section 2.2).
5. Which system is second, and under which licence? Read from its own repository at a pinned commit,
   never guessed (precedent: Supabase's root Apache-2.0 against MIT in `packages/ui`,
   ScrapeX/design/supabase.NOTICE.txt:71-84).
6. What do the products CALL each selectable system, given #740 (V10)?
7. Build order: ScrapeX's four-card theme picker (#1055, decided 2026-10-31, unbuilt) first, or as
   Oxygen's first consumer (V11)?
8. mbi-skills' loop and templates are unmerged (#2, #8, #10). Does Oxygen reuse `skill-feedback` once
   merged (for example with its own label), or carry its own loop from the start?
9. Does R-74's guard survive as the rule for COLOUR variants inside one system (V2)?
10. One accessibility floor across systems, or per-system mandates (V9)?
11. Where Oxygen keeps what: ScrapeX's rule is "Never record findings, plans or progress in a
    repository markdown file" and "A reference is not a record" (ScrapeX/CLAUDE.md:136-140):
    references (sources, the basis of decisions) as files, work and needs as issues. Does Oxygen
    adopt the same split for "the need is met and recorded in Oxygen from inside the project"?
