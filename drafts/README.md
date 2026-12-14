# drafts

Old drafts, kept so they are not lost. Nothing here is Oxygen's reference yet.

On 2026-12-01 the owner ruled that the design drafts live in Oxygen, not in a product repository, and
enter as drafts because they are old (Decision 11, in his words: «انا عملت repo علشان design system لا اريد
ان يعيش فى المشروع اريده منفصلا لامكانية مشاركة تفضيلاتى بين المشاريع فى المستقبل لذلك افضل ان ننقلها»;
asked how they enter: «انقلها draft فهى قديمة جدا»). Until then they existed only in
`C:/Users/Muham/Desktop/mbi/out/`, on one machine, in no repository.

| Folder | What it holds | Written |
|---|---|---|
| `design-reference/` | The Supabase-to-Xadd-in design reference: `XADDIN-DESIGN-REFERENCE.md` (2,974 lines), its sources `XADDIN-DESIGN-SYSTEM-SOURCES.md`, the skills linkage plan `MBI-SKILLS-LINKAGE.md`, the reference's nine parts in `parts/`, three issue drafts, 1,172 cited facts in `facts/` and the three tools that query and merge them in `tools/` | 2026-11-28 to 2026-11-30 |
| `oxygen-design/` | `OXYGEN-BLUEPRINT.md`, the plan Oxygen is built from, with the owner's eleven rulings of 2026-12-01 at its top; and its inputs: four fact files, three proposals, the judge's report and the independent review (`critique.json`) | 2026-11-30 to 2026-12-01 |
| `mbi-window/` | The mbi-window study, kept here while it is under way rather than because it is old: the mock-up the owner approved, the parts map and its builder, the Lucide glyphs it draws, and the measuring scripts. Its README says where it stands | 2026-12-07 |
| `oxygen-v01-plan/` | The pages the owner chose from while v0.1 was finished (oxygen#9), each with what builds it: `2026-12-10-choices/`, the plan's four choices; `2026-12-12-mandates/`, Mint's contrast choices and the class sheet, which decisions 0017 to 0020 answer; `2026-12-13-clay/`, Clay's contrast choices, which decisions 0021 to 0024 answer | 2026-12-10 to 2026-12-13 |

## How to read them

- Facts: from the root of this repository, `python -I drafts/design-reference/tools/facts_query.py --list`
  (the tool finds `facts/` beside its own folder). A fact's status is confirmed, corrected or missed when it
  was verified, and "unverified" when it was only gathered.
- Citations inside these files point at the repositories as they were then: ScrapeX at 5922369c, Xadd-in at
  b3a4b11, mbi-skills at 66ea77c, Supabase at 86c813ec. A line number is true at that commit, not today.
- Where these drafts and Oxygen's own files disagree, Oxygen's files win. The blueprint is the plan; the
  contract, the systems, the registers and the decisions are the reference.

## How a part leaves this folder

A part moves out when a project first needs it, never ahead of that need ("each part is verified when a
screen first uses it"). The session that needs it verifies it at the pin, records it in its place (a source
in `sources/`, a platform fact in `platforms/<platform>/`, a ruling in `decisions/`, or a product's own
design record, which by the same ruling lives in Oxygen and not in the product), and leaves one line in
the table below. A file here is never edited to keep it current: it is superseded, and the line says by
what.

| Moved | From | To | By |
|---|---|---|---|
| (none yet) | | | |

## Changed in transit

Everything was copied from `out/design-reference-drafts` and `out/oxygen-design` unchanged except for line
endings: the repository stores text with LF, so the 28 files that had Windows line endings (and one with mixed
endings, `design-reference/XADDIN-DESIGN-REFERENCE.md`) are stored with LF. Each copied file was compared with
its source after CRLF -> LF, and all 54 matched. One correction followed, in its own commit so it can be read
apart: the query commands in
`design-reference/XADDIN-DESIGN-REFERENCE.md` and `design-reference/parts/reference-00-status.md` named a
temporary scratchpad path, and the sentence after them warned that the scratchpad would be cleared. Both now
point here. Records of where a file was read from in the past (for example `oxygen-design/critique.json`)
stay as they were written.

Two files were added in transit, also in their own commit: `design-reference/tools/measure_winforms_timer.ps1`
and `design-reference/tools/motion_numbers.py`. `design-reference/XADDIN-DESIGN-REFERENCE.md:482` names them,
at their old scratchpad paths, as the source of its timer, curve, alpha, contrast and loader figures; they sat
in the same temporary scratchpad and would have been lost with it. Both are read-only measurements, copied
unchanged.
