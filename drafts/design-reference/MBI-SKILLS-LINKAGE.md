# Xadd-in and the shared skills: a linkage plan

Draft for the owner, 2026-11-29. Nothing in any repository was changed to write it.

**How to read the citations.** `Xadd-in/…:line`, `ScrapeX/…:line` and `mbi-skills/…:line` are files.
An open PR's files are cited through its worktree under `mbi-skills/.claude/worktrees/`:
`…/review-core/…` is mbi-skills PR #8 and `…/feedback-loop/…` is PR #2. `…/record-it/…` is an
uncommitted port, not a PR. `path@86c813ec:line` is Supabase at the pin, opened in the sparse
checkout. `memory/<file>:line` is the session memory in
`C:/Users/Muham/.claude/projects/C--Users-Muham-Desktop-mbi/memory`. `repo#N` is GitHub, read with `gh`
on 2026-11-29. Ids such as `G-101` or `F-021` are gathered facts used without re-opening their source.
**Owner decides** marks every point the sources leave open.

## Where things stand on 2026-11-29

| item | state | evidence |
|---|---|---|
| mbi-skills `main` | `0fca4d2`, which holds `review` and `i-have-adhd` | mbi-skills/README.md:6-9 |
| PR #2 (`feedback-loop`) | open. Adds `skill-feedback`, plus mbi-skills' own `skill-steward` | `gh pr list`; …/feedback-loop/README.md:6-10 |
| PR #8 (`review-core`) | open. A re-derived `review` and the first `profile-template.md` | commit `2bde508`; …/review-core/skills/review/profile-template.md:1-93 |
| worktree `record-it` | a `record-it` port sits untracked in `skills/record-it/`. It has no commit and no PR | `git -C mbi-skills/.claude/worktrees/record-it status` |
| mbi-skills#3 | open: it is why the junction is off | memory/junction-off-until-issue-3.md:13 |
| `~/.claude/skills` junction | absent from this session's shell. The record says it was also absent from the real Terminal on 2026-11-28 | memory/junction-off-until-issue-3.md:11 |
| ScrapeX#2036 | open. ScrapeX's review profile, which is restore step 3 | `gh pr view 2036` |
| Xadd-in `main` | `b3a4b11`. No `.claude/` folder, and `.gitignore` ignores `.claude/` | Xadd-in/.gitignore:367-368 |
| Xadd-in#30 | open since 2026-11-29. The owner asks for a separate first-run "setting up" Ribbon group: the request relayed with this run | Xadd-in#30 |

---

## 1. What "connected" means for Xadd-in, and what it does not

**Being connected means all four of these at once:**

1. **On the machine.** Xadd-in sessions read the shared skills through `~/.claude/skills`, a
   directory junction into `mbi-skills/skills` (mbi-skills/README.md:11-18). The link belongs to one
   machine, and nothing in Xadd-in's repository creates it (…/feedback-loop/README.md:21-24).
2. **In Xadd-in's repository.** There is one file for each shared skill that reads a profile:
   `.claude/<skill>-profile.md` at the repository root (C:/Users/Muham/.claude/CLAUDE.md:15-16;
   …/review-core/skills/review/SKILL.md:8-12). It holds standing facts only, with no `file:line`, no
   path from one machine and no secret (…/review-core/skills/review/profile-template.md:14-17).
   Xadd-in holds no other part of the skills.
3. **A contract.** Each profile keeps the numbered sections of the template that mbi-skills ships beside
   the skill. That template is the only place the section list lives, and the profile is brought into
   line when the template changes (memory/all-skills-in-mbi-skills.md:18; profile-template.md:9-12,
   :19-20).
4. **A feedback path.** An Xadd-in session that hits a skill problem records it with
   `skill-feedback` and carries on. A fix that is Xadd-in's own fact becomes a line in Xadd-in's
   profile, through an Xadd-in PR. A fix that would read the same anywhere goes to mbi-skills, through
   the skills session's worktree and PR, and the owner merges it
   (…/feedback-loop/skills/skill-feedback/SKILL.md:67-78; …/feedback-loop/.claude/skills/skill-steward/SKILL.md:107-132).

**It does not mean any of these:**

- **A copy of a skill inside Xadd-in.** That rules out a `.claude/skills` folder, a submodule, a
  vendored `SKILL.md` and an Xadd-in-only skill (memory/all-skills-in-mbi-skills.md:11). Xadd-in has
  no `.claude/` today, so nothing needs migrating or deleting (G-023).
- **An Xadd-in fact inside mbi-skills.** No skill or template carries Xadd-in's paths, numbers, tools
  or issues (mbi-skills/README.md:41-50).
- **A change to the product, the build or CI.** Profiles are read by sessions. The published project
  is `mbiXaddin/`, and CI runs only the test projects (Xadd-in/.github/workflows/ci.yml:54-77). A guard
  that checks profiles inside Xadd-in's suite would be new work (risk R4).
- **Anything live today.** The junction is absent. Shared skills never reach cloud sessions or Cowork
  either (memory/all-skills-in-mbi-skills.md:19).
- **A record of the design-system choice.** "Xadd-in's design system is Supabase" is recorded only in
  session memory (memory/xaddin-design-system-supabase.md:11). Xadd-in's repository never names
  Supabase: a case-insensitive grep finds no file. The design profile in §4 would be the first file
  in the repository that says it.
- **Editing a shared skill from an Xadd-in session.** That never happens
  (C:/Users/Muham/.claude/CLAUDE.md:5-7).

---

## 2. Shared skills today, and the profile each needs from Xadd-in

| skill | where it is | reads a profile | Xadd-in profile | when Xadd-in can have it |
|---|---|---|---|---|
| `review` | `main`. PR #8 re-derives it and adds its template | yes: `.claude/review-profile.md` "at the root of the repository the change is in" (…/review-core/skills/review/SKILL.md:8-14) | **needed**. Without it, a review of Xadd-in runs on the skill alone and says so (:12-14) | Drafted now (§3). Open the Xadd-in PR **after PR #8 merges**, because the headings are the contract and mbi-skills#9 proposes template changes. Land it **before the junction is restored**, so the first live review of Xadd-in can use it |
| `i-have-adhd` | `main` | no. It is invoked by name only (`disable-model-invocation: true`, mbi-skills/skills/i-have-adhd/SKILL.md:1-9) | none | — |
| `skill-feedback` | PR #2 | no. It sends a project-bound fix *to* the project's profile (…/feedback-loop/skills/skill-feedback/SKILL.md:76-78) | none | live once PR #2 merges and the junction is back |
| `skill-steward` | PR #2. It lives in mbi-skills' own `.claude/skills`, which the junction does not serve | no | none | — |

**Skills that are not shared yet.** These are ScrapeX project skills, and the owner's decision of 2026-11-28 moves
them into mbi-skills (memory/all-skills-in-mbi-skills.md:11, :17):

| skill | state | Xadd-in profile | when |
|---|---|---|---|
| `design-the-experience` | ScrapeX only (228 lines). No port has started | `.claude/design-the-experience-profile.md`: **needed** | after mbi-skills merges its core and template (§4, §5 step 9) |
| `record-it` | ScrapeX (40 lines). A port waits untracked in the `record-it` worktree. It names its profile `.claude/record-profile.md` (…/record-it/skills/record-it/SKILL.md:8-15) | **needed if ported**. Settle the file name first (R5) | after that port merges |
| `study-a-source` | ScrapeX (247 lines). It is for web sources and `sources.yaml` (ScrapeX/.claude/skills/study-a-source/SKILL.md:3) | **owner decides**. The proposal is none: Xadd-in has no `sources.yaml` and no web connector, and its data comes from Google Sheets the owner writes (Xadd-in/mbiXaddin/GUIDE/[GUIDE] ETL & Data-Driven System (Dual-Perspective).md:20-22) | — |

ScrapeX's own `.claude/skills/review` (198 lines) is not shared. ScrapeX deletes it last, and only while the
junction is live (memory/junction-off-until-issue-3.md:20).

**Every profile needs one `.gitignore` change first.** Xadd-in/.gitignore:367-368 ignores the whole
`.claude/` folder. Replace that line with:

```
.claude/*
!.claude/*-profile.md
```

This was checked read-only in mbi-skills' `feedback-loop` worktree with git 2.56.1:

- With `.claude/` followed by `!.claude/review-profile.md`, `git ls-files -c -i` still lists the profile
  as ignored.
- With `.claude/*` followed by `!.claude/*-profile.md`, the profile is tracked and `.claude/skills/…`
  stays ignored.

PR #8's template advises "add an exception for this file"
(…/review-core/skills/review/profile-template.md:5-7). An exception alone does not work here (R3).

---

## 3. Xadd-in's review profile (draft)

This draft is built from PR #8's template. Its six numbered sections are the contract the skill reads
(profile-template.md:9-12). The text in the code block is what would go into
`Xadd-in/.claude/review-profile.md`. The template forbids `file:line` there, so the evidence follows
the block. During PR #8's review, a cold-read session already built an Xadd-in profile from this template.
mbi-skills#9 records the places where it had to guess, and those are folded in below.

```markdown
# Review profile — Xadd-in

The project's half of the `review` skill. The skill is the same file in every project and
carries the dimensions, the ranks, the gate and the budget. This carries what it cannot
know, and nothing else.

## 1. The rules document

There is no root rules file. The rules are in `mbiXaddin/GUIDE/`:
`mbiXaddin — Conventions & Coding Rules.md` is the project's mandatory rules: ten rules
that came from nine real bugs, and the checklist to run before merging. The owner's
engineering preferences are `[Guide] Claude.md` and section 1 of `REVIEW.md`. DRY means
what `DRY.md` says: every important piece of knowledge has one clear source of truth, and
repeated lines alone are not the defect. <owner: which file wins where they disagree>
None of these files says how it evolves. Reports to the owner are written in Arabic.
<owner confirms>

## 2. The controls whose lines a reviewer opens

The architecture dimension says which of these it opened:

- work posted to the UI thread by hand in a state handler, or a captured
  `SynchronizationContext` (Rule 1)
- `new HttpClient()` instead of `IHttpClientService`: socket exhaustion (Rule 3)
- a path or personal data logged without `Paths.SanitizePath` (Rule 4)
- a COM object not released in `finally`, or `Application` released: Excel ghost
  processes (Rule 5)
- the global exception handlers removed or weakened (Rule 6), or a cache rebuilt in place
  of the deleted `CacheService` (Rule 7)
- a ribbon button wired outside `IRibbonItemDescriptor` (Rule 8), `ConfigureAwait` used
  against Rule 9, or a cross-thread `bool` flag that is not `volatile` (Rule 10)
- CI pointed at the solution instead of each test project: it passes every test and
  exits 1
- a version decided anywhere but `<addinVersion>` in `Directory.Build.props`
  (`AssemblyInfo.cs`, the tag and the built DLL must all match it)
- a second writer to `version.json`: the release workflow is the only one
- the legacy delivery endpoint deleted instead of left frozen, which strands every
  client on 1.0.1.71 or older
- a state label renamed without its `StateIcons` key in `icons_map.json`: the button falls
  back to its default icon in silence
- dialog words written outside `CommandDialogCopy`
- an "Excel is busy" decision made at a call site instead of in the shared predicate

## 3. The real scale the performance dimension judges against

None in the repository. <owner: the real counts (rows in the synced SQLite tables,
users, installs) live in the Google Sheets, on users' machines and in telemetry; name
where each is re-counted> A limit that is not a scale: AutoFit is skipped above 5,000
rows.

## 4. Proving the environment, before any fan-out

The VS build and the ClickOnce release own the same Excel registration, so first ask
which one Excel loads. `tools/use-addin.ps1` with no switch reports it, `-Dev` points
Excel at the VS build, and `-Repair` undoes a LoadBehavior that Office demoted to 2. The add-in
builds only with MSBuild from Visual Studio with the Office/SharePoint workload and Excel
installed. The release runs `MSBuild mbiXaddin\mbiXaddin.csproj /t:Publish
/p:Configuration=Release`, with MSBuild found through `vswhere`; the dotnet CLI cannot
build it. The test projects compile file-linked copies
of pure sources under net8, so a test that sees the change's new symbol proves the
source, not the add-in Excel runs. For that, start Excel after the build and find the
change's own line in the day's log, which a Debug build writes from Debug level up and a
Release build writes for errors only. <owner confirms> Neither check catches an Excel
session started before the build, which keeps the old add-in loaded.

## 5. The surfaces a cold read crosses

The add-in inside Excel (net48, VSTO) · the test projects (net8 copies of pure sources) ·
the release, built only on the owner's self-hosted runner · the public delivery
repository `mbiX-hub` (`version.json`, `Icons/`, `plans.json`, `Assets/`), written by three
workflows · installed clients, which poll `version.json`, the oldest of them through the
frozen legacy endpoint · the data the code reads but does not hold: the Google Sheets
whose `SYS_*` tabs are mirrored into SQLite as `_SYS_*`, and the Apps Script endpoint. A
change to what `mbiX-hub` serves or what an installed client reads earns a cold read.

Where a change's twin hides: the version (`Directory.Build.props`, `AssemblyInfo.cs`, the
`version.json` mirror); a ribbon control's name, which is also its `CONTROL_KEY` row in
`_SYS_RIBBON_CONTROLS` and its `ControlName` in `icons_map.json`; a state label and its
`StateIcons` key; the three palettes (`DialogTheme`, `ViewerTheme` inside
`LogViewerPanel.cs`, `EtlStyles`).

## 6. The record

GitHub issues on `muhammadbayoumi/Xadd-in`, a private repository. Search before a pass
with `gh issue list -R muhammadbayoumi/Xadd-in --state all --search "<terms>" --limit 200`;
without `--limit` it stops at 30 rows. File with
`gh issue create -R muhammadbayoumi/Xadd-in`. <owner: one issue per optional, or an item
in the area's tracking issue, which is how the code-review backlogs are kept today>
`BACKLOG.md` is an older record kept in the repository. A token that cannot see this
private repository gets 404, not 403.

## Also, the generated copies and the merge

`mbiXaddin/mbiXRibbon.Designer.cs` is written only by the Visual Studio designer. There
is no command-line tool, so a conflict in it goes back to its author. The release
workflow's last step writes the `version.json` mirror. No branch rule or ruleset
protects `main`, so step 6 of the gate is the only check that a head is up to date.

## Also, whichever dimensions the table staffs

Text a user reads (dialogs, ribbon labels and tips, the status bar) is checked against the
voice `CommandDialogCopy` records: sentence-case titles that state the outcome, second
person, contractions, no exclamation marks, apology or marketing, the product name from
`Identity.Product`, and "Reference files", never "assets". <owner: and against
Supabase's `copywriting.mdx` at the pin>

## Also, because the tests dimension acts on it

CI runs every `tests/*.csproj` one by one, in Release, on windows-2022, and keeps going
after a failure; `SyncDb.Tests` targets net48. Locally, run one project at a time:
`dotnet test tests/<Name>/<Name>.csproj --configuration Release`. Never run
`dotnet test mbiXaddin.slnx`, which passes every test and exits 1. No CI run builds or
loads the add-in. Six files (`IconService`, `mbiXRibbon`, `HttpClientService`,
`Bootstrapper`, `SyncManager`, `LicenseService`) cannot be unit-tested. Their decisions
are lifted into pure classes and tested there. There is no UI test tier.
`tests/TESTING.md` holds the suite's own rules:
- a test is watched failing before the fix
- a decision is tested once it has been lifted into a pure class
- a source-scanning guard carries a test that it still recognises its shape
- each external resource has a failure test
```

**Evidence, section by section:**

- **§1. No root rules file.** `git ls-files` finds no `CLAUDE.md`, `AGENTS.md` or `CONTRIBUTING.md`, and
  the only tracked README is `tools/study/README.md`.
  - `mbiXaddin — Conventions & Coding Rules.md` calls itself "the project's mandatory rules … read this file
    before writing any code" (Xadd-in/mbiXaddin/GUIDE/mbiXaddin — Conventions & Coding Rules.md:3-5).
    Its rules came from "9 real bugs" (:26-42), and its pre-merge checklist is at :588-638.
  - The owner's preferences are in Xadd-in/mbiXaddin/GUIDE/[Guide] Claude.md:2-7 and Xadd-in/mbiXaddin/GUIDE/REVIEW.md:27-35.
  - The two DRY definitions pull different ways. "flag repetition aggressively" ([Guide] Claude.md:3;
    REVIEW.md:29) stands against "Do not interpret DRY as simply reducing repeated lines of code"
    (Xadd-in/mbiXaddin/GUIDE/DRY.md:16-20).
  - On language: "provide all your responses … exclusively in Arabic" ([Guide] Claude.md:73).
  - A grep for "evolv" over `GUIDE/` finds no section on how these files evolve.
  - mbi-skills#9 records the same gaps.
- **§2. Rules 1–10 and the checklist** are in Conventions & Coding Rules.md:46-585 and :588-638.
  - CI per project: Xadd-in/.github/workflows/ci.yml:5-9.
  - One version: Xadd-in/Directory.Build.props:29-34 and :41, and Xadd-in/mbiXaddin/Properties/AssemblyInfo.cs:36-37.
    The tag guard is at Xadd-in/.github/workflows/release.yml:92-102, and the DLL guard at :189-200.
  - One writer of `version.json`: Xadd-in/.github/workflows/publish-assets.yml:18-20.
  - Frozen legacy endpoint: release.yml:39-49.
  - Labels as icon keys: Xadd-in/docs/RibbonButtonStates.md:15-20.
  - Dialog words: Xadd-in/tests/Sync.Tests/DialogVocabularyGuardTests.cs:19-20.
  - Excel-busy predicate "at eleven call sites": Xadd-in/tests/Core.Tests/ExcelBusyRecognitionTests.cs:14-17.
- **§3. No scale numbers in the repository** (G-085).
  - mbi-skills#9: "Xadd-in's row and user counts live in Sheets, user caches and telemetry".
  - Telemetry `app_version`: release.yml:47-49.
  - The 5,000-row limit: Xadd-in/mbiXaddin/Infrastructure/Engines/WorksheetRenderer.cs:42, :436.
- **§4. The shared registration**: Xadd-in/tools/use-addin.ps1:4-18.
  - The build requirements are in Xadd-in/docs/SETUP-NEW-MACHINE.md:44-47 and ci.yml:6-9.
  - The release's build command is at release.yml:181-187.
  - File-linked copies: Xadd-in/tests/UI.Tests/UI.Tests.csproj:20-23.
  - The log's level depends on the mode (Xadd-in/mbiXaddin/Infrastructure/Logging/LoggerService.cs:49-56).
  - A running Excel keeps the loaded build: "Every release prompts every user to restart Excel
    mid-session" (release.yml:13-14).
- **§5. The self-hosted runner**: release.yml:6-11.
  - Delivery to `mbiX-hub`: release.yml:52-58, publish-assets.yml:3-4 and Xadd-in/.github/workflows/publish-data-assets.yml:3-4.
  - The `SYS_*` mirror: [GUIDE] ETL & Data-Driven System (Dual-Perspective).md:20-22.
  - `CONTROL_KEY` is the control's fixed name: Xadd-in/mbiXaddin/GUIDE/[GUIDE] Document Library.md:149-155.
    Its link to `icons_map.json` is fact F-082.
  - The palettes: Xadd-in/mbiXaddin/Infrastructure/UI/DialogTheme.cs:5-9,
    Xadd-in/mbiXaddin/UI/TaskPane/Views/LogViewerPanel.cs:62-64 and Xadd-in/mbiXaddin/UI/TaskPane/EtlStyles.cs:27-30.
  - The Apps Script endpoint appears in Xadd-in#30's log.
- **§6. The repository's state, from GitHub GraphQL on 2026-11-29**: it is private, with 24 open issues, 0 closed, no milestones and
  only GitHub's default labels.
  - The per-area tracking issues are Xadd-in#17–#22 ("Code-review backlog: …") and #23 ("one list").
  - Study results are kept as comments (Xadd-in/tools/study/README.md:3).
  - BACKLOG.md:1-4.
  - The 30-row cut and the 404 come from the `record-it` port (…/record-it/skills/record-it/SKILL.md:45-47, :60-61).
- **Notes.** `git log -- mbiXaddin/mbiXRibbon.Designer.cs` counts 114 commits.
  - The mirror is committed back by release.yml:66-69.
  - Branch rules: GraphQL shows 0 branch-protection rules. The rulesets API answers HTTP 403, "Upgrade to GitHub
    Pro or make this repository public".
  - The voice rule: Xadd-in/mbiXaddin/Core/UI/CommandDialogCopy.cs:13-17, :26-30.
  - CI and its test command: ci.yml:54-77, the command at :68.
  - The solution trap: ci.yml:6-9.
  - Untestable files: Xadd-in/tests/TESTING.md:37-46.
  - The suite's rules: TESTING.md:9-11, :37-56, :71-72, :76-78.

**Owner decides, for this profile:**

1. Which file is the rules document. Either a GUIDE file wins, or a new root file is created.
2. What DRY means.
3. The language of reports.
4. The real-scale counts, and where each one is re-counted.
5. The record's shape: one issue per optional, or items in tracking issues. Also the future of `BACKLOG.md` (R13).
6. Whether Xadd-in changes go through PRs at all. The gate posts each verdict on the PR
   (…/review-core/skills/review/SKILL.md:106-112). Since 2026-08-01, 2 of 173 commits on `main` are PR merges.
7. Whether `GUIDE/REVIEW.md` and `[Guide] Claude.md` are retired or folded into this profile (R9).
8. Confirm the §2 control list and the §4 proof.

---

## 4. design-the-experience: the split

The skill is 228 lines (ScrapeX/.claude/skills/design-the-experience/SKILL.md:1-228). The skills session
counted 47 ScrapeX-bound lines (memory/all-skills-in-mbi-skills.md:17). A regex pass in this run counted 50
(G-051). None of mbi-skills' guards notices them: the skill passes every one unchanged (G-102). So portability
rests on this table and on a behavioural cold read.

### 4.1 The ScrapeX-bound lines

| SKILL.md line | the ScrapeX fact | portable wording | profile field |
|---|---|---|---|
| L3 (description) | "page of the panel, the extension or the web UI": ScrapeX's surfaces, where "He works only from the extension panel" (ScrapeX/CLAUDE.md:42) | "Use before changing anything a user sees or does (a page, screen, dialog, pane, menu, ribbon or toolbar control, message or generated output), before writing interface copy, and whenever a design or UI review is asked for." | **none**. A model sees only the description before loading a skill (mbi-skills/tests/test_skills.py:54-56), so no profile can widen it. §1 lists the surfaces |
| L3, L6, L8, L134 | "he" = the user, because the owner is ScrapeX's only user (ScrapeX/CLAUDE.md:42) | "the user" | §1 (who uses them) |
| L3, L35, L38, L40-41, L47, L51, L96, L105, L116, L148, L188, L190, L196-198, L203 | "he/his" = the approver | "the owner", the word the shared skills already use (…/review-core/skills/review/SKILL.md:45; …/feedback-loop/.claude/skills/skill-steward/SKILL.md:104-105) | none |
| L18 | "engine down, long text, his Arabic data" | "each service the surface depends on, unavailable; long text; the scripts and directions of the real data" | §8, §7 |
| L22-23 | the pin in `design/supabase.NOTICE.txt`, the order in `docs/DESIGN-SYSTEM-SOURCES.md` | "the commit the profile's pin file names, read in the order the profile's sources document ranks" | §2, §3 |
| L24-27, L79 | not ScrapeX's: Supabase's own structure (docs, registry, `packages/ui` and `ui-patterns`, Studio, `apps/studio/components`), mirroring ScrapeX/docs/DESIGN-SYSTEM-SOURCES.md:192-197 | unchanged while every project's base is Supabase | none. It moves to §3 only if the base becomes a field. **Owner decides** |
| L41, L211-212 | departures and gap or mandate rows land in `docs/DESIGN-SYSTEM-SOURCES.md` | "a row in the profile's sources document" | §3 |
| L44-48 | "the whole panel, rail included, at the three widths" | "the whole surface, with the chrome the profile says is always drawn around it, at every width the profile lists, one image per option" | §1 (chrome), §6 |
| L55-57 | "the page's study issue (milestone 47 …); nothing … in a repository file but the sources table and the skill itself" | "where the profile says studies are recorded; nothing in a repository file but the sources document and the profile". A shared skill is no longer the project's file | §9 |
| L72 | `python tools/checkout_supabase_pin.py` | "check out the base at its pin with the command the profile names" | §2 |
| L78, L176 | `path@86c813ec:line`, `copywriting.mdx@86c813ec`: ScrapeX's pin (ScrapeX/design/supabase.NOTICE.txt:20) | "`path@<pin>:line`"; "against the copy guide the profile names, at the pin" | §2, §10 |
| L93-94 | the gap sources include "the Chrome extension APIs" | "… ECMA-402, the platform's own official documentation the profile names, or a published design system for vocabulary only" | §3 |
| L112-113 | `tools/panel_harness.py`, `tools/tabpage_harness.py` | "render it through the harness the profile names for that surface, so the chrome, fonts, tokens and theme are the shipped ones" | §5 |
| L114-115 | `extension/components.css` and its tokens | "use the shared components and tokens the profile names; no size, radius or colour typed into the mock-up" | §4 |
| L116-117 | "320, 400 and 480 px, his choice". 480 is Supabase's `--breakpoint-xs` (packages/config/css/theme.css@86c813ec:370) | "every width the profile lists, each with its reason" | §6 |
| L44, L118, L147, L150, L206, L218 | "the three widths", "both themes, light and dark" | "every width and every theme the profile lists" | §6 |
| L119-120, L171-173 | "his sources' names (Arabic among them) and the engine's own strings"; "the engine's payload" | "the product's real records and the strings its code produces, never prettier copy; the source of truth the profile names for what each surface shows" | §7 |
| L130 | "engine down" | "each dependency the profile lists, unavailable" | §8 |
| L135 | "a short panel, 320 px high" | "the shortest height the profile lists" | §6 |
| L138-141 | a CSS trap of the panel: `.visually-hidden` is absolute, and a transformed view contains it | keep the state ("a scroll to the element after the entry animation leaves the frame where it was") and move the mechanism out | §5 (known traps) |
| L143 | render `main` from a temporary worktree | already portable: the review core defines the trunk and writes `main` (…/review-core/skills/review/SKILL.md:16), and Xadd-in's trunk is `main` (Xadd-in/.github/workflows/ci.yml:16-20) | none |
| L168 | "Live regions" (a web mechanism) | "announcements of change, built the way the profile's accessibility mechanism says" | §12 |
| L174-175 | the repo's rules, restating ScrapeX/CLAUDE.md:44-46, :65-66 | "the project's rules, as the profile's rules document states them" | §10 |
| L178 | "Nothing that identifies a row is cut at 320 px. Bidi holds." | "at the narrowest listed width nothing that identifies a row is cut; mixed-direction text holds" | §6, §7 |
| L179-181 | engine requests, polling, a `VERSION` bump, the browser's longest task | "load added to the back end the profile names; anything that needs a release (the profile names the version source and what a release costs); a live surface measured with the instrument the profile names" | §11 |
| L205-208 | "DOM tests through the same harness, at the three widths … each control's route" | "tests through the profile's harness at every listed width; the contrast of every state colour; that each control's action exists, checked the way the profile says" | §5, §11 |
| L226-228 | "The answer is edited into this file in the same PR." | "recorded with `skill-feedback` when it would read the same in any repository; written into the project's profile in the same PR when it is the project's fact" (…/feedback-loop/skills/skill-feedback/SKILL.md:67-78) | none |

### 4.2 The proposed template: `skills/design-the-experience/profile-template.md`

| § | heading | what it holds |
|---|---|---|
| 1 | The surfaces, and who uses them | Each surface the skill governs, the chrome always drawn around it, which surfaces stay host-native, who uses them, and who approves |
| 2 | The base, its pin and its notice | The base design system, the pinned commit, the file that pins it and carries any attribution, and the command that checks it out |
| 3 | The sources document | Its path, its precedence order, the barred sources, and the platform's own gap sources |
| 4 | Shared components, tokens and transcription | Where they live, and how a base value becomes this platform's value |
| 5 | The harness for each surface | The command that renders each surface from its shipped parts, and that technology's known layout traps |
| 6 | Widths, heights, scales and themes | Every width (each with its reason), the shortest height, display scales, and every theme |
| 7 | Real data | Where real records and the code's own strings come from, their scripts and directions, and the source of truth for each surface |
| 8 | The surfaces' own states | The dependencies that can be down, and the product's own modes that the generic list does not name |
| 9 | The record | Where a study, its reference sheet and the owner's confirmation are recorded, and what may live in a repository file |
| 10 | Rules and copy | The rules document that review axis 6 checks, and the copy guide that axis 7 checks against |
| 11 | Cost and tests | The back end a change loads, the version source and the cost of a release, the instrument for a live surface, and the test tier a UI change owes |
| 12 | The accessibility mechanism | How keyboard path, focus order, announcements of change and target size are built and checked on this platform |

What PR #8's guards would demand of the port:

- The skill must name `.claude/design-the-experience-profile.md` and `profile-template.md`.
- The template must number `## 1.` onward with no gap.
- Neither file may cite a `file:line` (…/review-core/tests/test_skills.py:84-114).
- No test compares a *project's* profile with the template. Only mbi-skills' own review profile is compared (:117-127), which is R4.

**Owner decides:** whether Supabase stays fixed in the core (L24-27 and L79 unchanged) or becomes a field.

### 4.3 Xadd-in's draft profile values

#### §1 Surfaces, and who uses them

**Draft.** These are the surfaces:

- **The Ribbon.** It has the RateX tab and the Repository, Egypt and GCC tabs
  (Xadd-in/mbiXaddin/mbiXRibbon.Designer.cs:188, :432, :632, :645). Its Console group shows only in a
  Developer build (Xadd-in/mbiXaddin/mbiXRibbon.cs:125; Xadd-in/mbiXaddin/Infrastructure/Logging/LogSinks.cs:47, :56-57).
- **The first-run setup group.** Xadd-in#30 proposes it at the owner's request, and the owner restated the
  request with this run. It is its own Ribbon group, shown only while a first run sets up and hidden
  afterwards. It replaces today's reduction of group2 "mbiX add-in" to `btnSyncIcons`
  (Xadd-in/mbiXaddin/mbiXRibbon.cs:318-379; mbiXRibbon.Designer.cs:325-329).
- **The task pane.** There is one per Excel window, titled "mbiX add-in", 420 px wide and docked right
  (Xadd-in/mbiXaddin/UI/TaskPane/TaskPaneManager.cs:52-53, :301-305).
  - The update view is the one a Release user reaches (F-008).
  - Data Explorer and the ETL Inspector are reached from the developer-only Console group.
  - The User Guide has no ribbon control as built (F-007).
- **The Log Viewer window** (Xadd-in/mbiXaddin/UI/TaskPane/Views/LogViewerPanel.cs:1603-1618).
- **The custom dialogs** (ModernDialog, FileListDialog, LicenseActivationDialog), with the native MessageBox as fallback
  (Xadd-in/mbiXaddin/Infrastructure/UI/DialogHelper.cs:133-151).
- **Excel's status bar, the notification menu, and worksheet output** (F-013 to F-015).

The chrome always drawn around them is Excel's own window, Ribbon and task-pane title bar.

The users are licensed Excel users ("Every release prompts every user to restart Excel",
Xadd-in/.github/workflows/release.yml:13-14). The owner approves.

**Owner decides** which surfaces Supabase governs:

- The August 2026 mapping classes Ribbon tabs and groups as Office-native: "Excel owns this pattern"
  (Xadd-in/docs/design-system/MBIXADDIN_GLOBAL_MAPPING.md:131).
- Its native class reads "Design System should not replace it" (:23).
- The audit charter rules out normalizing native controls (Xadd-in/docs/design-system/MBIXADDIN_UI_AUDIT.md:8).

#### §2 Base, pin, notice

**Draft.** The base is Supabase at `86c813ec03e340ffbe4aeb97cd0c5bee7a0ead94` (2026-08-28), the commit ScrapeX pins
(ScrapeX/design/supabase.NOTICE.txt:18-20). The sparse checkout at
`~/.cache/scrapex/supabase-86c813ec03e3` is at that HEAD.

**Evidence.**

- Xadd-in has no pin file and no notice, and never names Supabase.
- ScrapeX's checkout tool reads ScrapeX's own notice (ScrapeX/tools/checkout_supabase_pin.py:33) and caches
  outside the repository (:52-55).
- Its default paths omit some sources ScrapeX cites, which can be added with `--path` (A-138).

**Owner decides:**

1. **How Xadd-in checks the base out**, from three options:
   - (a) The profile names ScrapeX's tool and checkout. This is the cheapest, but a ScrapeX re-pin
     would silently re-pin Xadd-in.
   - (b) Xadd-in gets its own pin file and a copy of the tool.
   - (c) The profile spells out the sparse `git` commands at the SHA.
2. **Whether Xadd-in carries an attribution notice** once it transcribes Supabase values into C#.
   ScrapeX's notice says its borrowing "is owed a notice" (ScrapeX/design/supabase.NOTICE.txt:6-13).

#### §3 Sources document

**Draft.** There is none in Xadd-in. ScrapeX's model is the precedence order at
ScrapeX/docs/DESIGN-SYSTEM-SOURCES.md:190-201 and the rule that "A prior decision in this repository
never ranks above a Supabase specification" (:203). Under that rule, Xadd-in's own earlier UI decisions would
not outrank Supabase either.

**Owner decides:**

- **The path of the sources document.**
- **The barred list.** ScrapeX bars "Office" (:257), yet Office hosts every Xadd-in surface.
- **The platform gap sources** that replace "the Chrome extension APIs": the official documentation for
  Office add-ins and VSTO, WinForms, and Windows accessibility, named by the owner.
- **How to reconcile the two August audits** with the Supabase decision. They predate it, and the
  memory says to reconcile them openly (memory/xaddin-design-system-supabase.md:17).

#### §4 Components, tokens, transcription

**Draft.** Three token homes exist today:

- `DialogTheme` calls itself the "SINGLE SOURCE OF TRUTH for the add-in's dialog design system"
  (Xadd-in/mbiXaddin/Infrastructure/UI/DialogTheme.cs:5-9).
- `ViewerTheme`, inside `LogViewerPanel.cs`, "intentionally matches ModernDialog.cs" (:62-64).
- `EtlStyles` keeps literal colours, "not CSS variables — IE compat"
  (Xadd-in/mbiXaddin/UI/TaskPane/EtlStyles.cs:24, :27-30).

Three panes take `SystemColors` instead (F-027). Transcription runs from Supabase's CSS custom
properties to `System.Drawing.Color` values and literal IE-safe CSS. ScrapeX's
`tests/fixtures/supabase-design-tokens.json`, written by `tools/read_supabase_tokens.py`, already
holds hex conversions at this pin (A-134, A-171).

**Owner decides:**

- One C# token class instead of three palettes.
- A generated transcription with a guard, or a hand-written one.

#### §5 Harness: there is none for WinForms yet

**Evidence.**

- UI.Tests compiles only presentation sources that have no VSTO or WinForms dependency
  (Xadd-in/tests/UI.Tests/UI.Tests.csproj:20-23).
- The dotnet CLI cannot build the add-in (Xadd-in/.github/workflows/ci.yml:5-14).
- The inspector runs in the legacy IE WebBrowser (EtlStyles.cs:439-440).
- `DialogHelper.RunVisualTest()` shows sample dialogs, an Arabic one among them (F-011), but nothing calls it
  (DialogHelper.cs:211; grep).
- Excel itself is the only real harness (G-075). Stage 4 warns: "A mock-up that approximates approves a
  screen that will not exist" (ScrapeX/.claude/skills/design-the-experience/SKILL.md:109-110).

| option | what it renders | real parts? | limits |
|---|---|---|---|
| A. Excel itself. `tools/use-addin.ps1 -Dev` loads the VS build, and screenshots are taken by hand | everything, including the Ribbon and the setup group | yes | manual; shows one machine's DPI and theme; cannot run in CI; needs Visual Studio and Excel |
| B. A new net48 WinForms harness that hosts the real views and dialogs inside a drawn task-pane frame at each listed width, and saves images | task-pane views, dialogs, Log Viewer | yes for WinForms parts; the pane chrome is drawn, not Office's | no Ribbon and no status bar; needs MSBuild; CI cannot build what depends on VSTO, so it runs locally |
| C. B, plus the inspector's HTML inside a `WebBrowser` control | ETL Inspector | yes: the same IE engine as shipped | a modern browser would not be the shipped engine |
| D. For the Ribbon, Excel screenshots (A) only | Ribbon | yes | no harness outside Excel exists |

**Owner decides.** The proposal is A now, because Xadd-in#30 is a Ribbon surface, and B as a later investment.

#### §6 Widths, heights, scales and themes

**Evidence for widths.**

- The task pane opens at 420 px and docks right (TaskPaneManager.cs:53, :303-304).
- A view may set its own width (:111-112). The update view opens at 350 px
  (Xadd-in/mbiXaddin/Infrastructure/Update/UpdateService.cs:660-662).
- The inspector's CSS "adapts to TaskPane width changes" (EtlStyles.cs:25) and already styles ≤420,
  ≤320 and ≤250 px (:412-431).
- The audit puts hosted views at "~350–420 px" (MBIXADDIN_UI_AUDIT.md:262, :272).
- **Office's own minimum and maximum task-pane widths appear in no source opened here.** The way to close
  that gap is to measure it: in Excel, drag the pane to its narrowest and widest and log `CustomTaskPane.Width`.
- For the Ribbon, the width is the Excel window's, and no source opened here says how the Ribbon reflows at
  narrow widths.

**Evidence for heights and scale.**

- "a task pane on a laptop is often under 500px tall"
  (Xadd-in/mbiXaddin/UI/TaskPane/Views/UpdateRequiredView.cs:84-85).
- The Log Viewer is 1400×820 and resizable (LogViewerPanel.cs:1608-1612).
- Dialogs scale by one DPI factor, read once per process (DialogTheme.cs:33-43). There is no per-monitor
  handling (F-092).

**Evidence for themes.**

- Custom surfaces are "light theme — matches Office 365 / Win 11" (DialogTheme.cs:46).
- Nothing reads Office's theme, Windows dark mode or high contrast (F-099).
- The `SystemColors` panes follow Windows, and worksheet output follows the workbook theme (F-100).
- Supabase lists Light, Dark (Classic dark), Deep dark and System
  (apps/design-system/content/docs/theming.mdx@86c813ec:8-16).
- Office's own theme list is in no source opened here.

**Draft values (owner decides):**

- **Widths:**
  - 250: the narrowest the inspector styles.
  - 320: the WCAG reflow width, which is ScrapeX's stated reason (ScrapeX/.claude/skills/design-the-experience/SKILL.md:116-117).
  - 350: the update view.
  - 420: the default.
  - Plus Office's measured extremes.
- **Shortest height:** measured on the smallest laptop the owner supports. 500 px is the code's own reference point.
- **Scales:** 100% and one higher scale the owner uses.
- **Themes:** light, which is all the add-in draws. Dark and high contrast only once the add-in detects
  them, which it cannot do today.

#### §7 Real data

**Draft.** The real records are:

- What the add-in writes into a user's workbook. Exports become ListObjects in TableStyleMedium2 (F-015).
- The synced SQLite tables behind those exports, which Data Explorer browses.
- The data-driven Ribbon menus from `_SYS_RIBBON_CONTROLS`, filtered by region (F-021), which are mirrored
  from the owner's Google Sheets.

The code's own strings are the button labels (for example "Setting Up mbiX...",
Xadd-in/mbiXaddin/Core/UI/RibbonButtonView.cs:687), `CommandDialogCopy` and `RequiredUpdateCopy` (F-028),
and the day's log lines, as quoted in Xadd-in#30.

The scripts are Arabic and English. Dialogs detect Arabic and switch to right-to-left
(DialogHelper.cs:73, :133, :192-193).

**The workbooks in the repository are not real data.**

- `mbiXaddin/Colours.xlsx` is one sheet holding 15 cells of hex colours.
- The two `mbiXaddin/RateX-addin/…/*.xlsm` files hold only setup prompts: "Enable Content", "STEP 1",
  "STEP 2", "CLICK DOWNLOAD". This was read with Python from the workbooks' XML.
- One real dataset is tracked: `Assets/countries/countriesV4.json`, 250 countries with native names,
  including 19,226 Arabic characters once decoded.

**Owner decides** the fixed sample set for mock-ups: which region's export, which tables, and which Arabic strings.

#### §8 The surfaces' own states

**Draft.**

- **Connectivity:** Unknown, Checking, Online, Offline (Xadd-in/mbiXaddin/Core/ConnectivityStatus.cs:18-31).
- **Boot lanes:** License, Data, Update, Icon, Asset (Xadd-in/mbiXaddin/Core/BootLane.cs:23-29).
- **First run:** the reduced Ribbon (mbiXRibbon.cs:318-379). It also fails: on a weak connection setup never
  finishes, yet the 30-second backstop brings the Ribbon back (Xadd-in#30;
  Xadd-in/mbiXaddin/Core/UI/BootPresentation.cs:38).
- **The required-update lock** (Xadd-in/mbiXaddin/Core/UI/RequiredUpdateLock.cs:5-6).
- **"Excel is busy"** (ExcelBusyRecognitionTests.cs:14-17).
- **Licence states:** expired, suspended, grace and teaser (G-078).

The dependencies to show unavailable are the Apps Script endpoint, the published Google Sheets (both
seen failing in Xadd-in#30's log) and `mbiX-hub`.

#### §9 The record

**Draft.** The record is Xadd-in's GitHub issues, with one issue per surface study, the shape Xadd-in#30 already has
for the setup group and #24 has for the icon system, whose results are kept as comments
(Xadd-in/tools/study/README.md:3).

**Owner decides:**

- **A milestone for the design reference.** None exists, while ScrapeX uses milestone 47 (L56).
- **The future of `BACKLOG.md`.** It conflicts with "nothing in a repository file but the sources
  document and the profile" (R13).

#### §10 Rules and copy

**Draft.** The rules are the document chosen in §3's profile, plus `CommandDialogCopy`'s voice rule
(CommandDialogCopy.cs:13-30). The copy guide is Supabase's copywriting page at the pin, "A concise guide for writing UI copy in Supabase"
(apps/design-system/content/docs/copywriting.mdx@86c813ec:1-6). Xadd-in#30 already applies it.

**Owner decides:** confirm the copy guide, and reconcile the voice rule with it openly.

#### §11 Cost and tests

**Draft.**

- **Version source:** `<addinVersion>` (Xadd-in/Directory.Build.props:41).
- **Release cost:** a release restarts every user's Excel (release.yml:13-15). Icons, `plans.json` and
  `Assets/` ship without one (publish-assets.yml:3-8; publish-data-assets.yml:3-4).
- **Live instrument:** the log, with its menu-build stopwatch and icon-apply timer (Xadd-in/BACKLOG.md:16-17).
- **Tests:** written first and watched failing (Xadd-in/tests/TESTING.md:9-11). The decision is extracted
  and then tested (:37-56).

**Owner decides:** whether a harness-based UI test tier is added.

#### §12 The accessibility mechanism

**Evidence.**

- `AccessibleName`, `AccessibleRole`, `AccessibleDescription`, `AccessibilityNotifyClients` and
  `KeyTip` appear nowhere in mbiXaddin's C# (grep: 0).
- The August audit lists the gaps (MBIXADDIN_UI_AUDIT.md:28).

**Owner decides:** the mechanism and its gap source. Contrast can still be measured either way: 4.5:1 for text and 3:1 for icons
(ScrapeX/.claude/skills/design-the-experience/SKILL.md:164).

---

## 5. The order of work, and who does each step

The restore order is the owner's (memory/junction-off-until-issue-3.md:15-21). Xadd-in has no copies to delete,
so every Xadd-in step only adds files.

| # | step | who | waits for | restore order |
|---|---|---|---|---|
| 1 | Merge mbi-skills PR #2 | **owner** | — | 1 |
| 2 | Triage mbi-skills#9's template items, several of which came from building Xadd-in's profile, and decide which ones change PR #8 before it merges | skills session proposes, **owner** decides | — | before 2 |
| 3 | Merge PR #8. Whichever of #2 and #8 merges second must first take in the trunk, because both edit `tests/test_skills.py` (…/review-core/skills/review/SKILL.md:94-102) | **owner** | 1, 2 | 2 |
| 4 | Answer §3's "owner decides" points | **owner** | — | — |
| 5 | Open an Xadd-in PR with the `.gitignore` lines from §2 and `.claude/review-profile.md` built from the *merged* template. Cut it from `origin/main` in a worktree, because the main clone holds an uncommitted `mbiXaddin.csproj` change that is not part of this work. Optionally add a profile guard (R4) | Xadd-in session; **owner** merges | 3, 4 | beside 3 |
| 6 | ScrapeX#2036 merges, adding ScrapeX's review profile | ScrapeX session, under ScrapeX's gate | 3 | 3 |
| 7 | Restore the junction to `C:/Users/Muham/Desktop/mbi/mbi-skills/skills`. First check every project's `.claude/skills` for a name the shared set also has, then run and verify it in the real Terminal, never a sandboxed shell (memory/junction-off-until-issue-3.md:19, :21; memory/sandboxed-shell-writes.md:16-18) | **owner's word**, then a session runs it in the Terminal panel | 1, 3, 6, and 5 if the owner wants Xadd-in covered from day one | 4 |
| 8 | ScrapeX deletes `.claude/skills/review`, only while the junction is live. Xadd-in deletes nothing | ScrapeX session | 7 | 5 |
| 9 | The design-the-experience split. The triage table (§4.1) goes to the owner first (…/feedback-loop/.claude/skills/skill-steward/SKILL.md:104-105). Then a worktree and PR in mbi-skills carry the portable core, the new description and the §4.2 template. The behavioural cold read runs on an Xadd-in task, because it tests R2 (:124-128) | skills session; **owner** approves the triage and merges | can be prepared now. Once 7 is done, a merge is live at once | after 4 |
| 10 | ScrapeX adds `.claude/design-the-experience-profile.md` | ScrapeX session | 9's template final | — |
| 11 | Xadd-in adds `.claude/design-the-experience-profile.md`, built from §4.3 and the owner's answers | Xadd-in session; **owner** answers §4.3 and merges | 9 merged | — |
| 12 | ScrapeX deletes its design-the-experience copy and moves its citation-guard row (ScrapeX/tests/test_the_documents_cite_what_they_claim.py:113-117) | ScrapeX session | 9 to 11 live | last |
| 13 | `record-it` follows the same pattern. The port finishes once its profile name is settled; the owner merges it; Xadd-in then adds its record profile; ScrapeX deletes its copy last | skills session, **owner**, Xadd-in session, ScrapeX session | the owner's naming decision (R5) | — |

**Xadd-in#30 (the setup group) does not depend on steps 1–13.** It waits on the three decisions it puts to the owner, and on
how its words and states are designed. The issue itself says they "go through" the design reference before they are built. There are three options:

- (a) Build it under #30's own tests-first plan, with its copy checked against Supabase's copywriting by hand.
- (b) Run the nine stages by hand, using §4.1's portable wording and §4.3's values in place of every ScrapeX-bound line.
- (c) Wait for step 11.

**Owner decides.** The proposal is (b): it is the cold read that step 9 needs anyway.

---

## 6. Risks

| # | risk | evidence | what to do, and who |
|---|---|---|---|
| R1 | ScrapeX's design text gets applied to Xadd-in work | This session's own skill list shows design-the-experience, record-it and study-a-source labelled "from ScrapeX/.claude/skills — applies when working on files under ScrapeX/". An earlier session saw them listed unscoped (G-101). A session doing Xadd-in UI could follow the 320/400/480 widths, the panel harness and `components.css` | Until the port lands, Xadd-in design work uses §4.3 and treats ScrapeX's skill as ScrapeX's. A misfire is recorded with `skill-feedback` as false-trigger or project-bound (Xadd-in session) |
| R2 | A missed trigger after the port | If L3 keeps "panel, extension, web UI", the skill never loads for a dialog, pane or Ribbon task. No profile can fix a description (mbi-skills/tests/test_skills.py:54-56) | Use §4.1 row 1. The cold read runs on an Xadd-in task (skills session) |
| R3 | The template's `.gitignore` advice fails in Xadd-in | profile-template.md:5-7 says "add an exception for this file". Under `.claude/` an exception alone leaves the file ignored (verified in §2). The `record-it` port repeats the advice (…/record-it/skills/record-it/profile-template.md:5-7) | Record it with `skill-feedback`, or fold it into #9's triage (skills session). Xadd-in uses the two lines from §2 |
| R4 | Nothing checks Xadd-in's profiles against their templates | PR #8 says the sweep compares profile headings (profile-template.md:19-20). skill-steward's drift check covers project *copies of skills*, not profiles (…/skill-steward/SKILL.md:68-72). The guard compares only mbi-skills' own profile (…/review-core/tests/test_skills.py:117-127). Xadd-in's suite is C# and has no document guard (G-006) | **Owner decides.** Option 1: add a sweep step to skill-steward (skills session). Option 2: add an xunit test asserting that each profile exists, numbers its sections 1..N with no gap and holds no `file:line` (Xadd-in session) |
| R5 | A profile's name drifts from its skill's | The `record-it` port names `.claude/record-profile.md` (…/record-it/skills/record-it/SKILL.md:8). The rule says `.claude/<skill>-profile.md` (C:/Users/Muham/.claude/CLAUDE.md:15-16). The guard's regex accepts any `<name>-profile.md` (…/review-core/tests/test_skills.py:84) | **Owner decides** the name. A guard could require the name to equal the skill's directory (skills session) |
| R6 | Stage 9 edits the skill | L226-228, an in-place edit that the shared rules forbid (C:/Users/Muham/.claude/CLAUDE.md:5-7; …/skill-feedback/SKILL.md:69-71) | Use the §4.1 last row (skills session) |
| R7 | The user and the owner get conflated | L6-8 and L119, where "he" is ScrapeX's only user (ScrapeX/CLAUDE.md:42). Xadd-in's users are licensed Excel users (release.yml:13-14) | "the user" and "the owner" in the core, and §1 names the users |
| R8 | Mock-ups only approximate the real screens | No harness exists for WinForms (§4.3 §5) | **Owner decides** a harness option |
| R9 | Two review procedures in Xadd-in | `GUIDE/REVIEW.md` (a "Generalized Template for Any AI Agent", :1-23) and `[Guide] Claude.md` sit beside the shared `review` and its profile | **Owner** retires them, or folds them into the profile's §1 |
| R10 | The earlier audits mislead | Both date from 2026-08-09, before the Supabase decision. They use "profile" for something else (ADD-IN DIALOG/TASKPANE/WINDOW PROFILE, MBIXADDIN_UI_AUDIT.md:277), and name a path on another machine (:3; MBIXADDIN_GLOBAL_MAPPING.md:3) | Reconcile them openly. Say "skill profile" or name the file. Never copy that path into a profile (profile-template.md:16-17) |
| R11 | Office is barred, but Office is the host | ScrapeX bars "Office" (ScrapeX/docs/DESIGN-SYSTEM-SOURCES.md:257). Copying ScrapeX's §3 would bar the host's own guidance for Ribbon and pane chrome | **Owner decides** (§4.3 §3) |
| R12 | Some statements are no longer true | Both READMEs say ScrapeX's review profile lives in ScrapeX (mbi-skills/README.md:52-55; …/feedback-loop/README.md:105-108), which is not true until ScrapeX#2036 merges. Main's mklink line targets an old clone path (mbi-skills/README.md:17; PR #2 changes it). Both READMEs say `record-it` stays in ScrapeX (README.md:48-50), which the owner reversed (memory/all-skills-in-mbi-skills.md:11). The global instructions say the skills "are a junction into its clone" while the junction is absent | Fix in the next README PR (skills session) |
| R13 | Records end up in two places | ScrapeX's design skill and the `record-it` port allow no work record in a repository file (L55-57; …/record-it/skills/record-it/SKILL.md:17-20), while Xadd-in keeps `BACKLOG.md`, whose "items move between sections rather than being deleted" (Xadd-in/BACKLOG.md:1-4) | **Owner decides** before any record profile |
| R14 | Xadd-in work bypasses PRs | The repository has 6 PRs in total, and 2 of 173 commits on `main` since 2026-08-01 are PR merges. The gate posts verdicts on the PR (…/review-core/skills/review/SKILL.md:106-112) | **Owner decides** (§3, item 6) |
| R15 | Shared skills reach only machines that have the junction | They do not reach cloud sessions or Cowork (memory/all-skills-in-mbi-skills.md:19) | State it in Xadd-in's rules document (Xadd-in session) |
| R16 | `/review` may reach the bundled code-review rather than the shared skill | memory/junction-off-until-issue-3.md:22; memory/all-skills-in-mbi-skills.md:20. This is an unverified lead | Test it before relying on the name (skills session) |
| R17 | A junction restored from a sandboxed shell only looks done | Writes outside the repository are virtualized (memory/sandboxed-shell-writes.md:11-17) | Restore it and verify it in the real Terminal (step 7) |

---

## Appendix: gathered facts this run corrected or completed

- **G-080 and G-083, "no rules document".** There is no root rules file, but
  `mbiXaddin/GUIDE/mbiXaddin — Conventions & Coding Rules.md` calls itself the project's mandatory rules (:3-5)
  and carries a pre-merge checklist (:588-638). So §1 is a choice for the owner, not "None".
- **G-078, four boot lanes.** `BootLane` has five: License, Data, Update, Icon and Asset
  (Xadd-in/mbiXaddin/Core/BootLane.cs:23-29).
- **G-006 and G-014 cite ScrapeX commit `2c671286`.** The branch head is now `b6d35dc3`, a merge of `main`, and
  the branch is open as ScrapeX#2036.
- **G-088 inferred that Xadd-in has no branch rule.** GitHub now confirms it: there are 0 branch-protection rules, and
  the rulesets API answers 403 for this private repository.
- **The skills inventory (G-015 to G-023) missed the `record-it` port.** It sits untracked in mbi-skills' `record-it`
  worktree, and it names `.claude/record-profile.md`.
- **G-101, the unscoped listing.** In this run's session, the list labels the ScrapeX skills "applies when working on files
  under ScrapeX/".
- **G-075, "the only real harness is Excel".** That still holds, but `DialogHelper.RunVisualTest()` exists as a manual
  dialog showcase with no caller (Xadd-in/mbiXaddin/Infrastructure/UI/DialogHelper.cs:211).
