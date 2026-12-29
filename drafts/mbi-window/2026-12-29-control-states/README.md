# Four control states of the window: the study behind decision 0039

**Ruled on 2026-12-29** (`decisions/0039-app-window-control-states.json`). The rules are in
`sources/mandates.json`, and `tests/test_control_states.py` computes their ratios from the packs. This page
keeps what the owner chose from; the table below holds the recommendations as they stood before his answers.

| state | his answer | against the recommendation |
|---|---|---|
| Current row of the sidebar | the bar beside the row | |
| Chosen button in a group | the form of Claude's own Theme row | yes: it reads under 3:1 |
| Pressed button with no edge | Fluent's weaker fill and quieter icon | yes |
| Project's name in the title | both names at one weight | yes |

`build.py` draws the page from the packs, writes `ratios.md`, and fails when a mark that has a floor reads
under it. The floors are WCAG 2.2 AA (decision 0008): 3:1 for a mark that says a state (1.4.11),
4.5:1 for words (1.4.3).

| state | proposed rule | when it applies | source | what it departs from |
|---|---|---|---|---|
| Current row of the sidebar | A bar at the row's start edge, over its fill: 3 wide, 16 high, radius 2, in `ring`; the name semibold. At least 3:1 on the fill. | the row of the open page, and not a row that is off | microsoft/microsoft-ui-xaml@32788e80db681b12c12727128afaf9a9f3be588b:controls/dev/NavigationView/NavigationView_themeresources.xaml:220-222 (sizes), :48 and :114 (accent) | the fill alone, in Claude's window and in supabase/supabase@86c813ec03e3:packages/ui/src/components/shadcn/ui/sidebar.tsx:509 |
| Chosen button in a group (**answered**, below) | One track with no gap; the chosen button is a plate as high as the track, with a hairline 1 wide in `border`; the others have no fill. Light: `secondary` on `tertiary`. Dark: `tertiary` over `muted`, so the plate is the lighter one in both. | one choice of a few that an icon or a short word names, such as the theme; where they have no room, a list | Claude's own Theme row, the owner's picture of 2026-12-29 | WCAG 2.2, 1.4.11: under 3:1, knowingly |
| Pressed button with no edge | A line 1 wide inside the button, in `border-control-hover`, over the pointer's fill. At least 3:1 on it. | icon, plain and caption buttons, while the press can still act; the main action keeps decision 0033 | none has it | Clay: Fluent's weaker fill and quieter icon, controls/dev/CommonStyles/AppBarButton_themeresources.xaml:7 and :11 at the same commit; Mint: Supabase has no pressed state |
| Project's name in the title | The project in `muted-foreground`, regular; the page in `foreground`, semibold. At least 4.5:1. | the title that shows both names | supabase/supabase@86c813ec03e3:packages/ui/src/components/shadcn/ui/breadcrumb.tsx:20 and :68 | Clay: Fluent draws both alike, controls/dev/Breadcrumb/BreadcrumbBar_themeresources.xaml:9 and :14 at the same commit |

In a Windows contrast theme every one of these takes the platform's own pairs: Highlight and HighlightText.

## The second state is answered

The owner, 2026-12-29, with a picture of the Theme row in Claude's window, relayed by the session that coordinates the work:
«وشكل الزراير عاوزه مطابق لكلود» (I want the buttons' shape identical to Claude's). It takes neither option of `page.png`.

- It departs from the 3:1 floor of decision 0008: the plate reads 1.14 to 1.40 on the track and its hairline 1.05 to 1.98
  (`ratios.md`). The icon or word itself keeps 8.6:1 or more on both.
- What stays, since it changes no look: the role and the checked state for a screen reader, the arrow keys, a focus ring of at
  least 3:1, and Highlight with HighlightText in a Windows contrast theme.
- No token is new: every value is a role that the packs hold today, so this state needs no release of its own.
- muhammadbayoumi/Xadd-in#2937 draws it, for every such group in the window, and a test there holds the form.

`page.png` is `page.html` in Edge, 1300 wide.
