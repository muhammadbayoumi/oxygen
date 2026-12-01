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
