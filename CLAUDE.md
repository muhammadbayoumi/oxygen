# Rules for a session working inside Oxygen

@AGENTS.md

Read `README.md` and `CONTRIBUTING.md` first. The plan is `drafts/oxygen-design/OXYGEN-BLUEPRINT.md`;
the owner's rulings on it are the `kind: ruling` files in `decisions/` from 0006 on, and where a
ruling and the blueprint disagree, the ruling wins. A ruling's `supersedes` and `status` say what
still holds.

## How work is done here

- Work in a worktree under `.claude/worktrees/`, on its own branch. Never commit to `main`.
- **Never merge, unless you are the merge session.** The owner named one session to merge Oxygen's
  pull requests (`decisions/0044`); every other session opens its pull request and stops there. A
  head is merged once CI has passed on it and someone who did not write it has read it and found
  nothing left to mend. The owner is asked first when the pull request changes how anything looks, or
  anything a product takes, which is what changes in `dist/` or in what `emit` writes from it or
  refuses. Each product has its own rule on who merges there.
- Write the failing test first, and watch it fail. Every new guard gets a case in
  `tools/break_guards.py`, so it is seen to fail too.
- Every pull request adds exactly one ledger entry, with `python -I tools/oxygen.py intent`. Never
  type a version, and never edit `CHANGELOG.md` or anything generated: run the tool.
- Run every tool as `python -I`. Commit as the identity git is configured with: check it with
  `git config user.email`, and never write it.

## What may be written here

- No product is named outside `consumers/registry.json`, `decisions/` and `drafts/`, but for the one
  address in `AGENTS.md` (`decisions/0043`). A product's
  fact belongs to that product; cite it pinned (`Name@<40-hex sha>:path:line`) when Oxygen needs it.
- No path from one machine, no secret, no BOM. Text is UTF-8 with LF.
- Every value names its source; every source names its licence as read and where it was read; every
  gap names its reason. Search an upstream at its pin, never from memory.
- Identifiers are generic words; another product's name appears only in a comment that cites it.

## What only the owner decides

Admitting a system, a palette or a hybrid; a mandate on a value; the class and threshold of a
contrast pair; re-pinning an upstream; creating a repository, a token or a secret. A session may
draft the `decisions/` file, quoting his words as he wrote them (in Arabic where he wrote Arabic),
for him to approve before it merges. Speak to him in Arabic; files, code and commits stay in English.
