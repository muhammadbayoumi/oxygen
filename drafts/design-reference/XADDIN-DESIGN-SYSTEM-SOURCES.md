<!--
  THE AUTHORITY LIST FOR XADD-IN'S DESIGN SYSTEM. A draft of 2026-11-29 for the owner's review: nothing
  in it is in force until the owner approves it. It records the owner's decision of 2026-11-28 that Supabase's design
  system is the one reference for Xadd-in's UI and UX, motion, layout and organization, and naming. It is
  kept in the repository rather than in one machine's session memory, where that decision lives today,
  because a reference only one machine can reach is not a reference. No file in the repository names
  Supabase yet; this would be the first. It is a REFERENCE, not a register: it records where the truth
  lives, never what work is outstanding. Outstanding work is the repository's GitHub issues
  (`gh issue list`).

  HOW IT IS MAINTAINED. Add a source when one is found to be authoritative; move a source to
  "Archived or Deprecated" when it stops being; correct a claim when it is measured wrong.
  Every edit says WHAT CHANGED AND WHY in its commit message, never in a note here.

  ITS COMPANIONS are docs/design-system/MBIXADDIN_UI_AUDIT.md and MBIXADDIN_GLOBAL_MAPPING.md
  (2026-08-09), which describe Xadd-in's interface as it is. This file describes the system that
  interface is measured against. When they disagree, this file is the outside authority and the audit
  is the thing under review, with one exception: the native boundary below is the audit's, reconciled
  with Supabase rather than overwritten.

  PROPOSED HOME: docs/design-system/DESIGN-SYSTEM-SOURCES.md, beside the audit. The owner decides.
-->

# Where Xadd-in's design rules come from

_Draft for the owner's review, November 29, 2026. Sources verified on November 29, 2026, at the pin ScrapeX set on September 24, 2026._

**How to read the citations.** `path@86c813ec:line` is Supabase at the pin, opened in the sparse checkout at `~/.cache/scrapex/supabase-86c813ec03e3` or taken from a gathered fact that cites it. `Xadd-in/…:line`, `ScrapeX/…:line` and `mbi-skills/…:line` are repository files read on 2026-11-29. `memory/<file>:line` is the owner's session memory. `Xadd-in#N` is a GitHub issue. A URL appears only where it was opened on 2026-11-29 or already appears in `ScrapeX/docs/DESIGN-SYSTEM-SOURCES.md`; anywhere else the entry says **URL to confirm**. A rule carried from ScrapeX says so, and none binds Xadd-in until the owner confirms it.

This is Xadd-in's source rule, not a reading list. The owner decided it on 2026-11-28 (`memory/xaddin-design-system-supabase.md:11`): **Supabase's design system governs everything it specifies, at commit `86c813ec`**, the commit `ScrapeX/design/supabase.NOTICE.txt:20` pins. That covers values and components: colours, component shapes and sizes, patterns, motion, focus geometry, icons and copy, and, in the owner's words, layout, organization and naming. It does not cover the implementation layer (React, Radix, Tailwind, a build step). What a Supabase value or class string says is transcribed into C# and `System.Drawing` for the WinForms surfaces, and into literal IE-compatible CSS for the one `WebBrowser` surface. The basis moves only by a deliberate re-pin, never by following master. Two rules narrow it. On an Office- or Windows-native surface, the [native boundary](#the-office-and-windows-native-boundary) keeps what is native native, and Supabase governs what Xadd-in puts there. Where Supabase is silent, the owner's gap rule applies: the part is borrowed from the [best open-source reference](#gap-sources-the-best-open-source-reference) for it, and the borrow is recorded with its source, licence and reason. The sources below are ordered by authority.

## Primary Sources of Truth

| Source | How to use it during review |
| --- | --- |
| [Supabase Design System](https://supabase.com/design-system), built from [`apps/design-system` at the pin](https://github.com/supabase/supabase/tree/86c813ec03e340ffbe4aeb97cd0c5bee7a0ead94/apps/design-system) | **Illustrative only.** The live site is built from master, so it shows what Supabase merged after the pin; cite the pinned source beside it. It includes foundations, UI patterns, fragment components, atom components, interactive examples, and implementation samples. |
| [Design System source](https://github.com/supabase/supabase/tree/86c813ec03e340ffbe4aeb97cd0c5bee7a0ead94/apps/design-system) | Source for the Design System website, documentation, demonstrations, and registry. Its README explains that component implementations live in `packages/ui` and `packages/ui-patterns`. |
| [Documentation source](https://github.com/supabase/supabase/tree/86c813ec03e340ffbe4aeb97cd0c5bee7a0ead94/apps/design-system/content/docs) | Original documentation files. Use them to extract review rules that can be traced to an exact source. |
| [Examples and registry](https://github.com/supabase/supabase/tree/86c813ec03e340ffbe4aeb97cd0c5bee7a0ead94/apps/design-system/registry) | Examples, variants, states, fragments, and chart blocks used by the documentation. Use them for behavioral and visual comparison. |
| [Atom component implementations](https://github.com/supabase/supabase/tree/86c813ec03e340ffbe4aeb97cd0c5bee7a0ead94/packages/ui) | Actual implementation of shared primitives such as buttons, inputs, dialogs, tables, and other controls. The package is built on Radix UI and shadcn/ui and styled with Tailwind CSS and semantic tokens. |
| [Composite UI patterns](https://github.com/supabase/supabase/tree/86c813ec03e340ffbe4aeb97cd0c5bee7a0ead94/packages/ui-patterns) | Implementations of higher-level and composite components, including page structures, forms, confirmations, chat interfaces, filters, and other shared patterns. |
| [Supabase icons](https://github.com/supabase/supabase/tree/86c813ec03e340ffbe4aeb97cd0c5bee7a0ead94/packages/icons) | Custom icon source, SVG rules, naming conventions, sizing, and integration with Lucide icons. |
| [Supabase Studio](https://github.com/supabase/supabase/tree/86c813ec03e340ffbe4aeb97cd0c5bee7a0ead94/apps/studio) | Production reference showing how components and patterns are composed in realistic interfaces, including loading, error, empty, responsive, and permission-dependent states. |

Xadd-in has no pin of its own yet. It reads ScrapeX's (`ScrapeX/design/supabase.NOTICE.txt:20`) and ScrapeX's checkout tool (`ScrapeX/tools/checkout_supabase_pin.py`), which caches outside every repository. The checkout is sparse: it holds the docs, the registry, `packages/ui`, `packages/ui-patterns`, `packages/config`, and Studio's components and styles. `LICENSE`, `.claude/`, `apps/studio/CLAUDE.md` and `packages/icons` exist at the pin (`git ls-tree` on 2026-11-29) but are not checked out. A claim about one of them needs the file read at the pin, for instance by widening the checkout with the tool's `--path`; where this draft relies on one, it says the claim is ScrapeX's reading.

## Official Design Foundations

The following official references define the foundations that every review should cover:

- [Accessibility](https://supabase.com/design-system/docs/accessibility) · [`accessibility.mdx`](https://github.com/supabase/supabase/blob/86c813ec03e340ffbe4aeb97cd0c5bee7a0ead94/apps/design-system/content/docs/accessibility.mdx): keyboard access, focus management, screen-reader support, labeling, imagery, landmarks, and interactive controls.
- [Color Usage](https://supabase.com/design-system/docs/color-usage) · [`color-usage.mdx`](https://github.com/supabase/supabase/blob/86c813ec03e340ffbe4aeb97cd0c5bee7a0ead94/apps/design-system/content/docs/color-usage.mdx): semantic colors, backgrounds, surfaces, borders, overlays, and warning, destructive, and brand states.
- [Tailwind Classes](https://supabase.com/design-system/docs/tailwind-classes) · [`tailwind-classes.mdx`](https://github.com/supabase/supabase/blob/86c813ec03e340ffbe4aeb97cd0c5bee7a0ead94/apps/design-system/content/docs/tailwind-classes.mdx): the mapping between Tailwind utilities and CSS custom properties, including semantic shorthand classes.
- [Theming](https://supabase.com/design-system/docs/theming) · [`theming.mdx`](https://github.com/supabase/supabase/blob/86c813ec03e340ffbe4aeb97cd0c5bee7a0ead94/apps/design-system/content/docs/theming.mdx): light, dark, deep-dark, and system themes.
- [Typography](https://supabase.com/design-system/docs/typography) · [`typography.mdx`](https://github.com/supabase/supabase/blob/86c813ec03e340ffbe4aeb97cd0c5bee7a0ead94/apps/design-system/content/docs/typography.mdx): supported typography variables and reusable text styles.
- [Icons](https://supabase.com/design-system/docs/icons) · [`icons.mdx`](https://github.com/supabase/supabase/blob/86c813ec03e340ffbe4aeb97cd0c5bee7a0ead94/apps/design-system/content/docs/icons.mdx): use of Lucide, custom Supabase icons, icon meaning, tinting, SVG construction, and naming.
- [Copywriting](https://supabase.com/design-system/docs/copywriting) · [`copywriting.mdx`](https://github.com/supabase/supabase/blob/86c813ec03e340ffbe4aeb97cd0c5bee7a0ead94/apps/design-system/content/docs/copywriting.mdx): voice and tone, action labels, headings, form descriptions, error messages, loading states, confirmations, and terminology.

Each foundation is read for what it decides, then translated:

- `accessibility.mdx` says what must be true: names, focus, keyboard access. The Windows mechanism that makes it true comes from the [supporting standards](#supporting-upstream-standards): `AccessibleName` and `AccessibleRole` where the web writes `aria-label` and a role.
- `tailwind-classes.mdx` is read for the semantic roles and what each is for, never for the utilities.
- `theming.mdx` lists Light, Dark (Classic dark), Deep dark and System (`apps/design-system/content/docs/theming.mdx@86c813ec:8-16`). Xadd-in draws one light palette (`Xadd-in/mbiXaddin/Infrastructure/UI/DialogTheme.cs:46`) and detects no Office theme, dark mode or contrast theme: no file in `mbiXaddin` reads `HighContrast` or `UserPreferenceChanged` (grep, 2026-11-29).
- `copywriting.mdx` governs every word Xadd-in writes, on native surfaces too.

## Component Architecture

Supabase organizes its interface system into three layers:

### UI Patterns

[UI Patterns](https://supabase.com/design-system/docs/ui-patterns/introduction) ([`ui-patterns/introduction.mdx`](https://github.com/supabase/supabase/blob/86c813ec03e340ffbe4aeb97cd0c5bee7a0ead94/apps/design-system/content/docs/ui-patterns/introduction.mdx) at the pin) provide higher-level guidance for composing complete interface sections. The catalog covers:

- Charts
- Connect interstitials
- Empty states
- Forms
- Layout
- Markdown
- Modality
- Navigation
- Tables

Review page-level composition, hierarchy, spacing, content width, navigation placement, form structure, modal selection, data presentation, loading states, errors, empty states, and behavior at each task-pane width against the applicable pattern.

### Fragment Components

[Fragment Components](https://supabase.com/design-system/docs/fragments/introduction) ([`fragments/introduction.mdx`](https://github.com/supabase/supabase/blob/86c813ec03e340ffbe4aeb97cd0c5bee7a0ead94/apps/design-system/content/docs/fragments/introduction.mdx) at the pin) are reusable composite components assembled from atom components. They provide standardized solutions for forms, navigation, dialogs, empty states, data display, status communication, and page structure.

Use the complete fragment catalog at the pin, [`content/docs/fragments/`](https://github.com/supabase/supabase/tree/86c813ec03e340ffbe4aeb97cd0c5bee7a0ead94/apps/design-system/content/docs/fragments), when checking whether a project has recreated a pattern that already exists in Supabase.

### Atom Components

[Atom Components](https://supabase.com/design-system/docs/components/introduction) ([`components/introduction.mdx`](https://github.com/supabase/supabase/blob/86c813ec03e340ffbe4aeb97cd0c5bee7a0ead94/apps/design-system/content/docs/components/introduction.mdx) at the pin) are the smallest reusable building blocks. They are primarily based on shadcn/ui and implemented in `packages/ui`.

For each applicable atom, compare:

- Anatomy and accessibility semantics (the atom's DOM role becomes an `AccessibleRole`, its accessible name an `AccessibleName`)
- Variants and sizes
- Default, hover, focus-visible, active, selected, disabled, loading, invalid, and destructive states
- Keyboard behavior and focus management
- Accessible names and descriptions
- Spacing, radius, borders, colors, icons, and typography
- Behavior at each task-pane width and display scale, and pointer target size
- Rendering in the light theme, and under a Windows contrast theme

A Windows control is an atom's counterpart only when it reproduces the atom's anatomy, states and keyboard model. Where the atom's nearest Windows equivalent is a native control (a `ComboBox` for `Select`, a `DataGridView` for a table), the native control stays, and the comparison covers only what Supabase still governs on it ([the boundary](#the-office-and-windows-native-boundary)).

## Tokens and Visual Implementation

Use the CSS sources at the pin, never archived token repositories:

- [Semantic CSS](https://github.com/supabase/supabase/blob/86c813ec03e340ffbe4aeb97cd0c5bee7a0ead94/packages/ui/build/css/source/semantic.css)
- [CSS source directory](https://github.com/supabase/supabase/tree/86c813ec03e340ffbe4aeb97cd0c5bee7a0ead94/packages/ui/build/css/source)
- [UI component source](https://github.com/supabase/supabase/tree/86c813ec03e340ffbe4aeb97cd0c5bee7a0ead94/packages/ui/src/components)

**Tailwind's values, stated once so they never read as a second source.** Some Supabase atoms name a Tailwind utility that Supabase's own CSS does not override: `shadow-*`, `leading-*`, the spacing multiple, the radius ramp, `ease-out`, `animate-pulse`. There, the value is the one that atom renders at the pin, from tailwindcss 4.2.4 (`pnpm-lock.yaml@86c813ec:2618-2620` resolves it for `packages/ui`). None of the 29 CSS files at the pin under `apps/design-system`, `packages/config`, `packages/ui` and `packages/ui-patterns` declares `--shadow-*` or `--leading-*` (ScrapeX's count; the sparse checkout holds 23 of the 29, none of the 23 declares either, and the lock file sits outside the checkout, so neither the other six nor the Tailwind version was re-read for this draft). Where Supabase does declare a value (the `--spacing-*` set, `--spacing-content`, `--radius-panel`, the mono size ramp, the `--animate-*` ramp), Supabase's declaration governs. Tailwind is never cited for a value in its own right.

Compare semantic roles and their values. Review background, foreground, card, muted, border, field, control, warning, destructive, and brand roles and verify that the project does not scatter hardcoded visual values across components.

Also review:

- Color hierarchy and contrast
- Theme token coverage
- Spacing rhythm
- Component density
- Border radius and border hierarchy
- Shadows and overlays
- Typography scale and hierarchy
- Icon size and stroke consistency
- Motion duration and restraint
- State-token consistency

### Transcription to Windows

A Supabase value reaches Xadd-in through one transcription, and the transcription is recorded beside the value it produced.

| Supabase writes | Xadd-in draws | Rule |
| --- | --- | --- |
| A colour: OKLCH for the semantic roles (`packages/ui/build/css/source/semantic.css@86c813ec:144-266`), HSL triples for the stepped scales (`packages/ui/build/css/themes/light.css@86c813ec:37-59`) | `Color.FromArgb` | Convert to sRGB hex at the pin. ScrapeX's reader already converts the pin's HSL and hex, rounding half away from zero and keeping alpha (`ScrapeX/tools/read_supabase_tokens.py`; its output, `ScrapeX/tests/fixtures/supabase-design-tokens.json`). A colour with alpha is painted with alpha, or flattened over one named background, because flattening is exact over one background only; ScrapeX moved to true alphas for that reason (`ScrapeX/design/tokens.css:106-109`). |
| A length in `rem` or `px`, declared by Supabase or rendered by a Tailwind utility an atom names | Logical pixels at 96 DPI, scaled for the display | Studio writes its type ramp in rem (`apps/studio/styles/globals.css@86c813ec:55-67`) and no checked-out stylesheet sets a root font size (grep of `apps/studio/styles`, `packages/config/css` and `packages/ui/build/css`, 2026-11-29), so 1 rem is the browser's default 16 px. CSS fixes 1 px at 1/96 in and 1 pt at 1/72 in ([CSS Values 3](#supporting-upstream-standards)). Every length passes through one scaling helper. Today that helper is `DialogTheme.Scale`, which reads the primary screen's DPI once per process (`Xadd-in/mbiXaddin/Infrastructure/UI/DialogTheme.cs:29-43`). |
| A font size in `px`, and a weight | A `Font` in points | At 96 DPI, points = px × 72 / 96. Supabase's body weight is 450 (`apps/studio/styles/globals.css@86c813ec:68, 194-205`). `System.Drawing.FontStyle` offers Regular and Bold, not a numeric weight, so each weight's counterpart is recorded beside its token. `DialogTheme`'s font methods return a new `Font` that the caller disposes (`Xadd-in/mbiXaddin/Infrastructure/UI/DialogTheme.cs:80-83`). |
| A shadow string (Tailwind's, as the atom renders it) | The window's own shadow on a top-level form, or a painted one | No WinForms property draws a CSS shadow, so each surface records which one it uses. |
| A duration and an easing curve (`packages/config/css/animations.css@86c813ec:17-42`) | A timer and an evaluated cubic-bézier | The curve is evaluated, not approximated by linear steps. |
| A focus ring (outline plus gap; `apps/design-system/content/docs/accessibility.mdx@86c813ec:28-80`) | A painted focus indicator on custom-drawn controls | Native controls keep Windows' own focus cues ([the boundary](#the-office-and-windows-native-boundary)). |
| Any value, on the `WebBrowser` surface | A CSS literal | IE-compatible markup has no CSS variables (`Xadd-in/mbiXaddin/UI/TaskPane/EtlStyles.cs:24`; `Xadd-in/docs/design-system/MBIXADDIN_UI_AUDIT.md:885-894`), so the literals are generated from the same token source, never typed. |

**One home for tokens.** Three palettes hold Xadd-in's colours today, `DialogTheme`, `ViewerTheme` and `EtlStyles`, with close but different values (`Xadd-in/docs/design-system/MBIXADDIN_UI_AUDIT.md:1011-1019`). Transcribed values live in one place, each with its Supabase token name and the pin beside it, as ScrapeX records the Supabase name at each of its values (`ScrapeX/design/tokens.css:110-217`). `DialogTheme` already calls itself the "SINGLE SOURCE OF TRUTH for the add-in's dialog design system" (`Xadd-in/mbiXaddin/Infrastructure/UI/DialogTheme.cs:5`). Whether it becomes that home is [a question for the owner](#questions-for-the-owner).

**The accent.** `DialogTheme.AccentPrimary` is #217346 (`Xadd-in/mbiXaddin/Infrastructure/UI/DialogTheme.cs:117`). The audit calls it the Excel host accent, not a brand, and says no brand may be forced onto Office-native surfaces (`MBIXADDIN_UI_AUDIT.md:27`; `MBIXADDIN_GLOBAL_MAPPING.md:47, :58`). The audit's preferred direction for a future brand was ScrapeX's green (`MBIXADDIN_UI_AUDIT.md:27`), which is Supabase's: ScrapeX's one palette still has the id `supabase` (`ScrapeX/design/appearance.js:34-62`). Supabase's brand and primary colours are its greens (`packages/ui/build/css/source/semantic.css@86c813ec:161-166`; `packages/config/css/theme.css@86c813ec:77`). Which accent Xadd-in's custom surfaces draw is a question for the owner. Native surfaces keep Office's.

## The Office and Windows-native boundary

**The owner's rule, for every project (2026-11-30): native first, customized to look like the system.** Following a design system never means a rewrite that breaks the product. On each platform, use its native controls, because they are the fastest, most accurate, easiest and most sustainable choice, and customize them so they look like the design system. Do not rebuild the system's components the way it builds them. A custom-drawn control is a recorded exception with its reason. The rule is meant for every product the owner builds (an Excel add-in today, a web project tomorrow, a mobile app after), so it belongs to the cross-project reference as well as to this file.

**A native surface is governed by its host; Supabase governs what Xadd-in puts on it.** The host decides how a native surface renders, lays out and behaves. Supabase still decides the words on it, what each state and status means, what each icon means and how it pairs with text, and the layout of Xadd-in's own content around native controls. The boundary is the audit's (`Xadd-in/docs/design-system/MBIXADDIN_UI_AUDIT.md:896-904`, `:991-1009`; `MBIXADDIN_GLOBAL_MAPPING.md:23`, `:324-343`). The audit predates the Supabase decision and was written toward a future "MbiX Design System" (`MBIXADDIN_GLOBAL_MAPPING.md:1-7`). It is reconciled openly rather than overwritten (`memory/xaddin-design-system-supabase.md:17`). Its native boundary is kept. Two questions it left pending now have a referent: its motion vocabulary (`MBIXADDIN_GLOBAL_MAPPING.md:294-301`) is Supabase's, and Supabase has a success intent in Badge (`packages/ui/src/components/shadcn/ui/badge.tsx@86c813ec:11-16`), where the audit found none established (`MBIXADDIN_UI_AUDIT.md:687`).

| Surface | Stays native: the host decides | Supabase still governs | Evidence |
| --- | --- | --- | --- |
| Excel Ribbon: tabs, groups, controls, menus | Rendering, layout and sizing; the 16 and 32 px images; collapsing; how KeyTips and ScreenTips appear. Also the platform's limits: a label, ScreenTip or SuperTip over 1,024 characters throws, and a Designer menu's item size is fixed after load | Every label, ScreenTip and SuperTip; the words for each state; what each icon means, and that it is paired with text (`apps/design-system/content/docs/icons.mdx@86c813ec:6-10`). Which groups exist, and in what order, is product organization, and the owner decides it | `MBIXADDIN_GLOBAL_MAPPING.md:131`; `MBIXADDIN_UI_AUDIT.md:898`; `Xadd-in/mbiXaddin/Core/UI/RibbonButtonView.cs:55-85`; `Xadd-in/mbiXaddin/Core/UI/MenuLayout.cs:20-25` |
| The custom task pane's frame | Title bar, docking, the close button, resizing. Office creates the pane as a child window that is System DPI aware and receives no DPI-change notices ([Office DPI guidance](#supporting-upstream-standards)) | The pane's title, and everything drawn inside the pane | `Xadd-in/mbiXaddin/UI/TaskPane/TaskPaneManager.cs:52-53` |
| Standard WinForms controls: `TextBox`, `ComboBox`, `CheckBox`, a `Button` that is not owner-drawn, `TabControl`, `SplitContainer` | Rendering, keyboard model, system colours | Labels, descriptions, placeholder and error words; spacing and grouping around the controls (`apps/design-system/content/docs/ui-patterns/forms.mdx@86c813ec:8-64`); what each state means | `MBIXADDIN_UI_AUDIT.md:900`, `:991-1009` |
| `DataGridView` and `ListView` | Grid behaviour, keyboard navigation, accessibility | Column header words; empty, loading and error states (`apps/design-system/content/docs/ui-patterns/empty-states.mdx@86c813ec:21-27`; `apps/design-system/content/docs/components/table.mdx@86c813ec:105-108`). The audit leaves header, row and selection styling open to a profile | `MBIXADDIN_UI_AUDIT.md:899`; `MBIXADDIN_GLOBAL_MAPPING.md:237-238` |
| System dialogs: `SaveFileDialog`, and `MessageBox` as the fallback | Everything. `MessageBox` stays as the "WINDOWS-NATIVE SAFETY FALLBACK" for when the custom renderer cannot be used | The title and message words passed in | `MBIXADDIN_UI_AUDIT.md:901-902`; `MBIXADDIN_GLOBAL_MAPPING.md:341` |
| Title bars of full windows (the Log Viewer) | The title bar | The window's client area, which Xadd-in draws | `MBIXADDIN_UI_AUDIT.md:904` |
| Excel `ListObject` output | Table style (`TableStyleMedium2`, a workbook-theme style), AutoFilter, frozen header | The words Xadd-in writes into the sheet: banners, footers, teaser cells | `Xadd-in/mbiXaddin/Infrastructure/Engines/WorksheetRenderer.cs:42`; `MBIXADDIN_UI_AUDIT.md:903` |
| Excel status bar | Plain text only | The words, in the loading-label pattern (`apps/design-system/content/docs/copywriting.mdx@86c813ec:174-191`). The bracketed progress bar is Xadd-in's own format | `MBIXADDIN_UI_AUDIT.md:885-894`; `Xadd-in/mbiXaddin/Infrastructure/UI/StatusBarService.cs:100-144` |
| The legacy `WebBrowser` (IE) in the developer-only ETL Inspector | The engine's limits: IE-compatible markup, no CSS variables, no modern layout | Values, as literals, and components, within those limits | `MBIXADDIN_UI_AUDIT.md:885-894`; `Xadd-in/mbiXaddin/UI/TaskPane/Views/EtlInspectorView.cs:101-109` |

Everything else Xadd-in draws itself is not native, and Supabase governs it in full: the `FluentDialog` family (`ModernDialog`, `FileListDialog`, `LicenseActivationDialog`), `FluentButton`, the owner-drawn lists, the custom-drawn parts of the required-update view, and the Log Viewer's client area (`Xadd-in/mbiXaddin/Infrastructure/UI/FluentDialog.cs:1-19`; `MBIXADDIN_UI_AUDIT.md:178-234`).

**System colours in the native panes.** Data Explorer, the Schema Guide and the User Guide take their colours from `SystemColors` (`Xadd-in/mbiXaddin/UI/TaskPane/Views/DataExplorerPanel.cs:69-205`). The audit calls this "a valid native adapter", not duplication (`MBIXADDIN_UI_AUDIT.md:696-698`, `:1021`). It is also the only reason those panes follow a Windows contrast theme at all (`MBIXADDIN_UI_AUDIT.md:861`, `:868`). This file keeps system colours on native controls. Whether those panes' own chrome (headers, banners) moves to Supabase tokens is a question for the owner.

**When native and Supabase disagree.** Where the two disagree about how a native surface behaves, the host's behaviour stands and the words inside it follow Supabase. The disagreement is recorded as the [conflict order](#source-conflict-resolution-order) requires, never settled silently. One is known already. Microsoft's Ribbon guidance says "Don't update command labels dynamically", because the tab layout shifts ([Windows 7 Ribbons](#supporting-upstream-standards)). Supabase's loading label changes a button's words while it works (`copywriting.mdx@86c813ec:174-191`), and Xadd-in's state buttons change their labels today (`Xadd-in/docs/RibbonButtonStates.md:13-22`). That conflict is studied under gap row P3, not decided here.

### Decisions the owner has made on native surfaces

Supabase specifies no Ribbon, so a decision about a Ribbon's organization departs from nothing and is not a [mandate](#mandates). It is recorded here, together with what Supabase still governs on it.

| Decision | Surface | What Supabase still governs | Record |
| --- | --- | --- | --- |
| First-run setup has its own Ribbon group. It is shown only while a first run sets up and hidden afterwards, and no existing group is modified for it | Ribbon | Its words and states. "Set up" is the verb: two words, sentence case (`copywriting.mdx@86c813ec:140-146`). "Setting up …" appears in Supabase only as a live status beside a spinner (`apps/studio/components/layouts/ProjectLayout/BuildingState.tsx@86c813ec:68-77`). A loading label is verb-ing + object + "..." (`copywriting.mdx@86c813ec:174-191`). A failure says what went wrong, then how to fix it (`:64-87`). A retry button names its outcome (`:17-36`). Supabase's production composition does the same thing at page level: for as long as a project's status is coming up or unknown, Studio shows a dedicated building state in place of the project's pages (`apps/studio/components/layouts/ProjectLayout/index.tsx@86c813ec:443-445`, `:459`, `:511-512`) | The owner's request of 2026-11-29, relayed with this draft; filed as Xadd-in#30, "What the owner asked for", item 2. Today the first run takes over `btnSyncIcons` inside `group2` instead: every other group is hidden, then that group's other controls, and the one button is captioned "Setting Up mbiX..." (Xadd-in#30; `Xadd-in/mbiXaddin/mbiXRibbon.cs:307-388`; `Xadd-in/mbiXaddin/Core/UI/RibbonButtonView.cs:687`). The group's own label, and its words when setup fails or the connection is weak (Xadd-in#30, item 1, asks for a Retry), are for the design study: Microsoft's ribbon guide avoids gerunds in group labels and ellipses in command labels (gap row P4) |

## Code Organization, Naming, Reuse, and DRY

The owner named Supabase the reference for Xadd-in's organization and naming too (`memory/xaddin-design-system-supabase.md:11`). Supabase decides the concepts: which layer a component belongs to, what a role, a variant or a size is called, and what is reused before anything new is made. C# decides the spelling. Identifier casing, namespaces and project layout are the implementation layer, governed by .NET and by Xadd-in's Conventions guide (`Xadd-in/mbiXaddin/GUIDE/mbiXaddin — Conventions & Coding Rules.md:588-639`).

These official repository sources rank fifth in the [precedence order](#source-conflict-resolution-order), below the documentation they defer to. What one says about a pattern, a component or copy is Supabase speaking. What one says about the implementation layer (React, testing, review tooling) is context. At the pin the repository instructions are `.claude/CLAUDE.md` and `apps/studio/CLAUDE.md`; master renamed them `AGENTS.md` and `apps/studio/AGENTS.md` after the pin. Every file in this list exists at the pin (`git ls-tree`, 2026-11-29) but sits outside the sparse checkout, so its summary is ScrapeX's reading and was not re-read for this draft.

- [Supabase repository instructions](https://github.com/supabase/supabase/blob/86c813ec03e340ffbe4aeb97cd0c5bee7a0ead94/.claude/CLAUDE.md): repository structure, conventions, the U.S. English rule, and which skill governs which task. **Its U.S. English rule changes no Xadd-in copy on Supabase's authority:** Supabase's own docs mix `colour` and `color`, `behaviour` and `behavior`, sometimes in one file (`apps/design-system/content/docs/accessibility.mdx@86c813ec:77`; `apps/design-system/content/docs/fragments/key-value-field-array.mdx@86c813ec:38, :42`). Xadd-in's own mix of `licence` and `License` (`Xadd-in/mbiXaddin/Core/UI/RibbonButtonView.cs:144-150, :392-393`) is a [question for the owner](#questions-for-the-owner).
- [Supabase Studio instructions](https://github.com/supabase/supabase/blob/86c813ec03e340ffbe4aeb97cd0c5bee7a0ead94/apps/studio/CLAUDE.md): naming, responsibility boundaries, reuse-first guidance, co-location, and the skills each Studio task requires.
- [Studio UI Patterns skill](https://github.com/supabase/supabase/blob/86c813ec03e340ffbe4aeb97cd0c5bee7a0ead94/.claude/skills/studio-ui-patterns/SKILL.md): Supabase-specific guidance for pages, forms, tables, charts, sheets, empty states, and navigation.
- [Studio testing strategy](https://github.com/supabase/supabase/blob/86c813ec03e340ffbe4aeb97cd0c5bee7a0ead94/.claude/skills/studio-testing/SKILL.md): extracting logic from React components, testing pure utilities, interaction testing, edge-case coverage, and end-to-end test selection.
- [Copywriting review rule](https://github.com/supabase/supabase/blob/86c813ec03e340ffbe4aeb97cd0c5bee7a0ead94/.claude/skills/copywriting/SKILL.md): requires the official copywriting guidance to be applied whenever user-facing text is written or reviewed.
- [CodeRabbit configuration](https://github.com/supabase/supabase/blob/86c813ec03e340ffbe4aeb97cd0c5bee7a0ead94/.coderabbit.yaml): a practical example of applying Supabase rules and skills to automated review while excluding generated files.

One more source sits inside the checkout, Studio's components README. It places a component by purpose: `layouts/` for a page's structure, `interfaces/` for what belongs to one interface, `ui/` for what several pages reuse. A component with tightly coupled constants, utilities or types becomes a folder with an entry file, and otherwise stays one file. Props are declared as an interface, and the component is a named export (`apps/studio/components/README.md@86c813ec:3-42`).

The review should examine whether:

- Files, classes, forms, user controls and methods have a single coherent responsibility.
- Names clearly communicate domain purpose and follow consistent conventions.
- Related subcomponents are colocated with their parent when appropriate.
- Existing controls, dialogs, patterns, and utilities are reused before new ones are introduced.
- Meaningful duplication is removed without forcing unrelated features into a shared abstraction.
- Shared abstractions reduce real maintenance cost and preserve clear ownership.
- Public APIs and control properties remain predictable and composable.
- Dead code, obsolete files, redundant exports, and unnecessary indirection are removed safely.
- Business logic is separated from rendering when doing so improves clarity and testability.
- Refactoring does not create excessive fragmentation or vague catch-all modules such as `utils`, `helpers`, `common`, or `misc`.

### Where things live

Supabase's three layers (`apps/design-system/content/docs/components/introduction.mdx@86c813ec:6-10`; `fragments/introduction.mdx@86c813ec:6-10`; `ui-patterns/introduction.mdx@86c813ec:6`) and Studio's three folders map onto folders Xadd-in already has. The mapping changes no folder; it says which Supabase source a file in each folder answers to.

| Supabase | Xadd-in today | Rule |
| --- | --- | --- |
| Atom (`packages/ui`): a primitive, single-purpose control | `FluentButton` and the owner-drawn lists (`Xadd-in/mbiXaddin/Infrastructure/UI/`); native WinForms controls where [the boundary](#the-office-and-windows-native-boundary) keeps them | One atom, one class. A custom control is compared with the atom it stands for, state by state |
| Fragment (`packages/ui-patterns`): a ready-made composite | `FluentDialog` and its subclasses, routed by `DialogHelper` (`Xadd-in/mbiXaddin/Infrastructure/UI/DialogHelper.cs:64-152`) | Look for the fragment at the pin before building one. Every message goes through the one dialog family; `MessageBox` is its fallback (`MBIXADDIN_UI_AUDIT.md:902`) |
| UI pattern: guidance for whole sections | None written. The audit's dialog, task-pane, window and data profiles are the nearest (`MBIXADDIN_UI_AUDIT.md:1075-1080`) | A pattern is guidance and has no code folder. Supabase uses the name `ui-patterns` for a package, a docs section and a Studio folder (`fragments/introduction.mdx@86c813ec:10`; `ui-patterns/introduction.mdx@86c813ec:2-3`; `ui-patterns/modality.mdx@86c813ec:104`), so Xadd-in names its fragment layer and its guidance differently |
| Studio `layouts/` (`README.md@86c813ec:5-6`) | `TaskPaneManager` and `HostControl` (`Xadd-in/mbiXaddin/UI/TaskPane/`) | The structure a surface sits in |
| Studio `interfaces/`, grouped by feature with the kind in the file name, as in `CreateBucketModal.tsx` (`README.md@86c813ec:7-8`; `apps/studio/components/interfaces/Storage@86c813ec`) | `UI/TaskPane/Views`, `UI/Commands`, `UI/Notifications`, with the kind as a suffix: Dialog, View, Panel, Command, Presenter | A file holds the class it is named for. `UpdateRequiredView.cs`, which holds `SimpleUpdateView`, is the one counter-example found (`Xadd-in/mbiXaddin/UI/TaskPane/Views/UpdateRequiredView.cs:33`) |
| Studio `ui/` (`README.md@86c813ec:9-10`) | `Infrastructure/UI` | A shared thing goes where the repository already puts shared things (`ScrapeX/CLAUDE.md:26-33`) |
| Logic lifted out of a component so a test reaches it (the testing skill, as ScrapeX reads it) | `Core/UI`: pure classes with no WinForms or COM, file-linked into the net8 `UI.Tests` (`Xadd-in/tests/UI.Tests/UI.Tests.csproj:18-52`) | A decision about what the user sees (a label, a state, a token value) lives here, so a test can reach it (`Xadd-in/tests/TESTING.md:37-56`) |

### Names

1. **A design concept takes Supabase's name, spelled in C#.** Colour roles take the role names in `semantic.css`: `background`, `foreground`, `card`, `popover`, `muted`, `border`, `input`, `ring`, `primary`, `warning`, `destructive`, `info`, each with its `-foreground` pair (`packages/ui/build/css/source/semantic.css@86c813ec:144-266`). Stepped scales keep their steps (`brand-200` to `brand-600`; `packages/ui/build/css/themes/light.css@86c813ec:37-59`). Sizes keep Supabase's words, `tiny`, `small`, `medium`, `large` and up (`packages/ui/src/components/Button/Button.tsx@86c813ec:126-133`). Button variants keep theirs: `primary`, `default`, `secondary`, `outline`, `dashed`, `link`, `text`, `danger`, `warning` (`Button.tsx@86c813ec:29-95`). In C# that reads `MutedForeground`, `Brand600`, `ControlSize.Tiny`. The rule avoids ScrapeX's two traps: its `--muted` is a text colour where Supabase's is a surface, and its `--accent` is the brand where Supabase's is a neutral overlay (`ScrapeX/design/tokens.css:110-217`). Xadd-in's three palettes give one role three names today: `Body` and `Text`, `WindowBorder` and `Border`, `AccentWarn` and `LvlWarn` (`Xadd-in/mbiXaddin/Infrastructure/UI/DialogTheme.cs:49-120`; `Xadd-in/mbiXaddin/UI/TaskPane/Views/LogViewerPanel.cs:66-94`).
2. **Never a legacy alias.** `compat.css` keeps old names only so unmigrated callers still resolve, and asks that nothing new reference them (`packages/ui/build/css/source/compat.css@86c813ec:1-10`). The docs still teach several of them (`apps/design-system/content/docs/tailwind-classes.mdx@86c813ec:87-190`), so a name is checked against `semantic.css` before it is used.
3. **Where Supabase's own name is ambiguous, keep it and say which meaning.** The XML doc comment the Conventions checklist already asks for carries it (`…Conventions & Coding Rules.md:636`). `default` is the neutral bordered button in Supabase's Button but the brand fill in its shadcn Button (`Button.tsx@86c813ec:38-44`; `packages/ui/src/components/shadcn/ui/button.tsx@86c813ec:15`). The destructive intent is `danger` on Button and `destructive` on Alert and Badge (`packages/ui/src/components/shadcn/ui/alert.tsx@86c813ec:16-20`; `packages/ui/src/components/shadcn/ui/badge.tsx@86c813ec:11-16`), and the Button docs plan the rename `danger` to `destructive` (`apps/design-system/content/docs/components/button.mdx@86c813ec:52-106`).
4. **One Ribbon name ties four artefacts.** A control's designer name is its `_SYS_RIBBON_CONTROLS.CONTROL_KEY` (`Xadd-in/mbiXaddin/GUIDE/[GUIDE] Document Library.md:142-155`) and its `ControlName` and folder in the icon manifest (`Xadd-in/Icons/icons_map.json`), and a state label is also its icon key (`Xadd-in/docs/RibbonButtonStates.md:15-22`). Renaming one renames all of them in one change. Designer defaults that were never renamed (`group1`, `group2`, `group4` to `group11`; `Xadd-in/mbiXaddin/mbiXRibbon.Designer.cs:37-104`) take a name for their purpose the next time their group changes.

### Tokens, components, patterns and words

- **Tokens.** Values are data: ARGB, logical pixels, milliseconds, curve points and point sizes, each beside its Supabase name and its PUBLISHED or derived mark, in one place a net8 test can reach ([one home for tokens](#tokens-and-visual-implementation)). `Infrastructure/UI` turns them into `Font`, `Pen` and `Brush` under the rule `DialogTheme` already states: the caller disposes what it is given (`Xadd-in/mbiXaddin/Infrastructure/UI/DialogTheme.cs:80-83`). The inspector's CSS is generated from the same values.
- **Components.** Adding one follows ScrapeX's procedure (`ScrapeX/docs/UI-KIT.md:167-187`), carried from ScrapeX: (1) find the Supabase atom, fragment or pattern at the pin, and take its values, icon size and stroke, and motion from it; (2) check what Xadd-in already has (`FluentButton`, the dialog family, the required-update status sheet), because composing existing parts beats inventing, and only if nothing fits copy what step 1 found or treat it as a gap; (3) shared code goes in `Infrastructure/UI`, one surface's code beside that surface; (4) delete the copies it replaces; (5) tokens, never literal values.
- **Patterns.** Supabase's reuse rules carry over as rules for Xadd-in's own families: use the shared fragment rather than rebuilding it (`apps/design-system/content/docs/ui-patterns/forms.mdx@86c813ec:47`; `apps/design-system/content/docs/fragments/admonition.mdx@86c813ec:16`; `apps/design-system/content/docs/fragments/error-display.mdx@86c813ec:11`). Feedback goes where its scope is: field errors beside the field, a failed submission near the actions, a blocked state in an inline state component. A transient surface is never the only place an error the user must fix appears (`forms.mdx@86c813ec:60`; `apps/design-system/content/docs/components/sonner.mdx@86c813ec:63-74`). Xadd-in's Excel status bar clears its completion text after 3 s (`Xadd-in/mbiXaddin/Infrastructure/UI/StatusBarService.cs:335-344`), so it is such a surface.
- **Words.** Words live in `Core/UI` copy classes, `CommandDialogCopy` and the label classes of `RibbonButtonView` (`Xadd-in/mbiXaddin/Core/UI/CommandDialogCopy.cs:1-34`; `Xadd-in/mbiXaddin/Core/UI/RibbonButtonView.cs:141-189`). Tests already hold them (`Xadd-in/tests/UI.Tests/LabelVocabularyTests.cs:9-23`; `Xadd-in/tests/Sync.Tests/DialogVocabularyGuardTests.cs:9-21`). That is Xadd-in's counterpart of ScrapeX's copywriting guard. `CommandDialogCopy`'s voice rule agrees with `copywriting.mdx` on sentence-case titles, no exclamation marks and no marketing words (`CommandDialogCopy.cs:13-30`; `apps/design-system/content/docs/copywriting.mdx@86c813ec:229-242`). Where the two differ, `copywriting.mdx` governs.

### DRY

ScrapeX's rule and Xadd-in's DRY guide state one principle (`ScrapeX/CLAUDE.md:26-33`; `Xadd-in/mbiXaddin/GUIDE/DRY.md:16-20, :72-80, :476-491`). DRY means one source of truth per piece of knowledge. Merge two things only if they hold the same knowledge and would change for the same reason. Name both locations with `file:line` before calling something duplication, and prefer duplication to the wrong abstraction: no helper with one caller, no generic wrapper. In Xadd-in's interface, three kinds of knowledge need one home each:

- **Each Supabase value.** Today three palettes hold Xadd-in's colours (`MBIXADDIN_UI_AUDIT.md:1013-1021`).
- **Each status's colour and icon.** Today four layers map them separately: `RibbonButtonView` with `icons_map.json`, `EtlStyles.StatusVisuals`, `DialogTheme.AccentFor`, and the plain-text status bar (`MBIXADDIN_UI_AUDIT.md:1040-1047`).
- **Each word.** The copy classes are its home.

Two dialogs that look alike are not duplication by that alone (`DRY.md:232-255`).

### Tests

These follow Xadd-in's testing rules (`Xadd-in/tests/TESTING.md`) and add one guard per claim, as ScrapeX does:

1. **A test that does not fail does not work.** Watch it fail before the fix and keep the output (`TESTING.md:9-31`). ScrapeX's loop asks the same: break the fix on purpose and watch the guard fail (`ScrapeX/CLAUDE.md:13`).
2. **Extract the decision, then test the decision.** The reduced first-run ribbon is already decided this way: `BootPresentation` is a pure class tested in `UI.Tests` (`TESTING.md:48-54`).
3. **One guard per design claim, each proved against a case it must catch** (`TESTING.md:60-72`). ScrapeX keeps one guard per axis (`ScrapeX/tests/test_the_status_ramps_are_supabases.py`, `test_every_duration_and_curve_is_a_token.py`, `test_the_provenance_markers_say_who_owns_each_value.py` and others). For Xadd-in: each token equals the resolved Supabase value it names, and its PUBLISHED or derived mark holds; every text and icon colour pair meets its WCAG 2.2 ratio, or is listed as a Supabase value that fails and still ships; every duration and curve is a token; no colour literal sits outside the token source; every dialog takes its words from the copy class, which `DialogVocabularyGuardTests` already checks.
4. **A guard that needs Supabase's own values reads one reading of Supabase at the pin.** ScrapeX keeps that reading in `ScrapeX/tests/fixtures/supabase-design-tokens.json` and `supabase-value-axes.json`, made by `ScrapeX/tools/read_supabase_tokens.py` and `read_supabase_values.py` ([one source of truth across products](#one-source-of-truth-across-products)).
5. **No render test exists yet.** CI builds and loads no add-in (`Xadd-in/.github/workflows/ci.yml:5-14`), so a rendering is proved in Excel, as the [review evidence](#recommended-review-evidence) says.

## Supporting Upstream Standards

Background for a reviewer, not rules. Where Supabase is silent, the [gap table](#gap-sources-the-best-open-source-reference) names the source to study, not this list. Each URL below was opened on 2026-11-29 or already appears in `ScrapeX/docs/DESIGN-SYSTEM-SOURCES.md`.

**Standards that hold on any platform**

- [WCAG 2.2](https://www.w3.org/TR/WCAG22/) (the W3C Recommendation, in the edition dated December 12, 2024) and [what is new in 2.2](https://www.w3.org/WAI/standards-guidelines/wcag/new-in-22/)
- [Unicode Bidirectional Algorithm, UAX #9](https://www.unicode.org/reports/tr9/) (revision 52, for Unicode 18.0.0, dated 2026-09-01)
- [CSS Values and Units Module Level 3](https://www.w3.org/TR/css-values-3/): its absolute lengths (96 px and 72 pt to the inch) are the conversion the transcription table uses

**Windows and WinForms**

- [Design Windows apps](https://learn.microsoft.com/en-us/windows/apps/design/): Microsoft's design guidance for Windows. It is written for WinUI, so it is read for principles, not for WinForms APIs
- [Contrast themes](https://learn.microsoft.com/en-us/windows/apps/design/accessibility/high-contrast-themes): use the system colours in their documented pairs, hard-code no colour under a contrast theme, and test in all four built-in themes
- [Keyboard accessibility](https://learn.microsoft.com/en-us/windows/apps/design/accessibility/keyboard-accessibility): tab order tested against the visual order, F6 between a window's major regions, each region with an accessible name, access keys and shortcuts, a visible focus indicator on every focusable custom control
- [Keyboard, in the Windows UX guidelines](https://learn.microsoft.com/en-us/windows/win32/uxguide/inter-keyboard): written for Windows 7 and not updated, by its own note. It describes the desktop keyboard model WinForms dialogs use: tab order that follows reading order, initial focus, the default button on Enter and Esc to cancel, access keys, and never disabling the control that holds input focus
- [Design your app for bidirectional text](https://learn.microsoft.com/en-us/windows/apps/design/globalizing/design-for-bidi-text)
- [High DPI support in Windows Forms](https://learn.microsoft.com/en-us/dotnet/desktop/winforms/high-dpi-support-in-windows-forms) (.NET Framework 4.7 and later, opt-in)
- API references: [SystemInformation.HighContrast](https://learn.microsoft.com/en-us/dotnet/api/system.windows.forms.systeminformation.highcontrast); [Control.AccessibleName](https://learn.microsoft.com/en-us/dotnet/api/system.windows.forms.control.accessiblename); [AccessibleObject.RaiseAutomationNotification](https://learn.microsoft.com/en-us/dotnet/api/system.windows.forms.accessibleobject.raiseautomationnotification) (.NET Framework 4.8 and later, on Windows 10 version 1709 or later); [SystemParametersInfoW](https://learn.microsoft.com/en-us/windows/win32/api/winuser/nf-winuser-systemparametersinfow), whose `SPI_GETCLIENTAREAANIMATION` reports whether the user has turned animations off

**Office and VSTO**

- [Explore how to work with the ribbon](https://learn.microsoft.com/en-us/visualstudio/vsto/ribbon-overview): VSTO's Ribbon Designer and Ribbon XML, and choosing a ribbon at run time
- [Create your own custom task pane](https://learn.microsoft.com/en-us/visualstudio/vsto/custom-task-panes): a WinForms `UserControl` inside a pane the host owns; width, docking and visibility; a pane the user closes needs a control to reopen it
- [Handle high DPI and DPI scaling in your Office solution](https://learn.microsoft.com/en-us/office/client-developer/ddpi/handle-high-dpi-and-dpi-scaling-in-your-office-solution) ("Office DPI guidance"): a custom task pane is a child window Office creates, System DPI aware, and it receives no DPI-change notices; Ribbon callbacks arrive System DPI aware; a top-level form the add-in opens may choose its own DPI mode
- [Windows 7 Ribbons](https://learn.microsoft.com/en-us/windows/win32/uxguide/cmd-ribbons): Microsoft's ribbon design guidance. It was written for Windows 7 and not updated, by its own note, and it is the newest Microsoft ribbon design guide found for this draft. Its label rules: title-style tab labels; sentence-style group and command labels; no gerund in a group label unless the verb would confuse; no ellipsis on a ribbon command label; constant command labels; commands that do not apply are disabled, not hidden
- [Design the UI of Office Add-ins](https://learn.microsoft.com/en-us/office/dev/add-ins/design/add-in-design): written for web (Office.js) add-ins, not VSTO. Read for Office's principles, such as favouring the user's content over the add-in's chrome and branding sparingly
- [Fluent 2 Design System](https://fluent2.microsoft.design/): Microsoft's design system. The audit names it a platform reference, not a visual identity (`Xadd-in/docs/design-system/MBIXADDIN_UI_AUDIT.md:879-883`)
- [Microsoft Writing Style Guide: Capitalization](https://learn.microsoft.com/en-us/style-guide/capitalization): sentence-style capitalization for UI labels, the same rule as `copywriting.mdx`'s sentence case. Studied for vocabulary only where `copywriting.mdx` is silent

**For reading Supabase's own code.** These are the implementation layer the source rule excludes. They explain what a Supabase atom does; they never say what Xadd-in must do.

- [shadcn/ui components](https://ui.shadcn.com/docs/components)
- [Radix Primitives accessibility](https://www.radix-ui.com/primitives/docs/overview/accessibility)
- [WAI-ARIA Authoring Practices](https://www.w3.org/WAI/ARIA/apg/patterns/)
- [Tailwind CSS documentation](https://tailwindcss.com/docs)
- [Lucide documentation](https://lucide.dev/guide/packages/lucide-react)

They can help a reviewer read semantics, ARIA usage, keyboard models and focus trapping. They never override what the Design System documents or implements at the pin, and no Microsoft page overrides it on a surface Xadd-in draws ([the boundary](#the-office-and-windows-native-boundary)).

## Design Philosophy and Process

[How design works at Supabase](https://supabase.com/blog/how-design-works-at-supabase) explains the broader design philosophy and process. Relevant principles include:

- Iterative, principle-led design
- A deliberately small design-system library
- Reuse based on demonstrated need
- Design iteration continuing in production code
- Restrained animation
- Synchronization of Figma variables with CSS custom properties and Tailwind utilities

This source provides context, but the Design System documentation and code at the pin take precedence when judging an implementation.

## Figma Availability

No current official public Supabase Figma library was found that can be treated as a source of truth. Supabase's design-process article describes internally organized Figma libraries, and an older public discussion also refers to the Figma system as internal.

- [How design works at Supabase](https://supabase.com/blog/how-design-works-at-supabase)
- [Historical Supabase design-system discussion](https://github.com/orgs/supabase/discussions/195)

Do not treat community Figma kits, screenshots, or reverse-engineered themes as authoritative unless Supabase explicitly publishes or endorses them.

## Archived or Deprecated Sources

Do not use the following as current sources of truth:

- [supabase/ui](https://github.com/supabase/ui): archived and deprecated; the active implementation moved to the main monorepo.
- [supabase/design-tokens](https://github.com/supabase/design-tokens): archived; useful only for historical investigation.
- [supabase-ui-web](https://github.com/supabase/supabase-ui-web): deprecated and superseded by work in the main Supabase monorepo.
- Unofficial Figma kits, cloned dashboards, reverse-engineered themes, and third-party articles.

Historical sources may explain old decisions, but they must not override the documentation, code, or production composition at the pin.

## Source-Conflict Resolution Order

When sources disagree, first decide whose surface it is. On an Office- or Windows-native surface the host's behaviour stands, and only what Xadd-in puts there is judged by the order below ([the boundary](#the-office-and-windows-native-boundary)). Then use this precedence order:

1. The Supabase Design System documentation at the pinned commit, `apps/design-system/content/docs`. The live site illustrates it and follows master, so it is never the citation.
2. The Design System registry at the pinned commit.
3. The implementations in `packages/ui` and `packages/ui-patterns` at the pinned commit.
4. The production composition in `apps/studio` at the pinned commit.
5. Supabase's repository instructions and official skills at the pinned commit.
6. Only where Supabase is silent: the source the [gap table](#gap-sources-the-best-open-source-reference) names for that gap, adopted as that section says. A [mandate](#mandates)'s source outranks items 1–5, for its one request only.
7. Official Supabase articles for philosophy and historical context.
8. Archived sources only for historical investigation.

**A prior decision in this repository never ranks above a Supabase specification.** That includes the design values and directions in the 2026-08-09 audits (`docs/design-system/`), a guide in `mbiXaddin/GUIDE/`, an issue, `BACKLOG.md`, and a comment in the code, such as `DialogTheme`'s claim to be the single source of truth (`Xadd-in/mbiXaddin/Infrastructure/UI/DialogTheme.cs:5`). Where one allowed a difference, the difference is corrected. The audits' native boundary is the exception: it is kept as the boundary, not ranked as a design value. Carried from ScrapeX (#1040, `ScrapeX/docs/DESIGN-SYSTEM-SOURCES.md:203`); needs the owner's confirmation for Xadd-in.

If documentation and implementation conflict, record the conflict explicitly with links, file paths, commit dates, and observed behavior. Do not silently choose whichever source is easier to follow. One such conflict already decides a Xadd-in question. ScrapeX records that Studio reports a failed save in a toast (`ScrapeX/docs/DESIGN-SYSTEM-SOURCES.md:254`). The documentation at the pin puts a failure the user must fix near the form's actions, and never only in a toast (`apps/design-system/content/docs/ui-patterns/forms.mdx@86c813ec:60`; `apps/design-system/content/docs/components/sonner.mdx@86c813ec:66-72`). Item 1 outranks item 4, so in Xadd-in the documentation's rule stands without a mandate.

## Gap sources: the best open-source reference

A conflict exists only where Supabase **specifies** something different; a gap is where it says nothing. **The owner's rule for gaps (2026-11-30, `memory/xaddin-design-system-supabase.md`): where Supabase has no reference for a part, search for the best open-source reference and borrow that part from it. The end goal is that every piece of the code has a reference.** Supabase still wins wherever it specifies something; a borrowed source covers only the silent part. This replaces ScrapeX's narrower rule (official sources only, studied before any adoption), which this draft first carried over.

**Choosing the source.** Look first at sources built for the surface in question: for Windows and Office behaviour, Microsoft's open-source Fluent UI design system and Microsoft's platform documentation (Windows, WinForms, UI Automation, VSTO and Office); for accessibility, W3C standards (WCAG 2.2, the ARIA Authoring Practices); for vocabulary and patterns Supabase lacks, other widely used open-source design systems such as IBM Carbon or GitHub Primer. Licences and URLs to confirm when each is first borrowed. A source qualifies when it is widely used, actively maintained, documented, and published under a permissive licence (MIT, Apache-2.0 or similar), or published by a standards body. Among the sources that qualify, pick the one whose answer fits a WinForms add-in inside Excel best, and say why in one line.

**Recording the borrow.** The change that borrows a part adds its row to the table below: the gap; the source, as a repository at a commit or tag, or a page URL with the date it was opened; its licence; exactly what was taken; why it won over the other sources considered; and the code that now cites it. Code that implements a borrowed part cites the row, the way code that implements Supabase cites `path@86c813ec:line`. A borrowed part is re-checked when its source changes, as a Supabase value is at a re-pin. ScrapeX has settled two gaps of its own: it adopted Noto Sans Arabic, and Google's branding guidelines govern its sign-in button. Xadd-in has settled none yet. A Supabase value that fails a WCAG criterion is a conflict, not a gap: it still ships for now, and a second source enters only through a mandate.

Rows C1 to C11 are ScrapeX's rows whose need holds on Windows (`ScrapeX/docs/DESIGN-SYSTEM-SOURCES.md:213-227`). Where ScrapeX's source was HTML, CSS, ARIA or the Chrome extension APIs, a Windows source takes its place; WCAG and Unicode stay. Each is **carried from ScrapeX; needs the owner's confirmation for Xadd-in**. Its last column names ScrapeX's issue, because the study was ScrapeX's and none has been made for Xadd-in. Rows P1 to P6 are Xadd-in's own and have not been studied. The ScrapeX rows that do not apply are listed under [Not carried over from ScrapeX](#not-carried-over-from-scrapex).

| # | Where Supabase is silent | Candidate sources | Borrowed or studied in |
| --- | --- | --- | --- |
| C1 | Arabic data in English chrome: the bidi contract, and the Arabic face. Xadd-in's Ribbon labels are bilingual English and Arabic (`Xadd-in/mbiXaddin/mbiXRibbon.Designer.cs:470-622`); `ModernDialog` mirrors its layout by hand and sets neither `RightToLeftLayout` nor `TextFormatFlags.RightToLeft` (`Xadd-in/mbiXaddin/Infrastructure/UI/ModernDialog.cs:81, :160-166, :187`) | Unicode UAX #9; Microsoft's "Design your app for bidirectional text"; the WinForms `RightToLeft` and `RightToLeftLayout` properties (URL to confirm); CLDR collation (URL to confirm). The face, Noto Sans Arabic (OFL-1.1), is adopted in ScrapeX, not in Xadd-in | ScrapeX #1073; the face, ScrapeX #1048 |
| C2 | Windows contrast themes (ScrapeX's `forced-colors` and `prefers-contrast` rows). No file in `mbiXaddin` reads `SystemInformation.HighContrast` or handles `UserPreferenceChanged` (grep, 2026-11-29); only the three `SystemColors` panes follow a contrast theme, and only partly (`MBIXADDIN_UI_AUDIT.md:861`) | Microsoft's "Contrast themes"; `SystemInformation.HighContrast`; WCAG 2.2 SC 1.4.6 and 1.4.11 | ScrapeX #724, #406 |
| C3 | Reduced motion outside the animations Supabase guards itself (`packages/config/css/utilities.css@86c813ec:176-182` guards `.shimmer`). Xadd-in animates a dialog's fade-in and its outside-click shake (`Xadd-in/mbiXaddin/Infrastructure/UI/FluentDialog.cs:102-111, :213-252`) | WCAG 2.2 SC 2.3.3; Windows' animation setting, read through `SystemParametersInfoW` (`SPI_GETCLIENTAREAANIMATION`) | ScrapeX #701 |
| C4 | Status messages, and progress past a declared total. Xadd-in announces nothing to assistive technology: no `AccessibilityNotifyClients` or UI Automation notification anywhere in `mbiXaddin` (grep, 2026-11-29) | WCAG 2.2 SC 4.1.3; UI Automation notifications through `AccessibleObject.RaiseAutomationNotification` | ScrapeX #1066, #1036 |
| C5 | Keyboard models Supabase leaves to Radix: menu button, listbox, tabs, and a dialog's first focus. Xadd-in's ETL Inspector tabs are labels with click handlers and no keyboard path, and the painted close button is mouse-only (`Xadd-in/mbiXaddin/UI/TaskPane/Views/EtlInspectorView.cs:157-185`; `Xadd-in/mbiXaddin/Infrastructure/UI/FluentDialog.cs:190-209`) | The Windows UX guidelines' "Keyboard"; Microsoft's "Keyboard accessibility". WAI-ARIA APG explains what Radix does inside Supabase's atoms; it is not the Windows rule | ScrapeX #1058, #1701 (row 7) |
| C6 | Touch-target size outside action cells. Supabase enlarges the hit area only for compact controls in table action cells (`apps/design-system/content/docs/components/table.mdx@86c813ec:197`) | WCAG 2.2 SC 2.5.8 | ScrapeX #1051 |
| C7 | Regions on surfaces without header and sidebar chrome (ScrapeX's landmarks row): moving focus between the worksheet, the Ribbon and the task pane, and between a pane's regions | WCAG 2.2 SC 2.4.1 and 1.3.1; Microsoft's "Keyboard accessibility" (F6 between major regions, each with an accessible name) | ScrapeX #749 |
| C8 | Order among overlays on one layer: a dialog over Excel, a drop-down over a dialog (`Xadd-in/mbiXaddin/Infrastructure/UI/DialogHelper.cs:64-152`; `Xadd-in/mbiXaddin/Infrastructure/UI/LicenseActivationDialog.cs:309-344`) | Win32 window ownership and z-order (URL to confirm) | ScrapeX #410 |
| C9 | The task pane at its narrow widths (ScrapeX's row for its panel below 480 px). Xadd-in's pane opens at 420 px, docked right (`Xadd-in/mbiXaddin/UI/TaskPane/TaskPaneManager.cs:52-53`); the user can dock it elsewhere and resize it | WCAG 2.2 SC 1.4.10; VSTO's "Create your own custom task pane" | ScrapeX #1070 |
| C10 | State words the copywriting page is silent on: Xadd-in's licence, data, update and icon states (`Xadd-in/mbiXaddin/Core/UI/RibbonButtonView.cs:141-189, :459-471, :656-698`) and the audit's six status axes (`MBIXADDIN_UI_AUDIT.md:576-659`) | The Carbon status indicator, for vocabulary only | ScrapeX #1074 |
| C11 | Where focus goes when the row holding it leaves a list | WCAG 2.2 SC 2.4.3; WAI-ARIA APG, read for its principle that focus moves to a logical place; the Windows UX guidelines' "Keyboard", which moves focus before a focused control is disabled | ScrapeX #1631 |
| P1 | Display scale: which scales a picture and a test cover, and how a length scales in a task pane (Office makes it System DPI aware, with no DPI-change notices) and in a top-level form (which may be per-monitor aware). Xadd-in scales by the primary screen's DPI, read once per process (`Xadd-in/mbiXaddin/Infrastructure/UI/DialogTheme.cs:29-43`), and several panes place raw pixels (`Xadd-in/mbiXaddin/UI/TaskPane/Views/DataExplorerPanel.cs:75-200`) | Office DPI guidance; "High DPI support in Windows Forms"; CSS Values 3 for px and pt | not studied |
| P2 | Office's theme and Windows' dark mode: whether, and how, Xadd-in's own surfaces follow them. Xadd-in draws light only and reads no theme (`Xadd-in/mbiXaddin/Infrastructure/UI/DialogTheme.cs:45-46`); Supabase's themes are Light, Dark, Deep dark and System (`apps/design-system/content/docs/theming.mdx@86c813ec:10-16`) | No Microsoft page on reading Office's theme from a VSTO add-in was found for this draft (URL to confirm) | not studied |
| P3 | Ribbon labels that change with state. Supabase has no ribbon, and its button rule meets the host's guidance here. Supabase changes a button's words while it works (`apps/design-system/content/docs/copywriting.mdx@86c813ec:174-191`) and shows the loading state on the Button itself (`packages/ui/src/components/Button/Button.tsx@86c813ec:97-112`). Microsoft's ribbon guide asks for constant command labels, so the tab does not re-flow. Xadd-in's state buttons change their labels, and each label is an icon key (`Xadd-in/docs/RibbonButtonStates.md:9-22`) | "Windows 7 Ribbons" (its label and disabling guidance); VSTO's ribbon overview | not studied |
| P4 | Ribbon label wording that `copywriting.mdx` does not reach: tab, group and command labels, ScreenTips and SuperTips. It decides the label of the first-run setup group (Xadd-in#30, item 2) | "Windows 7 Ribbons" (Labels); Microsoft Writing Style Guide (Capitalization), for vocabulary only | not studied |
| P5 | KeyTips on the Ribbon. `mbiXRibbon.Designer.cs` sets none (grep, 2026-11-29) | The Windows UX guidelines' "Keyboard", for access keys; Office's KeyTip guidance (URL to confirm) | not studied |
| P6 | Worksheet output: the table, banner and header styling Excel's workbook theme draws (`TableStyleMedium2`, `Xadd-in/mbiXaddin/Infrastructure/Engines/WorksheetRenderer.cs:42`; header fills from the theme's Accent 1, `Xadd-in/mbiXaddin/Infrastructure/Engines/ExportEngine.cs:640-646`), and the banner colours Xadd-in writes itself (`ExportEngine.cs:618-638`) | Excel's table styles and workbook themes (URL to confirm) | not studied |

## Mandates

A source other than Supabase governs something Supabase covers only by a mandate. The owner grants a mandate for one specific change, and it stays as narrow as that change. It has one of three reasons:
- **gap**: Supabase does not cover the point well enough;
- **the owner's preference**: the owner is not comfortable with a Supabase detail;
- **study-backed proposal**: a session proposes a different answer, from a study it can show.

Whatever the reason, the owner grants it only after seeing Supabase's version and the alternative side by side, as an image or an HTML page with the measurements that decide it. In ScrapeX the `design-the-experience` skill is how that comparison is made (`ScrapeX/.claude/skills/design-the-experience/SKILL.md:20-51`). Xadd-in has no design skill yet: the shared skills on mbi-skills' main branch are `i-have-adhd` and `review` (`mbi-skills/skills/`). A mandate is re-opened when the pin moves. Each mandate is one row: **request · reason · source · scope · issue**.

Xadd-in has no approved mandate. The rows below are ScrapeX's mandates whose reasoning holds on any platform (`ScrapeX/docs/DESIGN-SYSTEM-SOURCES.md:244`, `:250`, `:255`), carried as proposals. Each is **carried from ScrapeX; needs the owner's confirmation for Xadd-in**, and its issue is ScrapeX's.

| Request | Reason | Source | Scope in Xadd-in | Issue |
| --- | --- | --- | --- | --- |
| Warning words readable at 12 px | gap: `warning-600` is hsl(30.3 80.3% 47.8%) (`packages/ui/build/css/themes/light.css@86c813ec:49`), #dc7b18, which is 3.05:1 on white (computed) | WCAG 2.2 SC 1.4.3 (text, 4.5:1) and SC 1.4.11 (icons, 3:1) | A warning keeps `warning-600` on its **icon**; its **words** take the foreground colour. Supabase's values only, composed differently. Xadd-in's warning dialogs today draw their titles and primary buttons in #F0A400, 2.10:1 on white (`Xadd-in/mbiXaddin/Infrastructure/UI/DialogTheme.cs:118`; computed) | ScrapeX #1542 |
| A control whose command is running stays focusable and is not disabled; it reads as busy (generalized from ScrapeX's Schedules row) | study-backed proposal: disabling a focused control drops focus. Supabase's Button disables itself while `loading` (`packages/ui/src/components/Button/Button.tsx@86c813ec:97-112`), so this departs from an atom | ScrapeX: WAI-ARIA 1.2 `aria-busy`. Windows: the UX guidelines' "Keyboard", which forbids disabling the control that holds input focus | A dialog's or a pane's button while its command runs | ScrapeX #1631; #1542 |
| An editing dialog names its object in full, English and Arabic (generalized from ScrapeX's sheet) | study-backed proposal: a shared identity shortens names with an ellipsis; the dialog that edits one shows every word | WCAG 2.2 SC 1.4.10 | A dialog that edits or confirms a named item. Xadd-in's Ribbon names are bilingual (`Xadd-in/mbiXaddin/mbiXRibbon.Designer.cs:470-622`) | ScrapeX #1631 |

**Not carried as a mandate:** ScrapeX's row "A sheet says why a save failed, or got no answer, in its footer above its buttons" (`ScrapeX/docs/DESIGN-SYSTEM-SOURCES.md:254`). In Xadd-in it is Supabase's own rule, as the [conflict order](#source-conflict-resolution-order) explains.

**Barred:** Carbon, Material 3, Polaris, Atlassian and GOV.UK cannot govern anything Supabase covers. Office and Fluent 2 cannot govern anything Supabase covers on a surface Xadd-in draws; on an Office- or Windows-native surface they describe the host ([the boundary](#the-office-and-windows-native-boundary)). Carbon's single row (C10) is for vocabulary, in a gap. Carried from ScrapeX (`ScrapeX/docs/DESIGN-SYSTEM-SOURCES.md:260`) with Office moved; needs the owner's confirmation.

## Recommended Review Evidence

Every confirmed finding should contain:

- Review area and affected component or screen
- Severity and user impact
- Current project behavior
- Expected Supabase behavior
- Link to the relevant Supabase documentation
- Link or path to the relevant Supabase implementation
- Link or path to the affected project implementation
- Screenshot or interaction recording where visual or behavioral evidence is relevant
- Reproduction steps
- Recommended correction
- Acceptance criteria
- Required regression tests

A milestone should not be closed based only on visual similarity. It should also pass behavioral, responsive (for Xadd-in: every task-pane width and display scale the study names), accessibility, theme, content, code-quality, naming, reuse, and regression review.

### What a UI pull request carries

A pull request that changes what a user sees or does carries these in its body:

1. **The reference table.** Each element, its Supabase reference as `path@86c813ec:line`, and its class: S where Supabase specifies it, G where Supabase is silent and a gap source is recorded, N where Supabase is silent and nothing is recorded. The count is honest, such as "three of seven" (`ScrapeX/.claude/skills/design-the-experience/SKILL.md:67-87`).
2. **Before and after, from Excel itself.** Xadd-in has no render harness, and CI neither builds nor loads the add-in (`Xadd-in/.github/workflows/ci.yml:5-14`), so Excel running the Visual Studio build is the harness. `tools/use-addin.ps1` with no switch reports which build Excel is running (`Xadd-in/tools/use-addin.ps1:4-14`). The pictures show the task pane at its opening width of 420 px and at the narrowest width the study names (`Xadd-in/mbiXaddin/UI/TaskPane/TaskPaneManager.cs:53`), at 100% display scale and at one higher scale (gap P1), and under a Windows contrast theme for every surface that claims to follow one (gap C2). Where text can be Arabic, Arabic is in the picture; the dialog family already has an Arabic sample (`Xadd-in/mbiXaddin/Infrastructure/UI/DialogHelper.cs:249-253`).
3. **Every state the change touches**, each in its own picture. The generic list comes from ScrapeX's skill: normal; filtered, and filtered to nothing; a menu open; a dialog; loading; refreshing; a failed read; a press that fails or gets no answer; empty; the longest real text; each transitional status; paging; a live refresh that keeps what the user selected or typed; every optional block absent (`ScrapeX/.claude/skills/design-the-experience/SKILL.md:121-145`). Xadd-in adds its own: offline (`Xadd-in/mbiXaddin/Core/ConnectivityStatus.cs:18-30`), Excel busy and refusing a call (`Xadd-in/tests/Core.Tests/ExcelBusyRecognitionTests.cs:9-17`), the required-update lock (`Xadd-in/mbiXaddin/Core/UI/RibbonButtonView.cs:473-506`), and the first run (`Xadd-in/mbiXaddin/mbiXRibbon.cs:307-388`).
4. **The keyboard path, written out:** tab order, initial focus, what Enter and Esc do, and the focus indicator on every focusable element. Also each control's accessible name, which Xadd-in sets nowhere today (no `AccessibleName` or `AccessibleRole` in `mbiXaddin`, grep 2026-11-29).
5. **Contrast.** Every text and icon colour is measured against its background with the WCAG 2.2 formula. A Supabase value that fails is named as shipped, not replaced (the [gap rule](#gap-sources-the-best-open-source-reference)).
6. **The test that failed before the fix**, with its failure output, and the guard proved by breaking the fix on purpose (`Xadd-in/tests/TESTING.md:9-31`).
7. **The departures it adds.** Gap rows and mandate rows land in this file in the same pull request (`ScrapeX/.claude/skills/design-the-experience/SKILL.md:211-212`).
8. **For a Ribbon change:** each changed label changes its icon key with it (`Xadd-in/docs/RibbonButtonStates.md:15-22`), and every label, ScreenTip and SuperTip stays within 1,024 characters (`Xadd-in/mbiXaddin/Core/UI/RibbonButtonView.cs:55-85`).

## Licensing and Trademark Boundary

The main Supabase repository is distributed under the [Apache License 2.0](https://github.com/supabase/supabase/blob/86c813ec03e340ffbe4aeb97cd0c5bee7a0ead94/LICENSE). Reuse and derivative work must comply with its notice, attribution, and modification requirements. The license does not grant permission to use Supabase trade names, trademarks, service marks, or product names except for customary attribution.

The [Supabase Brand Assets](https://supabase.com/brand-assets) page also states that Supabase trademarks, logos, and brand elements must not be modified or used for purposes other than representing Supabase.

Therefore, a project may adapt design patterns or appropriately licensed code, but it should use its own product name, logo, wordmark, and brand identity unless it is genuinely representing Supabase and complies with the applicable brand rules.

For Xadd-in:

- **What Supabase's packages declare.** The `LICENSE` above exists at the pin, outside the sparse checkout. `packages/config` declares MIT in its own `package.json` (`packages/config/package.json@86c813ec:5`). ScrapeX's notice records `packages/ui` as MIT too, and satisfies both licences as the conservative reading, not as a legal opinion (`ScrapeX/design/supabase.NOTICE.txt:71-84`).
- **Xadd-in's own notice.** Xadd-in ships nothing taken from Supabase yet, and no file in it names Supabase. The first release that ships a Supabase value carries Xadd-in's own notice on ScrapeX's model: the attribution, the pin, the files read, the licence texts, and a statement of changes (`ScrapeX/design/supabase.NOTICE.txt:1-139`). ScrapeX's notice cannot stand in for it, because it states ScrapeX's changes. Where the notice sits in what ClickOnce installs is a [question for the owner](#questions-for-the-owner).
- **Fonts.** Supabase's design-system stacks name Inter, Manrope for headings, and Source Code Pro for mono. ScrapeX ships google/fonts' own files, each under the [SIL Open Font License 1.1](https://openfontlicense.org/) with its `OFL.txt` beside it (`ScrapeX/design/tokens.css:335-374`; `ScrapeX/tests/test_the_faces_ship_with_their_licences.py:36-73`). If Xadd-in ships them, each file travels with its `OFL.txt`, unmodified, as ScrapeX ships them. Converting or subsetting a font makes a Modified Version (`ScrapeX/design/fonts/sourcecodepro/OFL.txt:39-41`), a Modified Version may not use a Reserved Font Name (`:63`), and Source Code Pro carries the Reserved Font Name "Source" (`:1`). Segoe UI, which Xadd-in draws today (`Xadd-in/mbiXaddin/Infrastructure/UI/DialogTheme.cs:66-101`), is Windows' own face, named by Xadd-in and never shipped by it. Whether Xadd-in ships Supabase's faces at all is a question for the owner.
- **Icons.** Supabase's icons are Lucide for standard needs plus its own set where Lucide lacks one (`apps/design-system/content/docs/icons.mdx@86c813ec:24, :28`). Lucide is under the ISC License, with the MIT License for the icons derived from Feather ([Lucide licence](https://lucide.dev/license)). The provenance of Xadd-in's own ribbon images was not traced for this draft.
- **Marks.** Xadd-in's product name comes from one constant, `Identity.Product`, "mbiX add-in" (`Xadd-in/mbiXaddin/Core/Identity.cs:39`). Xadd-in uses no Supabase name, logo or wordmark, and not the proprietary Circular face, which `packages/config`'s sans stack still names first (`packages/config/css/theme.css@86c813ec:360-368`).

## One source of truth across products

ScrapeX and Xadd-in now rest on the same base at the same pin. By the DRY rule both repositories state, a rule belongs in one shared place only if it is the same knowledge in both products and would change for the same reason (`ScrapeX/CLAUDE.md:26-33`; `Xadd-in/mbiXaddin/GUIDE/DRY.md:72-80`). mbi-skills is where shared knowledge goes. The owner decided on 2026-11-28 that every skill lives there and each project keeps only a profile (`memory/all-skills-in-mbi-skills.md:11`). A skill that is mostly portable splits into a shared core and a project profile (`mbi-skills/README.md:52-55`). ScrapeX's `design-the-experience` is the candidate (`ScrapeX/.claude/skills/design-the-experience/SKILL.md`).

| Rule in this file | Same knowledge as ScrapeX's, changing for the same reason? | Where it belongs |
| --- | --- | --- |
| The base, the pin, and moving the pin only deliberately | Yes, while both products keep one pin. The owner chose "the same pinned base ScrapeX uses" (`memory/xaddin-design-system-supabase.md:3`), so a re-pin of one re-pins both | Shared core. The notice stays per product, because each distribution carries its own |
| Primary sources, the official foundations, the three layers, Figma and archived sources | Yes | Shared core |
| The conflict order's items 1 to 5, 7 and 8; "a conflict exists only where Supabase specifies"; "a prior decision never outranks Supabase" | Yes. They are bound to the base, not to ScrapeX, so they stay portable while every product's base is Supabase (`ScrapeX/.claude/skills/design-the-experience/SKILL.md:24-27`) | Shared core |
| The gap and mandate model: three reasons, the side-by-side picture, re-opening on a re-pin | Yes (`SKILL.md:29-51`) | Shared core. Each product's own rows stay in its own sources file |
| Supabase's resolved values at the pin (colours, alphas, sizes, radii, durations, curves, shadow strings) and their contrast ratios | Yes: the same pin and the same arithmetic. ScrapeX re-derives the values Supabase computes rather than copying them (`ScrapeX/design/supabase.NOTICE.txt:41-52`) | One machine-readable reading of Supabase at the pin, which each product transcribes. Today that reading is ScrapeX's `tests/fixtures/supabase-design-tokens.json` and `supabase-value-axes.json`; two hand-kept copies would be two sources |
| The copywriting rules (`copywriting.mdx` at the pin) | Yes | Shared core |
| The review evidence list, and the design stages and review axes, minus their platform mechanics | Yes (`SKILL.md:8-17`, `:53-222`) | Shared core, with the mechanics in each profile |
| The licensing rule: Apache-2.0 attribution, OFL fonts, no Supabase marks | Yes for the rule; no for the notice's text | Shared core; each product writes its own notice |
| The Office and Windows-native boundary, and the owner's decisions on native surfaces, such as the first-run setup group | No. They follow from Xadd-in's platform | Xadd-in's profile: which surfaces stay host-native |
| The Windows sources in rows C1 to C11, and rows P1 to P6 | No | Xadd-in's profile |
| The transcription to C#, WinForms and IE-compatible CSS: units, display scale, alpha, fonts, timer-driven motion | No | Xadd-in's profile |
| C# organization and spelling, the test tiers (`Xadd-in/tests/TESTING.md`), the Conventions guide | No | Xadd-in's own documents |
| Product vocabulary: licence, sync, update and icon states | No; the audit keeps them product-specific (`MBIXADDIN_UI_AUDIT.md:977-987`) | Xadd-in |
| Where records live. ScrapeX keeps nothing in a repository file but its sources table and its skills (`SKILL.md:55-57`); Xadd-in keeps `BACKLOG.md`, whose items move between sections and are never deleted (`Xadd-in/BACKLOG.md:1-4`) | They differ today | The owner decides |

Two cautions. A shared skill is chosen by its description alone, and ScrapeX's describes the panel, the extension and the web UI (`SKILL.md:3`). The shared description must name dialogs, task panes and ribbon controls, or the skill will not load for Xadd-in work, and no profile can repair a description. And the sharing holds only while the pins stay one. If Xadd-in re-pins alone, the shared values become two copies of different knowledge, and that split should be the owner's decision, not a drift.

## Not carried over from ScrapeX

Line numbers are in `ScrapeX/docs/DESIGN-SYSTEM-SOURCES.md` as read on 2026-11-29.

| What ScrapeX's file has | Where | Why it is not carried |
| --- | --- | --- |
| The section "Supabase Library" | :138-142 | Its blocks are flows for apps built on Supabase's own services (authentication, Storage, Realtime, OAuth). Xadd-in uses none, so the library has nothing to review in it |
| #1040 as the ruling | :20, :117, :203 | ScrapeX's ruling. Xadd-in's authority is the owner's decision of 2026-11-28, cited in the opening |
| "Transcribed into CSS" as the target | :20 | Replaced by C# and `System.Drawing`, and literal IE-compatible CSS for the inspector |
| "DOM semantics", "Responsive and touch behavior" and "Light and dark theme rendering" in the atom checklist | :79, :85-86 | Translated, not dropped: accessible role and name; task-pane width, display scale and target size; the light theme and Windows contrast themes |
| Gap row: grid row count, reorder, pinning, sticky header | :224 | Xadd-in's grids are native `DataGridView` and `ListView`, inside the boundary, and its worksheet output is Excel's own grid |
| Gap row: the Google sign-in button | :222 | Xadd-in has no Google sign-in |
| Gap row: a time read in a zone other than the display zone | :226 | ScrapeX's schedules. Xadd-in shows no time in another zone. Supabase sets no rule for dates or times, and its code ships several formats (`apps/design-system/content/docs/ui-patterns/charts.mdx@86c813ec:208`; `packages/ui-patterns/src/TimestampInfo/index.tsx@86c813ec:57-68`); a row is added when a study needs one |
| Gap row: a modal sheet in a panel with a rail | :228 | ScrapeX's panel layout. Xadd-in has no rail |
| Gap row: the word for an engine that is not running | :229 | ScrapeX's engine |
| Gap row: a third-party app's control names, and a second warehouse connection | :230 | ScrapeX's apps and warehouse |
| Web sources inside rows that are kept: HTML `dir` and `<bdi>`, CSS Writing Modes 3, CSS Logical Properties 1 and ECMA-402 (C1); CSS Color Adjustment 1 and Media Queries 5 (C2, C3); WAI-ARIA `status`, `alert` and `progressbar` (C4); APG as the rule (C5); CSS 2.2 Appendix E and the HTML top layer (C8); the Chrome `sidePanel` API (C9) | :213-223 | Web mechanisms. Each row stays, with a Windows source |
| The two gaps ScrapeX settled: Noto Sans Arabic adopted, and Google's branding guidelines | :209 | ScrapeX's decisions. In Xadd-in the Arabic face stays inside gap C1 |
| Mandate: a domain's and keys' wrap after each dot | :243 | ScrapeX's source identity at 320 px. Its principle survives in the carried full-name row |
| Mandates: Schedules as a page of the rail; a schedule's stacked facts; "Last success"; the row's press opening Jobs; Remove schedule saving `manual`; the count with "Read at"; Create picking its source; Daily or Weekly in place of cron | :245-249, :251-253 | ScrapeX's features, several sized for its 320 to 480 px panel |
| Mandate: a sheet says why a save failed, in its footer | :254 | Supabase's documentation already asks for it, and it outranks Studio's toast ([conflict order](#source-conflict-resolution-order)) |
| Mandate: no "Schedule" select in Add source and Edit source | :256 | ScrapeX's feature |
| Mandates: no hint under Start; the Engine page's versions note | :257-258 | ScrapeX's Run and Engine pages |
| "Studied in" read as studies of the product | :211-230 | They are ScrapeX's studies. They are kept as references, marked ScrapeX |
| "Office" in the barred list | :260 | Moved. Office describes Office-native surfaces ([the boundary](#the-office-and-windows-native-boundary)) and is barred only on surfaces Xadd-in draws |
| "he" for the owner | throughout | In ScrapeX the owner is the only user (`ScrapeX/CLAUDE.md:42`). Xadd-in's users are licensed Excel users, so this file says "the owner" for the approver and "the user" for the person at the screen |

## Questions for the owner

_Draft only. On adoption each open question becomes an issue, and this section is removed._

1. **Adopt this file, and its home.** Proposed: `docs/design-system/DESIGN-SYSTEM-SOURCES.md`, beside the audit. Every row marked "carried from ScrapeX" needs your yes or no.
2. **The native boundary.** On a native surface, does Supabase govern only the words, the meaning of states and icons, and the layout around native controls? Do native WinForms controls take Supabase's faces and colours, or keep the system's? Do the `SystemColors` panes keep system colours for their own chrome too?
3. **Office and Fluent 2.** Barred on every surface Xadd-in draws, and describing the host on native surfaces: yes or no?
4. **The accent on Xadd-in's own surfaces.** Supabase's green, which ScrapeX ships, or the Excel host accent #217346 that the audit kept?
5. **Faces.** Ship Inter, Manrope and Source Code Pro with their OFL files, or keep Windows' Segoe UI? Drawing Supabase's 450 weight needs a technical spike either way, because `System.Drawing.FontStyle` has no numeric weight.
6. **Themes.** Light only, or also follow Windows' dark mode and Office's theme (gap P2)?
7. **One home for tokens.** Does `DialogTheme` become it, or a new pure class in `Core/UI`, with `DialogTheme`, `ViewerTheme` and `EtlStyles` reading from it?
8. **Xadd-in's Supabase notice.** Where does it sit in what ClickOnce installs?
9. **Spelling.** `licence` or `License`? Supabase's U.S. English rule is not authoritative here.
10. **Interface questions.** ScrapeX's rule is that how the interface should behave is never asked of you: a study answers it from this file, and you review it (`ScrapeX/CLAUDE.md:142-144`). Does that rule hold for Xadd-in too?
11. **Records.** Does Xadd-in keep `BACKLOG.md` as a record, or move to ScrapeX's rule that only the sources file and the skills are kept in the repository?
12. **The shared design skill.** Split `design-the-experience` into an mbi-skills core plus per-project profiles now? Xadd-in's profile would sit at `.claude/design-the-experience-profile.md`, which first needs Xadd-in's `.gitignore` line `.claude/` replaced by `.claude/*` and `!.claude/*-profile.md` (`Xadd-in/.gitignore:367-368`).
13. **One pin for both products.** Confirm that a re-pin moves ScrapeX and Xadd-in together.
