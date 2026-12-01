## What happened (owner, 2026-11-29)

On the RateX tab the ribbon was reduced to one control in the group "mbiX add-in": `Setting Up mbiX... [□□□□□□□□□□] 0%`. The connection was weak. After a while the ribbon went back to its full shape **without the download finishing**, so the add-in looked ready but could not work.

The owner shared a screenshot of that state in the session that filed this; the log below covers the same sessions.

## What the owner asked for

1. **A Retry button in this state** when the connection is weak, instead of opening the add-in when it cannot work.
2. **A separate ribbon group for setting up**: shown during the first-time installation only, hidden afterwards, **instead of modifying an existing group**. Today the setup takes over `btnSyncIcons` inside `group2` "mbiX add-in" and hides that group's other controls (`mbiXaddin/mbiXRibbon.cs:327-333`, `:395`; `mbiXaddin/mbiXRibbon.Designer.cs:328`).

## Evidence — `%LOCALAPPDATA%\MBI\mbiXaddin\Logs\mbiXaddin_20261129.log`

Three first runs between 08:20 and 08:23. Every one ended with the 30 s backstop; none with a finished download.

The second session, in full:

| time | log line (abridged) | meaning |
|---|---|---|
| 08:20:47.571 | `[Ribbon] First run: 21 ribbon group(s) and 2 sibling control(s) hidden — only 'btnSyncIcons' remains … or after 30s regardless.` | reduced ribbon on screen |
| 08:20:47.653 | `[MetaOrch] No metadata in SQLite. Offline load failed.` | **no local data either** |
| 08:20:55.189 | `Connectivity state changed: Unknown → HttpOk (Online)` | online, but slow |
| 08:20:58.767 | `[IconSyncEngine] Version Check: Local[0.0] -> Remote[11Aug2026-a]`; 8 preload assets and 37 state icons queued | first download: at least 45 files on top of the controls' default icons |
| 08:20:58 – 08:21:02 | 8 `Downloading:` lines: four at 08:20:58, four more at 08:21:01–02 | after 08:21:02 **no further file starts** |
| 08:21:17.585 | `[Ribbon] Ribbon restored (23 item(s)) — backstop timer.` then `HandleIconStateTransition: no apply (Tracking intermediate state: Syncing)` | **full ribbon back while the icon lane is still `Syncing`** |
| 08:21:44.779 | `HTTP Request Final Failure [script.google.com/macros/s/…/exec] … all 2 address(es) unreachable within the 10s budget` | the connection gives out |
| 08:21:45.211 | `File Download Final Failure [docs.google.com/spreadsheets/d/e/…/pub …]` | |
| 08:21:45.226 | `[Bootstrapper] Cloud pipeline timed out — remaining lanes cancelled.` (pipeline 57 810 ms) | lanes cancelled; icon lane reset to `Idle` |
| 08:21:45.228 | `[Bootstrapper] Add-in is now fully operational.` | **not true: setup never finished** |

Sessions 1 (08:20:25) and 3 (08:22:58) logged `System is Offline. Running on locally cached data until the network returns.` On a first run there is no cached icon set (that is what makes it a first run) and, per 08:20:47.653, no cached metadata either; the backstop restored the full ribbon anyway (session 3: `Ribbon restored … backstop timer` at 08:23:28.682).

## Why (code at `b3a4b11`)

1. **The backstop reveals regardless of progress.** `BootPresentation.RevealBackstop = 30 s` (`mbiXaddin/Core/UI/BootPresentation.cs:38`); `ShouldReveal` returns true once it has elapsed, whatever the icon lane is doing (`:76-92`), and an independent UI timer does the same (`mbiXaddin/mbiXRibbon.cs:361-365`). On a slow first download, 30 s arrives mid-download.
2. **`Error` reveals too, on purpose**: "a user whose icons cannot download still needs the rest of the add-in" (`BootPresentation.cs:82-87`). On a first run that premise does not hold: there is no local icon set (`BootPresentation.cs:47`) and, in this log, no local metadata (`mbiXaddin/Infrastructure/Services/Sync/Metadata/MetadataOrchestrator.cs:221`).
3. **The pipeline timeout hides the failure.** `CloudSyncTimeoutMs = 50_000` (`mbiXaddin/Bootstrap/Bootstrapper.cs:39`) cancels the lanes, and `ResetStuckStates()` moves the icon lane from `Syncing` to `Idle` (`Bootstrapper.cs:519-531`, `:607`). Nothing publishes a failure, so nothing on screen says setup failed; the icon button then simply reads `Synchronize Icons`.
4. **"Fully operational" is logged after a cancelled first run** (`Bootstrapper.cs:695-699`): the timeout branch never makes `pipelineOk` false.
5. **The bar cannot tell slow from stuck.** It counts files finished out of the total (`mbiXaddin/Core/UI/RibbonButtonView.cs:741-759`), so a stalled file — like the batch started at 08:21:02, still open at the cancel 43 s later — freezes it, and an offline first run leaves it at 0% until the backstop.

## Proposed behaviour — for the owner's review, nothing decided

**A dedicated setup group** (its name to follow the naming rules of the Supabase-based design reference now in progress):
- Declared in the Ribbon Designer with `Visible = false`; shown only while a first run is setting up, with every other group hidden as today. Existing groups and `btnSyncIcons` are left alone, so the icon button goes back to being only the icon-lane button.
- Controls: a status line carrying the progress (`Setting Up mbiX... [■■□□□□□□□□] 20%`) and a **Retry setup** button, shown only when setup cannot finish.
- Images from Office's built-in set (`imageMso`) or embedded resources: on a first run the downloaded icon set does not exist yet.
- Hidden the moment setup succeeds, and never shown on later starts.

**When setup cannot finish** (no progress for N seconds, the pipeline timeout, `Error`, or `Offline`), the group switches to a failure state with Retry, and **the full ribbon stays hidden**. The words follow Supabase's copywriting rules at the pin the design reference uses: say what went wrong, then how to fix it; be specific; no blame or apology (`apps/design-system/content/docs/copywriting.mdx@86c813ec:64-87`); button text specific about its outcome (`:23-36`). A first proposal:

| element | text |
|---|---|
| status | `Setup didn't finish` |
| screen tip | `Connection too slow: no progress for 30 seconds. Check the connection, then select Retry setup.` |
| button | `Retry setup` |

**Also:** retry by itself on reconnect (the reconnect fan-out already re-runs icons, #15 §2), and log honestly (no "fully operational" after a cancelled first run).

## Decisions for the owner

| # | Question | Options (recommended first) |
|---|---|---|
| 1 | On failure, what can the user do? | **A. Retry only; the full ribbon stays hidden** (the owner's request). B. Retry, plus "Continue without setup", which opens the ribbon knowing parts of it will not work. |
| 2 | What does "setup finished" mean? | **A. The icons and the metadata the ribbon needs**: this log had neither. B. Icons only (today's rule, `BootPresentation.cs:47`). |
| 3 | When is a slow download a failure? | **A. No progress (files or bytes) for N seconds, under an overall ceiling.** B. A fixed timeout, as today. |

## What this replaces

- The first-run branch of `IconButtonView.From`, and `IconLabels.FirstRun` / `IconStates.FirstRun` (`mbiXaddin/Core/UI/RibbonButtonView.cs:669-697`, `:741-759`), and `IconCommand.BuildFirstRunTip` (`mbiXaddin/UI/Commands/IconCommand.cs:377`, `:451`).
- `HideSiblingsOfTheIconButton` and `BootPresentation.SiblingsToHide` (`mbiXRibbon.cs:395`, `BootPresentation.cs:112`): a dedicated group needs no surgery inside another group.
- The tests pinned to today's shape, re-pointed at the new group: `tests/Icon.Tests/StateIconCoverageTests.cs:31-36, 233-245`, `tests/Sync.Tests/FirstRunCaptionWiringGuardTests.cs:30-48`, `tests/UI.Tests/BootPresentationTests.cs:242-261`.

## Tests first — each fails on today's code

- During a first run the full ribbon is **not** revealed by the backstop, by `Error`, or by the pipeline timeout; only by success.
- A first run that cannot finish shows the setup group's failure state and Retry, while `btnSyncIcons` keeps its own icon-lane captions throughout.
- The setup group is hidden after success and stays hidden on the next start.
- A pipeline timeout during a first run publishes a failure for the icon lane (not `Idle`) and does not log "fully operational".
- A required add-in update still outranks the setup message (today's guard, `BootPresentationTests.cs:242-249`).
- Then break the fix on purpose and watch each test fail.

## Related

- #15 §1: this log is the first observed **icon-lane** case of a lane cancelled at the pipeline timeout. Lane C was still `Syncing` at 08:21:45 and went to `Idle` after the cancel, so the reset works; in a first run, though, `Idle` reads as "nothing happened", which is this issue.
- #13: startup timing of the icon prewarm.
- The Supabase-based design reference in progress: the setup group's words and states go through it before they are built.
