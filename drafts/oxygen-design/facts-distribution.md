# Oxygen distribution: how private repositories read Oxygen and receive its improvements

Status: complete (2026-11-30)

**Summary.**

- **Recommendation: option 1.4b.** Each product keeps a pin file (Oxygen tag plus full
  SHA) and commits the files Oxygen generates for it. CI fetches Oxygen at the pin,
  regenerates, and fails on any difference. This is ScrapeX's own `--check` pattern,
  stretched across repositories.
- **Updates.** Each Oxygen release opens a pull request in every product through a private
  GitHub App bot, and the owner merges.
- **Versions.** Oxygen is versioned by SemVer, with deprecations through `$deprecated` and
  C# `[Obsolete]`, and a Keep a Changelog file plus a generated machine diff.
- **Growth.** A project session adds what it needs to Oxygen in the same piece of work, and
  no product merges on an unreleased Oxygen commit.
- **Rejected.** Submodules fail ScrapeX's public clones. Subtree and the junction break
  "one source of truth". Packages are a later step, for compiled code.

Scope: how several repositories could read a shared private Oxygen repository and receive
its improvements, safely and as automatically as possible. The repositories are Xadd-in
(private), ScrapeX (public, L20) and future web and mobile apps. This is read-only research:
nothing in any repository was changed.

Citation rules used here: repository files as `Repo/path:line`; anything outside the
repositories by official URL with a short supporting snippet; a claim without a source is
marked "unverified (general knowledge)".

## 0. Local evidence (how the owner's repositories already share things)

Every row was read in this run, read-only.

| id | fact | evidence |
|---|---|---|
| L1 | ScrapeX already reads an outside repository at a pinned commit: a blobless, sparse, single-commit fetch of only the paths a study needs. | ScrapeX/tools/checkout_supabase_pin.py:9-12, :91-96 (`git fetch -q --depth 1 --filter=blob:none origin <commit>`) |
| L2 | It refuses anything but a full 40-character SHA, because "a branch or tag moves". | ScrapeX/tools/checkout_supabase_pin.py:73-75 |
| L3 | The cache sits outside the repository "so a checkout can never be committed by accident". A directory left at another commit, or by a failed fetch, is refused rather than reused. | ScrapeX/tools/checkout_supabase_pin.py:52-55, :80-88 |
| L4 | It needs the network and `git`, so CI does not run it against GitHub; its test drives it against a local repository. | ScrapeX/tools/checkout_supabase_pin.py:17-18 |
| L5 | The pin is one line in a text file (`Commit 86c813ec... (2026-08-28)`), read by a function; the notice is carried into every distribution and a test fails the build if a copy goes missing. | ScrapeX/design/supabase.NOTICE.txt:11-13, :18-20; ScrapeX/tools/read_supabase_tokens.py:129-134 |
| L6 | Inside ScrapeX, design assets have one canonical home (`design/`) and are copied byte-for-byte into each shipped surface, with a `--check` mode. This is the "generated copy plus drift check" pattern at repository scale. | ScrapeX/tools/sync_design_assets.py:1-9, :23-33 |
| L7 | mbi-skills reaches projects through a directory junction: "There is no install step and no update step... That is the whole point, and it is also the hazard". | mbi-skills/README.md:13-26 |
| L8 | The junction failed silently after a machine move: "Nothing recreates that link and nothing reports its absence". | mbi-skills/.claude/worktrees/feedback-loop/.claude/skills/skill-steward/SKILL.md:24-27 |
| L9 | The junction was then removed on purpose because a shared `review` shadowed ScrapeX's own (mbi-skills#3); it reaches no cloud session and no Cowork session. | memory/junction-off-until-issue-3.md:11-13; memory/all-skills-in-mbi-skills.md:21 |
| L10 | On this PC the Bash/PowerShell tools are sandboxed: machine-level writes (registry, `%LOCALAPPDATA%`, links outside the repo) only look done. | memory/sandboxed-shell-writes.md:11-17 |
| L11 | Cross-repository writes already use fine-grained personal access tokens stored as repository secrets: ScrapeX's `PUBLIC_SITE_TOKEN` ("Contents: write" on `mbiX-hub`) and Xadd-in's `DELIVERY_REPO_TOKEN`; the workflows fail with an explanation when the secret is missing. | ScrapeX/.github/workflows/publish-docs.yml:208-217; ScrapeX/.github/workflows/release-engine.yml:618-633; Xadd-in/.github/workflows/release.yml:18, :307, :367 |
| L12 | ScrapeX already knows that a push made with the automatic `GITHUB_TOKEN` does not start another workflow, dispatches explicitly, and then checks that a run really started. | ScrapeX/.github/workflows/tag-the-release.yml:14-19, :122, :136-160 |
| L13 | ScrapeX's changelog is generated from a version ledger and a test fails when the two disagree; a PR states its version in its body, passed to the checker through an environment variable, never spliced into shell. | ScrapeX/CHANGELOG.md:3-5; ScrapeX/.github/workflows/version-intent.yml:3-8, :48-54 |
| L14 | Xadd-in is a legacy (non-SDK) VSTO project on `packages.config`; the add-in is built only on a self-hosted Windows runner with `nuget restore`; hosted CI on `windows-2022` builds only the test projects. | Xadd-in/mbiXaddin/mbiXaddin.csproj:1, :21; Xadd-in/mbiXaddin/packages.config:1-19; Xadd-in/.github/workflows/release.yml:63, :132-134; Xadd-in/.github/workflows/ci.yml:11-14, :35 |
| L15 | Xadd-in ignores `.claude/` in git, so any Oxygen-related profile there needs an exception line to be versioned. | Xadd-in/.gitignore:367-368; memory/all-skills-in-mbi-skills.md:23 |
| L16 | The feedback model to mirror: any session records a signal (`skill-feedback` issue, or an inbox file when GitHub is unreachable) and carries on, never editing the shared tree; one steward runs intake, triage (four ends, put to the owner as a table before writing), change on a worktree branch, release after the owner merges, close. | mbi-skills/.claude/worktrees/feedback-loop/skills/skill-feedback/SKILL.md:8-12, :34-65, :67-78; …/feedback-loop/.claude/skills/skill-steward/SKILL.md:8-11, :87-105, :107-128, :130-148 |
| L17 | Xadd-in already has a run-time delivery lane separate from its build: `Assets/` is pushed to the public `mbiX-hub` repository "so a reference dataset can be corrected without shipping a new add-in", fired on a green CI run. A theme pack could travel the same way later; that is the product-to-user channel, not the Oxygen-to-repository channel this file is about. | Xadd-in/.github/workflows/publish-data-assets.yml:3-4, :18-25, :27-29 |
| L18 | Measured in this run (scratch folder, then removed): with Git for Windows 2.56.1, a directory junction placed inside a repository is treated as an ordinary folder. `git status` listed the linked hub's file as untracked (`?? oxygen/colors.json`) and `git add -A --dry-run` would have added it. A junction inside a consumer repository therefore invites committing Oxygen's files into it by accident. | this run: `git init` probe + `cmd /c mklink /J oxygen ..\hub` |
| L19 | `git subtree` is installed on this machine (`git version 2.56.1.windows.1`, `git subtree -h` prints its usage). | this run |
| L20 | Repository visibility read through the GitHub API in this run: ScrapeX is public; Xadd-in and mbi-skills are private. Oxygen is planned private, so every consumer, ScrapeX included, needs a credential to read it from CI. | `gh api repos/muhammadbayoumi/<repo> --jq .private` (read-only) |

**What this means for Oxygen.**

- The owner already runs two of the five candidate mechanisms: a pinned fetch (L1-L5) and
  a live junction (L7-L10).
- He also runs, inside one repository, the generated-copy check that the recommendation
  builds on (L6).
- He already holds fine-grained tokens for cross-repository writes (L11).
- He has already met the first GitHub Actions trap an update bot hits: a `GITHUB_TOKEN`
  push starts no workflow (L12).

## 1. Distribution options

**What travels, and who reads it.** The token format and generator are covered in
`facts-standards.md` beside this file. Here it is enough that Oxygen holds sources (token
files, theme and system manifests, patterns, and the source, licence and reason behind each
part) and a generator that writes each platform's files: CSS custom properties for the web,
C# for WinForms, and later mobile. Two readers need them, **at the same pinned version**:

1. **builds**, which need only the generated platform files;
2. **Claude sessions in a project**, which need the whole reference to answer "why", the way
   they search Supabase at its pin today (memory/xaddin-design-system-supabase.md:20).

Each option below is described by its pin, how an update arrives, CI access to the private
repository, offline builds, and failure modes. Ids such as E7 and L3 are rows in Sources
and section 0.

### 1.1 Git submodule

- **Pin.** The consumer's tree records one Oxygen commit, a gitlink with mode `160000` (E1).
  `.gitmodules` holds the URL. A relative `../Oxygen.git` resolves against the consumer's
  own remote (E5), so no absolute URL and no token is written into the consumer.
- **Update.** Run `git submodule update --remote`, then commit the new pointer (E3). A bot
  can do this: Dependabot `gitsubmodule` (E27), Renovate's opt-in beta manager (E21), or
  Oxygen's own release bot (2.1).
- **CI access.** `actions/checkout` with `submodules: true` needs a credential that can read
  Oxygen, because the default token "is scoped to the current repository" (E7, E8). Any of
  these works: a GitHub App installation token (E29-E31), a fine-grained PAT with
  Contents: read on Oxygen (E33), or a read-only deploy key on Oxygen passed to checkout's
  `ssh-key` (E7, E34). Xadd-in's two workflows check out without submodules today
  (Xadd-in/.github/workflows/release.yml:72-73; Xadd-in/.github/workflows/ci.yml:39-40), so
  both would change. A Dependabot pull request sees only Dependabot secrets (E28), so the
  credential is stored twice.
- **Public consumer.** ScrapeX is public (L20). Its public clones would carry a pointer to a
  repository nobody else can fetch, so ScrapeX would build for nobody but the owner
  (derived from E2 and L20).
- **Offline.** After the first `--recurse-submodules` clone, the content is in the local
  `.git` and builds work offline. A fresh clone or a fresh CI runner needs the network and
  the credential (E2).
- **Failure modes.**
  - A plain clone leaves the folder empty (E2). Builds then fail with errors that do not
    name the cause, unless a guard checks for it.
  - Edits made inside the submodule on its detached HEAD "will quite possibly be lost" (E4).
  - The consumer can be pushed pointing at an Oxygen commit that was never pushed (E4).
  - `git pull` fetches the submodule but does not update it (E4).
  - A branch switch without `--recurse-submodules` leaves stale content (E4).
  - The owner's sessions work in git worktrees (L16), and each worktree needs its own
    `submodule update`: unverified (general knowledge).
- **Strength.** Every session in a project has the whole Oxygen tree, docs and sources
  included, at exactly the pinned commit, inside the project folder.
- **Fit.** Web and mobile: fine. Xadd-in: fine, after CI changes. ScrapeX: blocked by its
  public visibility.

### 1.2 Git subtree

- **Pin.** There is no pin file. Oxygen's files are copied into the consumer's history, and
  the upstream commit is recorded only in commit-message lines (`git-subtree-split:`) that
  later runs find with `git log --grep` (E54).
- **Update.** `git subtree pull --prefix=oxygen <remote> <ref> --squash` (E6). Dependabot's
  ecosystem table has no subtree entry (E27). For Renovate, no subtree manager turned up in
  the docs read here, so that is unverified.
- **CI access.** None at build time, because the files are in the consumer: subtrees do
  "not force end-users of your repository to do anything special" (E54). Only whoever
  pulls an update needs read access.
- **Offline.** Fully.
- **Failure modes.**
  - The copy is as editable as any file. A project can change Oxygen's content locally,
    and the drift stays invisible until the next pull conflicts. That is a second writer,
    against the DRY rule.
  - Without `--squash`, the consumer imports Oxygen's entire history (E6, E54).
  - In a public consumer (ScrapeX), everything pulled becomes public.
  - `subtree` lives in git's `contrib/` tree (E6 source path), though it is installed on
    this machine (L19).
- **Fit.** Low. It makes each consumer a second home for Oxygen's knowledge.

### 1.3 A package per platform (NuGet, npm, through GitHub Packages)

- **Pin.** An exact version in the consumer's manifest. For Xadd-in that is
  `packages.config` (L14). For a web app it is `package.json` plus its lock file. A git
  dependency's lock entry is "the full git url with commit sha" (E37).
- **Update.** Dependabot `nuget` and `npm` version updates (E27). Renovate's `nuget` manager
  does not read `packages.config` (E26). The Dependabot page read here does not say
  whether it reads `packages.config`, so that is unverified.
- **CI access, inside Actions.** The consumer's own `GITHUB_TOKEN` installs the package
  once the package's "Manage Actions access" lists the consumer repository (E13-E15).
  Dependabot gets the same access from that grant (E14, E28, E52).
- **CI access, outside Actions** (the owner's PC, Claude sessions, the self-hosted runner
  if it does not use `GITHUB_TOKEN`). Only a classic PAT with `read:packages` works (E13),
  because fine-grained tokens cannot access Packages (E33). That is a broad, long-lived
  credential sitting in a plain-text `nuget.config` or `.npmrc` (E13, E15).
- **Offline.** Yes, from NuGet's global-packages folder and the solution `packages` folder
  (E49), and from npm's cache with `--offline` (E50).
- **Packaging for Xadd-in.**
  - Legacy `packages.config` projects take `content/` files by copying them into the
    project at install time. PackageReference ignores `content/` and uses `contentFiles`
    instead (E17, E18).
  - Copied files become ordinary editable files: drift again.
  - A compiled assembly in `lib/net48` avoids that (E18). But Oxygen would then need a
    .NET Framework build lane on Windows.
- **Cost.**
  - Public packages are free (E16). Private packages on GitHub Free get 500MB of storage
    and 1GB of transfer a month.
  - Transfer by `GITHUB_TOKEN` in a workflow does not count. PAT downloads from a
    self-hosted runner do, and Xadd-in's release runner is self-hosted (E41, L14).
  - Without a payment method, usage is blocked at the quota (E41).
- **Failure modes.**
  - Two credential types to keep alive: classic PAT locally, `GITHUB_TOKEN` in CI.
  - One packaging lane per platform. Mobile feeds were not checked (unverified).
  - A package carries build outputs, not the reference. Sessions in a project cannot read
    Oxygen's "why" from it.
- **Fit.** Good later for shared compiled code, such as one WinForms theming assembly used
  by several add-ins. Heavy for tokens alone today.

### 1.4 Fetch Oxygen at a pinned commit (ScrapeX's model)

- **Pin.** A small file in the consumer holding the Oxygen tag and the full 40-character
  commit SHA, one fact per line, like the `Commit` line in `supabase.NOTICE.txt` (L5).
  The SHA rule is L2's: "a branch or tag moves".
- **Update.** Edit the pin. Oxygen's release bot can do it (2.1), or a Renovate custom regex
  manager with the `github-tags` datasource (E22, E23). Dependabot's table offers no
  custom-file ecosystem (E27).
- **CI access.** The fetch step needs a credential that can read Oxygen: a GitHub App
  token, a fine-grained PAT with Contents: read, or a deploy key (E29-E34).
  - The private-repository sharing setting (E35) gives a runner read access so it can
    download Oxygen's *actions and reusable workflows*.
  - No page read here documents that grant as a way to fetch Oxygen's data, so it is not
    relied on (unverified).
- **Offline.** The cache sits outside the repository and is reused (L3), so builds work
  offline once it is filled. A fresh machine or runner needs the network.
- **Failure modes.**
  - A network or credential failure stops the build: the tool exits (L3, L4). The owner's
    workflows already explain a missing token instead of failing silently (L11).
  - A half-finished fetch is refused, not reused (L3).
  - A moved tag cannot matter, because the pin is the SHA (L2).
  - Public ScrapeX clones still cannot build without access.
- **Strength.**
  - Already working on this machine, and language-neutral.
  - The sparse fetch keeps it small (L1).
  - Sessions get the whole Oxygen tree at the pin in the cache, exactly the way they read
    Supabase today.

### 1.4b Variant: pinned fetch, committed generated files, and a drift check

This is ScrapeX's `sync_design_assets.py --check` model (L6) stretched across repositories.

- **Files.** The consumer commits the platform files Oxygen generates for it, next to the
  pin file. Examples: a generated C# theme class or JSON theme packs for Xadd-in;
  `design/tokens.css` for ScrapeX. Each file is stamped "generated from Oxygen vX.Y.Z
  (sha); do not edit".
- **Builds never touch the network.** Offline builds and public clones work. ScrapeX's
  token values are already public in its repository today (L5, L6, L20).
- **The check.** CI fetches Oxygen at the pin, regenerates, and fails on any difference. A
  hand edit to a generated file fails the check, so there stays one writer (DRY).
- **Credentials.** Only the check job and the update bot need the Oxygen credential. A
  missing secret fails loudly, as in L11.
- **Failure modes.**
  - The check needs the credential. On Dependabot pull requests that means a Dependabot
    secret (E28), but this variant does not need Dependabot at all.
  - Generated files enlarge diffs. The owner reviews them in the update pull request, and
    that is also where he sees each update's real effect on his product.

### 1.5 A live local link (a junction, as mbi-skills uses)

- **Pin.** None: "There is no install step and no update step" (L7). The link is made with
  `mklink /J` (E36).
- **Update.** Instant on `git pull` in the Oxygen clone. That "is the whole point, and it
  is also the hazard" (L7).
- **CI access.** Impossible. The link exists on one machine (L8, L9) and in no cloud
  session (L9).
- **Offline.** Yes, locally.
- **Failure modes.**
  - Silently absent after a machine move (L8).
  - Shadowing conflicts (L9).
  - Sandboxed shells only appear to create it (L10).
  - Placed inside a consumer repository, git sees through it and would commit Oxygen's
    files into the consumer (measured, L18).
  - A release is built from whatever the local clone holds, so it cannot be reproduced.
- **Fit.** Local authoring at most, such as previewing an Oxygen branch inside a project
  before opening its pull request. Never the distribution.

### 1.6 CI credentials for a private Oxygen, ranked

| credential | reaches | lifetime | tied to | fit |
|---|---|---|---|---|
| `GITHUB_TOKEN` | only its own repository (E8, E29); GitHub Packages once a package grants the repository access (E14, E15) | the job (E8) | the repository | packages only |
| GitHub App installation token (private app, E32) | repositories the installation was granted, with only the permissions the app holds (E30, E31) | 1 hour, revoked at job end (E30, E31) | the app, not a person | **best for the bot and the CI check**, as two apps: a reader on Oxygen, and a writer whose key stays in Oxygen (5.1) |
| fine-grained PAT | chosen repositories of one owner (E33); no Packages (E33) | owner-set; infinite allowed but discouraged (E33) | the owner's account | acceptable to start; the owner already runs two (L11) |
| deploy key (SSH) | one repository, read-only by default (E34) | never expires (E34) | the key | narrow, but one per consumer and never rotated by itself |
| classic PAT `read:packages` | packages (E13) | owner-set | the owner's account | only if packages are chosen, for machines outside Actions |

On a personal account, Actions secrets are stored repository by repository, so each
consumer holds its own copy of the app's key or token: unverified (general knowledge).

## 2. Automation of updates

### 2.1 Push: an Oxygen release opens a pull request in every consumer

This is a design proposal; every mechanism it uses is cited.

1. **One list of consumers.** Oxygen keeps one file of consumers. Each entry names the
   repository, its pin file, and which generated outputs go where. The list lives in one
   place, and a consumer joins or leaves by a one-line change.
2. **Trigger.** A new Oxygen release, with one trap to avoid.
   - If Oxygen's own workflow creates the release with `GITHUB_TOKEN`, the resulting
     release event starts no other workflow (E8).
   - So the bot runs as a later job of the same release workflow, or is started explicitly
     with `workflow_dispatch`, which "always" creates a run (E8).
   - ScrapeX already chains "CI passed, then tag, then dispatch" for exactly this reason
     (L12).
3. **Token.** `actions/create-github-app-token` with `owner` and `repositories` taken from
   the list (E31).
   - The writer app (E32, and 5.1 item 4) holds Contents: write and Pull requests: write
     on the consumers, the permissions the API needs (E12).
   - The job reads Oxygen with its own `GITHUB_TOKEN`, because it runs inside Oxygen (E8).
   - Generated files never go under a consumer's `.github/`. Keeping them out means the bot
     never needs permission to change workflows (proposal).
   - The token lasts at most an hour and is revoked when the job ends (E30, E31).
   - A pull request opened with it starts the consumer's CI. One opened with a
     `GITHUB_TOKEN` would start no workflow (E8, E9).
4. **Per consumer.**
   - Check out the consumer, write the new tag and SHA into its pin, and run Oxygen's
     generator for the outputs that consumer declared.
   - Commit to a branch named after the version and push.
   - Open the pull request with
     `gh pr create -R <owner>/<consumer> -H <branch> -B main -t "Oxygen vX.Y.Z" -F body.md -l oxygen`
     (E43).
   - The body quotes the changelog between the consumer's current version and the new one
     (E20, E42), then the tokens this consumer actually uses that were added, changed,
     deprecated or removed (3.5).
5. **Loud, not silent.** Re-running a version updates the same branch. The job then checks
   that the pull request exists and that the consumer's CI started, the way ScrapeX checks
   that its dispatched release really began (ScrapeX/.github/workflows/tag-the-release.yml:136-160).
   It defaults to a dry run, as ScrapeX's release workflow does
   (ScrapeX/.github/workflows/tag-the-release.yml:130-133).
6. **Text stays data.** Pull-request text reaches scripts through environment variables,
   never spliced into shell (L13).
7. **One lane at a time.** Updates run in one concurrency group per consumer, as Xadd-in's
   delivery lanes already do (Xadd-in/.github/workflows/publish-data-assets.yml:40-42).
8. **The owner merges.** Nothing auto-merges (L16; memory/skills-session-role.md:19).

**Alternatives to the app.**

- **A fine-grained PAT stored in Oxygen.**
  - Simpler, and the owner already runs this pattern (L11).
  - But the pull requests would be authored by the owner's own account, so they cannot
    carry a review requirement he satisfies himself. Required reviewers in private
    repositories is a GitHub Pro feature (E46), and the owner's plan was not checked.
  - It also lives until rotated (E33), and a leak reaches every repository it lists.
- **`repository_dispatch` to each consumer** (E10-E12), whose own workflow then does the
  update.
  - It needs Contents: write on every consumer anyway (E12).
  - The receiving workflow must sit on the default branch (E10).
  - A pull request it opens with `GITHUB_TOKEN` starts no CI (E8), so each consumer would
    still need an app token.
  - It spreads one procedure over N repositories. If chosen anyway, the procedure should
    be one reusable workflow in Oxygen that each consumer calls (E35), so it stays DRY.

### 2.2 Pull: bots inside each consumer

- **Dependabot** (native to GitHub, no third-party app).
  - Fits the submodule and package options: `gitsubmodule`, `nuget` and `npm` version
    updates are supported. Submodules get no security updates (E27).
  - Reaching a private Oxygen submodule needs a `git` registry entry with a token kept in
    Dependabot secrets (E28).
  - GitHub Packages works through the package's "Manage Actions access" grant (E14, E52).
  - Its table has no custom-file ecosystem (E27), so it cannot move a pin file.
  - Regenerating files in its pull request is not documented (unverified).
  - CI on its pull requests sees Dependabot secrets only (E28).
  - How it chooses a submodule's target commit is not stated in the docs (E27, unverified).
- **Renovate** (the Mend-hosted app).
  - Free for private repositories, scheduled about every 4 hours for active repositories
    (E24).
  - AGPL-3.0, but it is a service run against the repositories, not code shipped in the
    products (E25).
  - Its `git-submodules` manager is opt-in beta (E21).
  - A custom regex manager can read a pin file (E22), with the `github-tags` datasource
    (E23). Reading a private Oxygen's tags needs the app installed on Oxygen too, or a PAT
    (E51).
  - Its `nuget` manager ignores `packages.config` (E26).
  - Regenerating files after a bump needs post-upgrade commands. They are "blocked by
    default" and gated by a global-only allow-list (E55); whether the hosted app permits
    any was not checked (unverified).
  - Installing a third-party app with write access to private repositories is a trust
    decision for the owner.
- **Verdict.** Pull bots suit the submodule and package options. For the recommended
  option (1.4b), only the push bot changes the pin and regenerates the files in the same
  pull request.

### 2.3 Rails that apply to every option

- **Update pull requests merge only by the owner.** Renovate's `automerge` ("Whether to
  automerge branches/PRs automatically, without human intervention",
  https://docs.renovatebot.com/configuration-options/) stays off, as does any equivalent.
- **One major version at a time.** A consumer two major versions behind gets one pull
  request per major, so each breaking step is reviewed alone. This is a proposal.
- **A consumer can say "not now".** Closing the pull request skips that version. The next
  release opens a fresh pull request that carries every change since the consumer's pin,
  because the body is computed from the pin and not from the last release. This is a
  proposal.
- **The credential is checked before it is used.** If the secret is missing, the job stops
  and explains which secret to create, as ScrapeX does
  (ScrapeX/.github/workflows/publish-docs.yml:211-217).

## 3. Versioning, deprecation, changelog

### 3.1 Oxygen's public API

SemVer requires a declared public API (E19). For Oxygen it is proposed as five things:

1. token paths and their types;
2. theme ids and system ids;
3. the names generated on each platform (CSS custom-property names, C# member names);
4. the schema of a consumer's declaration (which outputs it wants, and where);
5. the command line of the fetch, sync and check tool.

| bump | when (proposal, following E19) | examples |
|---|---|---|
| PATCH | output stays compatible and the change restores the cited source or fixes tooling | a hex mistyped against the pin; a source citation corrected; a generator fix with byte-identical output |
| MINOR | something is added, or a value is deliberately changed within the same role, or something is deprecated ("MUST be incremented if any public API functionality is marked as deprecated", E19) | a new token, theme, system or pattern; a re-pin that moves a colour; `$deprecated` added |
| MAJOR | something consumers name disappears or changes meaning | a token, theme or system id removed or renamed; a token's type changed; the generated-name scheme or declaration schema changed |

**Starting number.** `0.y.z` is "for initial development. Anything MAY change at any time"
(E19). Proposal: stay on `0.y.z` while Xadd-in is the only consumer, and release `1.0.0` when
a second consumer pins Oxygen. That is the owner's decision.

### 3.2 Tags and pins

- Tags are `vMAJOR.MINOR.PATCH`, cut by a workflow only after CI passes, from a version
  ledger. That is the model ScrapeX already runs (L12, L13).
- Each consumer pins both the tag and the SHA (L2).
- GitHub's immutable releases would stop a tag from moving (E48). Whether they are
  available for a private repository on the owner's plan is unverified, so the SHA in the
  pin remains the guarantee.

### 3.3 Deprecating a token (four steps, no surprise)

1. **Source.** The token gets
   `"$deprecated": "Use color.bg.surface.200; removal in 2.0.0"`. The DTCG format allows a
   string that explains the deprecation (E38). The proposal fills it with the replacement
   and the removal version. That format is a stable Community Group report, not a W3C
   Standard (E38, E39). Whether Oxygen adopts it is weighed in `facts-standards.md`; the
   four steps hold with any format that carries a deprecation note.
2. **Generated outputs carry it.**
   - C# gets `[Obsolete("Use ...; removal in 2.0.0")]`, which compiles to warning CS0618
     at every use (E53). This works on .NET Framework 4.8.
   - CSS keeps the variable, aliased to its replacement, with a comment. CSS has no
     deprecation mechanism of its own: unverified (general knowledge).
   - The check tool lists each use of a deprecated name in the consumer's sources as a
     warning (proposal).
3. **Changelog.** The token is listed under "Deprecated" (E20). It is removed only after
   "at least one minor release that contains the deprecation" (E19).
4. **Removal in the next major.** The C# member disappears, so the compiler forces the
   migration. The CSS variable is deleted.

### 3.4 Deprecating a theme or a whole system

This is the part that makes "switch to a different system" safe to change.

- The theme or system manifest gets `status: deprecated`, a `replacement` and a `removal`
  version (proposal).
- A product keeps loading a deprecated theme for users who already chose it, and hides it
  from new choices.
- When the theme is removed, the product falls back to the default theme, says so, and
  offers a one-click switch. That is the owner's rule that "every card that reports a
  problem carries the one control that fixes it" (memory/automate-the-obvious.md:13).
- How a running product swaps themes is covered in `facts-runtime.md`. Distribution's job
  is only to make sure a deprecation reaches every product one minor version before the
  removal.
- Adding a whole new system (for example a second design system beside Supabase) is a
  MINOR release. It reaches every consumer in its update pull request. Whether a product
  offers the new system in its picker is one line in that product's own declaration, so
  adding or removing a system is a change of data, not of code (proposal).
- The DTCG Resolver Module already describes tokens "in multiple contexts" through sets and
  modifiers (E40). If Oxygen adopts it, which `facts-standards.md` weighs, a system or
  theme is one more context in data, and distribution carries it like any other file.

### 3.5 A changelog every consumer can read

- **One `CHANGELOG.md` in Oxygen**, with Keep a Changelog's sections (Added, Changed,
  Deprecated, Removed, Fixed, Security) and "an Unreleased section at the top" (E20).
  - It is either generated from a ledger, as ScrapeX generates its own and fails the build
    when the two disagree (L13), or curated in each pull request.
  - It is never both: one source of truth.
- **The GitHub release body** is GitHub's generated notes, grouped by label (E42), plus that
  release's changelog section.
- **A machine-readable diff per release.** A file listing the token paths added, changed,
  deprecated and removed, generated by diffing the token files between two tags. "Changelogs
  are for humans, not machines" (E20), so this file is separate, generated, and never
  hand-written. The update bot reads it to tell each consumer which of *its* tokens
  changed (proposal).
- **How consumers read it.**
  - The update pull request quotes the changelog range.
  - A session in a project reads `CHANGELOG.md` in the fetched cache at its pin.
  - The product's own release record names the Oxygen version each release carried, so a
    user-visible change can be traced to the design change behind it (proposal). It goes
    where that product keeps its record. ScrapeX's `CHANGELOG.md` is generated from its
    version ledger and must not be hand-edited (ScrapeX/CHANGELOG.md:3-5), so there the
    line belongs in the ledger. Xadd-in keeps `RELEASE_NOTES.md` (seen in its root, not
    read).

## 4. The contribution loop from project work

The owner's rule: Oxygen grows from projects and never on its own
(memory/oxygen-design-hub.md:13). The loop below mirrors mbi-skills' "record, then steward"
model (L16). It differs in one deliberate way: the session that meets a need **makes the
Oxygen change itself, in the same piece of work**. mbi-skills' recording sessions, by
contrast, never edit a shared skill (mbi-skills/.claude/worktrees/feedback-loop/skills/skill-feedback/SKILL.md:69-72).
The difference is safe here because nothing in Oxygen is live until the owner merges and a
consumer re-pins. A shared skill, by contrast, is live the moment a file changes behind the
junction (mbi-skills/README.md:23-26).

### 4.1 The loop, step by step (proposal)

1. **Look first.** A project session needing a token, pattern or reference searches Oxygen
   at the project's pin, in the fetched cache (L1, L3). A local copy at another version
   does not count.
2. **Meet the need, native first.**
   - Native control plus Oxygen's tokens (memory/design-system-native-first.md:11, :15).
   - If Oxygen has no reference, search Supabase at its pin, then the best open-source
     reference for the gap. Record the source, the licence as read from that source
     (never guessed), and the reason it was chosen (memory/xaddin-design-system-supabase.md:13).
3. **Record it in Oxygen, in the same piece of work.**
   - In the local Oxygen clone, open a worktree branch named for the project and the need,
     exactly as skill-steward changes a skill
     (…/feedback-loop/.claude/skills/skill-steward/SKILL.md:109-111).
   - Add the token, pattern or reference with its source, its tests, and an "Unreleased"
     changelog line.
   - Open an Oxygen pull request from its template (E44), labelled `from-project`, naming
     the project pull request that needs it.
4. **The project waits on a released Oxygen, not on a branch.**
   - While both pull requests are in review, the project may pin the Oxygen pull request's
     head commit. The pin accepts any full SHA (L2).
   - A check in the project's CI refuses to pass while the pinned SHA is not an Oxygen
     release tag. No product ships an unreleased Oxygen (proposal).
5. **The owner reviews and merges the Oxygen pull request** (4.2). The release workflow
   tags it, and the push bot (2.1) opens pull requests in every consumer. In the
   originating project, that pull request only moves the pin from the branch SHA to the
   tag.
6. **When the session cannot do it now**, for example because the owner must decide first:
   - It records an `oxygen-feedback` issue on Oxygen, the way `skill-feedback` does: search
     first, comment on an existing issue (reopening it if closed), write to a local inbox
     when GitHub is unreachable, and tell the owner in one line
     (…/skill-feedback/SKILL.md:34-65).
   - Then it carries on with its task.
   - Because Oxygen has no roadmap of its own, that queue is drained by the next project
     session that meets the same need, and by a triage the owner starts when he wants one.
     The triage reuses skill-steward's "triage table to the owner before writing anything"
     (…/skill-steward/SKILL.md:104-105).
7. **The method lives in mbi-skills; the facts live in Oxygen; each project keeps a
   profile.**
   - "How to contribute to Oxygen" is a method, so it belongs in a shared skill: in the
     design skill, or a small skill of its own.
   - Each project keeps only a profile naming its pin file, its generated outputs and its
     platform. This follows the owner's decision of 2026-11-28 (memory/all-skills-in-mbi-skills.md:11)
     and the hub's split: mbi-skills holds methods, Oxygen holds references
     (memory/oxygen-design-hub.md:21).
   - Xadd-in ignores `.claude/` in git, so its profile needs an exception line (L15).
8. **A new project starts wired.** A template repository can give a new project the pin
   file, the CI check and the profile from its first commit (E47). Its history is
   unrelated to the template (E47), so the template carries only the wiring. Oxygen's
   content still arrives through the pin (proposal).

### 4.2 What the owner reviews (an Oxygen pull-request template, proposal)

| field | the question it answers |
|---|---|
| Need | which project and pull request needed it, and what was missing in Oxygen |
| Native-first translation | which native control on each platform, and which tokens make it look right |
| Source | `repo/path@sha:line` or an official URL, for every value and rule |
| Licence and reason | the licence as written by the source, and why this source and not another (gap rule) |
| Portability | "would it read the same in any project?" (mbi-skills/README.md:48), with project facts left in the project |
| Version impact | patch, minor or major, with the reason; a deprecation names its replacement and its removal version |
| Consumer impact | per registered consumer, what its generated files would change, posted by CI |
| Tests | schema, generator snapshots, and contrast for every theme (see `facts-standards.md`, `facts-runtime.md`) |

**On a personal account, the review rule is a process, not a lock.**

- Code owners are requested automatically for review (E45). But code owners and required
  reviewers on private repositories are GitHub Pro features (E46), and the owner's plan was
  not checked.
- Even with them, the owner's own pull requests, opened by sessions under his account,
  could not require his own review.
- A GitHub App identity for the bot (2.1) at least keeps the automatic pull requests
  visibly separate from human ones.

### 4.3 Guards in Oxygen's CI (proposal, after mbi-skills' guards)

- Every token, pattern and theme has a source field. None means red.
- The licence field is present, and its value is one the owner approved.
- No project name and no project path in Oxygen's portable files. mbi-skills refuses
  `file:line` in skills for the same reason (mbi-skills/README.md:41-44, :57-61).
- A change to the token files without an "Unreleased" changelog change is red.
- Every registered consumer's outputs generate and pass their snapshot.
- A guard that nothing can fail is not a guard, so each guard is proved by breaking it on
  purpose, as `tools/break_guards.py` does in mbi-skills
  (…/skill-steward/SKILL.md:121-123).

### 4.4 Before and after

**Before (today).**

- ScrapeX derives Supabase's colours from its own pin into `design/tokens.css` (L5).
- Xadd-in would copy the same values into C# by hand: it has no pin and never names
  Supabase (out/design-reference-drafts/MBI-SKILLS-LINKAGE.md:425).
- Suppose the Xadd-in session finds that a warning colour is wrong. The fix lands in
  Xadd-in only. ScrapeX keeps the old value, and one question has two answers.

**After.**

1. The Xadd-in session fixes the value in Oxygen, citing the line at Supabase's pin, and
   pins Xadd-in to its Oxygen branch while both pull requests are open.
2. The owner merges the Oxygen pull request, and the workflow releases `v0.3.1`.
3. The bot opens "Oxygen v0.3.1" in Xadd-in (re-pinning to the tag) and in ScrapeX (with
   the regenerated `tokens.css` and the changelog line).
4. Both CIs run their contrast and snapshot tests, and the owner merges each.

One fix reaches every product, with one review per product. The next project starts from
the corrected value instead of from zero.

## 5. Options compared and recommendation

Effort, risk, impact and maintenance are judgements built from the facts above. They are
labelled S, M or L and Low, Medium or High, with no measured hours.

| option | effort | risk | impact | maintenance | builds offline | public ScrapeX builds | sessions get the whole reference at the pin | automatic updates |
|---|---|---|---|---|---|---|---|---|
| 1.1 submodule | M: a submodule per consumer, every checkout changed, the credential in two secret stores (E7, E28) | Medium-High: empty folder, detached HEAD, unpushed pointer (E2, E4) | High | Medium | after the first clone | **no** (L20) | yes | Dependabot or Renovate (beta) (E21, E27) |
| 1.2 subtree | S | High: a second writer, silent drift | Low | Medium-High: manual pulls and conflicts | yes | yes, by making the content public | yes, but as editable copies | none found |
| 1.3 packages | L: a packaging lane per platform, a Windows lane for `lib/net48`, feed credentials in three places (E13, E17, E18) | Medium: classic PAT on disk, quota block (E13, E41) | Medium: builds only | Medium-High | from the package caches (E49, E50) | **no**, as the feed is private | **no** | Dependabot (E27); Renovate cannot read `packages.config` (E26) |
| 1.4 pinned fetch at build | S-M: generalise ScrapeX's tool (L1-L5) | Medium: every build needs network and credential | High | Low-Medium | once cached (L3) | **no** | yes, in the cache | push bot (2.1) or Renovate regex (E22) |
| **1.4b pinned fetch, committed generated files, drift check** | M: the tool, the generator, the check, the bot | **Low**: builds offline, one writer enforced (L6) | **High** | **Low** | **yes** | **yes**, since generated values are already public there (L5, L20) | yes, in the cache | **push bot (2.1)** |
| 1.5 junction | S | High: silent loss (L8), accidental commits (L18), no reproducibility | Low: one machine | High | locally | no | locally only | none: there is no pin |

### 5.1 Recommendation

**1.4b, with the push bot of 2.1, the versioning of section 3 and the loop of section 4.**

1. **Pin.** Each consumer keeps one small pin file holding Oxygen's tag and full SHA. The
   files Oxygen generates for it are committed and stamped with that version.
2. **Build.** No build reads the network. CI's check job fetches Oxygen at the pin,
   regenerates, and fails on any difference: ScrapeX's `--check` (L6), across repositories.
3. **Tooling has one home.** The fetch, generate and check tool lives in Oxygen. Each
   consumer carries only a small bootstrap that fetches Oxygen at its pin, generalised from
   `ScrapeX/tools/checkout_supabase_pin.py` (L1-L4). The check also compares that bootstrap
   with Oxygen's copy at the pin, so even the bootstrap has one source.
4. **Credentials: two identities, so a leak in one consumer cannot write to another.**
   - **A reader.** A private app installed on Oxygen only, with Contents: read (E32). Its
     key sits in each consumer's secrets, so every consumer's check job can fetch Oxygen.
   - **A writer.** The release bot: a second private app, with Contents: write and Pull
     requests: write on the consumers (E12). Its key lives only in Oxygen's secrets. Its
     tokens last at most an hour and are revoked when the job ends (E30, E31).
   - **Why two apps and not one.**
     - With a single app holding write access, every consumer that holds its key could
       mint tokens that write to every other consumer. A token cannot exceed the
       installation's repositories or the app's permissions (E30), so splitting the apps
       is what keeps each key's reach small.
     - Requesting narrower tokens from one app is the alternative, but whether the token
       action exposes a permission subset was not checked (unverified).
   - **A first step.** A fine-grained PAT limited to Oxygen with Contents: read, stored in
     each consumer (E33), is acceptable, and the owner already runs that pattern (L11).
5. **Updates.** Each Oxygen release opens one pull request per consumer, with the pin moved,
   the files regenerated, the changelog range, and the consumer-specific token diff. That
   consumer's CI runs on it, and the owner merges.
6. **Growth.** A project session that meets a need adds it to Oxygen in the same work
   (4.1). The project cannot merge on an unreleased Oxygen commit.

**Why not the others.**

- **Submodule.** It would fail ScrapeX's public clones. It adds the detached-HEAD and
  empty-folder traps to every session, and gives nothing the cache of 1.4b does not.
- **Subtree and junction.** Both break "one source of truth": a second writer, or no pin at
  all.
- **Packages.** They answer a later question, how to share compiled code, at the cost of a
  classic PAT and one lane per platform. Revisit them when two products need the same
  compiled assembly.

**Phasing (proposal).**

| phase | when | what |
|---|---|---|
| 0 | Oxygen's first consumer, Xadd-in (memory/oxygen-design-hub.md:16) | Oxygen with tokens, generator and check; Xadd-in with a pin file, generated files and the CI check (fine-grained PAT allowed). No bot yet: the session that changes Oxygen re-pins Xadd-in in the same work |
| 1 | the second consumer, ScrapeX | ScrapeX's `tokens.css` becomes a generated output. The owner's earlier palette rulings R-74 and R-85 come back to him first (memory/oxygen-design-hub.md:15). The GitHub App and the push bot arrive, and `v1.0.0` is cut |
| 2 | when compiled code must be shared | a NuGet package in `lib/net48` for the shared WinForms layer (E17, E18), on the same version line |

### 5.2 Before and after: adding or removing a whole look

- **Before.** A new look means hand edits in each product. A removed look leaves dead
  values behind in some products. Nothing tells a product that its copy is stale.
- **After.**
  - A new system or theme is a MINOR Oxygen release (3.1). It reaches every product as one
    pull request with the generated files.
  - A product turns it on with one line in its declaration (3.4).
  - Removing a look is a deprecation in one minor release, then a MAJOR. Each product sees
    the warning first (E19, E38, E53), and users still on that look fall back with a
    message and a one-click switch (3.4).

## 6. Open questions for the owner

1. **Your GitHub plan.** Protected branches, code owners and required reviewers on private
   repositories come with GitHub Pro (E46). Whether immutable releases cover a private
   repository on your plan is unverified (E48). Both change how much of 4.2 GitHub can
   enforce, as opposed to process alone.
2. **App or token.** For the bot and for CI reads: a private GitHub App (recommended, E30-E32),
   or a fine-grained PAT like `PUBLIC_SITE_TOKEN` and `DELIVERY_REPO_TOKEN` (L11)?
3. **Starting version.** Stay on `0.y.z` until a second product pins Oxygen, or cut `1.0.0`
   with Xadd-in (E19)?
4. **What may become public through ScrapeX.** ScrapeX is public (L20), so any Oxygen output
   committed there is public. Generated values only, or also patterns and their notes?
5. **Unreleased pins.** May a product ever merge while pinned to an unreleased Oxygen commit?
   The recommendation is never (4.1, step 4).
6. **Where the Oxygen clone lives.** Beside mbi-skills at `C:/Users/Muham/Desktop/mbi/Oxygen`?
   And may every project session open worktrees in it, as the skills session does in
   mbi-skills (L16)?
7. **One changelog source.** Generated from a ledger, as ScrapeX does (L13), or written in
   each Oxygen pull request?
8. **A pull bot at all.** Only relevant if you prefer one to the push bot. Renovate's hosted
   app is free for private repositories (E24) but is a third-party app with write access to
   them.
9. **Earlier palette rulings.** R-74 and R-85 must come back to you before ScrapeX's tokens
   become Oxygen output (memory/oxygen-design-hub.md:15).
10. **New looks without a product release.** Should a new theme ever reach users without a
    product release, as Xadd-in's data assets already do through mbiX-hub (L17)? That is a
    run-time channel, separate from this build-time one, and belongs to the run-time
    decision in `facts-runtime.md`.

### Not verified in this run (each is marked where it is used)

- How Dependabot picks a submodule's target commit (E27).
- Whether the hosted Renovate app allows post-upgrade commands (E55).
- Whether Dependabot reads `packages.config` (1.3).
- Immutable releases on private repositories (E48).
- Whether a personal account can hold Actions secrets for all its repositories at once
  (1.6).
- Per-worktree submodule behaviour (1.1).
- Whether the private-repository sharing grant (E35) could serve data fetches (1.4).

## Sources

External facts, each read from the official page named in this run (2026-11-30). Quotes are
short extracts; "paraphrase" marks a fact restated closely from the page.

| id | fact | source |
|---|---|---|
| E1 | A submodule is recorded in the superproject as one commit: "Git sees it as a particular commit from that repository" (mode `160000`). | https://git-scm.com/book/en/v2/Git-Tools-Submodules |
| E2 | A plain clone leaves submodule directories empty; `git clone --recurse-submodules` or `git submodule update --init` fills them. | https://git-scm.com/book/en/v2/Git-Tools-Submodules |
| E3 | `git submodule update --remote` fetches the newest upstream; "If you commit at this point then you will lock the submodule into having the new code". | https://git-scm.com/book/en/v2/Git-Tools-Submodules |
| E4 | Pitfalls named by Pro Git: detached HEAD ("those changes will quite possibly be lost"), pushing the superproject without the submodule commit, `git pull` fetching but not updating submodules, and branch switches ("always `git checkout --recurse-submodules`"). | https://git-scm.com/book/en/v2/Git-Tools-Submodules |
| E5 | Default `update` checks out "the commit recorded in the superproject ... on a detached `HEAD`"; `--remote` uses the remote-tracking branch, set by `submodule.<name>.branch`; a `.gitmodules` URL beginning `./` or `../` is resolved against the superproject's default remote. | https://git-scm.com/docs/git-submodule |
| E6 | Subtrees "do not need any special constructions" (unlike submodules); `--squash` produces "only a single commit" instead of the whole history; `pull` "fetches the given ref from the specified remote repository"; `push` sends changes back. | https://raw.githubusercontent.com/git/git/master/contrib/subtree/git-subtree.adoc |
| E7 | `actions/checkout`: `token` defaults to `${{ github.token }}`; "`${{ github.token }}` is scoped to the current repository, so if you want to checkout a different repository that is private you will need to provide your own" PAT; `ssh-key` is the alternative; `submodules: true` or `recursive`; `persist-credentials` defaults to true and the post-job step removes the credential. | https://github.com/actions/checkout/blob/main/README.md |
| E8 | "events triggered by the `GITHUB_TOKEN` will not create a new workflow run", except "`workflow_dispatch` and `repository_dispatch` events always create workflow runs"; the token's permissions "are limited to the repository that contains your workflow"; it expires when the job finishes. | https://docs.github.com/en/actions/concepts/security/github_token |
| E9 | To trigger workflows from a workflow, "you can use a GitHub App installation access token or a personal access token instead of `GITHUB_TOKEN`". | https://docs.github.com/en/actions/how-tos/write-workflows/choose-when-workflows-run/trigger-a-workflow |
| E10 | `repository_dispatch` "will only trigger a workflow run if the workflow file exists on the default branch"; `types` filters on `event_type`; payload is in `github.event.client_payload`. | https://docs.github.com/en/actions/reference/workflows-and-actions/events-that-trigger-workflows |
| E11 | `POST /repos/{owner}/{repo}/dispatches`: client payload at most 10 top-level properties and under 64KB; classic tokens need the `repo` scope. | https://docs.github.com/en/rest/repos/repos#create-a-repository-dispatch-event |
| E12 | Fine-grained token permissions: `POST /repos/{owner}/{repo}/dispatches` needs **Contents: write**; `POST /repos/{owner}/{repo}/pulls` needs **Pull requests: write**. | https://docs.github.com/en/rest/authentication/permissions-required-for-fine-grained-personal-access-tokens |
| E13 | "GitHub Packages only supports authentication using a personal access token (classic)." Inside Actions: `GITHUB_TOKEN` publishes packages for the workflow's repository; installing needs a classic PAT with `read:packages` unless the repository has been granted access. The NuGet registry "supports granular permissions"; its docs install with `PackageReference` and do not mention `packages.config`. | https://docs.github.com/en/packages/working-with-a-github-packages-registry/working-with-the-nuget-registry ; https://docs.github.com/en/packages/learn-github-packages/introduction-to-github-packages |
| E14 | Registries with granular permissions: Container, npm, NuGet, RubyGems. For a personal-account package, "Under 'Manage Actions access', click Add repository"; "Granting a repository access here also allows Dependabot to pull from this package automatically"; a package linked to a repository inherits its access permissions (not its visibility). | https://docs.github.com/en/packages/learn-github-packages/about-permissions-for-github-packages ; https://docs.github.com/en/packages/learn-github-packages/configuring-a-packages-access-control-and-visibility |
| E15 | npm on GitHub Packages: "GitHub Packages only supports scoped npm packages"; `.npmrc` takes `@NAMESPACE:registry=https://npm.pkg.github.com` and `//npm.pkg.github.com/:_authToken=TOKEN`; "`GITHUB_TOKEN` can be used if the repository is granted read access to the package". | https://docs.github.com/en/packages/working-with-a-github-packages-registry/working-with-the-npm-registry |
| E16 | GitHub Packages is free for public packages; for private packages "each account on GitHub receives an amount of free storage and data transfer", set by plan. | https://docs.github.com/en/packages/learn-github-packages/introduction-to-github-packages |
| E17 | NuGet for `packages.config`: "Use `.nuspec` with `nuget.exe pack` for non-SDK-style projects that use `packages.config`"; content for `packages.config` goes in the `content` folder via `<files>`, while PackageReference ignores it and uses `<contentFiles>`; "a package ideally specifies the content files in both elements". | https://learn.microsoft.com/en-us/nuget/reference/nuspec |
| E18 | NuGet folder conventions: `lib/<tfm>` assemblies "are added as references"; `content` is "copied to the project root"; `build` `.props`/`.targets` "are automatically inserted into the project". | https://learn.microsoft.com/en-us/nuget/create-packages/creating-a-package |
| E19 | SemVer: MAJOR for incompatible changes, MINOR for backward-compatible additions, PATCH for backward-compatible fixes; MINOR "MUST be incremented if any public API functionality is marked as deprecated"; "Major version zero (0.y.z) is for initial development"; software "MUST declare a public API"; FAQ (paraphrase): document the deprecation and ship it in a minor release, with "at least one minor release that contains the deprecation" before a major removes it. | https://semver.org/ |
| E20 | Keep a Changelog 1.1.0 types: Added, Changed, "Deprecated" for soon-to-be removed features, Removed, Fixed, Security; "Keep an Unreleased section at the top"; "Changelogs are for humans, not machines." | https://keepachangelog.com/en/1.1.0/ |
| E21 | Renovate's `git-submodules` manager is off by default (`"enabled": false`): "Git Submodules functionality is currently in beta testing, so you must opt-in to test it". It updates "to the latest Git branch or tag which satisfies your versioning scheme" (default versioning `git`, datasource `git-refs`); it matches `.gitmodules`; the `hostRules` token for `api.github.com` "is added as the default authentication for `github.com`". | https://docs.renovatebot.com/modules/manager/git-submodules/ |
| E22 | Renovate custom regex managers find dependencies "not detected by its other built-in package managers": a named `currentValue` or `currentDigest`, a `depName`/`packageName`, and a `datasource` (or `datasourceTemplate`); configured under `customManagers` with `customType: regex`, `managerFilePatterns`, `matchStrings`; default versioning `semver-coerced`. | https://docs.renovatebot.com/modules/manager/regex/ |
| E23 | Renovate's `github-tags` datasource looks up Git tags of `owner/repo` on GitHub. | https://docs.renovatebot.com/modules/datasource/github-tags/ |
| E24 | Mend Renovate Community Cloud (the hosted GitHub app): "A generous free tier, available for all across an unlimited number of public and private repositories"; jobs for active repositories every 4 hours on the free tier. | https://docs.renovatebot.com/mend-hosted/overview/ |
| E25 | Renovate's licence is AGPL-3.0 ("License: AGPL-3.0-only" badge). Using the hosted app or running the CLI does not ship Renovate inside the owner's products. | https://github.com/renovatebot/renovate |
| E26 | Renovate's `nuget` manager "supports these SDK-style files and formats" (.csproj, .props, .targets, global.json, dotnet-tools.json...) and says .NET Framework projects must move to SDK style; `packages.config` is not listed. | https://docs.renovatebot.com/modules/manager/nuget/ |
| E27 | Dependabot ecosystems: `gitsubmodule` — version updates supported, security updates not supported, private repositories and private registries supported; `nuget` and `npm` — version and security updates, private repositories and registries supported. How Dependabot chooses the submodule's target commit is not stated on the page (unverified). | https://docs.github.com/en/code-security/dependabot/ecosystems-supported-by-dependabot/supported-ecosystems-and-repositories |
| E28 | Dependabot private registries: a `git` registry (`url: https://github.com`, `username: x-access-token`, password from a secret); `nuget-feed` "supports username and password, or token"; `npm-registry` example for `https://npm.pkg.github.com`; for GitHub Packages "Dependabot can authenticate automatically using its `GITHUB_TOKEN`" through the same "Manage Actions access" grants; "Dependabot secrets also include secrets that are used by GitHub Actions workflows triggered by Dependabot pull requests". | https://docs.github.com/en/code-security/dependabot/working-with-dependabot/configuring-access-to-private-registries-for-dependabot |
| E29 | In a workflow, "the GITHUB_TOKEN can only access resources within the workflow's repository"; for other repositories the docs point to a GitHub App with `actions/create-github-app-token` (`client-id`, `private-key`). | https://docs.github.com/en/apps/creating-github-apps/authenticating-with-a-github-app/making-authenticated-api-requests-with-a-github-app-in-a-github-actions-workflow |
| E30 | "The installation access token will expire after 1 hour"; it cannot reach repositories or permissions the installation was not granted. | https://docs.github.com/en/apps/creating-github-apps/authenticating-with-a-github-app/generating-an-installation-access-token-for-a-github-app |
| E31 | `actions/create-github-app-token`: `owner` defaults to the current repository owner; `repositories` is a list to grant; "If `owner` and `repositories` are empty, access will be scoped to only the current repository"; the token is revoked in the post step unless `skip-token-revoke`. | https://raw.githubusercontent.com/actions/create-github-app-token/main/README.md |
| E32 | "If you set your GitHub App registration to private, it can only be installed on the account that owns the app." | https://docs.github.com/en/apps/creating-github-apps/setting-up-a-github-app/making-a-github-app-public-or-private |
| E33 | Fine-grained PATs: recommended over classic; "Each token is limited to access resources owned by a single user or organization" and can be limited to specific repositories; listed gap: "Using fine-grained personal access token to access Packages"; "Infinite lifetimes are allowed" unless a policy blocks them, with expiry "highly" recommended. | https://docs.github.com/en/authentication/keeping-your-account-and-data-secure/managing-your-personal-access-tokens |
| E34 | Deploy keys: "an SSH key that grants access to a single repository", read-only by default; "Deploy keys are credentials that don't have an expiry date"; usually no passphrase; "You can't reuse a deploy key for multiple repositories". | https://docs.github.com/en/authentication/connecting-to-github-with-ssh/managing-deploy-keys |
| E35 | A private repository can share its actions and reusable workflows with the owner's other private repositories (Settings > Actions > General > Access, "Accessible from repositories owned by 'USERNAME' user"); GitHub then passes the runner a scoped installation token with read access that expires after one hour (paraphrase of the page's warning). | https://docs.github.com/en/actions/how-tos/reuse-automations/share-across-private-repositories |
| E36 | `mklink /j` "Creates a Directory Junction"; `/d` a directory symbolic link. | https://learn.microsoft.com/en-us/windows-server/administration/windows-commands/mklink |
| E37 | npm git dependencies: "If `#<commit-ish>` is provided, it will be used to clone exactly that commit"; with `#semver:<range>` "npm will look for any tags or refs matching that range in the remote repository"; `github:<name>/<repo>[#<commit-ish>]` shorthand. In `package-lock.json`, a git dependency's `resolved` "will be the full git url with commit sha", so installs reproduce "identical trees". | https://docs.npmjs.com/cli/v10/commands/npm-install ; https://docs.npmjs.com/cli/v10/configuring-npm/package-lock-json |
| E38 | Design Tokens Format Module 2025.10 is a "Final Community Group Report" that "is not a W3C Standard nor is it on the W3C Standards Track". It defines `$deprecated`: `true` (deprecated), a string ("deprecated AND this is an explanation"), or `false` (overrides a group default); `$description`; `$extensions` for tool-specific data. | https://www.w3.org/community/reports/design-tokens/CG-FINAL-format-20251028/ ; draft copy: https://www.designtokens.org/tr/drafts/format/ |
| E39 | The DTCG announced "the first stable version of the Design Tokens Specification (2025.10)" on 2025-10-28, listing "Theming and multi-brand support" (light/dark, accessibility variants, brand themes "without file duplication"). FAQ: "The core format is stable for production use", "The spec is in active development", "not on the W3C Standards Track". | https://www.w3.org/community/design-tokens/2025/10/28/design-tokens-specification-reaches-first-stable-version/ ; https://www.designtokens.org/faq/ |
| E40 | The Resolver Module 2025.10 "describes a method to work with design tokens in multiple contexts (such as "light mode" and "dark mode" color themes)": a set is a collection of tokens; a modifier "allows for conditional inclusion via the contexts map". Also a Final Community Group Report, not a W3C Standard. | https://www.w3.org/community/reports/design-tokens/CG-FINAL-resolver-20251028/ |
| E41 | GitHub Packages billing: GitHub Free gets 500MB storage and 1GB data transfer per month for private packages; transfer by a workflow that logs in with `GITHUB_TOKEN` "does not count against the usage for the hosting repository"; per the page, downloads with a PAT are free from GitHub-hosted runners but counted from self-hosted runners (paraphrase); "If your account does not have a valid payment method on file, usage is blocked once you use up your quota." | https://docs.github.com/en/billing/concepts/product-billing/github-packages |
| E42 | Generated release notes "include a list of merged pull requests, a list of contributors to the release, and a link to a full changelog"; `.github/release.yml` groups them by label (`changelog.categories[*].labels`, `changelog.exclude.labels`, `*` as catch-all). | https://docs.github.com/en/repositories/releasing-projects-on-github/automatically-generated-release-notes |
| E43 | `gh pr create`: `-R/--repo` "Select another repository", `-H/--head`, `-B/--base`, `-t/--title`, `-F/--body-file`, `-l/--label`, `-d/--draft`. | https://cli.github.com/manual/gh_pr_create |
| E44 | A pull request template (`pull_request_template.md` in the root, `docs/` or `.github/`) is shown automatically: contributors "automatically see the template's contents in the pull request body". | https://docs.github.com/en/communities/using-templates-to-encourage-useful-issues-and-pull-requests/creating-a-pull-request-template-for-your-repository |
| E45 | "Code owners are automatically requested for review when someone opens a pull request that modifies code that they own"; `CODEOWNERS` lives in `.github/`, root or `docs/`; code owners need write permission. | https://docs.github.com/en/repositories/managing-your-repositorys-settings-and-features/customizing-your-repository/about-code-owners |
| E46 | GitHub plans: private repositories on GitHub Free get "a limited feature set"; GitHub Pro adds, in private repositories, "Protected branches", "Code owners" and "Required pull request reviewers". Which plan the owner has was not checked. | https://docs.github.com/en/get-started/learning-about-github/githubs-plans |
| E47 | A template repository lets a new repository start "with the same directory structure, branches, and files"; "Branches created from a template have unrelated histories". | https://docs.github.com/en/repositories/creating-and-managing-repositories/creating-a-template-repository |
| E48 | Immutable releases: "Release assets cannot be modified or deleted", "Git tags cannot be moved", a tag "cannot be deleted while the release exists", with a release attestation recording tag, commit SHA and assets. Whether this is available for private repositories on the owner's plan is not stated on the page (unverified). | https://docs.github.com/en/code-security/concepts/supply-chain-security/immutable-releases |
| E49 | NuGet first looks in the global-packages folder (`%userprofile%\.nuget\packages`), then local sources, then the http-cache, and only then the network; `packages.config` projects install into a separate solution `packages` folder. | https://learn.microsoft.com/en-us/nuget/consume-packages/managing-the-global-packages-and-cache-folders |
| E50 | npm `--offline`: "no network requests will be done during install"; `--prefer-offline`: cached data is used and only missing data is requested. | https://docs.npmjs.com/cli/v10/using-npm/config |
| E51 | Renovate private packages: the platform token lets Renovate "lookup dependencies located in alternative repositories on the same host"; for private presets "install Renovate into the preset repository so that it has credentials to access it"; Renovate provisions hostRules for `*.pkg.github.com` from the GitHub platform token; for `git-tags` lookups use "a Personal Access Token ... do not use an application token"; the hosted app no longer accepts encrypted secrets in the repository config. | https://docs.renovatebot.com/getting-started/private-packages/ |
| E52 | Dependabot reaches `*.pkg.github.com` and `ghcr.io` automatically when "a package has granted your repository **Read** access in the package settings"; those credentials are "used only as fallback authentication". | https://docs.github.com/en/code-security/concepts/supply-chain-security/automatic-dependabot-access-to-github-registries |
| E53 | `System.ObsoleteAttribute` "Marks program elements that are no longer in use"; the documented example compiles to warning CS0618 (message only) or error CS0619 (`IsError` true); the page's version list includes .NET Framework 4.8. | https://learn.microsoft.com/en-us/dotnet/api/system.obsoleteattribute |
| E54 | `git subtree` keeps its bookkeeping in commit messages: the script writes `git-subtree-dir:`, `git-subtree-mainline:` and `git-subtree-split:` lines and later finds them with `git log --grep` (git-subtree.sh:421, :567-569); its manual says it does "not force end-users of your repository to do anything special", "optionally including the subproject's entire history". | https://raw.githubusercontent.com/git/git/master/contrib/subtree/git-subtree.sh ; https://raw.githubusercontent.com/git/git/master/contrib/subtree/git-subtree.adoc |
| E55 | Renovate post-upgrade tasks (running a command after a bump, such as regenerating files) "are blocked by default for security reasons"; each command must match `allowedCommands`, "a global-only configuration option". Whether the hosted Mend app allows any command was not checked (unverified). | https://docs.renovatebot.com/configuration-options/ |
