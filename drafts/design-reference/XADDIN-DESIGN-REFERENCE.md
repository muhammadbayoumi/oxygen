# Xadd-in design reference (draft)

## 0. Status and how to read

**Status.** Draft of 2026-11-29. Nothing in it is decided and nothing is built. Every choice the evidence leaves open is a decision for the owner in §9, written the way his guide asks for one: the trade-offs, an opinionated recommendation, then his input before any code changes (Xadd-in/mbiXaddin/GUIDE/[Guide] Claude.md:1-6). The reference serves one decision of his: Supabase's design system is the single reference for Xadd-in's UI and UX, motion, layout and organization, and naming. Today Xadd-in's repository does not mention Supabase anywhere (grep), and its design documents map onto a future "MbiX Design System" instead (Xadd-in/docs/design-system/MBIXADDIN_GLOBAL_MAPPING.md:1-7).

**How it is used and checked (owner, 2026-11-30).** This reference is the knowledge base development consults step by step and for any change, not a document to approve in one sitting. It was written from 756 Supabase facts checked at the pin (654 confirmed, 102 corrected, 103 added) and has had no full read-through review, by the owner's choice. Each part is checked when a screen first uses it: its rows are mapped and verified at the pin, and any departure is shown to the owner before building. The foundations (colours, sizes, motion) are checked by a test in code that ties every token to Supabase's formula (§9 D1), not by reading. Where Supabase is silent, the owner's gap rule applies: the part is borrowed from the best open-source reference and the borrow is recorded (XADDIN-DESIGN-SYSTEM-SOURCES.md, "Gap sources"). The decisions in §9 are taken when the screen that needs them is built; D1, D6, D7, D9 and D16 come first, because every screen depends on them.

**The owner's request in this run.** He asked for a separate group for setting up, shown during the first-run install phase and gone afterwards, instead of changing an existing group. This reference calls it the first-run setup group; its proposed label is 'Setup', and its button reads 'Setting up...' (§6.3 W3). It is placed in §4 DC-C11, given states and words in §5.13 and §6.3 W3, timed in §3 DC-M11 and DC-M12, named in §7 R7 (`grpFirstRunSetup` holding `btnFirstRunSetup`) and given a KeyTip in §8 DC-A5. §9 brings those candidates together as D33 and D34.

**The pin.** supabase/supabase@86c813ec03e340ffbe4aeb97cd0c5bee7a0ead94, the commit ScrapeX pins (ScrapeX/design/supabase.NOTICE.txt:20). It was read from a sparse, read-only checkout. Where a value lives outside that checkout, the row names its source: `packages/ui/src/lib/constants.ts` (control sizes), the pnpm lockfile (tailwindcss 4.2.4, which ScrapeX reads at ScrapeX/docs/DESIGN-SYSTEM-SOURCES.md:96), and the sources of Tailwind and tw-animate-css themselves.

**Sections.** §1 surfaces · §2 foundations · §3 motion · §4 components · §5 patterns and states · §6 words · §7 naming and code organization · §8 accessibility, measured · §9 decisions for the owner · §10 gaps and departures register.

### Classes

Every mapped row carries one class.

| Class | Meaning | What the row then says |
|---|---|---|
| **S** | Supabase covers it at the pin | the Supabase file and line |
| **G** | Supabase is silent, and a named source covers it: a platform or standard (Microsoft Learn, W3C WCAG 2.2, MDN), an upstream default Supabase renders but does not vendor (tailwindcss 4.2.4, tw-animate-css 1.4.0), or a convention Xadd-in has written down or coded, or an open-source reference borrowed under the owner's gap rule | the named source (for a borrow, its row in the sources file's gap table) |
| **N** | no source is chosen yet | the decision candidate that settles it |
| **P** | Windows, Office or Excel draws it | what Supabase still governs there: words, order, spacing, type, the meaning of a state |

The native boundary behind P is the audit's (Xadd-in/docs/design-system/MBIXADDIN_GLOBAL_MAPPING.md:324-343; Xadd-in/docs/design-system/MBIXADDIN_UI_AUDIT.md:896-904, 991-1007). Under a Windows contrast theme the add-in would still paint its own surfaces, in SystemColors (§8.8), so those rows are G across §2, §4 and §8; the native controls inside them stay P.

**Departures.** A departure is a proposal to do something other than an S value, and it always names one of three reasons:
- **gap**: WinForms, Office or Excel cannot do what Supabase does (a child control cannot paint a shadow outside its bounds; a task pane has no viewport breakpoint).
- **owner preference**: a choice the owner recorded, with its date and source. Two exist. The first is his rule of 2026-08-08 that every click on the five ribbon state commands is answered by a dialog (Xadd-in/mbiXaddin/Core/UI/CommandDialogCopy.cs:19-25; §9 D28). The second is this run's separate setup group, which is P rather than a departure, because Supabase has no ribbon to depart from.
- **study-backed proposal**: a measured reason, with its numbers (contrast ratios, frame counts, byte counts, glyph coverage).

A deviation in today's code that has no recorded reason is marked "no recorded reason". It waits for a decision; it is not a departure until the owner keeps it.

### Citations

| Source | Form | Example |
|---|---|---|
| Supabase at the pin | path@86c813ec:line, path relative to the checkout root | packages/ui/build/css/source/semantic.css@86c813ec:266 |
| ScrapeX, Xadd-in, mbi-skills | ScrapeX/path:line · Xadd-in/path:line · mbi-skills/path:line | Xadd-in/mbiXaddin/Infrastructure/UI/DialogTheme.cs:35-43 |
| Within a section | a bare file name repeats the full path given earlier in that section (§4 lists its short names once, in its preamble); a bare `:N` repeats the last Supabase file of the same row | `ModernDialog.cs:130` · `:117` |
| Platform and standards | the page's title, because it is a web page, not a file | Microsoft Learn, SystemParametersInfoW; W3C Understanding SC 2.2.2 |
| Searches and calculations | "(grep)" for a search over the repository; "(computed)" for a value worked out from cited inputs | "Nothing checks for high contrast (grep)" |

Line numbers in Xadd-in and ScrapeX are as read on 2026-11-29. Decision candidates keep their part's prefix: DC-F (§2), DC-M (§3), DC-C (§4), DC-P (§5), DC-W (§6), DC-N (§7) and DC-A (§8). §9 merges them into decisions D1 to D47 and maps every candidate to its decision.

### Names

One name per token, component and state, and it is Supabase's:
- **Tokens** go by their semantic custom properties (`--tertiary-foreground`).
- **Components** go by their types (`AlertDialog`).
- **Variants** go by their prop values (`variant="danger"`, `size="tiny"`).
- **Motions** go by their animation names (`overlay-show`).

Where a row quotes a component's source, it keeps the utility class as written there (`text-foreground-lighter`). Supabase's compat layer maps each such class onto exactly one token, and says nothing new should use the old names (packages/ui/build/css/source/compat.css@86c813ec:1-11, :13-55). The classes this reference quotes resolve as follows; the values are §2.2's and §2.7's, on the canvas.

| Utility as written in Supabase's source | Token | Light · dark |
|---|---|---|
| text-foreground | `--foreground` | #030303 · #edefee |
| text-foreground-light | `--muted-foreground` | #464646 · #bcbdbc |
| text-foreground-lighter, text-foreground-muted | `--tertiary-foreground` | #696969 · #989a99 |
| bg, bg-default, bg-alternative, bg-dash-sidebar | `--background` | #fdfdfd · #131413 |
| bg-200, bg-surface-75, bg-surface-100 | `--card` | #ffffff · #181a19 |
| bg-dialog | `--popover` | #ffffff · #1b1d1c |
| bg-overlay, bg-button, bg-surface-300 | `--secondary` | #ffffff · #1e201f |
| bg-muted, bg-surface-200 | `--muted` (translucent) | #f7f7f7 · #1a1b1b |
| bg-overlay-hover, bg-selection, bg-control | `--accent` (translucent) | #f3f3f3 · #1e1f1e |
| border, border-default, border-muted, border-secondary, border-alternative, border-button | `--border` (translucent) | #e9e9e9 · #232524 |
| border-control, border-strong | `--input` (translucent) | #d9d9d9 · #303231 |
| border-button-hover | `--border-stronger` (compat-only) | #cecece · #393a39 |
| border-overlay | `--border-overlay` (compat-only) | #d9d9d9 · #303131 |

C# names appear only as §7.8 to §7.10 define them: `ThemeColors.TertiaryForeground`, `ButtonVariant.Danger`, `grpFirstRunSetup`. Today's class names (FluentButton, FluentDialog, ModernDialog, DialogTheme, ViewerTheme, EtlStyles) name today's code and nothing proposed.

### What comes from ScrapeX, and what is re-derived for WinForms

ScrapeX, the sibling product (a web UI and a Chrome extension), already uses Supabase as its design base at this pin.

| Reused from ScrapeX | Where |
|---|---|
| The pin, and the notice that records it as pin and attribution in one file | ScrapeX/design/supabase.NOTICE.txt:18-20; §7.12, §9 D2 |
| The "re-derived, not copied" rule for colour: evaluate Supabase's own OKLCH expressions from the theme inputs | ScrapeX/design/supabase.NOTICE.txt:41-52; §2, §9 D1 |
| Its records of values the sparse checkout lacks: Tailwind's text-xs, radius and shadow defaults, the Button and Input heights, the tailwindcss version | ScrapeX/design/tokens.css:259-264, :298-330, :375-396; ScrapeX/design/components.css:491-495, :695-699; ScrapeX/docs/DESIGN-SYSTEM-SOURCES.md:96 |
| Its named sources for gaps Supabase leaves: forced colours, reduced motion, status messages, the keyboard models Supabase leaves to Radix, readable warning words | ScrapeX/docs/DESIGN-SYSTEM-SOURCES.md:214, :216-218, :244 |
| The owner's ruling on the focus ring: Supabase's ring kept after he was shown 1.466:1 | ScrapeX/design/tokens.css:218-227 (R-85); §9 D12 |
| Supabase's green as the product brand | ScrapeX/design/tokens.css:145; §9 D6 |
| Guard tests as models: no new literal, citations at the pin, provenance | ScrapeX/tests/test_every_value_is_one_supabase_uses.py:33-51; ScrapeX/tests/test_the_design_docs_cite_supabase_at_the_pin.py:133-158; §7.11, §7.12 |

| Re-derived for WinForms (not taken from ScrapeX) | Why | Where |
|---|---|---|
| Every colour, light and dark, recomputed from semantic.css, with composites for GDI, which cannot paint alpha text | ScrapeX's token names differ from Supabase's: its `--muted` is a text colour and its `--accent` is the brand (ScrapeX/design/tokens.css:137, :145) | §2.2, §7.10 |
| Type in points, and Segoe UI instead of ScrapeX's shipped faces | Static Segoe UI covers Arabic and adds no payload; ScrapeX's faces would add 2,098,292 bytes | §2.4, §9 D9 |
| Density, padding and control height per surface | An add-in has no viewport, so Supabase's breakpoints never fire | §2.10, §9 D17 |
| Motion on a Forms timer, at the measured 15.6 ms tick | No CSS engine; measured timer behaviour | §3.4 |
| The focus ring inside each control's bounds | A WinForms control paints only inside itself | §4 DC-C8, §9 D13 |
| High contrast through SystemColors | No forced-colours engine | §8.8, §9 D8 |
| The Ribbon, the Excel status bar and worksheet output | ScrapeX has no such surface | §1 |

### The facts behind this reference

The reference stands on 1,172 facts, each with its citation, gathered from the Supabase checkout and the three repositories. Verified facts carry the status confirmed, corrected or missed; refuted facts were removed; "unverified" marks facts that were gathered but not checked again. The ScrapeX, Xadd-in and mbi-skills facts are unverified. Four of the five writers report re-opening every Xadd-in line they cite, and the editor re-opened every line the reconciliation turned on. Query them with:

```
python -I "C:/Users/Muham/AppData/Local/Temp/claude/5bf4bdb34b0aa4e1/1ca798e5-90c5-42cc-b154-6eb805ed4bd2/scratchpad/tools/facts_query.py" --list
python -I "C:/Users/Muham/AppData/Local/Temp/claude/5bf4bdb34b0aa4e1/1ca798e5-90c5-42cc-b154-6eb805ed4bd2/scratchpad/tools/facts_query.py" --group xaddin --facet "surface|audit"
python -I "C:/Users/Muham/AppData/Local/Temp/claude/5bf4bdb34b0aa4e1/1ca798e5-90c5-42cc-b154-6eb805ed4bd2/scratchpad/tools/facts_query.py" --group foundations --grep "ring" --full
```

`--group` takes foundations (ids B-), motion (C-), inputs (D1-), overlays (D2-) and words (E-) for Supabase, and scrapex (A-), xaddin (F-) and skills (G-) for the repositories. `--facet REGEX`, `--grep REGEX` and `--id ID,ID` narrow the result, and `--full` prints each fact as JSON. The scratchpad that holds them is temporary: anything worth keeping should move somewhere durable before the session's files are cleared.

## 1. Surfaces

Xadd-in shows its interface on seven kinds of surface. Each runs on its own technology, so each draws the line between what Supabase governs and what stays native in a different place. The line is the audit's: Office, Windows and Excel keep their own controls (Xadd-in/docs/design-system/MBIXADDIN_GLOBAL_MAPPING.md:324-343; Xadd-in/docs/design-system/MBIXADDIN_UI_AUDIT.md:896-904, :991-1007), and owner-drawn implementations stay the add-in's own even where their contracts are shared (MBIXADDIN_UI_AUDIT.md:910, :1114). The audit is dated 2026-08-09 and records what existed then: it creates no tokens and copies no visual system (MBIXADDIN_UI_AUDIT.md:3-8). A few of its statements no longer match the code. For example, it counts the User Guide among four task-pane destinations, yet no ribbon control opens it (MBIXADDIN_UI_AUDIT.md:23, :112; Xadd-in/mbiXaddin/mbiXRibbon.cs:1235-1243). This section cites the code wherever the two differ.

**What every surface shares.** A VSTO add-in on .NET Framework 4.8 for Excel, with WinForms and System.Drawing, the Svg 3.4.7 package for icons, and no WPF or WebView2 (Xadd-in/mbiXaddin/mbiXaddin.csproj:29, :73, :147-148, :161, :189). It ships through ClickOnce, under which the audit rules out a major change of UI framework (MBIXADDIN_UI_AUDIT.md:894). Nothing reads Office's theme or Windows' high-contrast state; every custom surface paints a fixed light palette, commented "light theme — matches Office 365 / Win 11" (Xadd-in/mbiXaddin/Infrastructure/UI/DialogTheme.cs:45-46). Three things follow a theme already:
- The worksheet table style, which follows the workbook's theme (Xadd-in/mbiXaddin/Infrastructure/Engines/ExportEngine.cs:640-646).
- The worksheet TableHeader banner, filled with the workbook's Accent 1 (ExportEngine.cs:1146-1150).
- The three SystemColors task panes, which follow Windows (Xadd-in/mbiXaddin/UI/TaskPane/Views/DataExplorerPanel.cs:69; Xadd-in/mbiXaddin/UI/TaskPane/Views/SchemaGuidePanel.cs:40; Xadd-in/mbiXaddin/UI/TaskPane/Views/UserGuideView.cs:30).

**Reach.** A Release user meets the Ribbon, the dialogs, one task pane (the required-update view), the notifications and the worksheets the add-in writes. The Console group, with the Log Viewer, the ETL inspector and Data Explorer, is visible only in developer mode (mbiXRibbon.cs:116-125; Xadd-in/mbiXaddin/Infrastructure/Logging/LogSinks.cs:39-57). Surfaces a Release user cannot reach rank lower in every section.

### 1.1 The seven surfaces

| Surface | Technology | Entry | Reach | Supabase governs | Stays native (audit) |
|---|---|---|---|---|---|
| **Ribbon** | VSTO Ribbon Designer (`RibbonBase`) on four tabs: RateX, Repository, Egypt and GCC. Office draws it. At run time the add-in writes each control's Label, ScreenTip, SuperTip, Enabled and image over COM. Data-driven menus fill from the SQLite table `_SYS_RIBBON_CONTROLS` | RateX groups in order: Xadd-in/mbiXaddin/mbiXRibbon.Designer.cs:177-187. Load: mbiXRibbon.cs:106-142. First-run reduction: mbiXRibbon.cs:307-388. Writer: Xadd-in/mbiXaddin/UI/Commands/RibbonButtonApplier.cs:49-110. Menus: mbiXRibbon.cs:1096-1101 | Release; grpConsole developer-only (mbiXRibbon.cs:125) | Every word: labels, ScreenTips, SuperTips, case (§6, D43, D45). The state vocabulary, and the split-button rule (§4.1). Determinate progress as text, '[■■■■□□□□□□] 40%' (§3.6). The icon metaphor, paired with a label (§2.11). The labels that KeyTips sit on (§8.6). The first-run setup group's states and words (§5.13, D33) | Ribbon chrome and layout, with theming limited to Office's defaults; VSTO ribbon controls (MBIXADDIN_UI_AUDIT.md:889, :898, :997-998; MBIXADDIN_GLOBAL_MAPPING.md:330-331). The tab structure, region groups and domain menus stay product-specific (MBIXADDIN_GLOBAL_MAPPING.md:311-314) |
| **Custom task panes** | One VSTO `CustomTaskPane` per Excel window, titled 'mbiX add-in' (Identity.Product), docked right at 420 px (350 for the update view). It holds `HostControl`, a WinForms UserControl that caches views by key. Views: SimpleUpdateView, painted from DialogTheme with a native install button (Release); DataExplorerPanel, in SystemColors (developer); EtlInspectorView (developer; its own row below); UserGuideView with SchemaGuidePanel, in SystemColors (unreachable) | Xadd-in/mbiXaddin/UI/TaskPane/TaskPaneManager.cs:52-53, :301-304; Xadd-in/mbiXaddin/UI/TaskPane/HostControl.cs:23-109; Xadd-in/mbiXaddin/Infrastructure/Update/UpdateService.cs:660-662; Xadd-in/mbiXaddin/UI/TaskPane/Views/UpdateRequiredView.cs:33 | Release: the update view only | Everything drawn inside the pane. Layout: one column at Supabase's `small` page width, vertical forms (§5.2, §5.4). The pane profile from Sheet metrics (§2.10, D17). Type, and the colours of custom-painted views (§2, D16). Loading, empty and error states (§5.12, D32). Words (§6) | The pane's frame, caption, docking, width and close, which Office draws (§4.3). The standard WinForms controls inside (MBIXADDIN_GLOBAL_MAPPING.md:332-339). SystemColors in the native panes, a valid adapter (MBIXADDIN_GLOBAL_MAPPING.md:355; MBIXADDIN_UI_AUDIT.md:689-698). A narrow pane of about 420 px (MBIXADDIN_UI_AUDIT.md:891) |
| **Custom dialogs** | `FluentDialog : Form`, borderless, with DWM rounded corners and shadow, owner-drawn chrome, a fade-in and the outside-click buzz. Subclasses: ModernDialog (the message box, through DialogHelper), FileListDialog and LicenseActivationDialog. DialogHelper falls back silently to the native MessageBox | Xadd-in/mbiXaddin/Infrastructure/UI/FluentDialog.cs:1-19; Xadd-in/mbiXaddin/Infrastructure/UI/DialogHelper.cs:64-152, :182-199; Xadd-in/mbiXaddin/Infrastructure/UI/ModernDialog.cs:24; Xadd-in/mbiXaddin/Infrastructure/UI/FileListDialog.cs:55; Xadd-in/mbiXaddin/Infrastructure/UI/LicenseActivationDialog.cs:33 | Release | Dialog and AlertDialog: the plate, colours, type, spacing, radius, button variants and sizes, focus, the dismissal model, entry motion and the words (§2 to §6; D6 to D23, D38, D39). The one Release form, the licence dialog, is the reference case throughout | DWM's window corners and shadow (§2.6, §2.8). Windows modality, under which Excel is disabled while a dialog is open (§4.3). The MessageBox fallback, "do not deprecate" (MBIXADDIN_GLOBAL_MAPPING.md:341, :352; MBIXADDIN_UI_AUDIT.md:902). The native TextBox, ListBox and ToolStripDropDown inside the licence dialog (MBIXADDIN_GLOBAL_MAPPING.md:333; MBIXADDIN_UI_AUDIT.md:153) |
| **Log Viewer window** | A plain `Form`, 'MBI — Log Viewer', 1400 × 820, with standard Windows chrome. It hosts LogViewerPanel: its own palette (ViewerTheme), an owner-drawn session ListBox and log ListView, native TextBox, CheckBox and ComboBox, and its own MessageBox and SaveFileDialog calls | Xadd-in/mbiXaddin/UI/TaskPane/Views/LogViewerPanel.cs:1603-1619, :59-114; opened from mbiXRibbon.cs:1316-1319 | Developer-only | Colours: ViewerTheme's become tokens (§2.2, §7.10, D1). Type and row density (D17). The `full` page width (§5.2). The window title, 'Log Viewer \| mbiX add-in' (§5.7). Zero-result words (§5.5) | The title bar and window chrome (MBIXADDIN_UI_AUDIT.md:904, :1005). ListView, TextBox and CheckBox behaviour (MBIXADDIN_GLOBAL_MAPPING.md:333-337). SaveFileDialog (:340). A developer-only, product-specific tool (MBIXADDIN_GLOBAL_MAPPING.md:318) |
| **Notifications** | Two channels, both drawn by Office. Persistent: the ribbon menu `mnuNotifications` in grpNotifications, greyed when empty, whose rows open a DialogHelper box by level. Transient: the Excel status bar, which StatusBarService writes as text for user-started work and clears 3 s after it finishes | Xadd-in/mbiXaddin/UI/Notifications/NotificationUi.cs:144-211, :304-323; mbiXRibbon.Designer.cs:355-367; Xadd-in/mbiXaddin/Infrastructure/UI/StatusBarService.cs:100-144, :318-346 | Release | The words: loading names its action; success says what happened; a failure says what went wrong, then the fix (§6.1). SonnerProgress's parts as text: message, percentage, bar (§5.8). Which channel each message takes (§4 DC-C5, D27). How long the completion line stays (D42). The notice's own title instead of 'Notification' (§6.1) | The ribbon menu (MBIXADDIN_GLOBAL_MAPPING.md:136). The status bar takes plain text only (MBIXADDIN_GLOBAL_MAPPING.md:343; MBIXADDIN_UI_AUDIT.md:892). Neither can host a toast (§4.4) |
| **HTML ETL inspector** | A task-pane view with a Label tab bar, an entity ComboBox and the legacy WinForms `WebBrowser` (the IE engine, in IE11 document mode through `X-UA-Compatible IE=edge`). Its content is HTML set through `DocumentText`, built by EtlStyles from one cached CSS string and HTML helpers. Colours are CSS literals, because the engine has no CSS variables | Xadd-in/mbiXaddin/UI/TaskPane/Views/EtlInspectorView.cs:101-111, :457-465; Xadd-in/mbiXaddin/UI/TaskPane/EtlStyles.cs:20-30, :438-443; opened from mbiXRibbon.cs:1246-1250 | Developer-only | The CSS values, formatted from the same token table at build-string time (§7.11). Card, badge, alert and progress styling (§4.4). Shadows as Tailwind's strings (§2.8). Motion values, left out of the page when Windows animations are off (§3.7). The tab recipe and keyboard reach (D24) | The WebBrowser control and its engine; WebView2 is to be evaluated "only if strategic" (MBIXADDIN_GLOBAL_MAPPING.md:351; MBIXADDIN_UI_AUDIT.md:893). The ETL HTML is a developer-only diagnostic that stays outside any global system (MBIXADDIN_GLOBAL_MAPPING.md:317) |
| **Worksheet output** | Excel `ListObject` tables written over COM by ExportEngine (the Release export) and WorksheetRenderer (shared helpers and Data Explorer's export): table style, headers, number formats, validation, banners, footers, freeze panes and sheet naming (§1.2) | ExportEngine.cs:15-27 (pipeline); Xadd-in/mbiXaddin/Infrastructure/Engines/WorksheetRenderer.cs:150-177, :353-380, :459-470; DataExplorerPanel.cs:495-509 | Release (export); developer (Data Explorer) | Only words: headers, banners, footers, validation alerts, the truncation notice and the teaser (§5.6, §5.9, §5.11, §6.3 W10). The overwrite rule, a modality question (§5.10, D31). Supabase's table pages cover web tables only (§5.6) and say nothing about cell styles or number formats | Excel draws every cell, and ListObject tables are "not to be standardised visually" (MBIXADDIN_GLOBAL_MAPPING.md:236, :342; MBIXADDIN_UI_AUDIT.md:903, :1003). The table style and the TableHeader banner follow the workbook's theme on purpose (ExportEngine.cs:1146-1150) |

### 1.2 Worksheet output, element by element

§2 leaves cell styles to this section. Each row says what the add-in writes today, and what Supabase or another source governs.

| Element | Today | Governed by | Cls |
|---|---|---|---|
| Table object | A ListObject over the written range, AutoFilter drop-downs on, totals off; AutoFit skipped above 5,000 rows to keep Excel responsive (WorksheetRenderer.cs:42, :353-380) | Excel draws it; Supabase governs only the header, empty and truncation words (§5.6) | P |
| Table style | TableStyleMedium2, a workbook-theme style, for every export (ExportEngine.cs:640-646; DataExplorerPanel.cs:503). A column's authored `UX_CONFIG.HeaderColor` overrides the style's header fill (ExportEngine.cs:610-633) | Excel and the workbook's theme. Supabase has no cell-style rule, and mapping its tokens onto cells would fight the theme the user picks under Page Layout > Colors. Authored header colours are data, outside the literal guard (§7.11) | P |
| Headers | The column's alias, else its DISPLAY_HEADER, else its raw key, with alignment and no colour, because the table style colours it (ExportEngine.cs:18, :470-483) | The words: a header names the field (§6.1). The style is Excel's | P |
| Number formats | The column's authored `UX_CONFIG.Format`, else a default per data type: '#,##0.00' for decimals, '0.00%' for percentages, '#,##0' for integers, 'dd/MM/yyyy' for dates, 'dd/MM/yyyy HH:mm' for date-times, '@' for text. Numbers are right-aligned and booleans centred (ExportEngine.cs:676-687, :821-846) | Excel renders the format strings, which are part of the authored metadata. Supabase is silent. §6 DC-W2's date formatter covers UI strings, not cells | P |
| Validation | Excel Data Validation on exported columns: minimum and maximum as a warning, lists as a stop or a warning, with the column header as the alert's title (ExportEngine.cs:858-950) | Excel draws the alert; Supabase governs its words (§5.9, §6.3 W10) | P |
| Banners and footers | Optional rows above the table (12 pt, centred) and below it (9 pt), in five styles: Note (Consolas italic, Gray #808080), Source (Consolas, #646464), Warning (bold, #C86400), Marketing (bold, #006699) and TableHeader (Accent 1 fill, white bold) (ExportEngine.cs:1051, :1070, :1121-1153) | Supabase is silent on cell text colours, so WCAG 2.2 SC 1.4.3 is the source: on a white cell, Note reads 3.95:1 and Warning 3.98:1, under 4.5:1, while Source reads 5.92:1 and Marketing 6.25:1 (computed). Proposal: Note in §2.2's light `--tertiary-foreground`, #696969 (5.49:1 on white), and Warning in the foreground colour beside its word, as §8 DC-A1 does for warning text | G |
| Truncation notice | A Warning-style footer line when the output was cut short (ExportEngine.cs:1081-1092) | Supabase's "acknowledge limits" (§5.11); its colour is the Warning banner's (row above) | S |
| Teaser for locked tables | '🔒 Upgrade' in placeholder cells and the banner '🔒 Upgrade to Premium to unlock this table's data.' (ExportEngine.cs:1211-1213) | Words: §6.1 applies (sentence case, no marketing words). §6.3 does not review it | S |
| Sheet naming and replacement | Names sanitized and cut to 31 characters; a clash gets ' (n)' in the Release export; Data Explorer deletes a same-named sheet first, with Excel's alerts off (WorksheetRenderer.cs:150-177, :259-275) | A destructive action, so Supabase's modality rules apply (§5.10; D31) | S |
| Freeze panes, tab colour, direction, zoom, gridlines | From each table's authored UX_CONFIG; RTL sets `DisplayRightToLeft` (ExportEngine.cs:17, :26, :373-390, :1000-1008) | Excel draws them; authored metadata | P |

### 1.3 Where each section applies

| Section | Ribbon | Task panes | Dialogs | Log Viewer | Notifications | ETL inspector | Worksheets |
|---|---|---|---|---|---|---|---|
| §2 Foundations | icon metaphor only | custom-painted views in full; type and spacing in SystemColors panes | in full | in full | — | CSS values | §1.2 only |
| §3 Motion | none: Office redraws | a spinner while waiting | entry, buzz, hover blends, disclosure | — | how long the status line stays | CSS transitions | none |
| §4 Components | words and the split-button rule | Sheet content, native controls | Dialog, AlertDialog, Button, the field shell, Select | Table, Badge | the toast analogue | HTML card, badge, alert, progress | words |
| §5 Patterns, §6 Words | words, states, the setup group | layout, states, words | modality, confirmation, words | layout, words | routing, words | words | headers, alerts, banners |
| §7 Naming | ids and labels | view classes | control classes, tokens | tokens | — | CSS from tokens | exempt from the literal guard |
| §8 Accessibility | KeyTips, labels | focus entry, names | focus, keyboard, names, contrast | names, keyboard | names | colour-only status | banner contrast (§1.2) |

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

## 3. Motion

This part covers every animation, keyframe, transition, duration and curve at pin 86c813ec, whether an Xadd-in surface needs it, how WinForms would draw it, and what Office or Windows draws instead. Curve values are computed (Python, solving the bezier's x(t)); none of them is written in the checkout. Timer figures were measured on the owner's machine on 2026-11-29 in a PowerShell 5.1 host on .NET Framework WinForms, not inside Excel (§3.12), in two runs: 60 to 240 ticks per interval, then 63 to 127 ticks with C:/Users/Muham/AppData/Local/Temp/claude/5bf4bdb34b0aa4e1/1ca798e5-90c5-42cc-b154-6eb805ed4bd2/scratchpad/tools/measure_winforms_timer.ps1. Curve, alpha, contrast and loader-speed figures come from C:/Users/Muham/AppData/Local/Temp/claude/5bf4bdb34b0aa4e1/1ca798e5-90c5-42cc-b154-6eb805ed4bd2/scratchpad/tools/motion_numbers.py. No C# identifier is proposed here; naming belongs to section 7.

Classes: **S** Supabase covers it. **G** Supabase is silent and the named platform or upstream source covers it. **N** no source is chosen yet, so it is a decision candidate (§3.11). **P** Windows or Office draws it (Xadd-in/docs/design-system/MBIXADDIN_GLOBAL_MAPPING.md:294-301, 324-343). A departure from an S value names its reason: gap, owner preference (none recorded yet), or study-backed proposal with its numbers.

### 3.1 Where Supabase's motion lives at the pin

| Layer | At the pin | Cls |
|---|---|---|
| Named tokens | 26 `--animate-*` tokens and 23 `@keyframes` in one file (packages/config/css/animations.css@86c813ec:12-307). Outside it: the text `shimmer` utility on `tw-shimmer`, 2s linear (packages/config/css/utilities.css@86c813ec:96-182), and prose links at `all 0.18s ease` (packages/config/typography.config.js@86c813ec:129) | S |
| Timing tokens | None. No `--duration-*`, `--delay-*`, `--ease-*` or `--default-transition-*` exists. The misc tokens cover only fonts, breakpoint, listbox width, panel radius, spacing and two transform-origins that nothing uses (packages/config/css/theme.css@86c813ec:359-377) | S |
| Unnamed transitions | `transition`, `transition-colors`, `transition-opacity`, `transition-all` with no duration or ease class run Tailwind's default, **150ms cubic-bezier(0.4, 0, 0.2, 1)** (tailwindcss@4.2.4 theme.css:492-493). 4.2.4 is the version pnpm-lock.yaml@86c813ec:2618-2620 resolves, as ScrapeX/docs/DESIGN-SYSTEM-SOURCES.md:96 reads it; the lockfile is outside the sparse checkout | G |
| Tailwind curve classes | `ease-out` = cubic-bezier(0, 0, 0.2, 1); `ease-in-out` = cubic-bezier(0.4, 0, 0.2, 1); `ease-in` = cubic-bezier(0.4, 0, 1, 1) (tailwindcss@4.2.4 theme.css:434-436) | G |
| Tailwind built-ins | `animate-spin` = 1s linear, one turn; `animate-pulse` = 2s cubic-bezier(0.4, 0, 0.6, 1), opacity 0.5 at 50%; `animate-ping` = 1s cubic-bezier(0, 0, 0.2, 1), scale 2 and opacity 0 from 75%; `animate-bounce` = 1s (tailwindcss@4.2.4 theme.css:438-474). Supabase uses them (149, 16, 5 and 1 times) and defines none (packages/ui/src/components/shadcn/ui/skeleton.tsx@86c813ec:4; packages/ui-patterns/src/CommandMenu/prepackaged/DocsAi/DocsAiPage.tsx@86c813ec:238-240) | G |
| Overlay enter and exit | `animate-in` and `animate-out` with `fade-*`, `zoom-*` and `slide-*` come from tw-animate-css ^1.4.0 (packages/config/tailwind.config.css@86c813ec:7; packages/config/package.json@86c813ec:17). At 1.4.0 they run **150ms on CSS `ease`** unless a `duration-*` class sets `--tw-duration`: `enter var(--tw-animation-duration,var(--tw-duration,.15s))var(--tw-ease,ease)` (tw-animate-css@1.4.0 dist/tw-animate.css, `--animate-in` and `--animate-out`). An integer slide is that many `--spacing` units, so a 2-unit slide is 8 px at Tailwind's 0.25rem | G |
| CSS keywords in tokens | `ease-out` written inside a token is CSS's cubic-bezier(0, 0, 0.58, 1), not Tailwind's. Tokens that name no curve (`fade-in`, `fade-out`, `*-overlay-bg`, `line-loading*`, `flash-code*`) run the initial `ease` = cubic-bezier(0.25, 0.1, 0.25, 1) (W3C CSS Easing Functions 1, keyword definitions; W3C CSS Animations 1, `animation-timing-function` initial value) | G |
| Second motion system | framer-motion drives FormMessage, FilterBar's loading pulse, AnimatedCounter and SqlToRest's line layout (packages/ui/src/components/shadcn/ui/form.tsx@86c813ec:3; packages/ui-patterns/src/FilterBar/FilterBar.tsx@86c813ec:3; packages/ui/src/components/AnimatedCounter/AnimatedCounter.tsx@86c813ec:3; packages/ui-patterns/src/SqlToRest/syntax-highlighter/transform-renderer.tsx@86c813ec:1). Its defaults are not in the checkout | S |
| Hand-written loop | Supabase's only frame loop runs while the element is visible (packages/ui-patterns/src/Banners/Select26Promotion.tsx@86c813ec:138-150). It returns before starting under `prefers-reduced-motion: reduce` (:151-156). It computes from elapsed time and paints every `FRAME_INTERVAL_MS = 70` (:35, :160-166), and it cancels on unmount (:170). §3.4 follows the same pattern | S |
| Docs | The one motion rule: never animate the focus indicator; on controls that show one, avoid `transition-all` and bare `transition` and prefer `transition-colors` (apps/design-system/content/docs/accessibility.mdx@86c813ec:78). No page covers timing, easing, stagger or reduced motion (apps/design-system/content/docs@86c813ec, grep) | S |

### 3.2 Curves, evaluated

Progress at a fraction of the duration, in %.

| Curve | Source | 10 | 25 | 50 | 75 | 90 | Users at the pin | Cls |
|---|---|---|---|---|---|---|---|---|
| cubic-bezier(0.16, 1, 0.3, 1) | packages/config/css/animations.css@86c813ec:17-22 | 49.4 | 82.6 | 97.2 | 99.8 | 100 | `overlay-show`/`-hide` 300ms; `dropdown-content-*` 100ms (unused) | S |
| cubic-bezier(0.87, 0, 0.13, 1) | packages/config/css/animations.css@86c813ec:29-42 | 0.5 | 4.0 | 50.0 | 96.0 | 99.5 | `slide-*` 300ms (unused); `panel-slide-*` 200 / 250ms | S |
| cubic-bezier(0.39, 0.29, 0.5, 0.59) | packages/ui/src/components/LogoLoader/loading-anim.module.css@86c813ec:3 | 7.9 | 22.0 | 50.3 | 77.5 | 91.5 | LogoLoader `dash` 1.15s | S |
| linear | packages/ui-patterns/src/ShimmeringLoader/index.css@86c813ec:3; packages/ui/src/components/shadcn/ui/sidebar.tsx@86c813ec:224 | 10 | 25 | 50 | 75 | 90 | ShimmeringLoader 2s; text shimmer 2s; sidebar width 100ms | S |
| cubic-bezier(0.4, 0, 0.2, 1), Tailwind default and `ease-in-out` | tailwindcss@4.2.4 theme.css:436, 493 | 2.6 | 23.7 | 77.6 | 95.9 | 99.4 | every unnamed transition; Checkbox 150ms (packages/ui/src/components/shadcn/ui/checkbox.tsx@86c813ec:21); disclosure chevrons 200ms | G |
| cubic-bezier(0, 0, 0.2, 1), Tailwind `ease-out` | tailwindcss@4.2.4 theme.css:435 | 30.4 | 57.8 | 83.9 | 96.4 | 99.5 | Button 200ms (packages/ui/src/components/Button/Button.tsx@86c813ec:20-23); SkipToContent 200ms | G |
| cubic-bezier(0, 0, 0.58, 1), CSS `ease-out` | W3C CSS Easing 1 | 16.1 | 37.8 | 68.5 | 90.7 | 98.3 | `accordion-*` 150ms, `collapsible-*` 100ms, `dropdownFade*` 100ms (packages/config/css/animations.css@86c813ec:48-59) | G |
| cubic-bezier(0.25, 0.1, 0.25, 1), CSS `ease` | W3C CSS Easing 1; CSS Animations 1 | 9.5 | 40.9 | 80.2 | 96.0 | 99.4 | tw-animate enter and exit 150ms; `fade-in`/`-out` 300ms; `line-loading*`; prose links 0.18s | G |
| cubic-bezier(0.4, 0, 0.6, 1), Tailwind `pulse` | tailwindcss@4.2.4 theme.css:440 | 2.1 | 13.5 | 50.0 | 86.5 | 97.9 | Skeleton 2s | G |

Studio's app code adds cubic-bezier(0.24, 0.25, 0.05, 1), (0.4, 0, 0.6, 1) for `sway`, (0.4, 0, 0.2, 1) on the floating toolbar, framer's [0.175, 0.885, 0.32, 1] and springs at stiffness 300 to 800 (apps/studio/styles/globals.css@86c813ec:440-443; apps/studio/components/layouts/Navigation/FloatingMobileToolbar/FloatingMobileToolbar.utils.ts@86c813ec:71-78; apps/studio/components/ui/BannerStack/BannerStack.tsx@86c813ec:6-9). None of them has a desktop surface (§3.5, last row).

### 3.3 Durations at desktop frame rates

A Forms timer lands on the 15.625 ms system tick (§3.4), so a duration becomes a count of frames. The table gives frames at one tick and at two (31.25 ms, when ticks slip).

| Duration | Users at the pin | Frames at 1 / 2 ticks | Cls |
|---|---|---|---|
| 100ms | `collapsible-down`/`-up` (packages/config/css/animations.css@86c813ec:58-59); sidebar width, linear (packages/ui/src/components/shadcn/ui/sidebar.tsx@86c813ec:224); NavigationMenu viewport in, 75ms out (packages/ui/src/components/shadcn/ui/navigation-menu.tsx@86c813ec:93) | 7 / 4 | S |
| 150ms | `accordion-down`/`-up` (packages/config/css/animations.css@86c813ec:55-56); Checkbox; FormMessage 0.15s (packages/ui/src/components/shadcn/ui/form.tsx@86c813ec:151-180); the tw-animate and Tailwind defaults (§3.1) | 10 / 5 | S |
| 200 / 250ms | Button and inputs at `duration-200`, the most frequent explicit duration (×14 in packages/ui/src/components and packages/ui-patterns/src); disclosure chevrons; `panel-slide-*` in 200, out 250 (packages/config/css/animations.css@86c813ec:36-42) | 13 / 7 and 16 / 8 | S |
| 300ms | `fade-in`/`-out`, `overlay-show`/`-hide`, `slide-*`, `*-overlay-bg` (packages/config/css/animations.css@86c813ec:13-33); Sheet `duration-300` both ways (packages/ui/src/components/shadcn/ui/sheet.tsx@86c813ec:64) | 20 / 10 | S |
| Loops: 1, 1.15, 1.8, 2, 2.3s | spin; LogoLoader; `line-loading`; ShimmeringLoader and pulse; `line-loading-slower` | continuous | S |
| One-shots: 1, 2s | `flash-code`, `flash-code-slow`, fill forwards (packages/config/css/animations.css@86c813ec:52-53) | 64 / 128 at 1 tick | S |
| Stagger | ShimmeringLoader bars at `delayIndex × 150ms` (packages/ui-patterns/src/ShimmeringLoader/index.tsx@86c813ec:11-26). No doc gives stagger guidance | per item | S |

### 3.4 How WinForms realizes motion

| Concern | Rule for Xadd-in, and why | Source | Cls |
|---|---|---|---|
| Frame clock | One System.Windows.Forms.Timer at **Interval ≤ 15**; 15 is proposed. Measured means over both runs: Interval 10, 14 and 15 → 15.6 to 17.3 ms (one tick; p95 22 to 31 ms). **Interval 16 → 24.9 to 29.1 ms (p95 39 ms)**, because it rounds up to two ticks: asking for "60 fps" roughly halves the rate. Interval 20 to 31 → 31.3 to 35.9 ms; Interval 32 to 33 → 44.9 to 46.9 ms. In the second run the system timer resolution stood at 1.0 ms (coarsest 15.625 ms), and the ticks still kept to the ≈15.6 ms grid | Microsoft Learn, System.Windows.Forms.Timer (Remarks put its accuracy at 55 ms); Microsoft Learn, SetTimer (below `USER_TIMER_MINIMUM`, 0x0A, the timeout becomes 10 ms); measurement | G |
| Progress from time | Progress = elapsed ÷ duration, read from a stopwatch, then eased. The end state is drawn once, when progress reaches 1. Counting ticks breaks because ticks slip: `WM_TIMER` is low priority, posted only when the thread's queue holds nothing of higher priority. Today's fade counts ticks, so it runs 125 to 133 ms against 112 nominal (§3.8). Supabase's loop is time-based (packages/ui-patterns/src/Banners/Select26Promotion.tsx@86c813ec:160-166) | Microsoft Learn, WM_TIMER; measurement | G |
| Frame budget | A tick only computes and invalidates. The tick plus the paint it causes must end inside one period (< 15.6 ms), because it runs on Excel's UI thread. Every add-in UI update is marshalled to that thread (Xadd-in/mbiXaddin/Infrastructure/UI/StatusBarService.cs:43, 71), and the timer is created there (Xadd-in/mbiXaddin/Infrastructure/UI/FluentDialog.cs:104). A decorative loop may step slower: Supabase's own paints every 70 ms (packages/ui-patterns/src/Banners/Select26Promotion.tsx@86c813ec:35) | Microsoft Learn, System.Windows.Forms.Timer (built for a single-threaded UI environment with a message pump) | G |
| Curve | One cubic-bezier evaluator (solve x(t), read y), shared by every motion and fed the §3.2 values | §3.2 | S |
| Fade | Form.Opacity on the top-level form. It relies on the Layered Windows API and is unsupported when RightToLeftLayout is true. Xadd-in mirrors only with `RightToLeft` (Xadd-in/mbiXaddin/Infrastructure/UI/ModernDialog.cs:81), so its fades work today. Child controls have no opacity (WinForms puts `Opacity` on Form and ToolStripDropDown only: System.Windows.Forms.xml, .NET Framework 4.8 reference docs, :23855, :46475): a control "fade" is an alpha-blended repaint, and the plan-list popup could fade with `ToolStripDropDown.Opacity`. A layered window lets mouse messages through wherever alpha is zero | Microsoft Learn, Form.Opacity (Remarks); Window Features, Layered Windows | G |
| Movement | `translate` becomes whole-pixel Location steps of the top-level window. overlay-show's 2% drift on a 220 px dialog is 4.4 px, and less than 0.5 px of it remains after 94 ms of its 300 (160 px: 80 ms; 440 px: 123 ms). Size steps re-lay out every child each frame (FileListDialog resizes its ClientSize: Xadd-in/mbiXaddin/Infrastructure/UI/FileListDialog.cs:166-195), so heights animate on child panels, never on windows. `scale` (in `fade-in` and `zoom-in-95`) has no window equivalent | computed; Xadd-in | G |
| Flicker | Double buffering, which cuts flicker, is already on in FluentDialog (Xadd-in/mbiXaddin/Infrastructure/UI/FluentDialog.cs:49), FileListDialog's panels (Xadd-in/mbiXaddin/Infrastructure/UI/FileListDialog.cs:387), CopyIconButton (Xadd-in/mbiXaddin/Infrastructure/UI/LicenseActivationDialog.cs:650) and HostControl (Xadd-in/mbiXaddin/UI/TaskPane/HostControl.cs:34-40). FluentButton, the control DC-M7 would blend, sets none (Xadd-in/mbiXaddin/Infrastructure/UI/FluentButton.cs:37-43), and a form's `DoubleBuffered` "only buffers this control's own painting" (the codebase's own finding: Xadd-in/mbiXaddin/UI/TaskPane/Views/UpdateRequiredView.cs:67-71). An animated control takes `OptimizedDoubleBuffer` with `AllPaintingInWmPaint`. Invalidate only what moves, as the buzz does (Xadd-in/mbiXaddin/Infrastructure/UI/FluentDialog.cs:244-252) | Microsoft Learn, Control.DoubleBuffered; System.Windows.Forms.xml (.NET Framework 4.8 reference docs):8700-8701, ControlStyles.OptimizedDoubleBuffer | G |
| Interruption | A motion interrupted by the opposite change (hover out mid-blend, a dialog closed mid-entry) starts from the value on screen, never from its own start, as a CSS transition does; a closed or disposed target ends it outright | W3C CSS Transitions 1 (the before-change style is the current value) | G |
| Native fade | `AnimateWindow` with `AW_BLEND` fades a top-level window; its Remarks give 200 ms as the typical length. The window and its children must handle `WM_PRINT`/`WM_PRINTCLIENT`, which is a risk for owner-drawn FluentDialogs. It is an option in DC-M3 | Microsoft Learn, AnimateWindow | G |
| Lifetime | Every motion stops and releases its timer on close, dispose or hide, as Supabase cancels on unmount and when not visible (packages/ui-patterns/src/Banners/Select26Promotion.tsx@86c813ec:138-150, 170). Today the buzz timer is a local that keeps ticking if the dialog closes mid-buzz, and `Dispose` releases only the fade timer (Xadd-in/mbiXaddin/Infrastructure/UI/FluentDialog.cs:223-241, 364-372) | Supabase's loop (this row); owner's guide (Xadd-in/mbiXaddin/GUIDE/[Guide] Claude.md:59-60) | S |
| DPI | Supabase distances are relative (2%, 95%) or CSS px at 96 dpi (Switch travel 12 / 14 / 19 px: packages/ui/src/components/shadcn/ui/switch.tsx@86c813ec:31-35). Desktop px go through `DialogTheme.Scale`, which uses primary-screen dpi only (Xadd-in/mbiXaddin/Infrastructure/UI/DialogTheme.cs:29-43). The buzz's ±8 px is unscaled (Xadd-in/mbiXaddin/Infrastructure/UI/FluentDialog.cs:227) | Windows dpi scaling; Xadd-in | G |
| Thread-bound work | No loader can turn while the UI thread is busy. Worksheet writes run on Excel's thread with `ScreenUpdating` off (Xadd-in/mbiXaddin/Infrastructure/Engines/WorksheetRenderer.cs:59-94; Xadd-in/mbiXaddin/Infrastructure/Engines/ExportEngine.cs:272-323). Animate only waits that leave the thread free, such as the `await Task.Run` query in Xadd-in/mbiXaddin/UI/TaskPane/Views/DataExplorerPanel.cs:275-277. COM-bound work shows text and determinate status-bar progress | Microsoft Learn, WM_TIMER; Xadd-in | G |

### 3.5 Every Supabase motion, and whether Xadd-in needs it

| Supabase motion (values, source) | Used at the pin | Xadd-in need | WinForms realization, or why none | Cls |
|---|---|---|---|---|
| `overlay-show` / `overlay-hide`: 300ms on cubic-bezier(0.16, 1, 0.3, 1), opacity 0↔1 with translate(0, −2%)↔0 (packages/config/css/animations.css@86c813ec:21-22, 84-104) | AlertDialog content on open and close; the Dialog and AlertDialog overlays on close only (packages/ui/src/components/shadcn/ui/alert-dialog.tsx@86c813ec:109-128; packages/ui/src/components/shadcn/ui/dialog.tsx@86c813ec:52-61) | every FluentDialog's entry (DC-M3); exit (DC-M4) | Opacity 0→1 and Top from −round(2% × height) to 0, over 20 frames | S |
| `fade-in` / `fade-out`: 300ms, CSS `ease`, scale 0.95→1 with opacity (packages/config/css/animations.css@86c813ec:13-14, 62-82) | avatar menu button; NavigationMenu content; `fade-out` unused | none | a window cannot scale | S |
| Dialog content `zoom-in-95` / `zoom-out-95`: 150ms `ease`, no fade, slide cancelled (packages/ui/src/components/shadcn/ui/dialog.tsx@86c813ec:65-74) | Dialog | FileListDialog and LicenseActivationDialog are Dialog-like | no cheap equivalent: a scaled bitmap of the dialog would be painted every frame. Departure (gap), handled in DC-M3 | S |
| `fade-in-overlay-bg` / `fade-out-overlay-bg`: 300ms, opacity 0↔0.75 (packages/config/css/animations.css@86c813ec:24-27, 128-144) | legacy SidePanel backdrop (packages/ui/src/components/SidePanel/SidePanel.tsx@86c813ec:149) | none: FluentDialogs draw no scrim over Excel, only the DWM shadow. Any scrim is §4 DC-C4's decision | none | S |
| `dropdown-content-show`/`-hide`: 100ms overlay curve; `dropdownFadeIn`/`-Out`: 0.1s ease-out (packages/config/css/animations.css@86c813ec:16-19, 47-50) | unused (flagged "may be unused") | none | none | S |
| `slide-down`/`-up`, `slide-down-normal`/`-up-normal`: 300ms on cubic-bezier(0.87, 0, 0.13, 1), height and opacity (packages/config/css/animations.css@86c813ec:29-33, 146-188) | unused | none | none | S |
| `panel-slide-*`: in 200ms, out 250ms, cubic-bezier(0.87, 0, 0.13, 1), translateX ±100% and opacity; the names are inverted (packages/config/css/animations.css@86c813ec:35-42, 190-232) | SidePanel (packages/ui/src/components/SidePanel/SidePanel.tsx@86c813ec:57-68) | none: the task pane is Office's (P, §3.9) | at 64 fps this curve covers 42% of the distance in one frame (frames 6→7 at 200ms: 0.31→0.74) | S |
| Sheet slide, `duration-300` both ways, overlay `transition-all duration-100`; sheets come from the right (packages/ui/src/components/shadcn/ui/sheet.tsx@86c813ec:51-76; apps/design-system/content/docs/ui-patterns/modality.mdx@86c813ec:67) | Sheet | none: task pane (P) | none | S |
| `accordion-down`/`-up`: 0.15s CSS ease-out, height between 0 and the measured content height; guarded by `motion-reduce:animate-none` (packages/config/css/animations.css@86c813ec:55-56, 264-280; packages/ui/src/components/shadcn/ui/accordion.tsx@86c813ec:67-69) | Accordion | none today | Height steps on a child panel from a measured height, one layout per frame | S |
| `collapsible-down`/`-up`: 0.1s CSS ease-out, opt-in (packages/config/css/animations.css@86c813ec:58-59; apps/design-system/content/docs/components/collapsible.mdx@86c813ec:43-48) | CollapsibleCardSection and 7 Studio sites | FileListDialog's box (DC-M8) | window-height steps, rejected in DC-M8 | S |
| Disclosure chevron: rotate 180° or 90° with `transition-transform duration-200` on the default curve (packages/ui/src/components/shadcn/ui/accordion.tsx@86c813ec:34, 47; packages/ui/src/components/TreeView/TreeView.tsx@86c813ec:236-237) | Accordion, TreeView, collapsible-alert, CollapsibleCardSection | FileListDialog's chevron; the HTML inspector's `.section-toggle` (DC-M8) | rotate the glyph about its centre over 13 frames | S |
| `line-loading` / `line-loading-slower`: 1.8s / 2.3s, CSS `ease`; margin −10%→100%→−10%, width 80↔240 px (packages/config/css/animations.css@86c813ec:44-45, 234-253) | LoadingLine, slower (packages/ui/src/components/LoadingLine/LoadingLine.tsx@86c813ec:3-17) | waits with no percentage, an option in DC-M6 | 1 px track with a highlight painted per frame | S |
| `flash-code` / `flash-code-slow`: 1s / 2s forwards, rgba(63, 207, 142, 0.1) → transparent (packages/config/css/animations.css@86c813ec:52-53, 255-262) | unused in the sparse checkout | none: tinting written cells would mean timed COM formatting writes on cells Excel owns (P) | none | S |
| `shimmer` text utility on `tw-shimmer`: 2s linear infinite, text fill fades back in 0.5s ease, guarded for reduced motion (packages/config/css/utilities.css@86c813ec:96-182) | unused (its comment: meant to draw attention) | none | none | S |
| `animate-spin` on lucide `Loader2`: 1s per turn, linear (§3.1); 14 / 16 / 20 / 28 px, tinted per variant (packages/ui/src/components/Button/Button.tsx@86c813ec:124-170; packages/ui/src/components/Loading/Loading.tsx@86c813ec:27-30) | Button loading, the Loading wrapper, SonnerProgress, TreeView, Chart | loading in dialogs and panes (DC-M6) | rotate the arc 5.625° per 15.6 ms frame (11.25° at 31 ms), repainting only the icon box | S |
| Skeleton = `animate-pulse rounded-md bg-muted`, pulse 2s (§3.1) (packages/ui/src/components/shadcn/ui/skeleton.tsx@86c813ec:3-5) | Skeleton; SidebarMenuSkeleton | an option in DC-M6 | blend the fill toward 50% and back | S |
| ShimmeringLoader: `shimmer 2s infinite linear`, background-position −1000 px → 1000 px over a 1000 px gradient, bars 150ms apart (packages/ui-patterns/src/ShimmeringLoader/index.css@86c813ec:1-31; packages/ui-patterns/src/ShimmeringLoader/index.tsx@86c813ec:11-26). The docs prescribe ShimmeringLoader for loading states inside cards (apps/design-system/content/docs/ui-patterns/connect-interstitials.mdx@86c813ec:246-248) | Studio's main placeholder (218 non-test files in apps/studio/components) | an option in DC-M6 | a translated gradient brush moving 15.6 px per frame | S |
| LogoLoader `dash`: 1.15s cubic-bezier(0.39, 0.29, 0.5, 0.59), stroke-dashoffset 52→280 (packages/ui/src/components/LogoLoader/loading-anim.module.css@86c813ec:1-13) | Studio's cold-load shell | none: it draws Supabase's mark, and Xadd-in's cold start is the Ribbon (P) | none | S |
| Progress: 4 px track, indicator moved by translateX under `transition-all` (150ms default), determinate only; SonnerProgress = spinner + % + bar (packages/ui/src/components/shadcn/ui/progress.tsx@86c813ec:8-23; packages/ui/src/components/shadcn/ui/sonner-progress.tsx@86c813ec:5-46) | uploads, `toast.loading` | the Excel status bar and Ribbon text bars (P); the HTML inspector's `.progress-bar .fill` (DC-M10) | none on P surfaces | S |
| Select, DropdownMenu, ContextMenu: `animate-in fade-in-0 zoom-in-95` plus a 2-unit slide from the trigger side; exit is fade and zoom (150ms `ease`) (packages/ui/src/components/shadcn/ui/select.tsx@86c813ec:110-112; packages/ui/src/components/shadcn/ui/dropdown-menu.tsx@86c813ec:70, 87) | menus | none: Xadd-in's menus are native (ComboBox, ToolStripDropDown, Ribbon menus) → P | none | S |
| Popover (enter-only 2-unit slide), Tooltip (enter-only `fade-in-50` + 1-unit slide), HoverCard (`zoom-in-[99%]`), Menubar (packages/ui/src/components/shadcn/ui/popover.tsx@86c813ec:47-51; packages/ui/src/components/shadcn/ui/tooltip.tsx@86c813ec:35; packages/ui/src/components/shadcn/ui/hover-card.tsx@86c813ec:12-29) | popups | none: the one tooltip is a native WinForms ToolTip (Xadd-in/mbiXaddin/Infrastructure/UI/LicenseActivationDialog.cs:208-209) → P | none | S |
| NavigationMenu, CommandMenu, Drawer (vaul), Sidebar collapse (100ms linear), SkipToContent (200ms ease-out), Carousel (packages/ui/src/components/shadcn/ui/navigation-menu.tsx@86c813ec:71-110; packages/ui-patterns/src/CommandMenu/api/CommandMenu.tsx@86c813ec:268-282) | navigation | none: the Ribbon is Xadd-in's navigation (P) | none | S |
| Sonner toasts: library motion (not in the checkout); `SONNER_DEFAULT_DURATION = 4000` (packages/ui/src/components/shadcn/ui/sonner.tsx@86c813ec:9) | toasts | no toast surface; the lifetime informs the status-bar completion hold (DC-M9) | none | S |
| Button: `transition-colors duration-200 ease-out`, no press motion (packages/ui/src/components/Button/Button.tsx@86c813ec:14-26) | every Button | FluentButton hover and press (DC-M7) | blend fill and border over 13 frames | S |
| Inputs and Select trigger: `transition-colors duration-200`; Checkbox 150ms ease-in-out; Switch thumb `transition-transform`, travel 12 / 14 / 19 px (packages/ui/src/components/shadcn/ui/input.tsx@86c813ec:15; packages/ui/src/components/shadcn/ui/checkbox.tsx@86c813ec:21; packages/ui/src/components/shadcn/ui/switch.tsx@86c813ec:26-35) | form atoms | none: Xadd-in's text boxes, combos and check boxes are native (P), and it has no switch | none | S |
| Rows and menu items use `transition-colors` (150ms default); TableRow and Select items switch instantly (packages/ui/src/components/shadcn/ui/table.tsx@86c813ec:56; packages/ui/src/components/shadcn/ui/select.tsx@86c813ec:159) | lists, tables | Log Viewer rows, the licence plan list: instant today, matching TableRow | keep instant | S |
| Hover reveal `opacity-0` → `group-hover:opacity-100`; close icons rest at 20% or 70% (packages/ui/src/components/shadcn/ui/dialog.tsx@86c813ec:117, 200; packages/ui/src/components/shadcn/ui/sheet.tsx@86c813ec:184) | close and copy buttons | FluentDialog's close X; CopyIconButton (DC-M7) | alpha-blended repaint over 10 frames | S |
| FormMessage: framer 0.15s easeInOut, y −5 px, height 0↔auto, no reduced-motion check (packages/ui/src/components/shadcn/ui/form.tsx@86c813ec:151-180) | field errors | none: Xadd-in has no inline field errors today | none | S |
| Focus indicator: never animated (apps/design-system/content/docs/accessibility.mdx@86c813ec:78; packages/ui/src/components/radio-group-stacked.tsx@86c813ec:56-57) | every control | FluentButton's rings draw at once (Xadd-in/mbiXaddin/Infrastructure/UI/FluentButton.cs:97-112); keep | instant, by rule | S |
| Studio-only motion: `badge-shimmer`, `badge-pulse`, `chevron-up`, `sway` (apps/studio/styles/globals.css@86c813ec:48-53, 71-138); springs (apps/studio/components/ui/BannerStack/BannerStack.tsx@86c813ec:6-9); Recharts at 300 / 375ms; dnd-kit; DotPing 1.5s; LoadingDots; the streaming caret; the EndpointRow marquee; AnimatedCounter 2.5s; Stripe `fade`; reactflow `dash` | Studio app code, not the design-system packages | none: no matching surface | none | S |

### 3.6 Loading motion

| Rule | Content and source | Cls |
|---|---|---|
| Pattern by wait | A submit uses Button's `loading`: disabled, with a spinner and a label that names the action, such as "Creating table..." (packages/ui/src/components/Button/Button.tsx@86c813ec:150-170; apps/design-system/content/docs/copywriting.mdx@86c813ec:174-191). Placeholders inside cards use ShimmeringLoader (apps/design-system/content/docs/ui-patterns/connect-interstitials.mdx@86c813ec:246-248). Progress is determinate only (packages/ui/src/components/shadcn/ui/progress.tsx@86c813ec:8-23) | S |
| Placeholder shape | Size placeholders to what they replace; the docs ask for layout shift and button placement to be planned during and after the change (apps/design-system/content/docs/ui-patterns/empty-states.mdx@86c813ec:35, 39; apps/design-system/content/docs/fragments/inner-side-menu.mdx@86c813ec:60-64) | S |
| Long loops | Moving content that starts automatically, lasts more than five seconds and sits beside other content needs a way to pause, stop or hide it. A preload animation is exempt only when no one can interact during that phase (Note 4). The licence picker's wait can pass 5 s (retry backoff of about 2 s, then about 4 s: Xadd-in/mbiXaddin/Infrastructure/UI/LicenseActivationDialog.cs:55-63) and sits beside working controls, so a loop there must stop by 5 s (W3C, Understanding SC 2.2.2 Pause, Stop, Hide) | G |
| Reduced motion in loaders | Supabase's loaders ignore it (packages/ui-patterns/src/ShimmeringLoader/index.css@86c813ec:3; packages/ui/src/components/LoadingLine/LoadingLine.tsx@86c813ec:11). Studio stops spinners with `motion-reduce:animate-none` (apps/studio/components/ui/AIAssistantPanel/NotebookRunRenderer.tsx@86c813ec:92) | S |
| Determinate text bars | `[■■■■□□□□□□] 40%`: ten segments of 10%, one renderer, on the Ribbon label (first run) and the Excel status bar (Xadd-in/mbiXaddin/Core/UI/RibbonButtonView.cs:102-128, 741-759). Office and Excel draw both; the text carries Supabase's determinate meaning and cannot animate | P |
| Xadd-in today | No animated loader in WinForms. In Data Explorer, a static "●  Loading..." label replaces the grid (Xadd-in/mbiXaddin/UI/TaskPane/Views/DataExplorerPanel.cs:123-131, 387-396); that pane is reachable only in developer builds (Xadd-in/mbiXaddin/mbiXRibbon.cs:116-125). The licence picker shows static "Loading plans…" text (Xadd-in/mbiXaddin/Infrastructure/UI/LicenseActivationDialog.cs:386-397). Departure (owner preference, none recorded yet): DC-M6 | S |

### 3.7 Reduced motion

| Statement | Source | Cls |
|---|---|---|
| The packages honour `prefers-reduced-motion` in seven places: the text shimmer; Accordion's chevron, content transition and height animation; and three in the Select26 banner (an arrow nudge, the promotion cells, and the JavaScript loop's gate) | packages/config/css/utilities.css@86c813ec:176-182; packages/ui/src/components/shadcn/ui/accordion.tsx@86c813ec:48, 67, 69; packages/ui-patterns/src/Banners/Select26Banner.tsx@86c813ec:44; packages/ui-patterns/src/Banners/Select26Promotion.module.css@86c813ec:80-84; packages/ui-patterns/src/Banners/Select26Promotion.tsx@86c813ec:151-156 | S |
| No overlay checks it, from Dialog to CommandMenu, and neither do the loaders or framer-motion in the packages | packages/ui/src/components/shadcn/ui/dialog.tsx@86c813ec:56-71; packages/ui/src/components/shadcn/ui/alert-dialog.tsx@86c813ec:113-125; packages/ui-patterns/src/ShimmeringLoader/index.css@86c813ec:3; packages/ui/src/components/shadcn/ui/form.tsx@86c813ec:159-178 | S |
| The docs never mention reduced motion | apps/design-system/content/docs/accessibility.mdx@86c813ec:1-170 (grep over apps/design-system/content/docs) | S |
| Studio's app code guards more widely: framer's `useReducedMotion` → duration 0, `motion-reduce:animate-none` on spinners, `motion-safe:*`, JavaScript gates | apps/studio/components/ui/BannerStack/BannerStack.tsx@86c813ec:14, 24; apps/studio/components/ui/AIAssistantPanel/NotebookRunRenderer.tsx@86c813ec:92; apps/studio/components/interfaces/ProjectHome/ServerLightGrid.tsx@86c813ec:56 | S |
| Windows' switch, `SPI_GETCLIENTAREAANIMATION` (0x1042), reports whether client-area animations are on; the setter, `SPI_SETCLIENTAREAANIMATION` (0x1043), governs animations and other transient effects in the client area. The page ties the switch to flashing, blinking, flickering and moving content, which can trigger seizures. Windows XP/2000 and Server 2003 do not support it. On this machine the call succeeds and returns TRUE | Microsoft Learn, SystemParametersInfoW | G |
| Chrome reads the same switch. It sets `prefers_reduced_motion_ = !win_anim_enabled` from `SPI_GETCLIENTAREAANIMATION`; its comment says the value is re-read when `WM_SETTINGCHANGE` arrives; and if the call fails it keeps rich animation on except in a remote session (`!base::win::IsCurrentSessionRemote()`). The result reaches the page as `prefers_reduced_motion`. So in Chrome on Windows, the media query that Supabase's guards and ScrapeX's block read is this switch | chromium/src ui/gfx/animation/animation_win.cc:19-32 (`ShouldRenderRichAnimationImpl`), :40-50 (`UpdatePrefersReducedMotion`); content/browser/web_contents/web_contents_impl.cc:4096 (main, read 2026-11-29; line numbers drift on main) | G |
| The user's toggle: Windows 10 "Settings > Ease of Access > Display > Show animations in Windows"; Windows 11 "Settings > Accessibility > Visual Effects > Animation Effects". MDN names these as what makes `prefers-reduced-motion` match; with Chromium's mapping above, they are the toggles for `SPI_GETCLIENTAREAANIMATION` | MDN, `prefers-reduced-motion` (User preferences) | G |
| WCAG 2.2 SC 2.3.3 (AAA): motion animation triggered by an interaction must be possible to turn off unless it is essential. Under the glossary, changes of colour, blur or opacity that keep an element's size, shape and position are not motion animation | W3C, WCAG 2.2 and Understanding SC 2.3.3 Animation from Interactions | G |
| ScrapeX, the sibling product, cuts every animation and transition to 0.01ms with one iteration under the media query. It records what Supabase leaves unguarded as a gap sourced to WCAG 2.3.3 (#701) | ScrapeX/design/components.css:1299-1307; ScrapeX/docs/DESIGN-SYSTEM-SOURCES.md:216; ScrapeX/docs/DESIGN-SYSTEM.md:90-91 | G |
| Excel's `Application.EnableAnimations` is deprecated, and Microsoft marks it as not for use in code, so it is no signal | Microsoft Learn, Application.EnableAnimations property (Excel) | G |
| The HTML inspector runs in IE11 document mode (`X-UA-Compatible IE=edge`: Xadd-in/mbiXaddin/UI/TaskPane/EtlStyles.cs:439-440). It plays CSS transitions but cannot read `prefers-reduced-motion`, so the host must leave motion out of the page | caniuse-db@1.0.30001700: `css-transitions` IE 10–11 "y"; `prefers-reduced-motion` IE 11 "n" | G |

Proposed policy (DC-M2, option A): when the switch reads FALSE, every add-in motion jumps to its end state, and cues that do not move stay.

| Motion | Animations on | Animations off |
|---|---|---|
| Dialog entry (DC-M3) | `overlay-show`, 300ms | opaque, in its final place, at once |
| Outside-click buzz (DC-M5) | beep; three red flashes; shake of ±`DialogTheme.Scale(8)` px | beep; border held red for the same 240 ms; no movement, no flashing |
| Spinner, shimmer, pulse, line (DC-M6) | loop, stopped by 5 s beside working controls | static glyph or flat bar; the text stays |
| Colour blends (DC-M7) | 200ms Button blend | instant |
| Chevron turn (DC-M8) | 200ms | instant, as Accordion's chevron is under `motion-reduce:transition-none motion-reduce:duration-0` (packages/ui/src/components/shadcn/ui/accordion.tsx@86c813ec:48) |
| HTML inspector | CSS transitions | transitions left out of the generated CSS |
| Timed holds (DC-M9) | unchanged | unchanged: they are timing, not motion |
| Ribbon, task pane, native controls | Office and Windows | Office and Windows, under their own flags (§3.9) |

### 3.8 The motion Xadd-in already has

| Existing motion | Code | Values: nominal → measured | Supabase vocabulary | Cls | Departure, next step |
|---|---|---|---|---|---|
| Dialog fade-in | Xadd-in/mbiXaddin/Infrastructure/UI/FluentDialog.cs:52, 56, 102-111 | +0.14 opacity per tick at Interval 14, linear, entry only: 8 ticks, 112 ms → 125 to 133 ms; 28% opaque at 31 ms | AlertDialog's `overlay-show`: 300ms on the overlay curve, opacity plus a 2% drift; 51% opaque at 31 ms, 95% at 125 ms | S | owner preference (none recorded yet) → DC-M3 |
| Dialog close | Xadd-in/mbiXaddin/Infrastructure/UI/FluentDialog.cs:55, 68 | Escape or the X → `Close()`, instant | `overlay-hide`, 300ms | S | study-backed proposal to stay instant → DC-M4 |
| Buzz: beep | Xadd-in/mbiXaddin/Infrastructure/UI/FluentDialog.cs:219 | `SystemSounds.Beep` on trigger | none. AlertDialog ignores outside clicks (apps/design-system/content/docs/components/alert-dialog.mdx@86c813ec:96-100); Dialog closes on them (apps/design-system/content/docs/components/dialog.mdx@86c813ec:15). In Windows, a click on a disabled window makes `DefWindowProc` call `MessageBeep` (Microsoft Learn, WM_SETCURSOR: HTERROR) | G | a possible double beep (§3.12) |
| Buzz: border flash | Xadd-in/mbiXaddin/Infrastructure/UI/FluentDialog.cs:228-229 | #E62828 on steps 2, 4 and 6: three flashes in about 250 ms | none | G | WCAG 2.3.1 passes on area: a 1.5 px border covers at most 2.05% of a 341 × 256 px block, against a 25% limit (W3C, Understanding SC 2.3.1), and #E62828 is no "saturated red" (R/(R+G+B) = 0.74 < 0.8). On count alone, clicks that keep arriving chain four ≈251 ms buzzes a second: up to twelve flashes. On an Error ModernDialog the resting border is already AccentError #DA3232, so the flash is #DA3232 → #E62828: 1.05:1, ΔE76 9.4, close to invisible; on the grey #D8D8D8 border it is 3.14:1 (Xadd-in/mbiXaddin/Infrastructure/UI/ModernDialog.cs:91-92; Xadd-in/mbiXaddin/Infrastructure/UI/DialogTheme.cs:53, 119) → DC-M5 |
| Buzz: shake | Xadd-in/mbiXaddin/Infrastructure/UI/FluentDialog.cs:213-242, 268-322 | ±8 px, unscaled, on steps 1–6; Interval 30 × 8 steps: 240 ms → 251 to 255 ms. A low-level mouse hook or `WM_NCACTIVATE` triggers it. FileListDialog and the open plan list suppress it (Xadd-in/mbiXaddin/Infrastructure/UI/FileListDialog.cs:90; Xadd-in/mbiXaddin/Infrastructure/UI/LicenseActivationDialog.cs:343-344) | none: the checkout has no shake or wiggle keyframes | N | DC-M5. After a drag mid-shake it snaps back to its starting Left |
| Copy confirmation | Xadd-in/mbiXaddin/Infrastructure/UI/LicenseActivationDialog.cs:659-666 | check icon for 1200 ms, swapped at once | TextConfirmModal, a dialog: Copy → Check icon in `text-brand` beside the copied string for 2000 ms, swapped at once (packages/ui-patterns/src/Dialogs/TextConfirmModal.tsx@86c813ec:125-129, 188-190). CodeBlock: Check icon and "Copied" for 1000 ms (packages/ui-patterns/src/CodeBlock/CodeBlock.tsx@86c813ec:143-145, 279-282). SimpleCodeBlock: "Copy" → "Copied" label for 2000 ms (packages/ui-patterns/src/SimpleCodeBlock/SimpleCodeBlock.tsx@86c813ec:49-53, 103) | S | owner preference (none recorded yet) → DC-M9 |
| Status-bar completion | Xadd-in/mbiXaddin/Infrastructure/UI/StatusBarService.cs:335-344 | cleared after 3000 ms | toast lifetime 4000 ms (packages/ui/src/components/shadcn/ui/sonner.tsx@86c813ec:9); a toast confirms an operation whose surface has gone (apps/design-system/content/docs/components/sonner.mdx@86c813ec:61-64) | S | owner preference (none recorded yet) → DC-M9 |
| Windows message duration | — | `SPI_GETMESSAGEDURATION` (0x2016) is how long notifications should stay, a setting for users who need more time to read them. It returned 5 s on this machine on 2026-11-29 (Microsoft Learn, SystemParametersInfoW) | — | G | an input to DC-M9 |
| Status-bar render throttle | Xadd-in/mbiXaddin/Infrastructure/UI/StatusBarService.cs:61-62, 186-187 | at most one render per 50 ms, except forced renders at 0% and 100% | silent | N | DC-M9: keep it |
| Hover, press, focus | Xadd-in/mbiXaddin/Infrastructure/UI/FluentButton.cs:47-52; close X at Xadd-in/mbiXaddin/Infrastructure/UI/FluentDialog.cs:334-344; Xadd-in/mbiXaddin/Infrastructure/UI/LicenseActivationDialog.cs:656-657 | instant repaint | Button's `transition-colors duration-200 ease-out`; close icons fade by opacity; focus never animated | S | owner preference (none recorded yet) → DC-M7 |
| FileListDialog collapse | Xadd-in/mbiXaddin/Infrastructure/UI/FileListDialog.cs:166-195, 221-264 | ClientSize changes at once; the chevron flips between down and right | a bare Collapsible may change instantly (apps/design-system/content/docs/components/collapsible.mdx@86c813ec:43-48); the chevron turns over 200ms | S | the chevron departs → DC-M8 |
| Loading labels | Xadd-in/mbiXaddin/UI/TaskPane/Views/DataExplorerPanel.cs:123-131, 387-396; Xadd-in/mbiXaddin/Infrastructure/UI/LicenseActivationDialog.cs:386-397 | static text | `Loader2` with `animate-spin`; ShimmeringLoader | S | → DC-M6 |
| Task-pane view swap | Xadd-in/mbiXaddin/UI/TaskPane/HostControl.cs:74-95 | instant, under SuspendLayout | TabsContent has no motion (packages/ui/src/components/shadcn/ui/tabs.tsx@86c813ec:42) | S | none |
| HTML inspector | Xadd-in/mbiXaddin/UI/TaskPane/EtlStyles.cs:83, 120-127, 312 | chevron `transform 0.15s ease`; fill `width 0.3s ease`; card hover shadow instant | chevron 200ms on cubic-bezier(0.4, 0, 0.2, 1) (packages/ui/src/components/shadcn/ui/accordion.tsx@86c813ec:47); Progress `transition-all`, 150ms on the same curve | S | → DC-M10; developer builds only (Xadd-in/mbiXaddin/mbiXRibbon.cs:116-125) |

The first-run reduced Ribbon (Xadd-in/mbiXaddin/mbiXRibbon.cs:307-388) is Ribbon behaviour: see §3.9 and DC-M11.

### 3.9 Motion the platform owns

| Surface | Who draws the motion | What Supabase still governs | Cls |
|---|---|---|---|
| The Ribbon, including the separate first-run setup group the owner asked for on 2026-11-29 (`grpFirstRunSetup`, labelled 'Setup': §5.13, §7 R7): shown in the first-run install phase, gone after it, instead of changing an existing group. Office redraws a group when its `Visible` or a label changes. The Ribbon has no animation, and today the reveal re-flows the tab in one step (Xadd-in/mbiXaddin/mbiXRibbon.cs:307-388; 30 s backstop: Xadd-in/mbiXaddin/Core/UI/BootPresentation.cs:38) | Office | The words (§6), and determinate progress (packages/ui/src/components/shadcn/ui/progress.tsx@86c813ec:8-23). No spinner by cycling icons: every frame would be a Ribbon property write over COM (Xadd-in/mbiXaddin/UI/Commands/RibbonButtonApplier.cs:49-110). A changing number stays width-steady in Supabase (AnimatedCounter pads with zeros under `tabular-nums`; SonnerProgress sets its percent in mono: packages/ui/src/components/AnimatedCounter/AnimatedCounter.tsx@86c813ec:85-116, 135; packages/ui/src/components/shadcn/ui/sonner-progress.tsx@86c813ec:5-46), so the caption's "9%" → "10%" → "100%" should not re-flow the group; whether Office's Ribbon font has equal-width digits is untested (§3.12). How the group leaves is DC-M11; what it says after 7 s is DC-M12 | P |
| Custom task pane: show, hide, width (420 px, docked right: Xadd-in/mbiXaddin/UI/TaskPane/TaskPaneManager.cs:49-53) | Office | only the content inside the pane; no `panel-slide-*` or Sheet motion | P |
| Native controls: ComboBox slide-open (`SPI_GETCOMBOBOXANIMATION`), ToolTip fade or slide (`SPI_GETTOOLTIPANIMATION`, `SPI_GETTOOLTIPFADE`), menus (`SPI_GETMENUANIMATION`, `SPI_GETMENUFADE`, `SPI_GETSELECTIONFADE`), list smooth scrolling (`SPI_GETLISTBOXSMOOTHSCROLLING`). The licence plan list is a native ToolStripDropDown (Xadd-in/mbiXaddin/Infrastructure/UI/LicenseActivationDialog.cs:340-344) | Windows (Microsoft Learn, SystemParametersInfoW) | nothing: never redrawn to imitate Radix motion | P |
| Window transitions: DWM may animate top-level windows, and `DWMWA_TRANSITIONS_FORCEDISABLED` exists to stop it. The Log Viewer has standard chrome | Windows (Microsoft Learn, DWMWINDOWATTRIBUTE) | nothing. Whether DWM also animates the borderless FluentDialogs is unverified (§3.12) | P |
| Excel status bar | Excel | the words and how long they stay (DC-M9) | P |
| Worksheet output: Excel draws the cells, and writes run with `ScreenUpdating` off (Xadd-in/mbiXaddin/Infrastructure/Engines/WorksheetRenderer.cs:59-94) | Excel | nothing: no `flash-code` on cells | P |
| Classic MessageBox fallback, SaveFileDialog, and the caret in native text boxes | Windows | nothing. `caret-blink` (packages/ui/src/components/shadcn/ui/input-otp.tsx@86c813ec:50) has no use | P |

### 3.10 Tests the motion layer needs

Tests are non-negotiable for the owner (Xadd-in/mbiXaddin/GUIDE/[Guide] Claude.md:4). Every case is pure logic, so it fits the net8 UI.Tests project, which already links Core/UI's pure classes (Xadd-in/tests/UI.Tests/UI.Tests.csproj:24-51).

| Test | Proves |
|---|---|
| Each §3.2 curve returns the tabled values, ±0.001, at 10, 25, 50, 75 and 90% | the table and the code agree |
| A fake clock that jumps past the duration produces the end state in one frame | progress follows time, not ticks |
| With the switch FALSE, the end state is applied synchronously and no timer starts | the DC-M2 policy |
| Closing at 50% stops and releases the timer, and nothing is written afterwards (fade, buzz, spinner) | lifetime |
| Buzz: a second trigger is ignored while one runs; it ends at its starting Left; with animations off, Left never changes and the border stays steady | DC-M5 |
| A spinner beside working controls stops by 5 s | WCAG 2.2.2 |
| No FluentDialog sets RightToLeftLayout while fades use Opacity | the Form.Opacity limit |
| The frame interval stays ≤ 15 | the Interval 16 trap |
| For every dialog tone, the buzz's flash colour differs from the resting border by at least 3:1 | the flash is visible on Error dialogs too (DC-M5) |
| When the switch cannot be read, motion runs except in a remote session | the Chromium fallback (DC-M2) |
| A hover-out at 50% of a blend starts from the half-blended colour | interruption (§3.4) |

### 3.11 Decision candidates

Effort, risk and maintenance are relative: low, medium, high.

#### DC-M1 One motion runner, or a timer per feature?

| Option | Effort | Risk | Impact | Maintenance |
|---|---|---|---|---|
| **A. One shared, time-based runner** (recommended). One Forms timer at Interval 15 drives every motion; progress comes from elapsed time through the one curve evaluator; it reads the switch at start and stops on close, dispose and hide | medium: one class plus the §3.10 tests | low to medium: it runs on Excel's UI thread, so disposal must be tested | the fade, the buzz, every new motion | low: one place |
| B. Fix each timer where it is: a time-based fade at Interval 15, buzz unchanged | low | low | local | medium: two timers already repeat tick logic, and DC-M6 to DC-M8 would add more |
| C. No motion anywhere | low | low | every Supabase motion becomes a departure | low |

Why A: DRY (the fade and the buzz already duplicate timer code); explicit time-based progress against measured slip; one home for the switch check and for disposal (Xadd-in/mbiXaddin/GUIDE/[Guide] Claude.md:3, 59-60).
Before → after: today every late tick lengthens the licence dialog's fade (125 to 133 ms measured, 112 nominal). If the plan list lands mid-fade and its relayout holds the thread for 100 ms, the dialog stays part-transparent for those 100 ms and then still plays its remaining steps. With A, each tick draws the value for the time actually elapsed, so entry always ends at its duration.

#### DC-M2 Where does "reduced motion" come from?

| Option | Effort | Risk | Impact | Maintenance |
|---|---|---|---|---|
| **A. Read `SPI_GETCLIENTAREAANIMATION` when each motion starts, and once per cycle for a loop** (recommended). FALSE → end state at once. If the call fails, do what Chromium does: motion on, except in a remote session (`SystemInformation.TerminalServerSession`) | low | low | all add-in motion, under the §3.7 policy | low: nothing to subscribe |
| B. Read it once at startup and refresh on `WM_SETTINGCHANGE` | low to medium | medium: a static system-event handler leaks unless it is removed | the same | medium |
| C. Ignore the setting, as Supabase's overlays and loaders do | none | fails WCAG 2.3.3 (AAA); out of step with ScrapeX in Chrome | none | low |
| D. Excel's `Application.EnableAnimations` | low | a deprecated API | — | — |

Why A: it is explicit and cheap, there is nothing to unsubscribe, and it is the switch ScrapeX already obeys in Chrome.
Before → after: a user has turned off "Show animations in Windows" and clicks the sheet behind a ModernDialog. Today the window still jumps ±8 px three times and its border flashes. With A, the add-in beeps, the border turns red for 240 ms and nothing moves; ScrapeX, in Chrome on the same machine, is just as still.

#### DC-M3 Dialog entry

| Option | Effort | Risk | Impact | Maintenance |
|---|---|---|---|---|
| **A. `overlay-show` for every FluentDialog** (recommended): 300ms on cubic-bezier(0.16, 1, 0.3, 1), Opacity 0→1, and a whole-pixel drop of 2% of the height | low, once DC-M1 exists | low: the same Opacity mechanism as today | ModernDialog, FileListDialog, LicenseActivationDialog | low |
| B. `overlay-show` for ModernDialog (AlertDialog-like) plus an emulated `zoom-in-95` for the two Dialog-like ones | high: a scaled bitmap every frame | high | two dialogs | high |
| C. Opacity on the overlay curve, no drift. Departure (gap): on a 220 px dialog, under 0.5 px of the drift is left after 94 ms anyway | low | low | all | low |
| D. `AnimateWindow` with `AW_BLEND`, 200ms | low | medium: owner-drawn windows must answer `WM_PRINT` | all | medium |
| E. Keep the linear tick fade | none | low | a departure with no recorded reason | medium: tick-based |

Why A: it is a named Supabase animation, AlertDialog's, and Opacity plus Location can draw it; Dialog's `zoom-in-95` cannot be drawn cheaply (gap). It feels about as fast as today's fade: 95% opaque at 125 ms, where the current fade reaches full opacity at 125 to 133 ms. But more of it comes early: 51% at 31 ms, against 28%.
Before → after: take the warning that a protected workbook blocks an export. Today it fades in linearly, 14% per tick, where it stands. With A, it is half-visible within two frames and settles 4 px downward into place by about 94 ms (on a 220 px dialog). With the switch off, it appears at once.

#### DC-M4 Dialog exit

| Option | Effort | Risk | Impact | Maintenance |
|---|---|---|---|---|
| **A. No exit motion, as today** (recommended). Departure, study-backed: a modal dialog keeps Excel disabled until it closes (Xadd-in/mbiXaddin/Infrastructure/UI/FluentDialog.cs:12-14) | none | none | — | none |
| B. `overlay-hide`, 300ms, inside the modal loop | low to medium | medium: Escape pressed twice, programmatic close, Excel shutting down | Excel stays disabled for 300 ms after the click | medium |
| C. `overlay-hide` cut off at opacity ≤ 0.05 (frame 9, about 141 ms, when under 0.25 px of drift remains). Departure, study-backed | low to medium | medium | Excel stays disabled for about 141 ms | medium |
| D. A snapshot window fades out after the modal loop ends | high | medium to high: an extra click-through window | Excel is free at once | high |

Why A: during an exit inside the modal loop, a click on the sheet lands on a disabled window. Windows beeps (WM_SETCURSOR: HTERROR), the click is lost, and the add-in's own hook buzzes a dialog that is closing. Most of `overlay-hide` is invisible anyway: opacity is down to 5% by about 125 ms.
Before → after (B against A): the user clicks OK and immediately clicks cell B2. Under B, Excel stays disabled for 300 ms, Windows beeps, the click is lost and the closing dialog shakes. Under A, the dialog disappears, Excel is enabled in the same message, and B2 is selected.

#### DC-M5 The outside-click buzz

| Option | Effort | Risk | Impact | Maintenance |
|---|---|---|---|---|
| **A. Keep the beep and the flash; shake only when animations are on, scaled as ±`DialogTheme.Scale(8)` px; with animations off, hold the border red for 240 ms. Also: a flash colour at least 3:1 from the resting border (on Error dialogs today it is 1.05:1), the buzz on the shared time-based runner and disposed with the dialog** (recommended) | low | low | every FluentDialog except FileListDialog | low |
| B. Keep it as it is | none | fails WCAG 2.3.3 (AAA); ignores the switch; the offset stays unscaled | — | low |
| C. Supabase-literal: no feedback, as AlertDialog gives none, and remove the hook. Windows' own beep remains | low | medium: users lose the visual cue | removes a global low-level mouse hook that sees every mouse event while a dialog is open (Xadd-in/mbiXaddin/Infrastructure/UI/FluentDialog.cs:268-312) | low |
| D. Beep and flash, never a shake | low | low | — | low |

Why A: no Supabase or Windows source covers the shake (N). But the owner built it deliberately, and the audit files the buzz as accessibility feedback (Xadd-in/docs/design-system/MBIXADDIN_GLOBAL_MAPPING.md:299). A keeps the shake where it harms no one, scales it with the dialog, makes the flashing follow the switch too, and makes the flash visible on the one tone where it now vanishes. Windows' own flash rate, for comparison, is the caret blink rate when no rate is given (Microsoft Learn, FLASHWINFO: `dwTimeout`). Left for the owner inside this decision: the Alt-Tab trigger (`WM_NCACTIVATE` with wParam 0, Xadd-in/mbiXaddin/Infrastructure/UI/FluentDialog.cs:314-322) also beeps when the user leaves Excel on purpose for another program.
Before → after: at 200% scaling with animations off, the user clicks the sheet behind the licence dialog. Today the dialog jumps 8 px six times (half as far, relative to the dialog, as at 100%) and flashes red three times. With A it beeps and its border stays red for 240 ms. With animations on, it shakes 16 px in the same rhythm.

#### DC-M6 A loading indicator for waits

| Option | Effort | Risk | Impact | Maintenance |
|---|---|---|---|---|
| **A. A `Loader2`-style spinner** (recommended): 14 px, one turn a second, linear, before the existing text. It is removed by 5 s beside working controls, and static when animations are off | low to medium | low | the licence picker; Data Explorer (developer builds) | low |
| B. A ShimmeringLoader bar in the picker, with a 2s sweep | medium | medium: the "Loading plans…" text has to move or go, and the bar repaints the picker's width every frame | the same | medium |
| C. Keep the static text | none | a wait over 5 s looks like a hang | — | none |

Why A: Supabase pairs a spinner with a label for work in progress (packages/ui/src/components/Button/Button.tsx@86c813ec:150-170). The repaint is a 14 px box. The 5 s stop meets SC 2.2.2, because Note 4's exemption needs a wait during which nothing can be done.
Before → after: when plans.json answers slowly (503, then retries), the picker says "Loading plans…" for up to about 6 s, which reads like a hang. With A, a 14 px spinner turns once a second beside the text; at 5 s it goes and the text stays; when the plans land, the picker fills.

#### DC-M7 Colour blends on owner-drawn controls

| Option | Effort | Risk | Impact | Maintenance |
|---|---|---|---|---|
| **A. Blend FluentButton's hover in and out like Button** (`transition-colors duration-200 ease-out`, 13 frames), **and fade the close X and copy icon by opacity** (150ms default) (recommended). Rows stay instant, as TableRow does; focus rings never animate. The pressed colour switches at once: Supabase's Button has no pressed look to time (N), and a press must never lag the click; nothing moves on press either (ScrapeX's 1 px press is its own departure: ScrapeX/design/components.css:536-541). FluentButton gains `OptimizedDoubleBuffer` first (§3.4) | low to medium, once DC-M1 exists | low: an 84 × 28 px repaint for at most 13 frames per change | dialogs | low to medium |
| B. Keep every hover instant. Departure: no reason recorded | none | none | — | none |
| C. Blend every owner-drawn hover, rows included | medium to high | medium: lists repaint every frame | Log Viewer, plan list | medium |

Why A: Button's blend is Supabase's most common transition, and A stops where Supabase stops: at TableRow and at the focus ring.
Before → after: the pointer crosses [Send] and [Cancel] in the licence dialog. Today each fill snaps from Surface to the hover grey. With A, it is 25% of the way there after one frame and 75% after five (about 78 ms), and the keyboard focus ring still appears at once.

#### DC-M8 Disclosure in FileListDialog and the inspector

| Option | Effort | Risk | Impact | Maintenance |
|---|---|---|---|---|
| **A. Turn the chevron 90° over 200ms on cubic-bezier(0.4, 0, 0.2, 1); keep the resize instant, as a bare Collapsible may be; put the inspector's `.section-toggle` on the same 200ms curve** (recommended) | low | low | FileListDialog; HTML inspector | low |
| B. Also animate the height with `collapsible-down`/`-up` (100ms CSS ease-out: 7 frames of ClientSize steps) | medium | medium to high: the window, the OK button and the signature band re-lay out and recompose every frame | FileListDialog | medium |
| C. Keep both instant | none | none | the chevron departs, with no reason recorded | none |

Why A: the chevron turn is Supabase's disclosure idiom (Accordion, TreeView, collapsible-alert) and is cheap to draw, while B would resize a top-level window every frame.
Before → after: the user clicks "12 files" to collapse the list. Today the chevron jumps from down to right in the frame that resizes the dialog. With A the resize is unchanged and the chevron turns over 200ms, which shows the eye which control caused the change.

#### DC-M9 Timed holds and cadences

| Option | Effort | Risk | Impact | Maintenance |
|---|---|---|---|---|
| **A. Copy confirmation 2000 ms, as TextConfirmModal's Copy → Check swap inside a dialog; status-bar completion = the larger of 4000 ms and `SPI_GETMESSAGEDURATION` (5 s on this machine); the 50 ms render throttle stays (Supabase is silent)** (recommended) | low | low | two constants and one system read | low |
| B. Copy confirmation 1000 ms, as CodeBlock's icon-plus-"Copied" swap; completion a flat 4000 ms | low | low | two constants | low |
| C. Keep 1200 / 3000 / 50 | none | none | departures with no recorded reason | none |

Why A: TextConfirmModal is the same idiom in the same place: an icon-only copy button beside the value, inside a modal, swapping at once to a check in the brand colour (packages/ui-patterns/src/Dialogs/TextConfirmModal.tsx@86c813ec:188-190), as CopyIconButton swaps to a check in AccentPrimary (Xadd-in/mbiXaddin/Infrastructure/UI/LicenseActivationDialog.cs:659-666, 684-691). CodeBlock adds the word "Copied" (a words question: §6.2 and DC-W2) and sits in page content. The completion line is toast-like feedback for an operation whose surface has gone; Windows' message duration exists for readers who need longer.
Before → after: the user copies the Device ID and switches to the email they are pasting it into; looking back after 1.5 s, today's check is already gone and the copy is in doubt. With A it is still there. And "Export complete" clears from the Excel status bar after 3 s, so a user who set Windows to keep notifications for 30 s still loses it at 3 s; with A it stays 5 s by default, and 30 s for that user.

#### DC-M10 One motion vocabulary

| Option | Effort | Risk | Impact | Maintenance |
|---|---|---|---|---|
| **A. A Supabase-named subset, with values from the pin, shared with ScrapeX where ScrapeX has them** (recommended): the overlay curve, Tailwind's `ease-out` and default curve; 100, 150, 200 and 300 ms; loops of 1 s (spin), 2 s (ShimmeringLoader, pulse) and 2.3 s (`line-loading-slower`). ScrapeX has no 300ms token (ScrapeX/design/tokens.css:459-472), so the gap goes back to ScrapeX. The inspector's 0.15s and 0.3s `ease` become these values. Naming is section 7's | low to medium | low | every motion in this part | low |
| B. Mirror ScrapeX's tokens exactly: 100, 150, 200 and 250 ms; two Supabase curves; `ease-out`; `ease-in-out` | low | low | `overlay-show` would run at 250ms, a departure | low |
| C. Port all 26 Supabase tokens | medium | low | 12 of them are unused at the pin | medium to high |

Why A: one source of truth (the owner's DRY rule), Supabase's names and values, and parity with ScrapeX's guarded tokens (ScrapeX/tests/test_every_duration_and_curve_is_a_token.py).
Before → after: today, changing how fast things move means editing the fade (14 ms × 0.14), the buzz (30 ms × 8) and the inspector's CSS (0.15s, 0.3s) one by one. With A, each reads one table, and the FileListDialog and inspector chevrons share 200ms.

#### DC-M11 How the first-run setup group leaves

On 2026-11-29 the owner asked for a separate setup group (`grpFirstRunSetup`, labelled 'Setup') that shows in the first-run install phase and then disappears. When it leaves is §4 DC-C11 with §5 DC-P6, merged in §9; this candidate holds the motion question: how it leaves.

| Option | Effort | Risk | Impact | Maintenance |
|---|---|---|---|---|
| **A. Swap in one Ribbon update** (recommended): hide the setup group and show the rest together, with no hold, when its exit rule fires (on success; on a failure, offline or at the 30 s backstop the rest returns and the group stays, as DC-P6 A refines) | low | low | one re-flow | low |
| B. Hold "complete" with a full bar for 2000 ms, as Supabase's upload example holds its success toast (apps/design-system/registry/default/example/sonner-upload.tsx@86c813ec:72-73), then swap in one update | low | low | the full Ribbon arrives 2 s later | low |
| C. Reveal the Ribbon at once and hide the setup group 2 s later | low | medium: a second re-flow moves buttons under the pointer | two re-flows | low |

Why A: Supabase's guidance is to avoid layout shift (apps/design-system/content/docs/ui-patterns/empty-states.mdx@86c813ec:35; apps/design-system/content/docs/components/table.mdx@86c813ec:57). The existing design already treats the bar reaching 100% and the full Ribbon returning as one event (Xadd-in/mbiXaddin/Core/UI/RibbonButtonView.cs:741-759).
Before → after (C against A): under C, the user reaches for "BOQ" the moment the Ribbon returns, and 2 s later the setup group vanishes; if it sat to the left of BOQ, or if Office re-sizes the remaining groups when it goes (to verify), "BOQ" moves under the pointer. Under A there is one re-flow, and nothing moves after it. On the slow path the group leaves later, after the rest has returned; §4 DC-C11 places it last on the tab so that this exit moves no group to its left.

#### DC-M12 What the setup group says after 7 s

The first run takes 5 to 15 s on a healthy machine and 15 to 40 s on a slow one (Xadd-in/mbiXaddin/Core/UI/BootPresentation.cs:7-10), and the owner's separate group has room for a second line. Studio's cold-load shell shows only its loader for 7 s, then reveals help text with `studio-shell-help-reveal 0.3s ease-out 7s forwards` (apps/studio/components/interfaces/App/ShellFallback.tsx@86c813ec:15-25; apps/studio/styles/globals.css@86c813ec:421-431). The 30 s backstop (Xadd-in/mbiXaddin/Core/UI/BootPresentation.cs:38) has no Supabase counterpart (N).

| Option | Effort | Risk | Impact | Maintenance |
|---|---|---|---|---|
| **A. At 7 s with no terminal icon state, add one line to the setup group (a Ribbon label, its words from §6), with no fade, since a Ribbon label cannot fade; keep the 30 s backstop** (recommended) | low: one UI-thread timer, stopped and disposed at the reveal | low: one Ribbon write, once | slow first runs only | low |
| B. The percent caption only, as today | none | low | a 20 to 40 s wait under one caption | none |
| C. An animated caption, such as cycling dots after Studio's LoadingDots | low | medium: every frame is a Ribbon label write over COM that may re-flow the group; LoadingDots is Studio app code, not the design system (apps/studio/components/interfaces/Integrations/CronJobs/CreateCronJobSheet/CronJobScheduleSection.tsx@86c813ec:198-239) | all first runs | medium |

Why A: the 7 s wait is Supabase's own answer to a slow cold start, and it costs one write; the bar stays the only progress.
Before → after: behind a slow proxy, the one button reads "Setting Up mbiX... [■□□□□□□□□□] 10%" for 20 s and nothing else. With A, a second line appears at 7 s saying why a first start can take longer, the bar keeps counting, and at 30 s the full Ribbon returns regardless.

### 3.12 Unresolved

- Excel itself was not measured. The timer figures come from a PowerShell host, and Excel's process may raise the timer resolution and change the tick. No dialog's per-frame paint cost has been measured either.
- Whether DWM also animates the borderless FluentDialogs on Windows 11, which would double the fade (`DWMWA_TRANSITIONS_FORCEDISABLED` exists). Also whether the rounded corners and shadow survive while the form is layered (Opacity below 1). Both need observing on the target machines.
- Whether WinForms drops the layered style, and repaints, when Opacity returns to 1.0. The .NET Framework reference source could not be fetched.
- Whether an outside click beeps twice: once from Windows' `MessageBeep` for the disabled window, once from the buzz's `SystemSounds.Beep`.
- Which Windows Settings toggle sets `SPI_GETCLIENTAREAANIMATION` is settled only by inference: Microsoft's SPI page names no toggle; MDN names "Show animations in Windows" (Windows 10) and "Animation Effects" (Windows 11) as what drives `prefers-reduced-motion`, and Chromium computes that query from this flag. Flipping the toggle on a target machine and reading the flag would close it; it was not flipped here, since that changes a system setting.
- Whether Office's Ribbon font gives equal-width digits, so a padded percent keeps the setup caption width-steady (§3.9). It needs one look in Excel at 9%, 10% and 100%.
- The flash colour on Error dialogs (DC-M5) is settled in §9: under §2.7 every dialog rests on a 1px `--border`, so a flash in `--destructive` reads 4.86:1 against it in light and 6.54:1 in dark (computed by the editor), where today's #E62828 on #DA3232 reads 1.05:1.
- Values read outside the checkout: tailwindcss 4.2.4 (through ScrapeX's reading of the lockfile); tw-animate-css 1.4.0 (the floor of ^1.4.0, since the lockfile's resolution is outside the sparse checkout); framer-motion's defaults, behind FormMessage's `easeInOut` and FilterBar's pulse. If Supabase upgrades either library, these G values change with no commit to Supabase's CSS.

## 4. Components

Supabase at pin 86c813ec is the reference for every component below. The rows map each Supabase component an Excel add-in needs onto Xadd-in's surfaces: owner-drawn dialogs (the FluentDialog family), Office task panes, the VSTO Ribbon, native WinForms controls, the developer-only IE inspector and worksheet output. Nothing here is decided. Every choice the evidence does not settle is a decision candidate in §4.7, and nothing is built before the owner approves.

**Classes.** **S** Supabase covers it. **G** Supabase is silent and the named platform source covers it. **N** no source is chosen yet, so it is a decision candidate. **P** Windows or Office draws it; the row says what Supabase still governs (the native boundary is Xadd-in/docs/design-system/MBIXADDIN_GLOBAL_MAPPING.md:324-343). A departure from an S value names its reason: gap, owner preference (one is recorded so far, the setup group) or study-backed proposal.

**Reach.** A Release user meets the ribbon, the dialogs and one pane, SimpleUpdateView. The Console group (Log, ETL inspector, Data Explorer) shows only in developer mode (Xadd-in/mbiXaddin/mbiXRibbon.cs:125), and the User Guide with its Schema Guide page has a click handler but no ribbon control (mbiXRibbon.cs:1235-1243). Rows flag developer-only counterparts, which rank lower.

**Metrics** are px at 96 DPI. Owner-drawn code scales them with `DialogTheme.Scale`: system DPI ÷ 96, read once per process, rounded half to even (Xadd-in/mbiXaddin/Infrastructure/UI/DialogTheme.cs:35-43). So 1 → 1 · 2 · 2, 2 → 2 · 3 · 4, 6 → 8 · 9 · 12, 26 → 32 · 39 · 52 and 34 → 42 · 51 · 68 at 125 · 150 · 200 %, and a 1px hairline stays 1px at 125 % and doubles at 150 %. Fonts are in points and never pass through `Scale` (DialogTheme.cs:77-78); text is given in px with pt (px × 0.75) in brackets. Per-monitor DPI is not handled (MBIXADDIN_GLOBAL_MAPPING.md:276). Pane views written in raw pixels, such as DataExplorerPanel's 62px toolbar (Xadd-in/mbiXaddin/UI/TaskPane/Views/DataExplorerPanel.cs:72-78), rely on HostControl's font auto-scaling (Xadd-in/mbiXaddin/UI/TaskPane/HostControl.Designer.cs:14-15), which was not measured (§4.8). Ribbon images are logical 16 and 32 px that IconService renders at the display scale (Xadd-in/mbiXaddin/Infrastructure/Icon/IconService.cs:137-142).

**Supabase px.** One spacing step is 4px. Studio's type ramp is text-sm 13, text-base 15 and text-lg 16 (apps/studio/styles/globals.css@86c813ec:55-68); text-xs 12 is Tailwind's default, which Studio does not override and the checkout does not hold (G, §2.4). rounded-md is 6 (packages/config/css/utilities.css@86c813ec:206); rounded-xs 2, rounded-sm 4 and rounded-lg 8 are Tailwind defaults the checkout does not hold. Button, Input and Select heights come from constants.ts, which is outside the sparse checkout; the values here are ScrapeX's record of it (ScrapeX/design/components.css:491-495, :695-699; ScrapeX/design/tokens.css:259-264).

**Colours** are Supabase utility names. A light-theme hex appears only where it decides something; dark values and the token layer are §2. **focus-ring** is Supabase's one keyboard-focus ring: 2px of `--ring` (`--primary` at 55 %) outside a 2px offset painted in `--background`, on `:focus-visible` only (packages/config/css/utilities.css@86c813ec:184-198). Its colour is DC-F5; where WinForms draws it is DC-C8. Contrast ratios are WCAG 2 on computed hex.

**Citations.** A Supabase file carries its full path the first time a row names it, and a bare `:N` then points into the first Supabase file of that row. Xadd-in files are cited by name after their first full path. The rest sit under Xadd-in/mbiXaddin/: Infrastructure/UI/ (FluentButton.cs, FluentDialog.cs, ModernDialog.cs, DialogHelper.cs, LicenseActivationDialog.cs, FileListDialog.cs, StatusBarService.cs); UI/TaskPane/ (TaskPaneManager.cs, HostControl.cs, EtlStyles.cs); UI/TaskPane/Views/ (UpdateRequiredView.cs, EtlInspectorView.cs, LogViewerPanel.cs, SchemaGuidePanel.cs, UserGuideView.cs); mbiXRibbon.Designer.cs; Core/UI/ (RibbonButtonView.cs, BootPresentation.cs); UI/Commands/ (RibbonButtonApplier.cs, IconCommand.cs, UpdateCommand.cs); Infrastructure/Engines/WorksheetRenderer.cs; Infrastructure/Update/UpdateService.cs; UI/Notifications/NotificationUi.cs. MBIXADDIN_UI_AUDIT.md sits beside MBIXADDIN_GLOBAL_MAPPING.md.

### 4.1 Actions

| Supabase component | Xadd-in counterpart | Variants · sizes | Metrics @96 DPI | State colours | Anatomy · behaviour | Cls · departure |
|---|---|---|---|---|---|---|
| **Button** packages/ui/src/components/Button/Button.tsx@86c813ec:13-268; apps/design-system/content/docs/components/button.mdx@86c813ec:52-150 | `FluentButton` in dialogs: `IsPrimary` fills AccentPrimary with a white label; otherwise the parent's colour, a #cccccc border and a black label. 84 × 28 from DialogTheme, 8 apart, radius 5 unscaled, Segoe UI 9.5 pt (FluentButton.cs:22-121; DialogTheme.cs:103-110). FileListDialog's OK is the exception: 96 × 30 and not primary (FileListDialog.cs:149-160) | variant `primary` · `default` · `secondary` · `outline` · `dashed` · `link` · `text` · `danger` · `warning` (:28-96); the docs say `danger` will probably become `destructive` and `text` `ghost` (button.mdx:80-98). size `tiny` (default) · `small` · `medium` · `large` · `xlarge` (:192). Props `loading`, `block`, `rounded`, `icon`/`iconLeft`/`iconRight` | tiny 26 h, px 10, py 4, 12px (9 pt) on a 16 line, icon 14. small 34 h, px 12, py 8, 13px (9.75 pt) from md, icon 18. medium 38, large 42, xlarge 50 h with icons 20 · 20 · 24; their padding and font are not recorded. Every size: radius 6, border 1, icon–label gap 8 (:14-26, :124-134). Icon-only tiny: 28 × 26 plus `hit-area-2`, 8 more target per side (apps/design-system/registry/default/example/table-actions.tsx@86c813ec:56-67) | primary `bg-brand-400` `border-brand-500/75` `text-foreground`, icon `text-brand-600`; hover `bg-brand/80` `border-brand-600` (#72e3ad · #2dc182 → #65d8a4 · #097c4f). default `bg-background` `border-strong` → `bg-popover` `border-control-hover` (#fdfdfd · #d9d9d9 → #ffffff · #b4b4b4). outline `border-strong` → `border-foreground-muted`. text: hover `bg-accent`. danger `bg-destructive-300` `border-border-destructive` → `bg-destructive-400` `border-destructive`; warning the same on the warning steps. focus-ring. Disabled and loading `opacity-50` (:28-109, :135-164) | Left icon, a one-line label truncated with an ellipsis, right icon; icons are `aria-hidden`. `loading` swaps the left icon for a spinner, hides the right icon, keeps the label and forces disabled; disabled leaves the tab order (:208-268). Primary for strong positive actions, default for most non-CRUD actions, outline for secondary ones, danger for destructive ones, warning for side effects (button.mdx:52-104) | **S.** Departures: the fixed 84 clips verb labels at 9.5 pt ('Discard changes' 91, 'Export to Sheet' 86, Segoe UI advance widths) → DC-C2; small's 15px label below md is a viewport rule (gap): use 13px. Translation, not departure: `FluentButton` never paints a disabled state (FluentButton.cs:79-121) and GDI+ has no control opacity, so `opacity-50` becomes a 50 % composite (primary: #b8f0d5 fill, #808080 label). Order → DC-C1; focus → DC-C8; #217346 is Excel's accent, not the brand (MBIXADDIN_GLOBAL_MAPPING.md:53-59) → §2 |
| **Button · pressed state**: none. No `active:` class in Button.tsx@86c813ec:13-120, nor in Input, Select, Checkbox, Switch or Toggle; the only pressed styles repeat the hover tint on Sidebar and Menu items (packages/ui/src/components/shadcn/ui/sidebar.tsx@86c813ec:509,737) | `FluentButton` darkens the accent 10 % (primary) or the hover grey 5 % (secondary) while the mouse is down (FluentButton.cs:49-50, :88-110) | — | — | — | Windows push buttons show a pressed state | **G.** Windows visual styles, push-button states (`BP_PUSHBUTTON`, `PBS_PRESSED`). Keep the pressed shade; its blend is DC-M7 |
| **Button · default (Enter) button**: none. The docs state no Enter or default-button rule; forms submit through a `type="submit"` button, tied by form id when it sits outside the form (apps/design-system/content/docs/ui-patterns/forms.mdx@86c813ec:64; packages/ui-patterns/src/Dialogs/TextConfirmModal.tsx@86c813ec:173-177, :231-243) | `ModernDialog` sets `AcceptButton` to the `MessageBoxDefaultButton` index and focuses it (ModernDialog.cs:106, :253-256). `ShowConfirm` defaults to Button2 (DialogHelper.cs:111-120) while button 1 is painted primary (ModernDialog.cs:240-245). LicenseActivationDialog: Accept is Send, Cancel is Cancel (LicenseActivationDialog.cs:302-303); FileListDialog: Accept is OK (FileListDialog.cs:160) | — | — | — | Enter presses the default button, Escape the cancel button | **G.** WinForms `Form.AcceptButton` and `CancelButton` (the Win32 default push button, `PBS_DEFAULTED`). The confirm paints 'Yes' filled while Enter answers 'No' → DC-C1 |
| **Button in task panes**: Button.tsx@86c813ec as above | Native `Button`, `FlatStyle.System`, chosen on purpose: `FluentButton` clears to `Parent.BackColor`, the pane's transparent containers left black edges, and a pane reads as Excel chrome (UpdateRequiredView.cs:187-218). 'Export to Sheet' 115 × 25, `FlatStyle.Standard`, developer-only (DataExplorerPanel.cs:108-117) | Windows has one push-button look: no primary, danger or warning | Install button: min 120 × 28, padding 14 · 4 (UpdateRequiredView.cs:209-211); its size → DC-F8 | Windows theme | Windows focus rectangle, Space and Enter, greyed text when disabled | **P** (MBIXADDIN_GLOBAL_MAPPING.md:104, :335). Supabase governs the label (verb plus object), which action leads, the 8px gaps and the loading label: 'Exporting...' names no object (DataExplorerPanel.cs:415). Colour inside a pane → DC-C3 |
| **Ribbon controls**: no Supabase counterpart. Words: apps/design-system/content/docs/copywriting.mdx@86c813ec:17-36, :174-191; split button: apps/design-system/content/docs/components/button.mdx@86c813ec:124-128 | VSTO Ribbon: tabs, groups, buttons, menus, a split button, a toggle, a drop-down and a separator (mbiXRibbon.Designer.cs:37-104); labels and ScreenTips from pure views (RibbonButtonView.cs:22-53); the add-in writes Label, ScreenTip, SuperTip, Enabled and the image (RibbonButtonApplier.cs:49-110) | Office sizes: Regular (16px image) and Large (32px image) | Office | Office theme | Office owns layout, KeyTips, ScreenTips, focus and overflow. A disabled button already carries its reason in its ScreenTip: 'Locked — update the add-in first' (RibbonButtonView.cs:736-740) | **P** (MBIXADDIN_GLOBAL_MAPPING.md:131-136). Supabase governs label and ScreenTip words, the state vocabulary, and the split-button rule: variations of one action, the likeliest on the exposed half (button.mdx:126) |
| **Ribbon · first-run setup group** (`grpFirstRunSetup`, labelled 'Setup': §5.13, §7 R7): no ribbon in Supabase. Loading words: copywriting.mdx@86c813ec:174-191; progress beside its percentage: packages/ui/src/components/shadcn/ui/sonner-progress.tsx@86c813ec:29-39 | Today a fresh install (no icon manifest) shrinks the ribbon to `btnSyncIcons` in group2 'mbiX add-in': every other group is hidden whole and its two siblings one by one; the button reads 'Setting Up mbiX... [■■■■□□□□□□] 40%'; everything returns on a terminal icon state or after a 30 s backstop (mbiXRibbon.cs:307-467; BootPresentation.cs:38, :66-93; RibbonButtonView.cs:687, :758). The owner asked on 2026-11-29 for a separate setup group that shows at the first install and then disappears, instead of changing an existing group | Office Regular or Large button | Office | Office theme | Groups toggle with `Visible` (mbiXRibbon.cs:350-352). Office's ribbon has no progress control, so progress stays text in the label | **P.** Owner preference recorded 2026-11-29. Contents and edges → DC-C11; when it leaves on failure → DC-P6; how it leaves → DC-M11; its words → §5.13 and §6 W3 |

### 4.2 Inputs and fields

| Supabase component | Xadd-in counterpart | Variants · sizes | Metrics @96 DPI | State colours | Anatomy · behaviour | Cls · departure |
|---|---|---|---|---|---|---|
| **Input · Textarea** packages/ui/src/components/shadcn/ui/input.tsx@86c813ec:12-31; packages/ui/src/components/shadcn/ui/textarea.tsx@86c813ec:11-14 | Native `TextBox`: the read-only HWID in Consolas 10.5 pt (LicenseActivationDialog.cs:187-198); Log Viewer search and detail (LogViewerPanel.cs:802, :1102) and Schema Guide detail (SchemaGuidePanel.cs:81), both developer-only or unreachable | Input `size` through SIZE_VARIANTS, default `small` (:31); Textarea has no sizes | small: 34 h (ScrapeX's record; the base class says h-10, which the size class replaces: :14, :19-26), px 12, py 8, radius 6, border 1, 13px (9.75 pt). Textarea: min 80 h | rest `bg-field` `border-control`, placeholder `text-foreground-muted`; hover and focus `border-control-hover`; focus-ring; read-only `border-button` `text-foreground-light`; disabled: Input `text-foreground-muted` with no fade, Textarea `opacity-50`; invalid `bg-destructive-200` `border-destructive-400`, then `border-destructive` (:14-16). Light #fafafa · #d5d5d5 → #b0b0b0 | Label above, 6 apart; help text below in `text-sm text-muted-foreground`; a button beside it, 8 apart (apps/design-system/registry/default/example/input-with-text.tsx@86c813ec:5-8; apps/design-system/registry/default/example/input-with-button.tsx@86c813ec:5-9) | **P** (MBIXADDIN_GLOBAL_MAPPING.md:117, :333). Windows owns editing, caret, selection, IME, clipboard and RTL. Supabase governs `BackColor` and `ForeColor`, the label, help and error layout, the words, and the shell in the next row. The rest border reads 1.41:1 on its field, close to Xadd-in's FieldBorder on FieldFill at 1.45:1 (DialogTheme.cs:61-62) |
| **InputGroup · DataInput** packages/ui/src/components/shadcn/ui/input-group.tsx@86c813ec:35-132; packages/ui-patterns/src/DataInputs/Input.tsx@86c813ec:49-107; apps/design-system/content/docs/fragments/data-input.mdx@86c813ec:11-35 | The HWID field, Release: a painted host with a 1px AccentPrimary border at radius 3, 32 h, a borderless read-only `TextBox` and a 34px icon-only copy button with the ToolTip 'Copy Device ID'; its check shows 1200 ms; neither the box nor the icon is a tab stop (LicenseActivationDialog.cs:168-210, :648-666) | addon `inline-start` · `inline-end` · `block-start` · `block-end`; InputGroupButton `tiny` (default) · `small` | Shell as Input (34 h, radius 6, border 1); addon padding 8; addon button tiny 24 h, px 8, gap 4, icon 14 (small 32 h). DataInput's buttons sit 4 from the right edge (Input.tsx:84-105) | The shell owns hover, focus and invalid: `border-control` → `border-control-hover`, the focus ring on the shell, invalid `bg-destructive-200` `border-destructive-400`, read-only `border-button`; the inner control has no border or ring (input-group.tsx:43-79) | Focus selects the whole value. Copy is a labelled button that reads 'Copied' for 3000 ms; a secret is revealed first, then copied; it is an input so that keyboard and mouse both reach it (Input.tsx:49-81; data-input.mdx:11-35) | **S.** The HWID field is this pattern. Radius 3 and 32 h against 6 and 34, and whether every dialog field gets the shell → DC-C9; the unreachable box and icon → DC-C13; the 1200 ms hold → DC-M9 |
| **Select** packages/ui/src/components/shadcn/ui/select.tsx@86c813ec:31-187 | Native `ComboBox`, `DropDownList`, `FlatStyle.System`, 220 × 23 (DataExplorerPanel.cs:83-91); the ETL entity, User Guide page and Log Viewer filters (EtlInspectorView.cs:216; UserGuideView.cs:50; LogViewerPanel.cs:635, :847); all developer-only or unreachable | trigger `size` through SIZE_VARIANTS, default `small` (:31-40) | Trigger 34 h, radius 6, value–chevron gap 8, chevron 16 at stroke 1.5. Menu 4 from the trigger, at least 128 and the trigger wide, at most 384 high, padding 4, radius 6. Item py 6, pl 32, pr 8, radius 2, 13px: 30.6 h | trigger `bg-control-raised` `border-strong` → hover and open `border-control-hover`; placeholder and chevron `text-foreground-lighter`; disabled `opacity-50`; no invalid style (:50-62). Item `text-foreground-light` → focus `bg-overlay-hover` `text-foreground`; checked: a 14px `bg-foreground` disc with an 8px check cut out in the menu's fill (:134-187) | Supabase documents no keyboard beyond the trigger's tab-index default (apps/design-system/content/docs/accessibility.mdx@86c813ec:84) | **P** (MBIXADDIN_GLOBAL_MAPPING.md:119, :332). Windows draws trigger, list and keyboard. Supabase governs the label, the full-column width (:50), option words and the placeholder text |
| **Select, owner-drawn**: select.tsx@86c813ec as above; host as Popover (packages/ui/src/components/shadcn/ui/popover.tsx@86c813ec:37-56) | Licence plan picker, Release: a painted `Panel`, 40 h at radius 3 in FieldFill, showing the plan's name and description on two lines, with no chevron when there are no plans; 2 below it a `ToolStripDropDown` hosts an owner-drawn `ListBox` of one-line items 34 h (a 26 tile, the name, the price on the right), hover and selection in SelectionBg #d7ece2; Enter commits, Escape closes (LicenseActivationDialog.cs:219-233, :309-344, :373-485, :492-501) | as Select | Trigger 34 h, radius 6, one line. Item 30.6 h, text only | Item focus `bg-overlay-hover`: #f5f5f5 on the #ffffff menu, 1.09:1; the checked disc marks the selection | The trigger is a tab stop (:57). The picker is a plain `Panel` with a click handler: no tab stop and no keys, so only a mouse opens it | **S.** Departures, gap: Supabase's Select trigger and item hold one line of text, so the 26 tile needs the 34 item and the two-line closed box needs 40. The highlight colour → §2; the keyboard → DC-C13 |
| **Checkbox** packages/ui/src/components/shadcn/ui/checkbox.tsx@86c813ec:10-36 | Native `CheckBox`: Log Viewer grouping and level filters, developer-only (LogViewerPanel.cs:776, :820) | one size | Box 16, radius 4, border 1, check 12 at stroke 4. Label 8 to the right; option rows 16 apart (apps/design-system/registry/default/example/checkbox-demo.tsx@86c813ec:7-15; apps/design-system/registry/default/example/form-patterns-pagelayout.tsx@86c813ec:504-523) | rest `border-control` `bg-control/25` → hover `border-strong`; checked `bg-foreground` with a `text-background` check; disabled `opacity-50`; no invalid and no indeterminate style (Studio's grid draws one, a 10 × 2 bar on `bg-foreground`: apps/studio/styles/grid.css@86c813ec:202-256) | A tab stop when enabled, none when disabled (:13-14, :28-29) | **P** (MBIXADDIN_GLOBAL_MAPPING.md:120, :334). Windows draws the glyph and the focus cue; Space toggles. Supabase governs control-before-label, the 8px gap, the 16px row pitch, the label words and the dimmed label when disabled |
| **Switch** packages/ui/src/components/shadcn/ui/switch.tsx@86c813ec:9-55 | None. The only toggle is Office's `RibbonToggleButton` tglShowTabRepository (mbiXRibbon.Designer.cs:48), which is P | `small` · `medium` (default) · `large` | medium: track 34 × 20, thumb 16 travelling 1 → 15. small 28 × 16 with a 12 thumb; large 44 × 24 with an 18 thumb. Fully rounded, border 1 | off `bg-control`, thumb `bg-foreground-lighter`; on `bg-brand`, thumb white; hover off `bg-border`, on `bg-brand-600/90`; focus-ring; disabled `opacity-50` (:10, :26) | A tab stop (:53); for a boolean on/off (form-patterns-pagelayout.tsx@86c813ec:484-492) | **S.** New and owner-drawn if ever needed, since WinForms has no switch. Nothing needs one today |
| **RadioGroup** packages/ui/src/components/shadcn/ui/radio-group.tsx@86c813ec:12-40; packages/ui/src/components/radio-group-stacked.tsx@86c813ec:16-98; keyboard: apps/design-system/content/docs/accessibility.mdx@86c813ec:111-115 | None | `RadioGroupItem`; `RadioGroupStacked` (Studio's main radio: rows with a label and a description); `RadioGroupCard`; `RadioGroupLargeItem` | Item: a 16 circle with a 10 dot, items 8 apart. Stacked rows: px 21, py 12, gap 12, outer radius 8, sharing their 1px borders | Item `border-primary` `text-primary` (#45cd8e) (:31-37). Stacked: hover and checked `bg-surface-300` `border-control-hover`; label `text-light`, `text-foreground` when checked | One tab stop for the group; the arrows move; Space selects | **P** if built: a native `RadioButton` group has the same keyboard model. Supabase governs the label and description layout and the words; the bordered Stacked look would need owner-draw |
| **Label · Field · FormItemLayout** packages/ui-patterns/src/form/Layout/FormLayout.tsx@86c813ec:31-456; packages/ui/src/components/shadcn/ui/label.tsx@86c813ec:9-11; packages/ui/src/components/shadcn/ui/field.tsx@86c813ec:8-217; apps/design-system/content/docs/ui-patterns/forms.mdx@86c813ec:19-64 | No shared field layout: 'Table:' sits left of its combo (DataExplorerPanel.cs:81-93); key–value rows (UpdateRequiredView.cs:149-154); licence captions placed by hand (LicenseActivationDialog.cs:169, :216, :349-358) | layout `vertical` (default) · `horizontal` · `flex` · `flex-row-reverse`; size `tiny` … `xlarge`, default `medium` (:6-29) | vertical: label row, control, error, description, each 8 apart (:46, :96, :118-122, :160-162). Label 13px (9.75 pt) on a 19.5 line. horizontal: label 4/12, control 8/12, gap 8. flex (checkbox and switch rows): gap 12. Field gap 12, FieldSet gap 24 (field.tsx:8-100) | label `text-foreground`; description `text-foreground-lighter`; error `text-destructive`, which also turns the label `text-destructive` (packages/ui/src/components/shadcn/ui/form.tsx@86c813ec:91-114) | vertical for narrow side panels, horizontal for wider ones, flex-row-reverse for pages (forms.mdx:19-21, :49-52), so a 420 or 350px pane takes vertical (TaskPaneManager.cs:53; UpdateService.cs:660-662). No required marker: optional fields say 'Optional' (:352-374). Field errors sit beside the field, never only in a toast (apps/design-system/content/docs/components/sonner.mdx@86c813ec:66-72) | **S.** The audit calls the label, validation and error contract shareable (MBIXADDIN_GLOBAL_MAPPING.md:117, :123). Do not copy FormLayout's lost `htmlFor` when no name or id is passed (:334-340, :397-404); link each label to its control explicitly |

### 4.3 Overlays

| Supabase component | Xadd-in counterpart | Variants · sizes | Metrics @96 DPI | State colours | Anatomy · behaviour | Cls · departure |
|---|---|---|---|---|---|---|
| **Dialog** packages/ui/src/components/shadcn/ui/dialog.tsx@86c813ec:11-229; apps/design-system/content/docs/components/dialog.mdx@86c813ec:13-64 | `FluentDialog : Form`: borderless, DWM small rounded corners and shadow, a radius 6 border, fade-in, painted close, drag region, Escape, outside-click buzz, product signature (FluentDialog.cs:1-57, :182-188; DialogTheme.cs:171-182). Subclasses `ModernDialog`, `FileListDialog`, `LicenseActivationDialog` (ModernDialog.cs:24; FileListDialog.cs:55; LicenseActivationDialog.cs:33) | size `tiny` 320 · `small` 384 · `medium` 512 (default) · `large` 576 · `xlarge` 768 · `xxlarge` 1152 · `xxxlarge` 1280 (:65-91); Header, Section and Footer padding `small` (default) · `medium` (:11-27) | Radius 8, border 1, `shadow-md`. Padding small: 16 vertical, 20 horizontal from md (16 below). Header gap 6; title 15px (11.25 pt) on a line of 1; description 13px. Footer `border-t`, right-aligned, gap 8. Close: a 16 X in a 20 box, 14 from the corner, a 68px target through `hit-area-6` (:114-124; packages/config/tailwind-plugins/hit-area.css@86c813ec:31-50). Xadd-in: ModernDialog pad 24, title top 20, icon 40, footer 56, width 350–550 (ModernDialog.cs:26-34); close 28 × 28 at 8 (FluentDialog.cs:92-100); signature band 22 (FluentDialog.cs:133) | Surface `bg-dash-sidebar`, the app background, not `bg-overlay` (apps/design-system/content/docs/color-usage.mdx@86c813ec:58-61); title `text-foreground`; description `text-foreground-lighter`; close at `opacity-20`, full on hover; scrim `bg-black/40` with a 4px blur (:48-62, :168-190). Xadd-in's close rests #828282 and hovers to a red #e83c3c tile with a white glyph (DialogTheme.cs:113-114; FluentDialog.cs:190-209) | Safely dismissible: an outside click or Escape closes it. One task per dialog; risky confirmations go to the AlertDialog family (dialog.mdx:13-25, :59-64). Xadd-in: Escape closes (FluentDialog.cs:55); an outside click shakes, beeps and flashes the border through a low-level mouse hook (FluentDialog.cs:12-14, :211-320), except in FileListDialog, which suppresses it (FileListDialog.cs:90); the X is not a tab stop (MBIXADDIN_GLOBAL_MAPPING.md:271) | **S.** Departures → DC-C4: the buzz and no scrim (study-backed: Windows modality); the idle X, because `opacity-20` reads 1.59:1 in light and 1.77:1 in dark, under SC 1.4.11's 3:1, where today's glyph reads 3.84:1. Footer order → DC-C1; widths → DC-C10; entry motion → DC-M3; the buzz's motion → DC-M5 |
| **Dialog · focus return and modality**: none. The wrappers add no close-focus handling, and Radix's return to the trigger is named only in a Studio comment (apps/studio/components/interfaces/Settings/Infrastructure/ReadReplicas/AddReadReplicaDialog.tsx@86c813ec:36-45) | Modal over Excel's window (DialogHelper.cs:126-176; FileListDialog.cs:369-374) | — | — | — | Excel is disabled while the dialog is open and activated again when it closes | **G.** WinForms `Form.ShowDialog(owner)`, the Win32 modal dialog |
| **MessageBox fallback**: stands in for AlertDialog (packages/ui/src/components/shadcn/ui/alert-dialog.tsx@86c813ec:96-385) | `DialogHelper` Classic mode; any failure in Modern falls back to it silently (DialogHelper.cs:137-151, :182-199) | Windows MessageBox buttons and icons | Windows | Windows | Windows. A Yes/No box has no Cancel, so Escape does nothing (Win32 `MessageBox`) | **P**, kept as the Windows-native safety fallback (MBIXADDIN_GLOBAL_MAPPING.md:341, :352). Supabase governs the title and message words only; Windows sets the button order, the affirmative first |
| **AlertDialog · ConfirmationModal · TextConfirmDialog** packages/ui/src/components/shadcn/ui/alert-dialog.tsx@86c813ec:105-385; apps/design-system/content/docs/components/alert-dialog.mdx@86c813ec:13-130; packages/ui-patterns/src/Dialogs/ConfirmationModal.tsx@86c813ec:21-165; packages/ui-patterns/src/Dialogs/TextConfirmModal.tsx@86c813ec:34-250 | `ModernDialog` through `DialogHelper`: ShowInfo, ShowError, ShowWarning and ShowSuccess (one OK) and ShowConfirm (Question icon, Yes and No, Button2 default) (DialogHelper.cs:79-120). No ConfirmationModal or typed-confirm equivalent | `AlertDialogAction` takes any Button variant, default `primary`; the examples use `danger` and `warning` (:264-285; apps/design-system/registry/default/example/alert-dialog-warning.tsx@86c813ec:29-30). Size default `small` 384 (:122-145). ConfirmationModal and TextConfirmDialog: variant `default` · `destructive` · `warning` (confirm button primary · danger · warning), size `small` | AlertDialog: title row px 20, py 12, `border-b`, 15px; description px 20, top 14, bottom 16, 13px; footer `border-t`, py 12, px 20, gap 8; Cancel and Action at size tiny, 26 h (:196-253, :338, :351-385). ConfirmationModal: two equal block buttons at size medium, 38 h, gap 8, inset 20 (ConfirmationModal.tsx:138-163) | As Dialog, except the description is `text-foreground-light` (:245). The action's colour states the consequence: danger for deletes, warning for overwrites | AlertDialog never closes on an outside click and has no X: Cancel, Action or Escape only (:147-193; alert-dialog.mdx:96-100, :112). A failed async action keeps it open with an inline Admonition (alert-dialog.mdx:102-105, :113). The description is one paragraph, no lists (alert-dialog.mdx:109). TextConfirmDialog keeps Confirm disabled until the typed string matches (TextConfirmModal.tsx:94-123, :241-243). Xadd-in: every type has an X, and X or Escape returns Cancel (ModernDialog.cs:95-100) | **S.** Order and default button → DC-C1; the X and Escape on confirms → DC-C4; which members to build → DC-C12. Edges: 'Unsaved Work Detected' focuses No, and No, Escape and the X all restart Excel and lose the new workbooks, because the caller stops only on Yes (UpdateCommand.cs:350-359). The developer-only Data Explorer export deletes a same-named sheet without asking (DataExplorerPanel.cs:495; WorksheetRenderer.cs:171-174) |
| **Sheet → task-pane frame** packages/ui/src/components/shadcn/ui/sheet.tsx@86c813ec:47-195; apps/design-system/content/docs/components/sheet.mdx@86c813ec:15-27, :97-111 | Office `CustomTaskPane`, one per Excel window, titled 'mbiX add-in', docked right, 420 wide by default; the update view asks for 350 (TaskPaneManager.cs:52-53, :301-304; UpdateService.cs:660-662) | side `top` · `right` (default) · `bottom` · `left`; size `content` · `default` · `sm` · `lg` · `xl` · `xxl` · `full`, fractions of the viewport (:67-158) | Office | Office theme | A Sheet is modal by default, behind a `bg-alternative/90` scrim with a 4px blur, with its own X (:47-59, :164-191); a nonmodal Sheet still overlaps the page (sheet.mdx:97-102). The pane is non-modal and Excel's grid reflows beside it, which Supabase builds as a Sidebar or a custom panel, not a Sheet (sheet.mdx:104-111) | **P.** Office draws the title, close, resize and docking; Supabase governs nothing in the frame |
| **Sheet → task-pane content** sheet.tsx@86c813ec:197-240; forms in sheets: apps/design-system/content/docs/ui-patterns/forms.mdx@86c813ec:19-21, :49-52 | `HostControl` swaps cached views (HostControl.cs:23-109): SimpleUpdateView, root padding 16 · 16 · 16 · 20, the one pane a Release user reaches (UpdateRequiredView.cs:79-80); DataExplorerPanel, a 62 toolbar padded 12 · 8 · 12 · 4 over a 50 footer (DataExplorerPanel.cs:72-78, :185-191); EtlInspectorView; UserGuideView | — | SheetHeader px 20, py 16, `border-b`; title 16px (12 pt); description 13px. SheetSection px 20, py 16. SheetFooter px 20, py 12, `border-t`, gap 8, right-aligned. The body scrolls between a fixed header and footer (apps/design-system/registry/default/example/sheet-demo.tsx@86c813ec:22-49) | Surface and header `bg-popover`; title `text-foreground`; description `text-foreground-light` | Focus moves to the first interactive child when a Sheet opens (packages/ui/src/components/shadcn/ui/sheet.test.tsx@86c813ec:20-57). Forms take the vertical layout at a pane's width | **S.** SimpleUpdateView's 16px sides against SheetSection's 20, no reason recorded → DC-F8. Whether showing a pane moves focus into it → §4.8 |
| **Tooltip** packages/ui/src/components/shadcn/ui/tooltip.tsx@86c813ec:23-40; words: apps/design-system/content/docs/copywriting.mdx@86c813ec:108-124; disabled reasons: apps/studio/components/ui/ButtonTooltip.tsx@86c813ec:4-26 | WinForms `ToolTip` 'Copy Device ID' (LicenseActivationDialog.cs:208-209); ribbon ScreenTip and SuperTip, written at run time (RibbonButtonApplier.cs:94-110) | `side`; `sideOffset` 4 | px 12, py 6, 12px (9 pt), radius 6, border 1: 30 h on one line. Studio caps the width at the call site, most often at 384 (apps/studio/components/interfaces/Organization/BillingSettings/BillingBreakdown/UpcomingInvoice.tsx@86c813ec:188-190) | `bg-alternative` `text-foreground`, border, `shadow-md` (:35) | Opening and closing are Radix's; the component sets no delay, the call site does: 0 ms in the sidebar (packages/ui/src/components/shadcn/ui/sidebar.tsx@86c813ec:124), 1000 ms on menu shortcuts. The text says why, in one sentence at most. A disabled control carries its reason in a tooltip (ButtonTooltip.tsx:4-26) | **P.** Windows draws the ToolTip and Office the ScreenTip. Supabase governs the words and the disabled-reason pattern, which the ribbon already follows (RibbonButtonView.cs:736-740) |
| **Popover** packages/ui/src/components/shadcn/ui/popover.tsx@86c813ec:31-64 | None; a `ToolStripDropDown` already hosts the plan list (LicenseActivationDialog.cs:340-344) | `align`; `sideOffset` 4; `sameWidthAsTrigger` | 288 wide, padding 16, radius 6, 4 from the trigger; separator 1px | `bg-overlay` `border-overlay` `text-popover-foreground`, `shadow-md`; separator `bg-border-overlay` | Dismissal and focus are left to Radix (:37-56) | **S.** New. Host one in a `ToolStripDropDown`, which closes on an outside click, if one is ever needed |
| **DropdownMenu** packages/ui/src/components/shadcn/ui/dropdown-menu.tsx@86c813ec:10-188; overflow rule: apps/design-system/content/docs/components/table.mdx@86c813ec:201 | Ribbon menus filled from data when they open (mbiXRibbon.cs:1096-1101); the notifications menu (NotificationUi.cs:144-298) | item, checkbox item, radio item, label, separator, shortcut, sub-menu | 256 wide (at least 128), padding 4, radius 6. Item px 8, py 6, 12px: 28 h. Separator 9 (4 + 1 + 4). Icons 14 with gap 8 in practice (table-actions.tsx@86c813ec:70-77). Shortcut right-aligned, 12px, 60 % opacity | `bg-overlay` `border-overlay` `text-foreground-light`; item focus `bg-overlay-hover` `text-foreground`; disabled `opacity-50`; label `text-foreground-lighter` | Non-modal by default (:10-15). Separators and labels group the items. One primary action shows as a button, the rest go in an overflow menu (table.mdx:201) | **P.** Office draws ribbon menus. Supabase governs item words, grouping, order and the overflow rule. No in-pane menu exists |
| **Tabs** packages/ui/src/components/shadcn/ui/tabs.tsx@86c813ec:10-44; NavMenu: packages/ui/src/components/NavMenu/index.tsx@86c813ec:15-37 | Three implementations, audit status pending (MBIXADDIN_GLOBAL_MAPPING.md:134), none reachable in Release: the inspector's label tabs, a 34px bar of #606060 labels (#323232 on hover) 16 apart over a 2px #0078d4 underline (EtlInspectorView.cs:122-192); the Schema Guide `TabControl` (SchemaGuidePanel.cs:59); the User Guide page `ComboBox` (UserGuideView.cs:50) | — | List `border-b`. Trigger py 6, 13px, a 2px bottom border, no padding or gap of its own (the demo lays triggers in a grid). NavMenu items 20 apart (index.tsx:15-16). Content 16 below | inactive `text-foreground-lighter` → hover `text-foreground`; active `text-foreground` `border-foreground` `shadow-xs`; disabled `opacity-50`; focus-ring | The keyboard is Radix's (next row). A WinForms `Label` never takes focus, so the inspector's tabs cannot be reached from the keyboard | **S** for the look. The Fluent-blue underline and the choice of control → DC-C6 |
| **Tab strip · keyboard**: none. Left to Radix; ScrapeX logs the same gap (ScrapeX/docs/DESIGN-SYSTEM-SOURCES.md:218) | `TabControl` handles Ctrl+Tab, Ctrl+Shift+Tab and the arrows natively; the label strip handles nothing | — | — | — | One tab stop for the strip; the arrows or Ctrl+Tab move the selection | **G.** The native tab control's keyboard model (WinForms `TabControl`). An owner-drawn strip copies it |
| **Accordion · Collapsible** packages/ui/src/components/shadcn/ui/accordion.tsx@86c813ec:12-77; packages/ui/src/components/shadcn/ui/collapsible.tsx@86c813ec:8-29; packages/ui-patterns/src/CollapsibleCardSection.tsx@86c813ec:11-36 | FileListDialog's header strip: 28 h, a chevron pointing down when open and right when shut, a 'Hide'/'Show' hint on hover, a hairline under it when open (FileListDialog.cs:58, :105-117, :167-172, :220-264); the inspector's collapsible HTML sections (EtlStyles.cs:116-139) | Accordion `type` single · multiple; `collapsible` | Accordion trigger py 16, gap 8, a 16 chevron turning 180°; item `border-b`; content 16 at the bottom, 13px. CollapsibleCardSection trigger 12px mono uppercase, gap 4, a 16 chevron at stroke 1 turning 90°; content 8 below | Accordion trigger `font-medium`, underlined on hover. CollapsibleCardSection `text-foreground-lighter/75` → `text-foreground-light` on hover and when open | The chevron turns in 200 ms, not at all under reduced motion (:42-49). Triggers are tab stops (apps/design-system/content/docs/accessibility.mdx@86c813ec:84); FileListDialog's strip is a `Panel` with a click handler, so no key toggles it. Collapsible is the bare primitive for custom disclosure (apps/design-system/content/docs/components/collapsible.mdx@86c813ec:7-9) | **S.** The strip's right-then-down chevron matches CollapsibleCardSection; its turn → DC-M8; the keyboard → DC-C13. The hover hint has no Supabase counterpart and no recorded reason |

### 4.4 Feedback

| Supabase component | Xadd-in counterpart | Variants · sizes | Metrics @96 DPI | State colours | Anatomy · behaviour | Cls · departure |
|---|---|---|---|---|---|---|
| **Badge** packages/ui/src/components/shadcn/ui/badge.tsx@86c813ec:6-38; apps/design-system/content/docs/components/badge.mdx@86c813ec:7-35 | The inspector's HTML `.badge`: radius 3, padding 2 · 8, 10px semibold (EtlStyles.cs:177-200); the Log Viewer's level and count pills: radius 4, the level colour on its own 11 % tint (LogViewerPanel.cs:150-175, :707-755); both developer-only | `default` · `warning` · `success` · `destructive` · `secondary` (:8-22) | 9px (6.75 pt) uppercase, tracking 0.07 em, px 5.5, py 3, fully rounded, border 1: 17 h (secondary 15, no border). Gap 4 | default `bg-surface-75` `text-foreground-light` `border-strong`; warning `bg-warning/10` `text-warning-600` `border-warning-500`; success `bg-brand/10` `text-brand-600` `border-brand-500`; destructive `bg-destructive/10` `text-destructive` `border-border-destructive` | One or two words of context; keep its case and roundness; use it sparingly (badge.mdx:21-25) | **S.** Departure, study-backed proposal: warning words #dc7b18 on their #faf3e7 fill read 2.76:1 on a #ffffff card (2.73:1 on the canvas, §8.2 T35), under WCAG 2.2 SC 1.4.3's 4.5:1, so the words take `--foreground` and the hue stays in the fill: §8.10 DC-A1, whose option B is ScrapeX's mandate (warning-600 on the icon, words in the foreground colour: ScrapeX/docs/DESIGN-SYSTEM-SOURCES.md:244). The inspector's radius 3 belongs to a developer-only tool (MBIXADDIN_GLOBAL_MAPPING.md:317) |
| **Alert · Admonition** packages/ui/src/components/shadcn/ui/alert.tsx@86c813ec:6-82; packages/ui-patterns/src/Admonition/Admonition.tsx@86c813ec:10-110; packages/ui-patterns/src/Admonition/AdmonitionIcons.tsx@86c813ec:15-93; apps/design-system/content/docs/fragments/admonition.mdx@86c813ec:7-127 | No component. Nearest: the update pane's pointer, a 3px AccentQuestion stripe beside a semibold instruction (UpdateRequiredView.cs:248-292); an error as grey info text, 'Could not load tables — see the log for details.' (DataExplorerPanel.cs:96-105, :254-256); the inspector's HTML alerts (EtlStyles.cs:217-243) | Alert `default` · `destructive` · `warning`. Admonition `type` note · caution · danger · deprecation · default · destructive · success · warning, drawn as three looks plus success; `layout` vertical · horizontal · responsive | Padding 16, radius 8, border 1. Icon tile 23 × 23 (padding 4, radius 4). Alert pins the tile at 16 · 16 and insets the text 40; Admonition sets tile and text in a row 12 apart (Admonition.tsx:55). Title medium weight, 2 below; description 13px. Actions gap 8, 12 below. Responsive turns into a row at a 448px container (Admonition.tsx:47, :61-69), so a 420 or 350px pane always stacks | default `bg-surface-200/25` `border-default`, Admonition tile `text-background` on `bg-foreground-muted` (a bare Alert's is `bg-foreground`); warning `bg-warning-200` `border-warning-400`, tile `bg-warning-600` with `text-warning-200`; destructive `bg-destructive-200` `border-destructive-400`, tile `bg-destructive-600`; success `bg-brand-400/15` `border-brand-400`, tile `bg-brand` with white | `role=alert`. Admonition is the default callout. Button colour follows the context, primary only on a default one (admonition.mdx:38-47); a split button for alternatives, an overflow menu for distinct actions (admonition.mdx:49-59); full-bleed inside a Card or Dialog (admonition.mdx:118-127) | **S.** New, owner-drawn. The warning tile's glyph reads 2.95:1 on its tile; it is `aria-hidden` beside the title (AdmonitionIcons.tsx:36). The light-theme warning composition (a `--warning` tile with a `--warning-foreground` glyph) is §8.10 DC-A1 |
| **Sonner toast** packages/ui/src/components/shadcn/ui/sonner.tsx@86c813ec:9-68; apps/design-system/content/docs/components/sonner.mdx@86c813ec:61-102 | None. Persistent: the ribbon notifications menu, whose rows open a `DialogHelper` box by level (NotificationUi.cs:144-211, :304-323). Transient: the Excel status bar (next row) | `toast()`, `.success`, `.info`, `.warning`, `.error`, `.loading`, `.promise`, with an action (apps/design-system/registry/default/example/sonner-types.tsx@86c813ec:10-93) | py 12, px 20, gap 8, radius 6, 13px; description 12px; close 24 at 8 from the corner, shown on hover or focus; action Button primary tiny; 4000 ms; close button on (:9-67) | `bg-overlay` `border-overlay` `shadow-lg`; warning `bg-warning-200` `border-warning-500`; error `bg-destructive-200` `border-destructive-500`; success stays neutral (:42-54) | For short, non-blocking feedback, or a finished operation whose surface has closed. Never the only feedback for field validation, a failed submission or a blocking state (sonner.mdx:61-74) | **N.** The toast is a web overlay, and no Windows or Office source is chosen for an in-Excel transient → DC-C5 |
| **Excel status bar**: words only. Loading text names the action; success says briefly what happened (apps/design-system/content/docs/copywriting.mdx@86c813ec:89-106, :174-191) | `StatusBarService` writes the product, '>' and the scope, then the service, the text bar '[■■■■□□□□□□] 40%' and a detail, each after a vertical bar, for user-started scopes only; the completion text clears after 3000 ms (StatusBarService.cs:100-144, :210-245, :318-346) | — | Excel | Excel | Plain text only (MBIXADDIN_UI_AUDIT.md:892) | **P** (MBIXADDIN_GLOBAL_MAPPING.md:343). Supabase governs the words; the 3000 ms hold → DC-M9 |
| **Progress** packages/ui/src/components/shadcn/ui/progress.tsx@86c813ec:8-23; packages/ui/src/components/shadcn/ui/sonner-progress.tsx@86c813ec:16-46 | `ProgressBarText` renders '[■■■■□□□□□□] 40%' for the status bar and the first-run ribbon caption, ten segments of 10 % (RibbonButtonView.cs:91-128); the inspector's HTML `.progress-bar`, 6 h, radius 3 (EtlStyles.cs:311-312). No drawn bar in WinForms | determinate only | Track 4 h, fully rounded; the indicator fills to the value | track `bg-surface-300`; indicator `bg-foreground` | The fill animates on change (:18). SonnerProgress: a 16px spinner, the message, a monospaced percentage, the bar, a description | **S** for any drawn bar in a pane or dialog. The track is `--secondary`, #ffffff in light and #1e201f in dark: 1.02:1 and 1.13:1 on the page, so only the fill reads; pair the bar with its percentage, as SonnerProgress does (sonner-progress.tsx:29-39). The text bar on Office surfaces is P (rows above) |
| **Skeleton · ShimmeringLoader · Loading** packages/ui/src/components/shadcn/ui/skeleton.tsx@86c813ec:3-5; packages/ui-patterns/src/ShimmeringLoader/index.tsx@86c813ec:11-71; packages/ui/src/components/Loading/Loading.tsx@86c813ec:11-33; apps/design-system/content/docs/ui-patterns/connect-interstitials.mdx@86c813ec:244-248 | A '●  Loading...' label at 11 pt in `SystemColors.Highlight` that replaces the grid, developer-only (DataExplorerPanel.cs:122-131, :387-396); 'Loading plans…' in the licence picker (LicenseActivationDialog.cs:392-394); ribbon '…ing...' labels (P) | Skeleton (sized by its consumer); ShimmeringLoader bar; GenericSkeletonLoader; GenericTableLoader; the Loading wrapper | ShimmeringLoader bar 24 h, radius 4, staggered by 150 ms. GenericSkeletonLoader: bars at 100 · 75 · 50 % width, 8 apart. GenericTableLoader: shimmer rows inside a Card's Table. Skeleton radius 6. Loading: content at 40 % opacity under a 20px spinner | Skeleton `bg-muted`, pulsing; ShimmeringLoader gradient `--border-default` → `--background-surface-200` in light, `--border-control` in dark (packages/ui-patterns/src/ShimmeringLoader/index.css@86c813ec:2-21); spinner `text-foreground-lighter` | ShimmeringLoader is the loading state (connect-interstitials.mdx:244-248); timing is §3.6 | **S.** The blue text label is not a Supabase loader and has no recorded reason; GenericTableLoader fits the grid. A spinner beside wait text → DC-M6 |
| **EmptyStatePresentational** packages/ui-patterns/src/EmptyStatePresentational/index.tsx@86c813ec:52-106; apps/design-system/content/docs/fragments/empty-state-presentational.mdx@86c813ec:14-35; empty table: apps/design-system/content/docs/components/table.mdx@86c813ec:94-113 | Labels in the developer-only Data Explorer: 'Select a table to view its data...' and 'No data tables found.' in grey, 'Table is empty. No data to display.' in IndianRed (DataExplorerPanel.cs:96-105, :254-256, :299-303) | — | Dashed border 1, radius 8, px 16, py 40, gap 12. Icon 24 at stroke 1.5; title 15px semibold (an h3); description 13px, at most 640 wide | `bg-surface-100`; icon `text-foreground-muted`; description `text-foreground-light` | The title prompts the action and the description says why: 'Create a vector bucket', not 'No vector buckets found' (empty-state-presentational.mdx:14-20). A repeated button takes the default variant (empty-state-presentational.mdx:26-35). An empty table dims its heads and shows one full-span row of two lines (table.mdx:94-113) | **S.** New. An empty table is not an error, so the red has no Supabase basis and no recorded reason. Wording → §5.12 and §6 |
| **ErrorDisplay** packages/ui-patterns/src/ErrorDisplay/ErrorDisplay.tsx@86c813ec:45-85; apps/design-system/content/docs/fragments/error-display.mdx@86c813ec:7-33 | `ModernDialog` error (DialogHelper.cs:82-83); the inspector's 'Render Error' alert (EtlInspectorView.cs:325-329); the grey info-label error (DataExplorerPanel.cs:254-255) | — | A Card at radius 8. Header padding 12, gap 10, a tile (padding 4, radius 6) round a 12 triangle, title 13px. Error band px 16, py 12, 12px mono, scrolling past 128. Footer px 12, py 8, a 16 help icon, 'Need help?' and a support link | The warning palette: tile `bg-warning` with `text-background`; band `bg-warning-200` `border-warning-500`; message `text-warning-600`; footer `border-default` (:53-84) | `role=alert`, labelled by its title. The base for every inline error state; troubleshooting goes between the message and the footer (error-display.mdx:7-33) | **S.** New. Departure, study-backed proposal: the message, #dc7b18 on #fefbf5, reads 2.95:1, under SC 1.4.3's 4.5:1, so it takes `--foreground`: §8.10 DC-A1, whose option B is ScrapeX's composition (ScrapeX/docs/DESIGN-SYSTEM-SOURCES.md:244). The support target is product-specific (§4.8) |

### 4.5 Data and structure

| Supabase component | Xadd-in counterpart | Variants · sizes | Metrics @96 DPI | State colours | Anatomy · behaviour | Cls · departure |
|---|---|---|---|---|---|---|
| **Card** packages/ui/src/components/shadcn/ui/card.tsx@86c813ec:5-65 | The update pane's facts card: a 1px FieldBorder frame round a FieldFill body, padding 12 · 10 · 12 · 12, square corners (UpdateRequiredView.cs:129-171); FileListDialog's recessed FieldFill box (FileListDialog.cs:97-103); the inspector's `.card`, radius 4 (EtlStyles.cs:75-90) | — | Radius 8, border 1, `shadow-xs`. Header py 16, px 16, `border-b`, gap 6; title 12px mono uppercase, semibold as an h3 in Studio; description 13px. Content py 16, px 16, `border-b` except the last; footer py 16, px 16 | `bg-surface-100` `text-card-foreground`; description `text-foreground-lighter` | Holds form sections, tables and sandwiched Admonitions (apps/design-system/content/docs/components/table.mdx@86c813ec:9; apps/design-system/content/docs/ui-patterns/forms.mdx@86c813ec:56) | **S.** The facts card's square corners and recessed FieldFill (#f7f7f7) against Card's raised `bg-surface-100`: no reason recorded. Shadows → DC-F6 |
| **Table · data grid** packages/ui/src/components/shadcn/ui/table.tsx@86c813ec:12-188; apps/design-system/content/docs/components/table.mdx@86c813ec:55-241; `--datatable-rowheight`: packages/ui/build/css/source/global.css@86c813ec:133-134 | `DataGridView`: rows 22, a 28 header in bold on ControlLight, a 40 row header, auto-sized columns, Windows selection colours (DataExplorerPanel.cs:134-178); Schema Guide grids, a 26 header over 22 rows (SchemaGuidePanel.cs:154-176); the Log Viewer's owner-drawn `ListView` (LogViewerPanel.cs:910-919); all developer-only or unreachable | One density, no size variant. Other densities in the checkout: `--datatable-rowheight` 28; Data Grid rows 44 under a 36 header (apps/design-system/registry/default/example/data-grid-demo.tsx@86c813ec:142-143); TreeView rows 28 | Head 40 h, px 16, 12px mono uppercase, wider tracking, medium weight (`heading-meta`). Cell padding 16, so a row is about 51.6 with its border. Body 13px | head `text-foreground-lighter` on `bg-200`, `border-b`; rows `border-b`, hover `bg-surface-200`, selected `bg-muted`, the same #f8f8f8 as hover and 1.06:1 against the card (:31-75) | Actions in the last column: one button plus an overflow menu; an empty-state row; sorting cycles unsorted, ascending, descending (table.mdx:115-203). Static data → Table; sorting and filtering → Data Table (table.mdx:237-241) | **P.** Selection, keyboard, clipboard and scrolling stay native (MBIXADDIN_GLOBAL_MAPPING.md:233-234, :429); styling is an add-in data profile (MBIXADDIN_GLOBAL_MAPPING.md:237-240, :430). Supabase governs the head type and colours, density, empty and loading rows and the action column → DC-C7 |
| **Worksheet table**: no Supabase counterpart | Excel `ListObject`, TableStyleMedium2, AutoFilter, a frozen top row, AutoFit skipped above 5000 rows (WorksheetRenderer.cs:42, :353-380; DataExplorerPanel.cs:500-509) | Excel table styles | Excel | Excel | Excel | **P** (MBIXADDIN_GLOBAL_MAPPING.md:236, :342). Supabase governs the header words only |
| **Separator** packages/ui/src/components/shadcn/ui/separator.tsx@86c813ec:8-24 | `HairLine` #ececec as the licence footer's top rule (DialogTheme.cs:52; LicenseActivationDialog.cs:253-258); `RowSeparator` #eeeeee between plan rows (DialogTheme.cs:64; LicenseActivationDialog.cs:432-434); the inspector tab bar's #ededed rule (EtlInspectorView.cs:133-138) | horizontal (default) · vertical | 1px across the full width or height. Menu separators run full-bleed across the 4px menu padding, 4 above and below (packages/ui/src/components/shadcn/ui/dropdown-menu.tsx@86c813ec:179) | atom `bg-border-muted`; dialog sections `bg-border` (packages/ui/src/components/shadcn/ui/dialog.tsx@86c813ec:228); menus and popovers `bg-border-overlay` | Decorative by default (:11-14) | **S.** At 150 % a hairline becomes 2px (half to even) |
| **KeyboardShortcut** packages/ui/src/components/KeyboardShortcut/KeyboardShortcut.tsx@86c813ec:3-66; apps/design-system/content/docs/components/keyboard-shortcut.mdx@86c813ec:9-60 | None: no shortcut is defined or shown (no KeyTip, ShortcutKeys or modifier handling anywhere in Xadd-in/mbiXaddin); ribbon KeyTips are Office's (P) | `pill` (default) · `inline` | pill 11px (8.25 pt), px 5, py 3, radius 4, border 1: 19 h. inline 11px | pill `text-foreground-light` `bg-surface-200/50` `border-border-muted`; inline `text-foreground/40` | On Windows, Meta reads 'Ctrl', and a combination containing a word is joined with spaces: 'Ctrl S', '⇧ Ctrl M' (:16-52). Pill for menus, tooltips and chips; inline in a button's right-hand slot, never inside its label (keyboard-shortcut.mdx:9-11, :44-60) | **S.** New; nothing needs it today |

### 4.6 Cross-cutting

| Supabase component | Xadd-in counterpart | Variants · sizes | Metrics @96 DPI | State colours | Anatomy · behaviour | Cls · departure |
|---|---|---|---|---|---|---|
| **focus-ring · focus-inset** packages/config/css/utilities.css@86c813ec:184-208; apps/design-system/content/docs/accessibility.mdx@86c813ec:28-80 | `FluentButton`: a white 1.5px dotted ring 2px inside a primary button, a 2px accent border on a secondary one, drawn whenever it is focused, mouse or keyboard (FluentButton.cs:97-101, :111-112). Lists and the plan picker show none (MBIXADDIN_GLOBAL_MAPPING.md:273) | `focus-ring` for buttons, inputs and most controls; `focus-inset` for dense or flush rows (accessibility.mdx:34-37) | Ring 2 outside a 2 offset, so it needs 4 round the control; focus-inset is a 2px band just inside the edge (outline 2 at −2). At 125 % the 2 stays 2 (half to even); at 150 % it is 3 | `--ring` is `--primary` at 55 % (#45cd8e8c), one colour for every variant. On the light page it reads #98e3c0, 1.47:1 against #fdfdfd; in dark #2e7a57, 3.55:1 | Keyboard focus only; never animated; never removed without a replacement (accessibility.mdx:73-80) | **S.** Colour → DC-F5. Where WinForms draws it, and when → DC-C8 |
| **Keyboard reach** apps/design-system/content/docs/accessibility.mdx@86c813ec:22-28, :107 | Mouse-only today: the licence plan picker (a `Panel`), the HWID box and its copy icon (`TabStop = false`) (LicenseActivationDialog.cs:187-210, :219-233, :648-654); FileListDialog's disclosure strip (FileListDialog.cs:105-117); the inspector's label tabs (EtlInspectorView.cs:157-169); the dialog X (MBIXADDIN_GLOBAL_MAPPING.md:271). Tab order is implicit everywhere (MBIXADDIN_GLOBAL_MAPPING.md:272) | — | — | — | Every interactive element is reachable by keyboard, and anything a mouse does a keyboard can do (accessibility.mdx:24, :107). Each control's key model comes from its native counterpart (G, as in the tab-strip row) | **S.** No departure proposed. Which controls, and how → DC-C13 |
| **Components under Windows high contrast**: none. Supabase has no forced-colours handling; ScrapeX logs the gap (ScrapeX/docs/DESIGN-SYSTEM-SOURCES.md:214) | Dialogs paint fixed colours; only the SystemColors panes follow high contrast (MBIXADDIN_GLOBAL_MAPPING.md:274) | — | — | — | — | **G.** Windows high-contrast mode (`SystemInformation.HighContrast`, `SystemColors`). Every owner-drawn component above falls back to SystemColors roles while it is on; §2 owns the colours |

### 4.7 Decision candidates

Each candidate lists its options with effort, risk, impact and maintenance. The recommended option is first and in bold. Every option that changes code carries its tests, the owner's rule.

#### DC-C1 · Dialog footer order and the default button

Supabase puts Cancel first and the action last, on the right (alert-dialog.mdx@86c813ec:88-91; apps/design-system/registry/default/example/form-patterns-sidepanel.tsx@86c813ec:787-800). Xadd-in's dialogs put the primary first (ModernDialog.cs:233-278; LicenseActivationDialog.cs:276-303), as the kept MessageBox fallback does (DialogHelper.cs:182-199). Supabase states no default-button rule.

| Option | Effort | Risk | Impact | Maintenance |
|---|---|---|---|---|
| **A.** Keep the Windows order and take Supabase's colours. The default (Enter) button is the painted primary, except in a destructive confirm, where the action is painted danger and Enter goes to Cancel | Small: ModernDialog's default rule, plus tests | Low | ModernDialog, LicenseActivationDialog | Low: one order, the same as the fallback |
| B. Supabase order, Cancel left and action right, in every owner-drawn dialog | Small: `LayoutButtons`, button definitions, tests | Medium: the Modern and Classic paths show one prompt in opposite orders | Every FluentDialog subclass | Medium: two orders to explain |
| C. Supabase order in owner-drawn pane footers only, Windows order in modal dialogs | Small | Medium: two rules | Future pane forms | Medium |

Why A: explicit, and consistent with the fallback that must stay (MBIXADDIN_GLOBAL_MAPPING.md:352). Departure reason: study-backed proposal, parity with the fallback. **Before:** 'Unsaved Work Detected' (UpdateCommand.cs:350-359) paints [Yes] filled and focuses [No], so Enter answers No, the answer that restarts Excel and loses the new workbooks. **After A:** the buttons name outcomes (DC-C12), [Restart without saving] is painted danger, [Cancel] holds the focus and Enter, and the MessageBox fallback shows the same order.

#### DC-C2 · Dialog button size and width

Supabase's dialog footers use size tiny (26 h) at the label's own width (alert-dialog.tsx@86c813ec:338, :351-385); ConfirmationModal uses medium block buttons. DC-F8 already proposes tiny for dialog footers, so this candidate settles the width. FluentButton is 84 × 28 fixed (DialogTheme.cs:103-106) and FileListDialog's OK is 96 × 30 (FileListDialog.cs:149-154). Measured Segoe UI advance widths, without kerning: at 9.5 pt, 'Discard changes' is 91px and 'Export to Sheet' 86px, wider than 84. At tiny (12px text, 10 padding each side, 1px borders) OK is 38 wide, Cancel 57, 'Keep editing' 89, 'Discard changes' 108 and 'Restart without saving' 140.

| Option | Effort | Risk | Impact | Maintenance |
|---|---|---|---|---|
| **A.** Tiny height (26), width from the label (px 10), with an 84 floor, in every FluentDialog, FileListDialog's OK included | Small: `AutoSize` with a minimum width; `LayoutButtons` uses preferred widths; tests on the measured labels | Low | Every dialog footer | Low |
| B. Pure tiny, no floor | Small | Low to medium: a 38px OK beside a 57px Cancel makes uneven pairs | Every dialog footer | Low |
| C. Keep 84 × 28 and truncate with an ellipsis | Trivial | Medium: hides the verb labels Supabase's copy rules ask for (copywriting.mdx@86c813ec:17-36) | None | Low |

Why A: the specific labels fit, short pairs stay even, and one rule replaces two sizes. Departure from S: the 84 floor, a study-backed proposal from the measured widths. **Before:** a 'Discard changes' button is clipped at both ends inside 84px, and FileListDialog's OK is the one 96 × 30 button. **After A:** it is 108 × 26 beside an 84 × 26 Cancel, and every dialog button follows the same rule. Edge: DC-C12's three outcome buttons need 145 + 8 + 103 + 8 + 84 = 348px, more than the 344px a small (384) dialog leaves between its 20px sides, so that dialog takes medium (DC-C10).

#### DC-C3 · Buttons inside task panes

The pane uses a native button on purpose (UpdateRequiredView.cs:187-200), and the audit files pane buttons under the task-pane profile (MBIXADDIN_GLOBAL_MAPPING.md:104).

| Option | Effort | Risk | Impact | Maintenance |
|---|---|---|---|---|
| **A.** Keep native buttons in panes (P). Supabase governs the words, order, spacing and loading text; position shows the leading action | None | Low | SimpleUpdateView, DataExplorerPanel | Low |
| B. FluentButton in panes, after fixing its background (paint the first opaque ancestor's colour) | Medium | Medium: transparent containers, DPI and focus cues to rebuild | Every pane button | Medium |
| C. Native button with `FlatStyle.Flat` and Supabase colours through `FlatAppearance` | Small | Medium: states half native, half ours | Pane buttons | Medium |

Why A: the only pane a Release user reaches has one button, and the audit's boundary holds. **Before and after A:** SimpleUpdateView's install button stays a Windows button, sized per DC-F8; Supabase's rules change only its words, sentence case 'Install update' and the busy label 'Installing update...' in place of 'Installing…', as §6.3 W2 has it (RibbonButtonView.cs:553-554; copywriting.mdx@86c813ec:186-191). Under B it would turn into a #72e3ad fill inside Excel's pane.

#### DC-C4 · Dialog dismissal, scrim and close control

Supabase's Dialog closes on an outside click or Escape, sits on a `bg-black/40` scrim and rests its X at `opacity-20` (dialog.mdx@86c813ec:13-15; dialog.tsx@86c813ec:48-62, :114-124); AlertDialog has neither outside dismissal nor an X (alert-dialog.tsx@86c813ec:147-193; alert-dialog.mdx@86c813ec:98). FluentDialog buzzes on an outside click, has no scrim, and paints on every dialog an X that is not a tab stop; in ModernDialog, X or Escape returns Cancel (FluentDialog.cs:12-14, :190-320; ModernDialog.cs:95-100; MBIXADDIN_GLOBAL_MAPPING.md:271).

| Option | Effort | Risk | Impact | Maintenance |
|---|---|---|---|---|
| **A.** Keep Windows modality: the buzz (its motion is DC-M5) and no scrim. Take Supabase's split: an X on Dialog-type windows (FileListDialog, LicenseActivationDialog), none on AlertDialog-type ones (ModernDialog). The X becomes a tab stop, rests in `text-foreground-lighter`, the legacy name of `--tertiary-foreground` (5.40:1 light, 6.52:1 dark, §8.4), and turns `text-foreground` on hover, with no red tile. Escape answers the safe choice, and callers test for the action's own result, never for 'not Yes' | Small: a per-subclass switch, X painting and focus, caller checks, tests | Low | FluentDialog, ModernDialog, the ShowConfirm callers | Low |
| B. Supabase dismissal: an outside click closes Dialog-type windows, the buzz stays on AlertDialog-type ones, the X rests at `opacity-20` | Medium | Medium: a click into Excel throws away dialog input, unlike any other Windows modal; the idle X reads 1.59:1 | FluentDialog's hook | Medium |
| C. Status quo | None | The Escape edge below stays | None | Low |

Why A: it keeps the Windows modal contract and the hook's tested behaviour, takes Supabase's line between dismissible dialogs and decisions, and keeps the X readable. Departure reasons, study-backed: Windows disables a modal's owner rather than dimming it, and the MessageBox fallback has neither scrim nor outside dismissal; the idle X at `opacity-20` reads 1.59:1 in light, under SC 1.4.11's 3:1. **Before:** in 'Unsaved Work Detected', Escape or the X returns Cancel, the caller reads 'not Yes' and restarts Excel, losing the new workbooks (UpdateCommand.cs:350-359), while the Classic MessageBox ignores Escape on a Yes/No box. **After A:** that dialog has no X, Escape means Cancel and Cancel stops the restart, and a click on Excel still shakes the box.

#### DC-C5 · Transient feedback in Excel (the toast analogue)

Supabase never lets a toast be the only feedback for a failure (sonner.mdx@86c813ec:66-72), and ScrapeX moved a sheet's save failure from a toast into the sheet's footer (ScrapeX/docs/DESIGN-SYSTEM-SOURCES.md:254). Xadd-in already has a transient channel, the status bar (StatusBarService.cs:100-144, :318-346), and a persistent one, the ribbon notifications (NotificationUi.cs:144-211).

| Option | Effort | Risk | Impact | Maintenance |
|---|---|---|---|---|
| **A.** No toast component. Progress and finished work go to the status bar; things to read later go to the notifications menu; failures the user must act on go inline (Admonition or ErrorDisplay) or to a dialog | None to small: a written routing rule | Low | None in code | Low |
| B. An owner-drawn toast window with Sonner's metrics, owned by Excel's window, bottom right, non-activating | High: window class, stacking, monitors, DPI, timers, activation, accessibility | Medium to high: stolen focus and z-order against Excel | New infrastructure | High |
| C. Windows notifications (tray balloon or Windows toast) | Medium | Medium: the OS can suppress them, they leave Excel, and a toast needs an app identity | A new dependency | Medium |

Why A: engineered enough, and in line with Supabase's own rule. **Before and after A:** a user export ends with the status bar's text bar reaching 100 % and clearing; that stays, and a failure such as a protected workbook shows in a dialog (DataExplorerPanel.cs:408-412; WorksheetRenderer.cs:164-167), never only as a passing line. Under B a 4 s card would also appear at Excel's bottom right.

#### DC-C6 · Tabs: one implementation

Three implementations exist (MBIXADDIN_GLOBAL_MAPPING.md:134), and none is reachable in Release: the Console group shows only in developer mode (mbiXRibbon.cs:125), and the User Guide has a handler but no ribbon control (mbiXRibbon.cs:1235-1243).

| Option | Effort | Risk | Impact | Maintenance |
|---|---|---|---|---|
| **A.** Smallest fix now: native `TabControl` where pages exist (Schema Guide); the inspector's strip becomes focusable, with the TabControl keyboard model and Supabase's recipe (13px, a 2px `border-foreground` underline, `text-foreground-lighter` when inactive) | Small to medium | Low | Two developer-only views | Low |
| B. One shared owner-drawn tab strip (Supabase Tabs, focusable, TabControl keyboard model) on every surface | Medium | Medium: keyboard and UI Automation to build and test | ETL, Schema Guide, future panes | Medium: one component |
| C. Keep all three | None | The keyboard gap stays | None | High: three ways to change |

Why A: it removes the keyboard gap at the smallest cost; B becomes right when a Release surface needs tabs. **Before:** a keyboard user in the ETL inspector cannot reach 'Info', and the active tab is underlined in Fluent blue. **After A:** Tab reaches the strip, the arrows switch Console and Info, and the underline is `border-foreground`.

#### DC-C7 · Grid density and selection

Supabase's Table row is about 51.6 under a 40 head (table.tsx@86c813ec:18, :72, :155); it also defines `--datatable-rowheight` 28 (global.css@86c813ec:133-134) and Data Grid rows of 44 under 36 (data-grid-demo.tsx@86c813ec:142-143). Xadd-in uses 22 under 28 (DataExplorerPanel.cs:161, :177), the audit's compact profile (MBIXADDIN_GLOBAL_MAPPING.md:240), and DC-F8 proposes 28px list rows in panes. Both grids are developer-only or unreachable today. Rows that fit in 588px of grid (HostControl's design height, 700, less the 62 toolbar and the 50 footer: HostControl.Designer.cs:17): 22 under 28 → 25; 28 under 36 → 19; 44 under 36 → 12; 51.6 under 40 → 10.

| Option | Effort | Risk | Impact | Maintenance |
|---|---|---|---|---|
| **A.** `--datatable-rowheight` 28 under a 36 header, with Supabase's head type and colours; selection stays Windows Highlight | Small | Low: 6 fewer rows | Data Explorer and Schema Guide grids | Low |
| B. Keep 22 under 28 and take only the head type and colours | Small | None | Same | Low |
| C. Supabase Table density, about 52 under 40 | Small | Medium: 60 % fewer rows in a narrow pane | Same | Low |

Why A: a density Supabase defines for data tables, and the same 28 as DC-F8's rows. Selection stays native because Supabase's selected tint equals its hover and reads 1.06:1 (departure, study-backed proposal). **Before:** the 200-row preview shows 25 rows under bold system-font headers on ControlLight. **After A:** 19 rows of 28 under 12px uppercase heads in `text-foreground-lighter`, with the selected cell still in Windows Highlight.

#### DC-C8 · Focus indicator on owner-drawn controls: where and when

DC-F5 picks the ring's colour; this candidate picks where it is drawn and when. Supabase uses focus-ring, a 2px ring outside a 2px gap, on buttons and inputs, the InputGroup shell included, and focus-inset on dense rows (accessibility.mdx@86c813ec:34-37; input-group.tsx@86c813ec:60). A WinForms control paints only inside its own bounds, and FluentButton draws its cue whenever it is focused, mouse or keyboard (FluentButton.cs:97).

| Option | Effort | Risk | Impact | Maintenance |
|---|---|---|---|---|
| **A.** Supabase's geometry inside the control: each owner-drawn control reserves a 4px focus band inside its bounds and paints the 2px gap (in the parent's colour) and the 2px ring there; dense list rows take focus-inset; all drawn only while `ShowFocusCues` is true, the WinForms counterpart of `:focus-visible`. Two 4px bands make Supabase's 8px gap between footer buttons | Small to medium: DialogTheme's button metrics, the field shell, the picker, tests | Low: layouts shift by the band, which is set in one place | FluentButton, the field shell (DC-C9), the plan picker and list | Low |
| B. focus-inset everywhere, inside the visible shape | Small | Medium: on a filled primary button the ring sits on the green fill and nearly vanishes | Same | Low |
| C. Keep today's cues and add a 2px accent border to custom lists | Small | Low | Inconsistent across controls, and shown on mouse focus too | Medium |

Why A: it keeps Supabase's geometry and rule exactly, and the band widens each button's target by 4px per side, as Supabase's hit areas do. Departure reason for drawing inside the bounds: gap, since WinForms has nowhere else to paint. **Before:** in LicenseActivationDialog, Tab onto Cancel thickens its border to 2px green, Tab onto Send shows a white dotted ring inside the green fill, and a mouse click shows the same cues. **After A:** both show the same ring outside a 2px gap, in DC-F5's colour, only after a keyboard move; the plan list's focused row shows the inset band. Edge: a click in the 8px between two buttons now lands on one of them.

#### DC-C9 · Text-field shell

Supabase's InputGroup shell owns border, hover, focus and error, with a transparent input inside (input-group.tsx@86c813ec:35-79, :161-205). Xadd-in's HWID field already wraps a borderless TextBox in a painted host (LicenseActivationDialog.cs:168-210), and the audit keeps the TextBox native (MBIXADDIN_GLOBAL_MAPPING.md:117).

| Option | Effort | Risk | Impact | Maintenance |
|---|---|---|---|---|
| **A.** One shared shell round a native TextBox for owner-drawn dialogs: 34 h, radius 6, `border-control` → `border-control-hover` on hover and focus, the focus ring per DC-C8, invalid `bg-destructive-200` `border-destructive-400` with the error line below; panes keep the plain TextBox | Medium: one control with DPI, RTL, focus events and tests | Low to medium | LicenseActivationDialog now, every later dialog field | Low: one shell replaces per-dialog painting (DRY) |
| B. Plain TextBox everywhere, Supabase colours through `BackColor` and `ForeColor` only | Small | Low | Every field | Low; the border stays Windows' |
| C. The shell everywhere, panes included | Medium to high | Medium: the pane transparency problem FluentButton hit | Every field | Medium |

Why A: DRY, with native editing kept. **Before:** the HWID field is painted by LicenseActivationDialog alone, radius 3, 32 high, in a green border. **After A:** it is the shared shell at 34 and radius 6 in `border-control`, and the next dialog field reuses it instead of painting its own.

#### DC-C10 · Dialog widths

Supabase's sizes are 320 · 384 · 512 · 576 · 768 (dialog.tsx@86c813ec:65-91), AlertDialog defaults to 384 (alert-dialog.tsx@86c813ec:122-145), and Studio mostly uses medium for Dialog and small for AlertDialog (a tally over apps/studio at the pin). Xadd-in: ModernDialog fits its text between 350 and 550 (ModernDialog.cs:31-32, :144-158); LicenseActivationDialog is 430 (LicenseActivationDialog.cs:147); FileListDialog is 600 (FileListDialog.cs:93).

| Option | Effort | Risk | Impact | Maintenance |
|---|---|---|---|---|
| **A.** Snap to Supabase sizes: ModernDialog small 384, medium 512 when the text or the buttons need it; LicenseActivationDialog medium 512; FileListDialog large 576 | Small to medium: relayout, and retest the visual-test dialogs, the Arabic one included (DialogHelper.cs:211-271) | Low to medium: text reflows | Three dialogs | Low: named sizes |
| B. Keep today's widths | None | None | None | Medium: three private widths |
| C. Snap ModernDialog only | Small | Low | The most frequent dialog | Medium |

Why A: named sizes as one source of truth, scaled with DPI. **Before:** a two-line warning is laid out anywhere from 350 to 550 wide, by its text. **After A:** it is 384, or 512 for long text or the three-button confirm (DC-C2), and FileListDialog goes from 600 to 576 with its 148px list cap unchanged.

#### DC-C11 · The first-run setup group (owner preference)

The owner asked on 2026-11-29 for a separate setup group that shows at the first install and disappears afterwards, instead of changing an existing group. Today the ribbon keeps `btnSyncIcons` inside group2 'mbiX add-in' and hides its two siblings and every other group (mbiXRibbon.cs:307-418); a fresh install is detected by the missing icon manifest, and the ribbon returns on any terminal icon state, Error included, or after 30 s (BootPresentation.cs:38, :66-93). What the group does when setup does not finish is §5 DC-P6, and how it leaves is DC-M11; §9 merges the three.

| Option | Effort | Risk | Impact | Maintenance |
|---|---|---|---|---|
| **A.** A new group, `grpFirstRunSetup` holding `btnFirstRunSetup` (§7 R7), hidden in the Designer and placed last on the RateX tab, after grpConsole (mbiXRibbon.Designer.cs:177-187), shown alone at first run: one button carrying the first-run caption and its progress; every other group hidden whole; group2 untouched. On success (Succeeded, UpToDate) the setup group hides and the rest returns in one update (DC-M11 A). On Error, Cached, offline or the 30 s backstop the rest returns and the setup group stays, as 'Retry setup' or with its bar, until a later success (DC-P6 A). A required update reveals the full ribbon at once | Small to medium: a Designer group and button; IconCommand's first-run branch moves to it (IconCommand.cs:318-338); the per-control sibling hiding goes; one more exit rule | Low: today's exits plus one. Being last, the group leaves without moving any group to its left (that Office keeps the other groups' sizes when it goes is to verify) | mbiXRibbon's boot code; Xadd-in/tests/UI.Tests/BootPresentationTests.cs; Xadd-in/tests/Sync.Tests/FirstRunCaptionWiringGuardTests.cs; Xadd-in/tests/Icon.Tests/StateIconCoverageTests.cs | Lower: one hide list instead of two |
| B. A new group shown beside the full ribbon, nothing hidden | Small | Medium: the other groups show blank placeholders until the icons arrive, the picture the code calls confusing (mbiXRibbon.cs:274-277, :312-316) | The ribbon only | Low |
| C. A new group whose button opens a 'Setting up' pane view with a drawn Progress bar and SuccessCheck steps | Medium to high | Medium: a pane on the very first launch, one per window | A new view and its wiring | Medium |

Why A: exactly what the owner asked, with the tested exits and less bookkeeping. **Before:** a fresh install shows the 'mbiX add-in' group holding one button that reads 'Setting Up mbiX... [■■■■□□□□□□] 40%', with the update and assets buttons hidden, and that same button later becomes the icon-sync button. **After A:** the tab shows only the setup group, its one button and its progress; 'mbiX add-in' is never touched; when the icons finish, the setup group disappears and every group comes back in the same update; if they fail, or are still downloading at 30 s, every group comes back and the setup group stays at the right-hand end until a later success; once an icon set exists, later launches never show it. Edges:
- No image exists yet: icons_map.json maps `firstrun` to an empty name (Xadd-in/Icons/icons_map.json:118) and a fresh install has no icon files, so the setup button needs an Office built-in image (`OfficeImageId`, the 'Mso:' convention at Xadd-in/mbiXaddin/Core/Entities/RibbonControlEntity.cs:249) or an embedded one.
- A required update during the first run: the lock outranks the first-run caption (RibbonButtonView.cs:736-760), so today the one visible button reads 'Icons Locked' while 'Critical Update' sits hidden in group2 until the reveal, which leaves the user an instruction and no control to act on (the code ranks the lock first for exactly that reason: RibbonButtonView.cs:736-746). Under A the reveal comes at once, so 'Critical Update' is reachable; a second update button inside the setup group would duplicate a control.
- An offline first run reveals on Error or at the backstop, and the ribbon returns with no icons; under A the setup group stays with 'Retry setup' (DC-P6 A).
- At the 30 s backstop the download may still be running; under A the setup group keeps its bar until the lane ends (DC-P6 A).
- Label length: a Large button wraps its label under a 32px image, so the bar may land on a second line; a Regular button keeps it on one line beside a 16px image.

#### DC-C12 · Which confirmation dialogs to build

Supabase routes confirmations to AlertDialog, to ConfirmationModal for more context, or to TextConfirmDialog for irreversible deletes (dialog.mdx@86c813ec:19-25; apps/design-system/content/docs/fragments/text-confirm-dialog.mdx@86c813ec:7-11), and labels name the outcome (apps/design-system/content/docs/fragments/confirmation-modal.mdx@86c813ec:63-68). Xadd-in has only ShowConfirm (DialogHelper.cs:111-120), and the audit lists destructive actions as pending (MBIXADDIN_GLOBAL_MAPPING.md:103).

| Option | Effort | Risk | Impact | Maintenance |
|---|---|---|---|---|
| **A.** The AlertDialog shape only, as an extension of ModernDialog: an action variant (primary · danger · warning) and outcome-named labels instead of Yes and No. ConfirmationModal and TextConfirmDialog wait for a Release action that needs them | Small to medium | Low | The ShowConfirm callers | Low |
| B. All three now | High | Medium: code with no caller | New dialogs | High |
| C. Keep Yes and No | None | Medium: a question's polarity decides what Yes means | None | Low |

Why A: the smallest change that names outcomes. **Before:** 'Excel is Running' offers Yes, No and Cancel and explains them in a bulleted message, with 'Yes' (force close, unsaved work may be lost) as the filled button (UpdateService.cs:539-544); AlertDialog allows no list (alert-dialog.mdx@86c813ec:109). **After A:** one paragraph states the consequence, and the buttons read [Close them and update] in danger, [Update anyway] and [Cancel] (words: §6.3 W7) in a medium dialog (DC-C2). The developer-only Data Explorer's silent sheet replacement (DataExplorerPanel.cs:476, :495) is §5 DC-P3's question. If the owner wants it asked (DC-P3 B), the action is [Replace sheet] in `danger`, Supabase's variant for deleting data (apps/design-system/content/docs/components/button.mdx@86c813ec:80-84), because a replace deletes the old sheet before it writes the new one (WorksheetRenderer.cs:171-174); Supabase's `warning` example is an update that overwrites a branch's modified edge functions (apps/design-system/registry/default/example/alert-dialog-warning.tsx@86c813ec:22-30).

#### DC-C13 · Keyboard reach for the mouse-only controls

Supabase requires every interactive element to be reachable by keyboard (accessibility.mdx@86c813ec:24, :107) and leaves the key models to Radix (ScrapeX logs the gap: ScrapeX/docs/DESIGN-SYSTEM-SOURCES.md:218). In the licence dialog, the one Release form, Tab reaches only 'Visit website…', Cancel and Send: the plan picker is a `Panel`, and the HWID box and the copy icon have `TabStop = false` (LicenseActivationDialog.cs:197, :219-233, :653). The default plan is the highest-priced one, and Send puts it in the request (LicenseActivationDialog.cs:114, :360-367, :542-553).

| Option | Effort | Risk | Impact | Maintenance |
|---|---|---|---|---|
| **A.** Make each one a tab stop with its native counterpart's keys: the picker takes the combo-box model (Alt+Down or F4 opens, the arrows move, Enter commits, Escape closes); the copy icon and FileListDialog's strip take Space and Enter; the X follows DC-C4; tab order set explicitly in reading order; focus per DC-C8 | Small to medium: key handling in three controls, `TabIndex`, a test per key path | Low | LicenseActivationDialog, FileListDialog | Low |
| B. Replace them with native controls: an owner-drawn `ComboBox` for the picker, a `Button` for copy, a native toggle for the strip | Medium | Medium: the closed picker loses its two-line look and the native border returns | Same | Low |
| C. Status quo | None | A keyboard user cannot choose a plan or copy the Device ID | None | Low |

Why A: it meets Supabase's rule with the smallest change and keeps the look the dialog was built for; the inspector's tabs are DC-C6. The list half already works from the keyboard: it is a native ListBox that takes focus when the popup opens and answers Enter and Escape (LicenseActivationDialog.cs:309-344), so the closed box needs only a tab stop, its opening keys and an accessible role of ComboBox whose value is the chosen plan (§8.7). The audit keeps owner-drawn implementations platform-specific (MBIXADDIN_UI_AUDIT.md:1114), and its native list keeps existing ComboBoxes native rather than asking for custom ones to be converted (MBIXADDIN_GLOBAL_MAPPING.md:326-332). §8.10 DC-A4, which recommended B, is merged here (§9). **Before:** a keyboard user opens the licence dialog, cannot reach the plan list or the copy icon, and Send asks for the highest-priced plan. **After A:** Tab moves through the Device ID, the copy icon (Space copies and the check shows) and the plan picker (Alt+Down opens it, the arrows and Enter pick), then 'Visit website…', Cancel and Send.

### 4.8 Unresolved

- Padding and font of the Button and Input sizes medium, large and xlarge: constants.ts is outside the sparse checkout, and ScrapeX records only the heights and the tiny and small rows.
- Whether a WinForms `ToolTip` shows over a disabled control, which the disabled-reason pattern needs in dialogs: a spike before adopting it.
- Where keyboard focus goes when the focused button is disabled for loading. Supabase forces disabled; ScrapeX departs with a control-in-flight rule (ScrapeX/docs/DESIGN-SYSTEM-SOURCES.md:250). SimpleUpdateView disables its focused install button (UpdateRequiredView.cs:227-229).
- Whether showing a task pane should move keyboard focus into it, as a Sheet focuses its first child.
- How raw-pixel pane views scale under HostControl's font auto-scaling (HostControl.Designer.cs:14-15), and whether views that call `Scale` themselves, like SimpleUpdateView, are then scaled twice: not measured at 125 or 150 %.
- Whether a first run interrupted mid-download shows the setup group again: the test is the icon manifest (BootPresentation.cs:46-66), and when the manifest is written relative to the files was not checked.
- Whether the required-update lock stops the icon lane during a first run, which decides whether the reduced ribbon waits for the 30 s backstop (RibbonButtonView.cs:736-740; BootPresentation.cs:76-93).
- Ribbon label case: Supabase's sentence case (copywriting.mdx@86c813ec:231) against Office's title case ('Setting Up mbiX...', 'Critical Update'). Taken up in §6 DC-W1, with 'Setup' and 'Setting up...' for the setup group (§6.3 W3).
- Shortcut notation, 'Ctrl S' in Supabase's Windows rendering against 'Ctrl+S' in Windows menus. §6.1 applies Supabase's form (S) once a shortcut exists; ribbon KeyTips stay Office's (§8.10 DC-A5).
- The radius Windows 11 draws for `DWMWCP_ROUNDSMALL` is set by the OS and was not checked against rounded-lg 8.
- Office's dark and black themes against Supabase's dark theme for owner-drawn components: §2.
- In-pane menus (`ContextMenuStrip` with a renderer): none exist; decide when one is needed.
- The support target behind ErrorDisplay's 'Need help?' and AlertError's 'Contact support': Xadd-in's licence dialog uses WhatsApp ('Send') and 'Visit website…' (LicenseActivationDialog.cs:260-298).
- The unit and DPI behaviour of the task pane's 420 and 350 widths, which Office owns.
- Whether the inspector's HTML components (`EtlStyles` card, badge, alert, progress bar) are restyled at all: a developer-only tool (MBIXADDIN_GLOBAL_MAPPING.md:317) whose IE engine takes no CSS variables (MBIXADDIN_UI_AUDIT.md:893; EtlStyles.cs:24).

## 5. Patterns and states

Supabase at pin 86c813ec is the reference for every pattern below. This section maps each rule of Supabase's six ui-pattern pages (layout, modality, forms, empty states, tables, navigation) onto Xadd-in's three drawn surfaces: a task-pane view, a FluentDialog and the ribbon. It then walks the five flows an Excel add-in lives by, and the states of the first-run setup group the owner asked for in this run. Nothing here is decided. Every choice the evidence does not settle is a decision candidate in §5.14, and nothing is built before the owner approves.

**Conventions.** Classes as in §4: **S** Supabase covers it; **G** Supabase is silent and the named platform source covers it; **N** no source is chosen yet, so it is a decision candidate; **P** Windows or Office draws it, and the row says what Supabase still governs (the native boundary is Xadd-in/docs/design-system/MBIXADDIN_GLOBAL_MAPPING.md:324-343). A bare file name repeats the full path given earlier in the same section (§5 here, §6 below), and a bare `:line` under a Source line points into that Source file. **(dev)** marks a surface only a developer build shows: the Console group, home of Data Explorer, the ETL inspector and the log viewer, is hidden in the Release build (Xadd-in/mbiXaddin/mbiXRibbon.cs:116-125; Xadd-in/mbiXaddin/Infrastructure/Logging/LogSinks.cs:46-57). A Release user reaches the ribbon, the dialogs and one task pane, the required-update view (Xadd-in/mbiXaddin/Infrastructure/Update/UpdateService.cs:660-662).

### 5.1 Where each Supabase pattern lands

| Supabase pattern | Xadd-in surface | Cls |
|---|---|---|
| Page: PageContainer, PageHeader, PageSection (apps/design-system/content/docs/ui-patterns/layout.mdx@86c813ec:6, :150-156) | A view inside the one task pane per Excel window, docked right at 420 px (Xadd-in/mbiXaddin/UI/TaskPane/TaskPaneManager.cs:52-53, :302-304); the update view opens at 350 (UpdateService.cs:660-662) | S for the view; P for the frame, caption and close, which Office draws |
| Sheet, a modal side panel (apps/design-system/content/docs/ui-patterns/modality.mdx@86c813ec:62-74) | None. The task pane is docked and non-modal | S; departure, gap: Office has no modal side panel |
| AlertDialog, ConfirmationModal, TextConfirmDialog, Dialog (modality.mdx:31-58) | FluentDialog: ModernDialog through DialogHelper, FileListDialog, LicenseActivationDialog; MessageBox is the kept fallback (Xadd-in/mbiXaddin/Infrastructure/UI/FluentDialog.cs:1-19; Xadd-in/mbiXaddin/Infrastructure/UI/DialogHelper.cs:64-69; MBIXADDIN_GLOBAL_MAPPING.md:341, :352) | S; the MessageBox fallback is P, drawn by Windows |
| Sonner toast (apps/design-system/content/docs/components/sonner.mdx@86c813ec:61-74) | None. Transient: the Excel status bar (Xadd-in/mbiXaddin/Infrastructure/UI/StatusBarService.cs:100-144). Persistent: the notifications menu (Xadd-in/mbiXaddin/UI/Notifications/NotificationUi.cs:144-211) | N → §4 DC-C5; the status bar and the menu are P |
| NavMenu and page titles (apps/design-system/content/docs/ui-patterns/navigation.mdx@86c813ec:10-37) | Ribbon tabs, groups and menus (Xadd-in/mbiXaddin/mbiXRibbon.Designer.cs:35-86) | P: Office draws the ribbon; Supabase governs its words |
| Table, Data Table, Data Grid (apps/design-system/content/docs/ui-patterns/tables.mdx@86c813ec:10-70) | Excel ListObject output (Xadd-in/mbiXaddin/Infrastructure/Engines/WorksheetRenderer.cs:353); DataGridView and ListView previews (dev) | S in panes; P for the ListObject, which Excel draws |

### 5.2 Layout

Source: apps/design-system/content/docs/ui-patterns/layout.mdx@86c813ec.

| Rule | Task pane | Dialog | Ribbon | Cls |
|---|---|---|---|---|
| Build pages from PageContainer, optional PageBreadcrumbs and PageNav, PageHeader when a title block helps, and PageSection (:6, :150-156) | One view is one page: an optional header, then titled sections. Today each view hand-builds its TableLayoutPanels, e.g. the update view's status sheet (Xadd-in/mbiXaddin/UI/TaskPane/Views/UpdateRequiredView.cs:1-21, :76-105) | Not a page: title, body, footer (§4) | — | S |
| Breadcrumbs first, sub-navigation directly under them, and a parent with sub-navigation drops its header (:12-22) | Views are flat and shown one at a time, so there is nothing to crumb. A view with sub-views puts its switcher top left, first under Office's caption, as the ETL inspector's 'Console' and 'Info' do (Xadd-in/mbiXaddin/UI/TaskPane/Views/EtlInspectorView.cs:52) (dev) | — | Office's tab, group and control are the hierarchy | S, not applied (gap: no hierarchy); P on the ribbon |
| Width by content: `small` 768, `default` 1200, `full`; `small` for settings and forms (:23-31; packages/ui-patterns/src/PageContainer/index.tsx@86c813ec:9-19) | 420 px, 350 for the update view, and the user can drag it (TaskPaneManager.cs:53, :303-304; Xadd-in/mbiXaddin/Infrastructure/Update/UpdateService.cs:660-662). Every view is narrower than `small`, so every view follows `small`: one column, vertical fields | Fixed per dialog (§4 DC-C10) | — | S; departure, gap: Office owns the pane width |
| PageHeader meta only when it helps (:33-36) | The update view's heading repeats the one enabled control, 'Critical Update' (Xadd-in/mbiXaddin/Core/UI/RibbonButtonView.cs:486-506): it helps. A list with a filter row needs none | — | — | S |
| Put actions where the user already looks; a list's actions sit at the right of its filter row (:37-47) | Data Explorer keeps 'Export to Sheet' in its toolbar beside the table picker (Xadd-in/mbiXaddin/UI/TaskPane/Views/DataExplorerPanel.cs:81-117) (dev) | Footer | A run shows its state on the control that started it, as label and ScreenTip (RibbonButtonView.cs:22-53). The status bar sits at the far edge of the window, which is why the owner wanted every click answered by a dialog (Xadd-in/mbiXaddin/Core/UI/CommandDialogCopy.cs:19-25) | S |
| Several sections and no header title: label each with PageSectionTitle and PageSectionDescription (:49-52) | The update view's 'WHAT'S NEW' label (RibbonButtonView.cs:530); words in §6 | FileListDialog's collapsible header (Xadd-in/mbiXaddin/Infrastructure/UI/FileListDialog.cs:221-264) | Group labels are Office's section titles; their case is DC-W1 | S; P on the ribbon |
| Patterns: settings single column at `small` (:58-72); list with a filter row and a table (:84-106); detail with horizontal sections (:108-110); `full` for logs and code (:122-124); mixed child widths (:136-138) | Settings and detail views follow `small`; a list view follows the list pattern (Data Explorer) | — | — | S. `full` lands on the log viewer's own 1400 × 820 window (Xadd-in/mbiXaddin/UI/TaskPane/Views/LogViewerPanel.cs:1603-1619) (dev) |

### 5.3 Modality

Source: apps/design-system/content/docs/ui-patterns/modality.mdx@86c813ec.

| Rule | Task pane | Dialog | Ribbon | Cls |
|---|---|---|---|---|
| Modal elements interrupt, so use them sparingly: to confirm, to collect an ephemeral form, to slow the user before a destructive action (:6-12) | Never modal | A dialog also answers every click on the five state buttons, success and 'nothing to do' included: the owner's decision of 2026-08-08 (CommandDialogCopy.cs:19-25) | — | S; departure, owner preference → DC-P4 |
| Dialogs for short, focused tasks; sheets for longer forms and detailed views (:19, :64-66) | Takes the sheet's jobs (multi-field forms, settings, detailed views) without being modal | Short tasks only; licence activation is one (Xadd-in/mbiXaddin/Infrastructure/UI/LicenseActivationDialog.cs:156-290) | — | S; departure, gap: Office has no modal side panel |
| The header and the confirm button repeat the entry point's action; no subtitle or admonition unless needed; clear labels and working keys (:25-27) | — | CommandDialogCopy titles carry the action, e.g. 'Couldn't check for updates' (CommandDialogCopy.cs:178-191). Broken by DialogHelper's default titles 'Information', 'Error', 'Warning', 'Success', 'Confirm' (Xadd-in/mbiXaddin/Infrastructure/UI/DialogHelper.cs:79-89, :117) and by 'Notification' on every notice (Xadd-in/mbiXaddin/UI/Notifications/NotificationUi.cs:316-318) | — | S |
| AlertDialog for a critical confirmation in one short paragraph, TextConfirmDialog for highly destructive actions, ConfirmationModal for extra context, Dialog for bespoke flows (:31-58) | — | Only ShowConfirm with MessageBox button sets (DialogHelper.cs:112-120; Xadd-in/mbiXaddin/Infrastructure/UI/ModernDialog.cs:284-288) | — | S → §4 DC-C12 |
| Sheets slide in from the right, group header, sections and footer, and are modal (:67-68, :74) | Docked right by default (TaskPaneManager.cs:304); the user can move it; never modal. Header, sections and footer still shape the view | — | — | P: Office owns docking and modality; Supabase governs the view's structure |
| Dirty form dismissal: keep every way out; clean closes at once; dirty asks, 'Keep editing' or 'Discard changes'; Cancel goes through the same guard; never block route changes (:80-99) | No view holds edits today. Whether Office lets a pane's close be cancelled is unresolved; until then a pane form saves as it goes or lives in a dialog | Escape and the close button already pass through one hook, OnCloseRequested (Xadd-in/mbiXaddin/Infrastructure/UI/FluentDialog.cs:11, :55, :67): the guard goes there. A click outside buzzes instead of dismissing (FluentDialog.cs:12-14, :76-77) | — | S; the outside click is G: Windows disables a modal dialog's owner window, so a click on it never closes the dialog (the buzz hooks exactly that click, FluentDialog.cs:12-14) |

### 5.4 Forms

Source: apps/design-system/content/docs/ui-patterns/forms.mdx@86c813ec.

| Rule | Task pane | Dialog | Ribbon | Cls |
|---|---|---|---|---|
| Page forms: PageSection and Card, FormItemLayout `flex-row-reverse` (:8-10). Side panels: `horizontal` when wide, `vertical` at `sm` or below (:19-21, :49-52) | 420 px is narrow, so `vertical`: label row, control, error, description, 8 px apart (packages/ui-patterns/src/form/Layout/FormLayout.tsx@86c813ec:46, :96, :118-122). `flex-row-reverse` needs a control column of 50 % (FormLayout.tsx:247-251) | `vertical`; the licence dialog places its captions by hand (LicenseActivationDialog.cs:154-170, :216) | The region drop-down is Office's | S; P on the ribbon |
| Field arrays: one row per value or pair; validation in the schema or a shared helper, never in the row component; a custom row for mixed controls (:30-43) | None today. Row rules live in Core, shared with ingestion, as ValidationOrchestrator already shares SmartConverter (Xadd-in/mbiXaddin/Core/Validation/ValidationOrchestrator.cs:28-37) | Same | — | S |
| Always FormItemLayout (:47). FormControl (:54) and form ids (:64) are react-hook-form wiring | One shared label, control, error and description layout (§4.2) | Same | — | S; FormControl and form ids web-specific |
| Cards group a form's sections; actions sit in CardFooter (:56) | The update view's facts card (Xadd-in/mbiXaddin/UI/TaskPane/Views/UpdateRequiredView.cs:140-153) with the install button under it | Footer | — | S |
| Dirty state: Cancel appears, and Save enables, only once something changed (:58) | Applies to the first editable view | Applies to the first editable dialog | — | S |
| Feedback by scope: field errors beside the field, a failed submit near the actions, a toast only for non-blocking work or when the surface has gone (:60) | §5.11 | §5.11 | §5.11 | S |
| Loading on the submit button: spinner, disabled, label kept (:62; packages/ui/src/components/Button/Button.tsx@86c813ec:212, :257-265) | The install button disables and reads 'Installing…' (UpdateRequiredView.cs:227-229); its words are §6 W2 | Same rule | State buttons disable and show a loading label, e.g. 'Syncing Data...' (RibbonButtonView.cs:167, :380-381) | S |

### 5.5 Empty states

Source: apps/design-system/content/docs/ui-patterns/empty-states.mdx@86c813ec.

| Rule | Task pane | Dialog | Ribbon | Cls |
|---|---|---|---|---|
| An empty state says nothing is there and, ideally, offers an action (:6) | 'No data tables found.' offers nothing (DataExplorerPanel.cs:254-256) (dev) | The plan picker: 'No plans available — see our website' (LicenseActivationDialog.cs:389-394) | The notifications menu stays visible, greyed, with ScreenTip 'No notifications' and a SuperTip saying when it lights up (NotificationUi.cs:157-169); no action is needed | S |
| Two cases: initial (nothing yet) and zero results (after a search or filter) (:12-15) | Data Explorer has only the initial case; the log viewer's filter gives zero results, 'No entries match the current filter.' (LogViewerPanel.cs:1275) (dev) | — | — | S |
| Mind the path to an empty state and its layout shift; it usually follows a loading state (:17-19, :35) | Data Explorer hides its content while it loads, then brings it back (DataExplorerPanel.cs:386-393): keep the frame and swap the content | — | The first-run reveal re-flows the ribbon once (§3 DC-M11) | S |
| Presentational: a first meeting with a feature, EmptyStatePresentational, active language such as 'Create a vector bucket' (:21-27, :66-68) | A first-use view: a title that prompts the action, a description of why, one button | — | — | S |
| Informational and zero-result states keep the data's presentation: a Table shows one row, the header dulled and no hover (:29-45) | Keep the grid's headers and show one message line inside the grid's bounds | — | — | S |
| Studio's NoSearchResults and NoFilterResults (:47-50; apps/studio/components/ui/NoSearchResults.tsx@86c813ec:12-40) | The log viewer's zero results gains 'Reset filter' (dev) | — | — | S |
| Data Grid with zero results: a prominent title, description and illustration (:52-58) | Grids are (dev) only | — | — | S |
| Missing route: a centred Admonition, 'Unable to find bucket', and 'Head back' (:60-64) | — | — | A dynamic item whose table has no download address opens a warning titled 'Not Available' that names an internal key and a sheet column (Xadd-in/mbiXaddin/UI/Commands/ActionRouter.cs:270-274) | S for the words; P: the ribbon has no inline surface, so a dialog carries it |
| EmptyStatePresentational for presentational states; custom components for the rest (:66-70) | One shared state host for every view → DC-P5 | — | — | S |

### 5.6 Tables

Source: apps/design-system/content/docs/ui-patterns/tables.mdx@86c813ec. The Future section (:72-83) sets no rule.

| Rule | Task pane | Dialog | Ribbon and sheet | Cls |
|---|---|---|---|---|
| Choose by complexity, interactivity, amount and context: Table for static display; Data Table for sort, filter, pagination and row actions; Data Grid for virtualization, resizing and spreadsheet-like editing (:8, :12-34) | DataGridView previews are Tables: read-only, at most 200 rows (DataExplorerPanel.cs:36, :366-368) (dev) | FileListDialog's file manifest is a Table (FileListDialog.cs:59-127) | The sheet is the Data Grid: export writes an Excel ListObject with AutoFilter and a frozen header (WorksheetRenderer.cs:353, :460; Xadd-in/mbiXaddin/Infrastructure/Engines/ExportEngine.cs:645) | S in panes and dialogs; P for the sheet, where Supabase governs the header, empty and truncation words |
| Table: a fixed, known number of mostly read-only rows (:36-44) | The problems list of §5.9 | — | — | S |
| Data Table: pagination, complex sort, filter or search, row selection; no virtualization yet (:46-62) | The log viewer filters in memory and does not sort (Xadd-in/docs/design-system/MBIXADDIN_UI_AUDIT.md:356) (dev) | — | — | S |
| Data Grid only for virtualization, column resizing or cell editing (:64-70) | Never rebuilt in a pane: the user is sent to the sheet | — | Excel | P |

### 5.7 Navigation

Source: apps/design-system/content/docs/ui-patterns/navigation.mdx@86c813ec.

| Rule | Task pane | Dialog | Ribbon | Cls |
|---|---|---|---|---|
| NavMenu: a horizontal list of related views in one page context; choosing one changes the URL (:10-12) | A view's sub-views use three mechanisms today: label tabs, a TabControl and a page picker (EtlInspectorView.cs:52; Xadd-in/mbiXaddin/UI/TaskPane/Views/SchemaGuidePanel.cs:30-101; Xadd-in/mbiXaddin/UI/TaskPane/Views/UserGuideView.cs:17-87; MBIXADDIN_GLOBAL_MAPPING.md:134) → §4 DC-C6. In place of a URL, the pane keeps each view by key (Xadd-in/mbiXaddin/UI/TaskPane/HostControl.cs:23-33) | — | Tabs are Office's | S; departure, gap: no URL; P on the ribbon |
| Skip To Content, for apps with header and sidebar chrome (:14-16) | No such chrome | — | Office owns keyboard access to the ribbon | S, not applicable; P on the ribbon |
| Titles most specific first, Entity \| Section \| Surface \| Project \| Org \| Supabase (:18-27); page names in title case (apps/design-system/content/docs/copywriting.mdx@86c813ec:128-130) | Office draws one caption per pane, 'mbiX add-in', given when the pane is created (TaskPaneManager.cs:52, :302), so the view names itself in its first line | The dialog title is the action, not a page title (§5.3) | The tab is the destination | S; P for the pane caption. The log viewer's 'MBI — Log Viewer' becomes 'Log Viewer \| mbiX add-in' (LogViewerPanel.cs:1607) (dev) |
| One title formatter; no titles assembled ad hoc (:29-37) | Every caption composes from Identity.Product, 'mbiX add-in' (Xadd-in/mbiXaddin/Core/Identity.cs:39); the log viewer hard-codes 'MBI' (LogViewerPanel.cs:1607) | — | — | S; Studio's helper names are web-specific |

### 5.8 Flow: a long-running command started from the ribbon

Worked on the Data button (splitbtnData, Xadd-in/mbiXaddin/UI/Commands/DataCommand.cs) and on an export picked from a ribbon menu (Xadd-in/mbiXaddin/UI/Commands/ActionRouter.cs → ExportEngine).

| Stage | Supabase | Xadd-in today | Proposal | Cls |
|---|---|---|---|---|
| Start | Button `loading`: a spinner replaces the left icon, the button disables, the label stays (apps/design-system/content/docs/ui-patterns/forms.mdx@86c813ec:62; packages/ui/src/components/Button/Button.tsx@86c813ec:212, :257-265). The loading label is verb-ing + object + '...' (apps/design-system/content/docs/copywriting.mdx@86c813ec:174-191) | The Data button reads 'Syncing Data...', disabled, ScreenTip 'Synchronization in Progress' (Xadd-in/mbiXaddin/Core/UI/RibbonButtonView.cs:167, :380-381). An export changes nothing on the menu and holds Excel's UI thread until done (Xadd-in/mbiXaddin/Infrastructure/Engines/ExportEngine.cs:202-212), up to 100,000 rows (ExportEngine.cs:74) | Every run shows its loading label on the control that started it. A menu closes once its item is clicked, so an export says 'Exporting {table}...' in the status bar | S; the status bar is P |
| Progress | A known total: SonnerProgress, with the message, a whole percentage in mono, a determinate Progress bar and a description (packages/ui/src/components/shadcn/ui/sonner-progress.tsx@86c813ec:16-46). No total: a spinner or LoadingLine (packages/ui/src/components/LoadingLine/LoadingLine.tsx@86c813ec:3-17) | Status bar 'mbiX add-in > Sync \| Metadata \| [■■■■□□□□□□] 40% \| …', for user-started scopes only (Xadd-in/mbiXaddin/Infrastructure/UI/StatusBarService.cs:100-110, :210-245). Export reports no progress: ExportEngine never touches the status bar | The status bar carries SonnerProgress's parts as text: message, percentage, bar; no percentage when the total is unknown | P: Excel draws it; the words are S |
| Cancel | Silent. SonnerProgress has an unnamed `action` slot (sonner-progress.tsx:19, :42); the upload example offers no cancel (apps/design-system/registry/default/example/sonner-upload.tsx@86c813ec:5-83) | No user cancel: the sync's cancellation source is cancelled only on Dispose (Xadd-in/mbiXaddin/UI/Commands/DataCommand.cs:167, :594-599), so 'Sync cancelled.' (DataCommand.cs:256-266) runs only at shutdown | → DC-P1 | N |
| Success | A toast confirms a finished operation whose surface has gone (apps/design-system/content/docs/components/sonner.mdx@86c813ec:63-64); success words name what happened (copywriting.mdx:89-106) | The status bar holds the outcome for 3 s (StatusBarService.cs:320-340), the label becomes 'Data Updated' (RibbonButtonView.cs:174), and a modal 'Update complete' dialog lists counts (DataCommand.cs:399-413) | Keep all three (DC-P4 A); fix the words (§6) | S; departure, owner preference (Xadd-in/mbiXaddin/Core/UI/CommandDialogCopy.cs:19-25) |
| Failure | Never only a toast; a blocking state shows inline as an Admonition or ErrorDisplay (sonner.mdx:66-74); error words say what went wrong, then how to fix it (copywriting.mdx:64-87) | A 'Couldn't sync your data' dialog with the raw exception text (DataCommand.cs:285; CommandDialogCopy.cs:182-191); label 'Sync Failed', ScreenTip 'Last sync failed — click to retry' (RibbonButtonView.cs:408). The status line 'Sync Failed \| {message}' never draws: it is written after the scope has closed, and the bar draws only inside a scope or its done state (DataCommand.cs:282-283; StatusBarService.cs:215, :346-348) | Dialog and label stay. The cause in plain words, the raw text in the log only (§6.1). Fix or delete the dead status write, with a test that a failure line draws | S |
| Partial | Be specific about the problem (copywriting.mdx:75-80) | Label 'Sync Failed' over ScreenTip 'Partial — 3 failed' (RibbonButtonView.cs:427-428) | A partial run gets its own label, e.g. 'Partly synced' (case per DC-W1) | S |
| Busy click | The loading Button is disabled (Button.tsx:212) | Ignored with a log line (DataCommand.cs:141-147); a click inside the throttle window gets 'Just a moment' (DataCommand.cs:153-159; CommandDialogCopy.cs:230-235) | Keep | S |
| Background run | A toast is for non-blocking work (sonner.mdx:63) | Background scopes never reach the status bar (StatusBarService.cs:102-110) | Keep | S |

Edge cases to test: Excel in cell-edit mode rejects the status write and the next refresh retries (StatusBarService.cs:197-207); two scopes with one name join instead of stacking (StatusBarService.cs:113-131); a network drop mid-run must not strand the licence lane in Running (DataCommand.cs:206-216); Excel closing mid-run cancels through Dispose (DataCommand.cs:594-599); a 100,000-row export with no progress at all (ExportEngine.cs:74, :202-212).

### 5.9 Flow: validating data and reporting problems row by row

| Stage | Supabase | Xadd-in today | Proposal | Cls |
|---|---|---|---|---|
| A check on one cell as it is typed | FieldError beside the field, `role=alert` (packages/ui/src/components/shadcn/ui/field.tsx@86c813ec:102-217); `aria-invalid` on the control (apps/design-system/content/docs/components/field.mdx@86c813ec:76, :164-176) | Excel Data Validation on exported columns: min and max as a warning, lists as stop or warning, ErrorTitle the column header (Xadd-in/mbiXaddin/Infrastructure/Engines/ExportEngine.cs:858-950) | Keep it native; fix the words (§6 W10) | P: Excel draws the alert; the words are S |
| One home for the rules | Repeated-row validation lives in the schema or a shared helper, not in the row component (apps/design-system/content/docs/ui-patterns/forms.mdx@86c813ec:41; apps/design-system/content/docs/fragments/key-value-field-array.mdx@86c813ec:38-47) | ValidationOrchestrator checks raw rows with the SmartConverter ingestion uses (Xadd-in/mbiXaddin/Core/Validation/ValidationOrchestrator.cs:12-37, :259-300) | Any user-facing check reads the same rules (DRY) | S |
| Problems after a whole-sheet check | A partly filled row is flagged on its missing cell and every duplicate is marked (packages/ui-patterns/src/form/KeyValueFieldArray/validation.ts@86c813ec:35-121); many rows go in a Table (apps/design-system/content/docs/ui-patterns/tables.mdx@86c813ec:36-44). No page covers checking a whole sheet | Rejected rows go to the log only (ValidationOrchestrator.cs:283-300); no Release surface shows them | → DC-P2 | N |
| Problem words | What is wrong, then the fix, specifically (apps/design-system/content/docs/copywriting.mdx@86c813ec:64-80) | Log text written for authors, e.g. 'Fix this cell in the Google Sheet and re-sync.' (ValidationOrchestrator.cs:292-294) | User-facing: '{Column} is empty. Enter a value.' | S |
| Nothing wrong | Zero results keep the data's presentation (apps/design-system/content/docs/ui-patterns/empty-states.mdx@86c813ec:37-45) | — | The list keeps its columns and shows one row, 'No problems found' | S |
| Stale results | Clear stale feedback when the user retries (apps/design-system/content/docs/ui-patterns/connect-interstitials.mdx@86c813ec:228-232) | — | A re-run replaces the list; editing a flagged cell does not silently drop its row | S |
| Accessibility | `aria-invalid` only (field.mdx:164-176) | — | WCAG 2.2 SC 3.3.1 Error Identification and SC 3.3.3 Error Suggestion: each problem names its cell and suggests the fix | G |

Edge cases to test: thousands of problems (cap the list, keep the count); filtered or hidden rows; row numbers that shift after an insert (re-check the cell before selecting it); merged cells; Arabic-Indic and European digits, which SmartConverter already reads (ValidationOrchestrator.cs:28-37).

### 5.10 Flow: confirming before overwriting a worksheet

| Stage | Supabase | Xadd-in today | Proposal | Cls |
|---|---|---|---|---|
| When to ask | A modal slows the user before a destructive action (apps/design-system/content/docs/ui-patterns/modality.mdx@86c813ec:10-12) | Release exports never overwrite: a name clash gets ' (n)' (Xadd-in/mbiXaddin/Infrastructure/Engines/ExportEngine.cs:1313-1319; Xadd-in/mbiXaddin/Infrastructure/Engines/WorksheetRenderer.cs:156-177, :286-297). Data Explorer deletes a same-named sheet with Excel's alerts off (Xadd-in/mbiXaddin/UI/TaskPane/Views/DataExplorerPanel.cs:495; WorksheetRenderer.cs:84, :171-174, :259-261) (dev). `RenderToSheet(entityKey, sheet)` clears whatever sheet it is handed (ExportEngine.cs:150-156) | → DC-P3 | S |
| Which dialog | AlertDialog: one short paragraph, no lists, always a Cancel, Escape cancels, no dismissal by clicking outside (modality.mdx:33, :40; apps/design-system/content/docs/components/alert-dialog.mdx@86c813ec:96-112). TextConfirmDialog only for highly destructive actions (modality.mdx:46) | ShowConfirm with Yes and No (Xadd-in/mbiXaddin/Infrastructure/UI/DialogHelper.cs:112-120) | The AlertDialog shape (§4 DC-C12 A) | S |
| Words | A question that names the action, then its consequence, in the active voice (apps/design-system/content/docs/copywriting.mdx@86c813ec:193-209); labels describe outcomes (apps/design-system/content/docs/fragments/confirmation-modal.mdx@86c813ec:68); Cancel stays non-destructive (modality.mdx:97) | — | 'Replace the Rates sheet?' / 'A sheet named Rates already exists. Replacing it deletes everything on it.' / [Replace sheet] `danger` · [Cancel] `default`, which holds Enter (§4 DC-C1 A) | S |
| Async action | AlertDialog stays open with a loading action and shows a failure inline (alert-dialog.mdx:102-105, :113, :122-130) | ModernDialog has no async action | Close first, then write: the write runs on Excel's UI thread anyway (DataExplorerPanel.cs:428-438) | S; departure, gap |
| Blocked | A blocked state is explained where it happens (sonner.mdx@86c813ec:71-72) | A workbook with protected structure is refused up front, with an actionable message (WorksheetRenderer.cs:44-52, :164-167; DataExplorerPanel.cs:406-412) | Keep; title it 'Can't add a sheet' instead of 'Export' (§6) | S |

Edge cases to test: the name match ignores case (WorksheetRenderer.cs:273); names are sanitized and cut to 31 characters, and clashes to 27 + ' (n)', so two tables can aim at one sheet (WorksheetRenderer.cs:286-297); the matching sheet is the only visible sheet, is protected, or is being edited; Excel's own delete prompt never shows, because the fast-write scope turns DisplayAlerts off (WorksheetRenderer.cs:84, :261).

### 5.11 Flow: success and failure feedback

| Situation | Supabase | Ribbon | Task pane | Dialog | Sheet | Cls |
|---|---|---|---|---|---|---|
| A field or cell must change | FormMessage or FieldError beside it (apps/design-system/content/docs/ui-patterns/forms.mdx@86c813ec:60; apps/design-system/content/docs/components/sonner.mdx@86c813ec:68) | — | Under the control, in `text-destructive` | Under the control | Excel's validation alert | S; P in the sheet |
| An action failed and the user retries where they are | Destructive text near the actions, `role="alert"`, cleared on retry (sonner.mdx:69-70; apps/design-system/content/docs/ui-patterns/connect-interstitials.mdx@86c813ec:214-216, :228-232) | Label and ScreenTip carry the fix: 'Update check failed — click to retry' (Xadd-in/mbiXaddin/Core/UI/RibbonButtonView.cs:595) | A strip above the view's buttons | Inline in the body (apps/design-system/content/docs/components/alert-dialog.mdx@86c813ec:113) | — | S |
| The surface is blocked or has materially changed | Admonition or ErrorDisplay, inline (sonner.mdx:71-72; connect-interstitials.mdx:217-219; apps/design-system/content/docs/fragments/error-display.mdx@86c813ec:7-11) | Locked labels such as 'Data Locked', and the update view (RibbonButtonView.cs:473-506) | A strip at the top of the view; an Admonition always stacks below 448 px (packages/ui-patterns/src/Admonition/Admonition.tsx@86c813ec:47, :61-69, :104) | — | — | S |
| Finished, nothing to act on, surface gone | A toast (sonner.mdx:63-64) | The status bar's done state, 3 s (Xadd-in/mbiXaddin/Infrastructure/UI/StatusBarService.cs:320-340) | — | — | — | N → §4 DC-C5 |
| Worth reading later, not worth an interruption | No pattern | The notifications menu (Xadd-in/mbiXaddin/UI/Notifications/NotificationUi.cs:157-171) | — | — | — | N → §4 DC-C5 |
| The answer to a click on a ribbon command | A toast or the label (sonner.mdx:63) | Label and status bar | — | A dialog on all five commands (Xadd-in/mbiXaddin/Core/UI/CommandDialogCopy.cs:19-25) | — | S; departure, owner preference → DC-P4 |
| The output was cut short | Pragmatic: acknowledge limits (apps/design-system/content/docs/copywriting.mdx@86c813ec:15) | — | — | — | A banner in the sheet (Xadd-in/mbiXaddin/Infrastructure/Engines/ExportEngine.cs:300-305, :1081-1092) | S |

### 5.12 Flow: empty, loading and error states

| State | Supabase | Ribbon | Task pane | Dialog | Gap today | Cls |
|---|---|---|---|---|---|---|
| Loading | Say what is loading (apps/design-system/content/docs/copywriting.mdx@86c813ec:174-191); keep the layout (apps/design-system/content/docs/ui-patterns/empty-states.mdx@86c813ec:19, :35); a spinner over content dimmed to 40 % (packages/ui/src/components/Loading/Loading.tsx@86c813ec:6-33) or a ShimmeringLoader in place (apps/design-system/content/docs/ui-patterns/connect-interstitials.mdx@86c813ec:246-248) | Loading label, disabled | The content stays, dimmed, with 'Loading {table}...' (spinner: §3 DC-M6) | The action button's loading label | Data Explorer swaps its content for '●  Loading...' (Xadd-in/mbiXaddin/UI/TaskPane/Views/DataExplorerPanel.cs:123-129, :386-393) (dev) | S |
| Empty, first time | What is missing, how to add it, with the action (copywriting.mdx:156-172); presentational or informational (empty-states.mdx:21-33); the message in `text-foreground` over `text-foreground-lighter` (apps/design-system/registry/default/example/empty-state-initial-state-informational.tsx@86c813ec:6-28) | Greyed control with a SuperTip that explains (Xadd-in/mbiXaddin/UI/Notifications/NotificationUi.cs:163-169) | 'No tables yet. Sync your data to download them.' with the action | — | 'No data tables found.' offers no action (DataExplorerPanel.cs:256); an empty table is reported in IndianRed, an error colour (DataExplorerPanel.cs:300-302) | S |
| Zero results | 'No results found', the search echoed, 'Reset filter' (apps/studio/components/ui/NoSearchResults.tsx@86c813ec:12-40) | — | Log viewer: add 'Reset filter' (Xadd-in/mbiXaddin/UI/TaskPane/Views/LogViewerPanel.cs:1275) (dev) | — | No reset action | S |
| Error | ErrorDisplay: title, the message in mono, troubleshooting, a support link (packages/ui-patterns/src/ErrorDisplay/ErrorDisplay.tsx@86c813ec:45-85; apps/design-system/content/docs/fragments/error-display.mdx@86c813ec:7-11) | Label and ScreenTip | A strip: plain title, cause, [Try again] | Inline in the body (apps/design-system/content/docs/components/alert-dialog.mdx@86c813ec:113) | A failed query binds an empty table and reads as 'Table is empty' (DataExplorerPanel.cs:299-302, :369-373) | S |
| Missing target | A centred Admonition with 'Head back' (empty-states.mdx:60-64) | 'Not Available' warning (Xadd-in/mbiXaddin/UI/Commands/ActionRouter.cs:270-274) | — | — | The title names no object | S |
| State changes announced | No rule at the pin | — | Announce loading, empty and error changes to assistive technology | — | Not studied | G: WCAG 2.2 SC 4.1.3 Status Messages, the source the sibling product names (ScrapeX/docs/DESIGN-SYSTEM-SOURCES.md:217) |

### 5.13 The first-run 'Setup' group: states

The owner asked in this run for a separate group that shows during the first install and disappears afterwards, instead of changing an existing group. Its id is `grpFirstRunSetup`, holding `btnFirstRunSetup` (§7 R7). §4 DC-C11 places it, last on the RateX tab, and §3 DC-M11 times its exit; this table gives its states. The right-hand column is the recommendation of DC-C11 A with DC-P6 A, which §9 merges with DC-M11 A.

| Moment | Supabase analogue | Today | Proposed | Cls |
|---|---|---|---|---|
| Fresh install, ribbon loads | Studio's building state: a 'Setting up project' badge with a 12 px spinner, what is happening, 'This may take a few minutes' (apps/studio/components/layouts/ProjectLayout/BuildingState.tsx@86c813ec:63-84) | No local icon set, so every other group is hidden, the icon button's siblings too, and the icon button is captioned (Xadd-in/mbiXaddin/Core/UI/BootPresentation.cs:47-66; Xadd-in/mbiXaddin/mbiXRibbon.cs:315-372) | Only the 'Setup' group shows. Its large button reads 'Setting up... [■■■■□□□□□□] 40%'; ScreenTip 'Set up mbiX add-in'; SuperTip 'Downloading the icons the add-in needs. This happens once.' | S; the separate group is owner preference (this run) |
| Progress | A whole-number percentage (packages/ui/src/components/shadcn/ui/sonner-progress.tsx@86c813ec:34-37) | One bar for the whole first run, on the label (Xadd-in/mbiXaddin/Core/UI/RibbonButtonView.cs:745-759) | The same bar; the group label stays 'Setup' in every state (apps/design-system/content/docs/ui-patterns/connect-interstitials.mdx@86c813ec:266) | S; the text bar is P (Office draws the label) |
| Success: Succeeded or UpToDate | The progress row swaps to a check and 'complete' (apps/design-system/registry/default/example/sonner-upload.tsx@86c813ec:36-45) | Every group returns (BootPresentation.cs:76-88) | The group hides and the rest shows in one update (§3 DC-M11 A). It never shows again while an icon set exists (BootPresentation.cs:66) | S |
| Failure, or Cached with no icon set | A 'partially completed setup' stays on screen as an Admonition (connect-interstitials.mdx:217-219); error words say what failed and what to do (:228-230) | Every group returns with blank placeholders; the icon button reads 'Icon Sync Failed' or 'Cached Icons' (RibbonButtonView.cs:662-664) | Every group returns and 'Setup' stays: 'Retry setup', ScreenTip 'Set up mbiX add-in', SuperTip 'Couldn't download the icons: {cause}. The rest of the add-in works. Click to try again.' | S → DC-P6 |
| Offline | Error words say what failed and what to do next (connect-interstitials.mdx:228-230) | As failure | 'Retry setup'; SuperTip 'No internet connection. Setup finishes when you're back online.', the owner's one offline warning (Xadd-in/mbiXaddin/Core/UI/CommandDialogCopy.cs:23-25, :86-99), which a click opens | S → DC-P6 |
| 30 s backstop | Silent | Every group returns even if downloads continue (BootPresentation.cs:33-38, :78) | Every group returns; 'Setup' keeps its bar until a terminal state, then hides (a second re-flow, on the slow path only; as the last group on the tab it moves no group to its left) | N → DC-P6 |
| Next launch, still no icon set | Silent | Reduced again, keyed on the manifest (BootPresentation.cs:47-66) | 'Setup' again: 'first time' means 'until an icon set exists' | N → DC-P6 |
| Required update pending | Silent | The update lock outranks the first-run caption (RibbonButtonView.cs:735-740), but 'Critical Update' sits in group2, hidden until the reveal | The full ribbon returns at once, so 'Critical Update' can be reached (§4 DC-C11 A's edge) | N → §4 DC-C11 |

### 5.14 Decision candidates

Each candidate lists its options with effort, risk, impact and maintenance; the recommended option comes first.

#### DC-P1 · Cancelling a long ribbon run

Supabase names no cancel for long work (sonner-progress.tsx@86c813ec:19, :42; sonner-upload.tsx@86c813ec:5-83). The sync awaits off Excel's UI thread, so Excel stays usable while the Data button reads 'Syncing Data...' (Xadd-in/mbiXaddin/UI/Commands/DataCommand.cs:174-232). Exports hold the UI thread with no progress, up to 100,000 rows (ExportEngine.cs:74, :202-212).

| Option | Effort | Risk | Impact | Maintenance |
|---|---|---|---|---|
| **A.** No cancel for the sync. Make the code honest: the 'cancelled by the user' branch runs only at shutdown, so its log and status words change (DataCommand.cs:256-266, :594-599). Read the per-phase timings the export already logs (ExportEngine.cs:279-319) for one export at the 100,000-row cap before deciding on export progress | Small | Low | DataCommand words only | Low |
| B. Cancel where the run started: while a sync runs, the Data split button's menu offers 'Cancel sync'; the run stops between tables; the status bar says 'Sync cancelled' | Medium: a checkpoint in SyncManager, tests for a half-synced cache | Medium: whether each table's write is atomic is unverified | DataCommand, SyncManager, the ribbon menu | Medium |
| C. A modal progress dialog with Cancel for any run longer than a few seconds | Medium | Medium: it blocks Excel during work that leaves Excel usable today; Supabase keeps modals for decisions (modality.mdx@86c813ec:6-12) | Every command | Medium |

Why A: Excel stays usable during a sync, so a cancel buys little and risks a half-written cache; explicit beats clever. The export freeze is the real long-run problem, and it needs a measurement first. **Before:** on a slow line the Data button stays on 'Syncing Data...', disabled, for as long as the server takes, and on shutdown the log would say the user cancelled. **After A:** the same wait with Excel usable; the shutdown path logs that Excel closed; one export at the cap, read from the existing phase log, shows whether it freezes Excel long enough to earn its own progress.

#### DC-P2 · Where row-by-row problems appear

Supabase gives the parts (an error on the cell itself, a flagged missing cell, every duplicate marked, a Table for many rows) but no page for checking a whole sheet. Xadd-in checks every raw row at ingestion and logs rejections only (ValidationOrchestrator.cs:259-300).

| Option | Effort | Risk | Impact | Maintenance |
|---|---|---|---|---|
| **A.** A 'Problems' view in the task pane: a Table of Row, Column and Problem; a count line; clicking a row selects the cell; one 'No problems found' row when clean; a re-run replaces the list | Medium: one view, rules read from Core | Low: rows shift after edits, so the cell is re-checked before it is selected | One new view | Medium |
| B. Mark problems in the sheet: a status column, or cell notes | Low to medium | Medium: it writes into the user's table, collides with ListObject columns and must be removable | Export and sheet code | Low |
| C. One dialog that lists every problem | Low | Medium: AlertDialog takes one paragraph and no lists (alert-dialog.mdx@86c813ec:109); long lists are unreadable | DialogHelper | Low |

Why A: it is Supabase's own set (inline error, Table, zero-results row), non-modal, and leaves the sheet untouched; DRY with ingestion's rules. **Before:** an author leaves Unit empty on row 23 of T_MATERIAL_PRICES, the case ValidationOrchestrator.cs:977 documents; the sync rejects the row and logs it, no Release user sees it, and the table holds one row fewer. **After A:** the Problems view lists 'Row 23 · Unit · Unit is empty. Enter a unit.', and a click selects the cell to fix.

#### DC-P3 · Overwriting a worksheet

| Option | Effort | Risk | Impact | Maintenance |
|---|---|---|---|---|
| **A.** Never replace: every export path adds ' (n)' on a clash, as the Release export already does; Data Explorer passes `replaceExisting: false` (DataExplorerPanel.cs:495) | Small: one argument, one test | Low: extra sheets pile up | Data Explorer (dev) | Low: one rule |
| B. Ask first, with an AlertDialog-shaped confirm when the sheet exists: 'Replace the Rates sheet?' / 'A sheet named Rates already exists. Replacing it deletes everything on it.' / [Replace sheet] `danger`, [Cancel] | Small to medium: needs §4 DC-C12's outcome buttons | Low | Both export paths | Low |
| C. Keep today's mix: the Release export appends, Data Explorer deletes silently with Excel's alert off | None | High: a user's own sheet that shares a table's name, in any case, is deleted without a word (WorksheetRenderer.cs:273) | — | Two rules |

Why A: one rule for every path, and no question needed; B is kept for a future 'refresh this sheet' command, where replacing is the point. **Before:** a tester annotates the sheet an earlier Data Explorer export created, T_MATERIAL_PRICES; exporting the table again deletes that sheet and the notes with it, Excel's own prompt suppressed (WorksheetRenderer.cs:84, :259-261). **After A:** the new export lands on 'T_MATERIAL_PRICES (1)' and the notes stay.

#### DC-P4 · The answer to a click on a ribbon command

| Option | Effort | Risk | Impact | Maintenance |
|---|---|---|---|---|
| **A.** Keep the owner's rule of 2026-08-08: a click on any of the five commands ends in a dialog, also when nothing changed; label and status bar update as well; background runs stay silent | None | Low: more interruptions than Supabase's 'sparingly' (modality.mdx@86c813ec:6-12) | — | Low |
| B. Supabase's scope rule: success and 'nothing to do' show on the label, the ScreenTip and the status bar only; dialogs for failures to act on and for confirmations (sonner.mdx@86c813ec:61-74) | Small: five commands; CommandDialogCopyTests | Medium: the dead click the owner hit in live testing returns (CommandDialogCopy.cs:23-25, :209-212) | Five commands | Low |
| C. A dialog only when something changed or failed; 'nothing to do' answered by label and status bar | Small | Medium: two rules to explain, and a click on 'Latest Icon Set' changes nothing near the pointer | Five commands | Medium |

Why A: departure reason, owner preference, recorded in CommandDialogCopy.cs:19-25 before Supabase became the reference on 2026-11-28. The sibling product ranks Supabase above prior decisions (ScrapeX/docs/DESIGN-SYSTEM-SOURCES.md:203); Xadd-in has no such rule, so the owner confirms or reverses this one. **Before and after A:** a click on 'Latest Icon Set' opens 'You're up to date' / 'Your icons are current (version …). Checked: 42 icons.' (CommandDialogCopy.cs:113-123). Under B, the outcome shows for 3 s in the status bar at the window's bottom edge (StatusBarService.cs:335-337) and the label does not change.

#### DC-P5 · One state host for task-pane views

| Option | Effort | Risk | Impact | Maintenance |
|---|---|---|---|---|
| **A.** One shared host: loading (content stays, dimmed, 'Loading {thing}...'), empty (title, description, optional action), error (title, cause, [Try again]). Each view passes its words; every view gets the three state tests | Medium | Low | Data Explorer, log viewer, update view, future views | Low: DRY |
| B. Per-view fixes: Data Explorer's failure-as-empty, a neutral colour for empty, a named loading label | Small | Low | Data Explorer | Medium: drift returns |
| C. Nothing | None | Medium: a failed read keeps reading as an empty table | — | — |

Why A: Supabase separates the states (empty-states.mdx@86c813ec:12-15; sonner.mdx@86c813ec:71-72), and one host keeps every view separating them the same way. **Before:** a query that throws is caught, an empty table is bound, and the info line says 'Table is empty. No data to display.' in IndianRed (DataExplorerPanel.cs:299-302, :369-373). **After A:** 'Couldn't read T_MATERIAL_PRICES' with the cause and [Try again]; a table that really is empty says 'No rows yet. Sync your data to fill this table.' in neutral text.

#### DC-P6 · The 'Setup' group when setup does not finish

Owner preference in this run's request: a separate group during the first install, gone afterwards. Open: what it does on failure, on Cached (repository unreachable), offline, and at the 30 s backstop.

| Option | Effort | Risk | Impact | Maintenance |
|---|---|---|---|---|
| **A.** Hide it on success only (Succeeded, UpToDate). On failure, Cached, offline or the backstop, the rest of the ribbon returns and 'Setup' stays: 'Retry setup' after a failure, the bar while downloads continue | Small to medium: a second exit rule; cases in Xadd-in/tests/UI.Tests/BootPresentationTests.cs | Low; a second re-flow on the slow path | Ribbon boot code, IconButtonView | Low |
| B. Hide it at any terminal icon state and at the backstop, as the ribbon reveals today (BootPresentation.cs:76-93); the failure shows only on the icon button inside the restored ribbon ('Icon Sync Failed', RibbonButtonView.cs:664); the next launch shows setup again, since no icon set exists (BootPresentation.cs:47-66) | Small | Medium: a failed setup looks like a finished one with blank icons | Ribbon boot code | Low |
| C. As B, plus a notice 'Setup didn't finish' in the notifications menu | Small | Medium: the notice sits behind a menu most users never open | NotificationUi | Low |

Why A: Supabase keeps a 'partially completed setup' on screen as an Admonition rather than a passing message (connect-interstitials.mdx@86c813ec:217-219) and keeps the title static while the body changes (:266); the group still disappears for good once an icon set exists. §4 DC-C11 A now carries this exit, and §9 merges the two with DC-M11. **Before:** a first install behind a proxy that blocks the icon repository: after 30 s every group returns with blank squares, and 'Icon Sync Failed' sits in a group the user has never seen. **After A:** every group returns and 'Setup' stays with 'Retry setup', whose tip says the icons could not be downloaded and the rest of the add-in works; once the proxy allows it, one click finishes setup and the group is gone.

### 5.15 Unresolved

- Whether a custom task pane's caption can change after creation; TaskPaneManager.cs:302 sets it once.
- Whether Office raises a cancellable event before a task pane closes; without one, a pane form cannot ask 'Discard changes?'.
- Whether Excel repaints the status bar while ScreenUpdating is off, which an export turns off (ExportEngine.cs:274-275); this decides whether an export can show progress at all.
- How long a 100,000-row export holds Excel's UI thread (ExportEngine.cs:74): not measured here; the export already logs its per-phase timings (ExportEngine.cs:279-319), so one run at the cap answers it.
- Whether Excel's Undo can bring back a sheet the add-in deleted; the overwrite words avoid the claim until it is checked.
- Whether a split button's menu can stay enabled while its button half is disabled (DC-P1 B), and whether SyncManager writes each table atomically.
- How a WinForms pane announces a state change to assistive technology (WCAG 2.2 SC 4.1.3): not studied.

## 6. Words

Source: apps/design-system/content/docs/copywriting.mdx@86c813ec, Supabase's one copy guide, plus the copy rules on the modality, confirmation, toast, interstitial, accessibility and keyboard-shortcut pages. Xadd-in already writes in a voice the owner chose, "professional like Android or Windows": short sentence-case titles that state the outcome, factual second person, contractions, no exclamation marks, no apology, no marketing (Xadd-in/mbiXaddin/Core/UI/CommandDialogCopy.cs:13-17). That agrees with Supabase on every point Supabase states; Supabase says nothing about contractions.

**Where Xadd-in's words live.** C# literals and Core/UI constants; both .resx files hold only the template's sample entries, so there is no localisation layer (Xadd-in/mbiXaddin/Properties/Resources.resx:20-25; Xadd-in/mbiXaddin/mbiXRibbon.resx:20-25). Menu labels and tips also come from data authored in Google Sheets (Xadd-in/mbiXaddin/UI/Commands/RibbonControlService.cs:486-489, :1290-1308). Words already have tests: one phrase may not mean two things on buttons seen together (Xadd-in/tests/UI.Tests/LabelVocabularyTests.cs:9-23), and CommandDialogCopyTests and RequiredUpdateCopyTests pin the dialog words. A ribbon control carries three texts, a label, a ScreenTip (the tip's bold line) and a SuperTip (the body under it), each cut at 1,024 characters (Xadd-in/mbiXaddin/UI/Commands/RibbonButtonApplier.cs:90-110; Xadd-in/mbiXaddin/Core/UI/RibbonButtonView.cs:59-85, :749-750). Office draws all three (P); Supabase governs the words.

### 6.1 Every copywriting rule, applied

In this table a bare `:N` points into copywriting.mdx unless the row names another Supabase file.

| Rule | Ribbon labels, ScreenTips, SuperTips | Dialog titles and buttons | Errors and confirmations | Cls |
|---|---|---|---|---|
| Voice: direct, action-oriented, technical without jargon, pragmatic (:6-15) | No developer words on Release surfaces: a user's sync shows the scope 'Refreshing metadata...' (Xadd-in/mbiXaddin/Infrastructure/Services/Sync/SyncManager.cs:418) and 'Verifying license credentials with secure server...' (Xadd-in/mbiXaddin/UI/Commands/DataCommand.cs:200) | The voice note already says this (CommandDialogCopy.cs:13-17) | The cause in words, not 'Details: {ex.Message}' (Xadd-in/mbiXaddin/UI/Commands/ActionRouter.cs:412-415) | S |
| Buttons are verbs and name the outcome: 'Create table', not 'Table creation'; 'Delete project', not 'Remove' (:17-29) | A call to action is verb + object: 'Check for updates', 'Get reference files'. State labels ('Data Updated') are states, because the ribbon has no other status slot → DC-W3 | 'Send' names neither what nor where (Xadd-in/mbiXaddin/Infrastructure/UI/LicenseActivationDialog.cs:290) → 'Send request'. ModernDialog's fixed OK, Yes and No cannot name outcomes (Xadd-in/mbiXaddin/Infrastructure/UI/ModernDialog.cs:284-288) → §4 DC-C12 | The body explains what [Yes] and [No] do (Xadd-in/mbiXaddin/Infrastructure/Update/UpdateService.cs:540-543) instead of buttons that say it | S; state labels, departure, gap → DC-W3 |
| The primary names the action, never 'Submit'; the secondary reads 'Cancel' (:31-36); an acknowledgement closes with 'Close' (apps/design-system/registry/default/example/alert-dialog-close-only.tsx@86c813ec:21-28) | — | 'Install update' with 'Cancel'. Information dialogs keep 'OK', because the kept MessageBox fallback can say nothing else (Xadd-in/docs/design-system/MBIXADDIN_GLOBAL_MAPPING.md:352) | — | S; 'OK', departure, gap |
| Labels name the field; descriptions state constraints; present tense (:38-62) | SuperTips are descriptions: 'The add-in will sync automatically when you're back online' (DataCommand.cs:475-476) → 'Syncs automatically when you're back online' | 'Choose a plan' is an instruction (LicenseActivationDialog.cs:216) → 'Plan'; 'Device ID (HWID)' (:169) → 'Device ID' | Excel validation messages state the constraint (§5.9) | S |
| Errors say what went wrong, then how to fix it (:64-73) | 'Update check failed — click to retry' does both (RibbonButtonView.cs:595) | CommandDialogCopy.Failed: the title carries the action, the body the cause, then 'Try again in a moment.' (CommandDialogCopy.cs:182-191) | 'An unexpected error occurred while checking for updates. Please try again later.' is the guide's bad example (Xadd-in/mbiXaddin/mbiXRibbon.cs:1147) → W5 | S |
| Be specific: 'Password must be at least 8 characters', not 'Invalid input' (:75-80) | 'Sync Failed' over a partial run (RibbonButtonView.cs:427-428) | — | A 29-digit lower bound in a validation alert (W10) | S |
| No blame, no apology (:82-87) | — | No 'Sorry' or 'Oops' in Xadd-in's C#; the voice note bans apology (CommandDialogCopy.cs:16) | — | S |
| Success says what happened, briefly: 'Changes saved', 'Backup restored' (:89-106) | 'Data Updated' does; 'Synchronized' says nothing specific (RibbonButtonView.cs:177) | 'Update complete' (CommandDialogCopy.cs:165) is the guide's 'Operation completed' → '{Thing} updated': 'Data updated', 'Icons updated' | — | S |
| Tooltips say why, not what, in one sentence at most (:108-124) | ScreenTips repeat the label in title case: 'Add-in Up to Date', 'Action Required: Critical Update' (RibbonButtonView.cs:597-601). The Data SuperTip is a report with an uppercased headline and a rule of dashes (DataCommand.cs:515-545) → DC-W3 | The copy icon's ToolTip 'Copy Device ID' (LicenseActivationDialog.cs:209) names what it does; right for an icon-only control's name | — | S; the SuperTip report, departure, gap → DC-W3 |
| Title case for page names in navigation and document titles (:128-130) | Tab names are destinations: 'RateX', 'Repository', 'Egypt', 'GCC' (Xadd-in/mbiXaddin/mbiXRibbon.Designer.cs:188, :432, :632, :645) | Window captions: 'Log Viewer \| mbiX add-in' (§5.7) | — | S |
| Page descriptions are declarative fragments without a full stop (:132-138) | — | A view's description line, when it has one | — | S |
| Sentence case for section labels and headings; headings name the thing, not the task (:140-154) | Group labels 'Third Parties', 'Hydrocarbon and Energy Hub', 'Codes Library' (mbiXRibbon.Designer.cs:282, :297, :455) → DC-W1 | 'Subscription active' and 'Subscription Expired', seven lines apart (Xadd-in/mbiXaddin/UI/Commands/SubscriptionCommand.cs:176, :183); 'WHAT'S NEW' (RibbonButtonView.cs:530) → 'What's new'; 'License Security' and 'Update Check' name features (Xadd-in/mbiXaddin/Infrastructure/Security/LicenseService.cs:448; mbiXRibbon.cs:1146) | — | S |
| Empty states say what is missing, then how to add it, with the action (:156-172) | 'No notifications', with a SuperTip saying when it lights up (Xadd-in/mbiXaddin/UI/Notifications/NotificationUi.cs:163-169) | 'No plans available — see our website' (LicenseActivationDialog.cs:394) → 'No plans to show', the 'Visit website' button beside it being the action | — | S |
| Loading says what is happening, with the action's verb: 'Save changes' → 'Saving changes...' (:174-191) | 'Check for Updates' → 'Checking Updates...' (W1); 'Loading Data...' (RibbonButtonView.cs:166) | 'Installing…' and 'Loading plans…' use '…' where Supabase's examples use '...' (apps/design-system/registry/default/example/copy-loading-states.tsx@86c813ec:25-33); '●  Loading...' → 'Loading {table}...', 'Exporting...' → 'Exporting {table}...' (Xadd-in/mbiXaddin/UI/TaskPane/Views/DataExplorerPanel.cs:125, :415) (dev) | — | S |
| Confirmations state the consequence, never a bare 'Are you sure?', in the active voice (:193-209) | — | — | 'Excel is Running' and 'Unsaved Work Detected' (W6, W7); 'Automatic restart could not be completed.' (Xadd-in/mbiXaddin/UI/Commands/UpdateCommand.cs:420-421) → 'Excel couldn't restart.' | S |
| No marketing words ('Easily', 'Powerful'), no vague verbs ('Manage', 'Handle') (:211-227) | 'with secure server' (DataCommand.cs:200) adds nothing | — | — | S |
| Sentence case for all UI text; product names spelled one way (:229-235) | Ribbon case → DC-W1 | The product reads 'mbiX add-in' (Xadd-in/mbiXaddin/Core/Identity.cs:39), 'mbiX Add-in' (LicenseActivationDialog.cs:550) and 'MBI' (Xadd-in/mbiXaddin/UI/TaskPane/Views/LogViewerPanel.cs:1607) → Identity.Product everywhere, the owner's own rule (CommandDialogCopy.cs:26-28) | — | S |
| Bold only when needed; inline code for technical terms; no italics; no '!' unless critical (:237-242) | Ribbon and WinForms text has no bold or code runs, so technical terms stay plain words. Notification rows carry cross and triangle marks as characters (NotificationUi.cs:294-297), where Supabase draws state with StatusIcon (packages/ui/src/components/StatusIcon.tsx@86c813ec:9-27) | No '!': the account card dropped its exclamation mark (SubscriptionCommand.cs:166-169) | — | S; inline code, departure, gap |
| The checklist: an action verb, specific, finishable without reading more, no marketing, sentence case, one sentence (:244-253) | Becomes assertions beside LabelVocabularyTests: sentence case, no '!', loading labels end with '...'; the same check runs on labels authored in the data, at sync time | The same assertions over CommandDialogCopy | — | S |
| The header and the confirm button repeat the entry point's action (apps/design-system/content/docs/ui-patterns/modality.mdx@86c813ec:25) | — | 'Notification' titles every notice (NotificationUi.cs:316-318) → the notice's own title; 'Export' titles every Data Explorer message (DataExplorerPanel.cs:410, :425, :464, :472) (dev) | — | S |
| 'Keep editing' returns, 'Discard changes' discards, and Cancel is never destructive (modality.mdx:89-97; apps/studio/components/ui-patterns/Dialogs/DiscardChangesConfirmationDialog.tsx@86c813ec:29-33) | — | For the first editable form: 'Discard changes?' with [Discard changes] `danger` and [Keep editing] | — | S |
| Confirm and cancel labels describe each outcome (apps/design-system/content/docs/fragments/confirmation-modal.mdx@86c813ec:68) | — | — | Blocked by fixed captions (ModernDialog.cs:284-288) → §4 DC-C12 | S |
| Toast error copy is specific and gives the next step (apps/design-system/content/docs/components/sonner.mdx@86c813ec:74) | A failed run's status line: 'Data sync failed: {cause}', the guide's '{what} failed: {cause}' shape (:80, :87). Today 'Sync Failed' and the raw message, a line that never draws (§5.8) | — | — | S |
| Titles and primary actions follow Verb → Thing; the title stays the same across states; 'sign in', not 'login' (apps/design-system/content/docs/ui-patterns/connect-interstitials.mdx@86c813ec:262-268) | The 'Setup' group keeps its label while its button changes (§5.13) | The licence dialog's 'This device isn't activated yet' (LicenseActivationDialog.cs:156) → 'Activate mbiX add-in', with 'Send request' as its primary | — | S |
| Icon-only controls get an accessible name; a dialog's close is 'Close' (apps/design-system/content/docs/accessibility.mdx@86c813ec:133-169; packages/ui/src/components/shadcn/ui/dialog.tsx@86c813ec:122) | — | The painted close needs the name 'Close'; the copy icon's is 'Copy Device ID'; missing names are known debt (MBIXADDIN_GLOBAL_MAPPING.md:270) | — | S |
| Shortcuts render as 'Ctrl S', in an accessory slot, never inside a label (apps/design-system/content/docs/components/keyboard-shortcut.mdx@86c813ec:9-11, :25-60) | None exist; ribbon KeyTips are Office's | — | — | S; KeyTips P |
| 'Set up' is the verb; 'Setting up …' is a live status beside a spinner (:144; apps/studio/components/layouts/ProjectLayout/BuildingState.tsx@86c813ec:69-77) | 'Setting Up mbiX...' (RibbonButtonView.cs:687) → 'Setting up...' in the 'Setup' group (W3). The noun is one word, 'Setup'; Supabase spells the noun both ways | — | 'Retry setup' after a failure (§5.13) | S |

### 6.2 Words Supabase leaves open

| Topic | Supabase | Xadd-in today | Cls |
|---|---|---|---|
| US or UK spelling | No rule; its UI strings use US forms, 'Create new organization' (apps/design-system/content/docs/ui-patterns/connect-interstitials.mdx@86c813ec:198), while its prose mixes 'color' and 'colour' (apps/design-system/content/docs/accessibility.mdx@86c813ec:77) | Labels say 'License' (RibbonButtonView.cs:144-145), tips and dialogs 'licence' (RibbonButtonView.cs:392-393; DataCommand.cs:384). Across mbiXaddin's C# string literals, logs included: 83 'license' against 17 'licence' | N → DC-W2 |
| Dates, times and numbers | No rule; the code ships three date formats (apps/design-system/content/docs/ui-patterns/charts.mdx@86c813ec:208; packages/ui-patterns/src/TimestampInfo/index.tsx@86c813ec:57-68) | About 15 format calls in five shapes, among them 'dd MMM, hh:mm tt' (DataCommand.cs:481; UpdateCommand.cs:440), 'yyyy-MM-dd HH:mm' (NotificationUi.cs:312), 'HH:mm' (NotificationUi.cs:297), 'dd MMMM yyyy' (SubscriptionCommand.cs:355), 'dd MMM, HH:mm' (DataExplorerPanel.cs:332). These follow the thread culture, so on an ar-SA machine an expiry date can come out in the Umm al-Qura calendar inside an English sentence; EtlStyles already guards this with the invariant culture (Xadd-in/mbiXaddin/UI/TaskPane/EtlStyles.cs:826-841) | N → DC-W2 |
| Copy feedback | No rule; components disagree, 'Copy' → 'Copied' held 1000 to 3000 ms (packages/ui-patterns/src/DataInputs/Input.tsx@86c813ec:49-58) | The copy icon flashes, with no words (LicenseActivationDialog.cs:534) | N → DC-W2 |
| Arabic and bilingual text | No i18n page; NavMenu fixes `dir='ltr'` (packages/ui/src/components/NavMenu/index.tsx@86c813ec:15-40) | Group labels 'English \| Arabic' and two Arabic-only labels (mbiXRibbon.Designer.cs:470, :591, :622); ModernDialog mirrors Arabic text but keeps English captions (Xadd-in/mbiXaddin/Infrastructure/UI/DialogHelper.cs:71-73; ModernDialog.cs:284-288) | N → DC-W2 |

### 6.3 Ten strings that break a rule

Each row breaks an S rule of §6.1, so these rows are examples, not classified rows. All ten reach a Release user.

| # | Where | Current | Rule broken | Corrected |
|---|---|---|---|---|
| W1 | Xadd-in/mbiXaddin/Core/UI/RibbonButtonView.cs:462, :466 | 'Checking Updates...' while the idle label reads 'Check for Updates' | Match the action verb (copywriting.mdx@86c813ec:186-191); sentence case (:231) | 'Checking for updates...', idle 'Check for updates'. Each label is also an icon key, so the rename waits on DC-W1 |
| W2 | RibbonButtonView.cs:463, :553-554 | 'Installing Update...' on the ribbon; the pane's 'Install Update' button turns into 'Installing…' | One state, one name; the loading label repeats verb and object and ends '...' (copywriting.mdx@86c813ec:186-191; apps/design-system/registry/default/example/copy-loading-states.tsx@86c813ec:25-33) | 'Installing update...' on both; the button 'Install update' |
| W3 | RibbonButtonView.cs:687, :758 | 'Setting Up mbiX... [■■■■□□□□□□] 40%' | Sentence case, 'Set up authentication' (copywriting.mdx@86c813ec:144); the product name spelled one way (:233-235; Xadd-in/mbiXaddin/Core/Identity.cs:39) | In the 'Setup' group: 'Setting up... [■■■■□□□□□□] 40%', ScreenTip 'Set up mbiX add-in'. If it stays in 'mbiX add-in': 'Setting up mbiX add-in...' |
| W4 | RibbonButtonView.cs:930 (family :910-991) | 'Get Assets', 'Assets Ready', 'Checking Assets...', '3 Assets Updated' | The owner's own rule, 'Reference files, never assets' (Xadd-in/mbiXaddin/Core/UI/CommandDialogCopy.cs:29-30); technical without jargon (copywriting.mdx@86c813ec:14) | 'Get reference files', 'Reference files ready', 'Checking reference files...', '3 files updated'. These icons key on states, not labels (RibbonButtonView.cs:822-832), so nothing else moves |
| W5 | Xadd-in/mbiXaddin/mbiXRibbon.cs:1146-1147 | Title 'Update Check'; body 'An unexpected error occurred while checking for updates. Please try again later.' | The guide's bad examples, 'An error occurred' and 'Something went wrong. Please try again.' (copywriting.mdx@86c813ec:70-73); a title that names the feature (:148-154) | Through CommandDialogCopy.Failed: 'Couldn't check for updates' / 'mbiX add-in couldn't check for updates. {cause} Try again in a moment.' |
| W6 | Xadd-in/mbiXaddin/UI/Commands/UpdateCommand.cs:352-356 | 'Unsaved Work Detected' / 'You have new unsaved workbooks that will be lost if you continue. Would you like to save them before restarting?' [Yes] [No]: Yes stops, No restarts, and Enter answers No | State the consequence and name the action (copywriting.mdx@86c813ec:193-209); labels describe outcomes (apps/design-system/content/docs/fragments/confirmation-modal.mdx@86c813ec:68); Cancel stays non-destructive (apps/design-system/content/docs/ui-patterns/modality.mdx@86c813ec:97) | 'Restart Excel without saving?' / 'Restarting now closes the new workbooks you haven't saved, and loses what is in them.' / [Restart without saving] `danger` · [Cancel], which holds Enter |
| W7 | Xadd-in/mbiXaddin/Infrastructure/Update/UpdateService.cs:539-544 | 'Excel is Running' over a body that lists '[Yes] Force close… [No] Proceed anyway… [Cancel] Abort' | AlertDialog takes one paragraph and no lists (apps/design-system/content/docs/components/alert-dialog.mdx@86c813ec:109); labels describe outcomes (confirmation-modal.mdx@86c813ec:68); sentence case | 'Close the other Excel windows?' / 'Other Excel windows are open. Closing them loses their unsaved work; installing with them open can fail.' / [Close them and update] `danger` · [Update anyway] · [Cancel] (as §4 DC-C12) |
| W8 | Xadd-in/mbiXaddin/Infrastructure/Security/LicenseService.cs:446-448 | Title 'License Security'; body 'Unable to verify license: {error} Please check your internet connection.' | A title that names a feature (copywriting.mdx@86c813ec:148-154); a fix that must fit the cause, and here a raw error (:64-80) | Through CommandDialogCopy.Failed: 'Couldn't verify your license' / 'mbiX add-in couldn't verify your license. {cause, in words} Try again in a moment.' |
| W9 | Xadd-in/mbiXaddin/UI/Commands/ActionRouter.cs:412-415 | Title 'Export Failed'; body "Failed to export '{key}' to Excel. Details: {ex.Message}", where {key} is an internal 'ENTITY\|VIEW' key | Technical without jargon (copywriting.mdx@86c813ec:14); what went wrong, then the fix (:64-73); sentence case (:231) | 'Couldn't export Material prices' / '{cause, in words}. {next step}', e.g. 'The workbook is protected. Unprotect it, then export again.' The table's display name, never its key |
| W10 | Xadd-in/mbiXaddin/Infrastructure/Engines/ExportEngine.cs:889-901 | 'Value must be between -79228162514264337593543950335 and 100.' when only a maximum is set, because the missing bound falls back to decimal.MinValue | Be specific about the problem: 'Maximum 255 characters', 'Password must be at least 8 characters' (copywriting.mdx@86c813ec:54, :79) | 'Must be 100 or less' (maximum only), 'Must be 0 or more' (minimum only), 'Must be from 0 to 100' (both). The alert's title already names the column (ExportEngine.cs:900) |

### 6.4 Decision candidates

#### DC-W1 · Case on the ribbon

Supabase uses sentence case for all UI text and title case only for page names in navigation and document titles (copywriting.mdx@86c813ec:128-130, :140-146, :229-232). Xadd-in's ribbon uses title case ('Check for Updates', 'Up to Date', 'Third Parties'), plus designer defaults the runtime overwrites ('add-in Version', 'icon Version', mbiXRibbon.Designer.cs:333, :339). Every state label is also its icon's key in icons_map.json, and an unknown key silently shows the default icon (RibbonButtonView.cs:136-140). The sibling product bars Office from governing anything Supabase covers (ScrapeX/docs/DESIGN-SYSTEM-SOURCES.md:260).

| Option | Effort | Risk | Impact | Maintenance |
|---|---|---|---|---|
| **A.** Sentence case for every group label, control label, ScreenTip and SuperTip; title case only for tab names, which are destinations. First move the icon lookup off the label onto explicit state keys, as the first-run caption, the asset button and the notifications menu already do (RibbonButtonView.cs:695, :810-832), then rename | Medium: icons_map.json keys, LabelVocabularyTests, StateIconCoverageTests | Medium, held by StateIconCoverageTests (Xadd-in/tests/Icon.Tests/StateIconCoverageTests.cs:11-22). The manifest is downloaded (Xadd-in/mbiXaddin/Core/UI/BootPresentation.cs:7-8), so if older installs read the same file, its old keys stay until they update | Four state buttons, Designer labels, the icon manifest | Lower: words change without touching icons |
| B. Title case on the ribbon only, sentence case everywhere else. It would match Office's own commands, by observation: no Office source was opened | Small: fix the odd defaults | Low | Designer | Low, but two rules |
| C. Leave as is | None | Low | — | Mixed case stays |

Why A: Supabase covers case, so a departure needs a reason, and the only one on offer, "match Office", is unsourced. Decoupling icons from words is also what the owner's DRY rule asks for. **Before:** the update button reads 'Check for Updates', then 'Checking Updates...', two phrasings in title case, and renaming either would blank its icon. **After A:** 'Check for updates', then 'Checking for updates...', and the icon follows the state, not the words.

#### DC-W2 · House rules where Supabase is silent

Spelling, dates and times, copy feedback, and Arabic text (§6.2).

| Option | Effort | Risk | Impact | Maintenance |
|---|---|---|---|---|
| **A.** One named source per gap: US spelling, as Supabase's UI strings and Xadd-in's labels already lean ('license'); one invariant English date and time formatter in Core/UI with one date shape and one time shape (today's majority is 'dd MMM, hh:mm tt'), Gregorian with English month names as EtlStyles already does; 'Copy' → 'Copied', the majority form in Supabase's components; 'English \| Arabic' only where the data itself is bilingual, with no translation layer until one is asked for | Small to medium: about 17 'licence' literals, about 15 date format calls (several of them dev), a formatter and its tests | Low: tests pin some of these words (CommandDialogCopyTests, RequiredUpdateCopyTests) | Core/UI copy, five commands | Low: one formatter |
| B. UK spelling ('licence', as the dialogs and SyncManager tell the user), with the same formatter | Small to medium: about 83 literals, many of them logs | Low | Labels, which are icon keys (DC-W1) | Low |
| C. Leave it to each call site | None | Medium: an ar-SA machine can print an Umm al-Qura expiry date in an English sentence (SubscriptionCommand.cs:352-355) | — | Drift |

Why A: one source of truth per kind of word, and the calendar edge is already solved once, in EtlStyles.cs:826-841. **Before:** the account card prints 'Expires: …' in the thread culture's calendar, while the update button's tip says 'dd MMM, hh:mm tt' and a notification row '[HH:mm]'. **After A:** one formatter gives the same English, Gregorian date and time everywhere, whatever the Windows locale.

#### DC-W3 · What ScreenTips and SuperTips say

Supabase: a tooltip says why, in one sentence (copywriting.mdx@86c813ec:108-124), and a button names its action (:17-36). Xadd-in's state buttons put the state in the label (RibbonButtonView.cs:22-53), the ScreenTip repeats it in title case (RibbonButtonView.cs:587-606), and the Data SuperTip is a report: an uppercased headline, 35 dashes, and 'SOURCE BREAKDOWN:' columns aligned with spaces (DataCommand.cs:505-545).

| Option | Effort | Risk | Impact | Maintenance |
|---|---|---|---|---|
| **A.** Label = the state, kept because the ribbon has no other status slot. ScreenTip = the command, verb + object ('Sync data'). SuperTip = one sentence of state and next step, then at most a few counts in sentence case ('3 sources updated, 12 unchanged'), no uppercase headings. Departure from 'one sentence', gap: hovering is the only way to read the last result without running again, since a click starts a new run | Medium: four views, the SuperTip builders, tests | Low | RibbonButtonView, DataCommand, IconCommand, UpdateCommand, SubscriptionCommand | Low |
| B. Supabase to the letter: one sentence everywhere; the counts only in the click's dialog, which already lists them (DataCommand.cs:399-413) | Small | Low | Same | Lowest: counts in one place |
| C. As today | None | Low | — | The report drifts from the labels |

Why A: the counts are worth a hover, and everything else follows Supabase. **Before:** after a sync, hovering the Data button shows 'DATA UPDATED', a row of dashes and space-aligned columns that line up only in a monospaced font. **After A:** ScreenTip 'Sync data'; SuperTip 'Updated 2 minutes ago. 3 sources updated, 12 unchanged. Click to sync again.'

### 6.5 Unresolved

- Office's own ribbon case: no Office source was opened, so DC-W1 B rests on observation only.
- Whether Excel's thread culture follows the Windows regional format; the Umm al-Qura edge in DC-W2 depends on it.
- Arabic dialogs: ModernDialog mirrors Arabic text but keeps English captions; whether any Release dialog shows Arabic text is not established.
- The tab name 'RateX' against the product name 'mbiX add-in' (mbiXRibbon.Designer.cs:188; Identity.cs:39): which one the user is meant to know.
- Whether a dialog should show the raw error at all, as ErrorDisplay does in a mono block (packages/ui-patterns/src/ErrorDisplay/ErrorDisplay.tsx@86c813ec:45-85), or keep it in the log.
- Whether the owner's vocabulary decisions of 2026-08-08 (CommandDialogCopy.cs:19-30) stand as owner preferences now that Supabase is the single reference; DC-P4 asks about one of them.

## 7. Naming and code organization

This section is the naming authority for the reference. The other sections use Supabase's own names: CSS custom properties (`--muted-foreground`), component types (`AlertDialog`), prop values (`variant="danger"`, `size="tiny"`) and animation names. §7.8 says how each becomes a C# name in Xadd-in, and §7.10 is the lookup table every other section defers to for C# names. §7.1–§7.7 record what Supabase does at the pin; §7.8–§7.12 propose Xadd-in's counterpart. Nothing is decided: the choices the evidence leaves open are DC-N1 to DC-N5 (§7.13), and nothing is built before the owner approves.

**Classes.** **S** Supabase covers it. **G** Supabase is silent and a named source covers it: a platform guideline, or Xadd-in's own written or coded convention, cited. **N** no source is chosen yet, so it is a decision candidate. **P** Office or Windows owns it (Xadd-in/docs/design-system/MBIXADDIN_GLOBAL_MAPPING.md:324-343), and the row says what Supabase still governs.

### 7.1 Supabase's taxonomy

| Element | Supabase at the pin | What the port takes | Cls |
|---|---|---|---|
| Three tiers | Atoms are single-purpose primitives on shadcn/ui, imported from `ui`. Fragments are ready-made composites (dialogs, empty states, forms, layout, navigation, data viz), imported from `ui-patterns`. UI patterns are guideline pages for whole sections (apps/design-system/content/docs/components/introduction.mdx@86c813ec:6-10; apps/design-system/content/docs/fragments/introduction.mdx@86c813ec:6-10; apps/design-system/content/docs/ui-patterns/introduction.mdx@86c813ec:6-17) | Atoms = owner-drawn WinForms primitives. Fragments = composed dialogs and panes. Patterns = guideline pages under Xadd-in/docs/design-system | S |
| One word, three meanings | `ui-patterns` names the fragment package, the guideline docs section and a Studio folder (apps/design-system/content/docs/fragments/introduction.mdx@86c813ec:10; apps/design-system/content/docs/ui-patterns/introduction.mdx@86c813ec:2-3; apps/design-system/content/docs/ui-patterns/modality.mdx@86c813ec:104) | Two words: "fragment" for code, "pattern" for guideline pages | S |
| Docs and code disagree | 59 atom, 26 fragment and 9 pattern docs; the patterns index lists 6 of the 9; carousel and pagination have no implementation; the InfoTooltip doc imports from `ui`, but the file is in ui-patterns (apps/design-system/content/docs/ui-patterns/introduction.mdx@86c813ec:10-15; apps/design-system/registry/examples.ts@86c813ec:304-339; packages/ui-patterns/src/info-tooltip.tsx@86c813ec:41). 44 of 59 atom docs still show shadcn's `@/components/ui/…` path (apps/design-system/content/docs/components/button.mdx@86c813ec:13) | Names come from packages/ui and packages/ui-patterns, never from a doc snippet | S |
| Ownership | Components are copied, not installed, and a component's design is kept apart from its implementation (apps/design-system/content/docs/index.mdx@86c813ec:16-20) | Xadd-in owns its port. No Supabase code ships; values are transcribed and attributed (§7.12) | S |

### 7.2 Files and exports

| Element | Supabase at the pin | Cls |
|---|---|---|
| shadcn atoms | One kebab-case file exporting a PascalCase family that shares the root: alert-dialog.tsx exports AlertDialog, AlertDialogTrigger … AlertDialogCancel (packages/ui/src/components/shadcn/ui/alert-dialog.tsx@86c813ec:388-399) | S |
| Supabase-authored atoms | A PascalCase folder with Name.tsx and an index barrel, `export * from './Button'` (packages/ui/src/components/Button/index.tsx@86c813ec:1). A legacy duplicate says so in JSDoc and names its successor (packages/ui/src/components/shadcn/ui/text-area.tsx@86c813ec:8) | S |
| Fragments | PascalCase folders with index.tsx, or Name/Name.tsx with Name.constants.ts and Name.types.ts beside it; a family shares a folder (Dialogs/ConfirmationModal.tsx); no root barrel (apps/design-system/registry/fragments.ts@86c813ec:10-27; packages/ui-patterns/src/Admonition/Admonition.constants.ts@86c813ec:1-3) | S |
| Exports | Named exports; forwardRef parts set displayName (packages/ui/src/components/Button/Button.tsx@86c813ec:275-277). Studio's README forbids default exports (apps/studio/components/README.md@86c813ec:38), yet 209 of 1,745 Studio files keep one | S |
| Compound parts | An internal XRoot exported as X; slots carry the parent's prefix (PageHeaderTitle, PageHeaderAside) and mark themselves with a kebab-case `data-slot` (packages/ui-patterns/src/PageHeader/index.tsx@86c813ec:44-65,270-280) | S |
| Constants | SCREAMING_SNAKE_CASE: DIALOG_PADDING_Y_SMALL, SIZE_VARIANTS, TYPE_TO_VARIANT (packages/ui/src/components/shadcn/ui/dialog.tsx@86c813ec:11-15; packages/ui/src/components/Button/Button.tsx@86c813ec:8; packages/ui-patterns/src/Admonition/Admonition.constants.ts@86c813ec:3-14) | S |
| Icons | A kebab-case SVG becomes a PascalCase component: my-new-icon.svg → MyNewIcon (apps/design-system/content/docs/icons.mdx@86c813ec:54,79) | S |
| Sidecars | A component with coupled constants, utils or types gets a folder: Name.tsx, Name.constants.ts, Name.utils.ts, Name.types.ts, index; otherwise one file (apps/studio/components/README.md@86c813ec:13-27) | S |
| Feature code | Studio's interfaces/ is organised by feature, 54 folders. Files are <Verb><Object><Kind> or <Object><Kind> (CreateBucketModal.tsx, NewBucketButton.tsx) with feature sidecars (Storage.constants.ts). Kind suffixes across Studio: Modal 84, Dialog 46, Button 46, Panel 40, Form 38, Sheet 30 (apps/studio/components/README.md@86c813ec:7-8; apps/studio/components/interfaces/Storage@86c813ec, directory listing) | S |

### 7.3 Props

| Element | Supabase at the pin | Port note | Cls |
|---|---|---|---|
| The style axis is `variant` | primary · default · secondary · outline · dashed · link · text · danger · warning (packages/ui/src/components/Button/Button.tsx@86c813ec:29-95). `type` is the HTML button type, default 'button' (:200); the comment about `htmlType` is stale (:173-174) | the axis is `Variant` | S |
| Planned renames | danger may become destructive, text may become ghost, and default may become the default value (apps/design-system/content/docs/components/button.mdx@86c813ec:52-106) | DC-N2 | S |
| "default" means three things | Button's `default` is the neutral bordered style, but a Button with no variant renders `primary` (Button.tsx@86c813ec:38-44,193). The shadcn Button's `default` is the brand fill and also its default (packages/ui/src/components/shadcn/ui/button.tsx@86c813ec:15,29-32). Alert and Badge use `default` for neutral (packages/ui/src/components/shadcn/ui/alert.tsx@86c813ec:16-17; packages/ui/src/components/shadcn/ui/badge.tsx@86c813ec:11) | In C#, a member named `Default` always means the neutral style; a control's default value is set explicitly (R3) | S |
| Size names | Supabase-authored parts spell sizes out: tiny · small · medium · large · xlarge, with xxlarge and xxxlarge in Button's icon map; shadcn parts abbreviate (default · sm · lg · icon), and Sheet adds xl · xxl · full (Button.tsx@86c813ec:126-133; packages/ui/src/components/shadcn/ui/dialog.tsx@86c813ec:78-88; packages/ui/src/components/shadcn/ui/sheet.tsx@86c813ec:77-85). Defaults: Button tiny, Input small, Dialog medium, AlertDialog small (Button.tsx@86c813ec:192; packages/ui/src/components/shadcn/ui/input.tsx@86c813ec:31; packages/ui/src/components/shadcn/ui/alert-dialog.tsx@86c813ec:132-142) | the spelled-out vocabulary only | S |
| Behaviour props | `loading` puts a spinner in the left slot, forces disabled and hides iconRight; `icon` fills the left slot; `iconRight`; `block` (full width); `rounded`; `asChild`; `disabled` is also a style (Button.tsx@86c813ec:97-112,180-186,206-214,242-267). `iconLeft` alone renders nothing, because the slot renders only when loading or icon is set (:208) | port Loading, Icon, IconRight, Block; drop iconLeft | S |
| Intent words | Button says danger; Alert, Badge and ConfirmationModal say destructive. ConfirmationModal maps default · destructive · warning onto Button primary · danger · warning. Admonition takes `type` with 8 values that collapse onto Alert's 3 variants (alert.tsx@86c813ec:16-20; packages/ui-patterns/src/Dialogs/ConfirmationModal.tsx@86c813ec:152-154; packages/ui-patterns/src/Admonition/Admonition.constants.ts@86c813ec:3-12) | each enum keeps its own component's words (DC-N2) | S |
| Open state | Legacy fragments take `visible` with onConfirm / onCancel; Radix atoms take `open` with onOpenChange (ConfirmationModal.tsx@86c813ec:21-35; apps/design-system/content/docs/ui-patterns/modality.mdx@86c813ec:112-117) | WinForms owns modality: ShowDialog and DialogResult, so there is no open prop to port. Supabase still governs which dialog type is used (§4 DC-C12) and its words | P |
| Events and label props | Events are mostly on<Event>, with handle<Event> exceptions (packages/ui-patterns/src/CodeBlock/CodeBlock.tsx@86c813ec:86-87). Text props end in Label in the dialog fragments (confirmLabel, cancelLabel, confirmLabelLoading) and in Text in SidePanel (ConfirmationModal.tsx@86c813ec:27-31; packages/ui/src/components/SidePanel/SidePanel.tsx@86c813ec:37-40) | C# events follow .NET (an `EventHandler` named for what happened). Label properties end in `Label`: ConfirmLabel, CancelLabel, ConfirmLabelLoading | S |
| Booleans | `loading` and `isLoading` both exist; Dialog takes `hideClose` while Sheet takes `showClose` (dialog.tsx@86c813ec:97; sheet.tsx@86c813ec:160-165) | one affirmative name per concept, as .NET's guidelines ask: `Loading`, `ShowClose` | S |

### 7.4 The variant mechanism

| Element | Supabase at the pin | WinForms counterpart | Cls |
|---|---|---|---|
| cva | `cva(base, {variants, defaultVariants, compoundVariants})` in 19 files of packages/ui and 5 of ui-patterns; prop types come from `VariantProps<typeof x>`; Sheet crosses side × size with compoundVariants (Button.tsx@86c813ec:3-13; sheet.tsx@86c813ec:67-158) | one enum per axis, and one style table per component keyed by those enums. The table is the only place a variant's colours and sizes live | S |
| One shared size map | SIZE_VARIANTS is spread into Button, Input, Select and MultiSelect (Button.tsx@86c813ec:100-102; input.tsx@86c813ec:12-27; packages/ui/src/components/shadcn/ui/select.tsx@86c813ec:31-39) | one `ControlSize` height table shared by the button and the field shells | S |
| Exported helpers | `buttonVariants` styles a link as a button; `alertVariants` serves custom wrappers (apps/design-system/content/docs/components/button.mdx@86c813ec:22-29; apps/design-system/content/docs/components/alert.mdx@86c813ec:36) | the style table is public, so another control can paint as a button | S |
| Constant names | 40 cva constants: 20 camelCase xVariants, 16 PascalCase XVariants, 4 others (input.tsx@86c813ec:12; packages/ui/src/components/TreeView/TreeView.tsx@86c813ec:25; packages/ui/src/components/shadcn/ui/navigation-menu.tsx@86c813ec:46) | no majority to follow, so C# names the table `<Component>Styles` | S, departure (gap) |
| Where defaults live | shadcn atoms use defaultVariants. Button's defaultVariants block sits inside `variants`, so cva ignores it; the real defaults come from destructuring: size 'tiny', variant 'primary' (Button.tsx@86c813ec:113-119,192-193) | every control states its default; none relies on an enum's zero value | S |
| Other mechanisms | a lookup map (TYPE_TO_VARIANT), conditional cn(), and data-* hooks such as data-size and data-[state=open] (Admonition.constants.ts@86c813ec:3-12; Button.tsx@86c813ec:225) | lookup tables carry over; data-* has no WinForms analogue | S |
| The caller's class wins | `cn(variants, className)`: className comes last and wins, locked by a regression test (Button.tsx@86c813ec:230; apps/studio/components/ui/CodeEditor/CodeEditor.test.tsx@86c813ec:10-13) | no per-call colour override: a view chooses a variant, never a colour (§7.11) | S, departure (study-backed: §7.11 counts 61 colour constructors and 193 CSS colours in view code, which is how per-call overrides accumulate) |

### 7.5 The token-naming grammar

| Element | Supabase at the pin | Port rule | Cls |
|---|---|---|---|
| The grammar the docs teach | Primitives background, foreground, border, brand, warning, destructive. foreground DEFAULT, -light, -lighter, -muted; background -surface-100/200/300, -alternative, -overlay, -control, -button; border -secondary, -alternative, -overlay, -control, -strong, -stronger, -button, -button-hover; brand, warning and destructive steps 200–600 plus DEFAULT (apps/design-system/content/docs/tailwind-classes.mdx@86c813ec:14-21,31,87-190) | not used for new names (next row) | S |
| Those names are legacy | compat.css calls them backwards-compatibility aliases: "Nothing new should reference them", and entries are deleted as callers move (packages/ui/build/css/source/compat.css@86c813ec:1-11). foreground-light → muted-foreground; foreground-lighter and foreground-muted → tertiary-foreground; surface-100 → card; border-strong and border-control → input; border-button-hover → border-stronger (:15-55) | C# names follow the semantic tokens | S |
| The semantic grammar | A role and its ink, in pairs: background/foreground, card, popover, primary, secondary, tertiary, muted, accent, warning, destructive and info, each with a -foreground; plus field, control-raised, border, input, ring, border-{destructive, warning, info, brand} and border-control-hover (packages/ui/build/css/source/semantic.css@86c813ec:144-266) | the C# member set (§7.10) | S |
| Compat-only tokens | --border-overlay and --border-stronger have formulas only in compat.css (compat.css@86c813ec:45-53) | kept under those names: no semantic name exists for them | S |
| -default, -hover, steps | -default marks the DEFAULT member and is dropped from the utility (`--brand-default` → `bg-brand`); -hover marks hover; steps run 200–600 (packages/ui/build/css/themes/light.css@86c813ec:37-59; packages/config/css/theme.css@86c813ec:62-81) | the C# name keeps the suffix (BrandDefault), so `--primary` and brand never blur. light.css comments `--warning-default` out (:48), so no WarningDefault member exists | S |
| Shorthands | text-muted, bg-surface-100 and border-strong come from Tailwind v4 namespaces (--text-color-*, --background-color-*, --border-color-*). The documented bare `bg-surface` is never generated (tailwind-classes.mdx@86c813ec:43-51; theme.css@86c813ec:297-357) | not ported: one C# name per token | S |
| Radix scales | `--color-{hue}-{100…1200}`; `scale` is slate in light and gray in dark. color-usage.mdx's `--colors-{name}{1..12}` matches no file (packages/config/css/colors.css@86c813ec:1-30; apps/design-system/content/docs/color-usage.mdx@86c813ec:75-78) | not ported until a chart needs one | S |
| Deprecated names | --color-border-* used outside borders is "discouraged and deprecated"; bare `bg` is only an alias of bg-default (theme.css@86c813ec:322-335; packages/config/css/utilities.css@86c813ec:7-14) | not ported | S |
| Typography names | heading-title, heading-subSection, text-subTitle, text-code-inline mix kebab and camel; text-default is both a type style and a colour (packages/config/typography.css@86c813ec:2-51; theme.css@86c813ec:353) | C# type roles take the size step names (TextXs …); §2.4 maps them | S |
| Stale doc claims | tokens are said to be exported from Figma by packages/ui/internals/tokens, which does not exist, and written as hsl(--background-default), while the pin uses oklch (tailwind-classes.mdx@86c813ec:23,70) | read the CSS, not the prose | S |

### 7.6 Composition and reuse

| Element | Supabase at the pin | Xadd-in counterpart | Cls |
|---|---|---|---|
| Folder roles | layouts/ holds page structure; interfaces/ holds components coupled to one interface; ui/ holds components reused across pages (apps/studio/components/README.md@86c813ec:5-11). There is no import-direction rule, and 60 ui/ files import interfaces/ | Infrastructure/UI (reused), UI/TaskPane/Views (one interface each), HostControl and TaskPaneManager (layout) | S |
| Component template | `interface ComponentAProps` and a named export (README.md@86c813ec:29-42) | public API carries XML doc comments (Xadd-in/mbiXaddin/GUIDE/mbiXaddin — Conventions & Coding Rules.md:636) | S |
| Wrappers keep the public name | TextConfirmModalWrapper.tsx exports TextConfirmModal, which adds a feature flag (apps/studio/components/ui/TextConfirmModalWrapper.tsx@86c813ec:3-7) | in C# the file name equals the type name, so a wrapper takes a name of its own | S, departure (study-backed: UpdateRequiredView.cs holds class SimpleUpdateView, Xadd-in/mbiXaddin/UI/TaskPane/Views/UpdateRequiredView.cs:33) |
| Use the shared fragment | FormItemLayout over hand-composed fields; Admonition over Alert, "if in doubt, stick with Admonition"; DiscardChangesConfirmationDialog with no custom wrapper (apps/design-system/content/docs/ui-patterns/forms.mdx@86c813ec:47; apps/design-system/content/docs/fragments/admonition.mdx@86c813ec:16; apps/design-system/content/docs/fragments/confirmation-modal.mdx@86c813ec:65) | DialogHelper stays the one way into a dialog; Rule 8's IRibbonItemDescriptor is the same rule for ribbon items (Conventions & Coding Rules.md:420-464) | S |
| One focus recipe | prefer focus-ring and focus-inset to copied class stacks (apps/design-system/content/docs/accessibility.mdx@86c813ec:32,79) | one focus painter that every owner-drawn control calls (§8.5) | S |
| When not to share | Data Table has no shared component, because its composition depends on the use case (apps/design-system/content/docs/ui-patterns/tables.mdx@86c813ec:60-70) | the wrong abstraction is a finding too (Xadd-in/mbiXaddin/GUIDE/DRY.md:232; ScrapeX/CLAUDE.md:26-33) | S |

### 7.7 Test conventions

| Element | Supabase at the pin | Xadd-in counterpart | Cls |
|---|---|---|---|
| Where tests live | Name.test.tsx beside Name.tsx: 7 in packages/ui, 25 in ui-patterns, 325 in Studio; 3 of 49 shadcn atoms have one (packages/ui/src/components/Button/Button.test.tsx@86c813ec:5) | tests/<Area>.Tests projects, xUnit 2.9.2 on net8 (Xadd-in/tests/UI.Tests/UI.Tests.csproj:4,13); pure sources are file-linked in, because the VSTO project cannot be referenced (Xadd-in/tests/TESTING.md:37-58) | S, departure (gap: a net48 VSTO project cannot sit beside its tests) |
| Stack and naming | vitest, @testing-library/react and user-event; `describe('#Button')` with `it('should …')` beside plain behaviour sentences (Button.test.tsx@86c813ec:1-3,21-22; packages/ui-patterns/src/Dialogs/ConfirmationModal.test.tsx@86c813ec:7-23) | xUnit methods named as behaviour sentences (Xadd-in/tests/Core.Tests/FakeAsyncGuardTests.cs:143,176) | S |
| Find controls by role and name | `getByRole('button', {name: 'Discard changes'})` (ConfirmationModal.test.tsx@86c813ec:23) | the WinForms counterpart reads AccessibilityObject.Role and Name: DC-A6 | S |
| Hand-typed lists drift | Button.test.tsx's TYPES includes 'alternative', which buttonVariants does not define (Button.test.tsx@86c813ec:8-19) | enumerate the enum (Enum.GetValues), never a typed list | S |
| Regression tests | they cite the PR behind them and lock the behaviour (CodeEditor.test.tsx@86c813ec:5-13) | watch the test fail first; guard every guard (Xadd-in/tests/TESTING.md:9-35,60-74) | S |

### 7.8 Naming rules for Xadd-in

Xadd-in has no written naming rule. The Conventions guide holds ten coding rules and a checklist, and its only naming items are "Magic strings in SystemConstants" and XML docs on public API (Xadd-in/mbiXaddin/GUIDE/mbiXaddin — Conventions & Coding Rules.md:9-22,636-637). MASTER INSTRUCTION asks each reviewed file for a naming-and-location check (Xadd-in/mbiXaddin/GUIDE/MASTER INSTRUCTION.md:269-275). The code shows the cost: one role carries three names, DialogTheme `Body`, ViewerTheme `Text` and EtlStyles `Text` (Xadd-in/mbiXaddin/Infrastructure/UI/DialogTheme.cs:56; Xadd-in/mbiXaddin/UI/TaskPane/Views/LogViewerPanel.cs:75; Xadd-in/mbiXaddin/UI/TaskPane/EtlStyles.cs:30). The rules below would fill that gap.

| # | Rule | Source | Cls |
|---|---|---|---|
| R1 | PascalCase for types, members and enum values. A Supabase name is transliterated word by word: `--muted-foreground` → MutedForeground, `xlarge` → XLarge, DIALOG_PADDING_Y_SMALL → DialogPaddingYSmall. A spacing half-step keeps Tailwind's digits: `py-1.5` → Spacing.Step1_5, a deliberate exception to .NET's no-underscore rule so the name maps back one to one | .NET Framework Design Guidelines, capitalization conventions; XLarge as spelled by System.Web.UI.WebControls.FontSize | G |
| R2 | A token member is named after Supabase's semantic custom property, never after a legacy alias; the two compat-only tokens keep their compat names | packages/ui/build/css/source/compat.css@86c813ec:4-7,45-53; packages/ui/build/css/source/semantic.css@86c813ec:144-266 | S |
| R3 | One enum per Supabase prop, named `<Component><Prop>` (ButtonVariant, AlertVariant, BadgeVariant, AdmonitionType), plus `ControlSize` for the shared SIZE_VARIANTS and `DialogSize` for dialog widths. Members are Supabase's values in source order. No control relies on an enum's zero value: each sets its Supabase default (Button tiny, Input small) and a test asserts it | Button.tsx@86c813ec:8,29-95,192-193; input.tsx@86c813ec:31; dialog.tsx@86c813ec:78-88; ScrapeX's per-control default test (ScrapeX/tests/test_the_control_heights_are_supabases_sizes.py:297) | S |
| R4 | An owner-drawn control's class name is the Supabase component type plus a prefix | DC-N3 | N |
| R5 | Feature classes are <Object><Kind> or <Verb><Object><Kind>, with the kind as suffix: Dialog, View, Command, Service, Builder. One public type per file, and the file is named after it | Studio's feature naming (apps/studio/components/interfaces/Storage@86c813ec, directory listing); Xadd-in's suffixes, from the class names in Infrastructure/UI and UI/TaskPane/Views; UpdateRequiredView.cs holds SimpleUpdateView (Xadd-in/mbiXaddin/UI/TaskPane/Views/UpdateRequiredView.cs:33) | S |
| R6 | Private fields are `_camelCase` with a control-type prefix: `_btnExport`, `_lblInfo`, `_cmbTable` | Xadd-in's code (Xadd-in/mbiXaddin/UI/TaskPane/Views/DataExplorerPanel.cs:42-50) | G |
| R7 | Ribbon ids keep their type prefixes: tab, grp, btn, mnu, dd, tgl, splitbtn, sep. The Designer Name is also the CONTROL_KEY, the icons_map ControlName and the Icons/<folder>. The defaults group1 … group11 are renamed in a PR of their own. The first-run group the owner asked for on 2026-11-29 is `grpFirstRunSetup`, holding `btnFirstRunSetup`, after the state flag `AddinState.IsFirstRunSetup`; it has no _SYS_RIBBON_CONTROLS row and no icons_map entry, because it shows before either exists | Xadd-in/mbiXaddin/mbiXRibbon.Designer.cs:37-104; Xadd-in/mbiXaddin/GUIDE/[GUIDE] Document Library.md:142-155; Conventions & Coding Rules.md:658-670; Xadd-in/mbiXaddin/Core/AddinState.cs:133 | P (Office draws the Ribbon; Supabase governs its words, in §6) |
| R8 | Magic strings live in SystemConstants. A Supabase constant becomes a PascalCase static member of its token or style class | Conventions & Coding Rules.md:637; dialog.tsx@86c813ec:11-15 | S |
| R9 | Every file opens with the FILE / NAMESPACE banner and 3 to 5 lines on what it does, its role and why it exists. The token file's banner names the notice that pins its values, never the SHA itself | Xadd-in/mbiXaddin/Infrastructure/UI/DialogTheme.cs:1-9; Xadd-in/mbiXaddin/GUIDE/MASTER INSTRUCTION.md:277-281 | G |
| R10 | Comments are written in English | Xadd-in/mbiXaddin/GUIDE/[Guide] Claude.md:66 | G |

### 7.9 Folder layout under mbiXaddin/

Proposed; DC-N1 decides the token placement.

| Folder | Holds | Supabase tier | Tested in | Cls |
|---|---|---|---|---|
| Core/UI/DesignSystem/ (new) | ThemeColors.cs (colour roles, one instance per theme); DesignMetrics.cs (Spacing, Radius, TypeScale, ControlHeights, DialogWidths, motion durations and curves); Variants.cs (the enums); `<Component>Styles` tables. Pure: System.Drawing.Color and nothing from WinForms or VSTO | tokens: packages/ui/build/css, packages/config/css | file-linked into tests/UI.Tests, as BootPresentation already is (Xadd-in/tests/UI.Tests/UI.Tests.csproj:49; Xadd-in/tests/TESTING.md:37-58) | S |
| Infrastructure/UI/ (exists) | Owner-drawn atoms and fragments: the button, the dialog base, the alert dialog, FileListDialog. DialogTheme keeps only WinForms work: Scale, fonts, RoundRect, DWM chrome | atoms and fragments | a WinForms test project (DC-A6) | S |
| UI/TaskPane/Views/ (exists) | Feature views; a view reads tokens and style tables and writes no literal | interfaces | the literal guard (§7.11) | S |
| UI/Commands/ (exists) | Ribbon commands; their words come from Core/UI copy classes | — | UI.Tests | G (Xadd-in's layout: Xadd-in/mbiXaddin/UI/Commands/IconCommand.cs:327-338; Xadd-in/mbiXaddin/Core/UI/CommandDialogCopy.cs:13-30) |
| docs/design-system/ (exists) | Guideline pages (patterns), this reference, and the notice that pins Supabase (DC-N5) | UI patterns | the citation test (§7.12) | S |
| tests/UI.Tests/DesignSystem/ (new) | ThemeColorsTests (formulas, §2 DC-F9), ContrastTests (§8.2 and §8.3), DesignLiteralGuardTests with literals-frozen.json, SupabasePinTests; the WCAG ratio helper lives here, its only caller | — | — | G (Xadd-in/tests/TESTING.md:60-74) |

### 7.10 Lookup table: Supabase name → C# name

Proposed names; DC-N1 to DC-N3 can change the containers, not the member grammar.

| Supabase | C# | Replaces today | Cls |
|---|---|---|---|
| `--background` · `--foreground` · `--foreground-contrast` | ThemeColors.Background · Foreground · ForegroundContrast | DialogTheme.Surface, FooterSurface, Body; ViewerTheme.Background, Text; EtlStyles Bg, Text | S |
| `--card` · `--popover` · `--secondary` | Card · Popover · Secondary | EtlStyles Card; plan-picker list | S |
| `--muted` · `--accent` · `--tertiary` (translucent) | Muted · Accent · Tertiary, stored as ARGB | ViewerTheme.SurfaceAlt, SidebarHover, RowSelected; DialogTheme.SelectionBg, ButtonSecondaryHover | S |
| `--muted-foreground` · `--tertiary-foreground` | MutedForeground · TertiaryForeground | DialogTheme.Label, TextMuted; ViewerTheme.TextMuted, TextFaint | S |
| `--field` · `--control-raised` | Field · ControlRaised (ARGB) | DialogTheme.FieldFill | S |
| `--primary` · `--primary-foreground` · `--ring` | Primary · PrimaryForeground · Ring (ARGB) | DialogTheme.AccentPrimary; ViewerTheme.AccentExcelGreen (§2 DC-F1) | S |
| `--warning` · `--destructive` · `--info` and each `-foreground` | Warning, WarningForeground, Destructive, DestructiveForeground, Info, InfoForeground | AccentWarn, AccentError, AccentQuestion; LvlWarn, LvlError, LvlInfo; EtlStyles Warning, Error, Primary | S |
| `--border` · `--input` · `--border-control-hover` | Border · Input · BorderControlHover (ARGB) | HairLine, WindowBorder, RowSeparator, FieldBorder, ButtonSecondaryBorder; ViewerTheme.Border, BorderStrong | S |
| `--border-overlay` · `--border-stronger` (compat-only) | BorderOverlay · BorderStronger (ARGB) | — | S |
| `--border-warning` · `-destructive` · `-info` · `-brand` | BorderWarning · BorderDestructive · BorderInfo · BorderBrand (ARGB) | EtlStyles alert borders | S |
| `--brand-default` · `--brand-link` · `--brand-200` … `-600` | BrandDefault · BrandLink · Brand200 … Brand600 | EtlStyles Success | S |
| `--warning-200` … `-600` · `--destructive-default` · `--destructive-200` … `-600` | Warning200 … Warning600 · DestructiveDefault · Destructive200 … Destructive600 | ViewerTheme.RowWarnBg, RowErrorBg; EtlStyles badge pairs | S |
| SIZE_VARIANTS tiny … xlarge | `enum ControlSize { Tiny, Small, Medium, Large, XLarge }` with ControlHeights 26 · 34 · 38 · 42 · 50 px (§2.10) | DialogTheme.ButtonHeight 28 | S |
| Dialog size tiny … xxxlarge | `enum DialogSize { Tiny, Small, Medium, Large, XLarge, XXLarge, XXXLarge }` with DialogWidths | ModernDialog's fixed widths | S |
| Button `variant` | `enum ButtonVariant { Primary, Default, Secondary, Outline, Dashed, Link, Text, Danger, Warning }` (DC-N2) | FluentButton.IsPrimary | S |
| Alert and ConfirmationModal `variant` · Badge `variant` · Admonition `type` · StatusIcon | AlertVariant { Default, Destructive, Warning } · BadgeVariant { Default, Warning, Success, Destructive, Secondary } · AdmonitionType (8 values) · StatusIconVariant { Info, Critical, Warning, Check } | MessageBoxIcon severity mapping | S |
| rounded-xs · -sm · -md · -lg · -full | Radius.Xs · Sm · Md · Lg · Full (2 · 4 · 6 · 8 · pill) | FluentButton radius 5; focus radius 3 | S |
| Tailwind spacing step n | Spacing.Step{n}, n × 4 px (Step1_5 = 6). Never a private scale: ScrapeX's `--sp-5` is 24px where Supabase's `p-5` is 20px (ScrapeX/design/tokens.css:288-296) | DialogTheme.ButtonSpacing; ModernDialog padding 24 | S |
| text-xs · -sm · -base · -lg · -xl · -2xl | TypeScale.TextXs · TextSm · TextBase · TextLg · TextXl · Text2Xl | DialogTheme.FontLabel, FontBody, FontTitle | S |
| `duration-200` · `ease-out` · animation names | Motion.Duration200 · Easing.EaseOut · the keyframe name in PascalCase (`fade-in` → FadeIn); §3 owns which exist | FluentDialog fade timers | S |
| Button · Dialog · AlertDialog · InputGroup · Select · Tabs · Badge · Admonition · StatusIcon | the prefixed class names of DC-N3 (option A: MbiButton, MbiDialog, MbiAlertDialog, MbiInputGroup for §4 DC-C9's field shell, MbiSelect for the plan picker …) | FluentButton, FluentDialog, ModernDialog; the HWID field host and the plan picker in LicenseActivationDialog | N |
| Input · Select (native) · Checkbox · RadioGroup · Table · Tabs (native) | TextBox · ComboBox (DropDownList) · CheckBox · RadioButton · DataGridView or ListView · TabControl | — | P (Windows draws them; Supabase governs labels, words, spacing and grouping) |
| `buttonVariants`, `alertVariants` | ButtonStyles, AlertStyles: per variant, size and state, the token for fill, border, text and icon | FluentButton's inline colour picks | S |

### 7.11 One source of truth for tokens, and the guard that holds it

**The rule.** A view writes no colour and no size. It names a token, a style table entry or a variant. Literal values exist only in Core/UI/DesignSystem. That is Supabase's own reason for tokens: retheme from one place without editing hundreds of files (apps/design-system/content/docs/theming.mdx@86c813ec:24-30). It is also the owner's DRY rule, "every important piece of knowledge should have a clear single source of truth" (Xadd-in/mbiXaddin/GUIDE/DRY.md:18), and DialogTheme already claims the role in a comment that nothing enforces (Xadd-in/mbiXaddin/Infrastructure/UI/DialogTheme.cs:5-9).

**What a scan finds today** in the 36 non-Designer .cs files under Infrastructure/UI and UI/, comments blanked first (computed with the shapes below):

| Shape | Count | Where | Cls |
|---|---|---|---|
| `Color.FromArgb(` | 61 | DialogTheme 19, LogViewerPanel 25, EtlInspectorView 10, ModernDialog 3, SchemaGuidePanel 3, FluentDialog 1 | S, departure (gap: no token layer yet) |
| `Color.<Name>` (Transparent and Empty allowed) | 11 | FluentButton 3, EtlInspectorView 2, LogViewerPanel 2, four files with 1 | S, departure (gap) |
| CSS colours inside strings (hex, `rgb(`, `rgba(`) | 193 | EtlStyles 164, EtlInfoBuilder 28, SchemaGuidePanel 1 | S, departure (gap) |
| `Scale(<number>)` | 134 | LicenseActivationDialog 55, FileListDialog 31, UpdateRequiredView 29, ModernDialog 9, FluentDialog 7, DialogTheme 3 | S, departure (gap) |
| `new Padding(<number>` · `new Size(<number>` · `Width/Height = <number>` | 25 · 3 · 40 | the task-pane views | S, departure (gap) |
| `new Font(…, <number>` | 38 | SchemaGuidePanel 7, LogViewerPanel 8, LicenseActivationDialog 8, DialogTheme 5, and four more files | S, departure (gap) |

**The guard**, modelled on three tests that already work:

| Test (xUnit, tests/UI.Tests/DesignSystem) | Does | Modelled on | Cls |
|---|---|---|---|
| No_view_gains_a_colour_or_size_literal | Scans Infrastructure/UI and UI/ after blanking comments; counts each shape per file; fails when a count exceeds literals-frozen.json, and prints the new table in the message | ScrapeX/tests/test_every_value_is_one_supabase_uses.py:33-41; comment blanking from Xadd-in/tests/Core.Tests/FakeAsyncGuardTests.cs:91-133 | G |
| The_frozen_list_only_shrinks | Fails when a count fell but the file was not lowered, so a removed literal cannot come back | ScrapeX/tests/test_every_value_is_one_supabase_uses.py:43-51 | G |
| The_scanner_finds_every_shape_it_hunts | A sample holding each shape must be caught; `&#9679;` (an HTML entity in EtlStyles), an issue number in a comment, Color.Transparent and SystemColors.Window must not | ScrapeX/tests/test_vendor.py:460-491; Xadd-in/tests/Core.Tests/FakeAsyncGuardTests.cs:175-196 | G |
| The_scan_reads_the_add_in | Fails when the project root is not found or fewer files than expected are read, so the guard never passes on nothing | Xadd-in/tests/Core.Tests/FakeAsyncGuardTests.cs:145-148 | G |

Edges the scope must name:
- **Exempt files.** Core/UI/DesignSystem (the tokens). `*.Designer.cs`, which the designers generate (HostControl's AutoScaleDimensions, Xadd-in/mbiXaddin/UI/TaskPane/HostControl.Designer.cs:14-15). Infrastructure/Engines/ExportEngine.cs, whose colours are worksheet output, a separate surface. IconService's `currentColor` → `#000000` swap, which belongs to the icon pipeline (Xadd-in/mbiXaddin/Infrastructure/Icon/IconService.cs:1385; §2 DC-F7).
- **Allowed in views.** `Color.Transparent` and `Color.Empty`, which are sentinels, not colours. `SystemColors.*`, the audit's native adapter (Xadd-in/docs/design-system/MBIXADDIN_UI_AUDIT.md:696-698) and the high-contrast palette (§8.8).
- **The IE inspector.** It has no CSS variables (Xadd-in/docs/design-system/MBIXADDIN_UI_AUDIT.md:893), so EtlStyles must format hex from ThemeColors at build-string time. Its 164 literals leave by that route, not by an exemption.
- **Three-digit hex.** ScrapeX's pattern skips an all-decimal triple such as `#333`, to spare issue numbers, and says so (ScrapeX/tests/test_vendor.py:425-447). Xadd-in's comments are blanked before the scan, so it can catch every triple.
- **Scaled sizes.** `Scale(16)` becomes `Scale(Spacing.Step4)`. Fonts stay in points, never scaled (Xadd-in/mbiXaddin/Infrastructure/UI/DialogTheme.cs:77-78).

### 7.12 The pin, recorded once

Today Xadd-in's repository never names Supabase and holds no pin. ScrapeX records the pin once, `Commit 86c813ec03e340ffbe4aeb97cd0c5bee7a0ead94 (2026-08-28)` in design/supabase.NOTICE.txt (ScrapeX/design/supabase.NOTICE.txt:20). `pinned_commit()` parses that line, the tools import it, and the tests fail when a reading or a citation names another commit (ScrapeX/tools/read_supabase_tokens.py:129-134; ScrapeX/tests/test_every_value_is_one_supabase_uses.py:53-60; ScrapeX/tests/test_the_design_docs_cite_supabase_at_the_pin.py:133). Xadd-in has the same pattern for its version: "One number, one place" in Directory.Build.props, which VersionConsistencyTests reads and every consumer must derive from (Xadd-in/Directory.Build.props:3-4,40-42; Xadd-in/tests/Core.Tests/VersionConsistencyTests.cs:44-50,86-95). That test also explains why it checks instead of generating code: a generator step in the VSTO publish pipeline is riskier (:20-23).

Readers of the pin, whichever file holds it (DC-N5):

| Reader | Asserts | Cls |
|---|---|---|
| SupabasePinTests | exactly one 40-hex commit in the pin file | G (Xadd-in/tests/Core.Tests/VersionConsistencyTests.cs:44-50) |
| The citation test | every `@<hex>` in docs/design-system/*.md and in Core/UI/DesignSystem comments is a prefix of the pin | G (ScrapeX's citation guard, ScrapeX/tests/test_the_design_docs_cite_supabase_at_the_pin.py:133-158) |
| ThemeColorsTests | the reading the constants were checked against carries the same commit | G (ScrapeX's provenance guard, ScrapeX/tests/test_the_provenance_markers_say_who_owns_each_value.py:256) |
| Study tooling | ScrapeX's checkout tool fetches by full SHA into ~/.cache/scrapex/supabase-<sha12> (ScrapeX/tools/checkout_supabase_pin.py:33,52-55); a Xadd-in study passes the SHA it read from the pin file | G |

### 7.13 Decision candidates

Effort, risk, impact and maintenance are judged against Xadd-in as it stands. Each names one recommendation; the owner decides.

**DC-N1. Where the tokens live, and under which names.**

| Option | Effort | Risk | Impact | Maintenance |
|---|---|---|---|---|
| A. New pure ThemeColors, DesignMetrics and Variants in Core/UI/DesignSystem under Supabase's semantic names. DialogTheme keeps only WinForms work and reads them; ViewerTheme is deleted; EtlStyles builds its CSS from ThemeColors | medium: DialogTheme has 221 references in 7 files, ViewerTheme 102 in 1, EtlStyles 236 in 5 (most are helpers, not colours) | low, if moved file by file under the literal guard | the tokens become testable in net8; one vocabulary | one table; §2 DC-F9's formula test |
| B. Rename DialogTheme's members in place and point ViewerTheme and EtlStyles at it | small to medium | DialogTheme calls Graphics.FromHwnd (Xadd-in/mbiXaddin/Infrastructure/UI/DialogTheme.cs:35-43), so it cannot be linked into the net8 tests: the tokens stay untested | one vocabulary | a token change is untestable |
| C. Keep the three palettes and write Supabase's names in comments, as ScrapeX did | small | name traps: ScrapeX's `--muted` is text where Supabase's is a surface, and its `--accent` is the brand where Supabase's is a neutral overlay (ScrapeX/design/tokens.css:110-217) | none | three places to change |

Recommended: **A**, because it meets TESTING.md's "extract the decision, then test the decision" (Xadd-in/tests/TESTING.md:37-58) and the owner's single source of truth.
Before → after: today a hover grey lives in four places under four names: DialogTheme.ButtonSecondaryHover #F0F0F0, ViewerTheme.SidebarHover #EAEAEA, EtlStyles #F5F5F5 and #EBEBEB (Xadd-in/mbiXaddin/Infrastructure/UI/DialogTheme.cs:110; Xadd-in/mbiXaddin/UI/TaskPane/Views/LogViewerPanel.cs:70; Xadd-in/mbiXaddin/UI/TaskPane/EtlStyles.cs:90,114). After: every hover reads ThemeColors.Light.Accent, which composites to #f3f3f3 on the canvas, and a dark Excel gets #1e1f1e from the same name.

**DC-N2. Variant names where Supabase disagrees with itself.**

| Option | Effort | Risk | Impact | Maintenance |
|---|---|---|---|---|
| A. Each enum takes its own component's values at the pin: ButtonVariant.Danger and .Text; AlertVariant.Destructive. `Default` is neutral wherever it appears; defaults are explicit | small | two words for one intent, as at the pin | names grep straight back to Button.tsx and alert.tsx | a rename at a later pin is mechanical |
| B. The docs' planned names now: Destructive and Ghost for the button | small | names that no file renders at the pin (apps/design-system/content/docs/components/button.mdx@86c813ec:80-98) | one word per intent | must track whether the rename lands |
| C. One shared Intent enum (Default, Warning, Destructive) beside a style-only ButtonVariant | medium | a structure Supabase does not have | fewer enums | a mapping of our own to maintain |

Recommended: **A**: explicit, one to one with the pin.
Before → after: FluentButton has only `IsPrimary` (Xadd-in/mbiXaddin/Infrastructure/UI/FluentButton.cs:24), and ModernDialog makes its first button primary (Xadd-in/mbiXaddin/Infrastructure/UI/ModernDialog.cs:239), so 'Excel is Running' paints its force-close [Yes] in the accent fill (Xadd-in/mbiXaddin/Infrastructure/Update/UpdateService.cs:539-544). After: the call reads `Variant = ButtonVariant.Danger`, the style table gives destructive-300 with --foreground text (18.61:1 in light), and an omitted Size is Tiny because the button's constructor says so, not because Tiny is the enum's zero.

**DC-N3. Class names for owner-drawn controls.** Supabase's stems collide with WinForms: Button and Label exactly; Checkbox and Tooltip differ from CheckBox and ToolTip only in case; Switch exists in System.Diagnostics.

| Option | Effort | Risk | Impact | Maintenance |
|---|---|---|---|---|
| A. A product prefix on Supabase's type: MbiButton, MbiDialog, MbiAlertDialog, then MbiInputGroup, MbiSelect, MbiTabs, MbiBadge, MbiAdmonition, MbiStatusIcon only when built. Feature classes keep their names; task-pane views end in View; file equals type | small: FluentButton has 14 references in 5 files, FluentDialog 8 in 4, ModernDialog 11 in 5 | low | the stem names the Supabase type, the prefix says "ours, owner-drawn" | none |
| B. Supabase's names verbatim in a DesignSystem namespace | small | `Button` collides with System.Windows.Forms.Button in every file that imports both | exact names | aliases in every such file |
| C. Keep FluentButton, FluentDialog and ModernDialog | none | "Fluent" names Microsoft's design system while the code follows Supabase | none | a mapping to remember |

Recommended: **A**, explicit over clever. Mbi follows the project's own mbiXaddin and mbiXRibbon.
Before → after: a reader of LicenseActivationDialog meets FluentButton and has to look up that it is Supabase's Button. After: MbiButton with `Variant = ButtonVariant.Default`, and the Supabase source is one search away.

**DC-N4. How strict the literal guard is at the start.**

| Option | Effort | Risk | Impact | Maintenance |
|---|---|---|---|---|
| A. The frozen list (§7.11): today's per-file counts may only fall | small: four tests and one JSON file | low | every new literal fails at once; old ones leave as files are touched | lower the JSON when a count falls |
| B. Zero tolerance after a one-off migration of all 505 literals | large | high: one PR across 14 files and the inspector CSS | immediate | none |
| C. Colours only for now | small | sizes keep drifting: 134 Scale(<number>) calls | partial | low |

Recommended: **A**, ScrapeX's tested route (#699).
Before → after: a PR adds `Color.FromArgb(255, 249, 231)` to LogViewerPanel today and nothing notices. After: the guard fails with "LogViewerPanel.cs FromArgb 26 > 25" and the message names ThemeColors.Warning200.

**DC-N5. Where the pin is recorded.**

| Option | Effort | Risk | Impact | Maintenance |
|---|---|---|---|---|
| A. docs/design-system/supabase.NOTICE.txt with ScrapeX's structure: a `Commit <sha>` line, the files read, the licence texts and a statement of changes. It is the one place, it travels with the add-in as content, and the §7.12 readers parse it | small | low; whether shipping it is required is a legal reading (ScrapeX takes the cautious one, ScrapeX/design/supabase.NOTICE.txt:71-84) | attribution and pin in one file, as in ScrapeX | a re-pin edits one line, and the tests list what else to reopen |
| B. A `<supabasePin>` property in Directory.Build.props, read like addinVersion, with a notice that carries no SHA | small | the notice and the pin can drift apart | Xadd-in's own pattern | two files to keep in step |
| C. Only the `@86c813ec` citations in the docs | none | nothing checks them; a re-pin leaves stale citations | none | manual |

Recommended: **A**: one file that is both pin and attribution, as ScrapeX's notice is; ScrapeX also carries it into every distribution and fails the build when a copy goes missing (ScrapeX/design/supabase.NOTICE.txt:10-20).
Before → after: today the pin exists only in ScrapeX and in this draft. After A, moving to a newer Supabase commit edits one line, and SupabasePinTests then lists every token constant and every document citation still naming 86c813ec.

## 8. Accessibility, measured

Supabase's own minimum is a four-line checklist: keyboard-focusable controls, everything announceable by a screen reader, legible and scalable text, usable on smaller and older devices (apps/design-system/content/docs/accessibility.mdx@86c813ec:13-20). It states no contrast target. The shorthand colours are only called "contrast-checked" (apps/design-system/content/docs/color-usage.mdx@86c813ec:6), so the bar here is WCAG 2.2 AA (G), measured against Supabase's own values. Where Office or Windows draws a surface, the host's behaviour stands and the row says what Supabase still governs. Classes are as in §7.

### 8.1 Method

- **Ratios.** WCAG 2 relative luminance on 8-bit hex. Every colour is computed from Supabase's formulas (packages/ui/build/css/source/semantic.css@86c813ec:144-266, with the inputs of packages/ui/build/css/themes/light.css@86c813ec:1-26 and packages/ui/build/css/themes/dark.css@86c813ec:1-13) by §2's method: OKLCH → sRGB, clipped, rounded half up. A translucent token is composited over the plate beneath from unrounded channels. The recomputed tokens equal §2's values, including the dark brand/10 fill behind T34 and T37 (#172720).
- **Thresholds.** SC 1.4.3: 4.5:1 for text, 3:1 for large text, which is at least 18 pt, or 14 pt bold. The type steps proposed in §2 (DC-F4: 9 to 11.25 pt regular) are all normal text. SC 1.4.11: 3:1 for the parts that identify a control or its state, for focus indicators and for meaningful icons. A disabled control is exempt from both.
- **Plates.** The canvas (`--background`) is the Dialog plate (packages/ui/src/components/shadcn/ui/dialog.tsx@86c813ec:72). Menus sit on `--secondary` and Sheets on `--popover` (packages/ui/src/components/shadcn/ui/dropdown-menu.tsx@86c813ec:87; packages/ui/src/components/shadcn/ui/sheet.tsx@86c813ec:63). In light, card, popover and secondary all clamp to #ffffff.

### 8.2 Text pairs

Ratio, then foreground · plate hex where a composite is involved. **fail** marks a ratio under the row's threshold.

| # | Text on plate | Where at the pin | Light | Dark | Cls |
|---|---|---|---|---|---|
| T1 | foreground on background | body text; Dialog | 20.28 | 15.99 | S |
| T2 | foreground on card | Card (packages/ui/src/components/shadcn/ui/card.tsx@86c813ec:10) | 20.62 | 15.14 | S |
| T3 | foreground on popover | Sheet | 20.62 | 14.67 | S |
| T4 | foreground on secondary | menus, Select content, toasts (packages/ui/src/components/shadcn/ui/sonner.tsx@86c813ec:29-47) | 20.62 | 14.19 | S |
| T5 | foreground on accent over secondary | highlighted menu item (dropdown-menu.tsx@86c813ec:105) | 18.92 (#f5f5f5) | 12.51 (#282a29) | S |
| T6 | foreground on field | Input value (packages/ui/src/components/shadcn/ui/input.tsx@86c813ec:14) | 19.76 (#fafafa) | 16.26 (#111211) | S |
| T7 | muted-foreground on background | text-foreground-light: dialog and Alert descriptions (packages/ui/src/components/shadcn/ui/alert-dialog.tsx@86c813ec:226-253) | 9.28 | 9.80 | S |
| T8 | muted-foreground on card | Badge default on surface-75 (packages/ui/src/components/shadcn/ui/badge.tsx@86c813ec:8-22) | 9.44 | 9.28 | S |
| T9 | muted-foreground on secondary | menu body text (dropdown-menu.tsx@86c813ec:87) | 9.44 | 8.70 | S |
| T10 | muted-foreground on field | read-only Input (input.tsx@86c813ec:14-15) | 9.04 | 9.96 | S |
| T11 | tertiary-foreground on background | text-foreground-lighter: captions, inactive Tabs (packages/ui/src/components/shadcn/ui/tabs.tsx@86c813ec:29) | 5.40 | 6.52 | S |
| T12 | tertiary-foreground on card | Card description (card.tsx@86c813ec:41) | 5.49 | 6.18 | S |
| T13 | tertiary-foreground on secondary | menu label, toast description (dropdown-menu.tsx@86c813ec:167; sonner.tsx@86c813ec:29-47) | 5.49 | 5.79 | S |
| T14 | tertiary-foreground on field | Input placeholder (input.tsx@86c813ec:14-15) | 5.26 | 6.63 | S |
| T15 | tertiary-foreground on control-raised | Select placeholder (packages/ui/src/components/shadcn/ui/select.tsx@86c813ec:50) | 5.40 | 6.23 (#181918) | S |
| T16 | foreground-contrast on foreground | secondary Button: text-background on bg-foreground (packages/ui/src/components/Button/Button.tsx@86c813ec:45-50) | 20.28 | 15.99 | S |
| T17 | primary-foreground on primary | ink on `--primary` (semantic.css@86c813ec:161-170) | 10.19 | 9.12 | S |
| T18 | warning-foreground on warning | ink on the warning fill (semantic.css@86c813ec:227-237) | 6.92 | 10.65 | S |
| T19 | destructive-foreground on destructive | ink on the destructive fill | 5.67 | 8.60 | S |
| T20 | info-foreground on info | ink on the info fill | 5.15 | 7.34 | S |
| T21 | warning as text on background | text-warning, "sparingly" (color-usage.mdx@86c813ec:10) | **2.89 fail** (#ca8a10) | 9.67 | S, departure proposed (study-backed: DC-A1) |
| T22 | destructive as text on background | text-destructive | 5.80 | 7.82 | S |
| T23 | info as text on background | text-info | 5.23 | 6.67 | S |
| T24 | brand-default as text on background | text-brand | **1.96 fail** (#3fcf8e) | 9.25 | S |
| T25 | brand-link on background | "the green text that meets contrast" (apps/design-system/content/docs/typography.mdx@86c813ec:15) | 4.67 (#0a844e) | 8.12 | S |
| T26 | brand-600 on background | Button link variant (Button.tsx@86c813ec:66) | 5.15 | 11.76 | S |
| T27 | foreground on brand-400 · dark brand-500 | primary Button (Button.tsx@86c813ec:30-37) | 13.07 | 6.48 | S |
| T28 | foreground on destructive-300 · dark -400 | danger Button (Button.tsx@86c813ec:80-87) | 18.61 | 11.70 | S |
| T29 | foreground on warning-300 · dark -400 | warning Button (Button.tsx@86c813ec:88-95) | 18.81 | 11.30 | S |
| T30 | foreground on destructive-200 | Alert destructive, error toast (packages/ui/src/components/shadcn/ui/alert.tsx@86c813ec:13-27; sonner.tsx@86c813ec:50-54) | 20.21 | 15.66 | S |
| T31 | muted-foreground on destructive-200 | Alert destructive description | 9.25 | 9.60 | S |
| T32 | foreground on warning-200 | Alert warning, warning toast | 19.97 | 14.74 | S |
| T33 | muted-foreground on warning-200 | Alert warning description | 9.14 | 9.04 | S |
| T34 | foreground on the Admonition success fill | brand-400/15 in light, brand/10 in dark (packages/ui-patterns/src/Admonition/Admonition.tsx@86c813ec:48-51) | 18.91 (#e8f9f1) | 13.49 (#172720) | S |
| T35 | warning-600 on warning/10 | Badge warning, 9px uppercase (badge.tsx@86c813ec:8-22) | **2.73 fail** (#dc7b18 · #f8f2e6) | 5.79 | S, departure proposed (study-backed: DC-A1) |
| T36 | destructive on destructive/10 | Badge destructive | 5.02 | 6.72 | S |
| T37 | brand-600 on brand/10 | Badge success | 4.82 (#eaf9f2) | 9.92 | S |
| T38 | foreground on accent over background | text Button hover, selected row (Button.tsx@86c813ec:73-79) | 18.59 (#f3f3f3) | 14.32 | S |
| T39 | muted-foreground at 60% over secondary | DropdownMenuShortcut, opacity-60 on the menu's text colour (dropdown-menu.tsx@86c813ec:87,186) | **3.19 fail** (#909090) | **4.02 fail** (#7d7e7d) | S |
| T40 | foreground at 50% over background | any disabled control, opacity-50 (Button.tsx@86c813ec:107-108) | 3.88, exempt | 4.77, exempt | S |

### 8.3 Icon, border and focus pairs (3:1)

| # | Graphic on plate | Where at the pin | Light | Dark | Cls |
|---|---|---|---|---|---|
| N1 | border over background | hairlines and separators; owes 3:1 only where it alone marks a boundary | 1.19 (#e9e9e9) | 1.20 | S |
| N2 | input over field, against background | Input boundary, border-control (input.tsx@86c813ec:14) | **1.44 fail** (#d5d5d5) | **1.38 fail** (#2e2f2f) | S |
| N3 | input over control-raised | Select trigger boundary, border-strong (select.tsx@86c813ec:50) | **1.39 fail** | **1.52 fail** | S |
| N4 | border-overlay | menu and popover frame (dropdown-menu.tsx@86c813ec:87) | 1.39 | 1.42 | S |
| N5 | border-stronger | highlighted border, Button hover border | 1.55 | 1.62 | S |
| N6 | border-control-hover over field | Input hover and focus border (input.tsx@86c813ec:14) | **2.13 fail** (#b0b0b0) | **2.27 fail** | S |
| N7 | border-control-hover | default Button hover border (Button.tsx@86c813ec:41) | 2.06 | 2.32 | S |
| N8 | ring over background | focus-ring (packages/config/css/utilities.css@86c813ec:184-198) | **1.47 fail** (#98e3c0) | 3.55 (#2e7a57) | S |
| N9 | ring over card | focus-ring on a card | **1.48 fail** | 3.51 | S |
| N10 | ring over secondary | focus-inset in menus and lists (utilities.css@86c813ec:200-208) | **1.48 fail** | 3.38 | S |
| N11 | tertiary-foreground on the default Button fill | default, outline and text Button icons (Button.tsx@86c813ec:137-143) | 5.40 | 6.18 | S |
| N12 | brand-600 on brand-400 · dark brand-500 | primary Button icon (Button.tsx@86c813ec:136) | 3.32 | 4.76 | S |
| N13 | destructive on destructive-300 · -400 | danger Button icon (Button.tsx@86c813ec:144) | 5.33 | 5.73 | S |
| N14 | warning on warning-300 · -400 | warning Button icon (Button.tsx@86c813ec:145) | **2.68 fail** | 6.84 | S, departure proposed (study-backed: DC-A1) |
| N15 | tertiary-foreground on control-raised | Select chevron (select.tsx@86c813ec:62) | 5.40 | 6.23 | S |
| N16 | tertiary-foreground on background | an icon tinted like text (apps/design-system/content/docs/icons.mdx@86c813ec:12-20) | 5.40 | 6.52 | S |
| N17 | warning on background | bare warning StatusIcon (packages/ui/src/components/StatusIcon.tsx@86c813ec:91-96) | **2.89 fail** | 9.67 | S, departure proposed (study-backed: DC-A1) |
| N18 | destructive-600 on background | bare critical StatusIcon (StatusIcon.tsx@86c813ec:65-70) | 5.19 | 6.08 | S |
| N19 | warning-600 tile against background | warning tiles of StatusIcon, Alert and Admonition (alert.tsx@86c813ec:13-27) | **2.997 fail**; 3.05 on #ffffff | 6.93 | S, departure proposed (study-backed: DC-A1) |
| N20 | warning-200 glyph on the warning-600 tile | the same tiles | **2.95 fail** | 6.39 | S, departure proposed (study-backed: DC-A1) |
| N21 | destructive-200 glyph on the destructive-600 tile | critical tiles | 5.17 | 5.96 | S |
| N22 | foreground-contrast on tertiary-foreground | Info StatusIcon tile (StatusIcon.tsx@86c813ec:39-44) | 5.40 | 6.52 | S |
| N23 | success glyph on its tile | white on bg-brand; dark brand-link on brand-500/50 (packages/ui-patterns/src/Admonition/AdmonitionIcons.tsx@86c813ec:15-27) | **1.99 fail** | 5.55 | S, departure proposed (study-backed: DC-A1) |
| N24 | foreground on background | active Tabs underline (tabs.tsx@86c813ec:29); checked Checkbox fill (packages/ui/src/components/shadcn/ui/checkbox.tsx@86c813ec:24) | 20.28 | 15.99 | S |
| N25 | Checkbox border at rest | (checkbox.tsx@86c813ec:20-24) | **1.41 fail** (#d7d7d7) | **1.48 fail** | S |
| N26 | brand-default on background | Switch on track (packages/ui/src/components/shadcn/ui/switch.tsx@86c813ec:10) | **1.96 fail** | 9.25 | S |
| N27 | white thumb on brand-default | Switch on thumb (switch.tsx@86c813ec:26) | **1.99 fail** | **2.00 fail** | S |
| N28 | accent on background | Switch off track | **1.09 fail** | **1.12 fail** | S |
| N29 | tertiary-foreground on accent | Switch off thumb on its track (switch.tsx@86c813ec:26) | 4.95 | 5.84 | S |
| N30 | primary on background | RadioGroup border and dot (packages/ui/src/components/shadcn/ui/radio-group.tsx@86c813ec:31,37) | **1.99 fail** | 9.12 | S |
| N31 | foreground at 20% over background | Dialog close X at rest: opacity-20 on Studio's body text colour (dialog.tsx@86c813ec:117; apps/studio/styles/globals.css@86c813ec:193-198) | **1.59 fail** (#cbcbcb) | **1.77 fail** | S, departure proposed (study-backed: §8.4) |
| N32 | foreground at 70% over popover | Sheet close X at rest (sheet.tsx@86c813ec:184) | 8.19 | 7.77 | S |

### 8.4 What fails, and what Xadd-in shows today

Dark passes every text pair except the menu shortcut (T39). Its failures are graphics: every control boundary (N2–N7, N25, N28), the Switch thumb (N27) and the dimmed close X (N31). Light fails all of those, and three groups more:
- **The warning hue** as text or as a glyph on a light plate, light only: T21, T35, N14, N17, N19, N20 → DC-A1.
- **Green as text or as a small graphic on white**, light only: T24, N23, N26, N30. text-brand-link (T25) is Supabase's own fix for text. Xadd-in draws no Switch or RadioGroup of its own (they stay native, P); a success glyph would follow DC-A1's rule with `--primary-foreground` on `--primary` (T17, 10.19:1).
- **The focus ring**, light only: N8–N10 → §2 DC-F5 and §4 DC-C8.
- **Every control boundary**, both themes: N2–N7, N25, N28. No Supabase border reaches 3:1; §2 DC-F5 covers it.
- **The close X at rest**, both themes: N31. §4 DC-C4 option A rests it in `text-foreground-lighter`, the legacy name of `--tertiary-foreground` (5.40:1 light, 6.52:1 dark): a Supabase token in a different composition, a study-backed departure.
- **Menu shortcut text**, both themes: T39. It matters only once a menu shows shortcuts; none does today.

Today's Xadd-in pairs (light only; computed) and the Supabase pair that would replace each:

| Today | Ratio | Supabase pair | Ratio | Via | Cls |
|---|---|---|---|---|---|
| Warning dialog title #F0A400 on #FFFFFF (Xadd-in/mbiXaddin/Infrastructure/UI/ModernDialog.cs:184-187; Xadd-in/mbiXaddin/Infrastructure/UI/DialogTheme.cs:118) | **2.10** | foreground on background | 20.28 | DC-A1, §2 DC-F4 | S |
| Warning primary button: white on #F0A400 (Xadd-in/mbiXaddin/Infrastructure/UI/FluentButton.cs:103) | **2.10** | warning Button: foreground on warning-300 | 18.81 | DC-N2 | S |
| DialogTheme.TextMuted #787878 on white, and on FieldFill #F7F7F7 (DialogTheme.cs:58,62) | **4.42**, **4.12** | tertiary-foreground on background, on field | 5.40, 5.26 | §7.10 | S |
| ViewerTheme.TextFaint #969696 (Xadd-in/mbiXaddin/UI/TaskPane/Views/LogViewerPanel.cs:77) | **2.96** | tertiary-foreground | 5.40 | §7.10 | S |
| EtlStyles Muted #A0A0A0 on the #FFFFFF card (Xadd-in/mbiXaddin/UI/TaskPane/EtlStyles.cs:29) | **2.61** | tertiary-foreground on card | 5.49 | §7.10 | S |
| LvlWarn #F0A400 text (LogViewerPanel.cs:85); EtlStyles warning text #C67F00 (EtlStyles.cs:159,170,281) | **2.10**; **3.26** | warning words in foreground, beside a warning glyph | 20.28 | DC-A1 | S |
| Schema Guide priorities 'U' #B49614 and 'I' #D78214 (Xadd-in/mbiXaddin/UI/TaskPane/Views/SchemaGuidePanel.cs:184-185) | **2.87**, **2.96** | the letter in foreground; the hue moves to a fill (DC-A1) | 20.28 | DC-A1 | S |
| IndianRed #CD5C5C (Xadd-in/mbiXaddin/UI/TaskPane/Views/DataExplorerPanel.cs:302) | **3.98** | destructive as text | 5.80 | §7.10 | S |
| Body #323232 | 12.82 | foreground | 20.28 | §7.10 | S |
| Secondary button border #CCCCCC; window border #D8D8D8 (DialogTheme.cs:109,53) | 1.61; 1.43 | input; border | 1.39; 1.19 | §2 DC-F5 | S |
| Close glyph #828282 (DialogTheme.cs:113) | 3.84 | X at rest: 1.59 Supabase-exact, 5.40 at tertiary-foreground | — | §4 DC-C4 | S, departure (study-backed) |
| Primary focus: a white dotted ring on #217346 (FluentButton.cs:97-101) | 5.82 | ring over background | **1.47** | §2 DC-F5, §4 DC-C8 | S |

### 8.5 Focus visibility

| Element | Supabase at the pin | WCAG 2.2 and platform | Xadd-in today | Cls |
|---|---|---|---|---|
| When it shows | `:focus-visible` only, so a click shows no ring (accessibility.mdx@86c813ec:71,75) | WinForms' `ShowFocusCues`, which turns on once the user starts using the keyboard (Windows keyboard cues) | drawn whenever the button is Focused, mouse or keyboard (Xadd-in/mbiXaddin/Infrastructure/UI/FluentButton.cs:97) | S (the WinForms mechanism is G) |
| One indicator | one shared colour for every variant; primary, danger and warning do not change it (accessibility.mdx@86c813ec:77) | — | two indicators: a white dotted ring inside primary buttons, a 2px accent border on secondary ones (FluentButton.cs:97-101,111-112) | S |
| Never removed without a replacement | (accessibility.mdx@86c813ec:76) | SC 2.4.7 Focus Visible (AA) | owner-drawn list rows draw no focus (Xadd-in/mbiXaddin/Infrastructure/UI/LicenseActivationDialog.cs:419-437; LogViewerPanel.cs:1534-1550). WinForms marks the focused row with DrawItemState.Focus, and a token-coloured focus-inset can be drawn there | S |
| Contrast | ring N8–N10 | SC 1.4.11 (3:1); SC 2.4.13 Focus Appearance (AAA): an area at least a 2px perimeter, changing 3:1 between states | — | S (decided in §2 DC-F5 and §4 DC-C8) |
| Never animated | (accessibility.mdx@86c813ec:78) | — | drawn instantly | S |
| Not hidden by other content | — | SC 2.4.11 Focus Not Obscured (Minimum) (AA) | the plan list opens as a ToolStripDropDown over the dialog, and focus moves into it (LicenseActivationDialog.cs:309-344) | G |
| Native controls | — | TextBox, ComboBox and DataGridView draw their own focus | standard controls | P (Supabase still governs: never remove an indicator) |

### 8.6 Keyboard paths

| Path | Supabase at the pin | Platform | Xadd-in today | Cls |
|---|---|---|---|---|
| Reach | every interactive element reachable; anything a mouse does, a keyboard does (accessibility.mdx@86c813ec:24,107) | SC 2.1.1 Keyboard (A), SC 2.4.3 Focus Order (A); WinForms tabs through TabStop controls in TabIndex order | 0 TabIndex assignments, so the order is creation order (grep; Xadd-in/docs/design-system/MBIXADDIN_GLOBAL_MAPPING.md:272,357) | S |
| Activation | Enter and Space activate, with preventDefault (accessibility.mdx@86c813ec:94-100) | a WinForms Button takes Space, and Enter as AcceptButton | the plan picker (a Panel) and the inspector tabs (Labels) handle Click only (LicenseActivationDialog.cs:219-231; Xadd-in/mbiXaddin/UI/TaskPane/Views/EtlInspectorView.cs:151-169) | S |
| Mouse-only controls | — | — | the painted close X is hit-tested on mouse down only; CopyIconButton and the HWID box have TabStop = false (Xadd-in/mbiXaddin/Infrastructure/UI/FluentDialog.cs:326-331; LicenseActivationDialog.cs:197,642-654) | S → DC-A4, §4 DC-C4, DC-C6 |
| Dismissal | Dialog closes on Escape or outside click; AlertDialog only through Cancel, Action or Escape (apps/design-system/content/docs/components/dialog.mdx@86c813ec:13-15; apps/design-system/content/docs/components/alert-dialog.mdx@86c813ec:96-100) | Form.CancelButton | FluentDialog maps Escape through KeyPreview (FluentDialog.cs:50,55); LicenseActivationDialog sets AcceptButton and CancelButton (:302-303) | S |
| Default and first focus | Radix's defaults, not in the checkout | Form.AcceptButton answers Enter | ModernDialog focuses the default button, the first button by default (ModernDialog.cs:106,239,256): Yes in 'Excel is Running' | G → §4 DC-C1 |
| Radio groups | Tab enters once; arrows move; Space selects (accessibility.mdx@86c813ec:111-115) | native RadioButtons in one container behave this way | none today | P (Supabase governs the labels and the grouping) |
| Tabs | Supabase leaves the model to Radix; ScrapeX names WAI-ARIA APG Tabs as the source (ScrapeX/docs/DESIGN-SYSTEM-SOURCES.md:218) | TabControl: Ctrl+Tab and the arrows | the inspector's Labels → §4 DC-C6 | G (the native tab control's keyboard model, as in §4.3; a native TabControl itself is P, and Supabase governs the tab words and the underline recipe) |
| Skip ahead | skip links and jump-to shortcuts for long content (accessibility.mdx@86c813ec:117-125) | no WinForms counterpart; Office moves between its regions with F6 (to verify for task panes) | the Log Viewer's search box | G |
| Ribbon | — | Alt or F10 shows KeyTips; Office draws them, and a tab or control can carry a KeyTip | no KeyTip anywhere, Designer or code (grep; Xadd-in/mbiXaddin/mbiXRibbon.Designer.cs) | P (Supabase governs the labels the KeyTips sit on) → DC-A5 |
| Dialog access keys | silent (web) | Windows convention: an underlined access key; WinForms reads `&` in Text | none: no `&` in any label (grep) | G → DC-A5 |
| Task pane entry | — | Office owns the pane frame and the move into it | native controls inside | P (Supabase governs everything drawn inside the pane) |

### 8.7 AccessibleName and AccessibleRole

Supabase's rules: a meaningful icon gets `aria-label`; a purely visual one gets `aria-hidden`, but never a focusable element (accessibility.mdx@86c813ec:143-159). Button hides its icon container, so its name is its text (Button.tsx@86c813ec:217). An icon-only control carries words: the Dialog close button's sr-only "Close" (dialog.tsx@86c813ec:122). Visual scaffolding gets sr-only text (accessibility.mdx@86c813ec:161-169). Alert has `role="alert"` (alert.tsx@86c813ec:37). Tests find controls by role and name (packages/ui-patterns/src/Dialogs/ConfirmationModal.test.tsx@86c813ec:23). The WinForms counterparts are Control.AccessibleName, AccessibleDescription and AccessibleRole; a custom AccessibleObject (CreateAccessibilityInstance) for painted parts; and AccessibilityNotifyClients when a name or state changes (G: .NET Framework 4.8 WinForms accessibility). Xadd-in sets none of them (grep), and the audit lists them as debt (MBIXADDIN_GLOBAL_MAPPING.md:270,358).

| Control | Today | Role → name | Cls |
|---|---|---|---|
| FluentButton, a Button | PushButton with its Text as name, from Button (FluentButton.cs:22) | unchanged; an icon-only button gets an AccessibleName | S |
| CopyIconButton, a Control with TabStop = false (LicenseActivationDialog.cs:642-654) | no role, no name, unreachable | PushButton named with its label (its words belong to §6) → §4 DC-C13, into which DC-A4 is merged | S |
| Plan picker, a Panel with a Click handler (LicenseActivationDialog.cs:219-231) | no role, unreachable | ComboBox, its value the chosen plan, on the owner-drawn picker → §4 DC-C13 (DC-A4 merged) | S |
| Painted close X (FluentDialog.cs:190-209) | no accessible object | if an X stays (§4 DC-C4), a PushButton named "Close", as Supabase does | S |
| ModernDialog's title and message, painted with TextRenderer (ModernDialog.cs:184-197); Form.Text unset (grep) | a screen reader gets only the focused button's name | Supabase renders them as text parts, AlertDialogTitle and AlertDialogDescription (alert-dialog.tsx@86c813ec:226-253) → DC-A2 | S |
| FileListDialog's file table, painted with DrawString (Xadd-in/mbiXaddin/Infrastructure/UI/FileListDialog.cs:253-288,325-326) | rows not exposed | a native ListView in Details view → DC-A2 | S |
| Owner-drawn ListBox rows: plan list, Log Viewer sidebar (LicenseActivationDialog.cs:311-319; LogViewerPanel.cs:1495-1499) | the ListBox exposes its own items (to verify that each item's name carries what the row draws: price, level) | List and ListItem | P (Supabase governs what each row says) |
| Inspector tab Labels (EtlInspectorView.cs:151-169) | static text | PageTab in a PageTabList, or TabControl → §4 DC-C6 | S |
| Colour-only status: Log Viewer level colours, inspector status dots (LogViewerPanel.cs:84-87; EtlStyles.cs:203-214) | colour alone | a word or glyph beside the colour (SC 1.4.1; MBIXADDIN_GLOBAL_MAPPING.md:275) | G |
| Ribbon controls; icon-only social buttons with ShowLabel = false (mbiXRibbon.Designer.cs:394-426) | Office exposes each control's Label (to verify that a hidden label is still read) | — | P (Supabase governs the words) |
| The ribbon's text progress bar `[■■■■□□□□□□] 40%` in the first-run label and tip (Xadd-in/mbiXaddin/Core/UI/RibbonButtonView.cs:92-128,687) | a screen reader may read every glyph (to verify) | the name carries words and the percent; the bar is decoration. A loading label is verb-ing + object (apps/design-system/content/docs/copywriting.mdx@86c813ec:174-191) | P (Supabase governs the words) |
| Announcements | the inspector's alerts carry role='alert' (EtlStyles.cs:560); ModernDialog plays a system sound per severity (ModernDialog.cs:108-118) | WinForms' UI Automation notifications arrived in .NET Framework 4.8 behind compatibility switches; whether they are on inside Excel's add-in domain is to verify | G |

### 8.8 Windows high-contrast mode

| Element | Source | Proposed behaviour | Xadd-in today | Cls |
|---|---|---|---|---|
| Supabase | silent: no forced-colours handling. ScrapeX records it as a gap to study against CSS Color Adjustment (ScrapeX/docs/DESIGN-SYSTEM-SOURCES.md:214) | the source is Windows' contrast themes | — | G |
| Detection | `SystemInformation.HighContrast`, and `SystemEvents.UserPreferenceChanged` when it changes (.NET Framework 4.8) | read when a dialog opens or a pane activates, like §2 DC-F2's theme read | nothing checks it (grep) | G |
| Palette | Windows contrast themes give colour pairs: Window and WindowText, Highlight and HighlightText, GrayText for disabled, HotTrack for links, ButtonFace and ButtonText | one solid SystemColors palette for every owner-drawn surface → DC-A3 | fixed light colours on every custom surface | N |
| Translucent tokens | contrast themes are solid colours | no alpha: muted, accent, the border alphas and the ring all map to solid pairs | — | G |
| Native controls and SystemColors panes | Windows draws them in the theme (Xadd-in/docs/design-system/MBIXADDIN_UI_AUDIT.md:696-698) | keep | DataExplorerPanel, SchemaGuidePanel, UserGuideView | P (Supabase governs layout, type, spacing, words) |
| Ribbon | Office draws the ribbon in the theme; custom images are drawn as given (to verify) | the label carries the meaning, so an icon that fades loses nothing (apps/design-system/content/docs/icons.mdx@86c813ec:6-10) | 16 and 32px custom images | P (Supabase governs the icon-and-label pairing) |
| IE inspector | how MSHTML treats author colours under a contrast theme is to verify | its CSS is built from the same palette as everything else (DC-A3) | fixed CSS colours | N |

### 8.9 Text size, DPI and target size

| Element | Supabase and WCAG | Xadd-in today | Cls |
|---|---|---|---|
| Text that scales | "legible and scalable" (accessibility.mdx@86c813ec:19); SC 1.4.4 Resize Text (AA) | fonts in points follow display DPI (Xadd-in/mbiXaddin/Infrastructure/UI/DialogTheme.cs:77-78). Layout scales once per process by the primary screen's DPI (:35-43); task panes and the Log Viewer use raw pixels; no per-monitor DPI (MBIXADDIN_GLOBAL_MAPPING.md:276). Whether WinForms in Excel follows Windows' separate "Text size" setting is unverified | G |
| Target size | Supabase gives the Dialog close X an invisible 24px extension (dialog.tsx@86c813ec:118; packages/config/tailwind-plugins/hit-area.css@86c813ec:31-50) and table actions 8px (apps/design-system/content/docs/components/table.mdx@86c813ec:197); SC 2.5.8 Target Size (Minimum) (AA) asks 24 × 24 | at 96 DPI the close box is 28 × 28 (FluentDialog.cs:95-99), the copy button 34 × 26 (LicenseActivationDialog.cs:148,186,204), dialog buttons 84 × 28 (DialogTheme.cs:104-105): all pass | S |

### 8.10 Decision candidates

**DC-A1. The warning hue in the light theme.** Supabase's warning family fails in light wherever the hue is text or a glyph on a light plate: T21 2.89, T35 2.73, N14 2.68, N17 2.89, N19 2.997, N20 2.95. Dark passes all of them at 5.79 or more. Supabase's own on-fill pair passes in both themes (T18: 6.92 light, 10.65 dark).

| Option | Effort | Risk | Impact | Maintenance |
|---|---|---|---|---|
| A. Compose from Supabase's own pairs in light: warning words in `--foreground` or `--muted-foreground`; the hue only as a fill (a `--warning` tile, the warning-200 to -400 plates); any glyph on a warning fill in `--warning-foreground`. A success glyph takes the same rule: `--primary-foreground` on `--primary` (10.19:1). Dark stays Supabase-exact | small: the warning entries of the style tables | low | every warning message, badge and icon passes | one rule, held by ContrastTests (DC-A6) |
| B. ScrapeX's mandate: the icon in warning-600, the words in foreground (ScrapeX/docs/DESIGN-SYSTEM-SOURCES.md:244) | small | on Xadd-in's dialog plate (#fdfdfd) the icon reads 2.997:1, under 3:1; ScrapeX measured 3.05:1 on white | the same as ScrapeX | low |
| C. Supabase exact | none | light fails at 2.68–2.95 | none | none |

Recommended: **A**. It keeps every value Supabase's and changes only the composition. That is the rule ScrapeX's design process writes down: a base value that fails WCAG is not quietly replaced; first find a composition that keeps it (ScrapeX/.claude/skills/design-the-experience/SKILL.md:98-103).
Before → after: today a warning ModernDialog paints its title #F0A400 on white (2.10:1) and its first button white on #F0A400 (2.10:1). After A: the title is #030303 on #fdfdfd (20.28:1); a --warning tile #ca8a10 carries a #080503 triangle (6.92:1); the warning button reads #030303 on warning-300 #fff4d5 (18.81:1). In dark: the tile is #f2af48 with the same glyph ink (10.65:1), and the button text is #edefee on warning-400 #4a2900 (11.30:1).

**DC-A2. Text a screen reader cannot reach.**

| Option | Effort | Risk | Impact | Maintenance |
|---|---|---|---|---|
| A. Real text: Form.Text = the title, so the window has a name; the message in a token-painted, read-only Label; FileListDialog's table as a native ListView in Details view, styled from tokens | medium | ModernDialog's measured layout (wrapping, RTL, icon column) must be re-tested | the title, message and rows are exposed the way the MessageBox fallback exposes them | native controls |
| B. Keep painting; Form.Text = the title, AccessibleDescription = the message, and a custom AccessibleObject per painted row | small to medium | custom accessible objects need their own bounds, navigation and tests | the same reach, if the objects are right | custom accessibility code |
| C. Form.Text only | small | the message and the table stay unreachable | partial | none |

Recommended: **A**: native text is what assistive technology reads most reliably, and the classic MessageBox (MBIXADDIN_GLOBAL_MAPPING.md:341) already proves the path.
Before → after: today, when 'Excel is Running' opens, a screen reader can reach only the focused [Yes] button. The title and the three-way explanation are paint (ModernDialog.cs:184-197; Xadd-in/mbiXaddin/Infrastructure/Update/UpdateService.cs:539-544). After A, the dialog's name is its title and its message is static text, as with the native box. The exact Narrator speech is to verify.

**DC-A3. Behaviour under a Windows contrast theme.**

| Option | Effort | Risk | Impact | Maintenance |
|---|---|---|---|---|
| A. When HighContrast is on, every owner-drawn surface paints from one SystemColors palette instance: Background → Window; Foreground and both lighter text tiers → WindowText (GrayText only when disabled); Border, Input, BorderControlHover → WindowText; a primary fill → Highlight with HighlightText; Ring → a 2px Highlight; status → WindowText plus the icon and word; links → HotTrack; no alpha. The inspector's CSS is built from the same palette | medium: one palette builder and its tests | medium: any surface that bypasses ThemeColors keeps fixed colours (the §7.11 guard closes that) | dialogs follow the user's chosen theme | one more palette instance |
| B. Under high contrast, route alerts to the native MessageBox fallback (DialogHelper's Classic mode, MBIXADDIN_GLOBAL_MAPPING.md:352) and leave the rest | small | the licence and file-list dialogs have no native fallback | partial | low |
| C. Today: fixed light colours | none | the theme is ignored | none | none |

Recommended: **A**.
Before → after: under Windows' Night sky contrast theme, ModernDialog today paints #FFFFFF with #323232 text and a severity-accent button (#217346 for information: Xadd-in/mbiXaddin/Infrastructure/UI/DialogTheme.cs:117), ignoring the user's colours. After A it paints Window and WindowText, the primary button in Highlight and HighlightText, and a 2px Highlight focus ring.

**DC-A4. Keyboard reach for the controls §4 DC-C4 and DC-C6 do not cover.** This candidate first recommended a native ComboBox for the plan picker, where §4 DC-C13 keeps the owner-drawn picker; the editor re-opened the code and merged the two in §4 DC-C13 (§9). The picker's list is already a native ListBox that takes focus when the popup opens and answers Enter and Escape (LicenseActivationDialog.cs:309-344), so keeping the owner-drawn closed box costs only its tab stop, its opening keys and an accessible role, not a re-implemented combo box. The audit's native list keeps existing ComboBoxes native; it does not ask for owner-drawn ones to be converted (MBIXADDIN_GLOBAL_MAPPING.md:326-332; MBIXADDIN_UI_AUDIT.md:1114).

| Option | Effort | Risk | Impact | Maintenance |
|---|---|---|---|---|
| A. The plan picker stays owner-drawn and becomes a tab stop with the combo-box keys (Alt+Down or F4 opens; the list's arrows, Enter and Escape already work) and AccessibleRole ComboBox, its value the chosen plan. The copy button becomes the icon-only button variant: a tab stop, Space and Enter, PushButton with a name. The HWID box becomes a read-only tab stop, so Ctrl+C works | small to medium | low: one accessible object for the closed box, tested by role and name (DC-A6) | the licence dialog works from the keyboard alone, and keeps its look | low |
| B. The plan picker becomes a native ComboBox (DropDownList, owner-drawn items); copy button and HWID box as in A | small to medium | medium: the closed box takes Windows' frame and arrow; whether it keeps two lines at 40px under owner-draw is to verify | the same reach; the dialog's look changes | lower: native combo |
| C. Keep them mouse-only | none | a keyboard user cannot pick a plan | none | none |

Recommended: **A**, as §4 DC-C13.
Before → after: today Tab in the licence dialog ('This device isn't activated yet', LicenseActivationDialog.cs:155) visits only the 'Visit website…' link, Cancel and Send, so the plan cannot be chosen and the device ID cannot be copied without a mouse (LicenseActivationDialog.cs:197,231,260,653). After A, Tab also visits the device ID, the copy button (Space copies) and the plan picker (Alt+Down opens it, the arrows choose, Enter commits), in an order set by TabIndex, and Narrator reads the picker as a combo box with the chosen plan as its value (to verify).

**DC-A5. Keyboard shortcuts: Ribbon KeyTips and dialog access keys.**

| Option | Effort | Risk | Impact | Maintenance |
|---|---|---|---|---|
| A. Explicit KeyTips on the custom tabs and every Release control, `btnFirstRunSetup` included while it shows, kept in one Core/UI table with a uniqueness test per tab. Access keys (`&`) on dialog buttons, except those Enter and Escape already answer; FluentButton's painted text hides the underline until keyboard cues show | small to medium | a clash with a built-in KeyTip on the same tab (to verify); the length limit (1–3 characters) to verify | the same letters on every machine, written down | one table and its test |
| B. Office's automatic KeyTips and no access keys, as today | none | automatic letters may shift when grpFirstRunSetup appears and leaves (to verify) | none | none |
| C. A KeyTip for btnFirstRunSetup only | small | the rest stays undocumented | partial | low |

Recommended: **A**.
Before → after: today a keyboard user reaches a RateX control through letters Office assigns, which the add-in neither documents nor tests; during first run the setup button has no KeyTip of its own. After A, the first-run button has a fixed KeyTip while it shows, and every Release control keeps one letter sequence whether or not the setup group is present.

**DC-A6. How accessibility is tested.** Supabase tests by role and name (ConfirmationModal.test.tsx@86c813ec:23). Xadd-in's UI.Tests is net8 and cannot load WinForms (Xadd-in/tests/UI.Tests/UI.Tests.csproj:4). SyncDb.Tests already runs on net48 on the windows-2022 CI runner (Xadd-in/tests/SyncDb.Tests/SyncDb.Tests.csproj:4; Xadd-in/.github/workflows/ci.yml:35,55).

| Option | Effort | Risk | Impact | Maintenance |
|---|---|---|---|---|
| A. Two layers. In UI.Tests (net8): ContrastTests asserts every §8.2 and §8.3 pair against its threshold or a recorded departure, using the pure ThemeColors. In a new net48 WinForms project: each owner-drawn control is created and its AccessibilityObject Role and Name asserted, the counterpart of getByRole | medium | WinForms tests need an STA thread on the hosted runner (to verify) | names, roles and contrast cannot regress silently | moderate |
| B. A source guard only: every Control subclass under Infrastructure/UI sets AccessibleRole, and every icon-only use sets AccessibleName | small | proves presence, not correctness | partial | low |
| C. A manual Narrator and Accessibility Insights pass per release | small each time | regressions between passes | low | per release |

Recommended: **A**, in line with TESTING.md's rule that a test must be seen failing (Xadd-in/tests/TESTING.md:9-35).
Before → after: today nothing would notice if the copy button lost its accessible name, because it never had one (LicenseActivationDialog.cs:642-654). After A, a test creates the button and fails unless Role is PushButton and Name is its label. In light, a later palette change that put text-warning on the canvas fails ContrastTests at 2.89:1.

### 8.11 Unresolved

- SIZE_VARIANTS lives in packages/ui/src/lib/constants.ts, outside the sparse checkout. ControlSize's heights rest on §2.10's corroboration, and whether xxlarge and xxxlarge belong to it is unknown (Button.tsx@86c813ec:8,126-133).
- Whether `System.Drawing.Color` compiles in UI.Tests as net8.0 without the -windows target. A build answers it before DC-N1 is planned.
- Narrator's behaviour, all to verify on Windows 11 with Excel 365: ribbon controls with ShowLabel = false; the `■`/`□` progress glyphs in a ribbon label; AccessibleDescription on a borderless Form.
- Office's automatic KeyTips: how they are assigned, whether they shift when grpFirstRunSetup appears and leaves, the KeyTip length limit, and whether VSTO exposes a KeyTip on a RibbonGroup.
- Custom ribbon images under a Windows contrast theme; MSHTML author colours under a contrast theme.
- How keyboard focus enters and leaves a VSTO custom task pane (F6, Ctrl+Space), and whether Tab stays inside the pane.
- Whether .NET Framework 4.8's UI Automation notification and live-region support is switched on in Excel's add-in AppDomain.
- Whether Windows' Text size setting reaches WinForms dialogs hosted in Excel.
- Whether shipping the Supabase notice in the ClickOnce payload is required. ScrapeX ships its notice on the cautious reading (ScrapeX/design/supabase.NOTICE.txt:71-84); this is not legal advice.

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

