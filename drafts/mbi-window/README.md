# mbi-window study

This is the study of mbi-window, the window shell the owner asked for on 2026-12-07. It is kept here so it is not lost when a session's temporary folder is cleared.

Nothing here is Oxygen's reference yet. Once the owner has answered every part, the pattern moves to `patterns/mbi-window/`, with every rule given an exact, pinned source. That condition is the owner's, on oxygen#5.

## What the window is

- mbi-window copies the Claude desktop app's window in structure and behaviour: its rules, not its code.
- It comes in two looks, each in light and dark: Clay, after Claude, and Mint, after Supabase.
- Xadd-in starts in Clay and follows Excel's light or dark until the user changes it. ScrapeX starts in Mint.

The owner's words and every source are on oxygen#5, in issuecomment-7483463136.

## What is here

| Path | Holds |
|---|---|
| `mock-up/index.html` | The HTML mock-up the owner approved on 2026-12-07, byte for byte the private artifact's version `1796626369-a2b2`. Its Clay heading font, Source Serif 4, predates the font decision: Poppins, the system font and Lora (issuecomment-7483463136). |
| `parts/index.html` | The parts map. It opens with the sizes approved on 2026-12-09, the window drawn to scale at the widths where its panels give way, beside Claude's measured widths, Supabase and Microsoft. Then the role of each part, drawn as a map and set out in a table, and ends with how Supabase and Microsoft divide the same window. Then the window in 7 parts and 24 pieces, coded A1 to G7, each piece the owner reviewed now approved. Its buttons are the final list of 80 the owner accepted on 2026-12-12, each marked fixed in every product or per product, and active or inactive until decided. It began as the private artifact's version `1797053962-7753`; since then it has gained the G4.9 row (Xadd-in#347), so it is no longer that version byte for byte. |
| `parts/buttons.md` | The same buttons table in Markdown: the final list. |
| `parts/build_parts_page.py` | Writes both pages from the data at its top and the glyphs in `icons/`: the parts, the buttons, the roles, the changes they make, the comparison with its sources, and the sizes with the rules that draw them (`sz_layout`). |
| `parts/check_page.py` | The checks run before each publish. Its list of strings that must never be published stays on the machine that runs it. |
| `width-choices/index.html` | The two choices the merge gate on Xadd-in#281 put to the owner on 2026-12-09. Each option is drawn to scale as a column of windows, one per step: the Activity panel beside a wide sidebar, and the sidebar opened over the page once there is room. The owner chose «Panel gives way» and «Latest press wins» (Xadd-in#281, issuecomment-7564477636). Byte for byte the private artifact's version `1796845828-37a6`. |
| `width-choices/build_page.py`, `width-choices/template.html`, `width-choices/frames.jsonl` | Write the page: the template, filled with the frames the harness drew. |
| `width-choices/harness/` | Draws the frames. `src/WidthShare.cs` and `src/WindowSizes.cs` are Xadd-in#281 at its head 3300908, before the owner's answers. `make_variants.py` writes one variant of `WidthShare` per option, and `Program.cs` runs each through the same steps and prints one frame per step. |
| `width-choices/check_page.js` | Runs the page's script under Node, with a stand-in for the DOM, and prints what each figure draws. |
| `buttons-list/index.html` | The list of buttons put to the owner on 2026-12-10, step 1 of Xadd-in#306. Every piece the parts map marks proposed, and every button, each with the session's recommendation; ticked rows are copied as the owner's exceptions. The owner accepted every recommendation on 2026-12-12 («Accept all (Recommended)», issuecomment-7645481726). Byte for byte the private artifact's version `1796900448-cf16`. |
| `buttons-list/list.md` | The list as the owner accepted it on 2026-12-12, with the G4.9 row added since (Xadd-in#347), as the table Xadd-in#267 asks for: each button, its part, its scope, its state and its source. Accepted as it stands, it is the table posted on Xadd-in#267 (issuecomment-7645586986). |
| `buttons-list/build_page.py` | Writes both from the parts and buttons in `parts/build_parts_page.py`, so the two pages hold one list, with the glyphs the parts page already checked, and from the recommendations at its own top. It reads the parts builder and page as they were at 4b51460, when the list was put to the owner: since the answer, the parts builder holds the final list. |
| `icon-match/index.html` | The icons comparison page: 60 icons of the Claude window, each beside its nearest Lucide 0.436.0 and Fluent System Icons glyphs, from which the owner chose Lucide (issuecomment-7490728871). It is a copy without the 60 crops of the owner's screenshots of Claude: each is an empty box with its name. The owner chose that copy on 2026-12-10, and the private artifact, version `1796664897-6419`, keeps the crops. |
| `icon-match/strip_crops.py` | Writes that copy from the private artifact's page at version `1796664897-6419`, whose sha256 it checks, and refuses if a crop is still referenced. |
| `icons/lucide/` | The 55 Lucide glyphs the page draws, read at lucide-icons/lucide@3c3f548ec1fffe0bd9d0d9661250e9559d586bf0 (v0.436.0). `LICENSE` is the ISC licence as read at that commit. |
| `tools/measure.ps1` | Captures the Claude window alone (PrintWindow). It may resize the window but sends it no keys or clicks. This is the method the owner chose (issuecomment-7483940503). |
| `tools/measure2.ps1` | Steps the Claude window through a list of widths, captures each, finds the smallest size Windows lets it take, and puts the window back. It reads the placement `measure.ps1 -Action save` wrote, which must be fresh: `save` keeps an old one it finds. |
| `tools/bbox.ps1` | Finds the box of the dark pixels in a region of a saved PNG, such as the status line's text. |
| `tools/runs.ps1` | Reads colour runs along a row or a column of a saved PNG. |
| `tools/strips.ps1`, `tools/cut.ps1` | Cut regions out of screenshots and renders. |

The measurements themselves are on oxygen#5, in issuecomment-7483940503, issuecomment-7492881276 and issuecomment-7493599090; the sizes in issuecomment-7549358657, approved in issuecomment-7550606294.

To rebuild the parts page, run this from the root of this repository:

```
python -I drafts/mbi-window/parts/build_parts_page.py drafts/mbi-window/icons drafts/mbi-window/parts/index.html drafts/mbi-window/parts/buttons.md
```

To rebuild the list of buttons, run these from the root of this repository. They read the parts builder and page as they were at 4b51460, when the list was put to the owner. `MSYS_NO_PATHCONV=1` keeps Git Bash from rewriting each `<commit>:<path>` on its way to git; elsewhere it does nothing. They give back both saved files byte for byte:

```
t=$(mktemp -d)
MSYS_NO_PATHCONV=1 git show 4b51460:drafts/mbi-window/parts/build_parts_page.py > "$t/build_parts_page.py"
MSYS_NO_PATHCONV=1 git show 4b51460:drafts/mbi-window/parts/index.html > "$t/index.html"
python -I drafts/mbi-window/buttons-list/build_page.py "$t/build_parts_page.py" "$t/index.html" drafts/mbi-window/buttons-list/index.html drafts/mbi-window/buttons-list/list.md
```

To rebuild the icons page without its crops, run this from the root of this repository, with the private artifact's page saved on the machine. It gives back the saved file byte for byte:

```
python -I drafts/mbi-window/icon-match/strip_crops.py <the artifact's index.html> drafts/mbi-window/icon-match/index.html
```

To rebuild the width choices page, run these from the root of this repository. Each gives back the saved file byte for byte:

```
python -I drafts/mbi-window/width-choices/harness/make_variants.py drafts/mbi-window/width-choices/harness/src
dotnet run -c Release --project drafts/mbi-window/width-choices/harness | grep '^{' > drafts/mbi-window/width-choices/frames.jsonl
python -I drafts/mbi-window/width-choices/build_page.py drafts/mbi-window/width-choices/template.html drafts/mbi-window/width-choices/frames.jsonl drafts/mbi-window/width-choices/index.html
```

## Where it stands, 2026-12-12

The owner has answered these, each on oxygen#5:

- **Icons.** They come from Lucide 0.436.0 (issuecomment-7490728871). Artifacts is `layers-2` and Open in new window is `app-window` (issuecomment-7491094879).
- **Window controls.** They use Windows' own glyphs, and the mock-up's separate frame joins the title bar (issuecomment-7491561757).
- **The button rule.** Every button is fixed or per product. A button with no use yet is drawn inactive (issuecomment-7492255666).
- **The status line.** E is a line under the main area only, as in Claude (issuecomment-7493876517).
- **Clay's blue.** In Clay, switches and meters take Claude's blue `#257DE0` (issuecomment-7494055268).
- **The roles.** The role of each part and the six changes the roles make are approved; any of them can change later (issuecomment-7508587188).
- **The build.** The window is built first, independent of any module (Xadd-in#231, issuecomment-7507302329).
- **The sizes.** The window's sizes and the page's floor of 320 (issuecomment-7550606294). Two rules that apply them were settled on Xadd-in#281 on 2026-12-09 (issuecomment-7564477636): the Activity panel gives way to a sidebar that is switched on where both would not fit, and the sidebar toggle's latest press decides whether the sidebar shows, provisional until Claude's toggle is measured at 700 or narrower. Xadd-in's window core holds them since Xadd-in#281 merged (01fd4c1).
- **The list of buttons.** On 2026-12-12 the owner accepted every recommendation on it (issuecomment-7645481726). All 17 pieces under review are approved, and the window has 80 buttons (Xadd-in#267, issuecomment-7651630187), which the parts page holds. Xadd-in#267 has the table (issuecomment-7645586986).

These are waiting on the owner:

- whether the status line's items open what they report, or only show it: the open point of the comparison of Supabase and Microsoft (issuecomment-7507608871), to be asked with part 6 of Xadd-in#306;
- the dark-theme value of that blue;
- pictures of what no screenshot shows yet: a confirm dialog, the app menu's submenus, a session's title menu, and Settings' other pages.

## Not here, on purpose

- **The owner's screenshots of Claude, and every crop of them.** They show the owner's account, so they never leave the owner's machine. The icons comparison page is here without its crops (`icon-match/`), by the owner's choice of 2026-12-10. The private artifact keeps them (issuecomment-7490619724).
- **The study's record.** It is oxygen#5.
