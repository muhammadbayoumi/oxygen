## 10. Gaps and departures register

This register lists every G, N and P row of §1 to §8, and every departure, one line each. Where two sections name the same element, they share a line, and the line lists both. Classes are as the editor reconciled them (§0): the contrast-theme rows of §2 and the tab keyboard row of §8.6 are G; the first-run setup group is P, with the owner's preference as its structure. "D" points to the §9 decision that settles a line. Citations follow §0; a bare file name repeats a path given in the section the line points to.

### 10.1 G: Supabase is silent, and a named source covers it

| Element | Cls | Where | Reason | Proposed source |
|---|---|---|---|---|
| Colour values in the IE inspector | G | §2.2 | the IE engine has no CSS variables, so values go in as literals, with rgba() for translucent tokens | Xadd-in/docs/design-system/MBIXADDIN_UI_AUDIT.md:885-894; CSS formatted from the token table (§7.11, D1) |
| Office theme, light family (Colorful, White) → Supabase light | G | §2.3 | Supabase's "system" rule needs a host signal, and Xadd-in reads none today | the Office theme setting (names and stored values to verify); D7 |
| Office "use system setting" → Windows' app mode | G | §2.3 | Office hands the choice to Windows' app mode | the Windows personalisation setting (to verify); D7 |
| Windows contrast themes on custom surfaces, the focus ring included | G | §2.3, §2.9, §4.6, §8.8 | Supabase has no forced-colours handling, and the add-in would paint SystemColors itself (§2's two rows were P before reconciliation) | Windows contrast themes: SystemColors pairs, a 2px Highlight ring; ScrapeX logs the same gap (ScrapeX/docs/DESIGN-SYSTEM-SOURCES.md:214); D8 |
| Detecting a contrast theme | G | §8.8 | a platform question | SystemInformation.HighContrast and SystemEvents.UserPreferenceChanged, read as D7 reads its theme |
| Translucent tokens under a contrast theme | G | §8.8 | contrast themes are solid colours | no alpha: each translucent token maps to a solid pair (D8) |
| Arabic typeface | G | §2.4 | Supabase names no Arabic face (packages/config/css/theme.css@86c813ec:360-369; apps/studio/styles/fonts.css@86c813ec:39-61) | static Segoe UI, which covers Arabic (probe of segoeui.ttf, seguisb.ttf, segoeuisl.ttf, segoeuib.ttf); ScrapeX's Noto Sans Arabic as precedent (ScrapeX/design/tokens.css:44-98); D9 |
| Text rendering path | G | §2.4 | Supabase is web-only; Xadd-in mixes TextRenderer (24 calls in 4 files) and DrawString (15 in 3) | WinForms TextRenderer as the one path (D9) |
| Private font loading | G | §2.4 | needed only if Supabase's faces ship (D9 B) | PrivateFontCollection plus GDI font registration |
| Opaque text colours | G | §2.4 | GDI text ignores alpha, so a modified colour (text-foreground-lighter/75) is precomputed over its plate | GDI and TextRenderer behaviour (to confirm in the documentation) |
| px → pt | G | §2.4 | Supabase works in CSS px | the CSS reference pixel (1/96 in) and Windows' 96-DPI logical inch: pt = px × 0.75 |
| Line height | G | §2.4 | no line-height tokens at the pin (grep) | the font's own line spacing; control heights from Supabase's box arithmetic |
| text-xs = 12px | G | §2.4, §4 | Studio does not override text-xs, and Tailwind's default is not vendored | Tailwind v4's default, as ScrapeX records it (ScrapeX/design/tokens.css:375-396) |
| rounded-lg = 8px and rounded-sm = 4px | G | §2.6 | Tailwind defaults, not vendored | Tailwind v4's theme (ScrapeX/design/tokens.css:298-312) |
| Shadow class strings (shadow-xs, -md, -lg) | G | §2.8 | Supabase authors no `--shadow-*` tokens | tailwindcss 4.2.4, as recorded at ScrapeX/design/tokens.css:313-330; D14 |
| The inspector's card shadow | G | §2.8 | IE can take the Tailwind string directly | ScrapeX/design/tokens.css:313-330 |
| DPI scaling of layout px, and text that scales | G | §2.5, §8.9 | Scale() reads the primary screen once, with no per-monitor handling (Xadd-in/mbiXaddin/Infrastructure/UI/DialogTheme.cs:35-43) | the Windows DPI model; WCAG 2.2 SC 1.4.4 |
| When the focus ring shows | G | §2.9, §8.5 | Supabase uses `:focus-visible` | WinForms `Control.ShowFocusCues` (Windows keyboard cues); D13 |
| Worksheet banner colours | G | §1.2 | Supabase is silent on cell colours; Note (#808080) reads 3.95:1 and Warning (#C86400) 3.98:1 on white | WCAG 2.2 SC 1.4.3; §2.2's light `--tertiary-foreground` #696969 for Note (5.49:1), and foreground words for Warning (D11) |
| Unnamed transitions: 150 ms on cubic-bezier(0.4, 0, 0.2, 1) | G | §3.1 | Supabase declares no `--default-transition-*` | tailwindcss@4.2.4 theme.css:492-493, the version pnpm-lock.yaml@86c813ec:2618-2620 resolves (read by ScrapeX/docs/DESIGN-SYSTEM-SOURCES.md:96); D36 |
| Tailwind's curve classes ease-in, ease-out and ease-in-out | G | §3.1 | used by Supabase's atoms; values outside the checkout | tailwindcss@4.2.4 theme.css:434-436 |
| Tailwind's loops: spin, pulse, ping, bounce | G | §3.1 | used 149, 16, 5 and 1 times, defined nowhere in the checkout | tailwindcss@4.2.4 theme.css:438-474 |
| tw-animate-css enter and exit defaults | G | §3.1 | the library is outside the checkout: 150 ms on ease, and a slide unit is one spacing step (2 units = 8 px) | tw-animate-css@1.4.0 dist/tw-animate.css |
| CSS keywords inside tokens (ease-out; the initial ease) | G | §3.1 | the keywords' values are CSS's, not Supabase's | W3C CSS Easing Functions 1; W3C CSS Animations 1 |
| Curve cubic-bezier(0.4, 0, 0.2, 1) | G | §3.2 | Tailwind's default and ease-in-out | tailwindcss@4.2.4 theme.css:436, :493 |
| Curve cubic-bezier(0, 0, 0.2, 1) | G | §3.2 | Tailwind's ease-out, on Button | tailwindcss@4.2.4 theme.css:435 |
| Curve cubic-bezier(0, 0, 0.58, 1) | G | §3.2 | CSS ease-out written inside tokens (accordion, collapsible, dropdownFade) | W3C CSS Easing Functions 1 |
| Curve cubic-bezier(0.25, 0.1, 0.25, 1) | G | §3.2 | CSS ease (tw-animate, fade-in, line-loading, prose links) | W3C CSS Easing Functions 1; W3C CSS Animations 1 |
| Curve cubic-bezier(0.4, 0, 0.6, 1) | G | §3.2 | Tailwind's pulse, on Skeleton | tailwindcss@4.2.4 theme.css:440 |
| Frame clock: a Forms timer at Interval 15 or less | G | §3.4 | Supabase is silent on desktop frame timing; Interval 16 halves the rate (24.9 to 29.1 ms) | Microsoft Learn, System.Windows.Forms.Timer and SetTimer; the measurement in §3.4; D35 |
| Progress from elapsed time, never per tick | G | §3.4 | WM_TIMER is low priority, so ticks slip | Microsoft Learn, WM_TIMER; D35 |
| Frame budget on Excel's UI thread | G | §3.4 | add-in motion shares Excel's single UI thread | Microsoft Learn, System.Windows.Forms.Timer |
| Window fades through Form.Opacity | G | §3.4 | the platform's mechanism; unsupported with RightToLeftLayout; only Form and ToolStripDropDown have Opacity | Microsoft Learn, Form.Opacity and Form.RightToLeftLayout; System.Windows.Forms.xml (.NET 4.8 reference docs):23855, :46475 |
| Movement as whole-pixel Location steps | G | §3.4 | CSS translate and scale have no WinForms transform | computed; Xadd-in/mbiXaddin/Infrastructure/UI/FileListDialog.cs:166-195 |
| Flicker control on animated controls | G | §3.4 | an unbuffered per-frame repaint flickers, and FluentButton has no double buffering | System.Windows.Forms.xml:8700-8701; Microsoft Learn, Control.DoubleBuffered |
| An interrupted motion restarts from the value on screen | G | §3.4 | CSS transition behaviour that Supabase relies on without saying so | W3C CSS Transitions 1 |
| AnimateWindow with AW_BLEND | G | §3.4 | a platform alternative, with a WM_PRINT risk for owner-drawn windows | Microsoft Learn, AnimateWindow |
| DPI scaling of motion distances | G | §3.4 | the buzz's ±8 px is unscaled | Windows DPI scaling; DialogTheme.cs:29-43; D39 |
| Animate only waits that free the UI thread | G | §3.4 | a UI-thread timer cannot tick during synchronous COM writes | Microsoft Learn, WM_TIMER; Xadd-in/mbiXaddin/Infrastructure/Engines/WorksheetRenderer.cs:59-94 |
| Indeterminate loops stop by 5 s beside working controls | G | §3.6 | Supabase's spinners loop forever | W3C Understanding SC 2.2.2 (Note 4); D40 |
| Reduced-motion source: SPI_GETCLIENTAREAANIMATION | G | §3.7 | Supabase guards per site, and its documents are silent | Microsoft Learn, SystemParametersInfoW; D37 |
| Chromium maps prefers-reduced-motion to the same flag | G | §3.7 | links ScrapeX's media query to the Windows switch | chromium ui/gfx/animation/animation_win.cc:19-32, :40-50 |
| Windows' toggles: Show animations in Windows (10), Animation Effects (11) | G | §3.7 | the user-facing control of the switch | MDN, prefers-reduced-motion |
| WCAG 2.3.3, and colour or opacity changes not counting as motion | G | §3.7 | decides which motions the switch must stop | W3C WCAG 2.2; Understanding SC 2.3.3 |
| ScrapeX's global reduced-motion rule | G | §3.7 | sibling-product precedent under the same switch | ScrapeX/design/components.css:1299-1307 |
| Excel's Application.EnableAnimations | G | §3.7 | deprecated, so no usable signal | Microsoft Learn, Application.EnableAnimations (Excel) |
| The inspector in IE11 mode: transitions run, reduced motion cannot be read | G | §3.7 | the host must leave motion out of the page | caniuse data; Xadd-in/mbiXaddin/UI/TaskPane/EtlStyles.cs:439-440 |
| The buzz's beep | G | §3.8 | no Supabase counterpart; Windows itself beeps on a click at HTERROR | Microsoft Learn, WM_SETCURSOR; Xadd-in/mbiXaddin/Infrastructure/UI/FluentDialog.cs:219; D39 |
| The buzz's border flash | G | §3.8 | no Supabase counterpart; it passes WCAG 2.3.1 by area, and is near invisible on Error dialogs (1.05:1) | W3C Understanding SC 2.3.1; computed; D39 (the flash in `--destructive`) |
| Windows' message duration (SPI_GETMESSAGEDURATION, 5 s here) | G | §3.8 | a reading time the user sets | Microsoft Learn, SystemParametersInfoW; D42 |
| Button pressed state | G | §4.1 | Supabase's Button, inputs and Toggle have no pressed state (packages/ui/src/components/Button/Button.tsx@86c813ec:13-120) | Windows push-button states (BP_PUSHBUTTON, PBS_PRESSED); keep FluentButton's pressed shade |
| The default (Enter) button and the first focus | G | §4.1, §8.6 | Supabase states no default-button rule, and Radix's defaults are outside the checkout | WinForms Form.AcceptButton and CancelButton (the Win32 default push button); D20 |
| Dialog focus return and modality | G | §4.3 | Supabase's wrappers add no close-focus handling | WinForms Form.ShowDialog(owner), the Win32 modal dialog |
| Tab keyboard model | G | §4.3, §8.6 | Supabase leaves it to Radix (ScrapeX/docs/DESIGN-SYSTEM-SOURCES.md:218); §8.6's row was P before reconciliation | the native tab control's model (TabControl: Ctrl+Tab, Ctrl+Shift+Tab, the arrows), which an owner-drawn strip copies; D24 |
| An outside click on a modal dialog | G | §5.3 | Supabase dismisses on a backdrop click, but Windows disables a modal's owner, so the click never closes it | Windows modal-dialog behaviour, which the buzz relies on (FluentDialog.cs:12-14); D21 |
| Row-by-row problems: accessibility | G | §5.9 | Supabase names only `aria-invalid` (apps/design-system/content/docs/components/field.mdx@86c813ec:164-176) | WCAG 2.2 SC 3.3.1 and SC 3.3.3; D30 |
| Announcing state changes in a pane | G | §5.12, §8.7 | no rule at the pin; .NET 4.8's UI Automation notifications may be off in Excel's add-in domain | WCAG 2.2 SC 4.1.3, the source ScrapeX names (ScrapeX/docs/DESIGN-SYSTEM-SOURCES.md:217); .NET Framework 4.8 accessibility (to verify) |
| Focus not obscured (the plan list) | G | §8.5 | Supabase is silent | WCAG 2.2 SC 2.4.11 |
| Skip ahead and jumps between regions | G | §8.6 | no WinForms skip link | Office's F6 between regions (to verify) |
| Dialog access keys | G | §8.6 | Supabase is silent (web) | the Windows access-key convention (& in WinForms text); D26 |
| Colour-only status (Log Viewer levels, inspector dots) | G | §8.7 | needs a word or glyph beside the colour | WCAG 2.2 SC 1.4.1; Xadd-in/docs/design-system/MBIXADDIN_GLOBAL_MAPPING.md:275 |
| PascalCase transliteration (R1) | G | §7.8 | Supabase's naming is web-specific | .NET Framework Design Guidelines (capitalization); XLarge as System.Web.UI.WebControls.FontSize spells it |
| Private field naming (R6) | G | §7.8 | Supabase is silent on C# fields | Xadd-in's code (Xadd-in/mbiXaddin/UI/TaskPane/Views/DataExplorerPanel.cs:42-50) |
| File banner (R9) | G | §7.8 | Supabase is silent | DialogTheme.cs:1-9; Xadd-in/mbiXaddin/GUIDE/MASTER INSTRUCTION.md:277-281 |
| Comments in English (R10) | G | §7.8 | Supabase is silent | Xadd-in/mbiXaddin/GUIDE/[Guide] Claude.md:66 |
| The UI/Commands folder | G | §7.9 | Supabase has no counterpart for ribbon commands | Xadd-in's layout (Xadd-in/mbiXaddin/UI/Commands/IconCommand.cs:327-338; Xadd-in/mbiXaddin/Core/UI/CommandDialogCopy.cs:13-30) |
| tests/UI.Tests/DesignSystem | G | §7.9 | test placement follows Xadd-in's structure, not Supabase's side-by-side tests | Xadd-in/tests/TESTING.md:60-74 |
| Guard test: no view gains a colour or size literal | G | §7.11 | Supabase has no literal guard | ScrapeX/tests/test_every_value_is_one_supabase_uses.py:33-41; Xadd-in/tests/Core.Tests/FakeAsyncGuardTests.cs:91-133; D3 |
| Guard test: the frozen list only shrinks | G | §7.11 | the same | ScrapeX/tests/test_every_value_is_one_supabase_uses.py:43-51; D3 |
| Guard test: the scanner finds every shape it hunts | G | §7.11 | the guard is itself guarded | ScrapeX/tests/test_vendor.py:460-491; FakeAsyncGuardTests.cs:175-196 |
| Guard test: the scan reads the add-in | G | §7.11 | a guard must not pass on nothing | FakeAsyncGuardTests.cs:145-148 |
| SupabasePinTests | G | §7.12 | Supabase does not say how a consumer pins it | Xadd-in/tests/Core.Tests/VersionConsistencyTests.cs:44-50; D2 |
| The citation test for `@<hex>` | G | §7.12 | the same | ScrapeX/tests/test_the_design_docs_cite_supabase_at_the_pin.py:133-158; D2 |
| ThemeColorsTests checks its reading's commit | G | §7.12 | the same | ScrapeX/tests/test_the_provenance_markers_say_who_owns_each_value.py:256; D1 |
| Study tooling checks out by full SHA | G | §7.12 | the same | ScrapeX/tools/checkout_supabase_pin.py:33, :52-55 |

### 10.2 N: no source chosen yet, settled by a decision

| Element | Cls | Where | Reason | Proposed source |
|---|---|---|---|---|
| Office's dark family (Dark Gray, Black) → Supabase dark | N | §2.3 | no source settles whether Dark Gray counts as dark | D7 |
| When to read the Office theme | N | §2.3 | the add-in knows of no theme-change event | D7: as each dialog opens and as a pane activates |
| Breakpoint-dependent paddings | N | §2.5 | an add-in has no viewport, so the 420px pane would always take the smallest step | D17 |
| Density profiles: dialog, task pane, window | N | §2.10 | Supabase has no density concept; the audit proposes four profiles (MBIXADDIN_UI_AUDIT.md:268-277) | D17 |
| The buzz's shake (±8 px square wave) | N | §3.8 | no Supabase or Windows source; a gesture the owner built | D39 |
| The status bar's render throttle (50 ms) | N | §3.8 | Supabase is silent; an engineering cadence | D42: keep it |
| FluentButton's pressed-colour timing | N | §3.11 DC-M7 | Supabase's Button has no pressed look to time | D41: instant |
| The first-run 30 s backstop, and what the setup group does at it | N | §3.11 DC-M12, §5.13 | no Supabase counterpart; timing, not motion | D33 (the rest returns, the group keeps its bar), D34 |
| The toast analogue in Excel | N | §4.4, §5.1, §5.11 | Sonner is a web overlay, and no in-Excel source has been chosen | D27: no toast, route by scope |
| The read-later channel (the notifications menu) | N | §5.11 | no Supabase pattern | D27 |
| Cancelling a long ribbon run | N | §5.8 | Supabase names no cancel (packages/ui/src/components/shadcn/ui/sonner-progress.tsx@86c813ec:19, :42) | D29 |
| A whole-sheet problem report | N | §5.9 | Supabase has the parts but no page for checking a whole sheet | D30 |
| "First time" meaning "until an icon set exists" | N | §5.13 | Supabase is silent; BootPresentation keys on the icon manifest (Xadd-in/mbiXaddin/Core/UI/BootPresentation.cs:47-66) | D33 |
| A required update pending during the first run | N | §4.7 DC-C11, §5.13 | 'Critical Update' sits in group2, hidden until the reveal | D33: reveal at once |
| US or UK spelling | N | §6.2 | no Supabase rule; Xadd-in's literals say 'license' 83 times and 'licence' 17 times | D44: US |
| Dates, times and numbers in UI text | N | §6.2 | no Supabase rule; five shapes, formatted in the thread culture | D44: one invariant formatter |
| Copy-to-clipboard feedback | N | §6.2 | Supabase's components disagree (packages/ui-patterns/src/DataInputs/Input.tsx@86c813ec:49-58) | D44 (the word), D42 (the hold) |
| Arabic and bilingual text | N | §6.2 | no internationalisation page at the pin | D44 |
| Owner-drawn control class names and their prefix (R4) | N | §7.8, §7.10 | Supabase's stems collide with WinForms types | D5 |
| The contrast-theme palette's role map | N | §8.8 | no source maps Supabase's roles onto SystemColors pairs | D8 |
| The IE inspector under a contrast theme | N | §8.8 | how MSHTML treats author colours is unverified | D8: CSS built from the same palette |

### 10.3 P: drawn by Windows, Office or Excel

| Element | Cls | Where | Reason | Proposed source (what Supabase still governs) |
|---|---|---|---|---|
| Ribbon tabs, groups, controls, menus, ids and KeyTips | P | §4.1, §5.1, §7.8 R7, §8.6 | Office owns layout, rendering, KeyTips, ScreenTips, focus and overflow (MBIXADDIN_GLOBAL_MAPPING.md:131-136, :330-331); ids keep their type prefixes, and the Designer name doubles as the icon key (R7) | the words, the state vocabulary and the split-button rule; KeyTips D26; case D43 |
| Ribbon redraw and re-flow | P | §3.9 | Office redraws a group when its Visible or label changes, with no animation | no motion on the Ribbon; one update per change (D33) |
| The first-run setup group (`grpFirstRunSetup` holding `btnFirstRunSetup`) | P | §3.9, §4.1, §5.13, §7.8 R7 | Office draws the Ribbon. The separate group is the owner's preference of 2026-11-29, so its structure comes from him, and its words and states from Supabase; it has no `_SYS_RIBBON_CONTROLS` row and no icons_map entry, because it shows before either exists | D33, D34; words in §5.13 and §6.3 W3 |
| Text progress bars on the ribbon label and the status bar ('[■■■■□□□□□□] 40%') | P | §3.6, §5.13, §8.7 | Office and Excel draw the text; a screen reader may read every glyph (to verify) | the determinate meaning (packages/ui/src/components/shadcn/ui/progress.tsx@86c813ec:8-23) and the words |
| Ribbon icon sizes and rendering | P | §2.11 | Office renders 16 and 32 logical px (Xadd-in/mbiXaddin/Infrastructure/Icon/IconService.cs:138-148) | the Paired and Consistent principles (apps/design-system/content/docs/icons.mdx@86c813ec:6-10); D15 leaves the Ribbon's pipeline alone |
| Office built-in icons ('Mso:' prefix) | P | §2.11 | Office supplies the images (Xadd-in/mbiXaddin/UI/Commands/RibbonContentBuilder.cs:352, :511) | the choice of metaphor |
| Ribbon controls' accessible names (ShowLabel = false) | P | §8.7 | Office exposes each control's Label (that a hidden label is still read is to verify) | the words |
| The Ribbon under a contrast theme | P | §8.8 | Office draws it; custom images are drawn as given (to verify) | the label carries the meaning (icons.mdx@86c813ec:6-10) |
| Custom task pane: frame, caption, docking, width, show and hide | P | §3.9, §4.3, §5.1, §5.3 | Office draws and moves them; the caption is set once, at creation (Xadd-in/mbiXaddin/UI/TaskPane/TaskPaneManager.cs:52-53, :301-304) | the view's structure inside (header, sections, footer); no Sheet motion |
| Keyboard entry into the task pane | P | §8.6 | Office owns the move into the pane | everything drawn inside the pane (F6 and Ctrl+Space to verify) |
| SystemColors task panes (Data Explorer, Schema Guide, User Guide) | P | §2.2 | the audit keeps SystemColors as a valid adapter (MBIXADDIN_GLOBAL_MAPPING.md:355) | type, spacing and words; D16 |
| Native controls and SystemColors panes under a contrast theme | P | §8.8 | Windows draws them in the theme (MBIXADDIN_UI_AUDIT.md:696-698) | layout, type, spacing and words |
| Native controls under a dark theme | P | §2.3 | scrollbars, ComboBox lists and TabControl tabs keep Windows' light rendering (to verify per control) | BackColor, ForeColor and Font wherever exposed; D7, D16 |
| Disabled native controls | P | §2.2 | Windows draws the disabled state (MBIXADDIN_GLOBAL_MAPPING.md:332-339) | the words and the font |
| Native controls' own focus (TextBox, ComboBox, DataGridView) | P | §2.9, §8.5 | Windows draws it | never remove an indicator without a replacement (apps/design-system/content/docs/accessibility.mdx@86c813ec:76) |
| Buttons in task panes (native, FlatStyle.System) | P | §4.1 | native on purpose (Xadd-in/mbiXaddin/UI/TaskPane/Views/UpdateRequiredView.cs:187-218; MBIXADDIN_GLOBAL_MAPPING.md:104, :335) | the label (verb plus object), the leading action, the 8px gaps, the loading label; D16 |
| Input and Textarea (native TextBox) | P | §4.2 | Windows owns editing, caret, selection, IME, clipboard and RTL (MBIXADDIN_GLOBAL_MAPPING.md:117, :333) | BackColor and ForeColor, the label, help and error layout, the words; the dialog shell is D16 |
| Select (native ComboBox) | P | §4.2 | Windows draws the trigger, the list and the keyboard (MBIXADDIN_GLOBAL_MAPPING.md:119, :332) | the label, the full-column width, option words, the placeholder |
| Checkbox (native CheckBox) | P | §4.2 | Windows draws the glyph and the focus cue (MBIXADDIN_GLOBAL_MAPPING.md:120, :334) | control before label, the 8px gap, the 16px row pitch, words, the dimmed disabled label |
| Radio groups (native RadioButton, if one is built) | P | §4.2, §8.6 | a native group already has Supabase's keyboard model (accessibility.mdx@86c813ec:111-115) | labels, descriptions and grouping |
| Native counterparts in the C# lookup (TextBox, ComboBox, CheckBox, RadioButton, DataGridView or ListView, TabControl) | P | §7.10 | Windows draws them, and the WinForms types keep their names | labels, words, spacing and grouping |
| Tooltips (WinForms ToolTip, ribbon ScreenTip and SuperTip) | P | §4.3 | Windows and Office draw them | the words and the disabled-reason pattern (apps/design-system/content/docs/copywriting.mdx@86c813ec:108-124; apps/studio/components/ui/ButtonTooltip.tsx@86c813ec:4-26); D45 |
| DropdownMenu (ribbon menus) | P | §4.3 | Office draws ribbon menus | item words, grouping, order and the overflow rule (apps/design-system/content/docs/components/table.mdx@86c813ec:201) |
| Table · data grid (DataGridView, owner-drawn ListView) | P | §4.5 | selection, keyboard, clipboard and scrolling stay native (MBIXADDIN_GLOBAL_MAPPING.md:233-240) | head type and colours, density, empty and loading rows, the action column; D19 |
| Owner-drawn ListBox rows (plan list, Log Viewer sidebar) | P | §8.7 | the ListBox exposes its own items (that each item's name carries what the row draws is to verify) | what each row says |
| Open-state props (visible, open, onOpenChange) | P | §7.3 | WinForms owns modality (ShowDialog, DialogResult) | which dialog type is used (D22) and its words |
| MessageBox fallback, SaveFileDialog and the native caret | P | §3.9, §4.3, §5.1, §6.1 | Windows draws them; the fallback is kept on purpose (MBIXADDIN_GLOBAL_MAPPING.md:341, :352) | the title and message words; Windows sets the button order (D20) |
| Native controls' own motion (ComboBox, ToolTip, menus, list scrolling, ToolStripDropDown) | P | §3.9 | Windows animates them under its own SPI flags | nothing: never redrawn to imitate Radix's motion |
| Window corners (DWM) | P | §2.6 | DWM draws the corner (DWMWCP_ROUNDSMALL, DialogTheme.cs:178-179) | every radius inside the window; whether the painted 6px border matches is to verify |
| Top-level dialog shadow (DWM) | P | §2.8 | the DWM frame extension draws it (DialogTheme.cs:171-182) | the plate and its border; D14 |
| Window transitions (DWM) | P | §3.9 | Windows may animate top-level windows | nothing; the effect on borderless FluentDialogs is unverified |
| Popup frame, corners and shadow (ToolStripDropDown) | P | §2.6, §2.8 | Windows draws the frame and DropShadowEnabled's shadow (Xadd-in/mbiXaddin/Infrastructure/UI/LicenseActivationDialog.cs:309-344) | `--secondary`, `--border-overlay`, and the rows and padding inside |
| Font smoothing | P | §2.4 | ClearType is the user's setting, and TextRenderer follows it | nothing: Supabase's `-webkit-font-smoothing` is a browser property |
| Excel status bar | P | §3.9, §4.4, §5.8, §5.11 | Excel draws it, as plain text only (MBIXADDIN_GLOBAL_MAPPING.md:343) | the words (SonnerProgress's parts as text) and how long they stay (D42) |
| Worksheet tables (Excel ListObject) | P | §1.2, §3.9, §4.5, §5.1, §5.6 | Excel draws every cell; ListObject tables are not to be standardised visually (MBIXADDIN_GLOBAL_MAPPING.md:236, :342) | header, empty and truncation words; no flash-code on cells |
| Worksheet table style (TableStyleMedium2, authored HeaderColor) | P | §1.2 | a workbook-theme style; Supabase has no cell-style rule | Excel and the workbook's theme; authored metadata |
| Worksheet headers | P | §1.2 | Excel draws them, and the table style colours them | the words (§6.1) |
| Worksheet number formats | P | §1.2 | Excel renders the authored format strings | nothing: Supabase is silent, and D44's formatter covers UI strings, not cells |
| Excel Data Validation alerts | P | §1.2, §5.9 | Excel draws the alert; the add-in writes its title and message (Xadd-in/mbiXaddin/Infrastructure/Engines/ExportEngine.cs:858-950) | the words (§6.3 W10) |
| Freeze panes, tab colour, direction, zoom and gridlines | P | §1.2 | Excel draws them from each table's authored UX_CONFIG | authored metadata |

### 10.4 Departures

A departure names its reason: gap, owner preference or study-backed proposal (§0). A deviation in today's code that has no recorded reason is listed too, because each one waits for a decision.

| Element | Cls | Where | Reason | Proposed source |
|---|---|---|---|---|
| Sans family: Supabase's Inter (Circular in the base theme) → Segoe UI | departure | §2.4 | study-backed: shipping ScrapeX's faces adds 2,098,292 bytes; the Manrope and Source Code Pro variable files default to weight 200; Inter has no Arabic; static Segoe UI covers Arabic and is the platform's own face | D9; probe of the font files |
| Heading family: Manrope → Segoe UI Semibold | departure | §2.4 | study-backed: the same probe; Manrope has no Arabic, and its default instance is ExtraLight 200 | D9 |
| Mono: Source Code Pro → Consolas | departure | §2.4 | study-backed: Source Code Pro would add 212,340 bytes and, like Consolas, lacks Arabic; Consolas is the platform mono already in use | D9 |
| Weights 450 and 500 → Segoe UI 400 and 600 | departure | §2.4 | gap: the static Segoe UI faces are 350, 400, 600 and 700 (OS/2 usWeightClass) | D9; C:/Windows/Fonts |
| Letter-spacing (Badge 0.07em, tracking-wider) dropped in WinForms | departure | §2.4 | gap: TextRenderer has no tracking; kept in the inspector's CSS | WinForms TextRenderer |
| Card shadow-xs in task panes → a 1px `--border` | departure | §2.8 | gap: a child control cannot paint outside its bounds | D14 |
| Icon stroke: IconService's floor (2.5 and 1.8 units) | departure | §2.11 | no recorded reason (today): 1.67px at 16px against Supabase's 1.00px (IconService.cs:1399) | D15 A removes it on custom surfaces |
| Icon tint: currentColor → #000000 | departure | §2.11 | no recorded reason (today): icons are painted black (IconService.cs:1385), where Supabase tints them like text | D15 |
| Light focus ring in `--brand-link` (only under D12 B) | departure | §2.9 | study-backed candidate: Supabase's light ring reads 1.47:1, `--brand-link` 4.67:1; not recommended, because of ScrapeX's R-85 | D12; ScrapeX/design/tokens.css:218-227 |
| classic-dark mapped to no Office theme | departure | §2.3 | study-backed: classic-dark keeps a 0.015 field fill, so a field reads 1.00:1 on its canvas (#141816 on #151816) | packages/ui/build/css/themes/classic-dark.css@86c813ec:1-9 (computed); D7 |
| Task-pane plate `--background` instead of Sheet's `--popover` | departure | §2.12 DC-F8, §4.3 | study-backed: a docked, non-modal pane is what Supabase builds as a sidebar, which sits on `--background`, not as a Sheet | D17; apps/design-system/content/docs/components/sheet.mdx@86c813ec:104-111; apps/studio/styles/globals.css@86c813ec:151 |
| Warning words in light in the foreground colour: text-warning (T21), Badge warning (T35), ErrorDisplay's message, the worksheet's Warning banner | departure | §1.2, §4.4, §8.2 | study-backed: the warning hue as text reads 2.73 to 2.95:1 in light (3.98:1 for the banner's #C86400), under SC 1.4.3's 4.5:1 | D11 (ScrapeX's mandate is D11 B) |
| Warning glyphs and tiles in light (N14, N17, N19, N20): the hue as a fill, the glyph in `--warning-foreground` | departure | §4.4, §8.3 | study-backed: 2.68 to 2.997:1 in light, under SC 1.4.11's 3:1 | D11 |
| Success glyph in light (N23): `--primary-foreground` on `--primary` | departure | §8.3 | study-backed: white on bg-brand reads 1.99:1 | D11 |
| Dialog close X at rest in `--tertiary-foreground` instead of `opacity-20` | departure | §4.3, §8.3 N31, §8.4 | study-backed: `opacity-20` reads 1.59:1 in light and 1.77:1 in dark, under SC 1.4.11's 3:1; `--tertiary-foreground` reads 5.40:1 and 6.52:1; today's #828282 reads 3.84:1 | D21; packages/ui/src/components/shadcn/ui/dialog.tsx@86c813ec:117 |
| Button width: label width with an 84 floor, replacing today's fixed 84 × 28 (and FileListDialog's 96 × 30) | departure | §4.1, §4.7 DC-C2 | study-backed: at 9.5 pt the fixed width clips 'Discard changes' (91px) and 'Export to Sheet' (86px); the floor keeps short pairs even | D17; packages/ui/src/components/shadcn/ui/alert-dialog.tsx@86c813ec:338, :351-385 |
| Button size small: a 15px label below md → 13px | departure | §4.1 | gap: a viewport breakpoint the add-in does not have | ScrapeX/design/components.css:695-699 (its record of constants.ts) |
| Owner-drawn select (the licence plan picker): one-line 34px items with a 26px tile, and a two-line 40px closed box | departure | §4.2 | gap: Supabase's SelectTrigger and SelectItem hold one line of text | packages/ui/src/components/shadcn/ui/select.tsx@86c813ec:31-187; D23 keeps the picker |
| HWID field host: radius 3, 32 high, AccentPrimary border | departure | §4.2 | no recorded reason (today); InputGroup is 34 high at radius 6 in `--input` | D16 |
| Dialog modality: the outside-click buzz, and no scrim | departure | §4.3 | study-backed: Windows disables a modal's owner instead of dimming it, and the kept MessageBox fallback has neither scrim nor outside dismissal | D21; apps/design-system/content/docs/components/dialog.mdx@86c813ec:13-15 |
| Dialog footer order: Windows order, primary first | departure | §4.3, §4.7 DC-C1 | study-backed: parity with the kept MessageBox fallback, where Supabase puts Cancel first | D20; apps/design-system/content/docs/components/alert-dialog.mdx@86c813ec:88-91 |
| Focus ring drawn in a 4px band inside each control | departure | §4.6, §4.7 DC-C8 | gap: a WinForms control paints only inside its own bounds | D13; packages/config/css/utilities.css@86c813ec:196-208 |
| Grid selection stays Windows Highlight | departure | §4.5 | study-backed: Supabase's selected tint equals its hover (#f8f8f8) and reads 1.06:1 against the card | D19; packages/ui/src/components/shadcn/ui/table.tsx@86c813ec:56 |
| Task-pane sides of 16px, against SheetSection's 20px | departure | §4.3 | no recorded reason (today): SimpleUpdateView pads 16 · 16 · 16 · 20 | D17 |
| Inspector tabs: a Fluent-blue #0078d4 underline under unfocusable labels | departure | §4.3 | no recorded reason (today) | D24 |
| FileListDialog's 'Hide' and 'Show' hover hint | departure | §4.3 | no recorded reason (today): an addition with no Supabase counterpart | none yet: no candidate raised it; keeping or dropping it is the owner's call |
| Loading shown as static text: Data Explorer's blue '●  Loading...' and the picker's 'Loading plans…' | departure | §3.6, §4.4 | no recorded reason (today): Supabase's loaders are Loader2 with a label, ShimmeringLoader and GenericTableLoader | D40, D32 |
| Empty-table message in IndianRed | departure | §4.4, §5.12 | no recorded reason (today): an empty state is not an error in Supabase | D32 |
| The update pane's facts card: square corners, a recessed FieldFill body | departure | §4.5 | no recorded reason (today): Supabase's Card is radius 8 on `--card` | D14, D17 |
| Copy confirmation held 1200 ms | departure | §3.8, §4.2 | no recorded reason (today): TextConfirmModal holds 2000 ms, DataInput 3000 ms, CodeBlock 1000 ms | D42: 2000 ms |
| Dialog content `zoom-in-95` and `zoom-out-95` → `overlay-show` | departure | §3.5 | gap: no scale transform for windows, and a scaled bitmap per frame cannot host live child controls | D38; packages/ui/src/components/shadcn/ui/dialog.tsx@86c813ec:65-74 |
| Dialog exit (`overlay-hide`, 300 ms) kept instant | departure | §3.8, §3.11 DC-M4 | study-backed: opacity is down to 5% by about 125 ms, and the rest only keeps Excel disabled (a lost click, a beep, a buzz) | D38; packages/config/css/animations.css@86c813ec:22 |
| Today's linear tick fade instead of `overlay-show` | departure | §3.8 | no recorded reason (today): 112 ms nominal, 125 to 133 ms measured, 28% opaque at 31 ms | D38 |
| Status-bar completion hold: 3000 ms today; proposed, the larger of 4000 ms and Windows' message duration | departure | §3.8 | gap: Supabase has no user-set message duration; today's value has no recorded reason | D42; packages/ui/src/components/shadcn/ui/sonner.tsx@86c813ec:9 |
| Instant hover repaints on FluentButton, the close X and the copy icon | departure | §3.8 | no recorded reason (today): Supabase blends Button over 200 ms and fades close icons by opacity | D41; Button.tsx@86c813ec:14-26 |
| FileListDialog's chevron flips instantly | departure | §3.8 | no recorded reason (today): Supabase turns the chevron over 200 ms | D41; packages/ui/src/components/shadcn/ui/accordion.tsx@86c813ec:34, :47 |
| The inspector's chevron (0.15s ease) and progress fill (0.3s ease) | departure | §3.8 | no recorded reason (today), in developer builds only: Supabase uses 200 ms and 150 ms on its default curve | D41, D36; EtlStyles.cs:124, :312 |
| A reduced-motion policy that also covers overlays and loaders | departure | §3.7 | gap: Supabase's documents are silent, and its overlays and loaders ignore the setting | D37; WCAG 2.2 SC 2.3.3; ScrapeX's precedent |
| Spinners stop by 5 s beside working controls | departure | §3.6 | gap: Supabase's spinners loop forever | D40; W3C Understanding SC 2.2.2 (Note 4) |
| Backdrop fades (`fade-in-overlay-bg`, `fade-out-overlay-bg`) unused | departure | §3.5 | gap: FluentDialogs draw no scrim over Excel | D21; packages/config/css/animations.css@86c813ec:24-27 |
| A Sheet replaced by a docked, non-modal task pane | departure | §5.1, §5.3 | gap: Office has no modal side panel | Supabase's sheet structure still applies inside (apps/design-system/content/docs/ui-patterns/modality.mdx@86c813ec:64-68) |
| Pane width below PageContainer's `small` | departure | §5.2 | gap: Office owns the pane's width (420 px, 350 for the update view) | every view follows `small` (apps/design-system/content/docs/ui-patterns/layout.mdx@86c813ec:23-31) |
| Breadcrumbs and PageNav unused in panes | departure | §5.2 | gap: views are flat and shown one at a time | a sub-view switcher at top left, where sub-views exist |
| A dialog on success and on "nothing to do" after a ribbon click | departure | §5.3, §5.8, §5.11 | owner preference, recorded 2026-08-08 (CommandDialogCopy.cs:19-25) | D28 |
| NavMenu's URL change replaced by keeping views by key | departure | §5.7 | gap: a pane has no URL | HostControl's view cache (Xadd-in/mbiXaddin/UI/TaskPane/HostControl.cs:23-33) |
| AlertDialog's async action replaced by close-then-write | departure | §5.10 | gap: ModernDialog has no async action, and sheet writes run on Excel's UI thread | apps/design-system/content/docs/components/alert-dialog.mdx@86c813ec:102-105, studied |
| Ribbon buttons show state labels instead of verbs | departure | §6.1 | gap: the ribbon has no other place to show state | D45 |
| 'OK' instead of 'Close' on acknowledgement dialogs | departure | §6.1 | gap: the kept MessageBox fallback can only say OK | MBIXADDIN_GLOBAL_MAPPING.md:352 |
| SuperTips longer than one sentence | departure | §6.1 | gap: hovering is the only way to read the last result without running again | D45 |
| No inline-code formatting for technical terms | departure | §6.1 | gap: ribbon and WinForms text cannot mix fonts within a label | technical terms stay plain words (copywriting.mdx@86c813ec:240, studied) |
| cva constant names → `<Component>Styles` | departure | §7.4 | gap: Supabase has no majority style (20 camelCase, 16 PascalCase, 4 others) | §7.10 |
| "The caller's class wins" → no per-call colour override | departure | §7.4 | study-backed: 61 colour constructors and 193 CSS colours in view code show how per-call overrides accumulate | §7.11; D3 |
| "A wrapper keeps the public name" → the file name equals the type name | departure | §7.6 | study-backed: UpdateRequiredView.cs holds class SimpleUpdateView (UpdateRequiredView.cs:33) | §7.8 R5 |
| Tests beside the file → tests/<Area>.Tests projects | departure | §7.7 | gap: a net48 VSTO project cannot sit beside net8 tests | TESTING.md:37-58 |
| Colour and size literals in views (505 today) | departure | §7.11 | gap: there is no token layer yet; the literals are frozen and shrink under the guard | D1, D3 |
