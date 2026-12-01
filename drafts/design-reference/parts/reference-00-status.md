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
