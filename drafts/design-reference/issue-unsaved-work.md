## What happens

When the add-in restarts Excel to finish an update while a never-saved new workbook is open, it asks: "You have new unsaved workbooks that will be lost if you continue. Would you like to save them before restarting?", with **Yes** and **No**. Only **Yes** stops the restart. **Enter, Escape and the X all continue it**, and the new workbooks are lost.

## Evidence (code at `b3a4b11`)

- `mbiXaddin/UI/Commands/UpdateCommand.cs:350-357`: `DialogHelper.ShowConfirm(..., "Unsaved Work Detected", MessageBoxButtons.YesNo)`, then `if (result == DialogResult.Yes) return;`. Every other result falls through to the restart, which resolves Excel's path and starts a new instance from `:359` on.
- `mbiXaddin/Infrastructure/UI/DialogHelper.cs:115-120`: `ShowConfirm` defaults to `MessageBoxDefaultButton.Button2`, which for `YesNo` is **No**. `ModernDialog` makes the default button its `AcceptButton` (`mbiXaddin/Infrastructure/UI/ModernDialog.cs:253-256`), so **Enter answers No**.
- `ModernDialog.cs:94-99`: Escape and the X set `DialogResult.Cancel` (`mbiXaddin/Infrastructure/UI/FluentDialog.cs:55`, `:330`), which is not Yes, so the restart continues.
- The wording adds to the risk: "Yes" saves nothing. It only stops, so the user can save by hand.

Found by the design-reference study (its decisions D20 and D21, and step 1 of its adoption order D47) and verified by reading the code. Not yet reproduced in Excel.

## Proposed fix (for review)

- **Safe by default**: the default button, Escape and the X all **stop** the restart.
- **Outcome labels instead of Yes / No**, following Supabase's copywriting rule that button text is specific about its outcome (`apps/design-system/content/docs/copywriting.mdx@86c813ec:23-36`): for example `Save first` (stops; the default) and `Restart and discard` (continues). Whether the add-in should instead save the workbooks itself before restarting is the owner's call.
- **Test first**, failing on today's code: while an unsaved new workbook is open, Enter, Escape and the X never restart Excel; only the explicit discard button does. Then break the fix on purpose and watch the test fail.
