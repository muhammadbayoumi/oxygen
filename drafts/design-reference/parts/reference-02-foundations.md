## 2. Foundations

Supabase at pin 86c813ec is the reference for every value in this part. Hex values are computed from Supabase's own expressions: OKLCH → OKLab → linear sRGB, clipped, gamma-encoded, ×255, round half up. A translucent token is also given as its source-over composite on the plate beneath, computed from unrounded channels and rounded once. Every computed value matches the verified facts. Ratios are WCAG 2 contrast on the rounded hex.

Classes: **S** Supabase covers it. **G** Supabase is silent and the named platform or upstream source covers it. **N** no source is chosen yet, so it is a decision candidate (§2.12). **P** Windows or Office draws it (Xadd-in/docs/design-system/MBIXADDIN_GLOBAL_MAPPING.md:324-343). Worksheet cell styles are placed in §1.

### 2.1 Theme inputs

A theme sets a handful of scalars, and every semantic colour is a formula over them (packages/ui/build/css/source/semantic.css@86c813ec:1-8). The brand, warning and destructive steps are the exception: they are per-theme HSL literals (packages/ui/build/css/themes/light.css@86c813ec:37-59; packages/ui/build/css/themes/dark.css@86c813ec:21-43). The add-in needs every input below, but only as per-theme constants. No Office or Windows signal maps to `--contrast`, `--chroma` or the hues, and Windows contrast themes bypass the tokens entirely (§2.3). How the constants are delivered is DC-F9.

| Input | Light | Dark | What it drives | Cls |
|---|---|---|---|---|
| `--hue` · `--surface-hue` · `--primary-hue` | 159 · 34 · 159 | 159 · 159 · 159 | surface-hue tints neutrals, and has no effect while `--chroma` is 0. primary-hue builds `--primary`. Status hues move by (primary-hue − 159) × 0.15, then clamp (packages/ui/build/css/source/semantic.css@86c813ec:20-22,107-123; packages/ui/build/css/themes/light.css@86c813ec:4-5) | S |
| `--chroma` | 0 | 0.005 | neutral tint: canvas × 0.5, text × 0.55, borders × 0.54 or × 0.5 (packages/ui/build/css/themes/light.css@86c813ec:6; packages/ui/build/css/themes/dark.css@86c813ec:5) | S |
| `--surface` · `--foreground-lightness` | 0.995 · 0.1 | 0.19 · 0.95 | canvas L and text L. tone-span = fg − surface = −0.895 light, +0.76 dark (packages/ui/build/css/source/semantic.css@86c813ec:75) | S |
| `--elevation-step` | 0.024 | 0.025 | card · popover · secondary = canvas L + step × 1 · 1.5 · 2. Overlay alpha = step ÷ \|tone-span\| × 1 · 1.5 · 2, giving 0.0268 · 0.0402 · 0.0536 light and 0.0329 · 0.0493 · 0.0658 dark (packages/ui/build/css/source/semantic.css@86c813ec:59-91) | S |
| `--contrast` | 0.53 | 0.5 | border alphas through (0.05 + 0.95c)² = 0.3064 light, 0.2756 dark. Above 0.5 it also pulls the 2nd and 3rd text tiers toward `--foreground` (packages/ui/build/css/source/semantic.css@86c813ec:33-57) | S |
| `--muted-foreground-level` · `--tertiary-foreground-level` | 0.65 · 0.5 | 0.8 · 0.65 | 2nd and 3rd text tiers (packages/ui/build/css/source/semantic.css@86c813ec:177-193) | S |
| `--warning-` · `--destructive-` · `--info-lightness` | 0.68 · 0.52 · 0.54 | 0.8 · 0.75 · 0.7 (`:root`) | status L at chroma 0.14 on hues 75 · 25 · 288 (packages/ui/build/css/source/semantic.css@86c813ec:107-142; packages/ui/build/css/themes/light.css@86c813ec:24-26) | S |
| `--field-alpha` | 0.015 (`:root`) | 0.12 | sunk field overlay (packages/ui/build/css/source/semantic.css@86c813ec:218; packages/ui/build/css/themes/dark.css@86c813ec:12-13) | S |
| Fixed constants | `--expressive-chroma` 0.14; `--status-hue-pull` 0.15; `--brand-hue-reference` 159; text and border floors 0.9 · 0.05; elevation ratios 1 · 1.5 · 2 · 3 | same | packages/ui/build/css/source/semantic.css@86c813ec:51-52,70-73,107-108,139 | S |
| `:root` defaults | chroma 0.016, surface 0.17 | — | the comment says they "mirror the dark theme", but they differ from dark.css (packages/ui/build/css/source/semantic.css@86c813ec:23-25). The add-in always resolves a named theme, never `:root` | S |

### 2.2 Colour roles

Light and dark values come first. A translucent token shows its ARGB value, then its composite over `--background` / `--card`. `Color.FromArgb` lists (a,) r, g, b. "Replaces" names the Xadd-in constants that carry the same role today, across the audit's three palettes: DialogTheme, ViewerTheme and EtlStyles (Xadd-in/docs/design-system/MBIXADDIN_GLOBAL_MAPPING.md:355). Border tiers are in §2.7 and `--ring` is in §2.9.

| Token (utilities) | Role at the pin | Expression | Light | Dark | `Color.FromArgb` light / dark | Replaces in Xadd-in | Cls |
|---|---|---|---|---|---|---|---|
| `--background` (bg, bg-dash-sidebar, bg-alternative) | canvas; Dialog plate (packages/ui/src/components/shadcn/ui/dialog.tsx@86c813ec:73); sidebar (apps/studio/styles/globals.css@86c813ec:151) | oklch(surface, chroma×0.5, surface-hue) (packages/ui/build/css/source/semantic.css@86c813ec:145) | #fdfdfd | #131413 | (253,253,253) / (19,20,19) | DialogTheme.Surface and FooterSurface (Xadd-in/mbiXaddin/Infrastructure/UI/DialogTheme.cs:50-51); a footer keeps the plate and gains a `--border` rule. ViewerTheme.Background and SidebarBg (Xadd-in/mbiXaddin/UI/TaskPane/Views/LogViewerPanel.cs:67,69); EtlStyles Bg #FAFAFA (Xadd-in/mbiXaddin/UI/TaskPane/EtlStyles.cs:29,63); EtlInspectorView whites and entity bar (Xadd-in/mbiXaddin/UI/TaskPane/Views/EtlInspectorView.cs:80,128,202) | S |
| `--card` (bg-surface-100, bg-surface-75, bg-200) | panels, Card, grid header | canvas L + step (packages/ui/build/css/source/semantic.css@86c813ec:156) | #ffffff (L 1.019 clamps) | #181a19 | (255,255,255) / (24,26,25) | EtlStyles Card #FFF (Xadd-in/mbiXaddin/UI/TaskPane/EtlStyles.cs:29,76); SimpleUpdateView facts card | S |
| `--popover` (bg-popover, bg-dialog) | Sheet content | step × 1.5 (packages/ui/build/css/source/semantic.css@86c813ec:158) | #ffffff | #1b1d1c | (255,255,255) / (27,29,28) | candidate task-pane plate (DC-F8) | S |
| `--secondary` (bg-overlay, bg-surface-300, bg-button) | menus, Select and Popover content, toasts | step × 2 (packages/ui/build/css/source/semantic.css@86c813ec:172-174) | #ffffff | #1e201f | (255,255,255) / (30,32,31) | licence plan-picker list (Xadd-in/mbiXaddin/Infrastructure/UI/LicenseActivationDialog.cs:309-344) | S |
| `--muted` (bg-surface-200, bg-muted) | subtle fill; inline code | fg at muted alpha (packages/ui/build/css/source/semantic.css@86c813ec:185) | #03030307 → #f7f7f7 / #f8f8f8 | #edefee08 → #1a1b1b / #1f2120 | (7,3,3,3) / (8,237,239,238) | ViewerTheme.SurfaceAlt (Xadd-in/mbiXaddin/UI/TaskPane/Views/LogViewerPanel.cs:68); Log Viewer chip #F0F0F0 (:1032); EtlStyles section header #F3F3F3 (Xadd-in/mbiXaddin/UI/TaskPane/EtlStyles.cs:110) | S |
| `--accent` (bg-accent, bg-selection, bg-overlay-hover, bg-control) | hover and selection: menu items, text Button, sidebar item | fg at accent alpha (packages/ui/build/css/source/semantic.css@86c813ec:194) | #0303030a → #f3f3f3 / #f5f5f5 | #edefee0d → #1e1f1e / #232423; on a `--secondary` menu #282a29 | (10,3,3,3) / (13,237,239,238) | DialogTheme.SelectionBg, a green tint #D7ECE2 that becomes neutral, and ButtonSecondaryHover (Xadd-in/mbiXaddin/Infrastructure/UI/DialogTheme.cs:63,110); ViewerTheme.SidebarHover, AccentSelection, RowSelected (Xadd-in/mbiXaddin/UI/TaskPane/Views/LogViewerPanel.cs:70,81,92); EtlStyles hovers #F5F5F5 · #EBEBEB · #EFF6FC (Xadd-in/mbiXaddin/UI/TaskPane/EtlStyles.cs:90,114,308) | S |
| `--tertiary` (bg-surface-400) | third overlay step | fg at tertiary alpha (packages/ui/build/css/source/semantic.css@86c813ec:176) | #0303030e → #f0f0f0 / #f2f2f2 | #edefee11 → #212322 / #262827 | (14,3,3,3) / (17,237,239,238) | — | S |
| `--field` (bg-field) | sunk text entry: Input, Textarea (packages/ui/src/components/shadcn/ui/input.tsx@86c813ec:14) | black at `--field-alpha` (packages/ui/build/css/source/semantic.css@86c813ec:218-219) | #00000004 → #fafafa / #fbfbfb | #0000001f → #111211 / #161716 | (4,0,0,0) / (31,0,0,0) | DialogTheme.FieldFill #F7F7F7 (Xadd-in/mbiXaddin/Infrastructure/UI/DialogTheme.cs:62); Log Viewer detail box #FCFCFC (Xadd-in/mbiXaddin/UI/TaskPane/Views/LogViewerPanel.cs:1109) | S |
| `--control-raised` (bg-control-raised) | chooser plate: Select trigger (packages/ui/src/components/shadcn/ui/select.tsx@86c813ec:50) | white at muted alpha × 0.65 (packages/ui/build/css/source/semantic.css@86c813ec:220) | #ffffff04 → #fdfdfd (no visible lift) | #ffffff05 → #181918 / #1d1f1e | (4,255,255,255) / (5,255,255,255) | licence plan-picker plate, which uses FieldFill today | S |
| `--foreground` (text-foreground) | primary text; active tab underline (border-foreground) | packages/ui/build/css/source/semantic.css@86c813ec:147-150 | #030303, 20.28:1 | #edefee, 15.99:1 | (3,3,3) / (237,239,238) | DialogTheme.Body #323232 (Xadd-in/mbiXaddin/Infrastructure/UI/DialogTheme.cs:56); ViewerTheme.Text (Xadd-in/mbiXaddin/UI/TaskPane/Views/LogViewerPanel.cs:75); EtlStyles Text #242424 (Xadd-in/mbiXaddin/UI/TaskPane/EtlStyles.cs:30,62); FluentButton secondary text Color.Black (Xadd-in/mbiXaddin/Infrastructure/UI/FluentButton.cs:118); EtlInspector hover text and the #0078D4 active tab (Xadd-in/mbiXaddin/UI/TaskPane/Views/EtlInspectorView.cs:145,174,260) | S |
| `--muted-foreground` (text-foreground-light) | 2nd tier: menu body, read-only text | packages/ui/build/css/source/semantic.css@86c813ec:186-193 | #464646, 9.28:1 | #bcbdbc, 9.80:1 | (70,70,70) / (188,189,188) | DialogTheme.Label #5A5A5A (Xadd-in/mbiXaddin/Infrastructure/UI/DialogTheme.cs:57); EtlStyles Label #5C5C5C (Xadd-in/mbiXaddin/UI/TaskPane/EtlStyles.cs:30); EtlInspector #606060 (Xadd-in/mbiXaddin/UI/TaskPane/Views/EtlInspectorView.cs:163,180,213) | S |
| `--tertiary-foreground` (text-foreground-lighter, which equals text-foreground-muted) | 3rd tier: captions, placeholders, icons | packages/ui/build/css/source/semantic.css@86c813ec:177-184; packages/ui/build/css/source/compat.css@86c813ec:17-18 | #696969, 5.40:1 | #989a99, 6.52:1 | (105,105,105) / (152,154,153) | DialogTheme.TextMuted #787878 (4.42:1 on white, against 5.49:1 for #696969) and CloseGlyph (Xadd-in/mbiXaddin/Infrastructure/UI/DialogTheme.cs:58,113); ViewerTheme.TextMuted (already #696969), TextFaint #969696 (2.96:1), LvlDebug (Xadd-in/mbiXaddin/UI/TaskPane/Views/LogViewerPanel.cs:76-77,87); EtlStyles Muted #A0A0A0 (2.61:1) and Subtle #707070 (Xadd-in/mbiXaddin/UI/TaskPane/EtlStyles.cs:29-30) | S |
| `--foreground-contrast` (text-contrast) | ink on inverted fills (bg-foreground) | packages/ui/build/css/source/semantic.css@86c813ec:154 | #fdfdfd | #131413 | (253,253,253) / (19,20,19) | — | S |
| `--primary` (bg-primary) | vivid brand: base of the ring and border-brand; RadioGroup dot | oklch(0.76 0.15 primary-hue) (packages/ui/build/css/source/semantic.css@86c813ec:167) | #45cd8e | #45cd8e | (69,205,142) both | AccentPrimary and AccentExcelGreen #217346 (Xadd-in/mbiXaddin/Infrastructure/UI/DialogTheme.cs:117; Xadd-in/mbiXaddin/UI/TaskPane/Views/LogViewerPanel.cs:80): DC-F1 | S |
| `--primary-foreground` | ink on `--primary` | packages/ui/build/css/source/semantic.css@86c813ec:168-170 | #030303, 10.19:1 | #131413, 9.12:1 | (3,3,3) / (19,20,19) | FluentButton primary text Color.White (Xadd-in/mbiXaddin/Infrastructure/UI/FluentButton.cs:103) | S |
| brand steps (bg-brand, bg-brand-200…600, text-brand-link) | the primary Button is brand-400 in light, brand-500 in dark, with text-foreground (packages/ui/src/components/Button/Button.tsx@86c813ec:30-37); Switch on is bg-brand; text-brand-link is the green text that meets contrast (apps/design-system/content/docs/typography.mdx@86c813ec:15) | HSL literals (packages/ui/build/css/themes/light.css@86c813ec:41-47; packages/ui/build/css/themes/dark.css@86c813ec:25-31) | link #0a844e (4.67:1); default #3fcf8e; 600 #097c4f; 500 #16b674; 400 #72e3ad, whose ink is 13.07:1; 200 #d3f8e4 | link #00c573 (8.12:1); default #3ecf8e; 600 #85e0ba; 500 #006239, whose ink is 6.48:1; 300 #002918 | bytes of each hex | licence link (AccentPrimary today); EtlStyles Success #107C10 and the ok pair #DFF6DD / #0E700E (Xadd-in/mbiXaddin/UI/TaskPane/EtlStyles.cs:28,188-214). Supabase has no success token; success is brand. Admonition success fills brand-400/15 = #e8f9f1 in light and brand/10 = #172720 in dark, composited from unrounded channels as §8.1 does (packages/ui-patterns/src/Admonition/Admonition.tsx@86c813ec:48-51) | S |
| `--warning` · `--warning-foreground` | warning fill and its ink | oklch(L 0.14 75) (packages/ui/build/css/source/semantic.css@86c813ec:223,235-237) | #ca8a10; ink #080503 at 6.92:1 | #f2af48; ink #080503 at 10.65:1 | (202,138,16) / (242,175,72); ink (8,5,3) | DialogTheme.AccentWarn #F0A400, whose white ink is 2.10:1 (Xadd-in/mbiXaddin/Infrastructure/UI/DialogTheme.cs:118); LvlWarn (Xadd-in/mbiXaddin/UI/TaskPane/Views/LogViewerPanel.cs:85); EtlStyles Warning #FFB900 (Xadd-in/mbiXaddin/UI/TaskPane/EtlStyles.cs:28); SchemaGuide I and U #D78214 · #B49614 (Xadd-in/mbiXaddin/UI/TaskPane/Views/SchemaGuidePanel.cs:184-185) | S |
| `--destructive` · `--destructive-foreground` | destructive fill and its ink | packages/ui/build/css/source/semantic.css@86c813ec:224-226,238-240 | #ab413e; ink #fff9f8 at 5.67:1 | #fa8880; ink #090504 at 8.60:1 | (171,65,62) / (250,136,128) | AccentError #DA3232 (Xadd-in/mbiXaddin/Infrastructure/UI/DialogTheme.cs:119); LvlError (Xadd-in/mbiXaddin/UI/TaskPane/Views/LogViewerPanel.cs:84); EtlStyles Error #D13438 (Xadd-in/mbiXaddin/UI/TaskPane/EtlStyles.cs:28); SchemaGuide R (Xadd-in/mbiXaddin/UI/TaskPane/Views/SchemaGuidePanel.cs:183); IndianRed (Xadd-in/mbiXaddin/UI/TaskPane/Views/DataExplorerPanel.cs:302); buzz flash #E62828 (Xadd-in/mbiXaddin/Infrastructure/UI/FluentDialog.cs:228). CloseHoverBg #E83C3C (Xadd-in/mbiXaddin/Infrastructure/UI/DialogTheme.cs:114) has no Supabase role: the Dialog close X goes from 20% to 100% opacity on hover (packages/ui/src/components/shadcn/ui/dialog.tsx@86c813ec:117) | S |
| `--info` · `--info-foreground` | violet status | packages/ui/build/css/source/semantic.css@86c813ec:241-244 | #6c5eba; ink #fbfbff at 5.15:1 | #9b8ff0; ink #060509 at 7.34:1 | (108,94,186) / (155,143,240) | LvlInfo #0078D4 (Xadd-in/mbiXaddin/UI/TaskPane/Views/LogViewerPanel.cs:86). AccentQuestion and EtlStyles Primary #0078D4 go to DC-F1 | S |
| warning and destructive steps 200–600 | Alert fill -200, border -400, glyph tile -600; Button warning and danger fills -300 / -400 (packages/ui/src/components/Button/Button.tsx@86c813ec:80-95) | HSL literals (packages/ui/build/css/themes/light.css@86c813ec:49-59; packages/ui/build/css/themes/dark.css@86c813ec:32-43) | warning 200 #fefbf5 · 400 #ffe3a2 · 600 #dc7b18; destructive 200 #fffcfc · 300 #fff0ee · 600 #ca3214 | warning 200 #291900 · 400 #4a2900 · 600 #db8e00; destructive 200 #1d1412 · 400 #541c15 · 600 #f16a50 | bytes of each hex | ViewerTheme.RowErrorBg and RowWarnBg (Xadd-in/mbiXaddin/UI/TaskPane/Views/LogViewerPanel.cs:90-91); EtlStyles badge and alert pairs (Xadd-in/mbiXaddin/UI/TaskPane/EtlStyles.cs:188-214,236-243) | S |
| `--border-warning` · `-destructive` · `-info` · `-brand` | borders of tinted surfaces: the status colour at 30% (packages/ui/build/css/source/semantic.css@86c813ec:246-250) | fill / 30% | #ca8a104d → #eedbb6; #ab413e4d → #e5c5c4; #6c5eba4d → #d2cde9; #45cd8e4d → #c6efdc | → #564323; #583734; #3c3955; #224c38 | (77, fill bytes) | EtlStyles alert borders #FFE090 · #F1BBBC · #BDE0FF · #9BE09B (Xadd-in/mbiXaddin/UI/TaskPane/EtlStyles.cs:236-243) | S |
| disabled, owner-drawn | opacity-50 on the whole control (packages/ui/src/components/Button/Button.tsx@86c813ec:107-108) | — | blend fill, border and text 50% toward the plate, precomputed | same | — | no disabled visual exists for FluentButton, CopyIconButton or the plan picker (Xadd-in is silent) | S |
| disabled, native controls | Windows draws the disabled state. Supabase still governs the label's words and font | — | — | — | — | standard WinForms controls (Xadd-in/docs/design-system/MBIXADDIN_GLOBAL_MAPPING.md:332-339) | P |
| SystemColors task panes | DataExplorerPanel, SchemaGuidePanel and UserGuideView take SystemColors. Supabase still governs their type, spacing and words | — | — | — | — | kept: the audit calls SystemColors a valid adapter (Xadd-in/docs/design-system/MBIXADDIN_GLOBAL_MAPPING.md:355) | P |
| IE inspector delivery | the same values, written as CSS literals; translucent tokens stay rgba() | the IE engine has no CSS variables (Xadd-in/docs/design-system/MBIXADDIN_UI_AUDIT.md:885-894) | — | — | — | EtlStyles palette (Xadd-in/mbiXaddin/UI/TaskPane/EtlStyles.cs:27-30) | G |

Painting translucent tokens in WinForms:
- Owner-drawn GDI+ fills the ARGB value over a plate that is already painted. That reproduces Supabase's behaviour on any plate.
- `Control.BackColor` and GDI text (TextRenderer) need opaque colours, so they take the composite over the plate the control sits on. The table gives composites over `--background` and `--card`. On the floating plates the values differ: light `--accent` on a menu is #f5f5f5, dark #282a29.

### 2.3 Host accent and theme selection

`#217346` against Supabase (computed):

| Measure | Excel `#217346` | Supabase |
|---|---|---|
| OKLCH | oklch(0.495 0.106 154.9) | `--primary` is oklch(0.76 0.15 159), with L and C fixed in the formula (packages/ui/build/css/source/semantic.css@86c813ec:167). Setting `--primary-hue` to 154.9 gives #52cd86, not #217346 |
| Text on the light canvas | 5.73:1 on #fdfdfd (5.82:1 on white) | `text-brand-link` #0a844e, 4.67:1 (4.75:1 on white) |
| Text on the dark canvas | 3.17:1 on #131413, below 4.5:1 | #00c573, 8.12:1 |
| Fill with ink | white ink 5.82:1. Supabase's dark ink #030303 reaches only 3.54:1 on it, so `--primary-foreground` would have to flip | #030303 on #45cd8e 10.19:1; #131413 on it 9.12:1; the primary Button's #030303 on brand-400 13.07:1 |
| As a 55% ring | #84b198 at 2.37:1 in light; #1b482f at 1.77:1 in dark | #98e3c0 at 1.47:1; #2e7a57 at 3.55:1 |
| Standing | the audit calls it the Excel host accent, not the MbiX brand. The brand is pending with ScrapeX green preferred, and it is never forced onto Office-native surfaces (Xadd-in/docs/design-system/MBIXADDIN_GLOBAL_MAPPING.md:53-59,79) | ScrapeX ships Supabase's brand-default (ScrapeX/design/tokens.css:145) |

Office and Windows state → Supabase theme:

| Signal | Supabase theme | Cls | Source or note |
|---|---|---|---|
| Supabase's own rule | light, dark, or "system", which follows the OS (apps/design-system/content/docs/theming.mdx@86c813ec:6-16; packages/ui/src/components/ThemeProvider/singleThemes.ts@86c813ec:6-11) | S | the add-in's equivalent of "system" is Office's theme |
| Office theme, light family (Colorful, White) | light | G | the Office theme setting. Xadd-in reads none today and draws a fixed light palette (Xadd-in/mbiXaddin/Infrastructure/UI/DialogTheme.cs:45-46). The theme names and the stored values need checking against Microsoft's documentation |
| Office theme, dark family (Dark Gray, Black) | dark | N | DC-F2 |
| Office "use system setting" | the Windows app mode chooses light or dark | G | Windows personalisation setting, to verify |
| Windows contrast theme | none: SystemColors on every custom surface | G | Windows contrast themes supply the colours and the add-in paints them, so the source is the platform's, not Supabase's; which SystemColors pair takes which role is §8.8 DC-A3 (N). Supabase still governs layout, type and spacing. Nothing in Xadd-in checks for high contrast today (grep) |
| `classic-dark` ("Deep dark") | not mapped | S | it keeps `--field-alpha` 0.015 (packages/ui/build/css/themes/classic-dark.css@86c813ec:1-9). A field on its canvas is #141816 on #151816, 1.00:1 (computed) |
| When to read the theme | — | N | DC-F2. The add-in knows of no theme-change event, so it would read the theme as each dialog opens and as a pane activates |
| Native controls in dark | scrollbars, ComboBox lists and TabControl tabs keep Windows' light rendering on .NET Framework 4.8 | P | to verify per control. Supabase still sets BackColor, ForeColor and Font wherever the control exposes them |

### 2.4 Typography

Families and rendering:

| Element | Supabase at the pin | Xadd-in today | Mapping | Cls |
|---|---|---|---|---|
| Sans | `--font-sans`: var(--font-sans, Circular, custom-font, Helvetica Neue, Helvetica, Arial, sans-serif) (packages/config/css/theme.css@86c813ec:360-368); Studio sets Inter (apps/studio/styles/fonts.css@86c813ec:80-84) | Segoe UI and Segoe UI Semibold (Xadd-in/mbiXaddin/Infrastructure/UI/DialogTheme.cs:85-86) | DC-F3 | S, departure (DC-F3) |
| Heading | Manrope through `--font-heading` (apps/studio/styles/globals.css@86c813ec:10-12); Studio h1–h6 are font-semibold (:222-229) | Segoe UI Semibold | DC-F3 | S, departure (DC-F3) |
| Mono | `--font-mono`: Source Code Pro, Office Code Pro, Menlo (packages/config/css/theme.css@86c813ec:369) | Consolas (Xadd-in/mbiXaddin/UI/TaskPane/Views/LogViewerPanel.cs:102-103); 'Cascadia Code','Consolas' (Xadd-in/mbiXaddin/UI/TaskPane/EtlStyles.cs:163,174) | keep the platform mono (Consolas). Source Code Pro, Consolas and Cascadia Mono all lack Arabic glyphs (cmap probe of the font files) | S, departure (DC-F3) |
| Arabic | silent: no Arabic face, Manrope ships Latin subsets only, one RTL rule (packages/config/css/theme.css@86c813ec:360-369; apps/studio/styles/fonts.css@86c813ec:39-61; packages/config/css/utilities.css@86c813ec:134-136) | Segoe UI's own Arabic glyphs; RTL is detected by \p{IsArabic} (Xadd-in/mbiXaddin/Infrastructure/UI/DialogHelper.cs:71-73) | Segoe UI Regular, Semilight, Semibold and Bold cover U+0627, U+0644, U+06CC, U+FEFB and U+0660 (cmap probe of C:/Windows/Fonts/segoeui.ttf, seguisb.ttf, segoeuisl.ttf, segoeuib.ttf); Segoe UI Variable covers none of them. ScrapeX ships Noto Sans Arabic where Supabase is silent (ScrapeX/design/tokens.css:44-98) | G |
| Weights | normal 450 (apps/studio/styles/globals.css@86c813ec:68,204); medium 500 for heading-default and strong (packages/config/typography.css@86c813ec:15,79). Studio's unlayered rules raise h1–h6 to 600 and strong to 700 (apps/studio/styles/globals.css@86c813ec:222-229,462-466) | Regular and Semibold; "Semibold carries the weight" (Xadd-in/mbiXaddin/Infrastructure/UI/DialogTheme.cs:88). Semibold+Bold outliers break that rule (Xadd-in/mbiXaddin/Infrastructure/UI/ModernDialog.cs:130; Xadd-in/mbiXaddin/UI/TaskPane/Views/LogViewerPanel.cs:97,100-101) | 450 → Regular 400; 500 and 600 → Semibold 600. The static Segoe UI files are weights 350 · 400 · 600 · 700 (OS/2 usWeightClass) | S, departure (gap: no 450 or 500 face) |
| Text path | — (web) | TextRenderer: 24 calls in 4 files. Graphics.DrawString: 15 calls in 3 files (FileListDialog 12, ModernDialog 2, FluentDialog 1) | DC-F3 | G |
| Smoothing | `-webkit-font-smoothing: antialiased` (apps/studio/styles/globals.css@86c813ec:201-202), a browser property | ClearTypeGridFit (Xadd-in/mbiXaddin/Infrastructure/UI/FluentButton.cs:83; Xadd-in/mbiXaddin/Infrastructure/UI/FluentDialog.cs:121; Xadd-in/mbiXaddin/UI/TaskPane/Views/LogViewerPanel.cs:140); AntiAliasGridFit (Xadd-in/mbiXaddin/Infrastructure/UI/ModernDialog.cs:214) | follow the user's ClearType setting, which TextRenderer does. Supabase governs nothing here | P |
| Private fonts | Studio vendors its faces (apps/studio/styles/fonts.css@86c813ec:1-84) | none: no PrivateFontCollection anywhere | needed only under DC-F3 option B | G |
| Opaque text | text tokens are opaque; utility modifiers are not (text-foreground-lighter/75, packages/ui/src/components/shadcn/ui/select.tsx@86c813ec:141) | — | GDI text ignores alpha, so a modified colour is precomputed over its plate | G |
| px → pt | CSS px = 1/96 in | fonts are in points and deliberately not passed through Scale() (Xadd-in/mbiXaddin/Infrastructure/UI/DialogTheme.cs:77-78) | pt = px × 0.75; layout px go through Scale() | G |
| Line height | no tokens: grep finds no `--leading-*` or `--text-*--line-height`, and Studio's overrides set sizes only (apps/studio/styles/globals.css@86c813ec:55-67). Class defaults are Tailwind's and are not vendored | the font's own line spacing | WinForms text uses the font's line spacing. Control heights follow Supabase's box arithmetic, e.g. 4 + 16 + 4 + 2 = 26 | G |
| Letter-spacing | literals: Badge 0.07em (packages/ui/src/components/shadcn/ui/badge.tsx@86c813ec:7); heading-meta tracking-wider (packages/config/typography.css@86c813ec:23) | none in WinForms; the inspector uses 0.5px (Xadd-in/mbiXaddin/UI/TaskPane/EtlStyles.cs:279) | TextRenderer has no tracking: drop it in WinForms and keep it in the inspector's CSS | S, departure (gap) |
| Uppercase labels | heading-meta is uppercase (packages/config/typography.css@86c813ec:23) | FontSection text is stored already uppercased (Xadd-in/mbiXaddin/Infrastructure/UI/DialogTheme.cs:100) | same rule. Arabic has no case | S |

Type scale: Studio's sizes, "optimized for Inter" (apps/studio/styles/globals.css@86c813ec:55-67), in pt at 96 DPI. Point sizes follow the display DPI, so 13px becomes 16.25 device px at 125%.

| Supabase step | px | pt | Supabase uses it for | Xadd-in today | Cls |
|---|---|---|---|---|---|
| text-[9px] | 9 | 6.75 | Badge (packages/ui/src/components/shadcn/ui/badge.tsx@86c813ec:7) | SchemaGuide 6.5 pt (Xadd-in/mbiXaddin/UI/TaskPane/Views/SchemaGuidePanel.cs:138); inspector stat label 9px (Xadd-in/mbiXaddin/UI/TaskPane/EtlStyles.cs:279) | S |
| text-[11px] | 11 | 8.25 | KeyboardShortcut pill, compute badges (packages/ui/src/components/KeyboardShortcut/KeyboardShortcut.tsx@86c813ec:59) | FontSection 8.25 Bold (Xadd-in/mbiXaddin/Infrastructure/UI/DialogTheme.cs:101); Log Viewer 8.5 (Xadd-in/mbiXaddin/UI/TaskPane/Views/LogViewerPanel.cs:99,101,103) | S |
| text-xs | 12 | 9 | Button tiny, menu items, Tooltip (packages/ui/src/components/shadcn/ui/tooltip.tsx@86c813ec:35), Card title, heading-compact and heading-meta (packages/config/typography.css@86c813ec:19,23) | FontLabel 9 (Xadd-in/mbiXaddin/Infrastructure/UI/DialogTheme.cs:98); ViewerTheme LabelFont 9 (Xadd-in/mbiXaddin/UI/TaskPane/Views/LogViewerPanel.cs:98); inspector body 12px (Xadd-in/mbiXaddin/UI/TaskPane/EtlStyles.cs:61) | G (Tailwind default, not vendored; ScrapeX records 0.75rem at ScrapeX/design/tokens.css:375-396) |
| text-sm · text-grid | 13 | 9.75 | Input and Select from md, descriptions, h4 and h5, Tabs, grid cells (apps/studio/styles/globals.css@86c813ec:15,56) | FontBody and FontBodyStrong 9.5 (Xadd-in/mbiXaddin/Infrastructure/UI/DialogTheme.cs:92,95); FluentButton 9.5 (Xadd-in/mbiXaddin/Infrastructure/UI/FluentButton.cs:41); ModernDialog body 9.5 (Xadd-in/mbiXaddin/Infrastructure/UI/ModernDialog.cs:131) | S |
| text-base | 15 | 11.25 | body text and h3 (packages/config/typography.css@86c813ec:10-12,27-29); DialogTitle is text-base at normal weight (packages/ui/src/components/shadcn/ui/dialog.tsx@86c813ec:175) | — | S |
| text-lg | 16 | 12 | SheetTitle (packages/ui/src/components/shadcn/ui/sheet.tsx@86c813ec:226); text-subTitle (packages/config/typography.css@86c813ec:31-33) | — | S |
| text-xl | 18 | 13.5 | h2 heading-section (packages/config/typography.css@86c813ec:6-8) | FontTitle 13.5 Semibold (Xadd-in/mbiXaddin/Infrastructure/UI/DialogTheme.cs:89); ModernDialog title 13 Semibold+Bold (Xadd-in/mbiXaddin/Infrastructure/UI/ModernDialog.cs:130) | S |
| text-2xl | 22 | 16.5 | h1 heading-title, tracking-tight (packages/config/typography.css@86c813ec:2-4) | — | S |
| text-3xl | 28 | 21 | defined (apps/studio/styles/globals.css@86c813ec:61); no component use is recorded in the facts | inspector stat 20px (Xadd-in/mbiXaddin/UI/TaskPane/EtlStyles.cs:278); StatsFont 11 pt (Xadd-in/mbiXaddin/UI/TaskPane/Views/LogViewerPanel.cs:97) | S |

The mapping of today's roles onto these steps is DC-F4. 9.5 pt is 12.67px, which is not a Supabase step.

### 2.5 Spacing

| Element | Supabase | px | Xadd-in today | Cls |
|---|---|---|---|---|
| Step | one Tailwind step = 0.25rem = 4px. global.css marks 1rem as px-4, and table.mdx gives hit-area-2 as 8px (packages/ui/build/css/source/global.css@86c813ec:129-130; apps/design-system/content/docs/components/table.mdx@86c813ec:197; packages/config/tailwind-plugins/hit-area.css@86c813ec:31-40) | 4N, through Scale() | most metrics sit on the 4px grid. Off it: Data Explorer toolbar 62, combo 23, button 25 (Xadd-in/mbiXaddin/UI/TaskPane/Views/DataExplorerPanel.cs:72-200) and grid row 22 (:177); Log Viewer filters 82, session item 58, sidebar 230 (Xadd-in/mbiXaddin/UI/TaskPane/Views/LogViewerPanel.cs:105-113) | S |
| Card padding | `--spacing-card` = `--card-padding-x` = 16px, py-4 (packages/config/css/theme.css@86c813ec:374; packages/ui/build/css/source/global.css@86c813ec:129-132; packages/ui/src/components/shadcn/ui/card.tsx@86c813ec:23,49,60) | 16 | SimpleUpdateView card 12 · 10 · 12 · 12 (Xadd-in/mbiXaddin/UI/TaskPane/Views/UpdateRequiredView.cs:129-145) | S |
| Content gutter | `--spacing-content` (packages/config/css/theme.css@86c813ec:373) | 21 | — | S |
| Dialog sections | small: py-4 px-4, px-5 from md. medium: py-6 px-4, px-7 from md (packages/ui/src/components/shadcn/ui/dialog.tsx@86c813ec:11-27) | 16 / 16→20; 24 / 16→28 | ModernDialog 24 all round (Xadd-in/mbiXaddin/Infrastructure/UI/ModernDialog.cs:27) | S |
| Sheet | header and section px-5 py-4; footer px-5 py-3 (packages/ui/src/components/shadcn/ui/sheet.tsx@86c813ec:197-240) | 20/16; 20/12 | SimpleUpdateView 16 · 16 · 16 · 20 (Xadd-in/mbiXaddin/UI/TaskPane/Views/UpdateRequiredView.cs:79-80) | S |
| Gaps | footer and action rows gap-2; Admonition gap-3; table actions at least gap-x-2 (apps/design-system/content/docs/components/table.mdx@86c813ec:197) | 8 · 12 | ButtonSpacing 8 (Xadd-in/mbiXaddin/Infrastructure/UI/DialogTheme.cs:106); icon-to-text 16 (Xadd-in/mbiXaddin/Infrastructure/UI/ModernDialog.cs:33) | S |
| Hit area | hit-area-2 adds 8px a side to table actions; hit-area-6 adds 24px a side to the Dialog and Sheet close buttons (packages/config/tailwind-plugins/hit-area.css@86c813ec:31-49; packages/ui/src/components/shadcn/ui/dialog.tsx@86c813ec:115-121) | +8 · +24 | inflate the hit-test rectangle, not the drawn box. The 28px close box is hit-tested only on mouse down (Xadd-in/mbiXaddin/Infrastructure/UI/FluentDialog.cs:95,190-209) | S |
| DPI | Supabase works in CSS px | — | Scale() reads the primary screen's DpiX/96 once per process, with no per-monitor or DPI-change handling (Xadd-in/mbiXaddin/Infrastructure/UI/DialogTheme.cs:35-43). Task panes and the Log Viewer use raw px | G |
| Breakpoints | sm 640 and md 768 are Tailwind's; `--breakpoint-xs` 480 (packages/config/css/theme.css@86c813ec:370) | — | the add-in has no viewport, and the 420px pane (Xadd-in/mbiXaddin/UI/TaskPane/TaskPaneManager.cs:53) would always take the smallest step: DC-F8 | N |

The Figma spacing and sizing tokens (packages/ui/build/css/source/global.css@86c813ec:102-139) are referenced by nothing, so they are not adopted.

### 2.6 Radius

| Element | Supabase | px | Xadd-in today | Cls |
|---|---|---|---|---|
| rounded-md | controls: Button, Input, Select, Popover, DropdownMenu, Tooltip, inline code. The only value in the checkout is focus-inset's fallback, 0.375rem (packages/config/css/utilities.css@86c813ec:206; packages/ui/src/components/Button/Button.tsx@86c813ec:22) | 6 | FluentButton 5 (Xadd-in/mbiXaddin/Infrastructure/UI/FluentButton.cs:59) → 6; licence field and picker 3 (Xadd-in/mbiXaddin/Infrastructure/UI/LicenseActivationDialog.cs:182,380,383) → 6; Log Viewer chip 3 (Xadd-in/mbiXaddin/UI/TaskPane/Views/LogViewerPanel.cs:171) → 6 | S |
| rounded-lg | Card; Dialog uses sm:rounded-lg (packages/ui/src/components/shadcn/ui/dialog.tsx@86c813ec:72) | 8 | inspector card 4 (Xadd-in/mbiXaddin/UI/TaskPane/EtlStyles.cs:78) → 8 | G (Tailwind default; ScrapeX records 0.5rem at ScrapeX/design/tokens.css:298-312) |
| rounded-sm · rounded | StatusIcon and Admonition icon tiles; KeyboardShortcut pill | 4 | FluentDialog close hover 4 (Xadd-in/mbiXaddin/Infrastructure/UI/FluentDialog.cs:198); copy-button hover 4 (Xadd-in/mbiXaddin/Infrastructure/UI/LicenseActivationDialog.cs:675) | G (Tailwind default) |
| rounded-full | Badge, Switch, Button `rounded` (packages/ui/src/components/shadcn/ui/badge.tsx@86c813ec:7) | pill | inspector badge 3 (Xadd-in/mbiXaddin/UI/TaskPane/EtlStyles.cs:180) → pill | S |
| `--radius-panel` | defined, used nowhere (packages/config/css/theme.css@86c813ec:372) | 6 | plan tile 6 (Xadd-in/mbiXaddin/Infrastructure/UI/LicenseActivationDialog.cs:448) | S |
| Window corners | a web Dialog is sm:rounded-lg | — | DWMWCP_ROUNDSMALL (Xadd-in/mbiXaddin/Infrastructure/UI/DialogTheme.cs:178-179) plus a painted 6px border (Xadd-in/mbiXaddin/Infrastructure/UI/FluentDialog.cs:186). Windows draws the corner; whether the painted radius matches it is to verify. Supabase governs every radius inside the window | P |
| Popup corners | — | — | ToolStripDropDown plan picker. Supabase governs the rows and padding inside | P |

### 2.7 Borders: widths and tiers

`cb` = (0.05 + 0.95 × `--contrast`)²: 0.3064 in light, 0.2756 in dark. Tier colours are the foreground at an alpha. The composites are given over `--background` / `--card`.

| Element | Supabase | Light | Dark | `Color.FromArgb` light / dark | Xadd-in today | Cls |
|---|---|---|---|---|---|---|
| 1px hairline | `border`; literal 1px in prose and in the grid ring (packages/config/typography.config.js@86c813ec:99,109; apps/studio/styles/grid.css@86c813ec:39) | 1px | 1px | — | FluentDialog 1px. ModernDialog's 1.5px border in the severity accent (Xadd-in/mbiXaddin/Infrastructure/UI/ModernDialog.cs:91-92) → 1px `--border` | S |
| 2px | focus-inset outline (packages/config/css/utilities.css@86c813ec:203); active Tabs border-b-2 (packages/ui/src/components/shadcn/ui/tabs.tsx@86c813ec:10-44); grid row bars inset 2px (apps/studio/styles/grid.css@86c813ec:68,89) | 2px | 2px | — | inspector tab underline 2px (Xadd-in/mbiXaddin/UI/TaskPane/Views/EtlInspectorView.cs:145). The 3px bars → 2px: Log Viewer selection (Xadd-in/mbiXaddin/UI/TaskPane/Views/LogViewerPanel.cs:1549-1550), SimpleUpdateView stripe (Xadd-in/mbiXaddin/UI/TaskPane/Views/UpdateRequiredView.cs:260,272), inspector card edges (Xadd-in/mbiXaddin/UI/TaskPane/EtlStyles.cs:84-88) | S |
| Dashed | Button dashed variant (packages/ui/src/components/Button/Button.tsx@86c813ec:57-63) | — | — | — | — | S |
| `--border` (border, border-default, -muted, -secondary, -alternative, -button) | resting hairline and separators: fg, c × 0.54, at 2% + 20% × cb (packages/ui/build/css/source/semantic.css@86c813ec:252-254; packages/ui/build/css/source/compat.css@86c813ec:42-44,49,54) | #03030315 → #e9e9e9 / #ebebeb | #eeefee13 → #232524 / #282a29 | (21,3,3,3) / (19,238,239,238) | HairLine #ECECEC, WindowBorder #D8D8D8, RowSeparator #EEEEEE (Xadd-in/mbiXaddin/Infrastructure/UI/DialogTheme.cs:52-53,64); ViewerTheme.Border and RowSeparator (Xadd-in/mbiXaddin/UI/TaskPane/Views/LogViewerPanel.cs:71,94); EtlStyles Border #E5E5E5 (Xadd-in/mbiXaddin/UI/TaskPane/EtlStyles.cs:29); inspector rules #EDEDED and #E5E5E5 (Xadd-in/mbiXaddin/UI/TaskPane/Views/EtlInspectorView.cs:137,234); sidebar rule #EBEBEB (Xadd-in/mbiXaddin/UI/TaskPane/Views/LogViewerPanel.cs:1588) | S |
| `--input` (equals border-control and border-strong) | controls at rest: 3% + 38% × cb (packages/ui/build/css/source/semantic.css@86c813ec:255-257; packages/ui/build/css/source/compat.css@86c813ec:48,50) | #03030325 → #d9d9d9 / #dadada | #eeefee22 → #303231 / #353636 | (37,3,3,3) / (34,238,239,238) | FieldBorder #CFCFCF and ButtonSecondaryBorder #CCCCCC (Xadd-in/mbiXaddin/Infrastructure/UI/DialogTheme.cs:61,109); ViewerTheme.BorderStrong (Xadd-in/mbiXaddin/UI/TaskPane/Views/LogViewerPanel.cs:72) | S |
| `--border-overlay` | popover and dropdown frame: 4% + 34% × cb (packages/ui/build/css/source/compat.css@86c813ec:45-47) | #03030325 → #d9d9d9 / #dbdbdb | #eeefee22 → #303131 / #353635 | (37,3,3,3) / (34,238,239,238) | plan-picker frame | S |
| `--border-stronger` (equals border-button-hover) | highlighted border: 5% + 45% × cb (packages/ui/build/css/source/compat.css@86c813ec:51-55) | #03030330 → #cecece / #d0d0d0 | #eeefee2c → #393a39 / #3e3f3e | (48,3,3,3) / (44,238,239,238) | — | S |
| `--border-control-hover` | control hover and focus: Input focus, default Button hover. 12% + 58% × cb (packages/ui/build/css/source/semantic.css@86c813ec:258-265; packages/ui/src/components/Button/Button.tsx@86c813ec:41) | #0303034c → #b3b3b3 / #b4b4b4 | #eeefee47 → #505151 / #545555 | (76,3,3,3) / (71,238,239,238) | HWID field outlined in AccentPrimary (Xadd-in/mbiXaddin/Infrastructure/UI/LicenseActivationDialog.cs:182); the 2px accent border of a focused secondary FluentButton (Xadd-in/mbiXaddin/Infrastructure/UI/FluentButton.cs:111-112) | S |
| Non-text contrast | against the canvas: border 1.19, input 1.39, stronger 1.55, control-hover 2.06 in light; 1.20 · 1.43 · 1.62 · 2.32 in dark. No tier reaches 3:1, and Supabase states no target | — | — | — | today: window border 1.43, secondary-button border 1.61 | S, DC-F5 |

### 2.8 Elevation and shadow

| Element | Supabase | In WinForms | Xadd-in today | Cls |
|---|---|---|---|---|
| Model | a lightness ladder, not shadows: card +1, popover +1.5, secondary +2 steps above the canvas (packages/ui/build/css/source/semantic.css@86c813ec:59-91,156-174) | solid plates. Light clamps all three to #ffffff; dark climbs #131413 → #181a19 → #1b1d1c → #1e201f | white panels on white or #FAFAFA | S |
| Light-mode depth | the light canvas has 0.005 L of headroom, so every elevated surface is white and depth comes from borders (packages/ui/build/css/themes/light.css@86c813ec:7-14) | borders carry the depth | — | S |
| Shadow classes | Card shadow-xs; Dialog shadow-md, shadow-xs in dark (packages/ui/src/components/shadcn/ui/dialog.tsx@86c813ec:67); menus, Popover and Tooltip shadow-md; Sheet shadow-lg. The strings are Tailwind's and are not vendored; ScrapeX records shadow-xs as `0 1px 2px 0 rgb(0 0 0 / 0.05)` (ScrapeX/design/tokens.css:313-330) | — | — | G |
| Top-level dialogs | shadow-md | DWM frame extension and small round corners (Xadd-in/mbiXaddin/Infrastructure/UI/DialogTheme.cs:171-182). Supabase still governs the plate and its border | same | P |
| Popups | shadow-md | ToolStripDropDown with DropShadowEnabled (Xadd-in/mbiXaddin/Infrastructure/UI/LicenseActivationDialog.cs:309-344). Supabase still governs `--secondary` and `--border-overlay` | same | P |
| In-pane cards | Card shadow-xs | a child control cannot paint outside its own bounds, so the card gets a 1px `--border` and no shadow | SimpleUpdateView's facts card: a 1px FieldBorder frame (Xadd-in/mbiXaddin/UI/TaskPane/Views/UpdateRequiredView.cs:136) | S, departure (DC-F6) |
| Inspector CSS | shadow-xs | IE can take the Tailwind string as recorded | `0 1px 2px rgba(0,0,0,.04)`, hover `0 2px 4px .08` (Xadd-in/mbiXaddin/UI/TaskPane/EtlStyles.cs:81,83,276) | G |

### 2.9 Focus ring

| Element | Supabase | Values and WinForms mapping | Xadd-in today | Cls |
|---|---|---|---|---|
| Colour | `--ring` = `--primary` at 55%, one colour for every variant (packages/ui/build/css/source/semantic.css@86c813ec:266; apps/design-system/content/docs/accessibility.mdx@86c813ec:73-82) | #45cd8e8c, FromArgb(140,69,205,142). On the canvas it flattens to #98e3c0 (1.47:1) in light and #2e7a57 (3.55:1) in dark; on `--card`, #99e4c1 and #317d59 | primary FluentButton: a white dotted 1.5px ring inset 2px (Xadd-in/mbiXaddin/Infrastructure/UI/FluentButton.cs:76,97-100); secondary: a 2px accent border (:111-112) | S, DC-F5 |
| Geometry | focus-ring = ring-2 outside ring-offset-2 in `--background` (packages/config/css/utilities.css@86c813ec:196-197); the 2px figures are Tailwind's numbering | needs 4px around the control: draw it inside the control's own bounds or on the parent | — | S |
| Flush rows | focus-inset: a 2px outline at −2px offset, radius `--radius-md` (packages/config/css/utilities.css@86c813ec:200-208) | owner-drawn ListBox and ListView rows | none: no DrawFocusRectangle or ShowFocusCues anywhere (grep; Xadd-in/mbiXaddin/Infrastructure/UI/LicenseActivationDialog.cs:419-437; Xadd-in/mbiXaddin/UI/TaskPane/Views/LogViewerPanel.cs:953-1017) | S |
| When shown | :focus-visible only, i.e. keyboard focus (apps/design-system/content/docs/accessibility.mdx@86c813ec:73-82) | Windows keyboard cues (Control.ShowFocusCues) | drawn whenever the control is Focused (Xadd-in/mbiXaddin/Infrastructure/UI/FluentButton.cs:97) | G |
| Motion | never animate the indicator (apps/design-system/content/docs/accessibility.mdx@86c813ec:78) | — | — | S |
| Native controls | — | TextBox and ComboBox draw their own focus. Supabase still governs: never remove an indicator without a replacement | standard controls | P |
| Contrast themes | — | a 2px SystemColors.Highlight ring, painted by the add-in (§8.8 DC-A3) | none | G |

### 2.10 Density

| Element | Supabase | px | Xadd-in today | Cls |
|---|---|---|---|---|
| Control heights | tiny 26 (Button default), small 34 (Input and Select default), then medium 38, large 42, xlarge 50. SIZE_VARIANTS is outside the sparse cone; Toggle's test and MultiSelect corroborate it (packages/ui/src/components/shadcn/ui/toggle.test.tsx@86c813ec:7-14; packages/ui-patterns/src/multi-select/multi-select.tsx@86c813ec:215-222) | 26 · 34 · 38 · 42 · 50 | buttons 84×28 (Xadd-in/mbiXaddin/Infrastructure/UI/DialogTheme.cs:104-105); licence field 32 (Xadd-in/mbiXaddin/Infrastructure/UI/LicenseActivationDialog.cs:148); FileListDialog OK 96×30 (Xadd-in/mbiXaddin/Infrastructure/UI/FileListDialog.cs:152-153) | S |
| Menu and list rows | py-1.5 plus a 16px line (packages/ui/src/components/shadcn/ui/dropdown-menu.tsx@86c813ec:105) | 28 | plan list 34 (Xadd-in/mbiXaddin/Infrastructure/UI/LicenseActivationDialog.cs:312); grid rows 22, header 28 (Xadd-in/mbiXaddin/UI/TaskPane/Views/DataExplorerPanel.cs:161,177); Log Viewer rows follow the font, and RowHeight 24 is never applied (Xadd-in/mbiXaddin/UI/TaskPane/Views/LogViewerPanel.cs:112) | S |
| Table | one density: about 50.6px body rows and a 40px header (packages/ui/src/components/shadcn/ui/table.tsx@86c813ec:18,72,155) | 51 · 40 | DataGridView 22 / 28 | S |
| Tabs | py-1.5 with a 2px underline (packages/ui/src/components/shadcn/ui/tabs.tsx@86c813ec:10-44) | — | inspector tab bar 34 high (Xadd-in/mbiXaddin/UI/TaskPane/Views/EtlInspectorView.cs:124-188) | S |
| Density as a concept | Table has no size or density variant, and the docs give no density guidance | — | the audit proposes DIALOG, TASKPANE, WINDOW and DATA profiles (Xadd-in/docs/design-system/MBIXADDIN_UI_AUDIT.md:268-277) | N, DC-F8 |

### 2.11 Icons

| Element | Supabase | Xadd-in today | Cls |
|---|---|---|---|
| UI set | Lucide (apps/design-system/content/docs/icons.mdx@86c813ec:22-24). Lucide's own files and licence are not in the checkout | icons_map.json with 28 entries; 286 images in the repo (266 .png, 1 .PNG, 19 .svg); the live set is synced at runtime (Xadd-in/docs/RibbonButtonStates.md:113-117) | S |
| Custom icon contract | 24×24 viewBox, stroke currentColor, stroke-width 1.5, fill none, about 18×18 of artwork, attributes on the root only (apps/design-system/content/docs/icons.mdx@86c813ec:48-60) | no icon specification | S |
| Sizes | default 24 / 1.5 (apps/design-system/content/docs/icons.mdx@86c813ec:48). Primitives draw 16px glyphs (h-4 w-4) in 14px or 16px slots (packages/ui/src/components/shadcn/ui/select.tsx@86c813ec:62,164-165) | severity icons drawn as vectors into a 40×40 bitmap (Xadd-in/mbiXaddin/Infrastructure/UI/ModernDialog.cs:296-336) | S |
| Stroke in device px | 1.5 × size ÷ 24: 16px → 1.00px, 14px → 0.875px, 20px → 1.25px | SVG strokes are floored to 2.5 units at ≤16px and 1.8 at ≤32px (Xadd-in/mbiXaddin/Infrastructure/Icon/IconService.cs:1399), so 16px → 1.67px. SVGs render at 32 (:748), giving 2.4px | S, departure (DC-F7) |
| Tint | the same colour classes as text, and never text-destructive on a destructive action's icon (apps/design-system/content/docs/icons.mdx@86c813ec:12-20) | currentColor is replaced by #000000 (Xadd-in/mbiXaddin/Infrastructure/Icon/IconService.cs:1385) | S, departure (DC-F7) |
| Principles | Paired, Clear, Consistent (apps/design-system/content/docs/icons.mdx@86c813ec:6-10) | icon-only social buttons with ShowLabel = false (Xadd-in/mbiXaddin/mbiXRibbon.Designer.cs:396,402) | S |
| Ribbon sizes | — | 16 and 32 logical px × the DPI scale, clamped to 1–4 (Xadd-in/mbiXaddin/Infrastructure/Icon/IconService.cs:138-148). Office renders them; Supabase still governs Paired and Consistent | P |
| Office built-ins | — | the `Mso:` prefix (Xadd-in/mbiXaddin/UI/Commands/RibbonContentBuilder.cs:352,511). Supabase still governs the choice of metaphor | P |
| Status glyphs | StatusIcon 16px tile; Admonition 23px tile (packages/ui/src/components/StatusIcon.tsx@86c813ec:39-44; packages/ui-patterns/src/Admonition/AdmonitionIcons.tsx@86c813ec:15-27) | ModernDialog's vector icons; the mapping is §4.4 (Alert · Admonition), and the light-theme warning tile is §8.10 DC-A1 | S |

### 2.12 Decision candidates

Effort, risk, impact and maintenance are judged for Xadd-in as it stands. Each candidate names one recommendation; the owner decides.

**DC-F1. Accent: the Excel host `#217346` or Supabase's brand.** §2.3 has the numbers. `#217346` reads 3.17:1 as text on the dark canvas; Supabase's ink reaches only 3.54:1 on it; the hue knob cannot produce it. `#0078D4` (AccentQuestion, EtlStyles Primary) has no Supabase role either: Supabase's info is violet, and its "note" callout is neutral (packages/ui-patterns/src/Admonition/AdmonitionIcons.tsx@86c813ec:15-27).

| Option | Effort | Risk | Impact | Maintenance |
|---|---|---|---|---|
| A. Supabase brand roles on every custom surface: `--primary` and the brand steps per component, text-brand-link for green text, Information and Question neutral (note style), success as brand. `#217346` and `#0078D4` leave the custom surfaces; Office-native surfaces are untouched | medium: three palettes plus inline literals (Xadd-in/mbiXaddin/Infrastructure/UI/DialogTheme.cs:117-120; Xadd-in/mbiXaddin/UI/TaskPane/Views/LogViewerPanel.cs:80,86; Xadd-in/mbiXaddin/UI/TaskPane/EtlStyles.cs:28) | low; the product loses an Excel-green cue | one brand across ScrapeX and Xadd-in; passes in dark | one source |
| B. A, plus `#217346` kept as a named host-accent token where the UI points at Excel itself | medium | two greens in one dialog | partial | two greens to police |
| C. Override `--primary` with `#217346` | small | breaks the derivation: the ink must flip to white, and the dark ring falls to 1.77:1 | Excel look kept | a permanent departure |
| D. Keep today's accents | none | text reads 3.17:1 in dark; three palettes stay | none | high |

Recommended: **A**. The owner chose Supabase as the single reference; the audit already rules that `#217346` is not the brand (Xadd-in/docs/design-system/MBIXADDIN_GLOBAL_MAPPING.md:53-59,79); ScrapeX ships Supabase's green (ScrapeX/design/tokens.css:145).
Before → after, the licence dialog ('This device isn't activated yet', Xadd-in/mbiXaddin/Infrastructure/UI/LicenseActivationDialog.cs:155) in light Excel: title, HWID outline, plan tile and link are all `#217346`, with a white initial on the tile (5.82:1). After: title `--foreground` #030303 (20.28:1); outline `--input` #d9d9d9, turning `--border-control-hover` #b3b3b3 on focus; tile `--primary` #45cd8e with a #030303 initial (10.19:1); link `--brand-link` #0a844e (4.75:1 on white). In dark the tile and link become #45cd8e on #131413 (9.12:1) and #00c573 (8.12:1), where `#217346` text would read 3.17:1.

**DC-F2. Which signal picks light or dark, and when it is read.**

| Option | Effort | Risk | Impact | Maintenance |
|---|---|---|---|---|
| A. Follow Office's theme: the light family → light; the dark family (Dark Gray, Black) → dark; "use system setting" → the Windows app mode; a Windows contrast theme → SystemColors. Read as each dialog opens and as a pane activates | medium: one resolver, and every custom surface paints from tokens | theme names and stored values vary by Office version and need verifying; whether Dark Gray counts as dark is part of the choice; native controls stay light in dark | dialogs match Excel's chrome | one resolver with a test per signal |
| B. Light only (today) | none | a white dialog over a black Excel | none | none |
| C. The Windows app mode only | small | ignores Office's own setting | partial | low |
| D. A setting inside the add-in | medium | one more setting to explain | full control | a persisted setting |

Recommended: **A**. Supabase's model is that "system" follows the OS (apps/design-system/content/docs/theming.mdx@86c813ec:14); inside Excel, Office's theme is that system.
Before → after, Excel on Black: an update error opens as a #FFFFFF dialog with #323232 text over black chrome. After: a #131413 plate, #edefee text (15.99:1), #232524 hairlines. Back on a light theme, the next dialog opens light. Under a Windows contrast theme, SystemColors throughout.

**DC-F3. Typeface and text path.**

| Option | Effort | Risk | Impact | Maintenance |
|---|---|---|---|---|
| A. Static Segoe UI (400 and 600) for all WinForms text and Consolas for mono, with TextRenderer as the one text path; Supabase's sizes and weights mapped (§2.4); the inspector keeps 'Segoe UI' | small: move 15 DrawString calls | low | Arabic covered by the same face; matches Office chrome; not Supabase's face | low |
| B. Ship ScrapeX's Inter, Manrope, Source Code Pro and Noto Sans Arabic | large: PrivateFontCollection plus GDI registration for TextRenderer | +2,098,292 bytes in the ClickOnce payload. The files are variable fonts whose default instances are Inter 400, Manrope 200 and Source Code Pro 200 (fvar), so a renderer that ignores the axes draws headings ExtraLight (GDI behaviour to verify). Inter has no Arabic, so Noto is required | same faces as ScrapeX | registration code and four OFL licences (ScrapeX/design/fonts/inter/OFL.txt:1-3) |
| C. Segoe UI Variable (weight axis 300–700, so 450 is reachable) | medium | no Arabic glyphs (cmap probe); Windows 10 availability to verify | weight 450 | low |

Recommended: **A**, a study-backed departure from Supabase's families. It is the only option where one face covers Arabic, renders through the platform's text stack and adds no payload.
Before → after, an Arabic warning: today ModernDialog draws its text through TextRenderer while FileListDialog uses DrawString (Xadd-in/mbiXaddin/Infrastructure/UI/FileListDialog.cs:253-285). After: the same Segoe UI glyphs on one text path, at DC-F4's sizes.

**DC-F4. Mapping today's type roles onto Supabase's scale.**

| Option | Effort | Risk | Impact | Maintenance |
|---|---|---|---|---|
| A. Exact Supabase steps in pt: labels and buttons text-xs 9; body text-sm 9.75; dialog title text-base 11.25 Regular (DialogTitle, packages/ui/src/components/shadcn/ui/dialog.tsx@86c813ec:175); pane heading text-xl 13.5 Semibold; small uppercase label heading-meta 9 | small | dialog titles shrink from 13 to 11.25 pt and lose their weight | one scale with ScrapeX | none |
| B. Keep 9.5 / 9 / 13.5 / 8.25 and label each with the nearest step | none | 9.5 pt = 12.67px is not on the scale: a permanent departure | none | departures to police |
| C. Office-native 9 pt (SystemFonts.MessageBoxFont) | small | loses Supabase's 13px body | matches Office chrome | low |

Recommended: **A**.
Before → after, ModernDialog: title Segoe UI Semibold 13 pt Bold in the accent colour, body 9.5 pt (Xadd-in/mbiXaddin/Infrastructure/UI/ModernDialog.cs:130-131). After: title 11.25 pt Regular, body 9.75 pt.

**DC-F5. Non-text contrast: the focus ring and control borders in light.** The ring reads 1.47:1 in light and 3.55:1 in dark; control borders read 1.39–2.06:1. Raising `--contrast` to 0.75 lifts control-hover to 3.35:1 but darkens the 2nd and 3rd text tiers to #232323 and #343434; at 1.0, `--input` still reads only 2.87:1 and all three text tiers collapse into #030303. For ScrapeX the owner kept Supabase's ring after seeing 1.466:1 (R-85, ScrapeX/design/tokens.css:218-227).

| Option | Effort | Risk | Impact | Maintenance |
|---|---|---|---|---|
| A. Supabase exact | none | keyboard focus is faint in light (1.47:1) | one ring across products, consistent with R-85 | none |
| B. A, but the light ring uses `--brand-link` #0a844e (4.67:1); ScrapeX used brand-600 #097c4f (5.15:1) before R-85 | small | a recorded departure that diverges from ScrapeX | meets the 3:1 of WCAG 2 SC 1.4.11 | one exception |
| C. Raise `--contrast` | small | flattens the text hierarchy; `--input` stays under 3:1 | poor | low |

Recommended: **A**, because the owner has already ruled on this exact trade-off. B is the study-backed alternative if keyboard use in Excel should outweigh cross-product identity.
Before → after, Tab through the licence dialog: today the primary button shows a white dotted ring on green, the secondary a 2px green border, and the plan list nothing. After: every focusable custom control shows the 2px ring outside a 2px canvas gap, only after Tab: #98e3c0 under A, #0a844e under B.

**DC-F6. Depth where WinForms cannot draw Supabase's shadows.**

| Option | Effort | Risk | Impact | Maintenance |
|---|---|---|---|---|
| A. The lightness ladder plus borders on every custom surface; shadows only where Windows draws them (DWM dialogs, drop-down popups); the inspector CSS takes the Tailwind strings | small | in-pane cards lose shadow-xs, which Supabase's light mode does not rely on | none lost in practice | none |
| B. Paint the shadows on parent surfaces | large: paint code in every container | clipping bugs; shadow-xs is alpha 0.05 | near invisible | high |
| C. No shadows anywhere, windows included | small | dialogs lose separation from Excel | negative | none |

Recommended: **A**.
Before → after, SimpleUpdateView's facts card: a 1px #CFCFCF frame on white. After: a 1px `--border` (#ebebeb) on `--card`; in dark, #282a29 on #181a19.

**DC-F7. Icons on custom surfaces.**

| Option | Effort | Risk | Impact | Maintenance |
|---|---|---|---|---|
| A. Lucide for dialogs and panes, through the existing SVG renderer with Supabase's stroke 1.5 and a text-token tint; the Ribbon pipeline unchanged | medium: tint and no-floor flags in the renderer, plus a curated set | 1.0px strokes at 16px on 100% displays look light, which is what the 2.5 floor fixed; Lucide's files and licence must come from upstream | the same icon language as Supabase | one renderer path |
| B. Lucide everywhere, Ribbon included | large: 286 assets and state icons keyed by label (Xadd-in/docs/RibbonButtonStates.md:15-22) | Ribbon icons sit beside Office's own | maximum consistency | re-key every state |
| C. Keep today's assets and thickening | none | departs from Supabase's stroke and tint | none | low |

Recommended: **A**.
Before → after: the licence dialog's copy button paints its own rectangles and check (Xadd-in/mbiXaddin/Infrastructure/UI/LicenseActivationDialog.cs:668-705). After: Lucide copy and check icons at 16px with 1px strokes in `--tertiary-foreground` (#696969 light, #989a99 dark).

**DC-F8. Task-pane and dialog profiles: plate, padding, control height.** Supabase gives per-component metrics but no density concept, and it picks paddings by viewport breakpoint, which an add-in does not have.

| Option | Effort | Risk | Impact | Maintenance |
|---|---|---|---|---|
| A. Two profiles taken from Supabase components. Dialogs: Dialog padding "small" as at md and up (16px top and bottom, 20px sides) on the Dialog-type windows, AlertDialog's own rows on ModernDialog (§4.3), footer buttons tiny 26px. Task panes: Sheet metrics (20px sides, 16px top and bottom) on `--background`, inputs small 34px, buttons tiny 26px, list rows 28px. The Log Viewer window uses the task-pane rows | medium | content width changes: a 350px ModernDialog has 310px of content against 302px today | every surface on Supabase numbers | two profiles |
| B. One profile: Supabase as it resolves below 640px (16px padding everywhere) | small | the 1400px Log Viewer gets phone paddings | simpler | one profile |
| C. Keep the audit's profiles with today's numbers | none | 22px rows and 28px buttons are not Supabase heights | none | departures |

Recommended: **A**. The task-pane plate is `--background` rather than the Sheet's `--popover`, because the pane is Office's side panel, not a sheet floating over the add-in's own page. In light the two are #fdfdfd and #ffffff; in dark, #131413 and #1b1d1c.
Before → after, SimpleUpdateView, the only pane a Release user reaches: padding 16 · 16 · 16 · 20 and a native FlatStyle.System install button at least 120×28 (Xadd-in/mbiXaddin/UI/TaskPane/Views/UpdateRequiredView.cs:79-80,201-215). After: 20px sides, 16px top and bottom, and the same native button sized to its label with a 26px minimum height.

**DC-F9. Delivering the tokens to C#: computed at build time or at run time.**

| Option | Effort | Risk | Impact | Maintenance |
|---|---|---|---|---|
| A. One table of resolved light and dark constants, with a test in the net8 UI.Tests project that re-evaluates Supabase's formulas from §2.1's inputs and asserts every constant; EtlStyles' CSS is built from the same table | medium | low | DRY across the three palettes | re-run the test at a new pin |
| B. Evaluate OKLCH at run time from the inputs | medium | colour maths on the startup path | live retheming, which no signal needs (§2.1) | evaluator code ships |
| C. Copy the hex from this document, with no derivation test | small | silent drift at the next pin | none | manual |

Recommended: **A**: ScrapeX's "resolved, not copied" pattern (ScrapeX/design/supabase.NOTICE.txt:41-52), plus a test that ties each constant to its formula.
Before → after: today a border change means editing three files, and five border greys already exist (#D8D8D8 and #ECECEC at Xadd-in/mbiXaddin/Infrastructure/UI/DialogTheme.cs:52-53; #E1E1E1 at Xadd-in/mbiXaddin/UI/TaskPane/Views/LogViewerPanel.cs:71; #E5E5E5 at Xadd-in/mbiXaddin/UI/TaskPane/EtlStyles.cs:29; #EDEDED at Xadd-in/mbiXaddin/UI/TaskPane/Views/EtlInspectorView.cs:137). After: one `--border` entry, and the test fails if it drifts from the formula.
