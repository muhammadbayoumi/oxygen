# Four control states of the window: a proposal

**Not ruled.** The owner ordered on 2026-12-29 that the design of two pull requests of the window goes
to Oxygen, with rules (muhammadbayoumi/Xadd-in#2952 quotes him). Four of their states leave a pack's own
source, or the sources differ, so he chooses from `page.png` first. After his answers a file in
`decisions/` quotes them, and the rules he takes go into `sources/mandates.json`, each with a test that
computes its ratios from the packs and a case in `tools/break_guards.py`.

`build.py` draws the page from the packs, writes `ratios.md`, and fails when a recommended mark reads
under its floor. The floors are WCAG 2.2 AA (decision 0008): 3:1 for a mark that says a state (1.4.11),
4.5:1 for words (1.4.3).

| state | proposed rule | when it applies | source | what it departs from |
|---|---|---|---|---|
| Current row of the sidebar | A bar at the row's start edge, over its fill: 3 wide, 16 high, radius 2, in `ring`; the name semibold. At least 3:1 on the fill. | the row of the open page, and not a row that is off | microsoft/microsoft-ui-xaml@32788e80db681b12c12727128afaf9a9f3be588b:controls/dev/NavigationView/NavigationView_themeresources.xaml:220-222 (sizes), :48 and :114 (accent) | the fill alone, in Claude's window and in supabase/supabase@86c813ec03e3:packages/ui/src/components/shadcn/ui/sidebar.tsx:509 |
| Chosen button in a group | An edge 1 wide in `ring` round the chosen button, on `control-raised`; the group is `muted`. At least 3:1 on the group. | one choice of two or three that an icon or a short word names, such as the theme; more choices take a list | WCAG 2.2, 1.4.11 | the fill alone, supabase/supabase@86c813ec03e3:packages/ui/src/components/shadcn/ui/toggle.tsx:10 |
| Pressed button with no edge | A line 1 wide inside the button, in `border-control-hover`, over the pointer's fill. At least 3:1 on it. | icon, plain and caption buttons, while the press can still act; the main action keeps decision 0033 | none has it | Clay: Fluent's weaker fill and quieter icon, controls/dev/CommonStyles/AppBarButton_themeresources.xaml:7 and :11 at the same commit; Mint: Supabase has no pressed state |
| Project's name in the title | The project in `muted-foreground`, regular; the page in `foreground`, semibold. At least 4.5:1. | the title that shows both names | supabase/supabase@86c813ec03e3:packages/ui/src/components/shadcn/ui/breadcrumb.tsx:20 and :68 | Clay: Fluent draws both alike, controls/dev/Breadcrumb/BreadcrumbBar_themeresources.xaml:9 and :14 at the same commit |

In a Windows contrast theme every one of these takes the platform's own pairs: Highlight and HighlightText.

`page.png` is `page.html` in Edge, 1300 wide.
