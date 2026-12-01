# Oxygen facts: switching appearance while a program runs

Status: complete
Date: 2026-11-30
Scope: runtime theme and design-system switching, per platform, under the owner's native-first rule.
Citation rule: repository files as Repo/path:line; outside sources as the official URL with a quoted snippet; anything unsourced is marked "unverified (general knowledge)".

## 0. Inputs read

Repositories were read, never changed. Commits at read time:

- Supabase sparse checkout at the pin: `~/.cache/scrapex/supabase-86c813ec03e3`, HEAD 86c813ec03e340ffbe4aeb97cd0c5bee7a0ead94 (cited `path@86c813ec:line`).
- ScrapeX `main` at 5922369cacedb284941f0eb829022a13d07cc334 (2026-11-29). Worktrees under `.claude/worktrees/` were ignored.
- Xadd-in `main` at b3a4b11c83c82b5b8cb0dbdd03989548c0c28143 (2026-10-06).
- mbi-skills at 0fca4d28eb9f709cb2fa50941ee8f46926d393e1: only `skills/i-have-adhd` and `skills/review`; nothing about theming, so nothing there to reuse or contradict.
- Design-reference drafts in `C:/Users/Muham/Desktop/mbi/out/design-reference-drafts`, through `tools/facts_query.py` (fact ids such as F-099, B-004), and `XADDIN-DESIGN-REFERENCE.md` decisions D1, D7 and D8.

### What already exists, in one paragraph per product

**Supabase (the reference).** A theme is a small block of inputs on a selector, `[data-theme='light'], .light` (`packages/ui/build/css/themes/light.css@86c813ec:1-2`), `[data-theme='dark'], .dark` (`themes/dark.css@86c813ec:1-2`), `[data-theme='classic-dark'], .classic-dark` (`themes/classic-dark.css@86c813ec:1-2`). The four theme files are 40, 44, 44 and 60 lines (`wc -l` over `packages/ui/build/css/themes/*.css`, 188 lines in all). Every semantic colour is derived from those inputs in OKLCH, while the stepped brand, warning, destructive and secondary scales are per-theme literals (fact B-003; `packages/ui/build/css/source/semantic.css@86c813ec:1-8`). The picker lists four values, System, Dark, Light and Classic Dark (`packages/ui/src/components/ThemeProvider/singleThemes.ts@86c813ec:6-11`). Studio's Appearance page sets them through `next-themes` `useTheme().setTheme` and waits for mount to avoid a hydration mismatch (`apps/studio/components/interfaces/Account/Preferences/ThemeSettings.tsx@86c813ec:2,33-48,50-70`). Supabase's own theming page gives the reason: "It is easy for the team to update the theme without changing 100s of files" and "We could offer custom or additional themes in future" (`apps/design-system/content/docs/theming.mdx@86c813ec:24-30`), and says a system theme "will automatically switch between light and dark themes based on the user's system settings" (`theming.mdx@86c813ec:14`). Studio sets `color-scheme: dark` under `@media (prefers-color-scheme: dark)` (`apps/studio/styles/globals.css@86c813ec:376-380`). Reduced motion: `packages/config/css/utilities.css@86c813ec:176-182` turns the shimmer off. Supabase's accessibility page sets one shared focus colour that variants never change and says not to animate the focus indicator (`apps/design-system/content/docs/accessibility.mdx@86c813ec:28,77-78`). It states no contrast threshold: that is a gap, filled from WCAG in section 5.

**ScrapeX (a working runtime engine, web).** `design/appearance.js` is one appearance engine, copied byte for byte into the extension and the web UI by `tools/sync_design_assets.py` (`ScrapeX/design/appearance.js:1-15`). It keeps a palette registry (`:33-43`), aliases for retired ids (`:56-61`), defaults (`:62-99`), a closed list of 35 colour properties a palette may set (`:100-109`), a `prefers-color-scheme` query (`:133`), resolve-or-fall-back for unknown ids (`:143-146`), a normaliser for every stored shape (`:148-165`), a versioned `localStorage` key with a v1 fallback, wrapped in try/catch (`:19-20,175-193`), `data-theme` on `<html>` only for a manual choice and removed for device mode (`:221-229`), per-property inline overrides that a palette with no colours removes so the baseline shows through (`:235-242`), a change event (`:335-339`), sync with the local engine over `/api/appearance` with last-writer-wins on `updatedAt` (`:350-437`), and listeners for OS scheme changes and cross-tab `storage` events (`:474-485`). The CSS keeps the dark values twice, once for the explicit choice and once for the device, and a test pins the two copies together (`ScrapeX/design/tokens.css:539-546,628-642`; `ScrapeX/tests/test_a_palette_may_change_nothing_but_colour.py:244`). ScrapeX tried `light-dark()` and moved away from it, so the dark brand colour sits next to the dark surfaces it must contrast with (`ScrapeX/design/tokens.css:548-552`).

**ScrapeX ruling that limits "switching" today (R-74 and R-85).** The engine's comment and its test quote the owner: a palette changes colours only and never the design system (`ScrapeX/design/appearance.js:110-132`; `ScrapeX/tests/test_a_palette_may_change_nothing_but_colour.py:1-6`). The test forbids palettes from touching radius, fonts, the type scale, weights, line heights, spacing, shadows, durations, easing, control heights, touch targets, focus geometry, z-index and Google's button values (`:48-63`). Before R-74, R-73 had added a per-palette design axis. Measured on the built engine, only `supabase` got the system: the other three choices fell back to the old 9px radius, 14px body and Segoe UI (`:15-20`; `appearance.js:116-126`). On 2026-08-31, R-85 deleted every palette except `supabase` (`appearance.js:23-27`). **The owner's 2026-11-30 requirement, switching to a different system, reopens R-74 for ScrapeX. This is an open question for the owner, not something to settle here (section 7).**

**Xadd-in (no runtime theming yet).** `DialogTheme` holds colours as `public static readonly Color` fields commented "light theme — matches Office 365 / Win 11" (`Xadd-in/mbiXaddin/Infrastructure/UI/DialogTheme.cs:45-64,108-120`), fonts as factories that return a new `Font` the caller must dispose (`:77-101`), and metrics through a DPI factor cached once per process (`:33-43`). `EtlStyles` builds one CSS string, cached with `Lazy<T>` "built once, reused forever", and keeps its palette in a comment because CSS variables are avoided for IE compatibility (`Xadd-in/mbiXaddin/UI/TaskPane/EtlStyles.cs:21-30,49-52`). That string is rendered by the legacy `WebBrowser` control (`Xadd-in/mbiXaddin/UI/TaskPane/Views/EtlInspectorView.cs:59,101,462`). Nothing reads Office's theme, dark mode or high contrast (fact F-099; F-098). Three task-pane views already follow `SystemColors` (fact F-027). The add-in ships Newtonsoft.Json 13.0.4 (`Xadd-in/mbiXaddin/packages.config:8`), and its generated `Settings` class declares no settings (`Xadd-in/mbiXaddin/Properties/Settings.Designer.cs:16-25`). The owner's decisions D7 (follow Office's light and dark theme) and D8 (one SystemColors palette under a contrast theme) are recorded in `XADDIN-DESIGN-REFERENCE.md` (around lines 2149-2175 of that draft).

## 1. WinForms on .NET Framework 4.8 inside a VSTO add-in

### 1.1 Theme from data (JSON) versus compiled constants

**What C# itself says about constants.**

- `const` is for values that never change: "Don't create a constant to represent information that you expect to change over time ... because compilers propagate constants, other code compiled with your libraries needs to be recompiled to see the changes". Only "numbers, Boolean values, strings, or a null reference" can be constants, so a `Color` cannot be one anyway (https://learn.microsoft.com/en-us/dotnet/csharp/language-reference/keywords/const).
- `static readonly` is what `DialogTheme` uses (`DialogTheme.cs:50-120`). Microsoft: "You can't assign a readonly field after the constructor finishes", and a static readonly field is assigned only "In the static constructor of the class that contains the static field declaration" (https://learn.microsoft.com/en-us/dotnet/csharp/language-reference/keywords/readonly).

So **today's token layer cannot switch at runtime by construction**. The colours are fixed when the type is first touched, for the life of the Excel process. Whatever the source of the values, the consumer has to change from "read a static field" to "read the current theme instance". That move is already in the reference's D1 (ThemeColors with "one instance per theme": `XADDIN-DESIGN-REFERENCE.md`, the §7.9 table row "Core/UI/DesignSystem/ (new)"). It is the precondition of every option below.

**The four ways to get values into that instance.**

| | Source of the values | Add or fix a theme | Failure mode | Already in the codebase |
|---|---|---|---|---|
| C1 | C# constants generated or hand-written per theme (D1 as written) | a release; ClickOnce checks every 7 days (fact F-017; `Xadd-in/mbiXaddin/mbiXaddin.csproj:35-49`) | none at run time; the compiler and tests catch it | the pure `Core/UI` classes file-linked into net8 tests (fact F-028) |
| C2 | JSON embedded in the assembly, generated from Oxygen's tokens | a release | parse errors only if the build let a bad file through, and a test that loads every embedded theme prevents that | Newtonsoft.Json 13.0.4 (`Xadd-in/mbiXaddin/packages.config:8`); MIT licence (GitHub API, `JamesNK/Newtonsoft.Json`) |
| C3 | JSON downloaded through the managed-asset channel | no release; publish a new manifest version | a malformed, partial, hostile or stale file at run time; offline first start | the asset channel: "a JSON manifest naming the files", fetched and "checking at startup that what is installed matches what is published"; "This channel is delivery only. Whatever reads a downloaded file is a separate feature" (`Xadd-in/mbiXaddin/Core/Assets/Assets.cs:5-29`); storage root `Paths.AssetsDir` (`Xadd-in/mbiXaddin/Core/Paths.cs:48-53`) |
| C4 | C2 as the always-valid baseline, plus C3 for additions and fixes, validated before use | either | C3's failures are contained: an invalid download is ignored and logged, and the embedded theme paints | both of the above |

**Facts that decide between them.**

- *One source of truth.* Under the owner's DRY rule the values live once, in Oxygen. C1 copies them into C# (by hand or by generator), while C2, C3 and C4 carry Oxygen's own export. Style Dictionary, "A build system for creating cross-platform styles" (Apache-2.0, https://github.com/style-dictionary/style-dictionary), has 44 predefined formats including `css/variables`, `json/flat` and `flutter/class.dart`, but **no C#, .NET or XAML format** (https://styledictionary.com/reference/hooks/formats/predefined/). So C1 needs a custom formatter, and C2 can use `json/flat` as is.
- *Integrity of downloads.* A grep of `Xadd-in/mbiXaddin/Infrastructure/Assets/AssetService.cs` finds no hash or size check, so C3 would rely on HTTPS alone. A theme carries no code, but a hostile or broken theme can still make text unreadable. That is why C3 needs the run-time contrast gate in section 5, not only a parse.
- *Schema validation library.* Json.NET Schema is licensed under "the GNU Affero General Public License" with a commercial alternative (https://raw.githubusercontent.com/JamesNK/Newtonsoft.Json.Schema/master/LICENSE.md). It must not ship in the add-in. Validate in code against the closed role list instead, which is shorter anyway. A JSON Schema can still run in CI, where nothing ships.
- *Cost of a parse.* One theme is a few dozen colours. Parsing it once at startup or on a switch is negligible. Unverified (general knowledge): no measurement taken.

### 1.2 Swapping the active theme and repainting owner-drawn surfaces

The minimum mechanism that respects native-first. Each step cites the fact it rests on.

1. **One current-theme holder.** `ThemeService.Current` (an immutable `ThemeColors` + metrics instance) and a `ThemeChanged` event. Painters read `Current` inside `OnPaint`, never cache a `Color` in a field. *Why:* readonly fields cannot change (1.1). D7 already wants "every painter takes the current instance" (`XADDIN-DESIGN-REFERENCE.md`, D7 row A).
2. **Resolve, then swap atomically.** Resolve the target (user choice, else Office theme, else Windows mode, else light; contrast theme overrides all, per D8). Build and validate the new instance *before* replacing `Current`, so a failure leaves the old theme painting.
3. **Native controls: set the ambient three once per host.** On each open form or task-pane host, set `BackColor`, `ForeColor` and `Font` on the host and let children inherit. For children that set their own colours, re-apply from a per-control role map. *Why:* ambient inheritance (1.3).
4. **Owner-drawn controls: invalidate.** Call `Invalidate(true)` on each open host after the swap. Unverified (general knowledge): `Invalidate` queues a repaint, so no layout work happens.
5. **Fonts: replace and dispose.** `DialogTheme`'s font factories return "a NEW Font that the CALLER OWNS AND MUST DISPOSE", and shared static fonts were rejected (`DialogTheme.cs:80-83`). A theme that changes type must hand each control a new `Font` and dispose the old one. The Log Viewer's factories are called on every paint and never disposed (fact F-128), a GDI-handle leak a type switch would multiply.
6. **The IE inspector: rebuild its CSS.** Re-generate the CSS string from `Current` and re-set `DocumentText` (`EtlInspectorView.cs:462`). The `Lazy<string>` cache (`EtlStyles.cs:49-52`) must be keyed by theme id or removed.
7. **Window frames.** For the one standard window (Log Viewer), call `DwmSetWindowAttribute(DWMWA_USE_IMMERSIVE_DARK_MODE)` on a switch. It is supported from Windows 11 build 22000 (1.3), so treat the result as best effort, as `ApplyRoundedCorners` already does (`DialogTheme.cs:181`).
8. **When to switch.** D7 reads the theme when a dialog opens and when a pane activates (cheap, no event). A user's explicit choice applies at once to open surfaces through `ThemeChanged`. A contrast-theme change arrives through `SystemEvents.UserPreferenceChanged`, attached in `ThisAddIn_Startup` and detached in `ThisAddIn_Shutdown` (1.4).
9. **Thread.** All of the above runs on Excel's UI thread. Unverified (general knowledge): WinForms controls must be touched only on the thread that created them, and `UserPreferenceChanged` handlers in WinForms code are expected to marshal with `Control.BeginInvoke` if raised elsewhere.

### 1.3 What native controls let a theme change, and what stays Windows'

**The platform ceiling.** VSTO stays on .NET Framework. Microsoft: "VSTO Add-Ins can't be created with .NET due to technical limitations with running .NET and .NET Framework in the same process" and the platform "is supported and serviced in Office with .NET Framework 4.8 as the last major version" (https://learn.microsoft.com/en-us/visualstudio/vsto/visual-studio-tools-for-office-runtime). So WinForms' own dark mode is not available to Xadd-in. It arrived as an experimental feature in .NET 9 ("Preliminary support for dark mode has been added to Windows Forms ... When the color mode changes, the SystemColors are changed to match", https://learn.microsoft.com/en-us/dotnet/desktop/winforms/whats-new/net90). In .NET 10, "The Application.SetColorMode(SystemColorMode) API is no longer considered experimental" (https://learn.microsoft.com/en-us/dotnet/desktop/winforms/whats-new/net100). On .NET Framework 4.8, every dark colour is the add-in's own work.

**What a theme can set on a native control (the levers).**

- `BackColor`, `ForeColor` and `Font` are ambient. Microsoft: "An ambient property is a control property that, if not set, is retrieved from the parent control. For example, a Button will have the same BackColor as its parent Form by default" (https://learn.microsoft.com/en-us/dotnet/api/system.windows.forms.control.backcolor?view=netframework-4.8). Consequence: set the three on the host (form or UserControl) and every child that never set its own follows. A child that had its colour set explicitly, for instance by designer code, does not follow and must be reset or re-set. The same page's example walks the control tree and assigns `SystemColors.Control` and `SystemColors.ControlText` to each child, which is the recursive fallback.
- `BackColor` takes no transparency unless `ControlStyles.SupportsTransparentBackColor` is set (same page). That matches Xadd-in's black-edge defect on transparent parents (fact F-127; `Xadd-in/mbiXaddin/Infrastructure/UI/FluentButton.cs:45,84`).
- Owner-drawn surfaces (FluentDialog, FluentButton, the Log Viewer's owner-drawn ListBox and ListView) take whatever colours the painter reads. To switch at runtime they must read the current theme at paint time, not a `static readonly` captured at start (today `DialogTheme.cs:50-120`), and be invalidated after a switch. Unverified (general knowledge): `Control.Invalidate(true)` repaints a control and its children on the next paint cycle.

**What stays Windows', whatever the theme says.**

- A button with `FlatStyle.System`: "the appearance of the control is determined by the user's operating system and the following property values will be ignored: Control.BackgroundImage, ImageAlign, Image, ImageIndex, ImageList, and TextAlign. In addition, the Control.BackColor property will be ignored for button controls" (https://learn.microsoft.com/en-us/dotnet/api/system.windows.forms.flatstyle?view=netframework-4.8). Xadd-in's task pane uses exactly such a button on purpose (fact F-127; `Xadd-in/mbiXaddin/UI/TaskPane/Views/UpdateRequiredView.cs:187-218`), so a dark theme leaves it light. There are 8 `FlatStyle = FlatStyle.System` assignments in all: `DataExplorerPanel.cs:90`, `LogViewerPanel.cs:641,672,853,1081,1092`, `UpdateRequiredView.cs:206` and `UserGuideView.cs:56` under `Xadd-in/mbiXaddin/UI/TaskPane/Views/` (grep).
- Win32 common controls drawn by the system, such as scroll bars. Even on .NET 10, Microsoft says they "remain light colored unless you opt in to applying the theme" (https://learn.microsoft.com/en-us/dotnet/desktop/winforms/whats-new/net100). On .NET Framework 4.8 there is no such opt-in. The undocumented `SetWindowTheme(hwnd, "DarkMode_Explorer", null)` route is unverified (general knowledge), with no Microsoft documentation found, so it does not qualify as a reference under the gap rule.
- The title bar of a standard window (only the Log Viewer has one, fact F-009): "Windows gives Win32 apps a light title bar by default", and the dark one is requested per window with `DwmSetWindowAttribute(..., DWMWA_USE_IMMERSIVE_DARK_MODE, ...)` (https://learn.microsoft.com/en-us/windows/apps/desktop/modernize/ui/apply-windows-themes). That attribute "is supported starting with Windows 11 Build 22000", as are `DWMWA_BORDER_COLOR`, `DWMWA_CAPTION_COLOR` and `DWMWA_TEXT_COLOR` (https://learn.microsoft.com/en-us/windows/win32/api/dwmapi/ne-dwmapi-dwmwindowattribute). Xadd-in already calls `DwmSetWindowAttribute` for the corner preference (`DialogTheme.cs:171-182`), so the same wrapper can carry the dark-frame flag.
- Microsoft's own scope note on that page: the article "does not cover specifics of how to repaint and render your app UI using a Dark mode color set", and "To fully support Dark mode, the entirety of an app's surface must follow the dark theme." A partly dark add-in, dark dialogs with light native buttons, is a known and accepted cost under native-first. It must be named to the owner, not hidden.
- The IE-engine inspector: `EtlStyles` documents its colours "(not CSS variables — IE compat)" (`Xadd-in/mbiXaddin/UI/TaskPane/EtlStyles.cs:24`), and the audit names the platform limit: the WebBrowser control allows IE-compatible markup only, no CSS variables (fact F-122; `Xadd-in/docs/design-system/MBIXADDIN_UI_AUDIT.md:885-894`). A theme switch there means rebuilding the CSS string from the current theme and re-setting `DocumentText`, and the `Lazy<string>` cache (`EtlStyles.cs:49-52`) must be keyed by theme or dropped.

### 1.4 Reacting to Office's theme and to Windows contrast themes

**Office's theme (D7, decided).** There is no official Office theme API for VSTO.

- *The official API is for web add-ins only.* Office JS has `Office.context.officeTheme`, whose `isDarkTheme` "Returns true if the Office theme that's currently selected is Black (dark mode) or Dark Gray". That page also says "The user sets a theme in an Office application through File > Account ... > Office Theme. The selected theme is then applied across all Office applications" (https://learn.microsoft.com/en-us/javascript/api/office/office.officetheme; the page was served under preview monikers). This is Microsoft's own answer to D7's open point: **Dark Gray counts as dark**.
- *The registry value VSTO can read is undocumented.* Two Microsoft-hosted sources agree on it, neither of them product documentation. (1) An archived blog by a Microsoft engineer, 2017-08-14, traced Excel writing `HKU\<sid>\Software\Microsoft\Office\16.0\Common\UI Theme` and `...\Common\PendingUITheme` when the theme changes (https://learn.microsoft.com/en-us/archive/blogs/aaron_margosis/the-case-of-the-reverting-office-theme-resolved-with-a-long-running-procmon-trace). (2) A Microsoft employee's answer on Microsoft Q&A, 2020-09-24: "Colorful is 0, Dark Grey is 3, Black is 4 and White is 5" under `HKEY_CURRENT_USER\Software\Microsoft\Office\16.0\Common` (https://learn.microsoft.com/en-us/answers/questions/104915/problem-with-office-theme-colors-(office-2019-vlc). The value for "Use system setting" is unverified: only community posts give it, no Microsoft source was found. The same thread's original poster found that the DWORD may be absent until the user changes the theme. **So the resolver must treat a missing or unknown value as "not known" and fall back** (to Windows' app mode, then to light). That is a tested edge case, not an exception path.
- *Change notification.* No official Office theme-changed event exists for VSTO (none found). D7 already chose to read the theme when a dialog opens and when a pane activates. That needs no event, and it is the cheapest correct design.

**Windows' app mode (the "system" fallback).** Microsoft's documented detection reads `UISettings.GetColorValue(UIColorType.Foreground)`, treats a light foreground as dark mode, and subscribes to `ColorValuesChanged` (https://learn.microsoft.com/en-us/windows/apps/desktop/modernize/ui/apply-windows-themes). Calling that WinRT API from .NET Framework 4.8 needs the Windows SDK projection; see 1.4a.

**Contrast themes (D8, recommended).**

- Detection: `SystemInformation.HighContrast` "Gets a value indicating whether the user has enabled the high-contrast mode accessibility feature", and Microsoft adds "Some of the schemes also change font sizes for easier reading" (https://learn.microsoft.com/en-us/dotnet/api/system.windows.forms.systeminformation.highcontrast?view=netframework-4.8). So a contrast palette must not freeze font sizes either.
- Change: `SystemEvents.UserPreferenceChanged` "Occurs when a user preference has changed". "This event is only raised if the message pump is running", and "Because this is a static event, you must detach your event handlers when your application is disposed, or memory leaks will result" (https://learn.microsoft.com/en-us/dotnet/api/microsoft.win32.systemevents.userpreferencechanged?view=netframework-4.8). In an add-in, the handler is attached once in `ThisAddIn_Startup` and detached in `ThisAddIn_Shutdown`, never per dialog. Unverified (general knowledge): Office runs a message pump on its UI thread, so the event is raised inside Excel.

### 1.4a Windows app mode from .NET Framework 4.8

- *Documented route.* `UISettings` needs WinRT. Microsoft: "If your app targets .NET Core 3.x or .NET Framework, install the Microsoft.Windows.SDK.Contracts NuGet package" (https://learn.microsoft.com/en-us/windows/apps/desktop/modernize/winrt-apis-desktop-apps). That is one more package in a ClickOnce add-in.
- *Undocumented alternative.* Read `HKCU\Software\Microsoft\Windows\CurrentVersion\Themes\Personalize\AppsUseLightTheme`. It is unverified (general knowledge): no Microsoft documentation found, so under the gap rule it can only be a fallback behind the documented route, with its own test.
- *What matters in practice.* D7 makes Windows' mode the fallback only when Office says "use system setting". So this detection runs rarely. The undocumented registry read is a smaller dependency than the SDK projection, but it is undocumented: a decision for the owner (section 7).

### 1.5 Persisting the user's choice

| Store | Official behaviour | Fit for Xadd-in |
|---|---|---|
| `ApplicationSettingsBase` user settings | Non-default user-scoped settings go to `user.config`, "always read/write"; for a ClickOnce install the files "reside in the ClickOnce Data Directory" (https://learn.microsoft.com/en-us/dotnet/desktop/winforms/advanced/application-settings-architecture). Settings are "isolated from the settings for other versions"; on upgrade they are merged, and `Upgrade` can be overridden. "ClickOnce does not work with roaming settings" (https://learn.microsoft.com/en-us/visualstudio/deployment/clickonce-and-application-settings) | Both pages describe ClickOnce *applications*. **Unverified** that a VSTO add-in's `user.config` migrates the same way across its 7-day ClickOnce updates. The generated `Settings` class declares no settings today (`Xadd-in/mbiXaddin/Properties/Settings.Designer.cs:16-25`), so nothing depends on it yet |
| A small JSON file under the add-in's roaming root | `Paths.RoamingRoot` is `%APPDATA%\<Vendor>\<Storage>` and already holds the database (`Xadd-in/mbiXaddin/Core/Paths.cs:28-34`) | survives ClickOnce version isolation, because it is outside the ClickOnce data directory. Roams with a roaming Windows profile. Reuses the read, normalise and fallback discipline from ScrapeX (2.3) |
| The add-in's SQLite database | `Paths.DatabaseFullPath` (`Paths.cs:71-72`) | possible, but couples a UI preference to the data store's schema guard (`Xadd-in/mbiXaddin/Core/Configuration/SchemaGuard.cs:5-14`) |
| Office's own setting | already persisted by Office, which writes `UI Theme` itself (1.4) | the default "Follow Office" needs no storage at all; only an override needs a record |

**Record shape**, the same on every platform so Oxygen states it once: `{ "version": 1, "system": "<system id>", "scheme": "follow|light|dark", "updatedAt": <ms> }`. Read it through a normaliser: unknown `system` falls back to the default system, unknown `scheme` to `follow`, and a newer `version` is read for the fields it knows. That is ScrapeX's rule, `appearance.js:143-165`. No migration code is ever needed to delete a system.

### 1.6 Costs and failure modes

| Failure | What happens without a guard | Guard | Test that proves the guard |
|---|---|---|---|
| Malformed theme JSON (C3 or C4) | exception during startup inside Excel, or a half-painted dialog | parse inside try/catch, then validate. On any failure keep the current (embedded) theme and log once | load a truncated file, invalid hex, wrong types and an empty object: each returns the baseline and one log line |
| Missing role | painter reads `Color.Empty` and draws black or transparent. This is the R-73 failure in ScrapeX: three of four choices silently fell back to old values (`ScrapeX/tests/test_a_palette_may_change_nothing_but_colour.py:15-20`) | **completeness rule**: a theme must define every role in the closed list. A theme that misses one is rejected as a whole, not merged role by role | for each shipped theme, assert every role is present and opaque where it must be. Derive the role list from the code, never retype it: ScrapeX derives it from `THEME_PROPERTIES` (`test_a_palette_may_change_nothing_but_colour.py:41-44,66-74`) |
| Unknown extra key | ScrapeX's lesson: a `design` key would become `--design: [object Object]` silently (`appearance.js:128-132`) | reject unknown keys in a *shipped* theme (test), ignore and log them in a *downloaded* one (run time) | the same file with an extra key fails in CI and loads in production with a warning |
| Contrast failure | a theme that parses but is unreadable | the contrast gate of section 5: build time for shipped themes, load time for downloaded ones | every theme x scheme against every pair |
| Unknown stored theme id | the user's choice reverts with no message, or the add-in throws | normalise to the default (1.5) | stored ids `""`, `"retired"`, `null` and a number all resolve to the default |
| Office value missing or new | dark Excel with a light add-in, or an exception | missing or unknown means "not known", so fall back to Windows mode, then light | registry absent, 0, 3, 4, 5, 6, 99 and a non-DWORD |
| Static event leak | handlers keep disposed forms alive ("you must detach your event handlers ... or memory leaks will result", 1.4) | attach once per add-in lifetime, detach at shutdown | count subscribers after open and close of N dialogs |
| GDI handle growth on a type switch | each switch creates fonts never disposed (fact F-128) | dispose replaced fonts; never call a font factory inside `OnPaint` | switch theme 100 times and assert the GDI object count is stable (unverified, general knowledge: `GetGuiResources` reports it) |
| Partly dark UI | `FlatStyle.System` buttons ignore `BackColor` and scroll bars stay light (both documented, 1.3). How ComboBox and TabControl render under a dark `BackColor` with visual styles on is **unverified**; the reference already marks it "to verify" (D7 row A) | accepted under native-first; name it in the before/after for the owner | screenshot review per theme, not an assertion |

## 2. Web

### 2.1 Custom properties, data-theme and prefers-color-scheme (Supabase, ScrapeX)

**The standards and their status, as published (never guessed).**

| Piece | What it does | Status |
|---|---|---|
| CSS custom properties | "This module introduces cascading variables as a new primitive value type that is accepted by all CSS properties, and custom properties for defining them" | "W3C Candidate Recommendation Snapshot, 16 June 2022" (https://www.w3.org/TR/css-variables-1/) |
| `prefers-color-scheme` | "used to detect if a user has requested light or dark color themes ... through an operating system setting ... or a user agent setting"; `light` also covers "has not expressed an active preference" (https://developer.mozilla.org/en-US/docs/Web/CSS/@media/prefers-color-scheme) | defined in Media Queries Level 5, "W3C Working Draft, 19 February 2026" (https://www.w3.org/TR/mediaqueries-5/). MDN: Baseline widely available, "available across browsers since January 2020" |
| `color-scheme` | "allows an element to indicate which color schemes it is designed to be rendered with", "resulting in a used color scheme that affects things such as the default colors of form controls and scrollbars" | CSS Color Adjustment Level 1, "W3C Candidate Recommendation Snapshot, 16 December 2025" (https://www.w3.org/TR/css-color-adjust-1/) |
| `light-dark()` | "returns a color or an image based on the active color scheme, without needing a prefers-color-scheme media feature"; needs `color-scheme: light dark` (https://developer.mozilla.org/en-US/docs/Web/CSS/color_value/light-dark) | CSS Color Module Level 5. MDN: Baseline widely available, "available across browsers since May 2024" |
| `MediaQueryList` `change` event | "fires when the status of media query support changes" (https://developer.mozilla.org/en-US/docs/Web/API/MediaQueryList/change_event) | Baseline widely available |

**Native first on the web.** `color-scheme` is the web's own lever for native parts: it moves form controls and scroll bars to the matching scheme. A theme that sets `color-scheme: dark` gets dark native scroll bars for free, where WinForms on .NET Framework 4.8 cannot (1.3). Both Supabase (`apps/studio/styles/globals.css@86c813ec:376-380`) and ScrapeX (`ScrapeX/design/tokens.css:539-540,628-630`) set it.

**The pattern both products use.** A theme is a selector holding custom-property values, chosen by an attribute on `<html>`, with `prefers-color-scheme` as the device default. Supabase: `[data-theme='X'], .X` blocks of inputs with derived semantics (section 0). ScrapeX: `:root[data-theme="dark"]` for the explicit choice and `@media (prefers-color-scheme: dark) { :root:not([data-theme="light"]) }` for the device (`ScrapeX/design/tokens.css:539,628-629`).

**What that costs, measured in ScrapeX.** The dark values are written twice because plain CSS has no way to say "dark if chosen, or dark if the device is dark and nothing else was chosen" in one block, and a test keeps the two copies equal (`ScrapeX/design/tokens.css:638-642`; `ScrapeX/tests/test_a_palette_may_change_nothing_but_colour.py:244`). Three ways to make one source of truth, each with its reference:

- (a) The script always writes a resolved `data-theme` (`light` or `dark`, never absent) and the CSS keeps only `[data-theme]` blocks. The device default is computed from `matchMedia` in the head script. Cost: without JavaScript the page shows the default only.
- (b) `light-dark()` per declaration. ScrapeX tried it and left it because it puts the dark value of a token next to its light value instead of next to the other dark surfaces it must contrast with (`ScrapeX/design/tokens.css:548-552`).
- (c) Generate both blocks from one token file at build time (section 4, Style Dictionary). The duplication stays in the output, not in the source.

**Several themes, not two.** Supabase already ships a third theme with no code change: `classic-dark` is just one more selector block (`packages/ui/build/css/themes/classic-dark.css@86c813ec:1-2`), listed as one more entry in `singleThemes.ts@86c813ec:10`. A "different system" on the web is therefore one more `data-theme` value whose block sets every role (section 4), plus a registry entry. ScrapeX's registry and resolver already have that shape (`ScrapeX/design/appearance.js:33-43,143-146`).

### 2.2 Switching without a flash

**Why a flash happens.** The page first paints with the default theme, then a later script applies the stored one. MDN: classic scripts without `async`, `defer` or `type="module"` "are fetched and executed immediately before the browser continues to parse the page". "Only script elements in the document's <head> can possibly block rendering"; such a script "blocks parsing, not rendering", and `blocking="render"` exists to block rendering explicitly (https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/script).

**The fix everyone uses.** A small, synchronous, classic script in `<head>`, before the stylesheets, that reads the stored choice and sets `data-theme` on `<html>`. next-themes, which Supabase Studio uses (`ThemeSettings.tsx@86c813ec:2`), states it "automatically injects a script into next/head to update the html element with the correct attributes before the rest of your page loads". Its features include "No flash on load (both SSR and SSG)", "Sync theme across tabs and windows" and "Class or data attribute selector", with defaults `attribute = 'data-theme'` and `storageKey = 'theme'`. Licence "MIT license" (https://github.com/pacocoursey/next-themes). Supabase delays rendering its own picker until mount to avoid a hydration mismatch (`ThemeSettings.tsx@86c813ec:41-48`).

**ScrapeX against that rule.**

- The web UI does it right: `appearance.js` is the first script in `<head>`, before every stylesheet (`ScrapeX/scrapex/webui/templates/base.html:9-14`).
- The extension pages load it as the first *classic* script but at the end of `<body>`: `ScrapeX/extension/console.html:696-699`, `ScrapeX/extension/data.html:197-204`, `ScrapeX/extension/onboarding.html:73-76`. Their comments are right that a module would run after first paint, and they record that the onboarding page once ignored the owner's palette entirely. But by MDN's rule a script at the end of `<body>` blocks neither rendering nor the parsing of what came before it, so a frame painted with the default scheme is possible. Whether it is visible on a local extension page is not measured: **unverified, needs a frame capture**. The cheap fix is to move the tag into `<head>`, as the web UI does.
- Cross-tab sync uses the `storage` event, which "fires when another document that shares the same storage area ... updates that storage area" and "is not fired on the window that made the change" (https://developer.mozilla.org/en-US/docs/Web/API/Window/storage_event). ScrapeX handles it at `ScrapeX/design/appearance.js:480-485`.

**Transition hygiene during a switch.** ScrapeX's contrast test turns all transitions off while reading colours, because "A colour read while a theme change is still animating is an interpolation, not the token" (`ScrapeX/tests/test_panel_dom.py:1612-1613`). Supabase's rule "Do not animate the focus indicator" (`apps/design-system/content/docs/accessibility.mdx@86c813ec:78`) points the same way: a theme switch should apply in one frame, not as a long colour animation.

### 2.3 Persisting the choice

| Store | Official behaviour | Fit |
|---|---|---|
| `localStorage` | "a Storage object for the Document's origin; the stored data is saved across browser sessions". It throws `SecurityError` when "the user has configured the browsers to prevent the page from persisting data", and a private session is "cleared when the last 'private' tab is closed" (https://developer.mozilla.org/en-US/docs/Web/API/Window/localStorage) | the default. Always wrap it in try/catch, as ScrapeX does (`ScrapeX/design/appearance.js:175-193`) |
| Cookie read by the server | the server writes `data-theme` into the HTML, so nothing waits for script | needed only when pages are server-rendered per user. Unverified (general knowledge) |
| `Sec-CH-Prefers-Color-Scheme` client hint | "provides the user's preference for light or dark color themes"; MDN marks it "Limited availability", "Experimental", secure context only (https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Sec-CH-Prefers-Color-Scheme) | not a foundation for a product rule today |
| An account or engine setting | ScrapeX mirrors the choice to its local engine over `/api/appearance`, last writer wins on `updatedAt`, and stops polling quietly after six refusals (`ScrapeX/design/appearance.js:350-437`) | the way to make one choice follow the user across the extension and the web UI |

**Schema discipline for a stored choice** (the part that keeps a switch removable). ScrapeX's record has a versioned key (`scrapex-appearance-v2`, with the v1 key still read: `appearance.js:19-20,175-185`). It has a normaliser that accepts every historical shape (`:148-165`), aliases for retired ids (`:56-61`), and a fallback to the default for any unknown id instead of an error (`:143-146`). Because of that, deleting three palettes on 2026-08-31 needed no migration (`:23-32`). **This is the pattern that makes "remove a theme" safe, and it should be Oxygen's rule for every platform:** a stored theme id is a hint, never a contract.

## 3. Mobile (forward-looking)

None of the owner's products is mobile yet. What follows is the shape each framework imposes, so that Oxygen's token data can feed it later without a redesign.

| Framework | Follow the system | Force a choice | Swap a whole theme at runtime | Reduced motion |
|---|---|---|---|---|
| .NET MAUI | `AppThemeBinding` (`Light`, `Dark`, `Default`) and `SetAppThemeColor` / `SetAppTheme<T>`. "objects that consume these resources are automatically updated if the system theme changes while an app is running"; read `Application.RequestedTheme`, listen to `Application.RequestedThemeChanged`. Android needs `ConfigChanges.UiMode` on `MainActivity`. Minimums: iOS 13, Android 10 (API 29), macOS 10.14, Windows 10 (https://learn.microsoft.com/en-us/dotnet/maui/user-interface/system-theme-changes) | `Application.Current.UserAppTheme = AppTheme.Dark;` and "Set the UserAppTheme property to AppTheme.Unspecified to default to the operational system theme" (same page) | one `ResourceDictionary` per theme "using identical key values", consumed with `DynamicResource`, which "maintains a link to the dictionary key". To switch, remove the current theme dictionary from `MergedDictionaries` and add the new one. "Only remove the current theme dictionary" (clearing all of them also removes Colors.xaml and Styles.xaml). "Changing a theme at runtime requires the use of XAML or C# style definitions, and isn't possible using CSS." Each dictionary needs a code-behind calling `InitializeComponent` (https://learn.microsoft.com/en-us/dotnet/maui/user-interface/theming) | no official API found; only a third-party NuGet package turned up in search, so this is a gap to fill when the first MAUI app exists |
| Flutter | `MaterialApp.themeMode` defaults to `ThemeMode.system`: "If the MediaQuery.platformBrightnessOf is Brightness.light, theme will be used. If it is Brightness.dark, darkTheme will be used" (https://api.flutter.dev/flutter/material/MaterialApp/themeMode.html) | `ThemeMode.light` / `ThemeMode.dark` "regardless of the user's system preference" (same page) | pass a different `ThemeData`. Custom tokens beyond Material's go in a `ThemeExtension`: "An interface that defines custom additions to a ThemeData object. Typically used for custom colors". Implementing `lerp` "will ensure smooth transitions of properties when switching themes" (https://api.flutter.dev/flutter/material/ThemeExtension-class.html) | `MediaQueryData.disableAnimations`: "Whether the platform is requesting that animations be disabled or reduced as much as possible", which maps to Android's "Remove animations"; on iOS reduced motion is separate (https://api.flutter.dev/flutter/widgets/MediaQueryData/disableAnimations.html). `MediaQueryData.reduceMotion` maps to iOS "Reduce Motion" (https://api.flutter.dev/flutter/widgets/MediaQueryData/reduceMotion.html) |
| React Native | `Appearance.getColorScheme()` "may change at runtime, either at the system level ... or when overridden at the app level via setColorScheme()"; `addChangeListener`; "Recommended: Use the useColorScheme hook". Maps to Android 10+ and iOS 13+ preferences (https://reactnative.dev/docs/appearance) | `Appearance.setColorScheme()` "Forces the application to always adopt a light or dark interface style. The change applies to the application and all native elements within it (Alerts, Pickers, etc.)"; `'auto'` removes the override (same page) | no theme object in the core library: the app passes its own token object through context (unverified, general knowledge) | `AccessibilityInfo.isReduceMotionEnabled()` and the `reduceMotionChanged` event; Android also has `isHighTextContrastEnabled()` (https://reactnative.dev/docs/accessibilityinfo) |

**What these imply for Oxygen.**

- Every framework separates the same two axes the web does: the scheme (light or dark, follow or force) and the theme data (a named set of values with identical keys). MAUI's "identical key values" rule is the same contract as Supabase's theme blocks and ScrapeX's `THEME_PROPERTIES` list. **One closed set of role names, one complete value set per theme.**
- React Native's `setColorScheme` also flips native elements (alerts, pickers), and so does the web's `color-scheme`. WinForms on .NET Framework 4.8 has no equivalent (section 1.3). Native-first therefore buys a full switch on the web and mobile, and only a partial one in the add-in.
- Flutter's `lerp` and MAUI's `DynamicResource` give an animated or live swap for free. Animate only when reduced motion is off (section 5).

## 4. What "switching to a different design system" can and cannot change

### 4.1 The layer a switch replaces

Every system read here separates three layers:

- **Concrete values.** Supabase's per-theme inputs, Material's reference tokens.
- **Named roles that mean something.** Supabase's derived semantics, Material's system tokens.
- **Components that consume roles.**

Material Web states it outright: "Each component token maps to a system token, which has a concrete reference value", and "System tokens define decisions and roles that give the design system its character, from color and typography, to elevation and shape" (`material-components/material-web@875a8b6b docs/theming/README.md`, Apache-2.0 per the GitHub API). Supabase does the same with inputs and OKLCH derivations (fact B-003).

The standard format for this is the Design Tokens Community Group's.

- The Format Module 2025.10 is a "Final Community Group Report", 28 October 2025, and "It is not a W3C Standard nor is it on the W3C Standards Track". In it, "every design token MUST use one of these types" (color, dimension, fontFamily, fontWeight, duration, cubicBezier, number, plus composite types such as shadow and typography), and "A design token's value can be a reference to another token" (https://www.w3.org/community/reports/design-tokens/CG-FINAL-format-20251028/).
- Its Resolver Module 2025.10, same status, exists because "Consumers of design tokens often need to express alternate values that apply in different contexts". Its examples are "light mode, dark mode, and high contrast color modes", sizing, and accessibility modes "such as reduced motion". It defines a *set* and a *modifier* ("allows for conditional inclusion via the contexts map"), and a modifier "MAY declare a default value" (https://www.w3.org/community/reports/design-tokens/CG-FINAL-resolver-20251028/).
- Style Dictionary: "As of version 4, Style Dictionary has first-class support for the DTCG format", but "the latest format 2025.10 does not have full support yet" (https://styledictionary.com/info/dtcg/).

**For Oxygen this means:** the *system* (Supabase, a future second system, a hybrid) and the *scheme* (light, dark, contrast) are two modifiers over one closed role vocabulary. A system switch replaces the values behind the roles. It never renames the roles and never touches the components. That is the only definition of "switch system" under which native components survive unchanged.

**The role vocabularies do not line up on their own.**

- Supabase's `semantic.css` declares 74 custom properties, inputs and derived roles together (count over `packages/ui/build/css/source/semantic.css@86c813ec`).
- Material Web's colour guide lists 23 `--md-sys-color-*` roles and **no warning, success or info role** (`material-web@875a8b6b docs/theming/color.md`, grep).
- ScrapeX's palette contract has 35 colour properties (`ScrapeX/design/appearance.js:100-109`).

So a second system is not "another value file": it is a *mapping* from that system's roles onto the product's closed role list. Every role the system lacks is filled by the gap rule (best open-source reference, with source, licence and reason), recorded once in Oxygen.

### 4.2 Aspect by aspect, with native components kept

Legend: **T** = a token swap at run time; **T+L** = a token swap plus a re-layout; **D** = data swap with coverage rules; **R** = not a token, a redesign or rewrite of that part.

| Aspect | Web (CSS custom properties) | WinForms, native controls | WinForms, owner-drawn | Mobile | Verdict |
|---|---|---|---|---|---|
| Colours | T: one `data-theme` block per system x scheme (2.1) | T for `BackColor` and `ForeColor` (ambient, 1.3); Windows-drawn parts stay Windows' (`FlatStyle.System` buttons, scroll bars) | T if painters read the current instance (1.2) | T: MAUI `DynamicResource`, Flutter `ThemeData`, RN context (3) | **T**, with the native exceptions named |
| Type: family | T if the font is loaded with `@font-face` (unverified, general knowledge) | `Font` is ambient and immutable: "you can only assign the Font property a new Font" (https://learn.microsoft.com/en-us/dotnet/api/system.windows.forms.control.font?view=netframework-4.8). A non-system family must be installed or loaded into the process. GDI+: `PrivateFontCollection` is "a temporary font install that does not affect the system-installed collection" (https://learn.microsoft.com/en-us/dotnet/api/system.drawing.text.privatefontcollection?view=netframework-4.8). GDI: a font added by `AddFontMemResourceEx` "is always private to the process that made the call" (https://learn.microsoft.com/en-us/windows/win32/api/wingdi/nf-wingdi-addfontmemresourceex). **In an add-in the process is EXCEL.EXE**, so the font is loaded into Excel itself | same as native | T | **T+L**. Owner decision for Xadd-in: static Segoe UI, so a family switch there is out of scope unless reopened |
| Type: size, weight, line height | T | T+L: new sizes change text widths, and fixed-size controls clip. The reference measured verb labels clipping in the fixed 84 px button at 9.5 pt ('Discard changes' 91, 'Export to Sheet' 86: `XADDIN-DESIGN-REFERENCE.md`, §4 Button row) | T+L | T+L | **T+L**: only where layouts size to content |
| Radius | T | none: native control corners are Windows'. Window corners via `DWMWA_WINDOW_CORNER_PREFERENCE`, Windows 11 build 22000+ (1.3) | T: `RoundRect(rect, radius)` takes the radius (`DialogTheme.cs:140-150`) | T | **T** on owner-drawn surfaces only |
| Spacing, density, control heights | T if components use spacing tokens | T+L: layout constants run through `Scale(px)` at construction (`DialogTheme.cs:35-43`), so a live change means re-running layout | T+L | T+L | **T+L**. Simplest honest rule: density applies on the next open of a surface, not live |
| Elevation | T | DWM's shadow only (`DialogTheme.cs:167-182`) | Supabase uses lightness steps, not shadows (fact B-008), so it is T. A shadow-based system would need owner-drawn shadows: **R** for that part | T | **T** between systems that agree on the elevation model; **R** where one draws shadows and the other does not |
| Motion: durations, easing | T | Windows' own animations stay Windows' | T once FluentDialog's fade-in, today a 14 ms timer stepping opacity by 0.14 (`Xadd-in/mbiXaddin/Infrastructure/UI/FluentDialog.cs:102-107`), reads its timing from the theme | T: Flutter `lerp` (3) | **T**, always overridden by reduced motion (section 5) |
| Icons | D: a role → glyph map per system; every set must cover every role | ribbon `Mso:` images are Office's own (fact F-022) | D: Xadd-in's icons already come from a manifest, `icons_map.json`, synced at run time (facts F-022, F-131), and state labels double as icon keys (fact F-125) | D | **D**: a per-system manifest with a coverage test. A set missing a glyph falls back by the gap rule, never to an empty slot |
| Words | not a theme. Product copy lives in one copy layer: Xadd-in's commands must take their words from `CommandDialogCopy`, guarded by a test (fact F-129) | — | — | — | **Never switched by a theme.** A system's copy rules apply when copy is written, not at run time |
| Component anatomy and behaviour | **R**: Supabase's AlertDialog "cannot be dismissed by clicking outside the modal" (`apps/design-system/content/docs/components/alert-dialog.mdx@86c813ec:98`) and puts Cancel before the action (`:88-91`), while Windows says "Present the commit buttons in the following order: OK/[Do it]/Yes, [Don't do it]/No, Cancel" and "Right-align commit buttons" (https://learn.microsoft.com/en-us/windows/win32/uxguide/win-dialog-box) | native anatomy is the OS's whatever system is chosen | R | R (Flutter's Material and Cupertino widget sets are different widgets, not themes; unverified, general knowledge) | **R** |

### 4.3 Where a system switch stops being a token swap

It becomes a rewrite as soon as the switch must change any of these:

1. **The component tree or anatomy.** A floating-label text field, a bottom sheet instead of a dialog, a segmented control instead of radio buttons.
2. **Interaction behaviour.** Button order and the default button, dismissal rules (click outside, Escape), focus order, keyboard model.
3. **Layout structure.** Where navigation sits, how a pane is divided.
4. **A capability the native control lacks.** Ripple, floating labels, animated outlines. Under native-first these are *not built*, because building them means rebuilding the component.

**The narrow middle ground: behaviour tokens.** A small, closed set of behaviour choices can be data if exactly one place implements it. Example: `dialog.actionOrder = action-first | cancel-first`, read by the single dialog builder (`FluentDialog` / `DialogHelper` in Xadd-in). Each such token doubles that component's test matrix and moves the add-in away from the platform convention its users know. Recommended stance: none until a real second system needs one, and then only through an owner decision per token.

**Under native-first, then, "switch to system X" in Xadd-in honestly means:** X's colours, radius and motion on the add-in's own painted surfaces, X's colours on native controls where Windows allows, Windows' anatomy and behaviour everywhere. **It is X's look, not X.** On the web, where components are the product's own, the same switch also reaches type, spacing and density as tokens. Anatomy still needs code.

### 4.4 The ScrapeX precedent the owner must reconcile

ScrapeX's ruling R-74 forbids a palette from touching anything but colour (`ScrapeX/tests/test_a_palette_may_change_nothing_but_colour.py:1-6,48-63`). The 2026-11-30 requirement asks for switching to a different system. Two readings fit both:

- **Reading 1.** A "system" is a new *axis* above palettes. It is allowed to carry type, radius, spacing and motion, but only as a *complete* token set: every role defined, no fallback to another system's values. That avoids the measured R-73 failure (`:15-20`). R-74 then stays true *for palettes within a system*.
- **Reading 2.** R-74 stands and "system" means colours only. That contradicts the new wording.

Either way the test file is the place where the rule is enforced, so the ruling has to change in that file, by the owner's decision, not around it.

## 5. Accessibility: proving every theme before it ships

### 5.1 The bar, as published

Supabase states no contrast target (its accessibility page, `accessibility.mdx@86c813ec`, covers focus and keyboard. The reference records that its colours are only called "contrast-checked": `XADDIN-DESIGN-REFERENCE.md` §8). So under the gap rule the bar is WCAG.

- **WCAG 2.2** is a "W3C Recommendation 12 December 2024" (https://www.w3.org/TR/WCAG22/):
  - SC 1.4.3 Contrast (Minimum), AA: "at least 4.5:1", and "Large-scale text ... at least 3:1".
  - SC 1.4.11 Non-text Contrast, AA: "at least 3:1 against adjacent color(s)".
  - SC 2.4.7 Focus Visible, AA: "the keyboard focus indicator is visible".
  - SC 2.4.11 Focus Not Obscured (Minimum), AA: the focused component "is not entirely hidden due to author-created content".
  - SC 2.4.13 Focus Appearance, AAA: "at least 3:1 between the same pixels in the focused and unfocused states".
  - SC 2.3.3 Animation from Interactions, AAA: "Motion animation triggered by interaction can be disabled, unless the animation is essential".
- **Focus indicators fall under 1.4.11.** The Understanding page: "the visual focus indicator for a component must have sufficient contrast against the adjacent background". There is an exception "where the appearance of the component is determined by the user agent and not modified by the author" (https://www.w3.org/WAI/WCAG22/Understanding/non-text-contrast.html). **This exception is native-first's accessibility dividend.** A native control left as the platform draws it is the platform's responsibility. The moment a theme recolours it, its contrast becomes the theme's responsibility.
- **For desktop software.** WCAG2ICT is a "W3C Group Note", 11 December 2025, describing how WCAG 2.0, 2.1 and 2.2 "can be applied to non-web ICT". It "provides informative guidance (guidance that is not normative and does not set requirements)" (https://www.w3.org/TR/wcag2ict-22/). So applying WCAG to Xadd-in is a sound reference, not a legal requirement.
- **The math.** Contrast ratio is "(L1 + 0.05) / (L2 + 0.05)". Relative luminance is "L = 0.2126 * R + 0.7152 * G + 0.0722 * B" with the sRGB linearisation at 0.04045, and "Before May 2021 the value of 0.04045 in the definition was different (0.03928) ... It has no practical effect" (https://www.w3.org/TR/WCAG22/, glossary). ScrapeX implements exactly this (`ScrapeX/tests/test_panel_dom.py:1247-1257`), and so does the reference's method (`XADDIN-DESIGN-REFERENCE.md` §8.1).

### 5.2 What the current references score: the gate cannot be naive

- **Supabase's own themes fail strict WCAG 2.2 AA non-text contrast.** The light focus ring over the background measures **1.47:1**, and the dark one 3.55:1. Every control boundary (input over field, select trigger, hover border) is under 3:1 in both themes, for example input over field 1.44 light and 1.38 dark (`XADDIN-DESIGN-REFERENCE.md` §8.3 rows N2-N10; §8.4).
- **ScrapeX has already ruled on this.** Its gate scores 19 text pairs at 4.5:1 and 13 non-text pairs with per-pair floors (count over `ScrapeX/tests/test_panel_dom.py:1464-1550`). The owner ruled two non-text positions below their asked floor: `lineStrong` on surface 1.542 / 1.648, and `focus` on bg 1.466 light / 3.555 dark. They are kept as floors at the measured value, because "a deleted assertion is a number nobody can find again", and "He was given 1.47:1 before he ruled" (`test_panel_dom.py:1504-1530`).
- **Consequence for "every theme must be proven".** A gate at strict AA rejects Supabase's light theme today. The gate therefore needs an explicit **departure register**: pair, theme, measured ratio, owner ruling, date. A theme from a new system **must not inherit another system's departures silently**: each departure is per system and per scheme, ruled once.

### 5.3 The proof every shipped theme passes (one recipe for all platforms)

| Check | How | Reference implementation |
|---|---|---|
| Completeness | every role in the closed list is defined, for every system x scheme | ScrapeX derives the role list from code, never retypes it (`ScrapeX/tests/test_a_palette_may_change_nothing_but_colour.py:41-44,66-74`) |
| Text contrast | every text pair ≥ 4.5:1 (large text 3:1), on every backdrop it is drawn on, compositing translucent tokens over each backdrop and reporting the *worst* | `_TEXT_PAIRS`, `_lowest_ratio`, `_assert_legible` (`ScrapeX/tests/test_panel_dom.py:1464-1502,1581-1598`); test name "a translucent fill is held to the backdrop it reads worst on" (`:1322-1329`) |
| Non-text contrast | control boundaries, icons that carry meaning, switch thumbs, focus ring ≥ 3:1, or a recorded departure floor | `_SHAPE_PAIRS` with floors (`test_panel_dom.py:1504-1550`); the reference's N-rows (§8.3) |
| Focus visible in every theme | the ring is drawn, in the one shared colour, at the recipe's geometry, in every theme | Supabase: one shared ring colour, variants never change it, not animated (`accessibility.mdx@86c813ec:28,77-78`). ScrapeX: `tests/test_the_focus_ring_is_one_recipe.py` and the `test_the_focus_ring_draws_in_*` files |
| Every registered theme is covered automatically | parametrize over the registry, read from source, so adding a theme adds its assertions on the day it lands | "Deriving the list means adding a palette AUTOMATICALLY adds 17 assertions in each scheme" (docstring; the tuple now holds 19 text pairs), and the guard asserts the parse found the baseline id, so an empty parse cannot pass silently (`test_panel_dom.py:1358-1395`) |
| Used values, not declared ones | on the web, paint each token onto a probe element and read back the computed colour (resolves `color-mix`, system colours) | the comment at `test_panel_dom.py:1397-1406` and `_THEME_COLOURS_JS` (`:1407`) |
| No transition while measuring | switch themes with transitions off; "A colour read while a theme change is still animating is an interpolation, not the token" | `_NO_TRANSITIONS` (`test_panel_dom.py:1612-1613`), injected with `page.add_style_tag` before the fills are read (`:1698`) |
| Reduced motion | every motion token has a reduced value; with reduced motion on, nothing moves except what is essential | Web: `prefers-reduced-motion` "is used to detect if a user has enabled a setting on their device to minimize the amount of non-essential motion"; Windows 11 maps it to "Settings > Accessibility > Visual Effects > Animation Effects" (https://developer.mozilla.org/en-US/docs/Web/CSS/@media/prefers-reduced-motion). Test by emulation: Playwright `page.emulate_media(reduced_motion="reduce")`, also `color_scheme`, `forced_colors` and `contrast` (https://playwright.dev/python/docs/api/class-page#page-emulate-media), as ScrapeX does (`ScrapeX/tests/test_panel_dom.py:3488-3495`; `ScrapeX/tests/test_every_duration_and_curve_is_a_token.py:165-190`). Windows: `SPI_GETCLIENTAREAANIMATION` "Determines whether animations are enabled or disabled" (https://learn.microsoft.com/en-us/windows/win32/api/winuser/nf-winuser-systemparametersinfow) and `UISettings.AnimationsEnabled` "Gets whether animations are enabled for the user interface" (https://learn.microsoft.com/en-us/uwp/api/windows.ui.viewmanagement.uisettings.animationsenabled). Mobile: section 3 |
| Contrast themes are never a "theme" | the user's contrast theme overrides every product theme | Windows: D8's SystemColors palette, read through `SystemInformation.HighContrast` (1.4). Web: `forced-colors` "is used to detect if the user agent has enabled a forced colors mode", and MDN warns that authors "should not be using the forced-colors media feature to create a separate design", only small tweaks (https://developer.mozilla.org/en-US/docs/Web/CSS/@media/forced-colors) |
| Downloaded themes (C3 or C4 in 1.1) | the same completeness and contrast checks at load time; a failing theme is not offered | same code as the build-time gate, compiled into the product. A few dozen pairs is trivial to compute (unverified, general knowledge) |

**Where the proof runs for Xadd-in.** The reference proposes ContrastTests in the existing net8 `UI.Tests` project over the pure `ThemeColors`, and a net48 WinForms project asserting each owner-drawn control's `AccessibilityObject` role and name (`XADDIN-DESIGN-REFERENCE.md` D-row "A. Two layers", §8.10). With several systems, the ContrastTests parametrize over (system x scheme) from the registry, exactly as ScrapeX parametrizes over palettes.

## 6. Options, recommendation, before/after

### 6.1 The architecture choice (all products)

| Option | What it is | Effort | Risk | Impact on other code | Maintenance |
|---|---|---|---|---|---|
| A. Scheme only | light / dark / contrast, following the host (Office, OS, browser); no user-selectable system. R-74 stays as is | low: Xadd-in D1 + D7 + D8 as already recommended; ScrapeX unchanged | low | Xadd-in painters move to a current-theme instance (needed anyway) | low |
| **B. Systems as complete token sets (recommended)** | Oxygen holds one closed role vocabulary and, per system x scheme, one *complete* value set, in DTCG Format 2025.10 files. A generator with a `--check` gate emits per-platform artefacts: CSS `[data-system][data-theme]` blocks for the web, `json/flat`-style JSON embedded in Xadd-in (1.1 C2), and later MAUI dictionaries or Flutter `ThemeData`. Each product's runtime engine switches *system x scheme* with no component change. One contrast gate runs over every system x scheme with a departure register | medium to high. Oxygen generator and gate; Xadd-in's D1 refactor, already required for D7, plus a JSON reader (Newtonsoft is present); ScrapeX adds a `system` axis to `appearance.js` and generates its blocks | medium. The R-73 failure mode, closed by the completeness rule (1.6). In Xadd-in, native parts stay Windows' (1.3). Owner rulings needed (section 7) | Xadd-in: `DialogTheme`, `ViewerTheme` and `EtlStyles` read the current instance (D1 already plans this); ScrapeX: one engine file, `tokens.css` generated, two tests generalised | each new system = one mapping file, its gap fills with sources, its departures, and one green gate. No component edits |
| C. B plus downloadable systems | systems delivered through Xadd-in's asset channel (1.1 C4) or a CDN for the web, validated and gated at load time | B + medium | medium: malformed or hostile files, offline first start; AssetService has no hash check today | load-time validator and gate compiled into each product | manifest versions; a load-time gate as strict as CI |
| D. Systems that also switch behaviour and anatomy | per-system component variants (button order, dismissal, anatomy) | high | high: against native-first (4.3), doubles test matrices | every component | high |

**Recommendation: B now, C later and only on a real need, never D.**

- B is the smallest change that makes "switch to a different system" true without breaking native-first: what switches is exactly what tokens can carry (4.2).
- B keeps one source of truth (DRY): values live once in Oxygen and every artefact is generated with a `--check` gate. ScrapeX already uses that pattern twice: `ScrapeX/tools/sync_addin_contract.py:1-24` ("A generated file with a `--check` gate cannot drift") and `ScrapeX/tools/sync_design_assets.py:1-10`.
- B makes adding, removing and evolving a system a data change that the gate proves, which is the owner's "easy to modify, extend, remove and develop".
- On the generator: author in DTCG Format 2025.10, a stable Community Group report and not a W3C standard (4.1). Resolve system x scheme with a small generator in the house style (Python, `--check`), and keep Style Dictionary as the option to adopt once its 2025.10 support lands, since it is "a work in progress in v5" (4.1).

### 6.2 Before and after, scenario by scenario

**Xadd-in, Excel set to Black, today.** An update error opens a white dialog (#FFFFFF plate, #323232 text) over black chrome. `DialogTheme`'s `static readonly` colours were fixed when the type loaded, and the user has no choice anywhere (`DialogTheme.cs:45-64`; D7's before).

**Xadd-in after B.**
- The dialog opens on the Supabase dark plate with #edefee text, 15.99:1 (D7's after). A setting reads *System: Supabase · Appearance: Follow Office | Light | Dark*.
- The day Oxygen adds system X with a green gate, the next release (or under C, the next asset sync) offers X. The next dialog paints X's colours, radius and motion on FluentDialog and FluentButton, and X's colours on native controls that take `BackColor` and `ForeColor`. The task pane's `FlatStyle.System` button and the scroll bars stay Windows', and the dialog's button order stays Windows'.
- Under a Windows contrast theme, both systems give way to the SystemColors palette (D8).

**ScrapeX, today.** One palette (`supabase`), modes device, light and dark, palettes limited to colour by R-74 (`appearance.js:33-43,110-132`). The dark values are written twice in CSS and kept equal by a test (`tokens.css:628-642`).

**ScrapeX after B.**
- The stored record gains `system`, with `normalize()` defaulting unknown systems as it already defaults unknown palettes.
- `tokens.css` theme blocks are generated per system x scheme, so the duplicated dark block becomes generator output instead of hand-kept source.
- R-74's test is rewritten by the owner's ruling to "a palette within a system is colour-only; a system is complete".
- The contrast test parametrizes over system x scheme from the registry, as it already does over palettes.

**Removing a system, after B.** Delete its token files from Oxygen and its registry entry. Stored choices naming it resolve to the default with no migration, the rule ScrapeX proved when R-85 deleted three palettes (`appearance.js:23-32`).

## 7. Open questions

Each needs the owner, or a measurement on the owner's machine.

1. **R-74 versus "switch to a different system" (ScrapeX).** Reading 1 (a system is a complete set above colour-only palettes) or Reading 2 (colours only)? The rule lives in `ScrapeX/tests/test_a_palette_may_change_nothing_but_colour.py:1-6,48-63`, and only the owner can change it (4.4).
2. **The contrast bar per system.** Strict WCAG 2.2 AA (3:1 for focus and control boundaries), or the departure register with per-system rulings? Supabase's own light focus ring is 1.47:1 and every Supabase control boundary is under 3:1 (5.2). A new system must not inherit Supabase's departures silently.
3. **A visible picker in Xadd-in.** D7 chose "follow Office" and set aside option C, "A theme setting inside the add-in" (`XADDIN-DESIGN-REFERENCE.md` D7). The new requirement says every program may offer the user a choice. Proposed reconciliation: Follow Office stays the default; Light, Dark and the system list are overrides.
4. **Windows app mode on .NET Framework 4.8.** The documented `UISettings` route needs the `Microsoft.Windows.SDK.Contracts` package; the alternative is an undocumented registry read (1.4a). Which dependency is acceptable?
5. **Office's "Use system setting" value.** Undocumented. Only community posts give it, and Microsoft's sources cover 0, 3, 4 and 5 (1.4). Read `HKCU\Software\Microsoft\Office\16.0\Common\UI Theme` on the owner's machine with each Office theme selected, using the Terminal panel: the session memory records that sandboxed tool writes to the registry never reach Windows, so machine checks belong in the real Terminal.
6. **Where Xadd-in persists the choice.** A JSON file under `Paths.RoamingRoot` (survives ClickOnce version isolation) or `user.config`, whose migration for a VSTO add-in is unverified (1.5).
7. **Downloaded systems (option C).** Now or later? If ever, add a content hash to the asset manifest first: `AssetService.cs` has no hash or size check (1.1).
8. **ScrapeX extension pages.** `appearance.js` loads at the end of `<body>` (`extension/console.html:696-699` and two more pages), where MDN says a script cannot block rendering (2.2). Measure with a frame capture, or simply move the tag into `<head>`, as the web UI already does.
9. **Type-family switching in Xadd-in.** It conflicts with the decided static Segoe UI and would load fonts into EXCEL.EXE (4.2). Keep it out unless the owner reopens that decision.
10. **Behaviour tokens** such as dialog action order: none until a real second system needs one, and each one by owner decision (4.3).
11. **Unverified items carried in this file**, each to be checked before it becomes a rule:
    - ComboBox and TabControl rendering under a dark `BackColor`;
    - `Invalidate(true)` semantics as used here;
    - the GDI handle measurement method;
    - Office's message pump raising `UserPreferenceChanged` inside Excel;
    - the absence of a MAUI reduced-motion API;
    - React Native having no theme object in core;
    - Flutter's Material and Cupertino being separate widget sets;
    - server-side cookie theming.

## 8. Source index (outside the repositories, all opened on 2026-11-30)

| Source | Supports | Licence or status, as published |
|---|---|---|
| https://learn.microsoft.com/en-us/visualstudio/vsto/visual-studio-tools-for-office-runtime | VSTO stays on .NET Framework 4.8 | Microsoft documentation |
| https://learn.microsoft.com/en-us/dotnet/desktop/winforms/whats-new/net90 and .../net100 | WinForms dark mode exists only on .NET 9 (experimental) and .NET 10; scroll bars stay light without opt-in | Microsoft documentation |
| https://learn.microsoft.com/en-us/dotnet/api/system.windows.forms.control.backcolor?view=netframework-4.8 and .../control.font?view=netframework-4.8 | ambient `BackColor` and `Font`; `Font` immutable | Microsoft documentation |
| https://learn.microsoft.com/en-us/dotnet/api/system.windows.forms.flatstyle?view=netframework-4.8 | `FlatStyle.System` ignores `BackColor` on buttons | Microsoft documentation |
| https://learn.microsoft.com/en-us/dotnet/api/system.windows.forms.systeminformation.highcontrast?view=netframework-4.8 | contrast-theme detection | Microsoft documentation |
| https://learn.microsoft.com/en-us/dotnet/api/microsoft.win32.systemevents.userpreferencechanged?view=netframework-4.8 | change event, message pump, static-event leak | Microsoft documentation |
| https://learn.microsoft.com/en-us/windows/apps/desktop/modernize/ui/apply-windows-themes | Windows dark-mode detection, dark title bar, scope note | Microsoft documentation |
| https://learn.microsoft.com/en-us/windows/win32/api/dwmapi/ne-dwmapi-dwmwindowattribute | DWM attributes and their minimum builds | Microsoft documentation |
| https://learn.microsoft.com/en-us/windows/apps/desktop/modernize/winrt-apis-desktop-apps | WinRT from .NET Framework needs `Microsoft.Windows.SDK.Contracts` | Microsoft documentation |
| https://learn.microsoft.com/en-us/javascript/api/office/office.officetheme | Office's dark themes are Black and Dark Gray (web add-ins API) | Microsoft documentation (preview monikers) |
| https://learn.microsoft.com/en-us/archive/blogs/aaron_margosis/the-case-of-the-reverting-office-theme-resolved-with-a-long-running-procmon-trace | `UI Theme` and `PendingUITheme` registry values | archived Microsoft blog, not product documentation |
| https://learn.microsoft.com/en-us/answers/questions/104915/problem-with-office-theme-colors-(office-2019-vlc | `UI Theme` values 0, 3, 4, 5 | Microsoft Q&A answer by a Microsoft employee, not product documentation |
| https://learn.microsoft.com/en-us/dotnet/csharp/language-reference/keywords/const and .../readonly | why constants and readonly fields cannot switch | Microsoft documentation |
| https://learn.microsoft.com/en-us/dotnet/desktop/winforms/advanced/application-settings-architecture; https://learn.microsoft.com/en-us/visualstudio/deployment/clickonce-and-application-settings | settings storage and ClickOnce version isolation | Microsoft documentation |
| https://learn.microsoft.com/en-us/dotnet/api/system.drawing.text.privatefontcollection?view=netframework-4.8; https://learn.microsoft.com/en-us/windows/win32/api/wingdi/nf-wingdi-addfontmemresourceex | process-private fonts | Microsoft documentation |
| https://learn.microsoft.com/en-us/windows/win32/uxguide/win-dialog-box | Windows commit-button order | Microsoft documentation (Windows 7 design guidance) |
| https://learn.microsoft.com/en-us/windows/win32/api/winuser/nf-winuser-systemparametersinfow; https://learn.microsoft.com/en-us/uwp/api/windows.ui.viewmanagement.uisettings.animationsenabled | Windows animation setting | Microsoft documentation (read from copies saved 2026-11-29 in the scratchpad) |
| https://learn.microsoft.com/en-us/dotnet/maui/user-interface/system-theme-changes; https://learn.microsoft.com/en-us/dotnet/maui/user-interface/theming | MAUI runtime theming | Microsoft documentation |
| https://api.flutter.dev/flutter/material/MaterialApp/themeMode.html; .../ThemeExtension-class.html; .../widgets/MediaQueryData/disableAnimations.html; .../reduceMotion.html | Flutter theming and reduced motion | Flutter API reference |
| https://reactnative.dev/docs/appearance; https://reactnative.dev/docs/accessibilityinfo | React Native scheme and reduced motion | React Native documentation |
| https://www.w3.org/TR/css-variables-1/ | custom properties | W3C Candidate Recommendation Snapshot, 16 June 2022 |
| https://www.w3.org/TR/mediaqueries-5/ | `prefers-color-scheme`, `prefers-reduced-motion`, `prefers-contrast`, `forced-colors` | W3C Working Draft, 19 February 2026 |
| https://www.w3.org/TR/css-color-adjust-1/ | `color-scheme` | W3C Candidate Recommendation Snapshot, 16 December 2025 |
| https://developer.mozilla.org/en-US/docs/Web/CSS/@media/prefers-color-scheme; .../color_value/light-dark; .../@media/prefers-reduced-motion; .../@media/forced-colors | web media features and `light-dark()` | MDN |
| https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/script | parser-blocking versus render-blocking scripts | MDN |
| https://developer.mozilla.org/en-US/docs/Web/API/Window/localStorage; .../Window/storage_event; .../MediaQueryList/change_event | persistence and cross-tab sync | MDN |
| https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Sec-CH-Prefers-Color-Scheme | client hint | MDN: Experimental, Limited availability |
| https://github.com/pacocoursey/next-themes | flash-free switching used by Supabase Studio | MIT license |
| https://www.w3.org/TR/WCAG22/ | contrast, focus, motion criteria; formulas | W3C Recommendation, 12 December 2024 |
| https://www.w3.org/WAI/WCAG22/Understanding/non-text-contrast.html | focus indicators under 1.4.11; user-agent exception | W3C WAI Understanding document |
| https://www.w3.org/TR/wcag2ict-22/ | applying WCAG to desktop software | W3C Group Note, 11 December 2025, informative |
| https://www.w3.org/community/reports/design-tokens/CG-FINAL-format-20251028/; https://www.w3.org/community/reports/design-tokens/CG-FINAL-resolver-20251028/ | token format; contexts and modifiers | Final Community Group Reports, 28 October 2025; not W3C Standards |
| https://github.com/style-dictionary/style-dictionary; https://styledictionary.com/info/dtcg/; https://styledictionary.com/reference/hooks/formats/predefined/ | token build tool, DTCG support, no C# format | Apache-2.0 |
| `material-components/material-web@875a8b6b8827de2efdd51fc0c387c90b9954404a` `docs/theming/README.md`, `docs/theming/color.md` (raw.githubusercontent.com) | reference, system and component tokens; Material colour roles | Apache-2.0 (GitHub API) |
| https://playwright.dev/python/docs/api/class-page#page-emulate-media | emulating scheme, reduced motion, forced colours, contrast in tests | Playwright documentation |
| https://raw.githubusercontent.com/JamesNK/Newtonsoft.Json.Schema/master/LICENSE.md | Json.NET Schema is AGPL-3.0 or commercial | licence file |
| GitHub API `repos/JamesNK/Newtonsoft.Json` | Newtonsoft.Json is MIT | GitHub licence detection |
