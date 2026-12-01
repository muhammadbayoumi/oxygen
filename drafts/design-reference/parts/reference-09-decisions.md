## 9. Decisions for the owner

Nothing below is decided. Each decision merges the candidates the sections raised (DC-…) into one question, with duplicates removed. Each offers two or three options, and the recommended option comes first. Every option states its effort, its risk, its impact on other code and its maintenance. Every decision ends with a before-and-after in the real add-in.

Every option that changes code comes with its tests, because the owner's guide makes tests non-negotiable (Xadd-in/mbiXaddin/GUIDE/[Guide] Claude.md:4). Where two sections disagreed, the editor re-opened the sources, and the merged decision says which way it went and why (D23, D33). The owner's request in this run is D33, with D34 beside it.

### 9.1 Index

| D | Decision | Recommended (option A) | Merges | Sections |
|---|---|---|---|---|
| D1 | How tokens reach C# | a hand-written token table under a formula test | DC-F9, DC-N1 | §2, §7 |
| D2 | Where the pin is recorded | one notice file that tests read | DC-N5 | §7 |
| D3 | How strict the literal guard starts | frozen per-file counts that may only fall | DC-N4 | §7 |
| D4 | Variant enum names | each component's own values at the pin | DC-N2 | §7 |
| D5 | Owner-drawn class names | the Mbi prefix on Supabase's type | DC-N3 | §7 |
| D6 | Brand or Excel host accent | Supabase's brand roles on custom surfaces | DC-F1 | §2 |
| D7 | Light and dark | follow Office's theme | DC-F2 | §2 |
| D8 | Windows contrast themes | one SystemColors palette | DC-A3 | §8 |
| D9 | The font and the text path | static Segoe UI on TextRenderer only | DC-F3 | §2 |
| D10 | Type roles on Supabase's scale | Supabase's steps in points | DC-F4 | §2 |
| D11 | The warning hue in light | compose from Supabase's own pairs | DC-A1 | §8, §4.4, §1.2 |
| D12 | Focus ring colour | Supabase exact | DC-F5 | §2 |
| D13 | Where and when the focus ring is drawn | Supabase's geometry inside each control, keyboard only | DC-C8 | §4 |
| D14 | Depth without shadows | the lightness ladder and borders | DC-F6 | §2 |
| D15 | Icons on custom surfaces | Lucide through the existing renderer | DC-F7 | §2 |
| D16 | Native WinForms controls: themed or left to Windows | Windows chrome, token colours where exposed, one field shell | DC-C3, DC-C9 | §4 |
| D17 | Profiles, control heights and button widths | two profiles; tiny buttons sized by their labels | DC-F8, DC-C2 | §2, §4 |
| D18 | Dialog widths | Supabase's named sizes | DC-C10 | §4 |
| D19 | Grid density and selection | 28 px rows under a 36 px header; native selection | DC-C7 | §4 |
| D20 | Footer order and the default button | Windows order; Enter on Cancel in a destructive confirm | DC-C1 | §4 |
| D21 | Dismissal, scrim and close control | Windows modality; an X on Dialog-type windows only | DC-C4 | §4 |
| D22 | Which confirmation dialogs to build | the AlertDialog shape with outcome labels | DC-C12 | §4 |
| D23 | Keyboard reach for mouse-only controls | tab stops with native key models; the owner-drawn picker stays | DC-C13, DC-A4 | §4, §8 |
| D24 | Tabs | native TabControl; a focusable inspector strip | DC-C6 | §4 |
| D25 | Text a screen reader cannot reach | real text controls | DC-A2 | §8 |
| D26 | Ribbon KeyTips and dialog access keys | explicit, in one tested table | DC-A5 | §8 |
| D27 | Transient feedback in Excel | no toast; route each message by scope | DC-C5 | §4 |
| D28 | The answer to a click on a ribbon command | keep the owner's dialog rule | DC-P4 | §5 |
| D29 | Cancelling a long ribbon run | no cancel for the sync; measure exports first | DC-P1 | §5 |
| D30 | Where row-by-row problems appear | a Problems view in the task pane | DC-P2 | §5 |
| D31 | Overwriting a worksheet | never replace | DC-P3 | §5 |
| D32 | One state host for pane views | one shared host | DC-P5 | §5 |
| D33 | **The first-run setup group** (the owner's request) | a separate group, last on the tab, that stays until setup succeeds | DC-C11, DC-P6, DC-M11 | §3, §4, §5 |
| D34 | What the setup group says after 7 s | one line at 7 s | DC-M12 | §3 |
| D35 | One motion runner | one time-based runner | DC-M1 | §3 |
| D36 | One motion vocabulary | a Supabase-named subset | DC-M10 | §3 |
| D37 | Where reduced motion comes from | Windows' animation switch, read at each start | DC-M2 | §3 |
| D38 | Dialog entry and exit | `overlay-show` in, no exit motion | DC-M3, DC-M4 | §3 |
| D39 | The outside-click buzz | keep it, follow the switch, flash in `--destructive` | DC-M5 | §3 |
| D40 | A loading indicator | a 14 px spinner that stops by 5 s | DC-M6 | §3 |
| D41 | Small transitions | Button's colour blend, opacity fades, the chevron turn | DC-M7, DC-M8 | §3 |
| D42 | Timed holds | 2 s for a copy; the larger of 4 s and Windows' setting for completion | DC-M9 | §3 |
| D43 | Case on the ribbon | sentence case, after icon keys leave the labels | DC-W1 | §6 |
| D44 | House rules where Supabase is silent | US spelling and one date formatter | DC-W2 | §6 |
| D45 | What ScreenTips and SuperTips say | state in the label, the verb in the tip | DC-W3 | §6 |
| D46 | How accessibility is tested | contrast tests plus role-and-name tests | DC-A6 | §8 |
| D47 | The order of adoption | fixes, the setup group, tokens, then surfaces by reach | new | all |

Every candidate in §2 to §8 appears exactly once in the Merges column.

### 9.2 Tokens and code

#### D1. How tokens reach C#

**Owner's direction, 2026-11-30: none of A to C as written.** Tokens and design references move to a new cross-project repository, Oxygen, which every project reads and which grows through project work. Its design (how projects read it, the token format, its relation to mbi-skills) is proposed separately and awaits the owner's choices; the options below stay as the record of what was weighed.

*Merges* DC-F9 (§2.12) and DC-N1 (§7.13). Today Xadd-in keeps three palettes: DialogTheme, ViewerTheme and EtlStyles (Xadd-in/docs/design-system/MBIXADDIN_GLOBAL_MAPPING.md:355). DialogTheme reads the screen's DPI through `Graphics.FromHwnd`, so it cannot be file-linked into the net8 tests (Xadd-in/mbiXaddin/Infrastructure/UI/DialogTheme.cs:35-43). Supabase's colours are formulas over a handful of inputs per theme (packages/ui/build/css/source/semantic.css@86c813ec:1-8; §2.1).

| Option | Effort | Risk | Impact on other code | Maintenance |
|---|---|---|---|---|
| **A. Hand-written under a test** (recommended). One pure table of resolved light and dark constants in a new Core/UI/DesignSystem, under Supabase's semantic names (ThemeColors, DesignMetrics, Variants: §7.9, §7.10). It is file-linked into the net8 UI.Tests project, where a test re-evaluates Supabase's formulas from §2.1's inputs and asserts every constant. DialogTheme keeps only WinForms work (Scale, fonts, RoundRect, DWM); ViewerTheme goes; EtlStyles formats its CSS from the table | medium: DialogTheme has 221 references in 7 files, ViewerTheme 102 in 1, EtlStyles 236 in 5, most of them helpers rather than colours (§7.13); an OKLCH evaluator in the test project | low, if moved file by file under the literal guard (D3) | every custom-painted surface reads one table; DialogTheme loses its colour members; LogViewerPanel loses ViewerTheme; EtlStyles' 164 CSS literals leave (§7.11) | at a new pin, update §2.1's inputs and the constants, and the test names every constant that drifted |
| B. Generated from the pin's CSS under a test. A tool reads semantic.css, compat.css and the theme files at the pin and writes the C# table; a test regenerates it and fails on any difference | medium to high: a parser for Supabase's `oklch()` and `calc()` expressions. The checkout lives outside the repository, so CI would fetch it by SHA, as ScrapeX's tool does (ScrapeX/tools/checkout_supabase_pin.py:33, :52-55) | medium: an upstream change of CSS syntax breaks the generator. Xadd-in already prefers a test to a generator step in its VSTO publish pipeline (Xadd-in/tests/Core.Tests/VersionConsistencyTests.cs:21-23) | the same consumers as A, plus a generator and a CI fetch step | a re-pin is mechanical, but the generator is code to keep working |
| C. A shared cross-product token file that ScrapeX and Xadd-in both read, such as ScrapeX's design/tokens.css or a file derived from it | high: a contract across two repositories and two build systems | medium to high: ScrapeX's names are not Supabase's (its `--muted` is a text colour and its `--accent` the brand: ScrapeX/design/tokens.css:137, :145), and the file carries ScrapeX's own rulings (R-85 at :218-227), so the shared file imports them or needs a neutral layer | Xadd-in's build depends on a file another repository owns | two repositories to keep in step; a ScrapeX change can break Xadd-in |

**Why A.** ScrapeX's own method is to re-derive each value by evaluating Supabase's OKLCH expressions (ScrapeX/design/supabase.NOTICE.txt:41-52). A adds a test that ties each constant to its formula, which is the owner's "extract the decision, then test the decision" (Xadd-in/tests/TESTING.md:37-58) and his DRY rule. B buys mechanical re-pins at the price of a generator. C buys one file across products at the price of coupling two repositories.

**Before → after.** Today one hover grey lives in four places under four names: DialogTheme.ButtonSecondaryHover #F0F0F0 (DialogTheme.cs:110), ViewerTheme.SidebarHover #EAEAEA (Xadd-in/mbiXaddin/UI/TaskPane/Views/LogViewerPanel.cs:70), and EtlStyles' #F5F5F5 and #EBEBEB (Xadd-in/mbiXaddin/UI/TaskPane/EtlStyles.cs:90, :114). Five border greys coexist: #D8D8D8 and #ECECEC (DialogTheme.cs:52-53), #E1E1E1 (LogViewerPanel.cs:71), #E5E5E5 (EtlStyles.cs:29) and #EDEDED (Xadd-in/mbiXaddin/UI/TaskPane/Views/EtlInspectorView.cs:137). After A, every hover reads `--accent` (#f3f3f3 on the canvas, #1e1f1e in dark) and every hairline `--border` (#e9e9e9, #232524). The test fails the build if either drifts from Supabase's formula.

#### D2. Where the pin is recorded

*Merges* DC-N5 (§7.13). Xadd-in names Supabase nowhere today (grep).

| Option | Effort | Risk | Impact on other code | Maintenance |
|---|---|---|---|---|
| **A. docs/design-system/supabase.NOTICE.txt** (recommended), with ScrapeX's structure: a `Commit <sha>` line, the files read, the licence texts and a statement of changes. It ships with the add-in, and SupabasePinTests and the citation test parse it (§7.12) | small | low; whether shipping it is required is a legal reading, and ScrapeX takes the cautious one (ScrapeX/design/supabase.NOTICE.txt:71-84) | one content file and two tests in UI.Tests | a re-pin edits one line, and the tests list what to reopen |
| B. A `<supabasePin>` property in Directory.Build.props, read the way addinVersion is (Xadd-in/Directory.Build.props:3-4), plus a notice without the SHA | small | the notice and the pin can drift apart | Directory.Build.props and the tests that read it | two files to keep in step |
| C. Only the `@86c813ec` citations in the documents | none | nothing checks them, so a re-pin leaves stale citations | none | manual |

**Why A.** One file is both pin and attribution, as ScrapeX's notice is (ScrapeX/design/supabase.NOTICE.txt:10-20).

**Before → after.** Today the pin exists only in ScrapeX and in this draft. After A, moving to a newer Supabase commit edits one line, and SupabasePinTests lists every token constant and document citation that still names 86c813ec.

#### D3. How strict the literal guard is at the start

*Merges* DC-N4 (§7.13). A scan of the 36 non-Designer files under Infrastructure/UI and UI/ finds 505 literals: 61 `Color.FromArgb`, 11 named colours, 193 CSS colours, 134 `Scale(<number>)`, 68 padding, size, width and height values, and 38 font sizes (§7.11).

| Option | Effort | Risk | Impact on other code | Maintenance |
|---|---|---|---|---|
| **A. Frozen per-file counts** (recommended) in literals-frozen.json that may only fall, plus a test that guards the guard and one that proves the scan read the add-in | small: four tests and one JSON file | low | every view change keeps or lowers its file's counts | lower the JSON when a count falls |
| B. Zero tolerance after a one-off migration of all 505 | large | high: one change across 14 files and the inspector's CSS | every view at once | none afterwards |
| C. Colours only, for now | small | the 134 `Scale(<number>)` sizes keep drifting | the colour shapes only | low |

**Why A.** It is ScrapeX's tested route (ScrapeX/tests/test_every_value_is_one_supabase_uses.py:33-51), and it works the way Xadd-in's own source-scanning guards do (Xadd-in/tests/Core.Tests/FakeAsyncGuardTests.cs:91-148).

**Before → after.** Today a change can add `Color.FromArgb(255, 249, 231)` to LogViewerPanel and nothing notices. After A the guard fails with "LogViewerPanel.cs FromArgb 26 > 25" and names ThemeColors.Warning200.

#### D4. Variant enum names where Supabase disagrees with itself

*Merges* DC-N2 (§7.13). Button says `danger` where Alert, Badge and ConfirmationModal say `destructive` (§7.3).

| Option | Effort | Risk | Impact on other code | Maintenance |
|---|---|---|---|---|
| **A. Each enum keeps its own component's values at the pin** (recommended): ButtonVariant.Danger and .Text, AlertVariant.Destructive. `Default` always means the neutral style, and every control sets its default explicitly | small | two words for one intent, as at the pin | Variants.cs; FluentButton's `IsPrimary` gives way to `Variant` (§7.10) | a rename at a later pin is mechanical |
| B. The documents' planned names now: Destructive and Ghost (apps/design-system/content/docs/components/button.mdx@86c813ec:80-98) | small | names that no file renders at the pin | the same | track whether the rename lands |
| C. One shared Intent enum beside a style-only ButtonVariant | medium | a structure Supabase does not have | a mapping layer | our own mapping to maintain |

**Why A.** Explicit, and one to one with the pin: a search reaches Button.tsx and alert.tsx directly.

**Before → after.** FluentButton has only `IsPrimary` (Xadd-in/mbiXaddin/Infrastructure/UI/FluentButton.cs:24), and ModernDialog makes its first button primary (Xadd-in/mbiXaddin/Infrastructure/UI/ModernDialog.cs:239). So 'Excel is Running' paints its force-close [Yes] in the accent fill (Xadd-in/mbiXaddin/Infrastructure/Update/UpdateService.cs:539-544). After A the call reads `Variant = ButtonVariant.Danger`: destructive-300 with foreground text, 18.61:1 in light (§8.2 T28).

#### D5. Class names for owner-drawn controls

*Merges* DC-N3 (§7.13). Supabase's stems collide with WinForms: Button and Label exactly, Checkbox and Tooltip by case only.

| Option | Effort | Risk | Impact on other code | Maintenance |
|---|---|---|---|---|
| **A. The Mbi prefix on Supabase's type** (recommended): MbiButton, MbiDialog, MbiAlertDialog now; MbiInputGroup, MbiSelect, MbiTabs, MbiBadge, MbiAdmonition and MbiStatusIcon only when built. The file name equals the type name; pane views end in View | small: FluentButton has 14 references in 5 files, FluentDialog 8 in 4, ModernDialog 11 in 5 | low | three renames and their references | none |
| B. Supabase's names verbatim in a DesignSystem namespace | small | `Button` collides with System.Windows.Forms.Button in every file that imports both | using-aliases in each such file | the aliases |
| C. Keep FluentButton, FluentDialog and ModernDialog | none | "Fluent" names Microsoft's design system while the code follows Supabase | none | a mapping to remember |

**Why A.** Explicit over clever, and in line with the project's own mbiXaddin and mbiXRibbon.

**Before → after.** A reader of LicenseActivationDialog meets FluentButton and has to look up that it is Supabase's Button. After A it reads MbiButton with `Variant = ButtonVariant.Default`, one search away from its Supabase source.

### 9.3 Identity, theme and type

#### D6. Brand or Excel host accent

**Decided by the owner, 2026-11-30: option A, Supabase's brand roles on every custom surface.**

*Merges* DC-F1 (§2.12). #217346, Excel's green, carries the brand on today's custom surfaces. Supabase's hue input cannot reproduce it, because the formula fixes lightness and chroma (packages/ui/build/css/source/semantic.css@86c813ec:167).

| Option | Effort | Risk | Impact on other code | Maintenance |
|---|---|---|---|---|
| **A. Supabase's brand roles on every custom surface** (recommended): `--primary` and the brand steps per component, `--brand-link` for green text, Information and Question neutral (Admonition's note style), success as brand. #217346 and #0078D4 leave the custom surfaces; Office-native surfaces are untouched | medium: the three palettes plus inline literals (DialogTheme.cs:117-120; LogViewerPanel.cs:80, :86; EtlStyles.cs:28) | low; the Excel-green cue is lost | DialogTheme's Accent members and `AccentFor(MessageBoxIcon)`; ViewerTheme's AccentExcelGreen and LvlInfo; EtlStyles' Primary and Success; FluentButton's primary paint | one source |
| B. A, plus #217346 kept as a named host-accent token wherever the interface points at Excel itself | medium | two greens in one dialog | as A, plus one token | two greens to police |
| C. Override `--primary` with #217346 | small | it breaks Supabase's derivation: the ink must flip to white (Supabase's #030303 reads 3.54:1 on it), the dark ring falls to 1.77:1, and #217346 text reads 3.17:1 on the dark canvas | one input changes, and every derived ring and tint moves | a permanent departure |

**Why A.** The owner chose Supabase as the single reference. The audit already calls #217346 the Excel host accent, not the brand, and names ScrapeX's green as the preferred direction (MBIXADDIN_GLOBAL_MAPPING.md:53-59, :79). ScrapeX ships Supabase's green (ScrapeX/design/tokens.css:145). Keeping today's accents, which needs no decision, leaves green text at 3.17:1 in dark.

**Before → after.** The licence dialog in light Excel: title, HWID outline, plan tile and link are all #217346, with a white initial on the tile (5.82:1). After A the title is in `--foreground` #030303 (20.28:1). The outline is `--input` #d9d9d9, turning `--border-control-hover` #b3b3b3 on focus. The tile is `--primary` #45cd8e with a #030303 initial (10.19:1), and the link is `--brand-link` #0a844e (4.75:1 on white). In dark the tile reads 9.12:1 on #131413 and the link, #00c573, 8.12:1.

#### D7. Light and dark

**Decided by the owner, 2026-11-30: option A, follow Office's theme.**

*Merges* DC-F2 (§2.12). Nothing reads Office's theme today, and every custom surface paints a fixed light palette (DialogTheme.cs:45-46).

| Option | Effort | Risk | Impact on other code | Maintenance |
|---|---|---|---|---|
| **A. Follow Office's theme** (recommended): the light family (Colorful, White) → light; the dark family (Dark Gray, Black) → dark; "use system setting" → Windows' app mode. Read when a dialog opens and when a pane activates. A Windows contrast theme goes to D8. Supabase's classic-dark is not used | medium: one resolver, and every custom surface paints from tokens (needs D1) | Office's theme names and stored values vary by version and must be verified; whether Dark Gray counts as dark is part of the choice; native scrollbars, ComboBox lists and TabControl tabs keep Windows' light rendering (to verify) | a theme resolver; ThemeColors gets Light and Dark instances; every painter takes the current instance | one resolver with a test per signal |
| B. Light only, as today (contrast themes still per D8) | none | a white dialog over a black Excel | none | none |
| C. A theme setting inside the add-in: Light, Dark or Follow Office | medium | one more setting to explain and persist | settings storage and its UI, plus A's resolver | a persisted setting |

**Why A.** Supabase's model is light, dark or "system", where system follows the OS (apps/design-system/content/docs/theming.mdx@86c813ec:14). Inside Excel, Office's theme plays that role. classic-dark keeps a field fill of 0.015, so a field reads 1.00:1 on its canvas (§2.3).

**Before → after.** Excel set to Black: an update error opens as a #FFFFFF dialog with #323232 text over black chrome. After A it opens on a #131413 plate, with #edefee text (15.99:1) and #232524 hairlines. Back on a light theme, the next dialog opens light.

#### D8. Behaviour under a Windows contrast theme

*Merges* DC-A3 (§8.10). Supabase has no forced-colours handling, and ScrapeX records the same gap (ScrapeX/docs/DESIGN-SYSTEM-SOURCES.md:214).

| Option | Effort | Risk | Impact on other code | Maintenance |
|---|---|---|---|---|
| **A. One SystemColors palette** (recommended): while `SystemInformation.HighContrast` is on, every owner-drawn surface and the inspector's CSS paint Window and WindowText; Highlight with HighlightText for a primary fill; a 2px Highlight focus ring; GrayText only when disabled; HotTrack for links; no alpha. Read as D7 reads its theme | medium: one palette builder and its tests | medium: a surface that bypasses the token table keeps fixed colours, which D3's guard closes | a third ThemeColors instance; EtlStyles' CSS builder takes it | one more palette instance |
| B. Route alerts to the native MessageBox under a contrast theme, and leave the rest | small | the licence and file-list dialogs have no native fallback | DialogHelper's mode switch | low |
| C. As today: fixed light colours | none | the user's chosen colours are ignored | none | none |

**Why A.** Windows' contrast themes are the named source, and with D1 in place a third palette is cheap.

**Before → after.** Under the Night sky contrast theme, ModernDialog paints #FFFFFF with #323232 text and a severity-accent button, ignoring the user's colours. After A it paints Window and WindowText, the primary button in Highlight and HighlightText, and a 2px Highlight focus ring.

#### D9. The font and the text path

**Decided by the owner, 2026-11-30: option A, static Segoe UI on the one TextRenderer path.**

*Merges* DC-F3 (§2.12). Studio sets Inter, with Manrope for headings and Source Code Pro for mono (apps/studio/styles/fonts.css@86c813ec:80-84).

| Option | Effort | Risk | Impact on other code | Maintenance |
|---|---|---|---|---|
| **A. Static Segoe UI** (recommended), Regular 400 and Semibold 600, for all WinForms text, and Consolas for mono, with TextRenderer as the one text path; Supabase's sizes and weights mapped (§2.4); the inspector keeps 'Segoe UI' | small: move 15 DrawString calls (FileListDialog 12, ModernDialog 2, FluentDialog 1) | low | FileListDialog, ModernDialog and FluentDialog; DialogTheme's font methods become the only source, which also settles the hard-coded fonts the audit flags (MBIXADDIN_GLOBAL_MAPPING.md:353-354) | low |
| B. Ship ScrapeX's Inter, Manrope, Source Code Pro and Noto Sans Arabic | large: PrivateFontCollection plus GDI registration for TextRenderer | +2,098,292 bytes in the ClickOnce payload. The variable files default to Inter 400, Manrope 200 and Source Code Pro 200, so a renderer that ignores the axes draws headings ExtraLight (to verify). Inter has no Arabic, so Noto is required | font loading at startup for every surface | registration code and four OFL licences |
| C. Segoe UI Variable, whose weight axis runs 300 to 700, so Supabase's 450 is reachable | medium | no Arabic glyphs (probe of the font file); availability on Windows 10 to verify | as A, plus variable-font handling | low |

**Why A.** It is a study-backed departure from Supabase's families. It is the only option where one face covers Arabic (U+0627, U+0644, U+06CC, U+FEFB and U+0660 are in the static Segoe UI files, §2.4), renders through the platform's text stack and adds no payload.

**Before → after.** An Arabic warning: ModernDialog draws its text through TextRenderer while FileListDialog draws through DrawString (Xadd-in/mbiXaddin/Infrastructure/UI/FileListDialog.cs:253-285), so the two measure and smooth text differently. After A both show the same Segoe UI glyphs on one TextRenderer path, at D10's sizes.

#### D10. Today's type roles on Supabase's scale

*Merges* DC-F4 (§2.12). Studio's sizes convert exactly to points at px × 0.75 (apps/studio/styles/globals.css@86c813ec:55-67).

| Option | Effort | Risk | Impact on other code | Maintenance |
|---|---|---|---|---|
| **A. Supabase's steps in points** (recommended): labels and buttons text-xs, 9 pt; body text-sm, 9.75 pt; dialog title text-base, 11.25 pt Regular, as DialogTitle (packages/ui/src/components/shadcn/ui/dialog.tsx@86c813ec:175); pane heading text-xl, 13.5 pt Semibold; small uppercase label heading-meta, 9 pt | small | dialog titles shrink from 13 or 13.5 pt and lose their weight | DialogTheme's five font methods; the fonts ModernDialog and FluentButton hard-code | none |
| B. Keep 9.5, 9, 13.5 and 8.25 pt and label each with the nearest step | none | 9.5 pt is 12.67 px, not a Supabase step: a permanent departure | none | departures to police |
| C. Office's 9 pt (SystemFonts.MessageBoxFont) everywhere | small | loses Supabase's 13 px body and its hierarchy | every font call | low |

**Why A.** FontTitle's 13.5 pt already equals text-xl and FontLabel's 9 pt equals text-xs; only the 9.5 pt body and the dialog-title role sit off the scale. Whether GDI renders 9.5 and 9.75 pt identically at 96 DPI is to verify (§2.12).

**Before → after.** ModernDialog's title is Segoe UI Semibold 13 pt, bold, in the severity accent, over a 9.5 pt body (ModernDialog.cs:130-131). After A the title is 11.25 pt Regular in `--foreground`, over a 9.75 pt body.

#### D11. The warning hue in the light theme

*Merges* DC-A1 (§8.10), with the warning departures of §4.4 (Badge, ErrorDisplay) and §1.2 (the worksheet's Warning banner). In light, Supabase's warning hue fails wherever it is text or a glyph on a light plate, at 2.68 to 2.997:1; dark passes at 5.79:1 or more (§8.2, §8.3).

| Option | Effort | Risk | Impact on other code | Maintenance |
|---|---|---|---|---|
| **A. Compose from Supabase's own pairs in light** (recommended): warning words in `--foreground` or `--muted-foreground`; the hue only as a fill (a `--warning` tile, the warning-200 to -400 plates); a glyph on a warning fill in `--warning-foreground` (6.92:1); a success glyph in `--primary-foreground` on `--primary` (10.19:1). Dark stays Supabase-exact | small: the warning entries of the style tables | low | ButtonStyles, AlertStyles, BadgeStyles; ModernDialog's warning title and button; the Log Viewer's LvlWarn; EtlStyles' warning text; the Schema Guide's priority letters | one rule, held by ContrastTests (D46) |
| B. ScrapeX's mandate: the icon in warning-600, the words in the foreground colour (ScrapeX/docs/DESIGN-SYSTEM-SOURCES.md:244) | small | on Xadd-in's dialog plate (#fdfdfd) a warning-600 icon reads 2.997:1, just under 3:1 (3.05:1 on white) | as A | low |
| C. Supabase exact | none | light fails at 2.68 to 2.95:1 | none | none |

**Why A.** Every value stays Supabase's, and only the composition changes. That is the rule ScrapeX's design process writes down for a base value that fails WCAG: first find a composition that keeps it (ScrapeX/.claude/skills/design-the-experience/SKILL.md:98-103).

**Before → after.** A warning ModernDialog paints its title #F0A400 on white (2.10:1) and its first button white on #F0A400 (2.10:1). After A the title is #030303 on #fdfdfd (20.28:1); a #ca8a10 tile carries a #080503 triangle (6.92:1); the warning button reads #030303 on warning-300 #fff4d5 (18.81:1). In dark the tile is #f2af48 (10.65:1), and the button text is #edefee on warning-400 #4a2900 (11.30:1).

### 9.4 Focus, depth, icons and native controls

#### D12. Focus ring colour

*Merges* DC-F5 (§2.12). Supabase's ring is `--primary` at 55% for every variant (packages/ui/build/css/source/semantic.css@86c813ec:266).

| Option | Effort | Risk | Impact on other code | Maintenance |
|---|---|---|---|---|
| **A. Supabase exact** (recommended): #98e3c0 on the light canvas (1.47:1), #2e7a57 in dark (3.55:1); control borders as derived (1.39 to 2.06:1) | none | keyboard focus is faint in light | the one focus painter (D13) | none |
| B. A, but the light ring in `--brand-link` #0a844e (4.67:1), as ScrapeX used brand-600 #097c4f (5.15:1) before R-85 | small | a recorded departure that diverges from ScrapeX | one constant | one exception |
| C. Raise Supabase's `--contrast` input | small | at 0.75 the control-hover border reaches 3.35:1, but the 2nd and 3rd text tiers darken to #232323 and #343434; at 1.0 `--input` still reads 2.87:1 and all text tiers collapse into #030303 | every border and text tier | low |

**Why A.** The owner has already ruled on this exact trade-off: for ScrapeX he kept Supabase's ring after he was shown 1.466:1 (ScrapeX/design/tokens.css:218-227). B is the study-backed alternative if keyboard use in Excel should outweigh one ring across products; WCAG 2.2 SC 1.4.11 asks 3:1.

**Before → after.** Tabbing through the licence dialog: the primary button shows a white dotted 1.5px ring on green, the secondary a 2px green border, and the plan list nothing. After A every focusable custom control shows one 2px ring outside a 2px gap (placed per D13), in #98e3c0; under B, in #0a844e.

#### D13. Where and when the focus ring is drawn

*Merges* DC-C8 (§4.7). A WinForms control paints only inside its own bounds, and FluentButton draws its cue whenever it has focus, from the mouse or the keyboard (FluentButton.cs:97).

| Option | Effort | Risk | Impact on other code | Maintenance |
|---|---|---|---|---|
| **A. Supabase's geometry inside the control** (recommended): each owner-drawn control reserves a 4px band inside its bounds and paints the 2px gap (in the parent's colour) and the 2px ring there; dense list rows take focus-inset; all of it only while `ShowFocusCues` is true, WinForms' counterpart of `:focus-visible`. Two 4px bands make Supabase's 8px gap between footer buttons | small to medium: DialogTheme's button metrics, the field shell, the picker, tests | low: layouts shift by the band, set in one place | FluentButton, the field shell (D16), the plan picker and list, the Log Viewer's lists | low: one focus painter |
| B. focus-inset everywhere, inside the visible shape | small | medium: on a filled primary button the ring sits on the green fill and nearly vanishes | the same | low |
| C. Keep today's cues, and add a 2px accent border to custom lists | small | low | inconsistent across controls, and shown on mouse focus too | medium |

**Why A.** It keeps Supabase's geometry and rule exactly (packages/config/css/utilities.css@86c813ec:196-208; apps/design-system/content/docs/accessibility.mdx@86c813ec:73-80), and the band widens each target by 4px per side. Drawing inside the bounds is a departure by gap: WinForms has nowhere else to paint.

**Before → after.** In the licence dialog, Tab onto Cancel thickens its border to 2px green, Tab onto Send shows a white dotted ring inside the green fill, and a mouse click shows the same cues. After A both show the same ring outside a 2px gap, in D12's colour, and only after a keyboard move; the plan list's focused row shows the inset band.

#### D14. Depth where WinForms cannot draw Supabase's shadows

*Merges* DC-F6 (§2.12). Supabase's elevation is a lightness ladder (packages/ui/build/css/source/semantic.css@86c813ec:59-91), and its shadows are Tailwind strings it does not vendor (§2.8).

| Option | Effort | Risk | Impact on other code | Maintenance |
|---|---|---|---|---|
| **A. The lightness ladder plus borders** (recommended) on every custom surface; shadows only where Windows draws them (DWM dialogs, ToolStripDropDown popups); the inspector's CSS takes Tailwind's strings | small | in-pane cards lose shadow-xs, which Supabase's light theme does not rely on: every elevated light surface is #ffffff | SimpleUpdateView's card; EtlStyles' card shadow | none |
| B. Paint shadows on the parent surfaces | large: paint code in every container | clipping bugs, for a shadow-xs at alpha 0.05 | every container | high |
| C. No shadows anywhere, windows included | small | dialogs lose their separation from Excel | DialogTheme's DWM call | none |

**Why A.** A WinForms child control cannot paint outside its own bounds, and in light Supabase builds depth from borders anyway.

**Before → after.** SimpleUpdateView's facts card has a 1px #CFCFCF frame on white. After A it is a 1px `--border` (#ebebeb on the card) around `--card`; in dark, #282a29 around #181a19.

#### D15. Icons on custom surfaces

*Merges* DC-F7 (§2.12). Supabase names Lucide, with a 1.5 stroke tinted like text (apps/design-system/content/docs/icons.mdx@86c813ec:12-24, :48).

| Option | Effort | Risk | Impact on other code | Maintenance |
|---|---|---|---|---|
| **A. Lucide on dialogs and panes** (recommended), through the existing Svg 3.4.7 renderer, with Supabase's 1.5 stroke and a text-token tint; the Ribbon pipeline unchanged | medium: tint and no-floor options in the renderer, plus a curated set | 1.0px strokes at 16px look light on 100% displays, which is what today's floor fixed; Lucide's files and licence come from upstream, not the checkout | IconService's stroke floor and black recolouring gain per-call options (Xadd-in/mbiXaddin/Infrastructure/Icon/IconService.cs:1385, :1399); ModernDialog's vector severity icons; the copy button's painted glyph | one renderer path |
| B. Lucide everywhere, the Ribbon included | large: 286 assets, and state icons keyed by label (Xadd-in/docs/RibbonButtonStates.md:15-22) | Ribbon icons sit beside Office's own | icons_map.json, the icon sync, every state key | re-key every state |
| C. Keep today's assets, the stroke floor and the black recolouring | none | departs from Supabase's stroke (1.67px against 1.00px at 16px) and its tint | none | low |

**Why A.** The Ribbon is Office's (P), so only the custom surfaces need to change.

**Before → after.** The licence dialog's copy button paints its own rectangles and check (Xadd-in/mbiXaddin/Infrastructure/UI/LicenseActivationDialog.cs:668-705), and ModernDialog paints 40 × 40 vector severity glyphs. After A both use Lucide icons at 16px with 1px strokes in `--tertiary-foreground` (#696969 light, #989a99 dark).

#### D16. Native WinForms controls: themed, or left to Windows

**Decided by the owner, 2026-11-30: option A, raised to a rule for every project.** Following a design system never means a rewrite that breaks the product: use the platform's native controls, the fastest, most accurate, easiest and most sustainable choice, and customize them to look like the system. Do not rebuild its components the way it builds them. A custom-drawn control, such as the field shell below, is a recorded exception with its reason.

*Merges* DC-C3 and DC-C9 (§4.7). The audit keeps standard controls native (MBIXADDIN_GLOBAL_MAPPING.md:332-339). The update pane chose a native button on purpose: FluentButton clears to its parent's colour, which left black edges on transparent containers (Xadd-in/mbiXaddin/UI/TaskPane/Views/UpdateRequiredView.cs:187-218). The HWID field already wraps a borderless TextBox in a painted host (LicenseActivationDialog.cs:168-210).

| Option | Effort | Risk | Impact on other code | Maintenance |
|---|---|---|---|---|
| **A. Windows chrome, token colours where exposed, one field shell** (recommended). Windows draws every native control's border, states, focus, scrollbar and drop-down. The add-in sets Font everywhere, and ForeColor and BackColor from tokens wherever a control exposes them, so text boxes, lists and grids follow D7 while their scrollbars and drop-downs keep Windows' rendering (to verify). One exception: a text field in an owner-drawn dialog sits in a shared shell, Supabase's InputGroup (34 high, radius 6, an `--input` border turning `--border-control-hover`, D13's ring, the invalid state with its error line below). Pane buttons stay FlatStyle.System, with Supabase's words, order, spacing and loading label | medium: the shell (DPI, RTL, focus events, tests) and token colours on native controls | low to medium | the licence dialog's HWID host becomes the shell (MbiInputGroup, D5); SimpleUpdateView and DataExplorerPanel keep their native buttons; the SystemColors panes keep SystemColors in light, the audit's adapter (MBIXADDIN_GLOBAL_MAPPING.md:355) | low: one shell replaces per-dialog painting |
| B. Theme every native control: FlatStyle.Flat buttons coloured through FlatAppearance in panes, the shell around every TextBox (panes included), an owner-drawn ComboBox and TabControl | medium to high | medium: states half native and half ours, and the pane transparency problem FluentButton hit | every pane and dialog control | medium to high |
| C. Leave native controls untouched: SystemColors and their default fonts everywhere, with dialogs painted around them | none | in a dark theme (D7) a white text box sits on a dark dialog, and type departs from Supabase's scale | none | low |

**Why A.** It follows the audit's native boundary and keeps native editing (caret, selection, IME, clipboard, RTL). It puts Supabase's shell where Xadd-in already paints one (§4.2), and every later dialog field reuses it (DRY).

**Before → after.** SimpleUpdateView, the one Release pane, paints DialogTheme's fixed light colours around a FlatStyle.System install button. The HWID field is painted by the licence dialog alone, at radius 3 and 32 px, in a green border. After A, in light, the pane's text and card take token colours and Segoe UI at D10's sizes, and the install button stays a Windows button reading 'Install update', sized by D17. The HWID field becomes the shared shell at 34 px and radius 6, bordered in `--input`. In dark the pane plate turns #131413 with #edefee text, and the install button keeps Windows' light rendering (to verify).

### 9.5 Sizes

#### D17. Profiles, control heights and button widths

*Merges* DC-F8 (§2.12) and DC-C2 (§4.7). Supabase has no density concept, and it picks paddings by viewport width, which a 420px pane does not have (§2.10). Its dialog footers use tiny buttons at the label's own width (packages/ui/src/components/shadcn/ui/alert-dialog.tsx@86c813ec:338, :351-385).

| Option | Effort | Risk | Impact on other code | Maintenance |
|---|---|---|---|---|
| **A. Two profiles, and buttons sized by their labels** (recommended). Dialogs take Dialog's padding "small" as at md and up (16 top and bottom, 20 at the sides) on the Dialog-type windows, and AlertDialog's own rows on ModernDialog. Task panes take Sheet's metrics (20 at the sides, 16 top and bottom) on `--background`, with inputs small at 34 and list rows at 28; the Log Viewer takes the pane rows. Every button is tiny: 26 high, the label's width plus 10 a side, with an 84 floor. FileListDialog's OK joins the rule | medium: DialogTheme's metrics, button layout by preferred width, tests on the measured labels | content width changes (a 350px ModernDialog has 310px of content against 302 today); three outcome buttons need a medium dialog (D18) | DialogTheme's ButtonWidth, ButtonHeight and ButtonSpacing; ModernDialog's 24px padding; SimpleUpdateView's padding; FileListDialog's 96 × 30 OK | two profiles, one button rule |
| B. One profile, Supabase as it resolves below 640px (16 everywhere), and tiny buttons with no floor | small | the 1400px Log Viewer gets phone paddings; a 38px OK beside a 57px Cancel | as A, simpler | one profile |
| C. Keep today's numbers: 24px dialog padding, 22px rows, fixed 84 × 28 buttons truncated with an ellipsis | none | 22 and 28 are not Supabase heights, and the fixed width clips verb labels: 'Discard changes' needs 91px at 9.5 pt | none | departures to police |

**Why A.** It puts every surface on Supabase's numbers. The 84 floor is a study-backed departure that keeps short pairs even. The pane plate is `--background` rather than Sheet's `--popover`, because a docked, non-modal pane is what Supabase builds as a sidebar, not a Sheet (apps/design-system/content/docs/components/sheet.mdx@86c813ec:104-111), and its sidebar sits on `--background` (apps/studio/styles/globals.css@86c813ec:151).

**Before → after.** A 'Discard changes' button is clipped at both ends inside 84px, and FileListDialog's OK is the one 96 × 30 button. SimpleUpdateView pads 16 · 16 · 16 · 20 around a native install button at least 120 × 28 (UpdateRequiredView.cs:79-80, :209-211). After A 'Discard changes' is 108 × 26 beside an 84 × 26 Cancel. The update pane pads 20 at the sides and 16 above and below, and its button is sized to 'Install update' with a 26px minimum height.

#### D18. Dialog widths

*Merges* DC-C10 (§4.7). Supabase names its widths: 320, 384, 512, 576 and 768 (packages/ui/src/components/shadcn/ui/dialog.tsx@86c813ec:65-91), and AlertDialog defaults to 384 (alert-dialog.tsx@86c813ec:122-145).

| Option | Effort | Risk | Impact on other code | Maintenance |
|---|---|---|---|---|
| **A. Snap to Supabase's sizes** (recommended), scaled with DPI: ModernDialog small (384), or medium (512) when its text or buttons need it; LicenseActivationDialog medium (512); FileListDialog large (576) | small to medium: relayout, and retest the visual-test dialogs, the Arabic one included (Xadd-in/mbiXaddin/Infrastructure/UI/DialogHelper.cs:211-271) | low to medium: text reflows | ModernDialog's width fitting (ModernDialog.cs:31-32, :144-158); LicenseActivationDialog.cs:147; FileListDialog.cs:93; a DialogSize enum (§7.10) | low: named sizes |
| B. Keep today's widths: ModernDialog fitted between 350 and 550, 430 and 600 | none | none | none | three private widths |
| C. Snap ModernDialog only | small | low | ModernDialog | medium |

**Why A.** Named sizes become one source of truth.

**Before → after.** A two-line warning is laid out anywhere from 350 to 550 wide, depending on its text. After A it is 384 wide, or 512 for long text or the three-button confirm, and FileListDialog goes from 600 to 576 with its 148px list cap unchanged.

#### D19. Grid density and selection

*Merges* DC-C7 (§4.7). Both grids are developer-only or unreachable today.

| Option | Effort | Risk | Impact on other code | Maintenance |
|---|---|---|---|---|
| **A. `--datatable-rowheight` 28 under a 36 header** (recommended), with Supabase's head type and colours (12px uppercase in `--tertiary-foreground`); selection stays Windows Highlight | small | low: 6 fewer rows | DataExplorerPanel's and SchemaGuidePanel's grid setup | low |
| B. Keep 22 under 28, and take only the head type and colours | small | none | the same | low |
| C. Supabase's Table density, about 52 under 40 | small | medium: 60% fewer rows in a narrow pane | the same | low |

**Why A.** It is a density Supabase defines for data tables (packages/ui/build/css/source/global.css@86c813ec:133-134), the same 28 as D17's rows. Selection stays native because Supabase's selected tint equals its hover and reads 1.06:1 against the card, a study-backed departure.

**Before → after.** The 200-row preview shows 25 rows under bold system-font headers on ControlLight (Xadd-in/mbiXaddin/UI/TaskPane/Views/DataExplorerPanel.cs:134-178). After A it shows 19 rows of 28 under 12px uppercase heads, with the selected cell still in Windows Highlight.

### 9.6 Dialogs and keyboard

#### D20. Dialog footer order and the default button

*Merges* DC-C1 (§4.7). Supabase puts Cancel first and the action last, on the right (apps/design-system/content/docs/components/alert-dialog.mdx@86c813ec:88-91), and states no default-button rule. Xadd-in's dialogs put the primary first, as the kept MessageBox fallback does (DialogHelper.cs:182-199).

| Option | Effort | Risk | Impact on other code | Maintenance |
|---|---|---|---|---|
| **A. Windows order, Supabase colours** (recommended): Enter goes to the painted primary, except in a destructive confirm, where the action is painted danger and Enter goes to Cancel | small: ModernDialog's default rule, plus tests | low | ModernDialog's AcceptButton (ModernDialog.cs:106, :253-256); ShowConfirm's default (DialogHelper.cs:111-120); LicenseActivationDialog | low: one order, the fallback's |
| B. Supabase's order, Cancel left and action right, in every owner-drawn dialog | small | medium: the Modern and Classic paths would show one prompt in opposite orders | the button layout of every FluentDialog subclass | medium: two orders to explain |
| C. Supabase's order in pane footers only, Windows order in modal dialogs | small | medium: two rules | future pane forms | medium |

**Why A.** It is explicit, and consistent with the fallback that must stay (MBIXADDIN_GLOBAL_MAPPING.md:352). The departure from Supabase's order is study-backed: parity with that fallback.

**Before → after.** 'Unsaved Work Detected' paints [Yes] filled and focuses [No], so Enter answers No: Excel restarts and the new workbooks are lost (Xadd-in/mbiXaddin/UI/Commands/UpdateCommand.cs:350-359). After A, with D22's outcome labels, [Restart without saving] is painted danger, [Cancel] holds the focus and Enter, and the MessageBox fallback shows the same order.

#### D21. Dismissal, scrim and close control

*Merges* DC-C4 (§4.7). Supabase's Dialog closes on an outside click or Escape, sits on a scrim and rests its X at `opacity-20`; AlertDialog has neither outside dismissal nor an X (apps/design-system/content/docs/components/dialog.mdx@86c813ec:13-15; alert-dialog.mdx@86c813ec:98). FluentDialog buzzes on an outside click, has no scrim, and paints an X on every dialog that is not a tab stop (Xadd-in/mbiXaddin/Infrastructure/UI/FluentDialog.cs:12-14, :190-209).

| Option | Effort | Risk | Impact on other code | Maintenance |
|---|---|---|---|---|
| **A. Windows modality, Supabase's split** (recommended): the buzz (its motion is D39) and no scrim; an X on the Dialog-type windows (FileListDialog, LicenseActivationDialog) and none on the AlertDialog type (ModernDialog). The X is a tab stop named 'Close'; it rests in `--tertiary-foreground` (5.40:1 light, 6.52:1 dark) and turns `--foreground` on hover, with no red tile. Escape answers the safe choice, and callers test for the action's own result, never for "not Yes" | small: a per-subclass switch, X painting and focus, the callers' checks, tests | low | FluentDialog's close painting and hit-testing (FluentDialog.cs:190-209, :326-331); ModernDialog's X and Escape (ModernDialog.cs:95-100); the ShowConfirm callers | low |
| B. Supabase's dismissal: an outside click closes the Dialog-type windows, the buzz stays on the AlertDialog type, the X rests at `opacity-20` | medium | medium: a click into Excel throws away the dialog's input, unlike any other Windows modal; the idle X reads 1.59:1 | FluentDialog's mouse hook | medium |
| C. As today | none | the Escape and X edge in 'Unsaved Work Detected' stays | none | low |

**Why A.** It keeps the Windows modal contract and takes Supabase's line between dismissible dialogs and decisions. Two departures are study-backed: Windows disables a modal's owner instead of dimming it, and Supabase's idle X at `opacity-20` reads 1.59:1 in light and 1.77:1 in dark, under SC 1.4.11's 3:1 (§8.3 N31).

**Before → after.** In 'Unsaved Work Detected', Escape or the X returns Cancel, the caller reads "not Yes", and Excel restarts without the new workbooks (UpdateCommand.cs:350-359). After A the dialog has no X, Escape means Cancel, Cancel stops the restart, and a click on the sheet still shakes the box.

#### D22. Which confirmation dialogs to build

*Merges* DC-C12 (§4.7). Supabase routes confirmations to AlertDialog, ConfirmationModal or TextConfirmDialog, and its labels name outcomes (apps/design-system/content/docs/fragments/confirmation-modal.mdx@86c813ec:63-68). Xadd-in has only ShowConfirm with Yes and No, and the audit lists destructive actions as pending (MBIXADDIN_GLOBAL_MAPPING.md:103).

| Option | Effort | Risk | Impact on other code | Maintenance |
|---|---|---|---|---|
| **A. The AlertDialog shape only** (recommended), as an extension of ModernDialog: an action variant (primary, danger, warning) and outcome-named labels instead of Yes and No. ConfirmationModal and TextConfirmDialog wait for a Release action that needs them | small to medium | low | ModernDialog's fixed captions (ModernDialog.cs:284-288); ShowConfirm and its callers; the words in CommandDialogCopy | low |
| B. All three now | high | medium: code with no caller | three new dialogs | high |
| C. Keep Yes and No | none | medium: a question's polarity decides what Yes means | none | low |

**Why A.** It is the smallest change that names outcomes.

**Before → after.** 'Excel is Running' offers Yes, No and Cancel, explained in a bulleted message, with the force-close Yes as the filled button (UpdateService.cs:539-544); AlertDialog allows no list (alert-dialog.mdx@86c813ec:109). After A one paragraph states the consequence, and the buttons read [Close them and update] in danger, [Update anyway] and [Cancel] (§6.3 W7), in a medium dialog (D18).

#### D23. Keyboard reach for the mouse-only controls

*Merges* DC-C13 (§4.7) and DC-A4 (§8.10). In the licence dialog, the one Release form, Tab reaches only 'Visit website…', Cancel and Send. The plan picker is a Panel with a click handler, and the HWID box and the copy icon have `TabStop = false` (LicenseActivationDialog.cs:197, :219-233, :653). FileListDialog's disclosure strip and the dialog X are mouse-only too (FileListDialog.cs:105-117; FluentDialog.cs:326-331).

The two candidates disagreed. DC-C13 kept the owner-drawn picker, and DC-A4 replaced it with a native ComboBox. The editor re-opened the code: the picker's list is already a native ListBox that takes focus when its popup opens and answers Enter and Escape (LicenseActivationDialog.cs:309-344). Keeping the owner-drawn picker therefore costs only a tab stop, its opening keys and an accessible role. The audit keeps owner-drawn implementations platform-specific (Xadd-in/docs/design-system/MBIXADDIN_UI_AUDIT.md:1114), and its native list keeps existing ComboBoxes native without asking for custom ones to be converted (MBIXADDIN_GLOBAL_MAPPING.md:326-332).

| Option | Effort | Risk | Impact on other code | Maintenance |
|---|---|---|---|---|
| **A. Tab stops with their native counterparts' keys** (recommended). The picker takes the combo-box model (Alt+Down or F4 opens it; the list's arrows, Enter and Escape already work) and AccessibleRole ComboBox, with the chosen plan as its value. The copy icon becomes an icon-only button (Space and Enter, PushButton, named); the HWID box becomes a read-only tab stop; FileListDialog's strip takes Space and Enter; the X follows D21. Tab order is set explicitly, and focus is drawn per D13 | small to medium: key handling in three controls, TabIndex, one accessible object, a test per key path | low | LicenseActivationDialog, FileListDialog, FluentDialog | low |
| B. As A, but the picker becomes a native ComboBox (DropDownList with owner-drawn items) | small to medium | medium: the closed box takes Windows' frame and arrow, and whether it keeps two lines at 40px under owner-draw is to verify | the picker, its popup and its paint code are replaced | lower: a native combo |
| C. As today | none | a keyboard user cannot choose a plan or copy the Device ID, and Send asks for the highest-priced default plan (LicenseActivationDialog.cs:114, :360-367, :542-553) | none | low |

**Why A.** Supabase requires every interactive element to be reachable by keyboard (apps/design-system/content/docs/accessibility.mdx@86c813ec:24, :107) and leaves the key models to Radix, whose place the native counterparts take (G). A meets the rule with the smallest change and keeps the look the dialog was built for.

**Before → after.** A keyboard user opens the licence dialog, cannot reach the plan list or the copy icon, and Send requests the highest-priced plan. After A, Tab moves through the Device ID, then the copy icon (Space copies, and the check shows), then the plan picker (Alt+Down opens it; the arrows and Enter pick), then 'Visit website…', Cancel and Send. Narrator reads the picker as a combo box with its plan (to verify).

#### D24. Tabs: one implementation

*Merges* DC-C6 (§4.7). Three implementations exist (MBIXADDIN_GLOBAL_MAPPING.md:134), and none is reachable in Release (Xadd-in/mbiXaddin/mbiXRibbon.cs:125, :1235-1243).

| Option | Effort | Risk | Impact on other code | Maintenance |
|---|---|---|---|---|
| **A. Native TabControl where pages exist** (recommended), in the Schema Guide; the inspector's strip becomes focusable, with TabControl's keyboard model and Supabase's recipe: 13px text, a 2px `--foreground` underline, `--tertiary-foreground` when inactive | small to medium | low | EtlInspectorView's tab bar (EtlInspectorView.cs:122-192); SchemaGuidePanel | low |
| B. One shared owner-drawn strip (Supabase's Tabs, focusable, TabControl's keys) on every surface | medium | medium: keyboard and UI Automation to build and test | the inspector, the Schema Guide, future panes | medium: one component, MbiTabs |
| C. Keep all three | none | the keyboard gap stays | none | high: three ways to change |

**Why A.** It removes the keyboard gap at the smallest cost. B becomes right when a Release surface needs tabs.

**Before → after.** In the ETL inspector, a keyboard user cannot reach 'Info', and the active tab is underlined in Fluent blue #0078d4. After A, Tab reaches the strip, the arrows switch between Console and Info, and the underline is `--foreground`.

#### D25. Text a screen reader cannot reach

*Merges* DC-A2 (§8.10). ModernDialog paints its title and message with TextRenderer and never sets `Form.Text` (ModernDialog.cs:184-197; §8.7).

| Option | Effort | Risk | Impact on other code | Maintenance |
|---|---|---|---|---|
| **A. Real text** (recommended): `Form.Text` holds the title; the message sits in a token-painted, read-only Label; FileListDialog's table becomes a native ListView in Details view | medium | ModernDialog's measured layout (wrapping, RTL, the icon column) must be re-tested | ModernDialog's paint path; FileListDialog's DrawString table (FileListDialog.cs:253-288) | native controls |
| B. Keep painting, and add `Form.Text`, an AccessibleDescription, and a custom AccessibleObject per painted row | small to medium | custom accessible objects need their own bounds, navigation and tests | the same files | custom accessibility code |
| C. `Form.Text` only | small | the message and the table stay unreachable | ModernDialog | none |

**Why A.** Native text is what assistive technology reads most reliably, as the kept MessageBox already shows (MBIXADDIN_GLOBAL_MAPPING.md:341).

**Before → after.** When 'Excel is Running' opens, a screen reader reaches only the focused [Yes]; the title and the three-way explanation are paint. After A the dialog's name is its title and its message is static text, as with the native box. Narrator's exact speech is to verify.

#### D26. Ribbon KeyTips and dialog access keys

*Merges* DC-A5 (§8.10). No KeyTip is set anywhere, in the Designer or in code, and no dialog label carries an access key (grep; §8.6).

| Option | Effort | Risk | Impact on other code | Maintenance |
|---|---|---|---|---|
| **A. Explicit, in one tested table** (recommended): KeyTips on the custom tabs and on every Release control, `btnFirstRunSetup` included while it shows, kept in one Core/UI table with a uniqueness test per tab. Access keys (&) on dialog buttons that Enter and Escape do not already answer, with the underline hidden until keyboard cues show | small to medium | a clash with a built-in KeyTip on the same tab, and the KeyTip length limit, are both to verify | the Designer's KeyTip properties; FluentButton's text painting; one table and its test | one table |
| B. Office's automatic KeyTips and no access keys, as today | none | automatic letters may shift when the setup group appears and leaves (to verify) | none | none |
| C. A KeyTip for `btnFirstRunSetup` only | small | the rest stays undocumented | one control | low |

**Why A.** The owner's setup group appears and leaves, so fixed KeyTips keep every keyboard path stable around it.

**Before → after.** A keyboard user reaches RateX controls through letters Office assigns, which the add-in neither documents nor tests, and the setup button has no KeyTip of its own. After A the setup button has a fixed KeyTip while it shows, and every Release control keeps one letter sequence whether the setup group is there or not.

### 9.7 Feedback and states

#### D27. Transient feedback in Excel (the toast analogue)

*Merges* DC-C5 (§4.7). Supabase never lets a toast be the only feedback for a failure (apps/design-system/content/docs/components/sonner.mdx@86c813ec:66-72). Xadd-in already has a transient channel and a persistent one (Xadd-in/mbiXaddin/Infrastructure/UI/StatusBarService.cs:100-144; Xadd-in/mbiXaddin/UI/Notifications/NotificationUi.cs:144-211).

| Option | Effort | Risk | Impact on other code | Maintenance |
|---|---|---|---|---|
| **A. No toast component** (recommended): progress and finished work go to the status bar; things to read later go to the notifications menu; failures the user must act on go inline (Admonition, ErrorDisplay) or to a dialog | none to small: a written routing rule | low | none in code; a rule for later views | low |
| B. An owner-drawn toast window with Sonner's metrics, owned by Excel's window, bottom right, non-activating | high: window class, stacking, monitors, DPI, timers, activation, accessibility | medium to high: stolen focus and z-order against Excel | new infrastructure | high |
| C. Windows notifications: a tray balloon or a Windows toast | medium | medium: the OS can suppress them, they leave Excel, and a toast needs an app identity | a new dependency | medium |

**Why A.** It is engineered enough, and it follows Supabase's own rule with the channels Xadd-in already has.

**Before → after.** A Release export ends with the status bar's text bar reaching 100% and clearing. That stays, and a protected workbook is reported in a dialog with the fix (Xadd-in/mbiXaddin/Infrastructure/Engines/WorksheetRenderer.cs:44-48), never only as a passing line. Under B a 4 s card would also appear at Excel's bottom right.

#### D28. The answer to a click on a ribbon command

*Merges* DC-P4 (§5.14). The owner decided on 2026-08-08 that every click on the five state commands is answered by a dialog, even when nothing changed (Xadd-in/mbiXaddin/Core/UI/CommandDialogCopy.cs:19-25). Supabase asks for modals to be used sparingly (apps/design-system/content/docs/ui-patterns/modality.mdx@86c813ec:6-12).

| Option | Effort | Risk | Impact on other code | Maintenance |
|---|---|---|---|---|
| **A. Keep the owner's rule** (recommended): every click on the five commands ends in a dialog, and the label and status bar update as well; background runs stay silent | none | low: more interruptions than Supabase's "sparingly" | none | low |
| B. Supabase's scope rule: success and "nothing to do" show only on the label, the ScreenTip and the status bar; dialogs only for failures to act on and for confirmations | small: five commands and CommandDialogCopyTests | medium: the dead click the owner hit in live testing comes back (CommandDialogCopy.cs:23-25, :209-212) | the five commands' dialog calls | low |
| C. A dialog only when something changed or failed | small | medium: two rules to explain | the five commands | medium |

**Why A.** It is an owner preference, recorded before Supabase became the reference. ScrapeX ranks Supabase above earlier decisions (ScrapeX/docs/DESIGN-SYSTEM-SOURCES.md:203), but Xadd-in has no such rule, so the owner confirms or reverses this one.

**Before → after.** Under A, a click on 'Latest Icon Set' opens 'You're up to date' / 'Your icons are current (version …). Checked: 42 icons.' (CommandDialogCopy.cs:113-123). Under B the outcome shows in the status bar at the window's bottom edge, and the label does not change.

#### D29. Cancelling a long ribbon run

*Merges* DC-P1 (§5.14). Supabase names no cancel for long work (packages/ui/src/components/shadcn/ui/sonner-progress.tsx@86c813ec:19, :42). The sync awaits off Excel's UI thread, so Excel stays usable (Xadd-in/mbiXaddin/UI/Commands/DataCommand.cs:174-232); an export holds the UI thread with no progress, up to 100,000 rows (Xadd-in/mbiXaddin/Infrastructure/Engines/ExportEngine.cs:74, :202-212).

| Option | Effort | Risk | Impact on other code | Maintenance |
|---|---|---|---|---|
| **A. No cancel for the sync; measure exports first** (recommended): the "cancelled by the user" branch runs only at shutdown, so its log and status words change (DataCommand.cs:256-266, :594-599); then read the per-phase timings the export already logs (ExportEngine.cs:279-319) for one export at the 100,000-row cap before deciding on export progress | small | low | DataCommand's words only | low |
| B. 'Cancel sync' in the Data split button's menu while a sync runs, stopping between tables | medium: a checkpoint in SyncManager, tests for a half-synced cache | medium: whether each table's write is atomic is unverified | DataCommand, SyncManager, the ribbon menu | medium |
| C. A modal progress dialog with Cancel for any long run | medium | medium: it blocks Excel during work that leaves Excel usable today | every command | medium |

**Why A.** Excel stays usable during a sync, so a cancel buys little and risks a half-written cache. The export freeze is the real long-run problem, and it needs a measurement first.

**Before → after.** On a slow line the Data button stays on 'Syncing Data...', disabled, for as long as the server takes, and if Excel closes, the log says the user cancelled. After A the wait is the same, with Excel usable; the shutdown path logs that Excel closed; one export at the cap shows whether exports need progress of their own.

#### D30. Where row-by-row problems appear

*Merges* DC-P2 (§5.14). Xadd-in checks every raw row at ingestion and only logs the rejections (Xadd-in/mbiXaddin/Core/Validation/ValidationOrchestrator.cs:259-300).

| Option | Effort | Risk | Impact on other code | Maintenance |
|---|---|---|---|---|
| **A. A Problems view in the task pane** (recommended): a Table of Row, Column and Problem, a count line, a click that selects the cell, one 'No problems found' row when clean; a re-run replaces the list. The rules come from Core | medium | low: rows shift after edits, so the cell is checked again before it is selected | one new view; ValidationOrchestrator exposes its findings | medium |
| B. Mark problems in the sheet, with a status column or cell notes | low to medium | medium: it writes into the user's table, collides with ListObject columns and must be removable | export and sheet code | low |
| C. One dialog that lists every problem | low | medium: AlertDialog takes one paragraph and no lists (alert-dialog.mdx@86c813ec:109) | DialogHelper | low |

**Why A.** It is built from Supabase's own parts (an error on the cell, a Table, a zero-results row). It is non-modal, leaves the user's sheet untouched, and reads the same rules as ingestion (ValidationOrchestrator.cs:12-37).

**Before → after.** An author leaves Unit empty on row 23 of T_MATERIAL_PRICES. The sync rejects the row and logs it, so no Release user sees it, and the table silently holds one row fewer. After A the Problems view lists 'Row 23 · Unit · Unit is empty. Enter a unit.', and a click selects the cell.

#### D31. Overwriting a worksheet

*Merges* DC-P3 (§5.14), with the note DC-C12 makes on the same question. Release exports never overwrite: a name clash gets ' (n)'. Data Explorer deletes a same-named sheet with Excel's alerts off (DataExplorerPanel.cs:495; WorksheetRenderer.cs:171-174, :259-275).

| Option | Effort | Risk | Impact on other code | Maintenance |
|---|---|---|---|---|
| **A. Never replace** (recommended): every export path adds ' (n)' on a clash, as the Release export already does; Data Explorer passes `replaceExisting: false` | small: one argument, one test | low: extra sheets pile up | Data Explorer (developer) | low: one rule |
| B. Ask first: 'Replace the Rates sheet?' / 'A sheet named Rates already exists. Replacing it deletes everything on it.' / [Replace sheet] in danger, and [Cancel], which holds Enter | small to medium: needs D22's outcome buttons | low | both export paths | low |
| C. Keep today's mix | none | high: a sheet whose name matches a table, in any case, is deleted without a word | none | two rules |

**Why A.** One rule for every path, and no question needed. B stays for a future "refresh this sheet" command, where replacing is the point. Under B the action is danger, Supabase's variant for deleting data (apps/design-system/content/docs/components/button.mdx@86c813ec:80-84), because a replace deletes the old sheet before it writes the new one.

**Before → after.** A tester annotates the sheet an earlier Data Explorer export created. Exporting the table again deletes that sheet and the notes with it, with Excel's prompt suppressed. After A the new export lands on 'T_MATERIAL_PRICES (1)', and the notes stay.

#### D32. One state host for task-pane views

*Merges* DC-P5 (§5.14). Supabase keeps empty, zero-results and error apart (apps/design-system/content/docs/ui-patterns/empty-states.mdx@86c813ec:12-15; sonner.mdx@86c813ec:71-72).

| Option | Effort | Risk | Impact on other code | Maintenance |
|---|---|---|---|---|
| **A. One shared host** (recommended) for loading (the content stays, dimmed, under 'Loading {thing}...' and D40's spinner), empty (title, description, optional action) and error (title, cause, [Try again]). Each view passes its words and gets three state tests | medium | low | DataExplorerPanel, LogViewerPanel, SimpleUpdateView, later views | low: DRY |
| B. Fix each view: Data Explorer's failure shown as empty, a neutral colour for empty, a named loading label | small | low | DataExplorerPanel | medium: the views drift apart again |
| C. Nothing | none | medium: a failed read keeps looking like an empty table | none | none |

**Why A.** One host makes every view keep the three states apart in the same way.

**Before → after.** A query that throws is caught, an empty table is bound, and the info line says 'Table is empty. No data to display.' in IndianRed (DataExplorerPanel.cs:299-302, :369-373). After A it says 'Couldn't read T_MATERIAL_PRICES', with the cause and [Try again]; a table that really is empty says 'No rows yet. Sync your data to fill this table.' in neutral text.

### 9.8 The first-run setup group

#### D33. The first-run setup group (the owner's request)

*Merges* DC-C11 (§4.7), DC-P6 (§5.14) and DC-M11 (§3.11); the words come from §5.13 and §6.3 W3, and the ids from §7 R7.

The owner asked on 2026-11-29 for a separate group that shows during the first-run install phase and disappears afterwards, instead of changing an existing group. Today a fresh install, detected by its missing icon manifest, reduces the ribbon to btnSyncIcons inside group2 'mbiX add-in'. Its two siblings and every other group, across all four tabs, are hidden. The button reads 'Setting Up mbiX... [■■■■□□□□□□] 40%', and everything returns on any terminal icon state, Error included, or after 30 s (mbiXRibbon.cs:307-388; Xadd-in/mbiXaddin/Core/UI/BootPresentation.cs:38, :66-93). The code's own rule is that failure is an outcome, not a reason to stay hidden (BootPresentation.cs:15-21).

The three candidates disagreed on the exit. DC-C11 A and DC-M11 A hid the group at any terminal state or at the backstop; DC-P6 A kept it after a failure. The merge keeps the code's rule for the rest of the ribbon, which always comes back, and DC-P6's rule for the setup group, which stays until setup succeeds. Placing the group last on the tab removes the cost DC-M11 C warned about: a later exit that moves other groups under the pointer.

| Option | Effort | Risk | Impact on other code | Maintenance |
|---|---|---|---|---|
| **A. A separate group that stays until setup succeeds** (recommended). A new group, `grpFirstRunSetup`, holding `btnFirstRunSetup`. It is hidden in the Designer and placed last on the RateX tab, after grpConsole (Xadd-in/mbiXaddin/mbiXRibbon.Designer.cs:177-187), and shown alone during the first run; group2 is untouched. The group reads 'Setup' in every state. Its button reads 'Setting up... [■■■■□□□□□□] 40%', with the ScreenTip 'Set up mbiX add-in' and the SuperTip 'Downloading the icons the add-in needs. This happens once.' It shows an Office built-in image, because no icon file exists yet (Xadd-in/Icons/icons_map.json:118; the 'Mso:' convention, Xadd-in/mbiXaddin/Core/Entities/RibbonControlEntity.cs:249). The exits: on success (Succeeded, UpToDate) the group hides and the rest returns in one ribbon update, with no hold. On Error, Cached or offline, the rest returns and the group stays as 'Retry setup', with a SuperTip that names the cause. At the 30 s backstop the rest returns and the group keeps its bar until the icon lane ends. A pending required update reveals the full ribbon at once, so 'Critical Update' can be reached. Once an icon set exists, no later launch shows the group | small to medium: a Designer group and button; IconCommand's first-run branch moves to it (Xadd-in/mbiXaddin/UI/Commands/IconCommand.cs:318-338); the per-control sibling hiding goes; one more exit rule | low: today's exits plus one. Two things are to verify in Excel: that the other groups keep their sizes when the last group leaves, and that a Large button keeps its bar on one line | mbiXRibbon's boot code; IconButtonView's first-run branch (Xadd-in/mbiXaddin/Core/UI/RibbonButtonView.cs:741-759); Xadd-in/tests/UI.Tests/BootPresentationTests.cs, Xadd-in/tests/Sync.Tests/FirstRunCaptionWiringGuardTests.cs and Xadd-in/tests/Icon.Tests/StateIconCoverageTests.cs | lower: one hide list instead of two |
| B. As A, but the group hides at any terminal icon state, Error included, and at the backstop, as the ribbon reveals today (BootPresentation.cs:76-93). A failure then shows only on the icon button inside the restored ribbon, as 'Icon Sync Failed' (RibbonButtonView.cs:664) | small | medium: a failed setup looks like a finished one, with blank icons; the next launch shows setup again, because a failed first download writes no manifest (Xadd-in/mbiXaddin/Core/AddinState.cs:127-132) | as A, without the extra exit rule | low |
| C. A separate group shown beside the full ribbon, with nothing hidden; it leaves when the icons land | small | medium: every other group shows Office's blank placeholders until the icons arrive, the picture the code calls confusing (mbiXRibbon.cs:274-277, :312-316) | the ribbon only; the reduction code goes | low |

**Why A.** It is what the owner asked for: a separate group, shown at the first install, gone afterwards, with no existing group changed. It keeps the code's two exits for the rest of the ribbon. It keeps a partly completed setup on screen, as Supabase does, under a title that stays the same while the body changes (apps/design-system/content/docs/ui-patterns/connect-interstitials.mdx@86c813ec:217-219, :266). And its one update at the exit follows Supabase's guidance against layout shift (apps/design-system/content/docs/ui-patterns/empty-states.mdx@86c813ec:35).

**Before → after.** A first install behind a proxy that blocks the icon repository. Before: the 'mbiX add-in' group holds one button, 'Setting Up mbiX... [■□□□□□□□□□] 10%'; after 30 s every group returns with blank squares, and 'Icon Sync Failed' sits in a group the user has never seen. After A the tab shows only 'Setup', reading 'Setting up... [■□□□□□□□□□] 10%'. At 30 s every group returns and 'Setup' stays at the right-hand end with its bar; when the download fails, it turns into 'Retry setup', whose SuperTip says the icons could not be downloaded and the rest of the add-in works. When the proxy allows it, one click finishes setup, and the group is gone for good.

#### D34. What the setup group says after 7 s

*Merges* DC-M12 (§3.11). A first run takes 5 to 15 s on a healthy machine and 15 to 40 s on a slow one (BootPresentation.cs:7-10).

| Option | Effort | Risk | Impact on other code | Maintenance |
|---|---|---|---|---|
| **A. One line at 7 s** (recommended): with no terminal icon state at 7 s, add one Ribbon label to the setup group, with no fade, its words from §6; Studio's building state says 'This may take a few minutes' (apps/studio/components/layouts/ProjectLayout/BuildingState.tsx@86c813ec:63-84). Keep the 30 s backstop | low: one UI-thread timer, stopped and disposed at the reveal, and a label in `grpFirstRunSetup` (its id per §7 R7) | low: one Ribbon write, once | mbiXRibbon's boot code | low |
| B. The percent caption only, as today | none | low: a 20 to 40 s wait under one caption | none | none |
| C. An animated caption, cycling dots after Studio's LoadingDots | low | medium: every frame is a Ribbon label write over COM that may re-flow the group, and LoadingDots is Studio app code, not the design system | a timer that writes the label | medium |

**Why A.** Studio's cold-load shell shows only its loader for 7 s and then reveals help text (apps/studio/components/interfaces/App/ShellFallback.tsx@86c813ec:15-25; apps/studio/styles/globals.css@86c813ec:421-431). That is Supabase's own answer to a slow cold start, and here it costs one write.

**Before → after.** Behind a slow proxy, the one button shows its percentage for 20 s and nothing else. After A a second line appears at 7 s saying why a first start can take longer, the bar keeps counting, and at 30 s the full ribbon returns regardless.

### 9.9 Motion

#### D35. One motion runner, or a timer per feature

*Merges* DC-M1 (§3.11). A Forms timer lands on the 15.6 ms system tick; asking for Interval 16 gives ticks of 24.9 to 29.1 ms (§3.4).

| Option | Effort | Risk | Impact on other code | Maintenance |
|---|---|---|---|---|
| **A. One shared, time-based runner** (recommended): one Forms timer at Interval 15; progress from elapsed time through one cubic-bezier evaluator; the reduced-motion switch (D37) read at start; stopped on close, dispose and hide | medium: one class plus the §3.10 tests | low to medium: it runs on Excel's UI thread, so disposal must be tested | FluentDialog's fade and buzz timers (FluentDialog.cs:102-111, :213-242); every later motion | low: one place |
| B. Fix each timer where it is: a time-based fade at Interval 15, the buzz unchanged | low | low | local | medium: tick logic repeated per feature |
| C. No motion anywhere | low | low | every Supabase motion becomes a departure | low |

**Why A.** The fade and the buzz already duplicate timer code (the owner's DRY rule, [Guide] Claude.md:3); progress from elapsed time survives the measured tick slip; and there is one home for the switch check and for disposal.

**Before → after.** A late tick lengthens the licence dialog's fade (112 ms nominal, 125 to 133 ms measured). If the plan list lands mid-fade, the dialog stays part-transparent and then still plays its remaining steps. After A each tick draws the value for the time actually elapsed, so the entry always ends at its duration.

#### D36. One motion vocabulary

*Merges* DC-M10 (§3.11). Supabase declares no duration or easing tokens; its values sit in 26 animation tokens and in Tailwind's defaults (§3.1).

| Option | Effort | Risk | Impact on other code | Maintenance |
|---|---|---|---|---|
| **A. A Supabase-named subset** (recommended), with the pin's values and shared with ScrapeX where ScrapeX has them: the overlay curve cubic-bezier(0.16, 1, 0.3, 1), Tailwind's `ease-out` and default curve; 100, 150, 200 and 300 ms; loops of 1 s, 2 s and 2.3 s. C# names per §7.10 (Motion.Duration200, Easing.EaseOut) | low to medium | low | DesignMetrics; the fade, the buzz and the inspector's CSS read one table | low |
| B. ScrapeX's tokens exactly: 100, 150, 200 and 250 ms (ScrapeX/design/tokens.css:459-472) | low | `overlay-show` would run at 250 ms, a departure | the same | low |
| C. All 26 of Supabase's animation tokens | medium | low | 12 of them are unused at the pin | medium to high |

**Why A.** One source of truth, with Supabase's names and values, at parity with ScrapeX's guarded tokens. ScrapeX has no 300 ms token, so that gap goes back to ScrapeX.

**Before → after.** Changing how fast things move means editing the fade (14 ms × 0.14), the buzz (30 ms × 8) and the inspector's CSS (0.15s, 0.3s) one by one. After A each reads one table, and the FileListDialog and inspector chevrons share 200 ms.

#### D37. Where reduced motion comes from

*Merges* DC-M2 (§3.11). Supabase guards reduced motion per site, and its documents never mention it (§3.7).

| Option | Effort | Risk | Impact on other code | Maintenance |
|---|---|---|---|---|
| **A. Windows' switch, read when each motion starts** (recommended): `SPI_GETCLIENTAREAANIMATION`, once per cycle for a loop. FALSE means the end state at once. If the call fails, motion stays on except in a remote session, as Chromium does | low | low | the runner (D35) | low: nothing to subscribe to |
| B. Read it once at startup and refresh on `WM_SETTINGCHANGE` | low to medium | medium: a static system-event handler leaks unless it is removed | the same | medium |
| C. Ignore the setting, as Supabase's overlays and loaders do | none | fails WCAG 2.2 SC 2.3.3 (AAA), and parts company with ScrapeX in Chrome | none | low |

**Why A.** It is explicit and cheap, and it is the switch Chrome obeys on Windows, so ScrapeX obeys it too (chromium ui/gfx/animation/animation_win.cc:19-32, :40-50). The user's toggle is 'Show animations in Windows' on Windows 10 and 'Animation Effects' on Windows 11 (MDN, prefers-reduced-motion). Excel's `Application.EnableAnimations` is deprecated (Microsoft Learn).

**Before → after.** A user with Windows animations off clicks the sheet behind a ModernDialog, and the window still jumps ±8 px while its border flashes. After A it beeps, the border holds red for 240 ms, and nothing moves; ScrapeX in Chrome on the same machine is just as still.

#### D38. Dialog entry and exit

*Merges* DC-M3 and DC-M4 (§3.11). AlertDialog enters with `overlay-show`, 300 ms on the overlay curve with a 2% drift; Dialog zooms in from 95% (packages/config/css/animations.css@86c813ec:21-22, :84-104; packages/ui/src/components/shadcn/ui/dialog.tsx@86c813ec:65-74).

| Option | Effort | Risk | Impact on other code | Maintenance |
|---|---|---|---|---|
| **A. `overlay-show` in, no exit motion** (recommended): every FluentDialog enters over 300 ms on cubic-bezier(0.16, 1, 0.3, 1), Opacity 0 to 1 with a whole-pixel drop of 2% of its height, and closes at once, as today | low once D35 exists | low: the same Opacity mechanism as today | FluentDialog's fade | low |
| B. The same entry, plus `overlay-hide` cut off at 5% opacity (about 141 ms) inside the modal loop | low to medium | medium: Escape pressed twice, a programmatic close, Excel shutting down; Excel stays disabled about 141 ms after the click | FluentDialog's close path | medium |
| C. Keep today's linear tick fade and instant close | none | low; a departure with no recorded reason | none | medium: tick-based |

**Why A.** `overlay-show` is a named Supabase animation that Opacity and Location can draw; Dialog's zoom cannot be drawn cheaply (a gap). There is no exit motion because Excel stays disabled inside the modal loop: a click on the sheet during an exit beeps, is lost, and buzzes a dialog that is closing. `overlay-hide` is down to 5% opacity by about 125 ms anyway (study-backed).

**Before → after.** The warning that a protected workbook blocks an export fades in linearly, 14% per tick, where it stands. After A it is half-visible within two frames and settles 4 px into place by about 94 ms on a 220 px dialog. When the user clicks OK and at once clicks cell B2, Excel is enabled in the same message, and B2 is selected.

#### D39. The outside-click buzz

*Merges* DC-M5 (§3.11). No Supabase or Windows source covers the shake (N); the audit files the buzz as accessibility feedback (MBIXADDIN_GLOBAL_MAPPING.md:299).

| Option | Effort | Risk | Impact on other code | Maintenance |
|---|---|---|---|---|
| **A. Keep it, make it follow the switch, flash in `--destructive`** (recommended): keep the beep and the flash; shake only while animations are on, by ±`DialogTheme.Scale(8)` px; with animations off, hold the border red for 240 ms. The flash takes `--destructive`, which reads 4.86:1 against the 1px `--border` every dialog rests on under §2.7 (6.54:1 in dark; computed). The buzz runs on the shared runner and is disposed with the dialog | low | low | FluentDialog's buzz (FluentDialog.cs:213-252) | low |
| B. Supabase-literal: no feedback, and the low-level mouse hook removed; Windows' own beep remains | low | medium: users lose the visual cue | removes a global mouse hook (FluentDialog.cs:268-312) | low |
| C. Beep and flash, never a shake | low | low | as A, without the shake | low |

**Why A.** The owner built the buzz deliberately. A keeps the shake where it harms no one, scales it with DPI, makes the flashing follow the switch, and makes the flash visible on Error dialogs, where #E62828 on #DA3232 reads 1.05:1 today. Left to the owner inside this decision: the Alt-Tab trigger (WM_NCACTIVATE, FluentDialog.cs:314-322) also beeps when the user leaves Excel on purpose.

**Before → after.** At 200% scaling with animations off, a click behind the licence dialog makes it jump 8 px six times and flash red three times. After A it beeps and its border holds `--destructive` for 240 ms; with animations on, it shakes 16 px in the same rhythm.

#### D40. A loading indicator for waits

*Merges* DC-M6 (§3.11). Supabase pairs a spinner with a label for work in progress (packages/ui/src/components/Button/Button.tsx@86c813ec:150-170).

| Option | Effort | Risk | Impact on other code | Maintenance |
|---|---|---|---|---|
| **A. A 14 px spinner that stops by 5 s** (recommended): Loader2-style, one turn a second, linear, before the existing text; removed by 5 s beside working controls; static when animations are off | low to medium | low | the licence picker's loading state (LicenseActivationDialog.cs:386-397); Data Explorer through D32's host | low |
| B. A ShimmeringLoader bar in the picker, with a 2 s sweep | medium | medium: the text has to move or go, and the bar repaints the picker's width every frame | the same | medium |
| C. Keep the static text | none | a wait over 5 s reads like a hang | none | none |

**Why A.** The repaint is a 14 px box, and the 5 s stop meets WCAG 2.2 SC 2.2.2, whose exemption for a preload covers only a wait during which nothing else can be done.

**Before → after.** When plans.json answers slowly (a 503, then retries), the picker shows a still 'Loading plans…' for up to about 6 s. After A a 14 px spinner turns beside the text and stops at 5 s while the text stays; the picker fills when the plans land.

#### D41. Small transitions: colour blends and the disclosure chevron

*Merges* DC-M7 and DC-M8 (§3.11). Button's `transition-colors duration-200 ease-out` is Supabase's most common transition (Button.tsx@86c813ec:14-26), and the chevron turn is its disclosure idiom (packages/ui/src/components/shadcn/ui/accordion.tsx@86c813ec:34, :47).

| Option | Effort | Risk | Impact on other code | Maintenance |
|---|---|---|---|---|
| **A. Blend where Supabase blends, and stop where it stops** (recommended): FluentButton's hover blends in and out over 200 ms on Tailwind's `ease-out` (13 frames), after it gains OptimizedDoubleBuffer; the close X and the copy icon fade by opacity over 150 ms; rows switch at once, as TableRow does; the focus ring never animates; the pressed colour switches at once. FileListDialog's chevron turns 90° over 200 ms on the default curve while its resize stays instant, and the inspector's `.section-toggle` takes the same 200 ms | low to medium once D35 exists | low: an 84 × 28 px repaint for at most 13 frames | FluentButton (FluentButton.cs:37-52); FluentDialog's close X; the copy icon; FileListDialog's strip; EtlStyles (EtlStyles.cs:124) | low to medium |
| B. Keep every hover and the chevron instant, as today | none | none; departures with no recorded reason | none | none |
| C. Blend every owner-drawn hover, rows included, and animate FileListDialog's height with `collapsible-down` and `-up` (100 ms) | medium to high | medium to high: lists repaint every frame, and the window, its OK button and its signature band re-lay out every frame | the Log Viewer, the plan list, FileListDialog | medium |

**Why A.** It stops where Supabase stops: TableRow and Select items switch at once, and the focus ring never animates (apps/design-system/content/docs/accessibility.mdx@86c813ec:78).

**Before → after.** As the pointer crosses [Send] and [Cancel], each fill snaps to the hover grey; clicking '12 files' flips the chevron in the same frame that resizes the dialog. After A each fill is a quarter of the way after one frame and three quarters after five (about 78 ms), and the chevron turns over 200 ms while the resize stays instant.

#### D42. Timed holds

*Merges* DC-M9 (§3.11). Today the copy confirmation holds 1200 ms, and the status-bar completion line clears after 3000 ms (LicenseActivationDialog.cs:659-666; StatusBarService.cs:335-344).

| Option | Effort | Risk | Impact on other code | Maintenance |
|---|---|---|---|---|
| **A. 2000 ms for a copy; the larger of 4000 ms and Windows' message duration for completion** (recommended): the copy hold follows TextConfirmModal's Copy → Check swap inside a dialog; the completion hold reads `SPI_GETMESSAGEDURATION` (5 s on this machine); the 50 ms render throttle stays | low | low | the copy icon's revert timer; StatusBarService's clear delay | low |
| B. 1000 ms for a copy (CodeBlock's icon plus 'Copied'), and a flat 4000 ms for completion | low | low | two constants | low |
| C. Keep 1200, 3000 and 50 ms | none | none; departures with no recorded reason | none | none |

**Why A.** TextConfirmModal is the same idiom in the same place: an icon-only copy button beside the value, inside a modal (packages/ui-patterns/src/Dialogs/TextConfirmModal.tsx@86c813ec:125-129, :188-190). The completion line is toast-like feedback, and Sonner's default lifetime is 4000 ms (packages/ui/src/components/shadcn/ui/sonner.tsx@86c813ec:9); Windows' message duration exists for readers who need longer (Microsoft Learn, SystemParametersInfoW). The word 'Copied', where a control shows words, belongs to D44.

**Before → after.** The user copies the Device ID and glances at the email it goes into; after 1.5 s the check is gone. The completion line clears after 3 s, even for a user who set Windows to keep notifications for 30 s. After A the check holds 2 s, and the line stays 5 s by default and 30 s for that user.

### 9.10 Words

#### D43. Case on the ribbon

*Merges* DC-W1 (§6.4). Supabase uses sentence case for all UI text, and title case only for page names in navigation and document titles (apps/design-system/content/docs/copywriting.mdx@86c813ec:128-130, :140-146, :229-232). Every state label is also its icon's key, and an unknown key silently shows the default icon (RibbonButtonView.cs:136-140).

| Option | Effort | Risk | Impact on other code | Maintenance |
|---|---|---|---|---|
| **A. Sentence case, after the icon keys leave the labels** (recommended): sentence case for every group label, control label, ScreenTip and SuperTip, and title case only for tab names, which are destinations. First move the icon lookup off the label onto explicit state keys, as the first-run caption, the asset button and the notifications menu already do (RibbonButtonView.cs:695, :810-832); then rename | medium: icons_map.json keys, LabelVocabularyTests, StateIconCoverageTests | medium, held by StateIconCoverageTests; older installs that read the same downloaded manifest keep the old keys until they update | four state buttons, the Designer's labels, the icon manifest | lower: words change without touching icons |
| B. Title case on the ribbon and sentence case elsewhere, to match Office's own commands (by observation only: no Office source was opened) | small | low | the Designer's defaults | low, but two rules |
| C. Leave it as it is | none | low | none | mixed case stays |

**Why A.** Supabase covers case, so a departure needs a reason, and the only one on offer, "match Office", has no source. ScrapeX bars Office from governing anything Supabase covers (ScrapeX/docs/DESIGN-SYSTEM-SOURCES.md:260), and separating icons from words is what the owner's DRY rule asks for.

**Before → after.** The update button reads 'Check for Updates', then 'Checking Updates...', and renaming either one would blank its icon. After A it reads 'Check for updates', then 'Checking for updates...', and the icon follows the state, not the words.

#### D44. House rules where Supabase is silent

*Merges* DC-W2 (§6.4): spelling, dates and times, copy feedback, Arabic text (§6.2).

| Option | Effort | Risk | Impact on other code | Maintenance |
|---|---|---|---|---|
| **A. One named source per gap** (recommended): US spelling ('license'), as in Supabase's UI strings and most of Xadd-in's literals; one invariant English date and time formatter in Core/UI (Gregorian, English month names), as EtlStyles already does (EtlStyles.cs:826-841); 'Copy' → 'Copied' wherever a control shows words; 'English \| Arabic' only where the data itself is bilingual, and no translation layer until one is asked for | small to medium: about 17 'licence' literals, about 15 date format calls, the formatter and its tests | low: tests pin some of these words (CommandDialogCopyTests, RequiredUpdateCopyTests) | Core/UI copy; the date calls in SubscriptionCommand, DataCommand, UpdateCommand and NotificationUi | low: one formatter |
| B. UK spelling ('licence', as the dialogs say today), with the same formatter | small to medium: about 83 literals, many of them log lines | low | labels that are also icon keys (D43) | low |
| C. Leave each call site to decide | none | medium: on an ar-SA machine an expiry date can print in the Umm al-Qura calendar inside an English sentence (Xadd-in/mbiXaddin/UI/Commands/SubscriptionCommand.cs:352-355) | none | drift |

**Why A.** One source of truth per kind of word, and the calendar edge is already solved once, in EtlStyles.

**Before → after.** The account card prints 'Expires: …' in the thread culture's calendar, the update button's tip uses 'dd MMM, hh:mm tt', and a notification row '[HH:mm]'. After A one formatter prints the same English, Gregorian date and time everywhere, whatever the Windows locale.

#### D45. What ScreenTips and SuperTips say

*Merges* DC-W3 (§6.4). Supabase: a tooltip says why, in one sentence at most, and a button names its action (copywriting.mdx@86c813ec:17-36, :108-124).

| Option | Effort | Risk | Impact on other code | Maintenance |
|---|---|---|---|---|
| **A. The state in the label, the verb in the tip** (recommended): the label keeps the state, because the ribbon has no other status slot; the ScreenTip is the command, verb plus object ('Sync data'); the SuperTip is one sentence of state and next step, then at most a few counts in sentence case, with no uppercase headings. The departure from "one sentence" is a gap: hovering is the only way to read the last result without running again | medium: four views, the SuperTip builders, tests | low | RibbonButtonView, DataCommand, IconCommand, UpdateCommand, SubscriptionCommand | low |
| B. Supabase to the letter: one sentence everywhere, and the counts only in the click's dialog, which already lists them (DataCommand.cs:399-413) | small | low | the same | lowest: counts in one place |
| C. As today | none | low | none | the report drifts from the labels |

**Why A.** The counts are worth a hover, because a click starts a new run; everything else follows Supabase.

**Before → after.** After a sync, the Data button's tip shows 'DATA UPDATED', a row of dashes and 'SOURCE BREAKDOWN:' columns aligned with spaces, which line up only in a monospaced font (DataCommand.cs:505-545). After A the ScreenTip reads 'Sync data' and the SuperTip 'Updated 2 minutes ago. 3 sources updated, 12 unchanged. Click to sync again.'

### 9.11 Testing and the order of adoption

#### D46. How accessibility is tested

*Merges* DC-A6 (§8.10). Supabase finds controls by role and name in its tests (packages/ui-patterns/src/Dialogs/ConfirmationModal.test.tsx@86c813ec:23). UI.Tests is net8 and cannot load WinForms, while SyncDb.Tests already runs on net48 on the CI runner (Xadd-in/tests/SyncDb.Tests/SyncDb.Tests.csproj:4; Xadd-in/.github/workflows/ci.yml:35, :55).

| Option | Effort | Risk | Impact on other code | Maintenance |
|---|---|---|---|---|
| **A. Two layers** (recommended): in UI.Tests, ContrastTests assert every §8.2 and §8.3 pair against its threshold or a recorded departure, from the pure ThemeColors (D1); in a new net48 WinForms test project, each owner-drawn control is created and its AccessibilityObject Role and Name asserted, the counterpart of getByRole | medium | WinForms tests need an STA thread on the hosted runner (to verify) | a new test project in the CI workflow | moderate |
| B. A source guard only: every Control subclass under Infrastructure/UI sets AccessibleRole, and every icon-only use sets AccessibleName | small | it proves presence, not correctness | one test | low |
| C. A manual Narrator and Accessibility Insights pass per release | small, every time | regressions between passes | none | one pass per release |

**Why A.** The owner's testing rule asks for a test that has been seen to fail (TESTING.md:9-35), and both layers can fail on purpose.

**Before → after.** Nothing would notice if the copy button lost its accessible name, because it never had one (LicenseActivationDialog.cs:642-654). After A a test creates the button and fails unless its Role is PushButton and its Name is its label, and a palette change that put warning text on the light canvas fails ContrastTests at 2.89:1.

#### D47. The order of adoption

*New.* This decision depends on all the others, and only the order is decided here.

| Option | Effort | Risk | Impact on other code | Maintenance |
|---|---|---|---|---|
| **A. Fixes first, then the setup group, then the token layer, then surface by surface by reach** (recommended). The eight steps are listed below the table | the same in total, spread over eight steps of small changes | low: each step ships alone, and the token step changes nothing visible | code moves in this order, and no step reworks an earlier one | each step leaves the literal guard's counts lower |
| B. The token layer first, then each surface completely, with each defect fixed inside the surface it belongs to | the same | medium: the data-loss defect in 'Unsaved Work Detected' waits for the dialog migration | larger changes per surface | the same |
| C. Words and defects only, now (D20 to D22, D29, D31, D33, D43 to D45); the token layer when dark mode is wanted | low for now | medium: new code keeps adding literals until the guard exists, and dark mode costs more later | no token layer | higher until then |

Option A's eight steps:
1. **Defects that lose work or mislead.** Each ships as its own small change with a failing test first, independent of the design system: 'Unsaved Work Detected', where Enter, Escape and the X all restart Excel (UpdateCommand.cs:350-359; D20, D21); the status lines that never draw (DataCommand.cs:282-283; §5.8); the validation alert's 29-digit bound (ExportEngine.cs:889-901; §6.3 W10); Data Explorer's silent sheet replacement (D31); and the first run's 'Icons Locked' while 'Critical Update' is hidden (D33).
2. **The first-run setup group** (D33, D34, and D26's KeyTip for it). It is the owner's request, it touches only the Ribbon, and it needs no token.
3. **The token layer, the pin and the literal guard** (D1 to D5), with no visible change.
4. **The dialog family on tokens**, the licence dialog first: accent, type, sizes, focus, keyboard, dismissal, confirmations and entry motion (D6, D9 to D13, D15 to D18, D20 to D23, D25, D38, D39).
5. **Ribbon words and tips** (D43 to D45), after the icon keys leave the labels.
6. **Light and dark, then contrast themes** (D7, D8), once every custom surface reads tokens.
7. **The motion runner and the rest of motion** (D35 to D37, D40 to D42).
8. **Developer-only surfaces**: the Log Viewer, the inspector and Data Explorer (D19, D24, D30, D32).

**Why A.** The defects cost users work today and need no design system. The owner's request stands on its own. The token layer is the one change every later step reads, so it comes before any surface, and Release surfaces come before developer-only ones.

**Before → after.** Under B, a user who presses Enter on 'Unsaved Work Detected' keeps losing new workbooks until the dialog family is migrated, after the token layer. Under A the fix ships in the first change, with a test that Enter answers Cancel, and the setup group ships next.
