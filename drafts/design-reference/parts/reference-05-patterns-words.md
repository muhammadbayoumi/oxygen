## 5. Patterns and states

Supabase at pin 86c813ec is the reference for every pattern below. This section maps each rule of Supabase's six ui-pattern pages (layout, modality, forms, empty states, tables, navigation) onto Xadd-in's three drawn surfaces: a task-pane view, a FluentDialog and the ribbon. It then walks the five flows an Excel add-in lives by, and the states of the first-run setup group the owner asked for in this run. Nothing here is decided. Every choice the evidence does not settle is a decision candidate in §5.14, and nothing is built before the owner approves.

**Conventions.** Classes as in §4: **S** Supabase covers it; **G** Supabase is silent and the named platform source covers it; **N** no source is chosen yet, so it is a decision candidate; **P** Windows or Office draws it, and the row says what Supabase still governs (the native boundary is Xadd-in/docs/design-system/MBIXADDIN_GLOBAL_MAPPING.md:324-343). A bare file name repeats the full path given earlier in the same section (§5 here, §6 below), and a bare `:line` under a Source line points into that Source file. **(dev)** marks a surface only a developer build shows: the Console group, home of Data Explorer, the ETL inspector and the log viewer, is hidden in the Release build (Xadd-in/mbiXaddin/mbiXRibbon.cs:116-125; Xadd-in/mbiXaddin/Infrastructure/Logging/LogSinks.cs:46-57). A Release user reaches the ribbon, the dialogs and one task pane, the required-update view (Xadd-in/mbiXaddin/Infrastructure/Update/UpdateService.cs:660-662).

### 5.1 Where each Supabase pattern lands

| Supabase pattern | Xadd-in surface | Cls |
|---|---|---|
| Page: PageContainer, PageHeader, PageSection (apps/design-system/content/docs/ui-patterns/layout.mdx@86c813ec:6, :150-156) | A view inside the one task pane per Excel window, docked right at 420 px (Xadd-in/mbiXaddin/UI/TaskPane/TaskPaneManager.cs:52-53, :302-304); the update view opens at 350 (UpdateService.cs:660-662) | S for the view; P for the frame, caption and close, which Office draws |
| Sheet, a modal side panel (apps/design-system/content/docs/ui-patterns/modality.mdx@86c813ec:62-74) | None. The task pane is docked and non-modal | S; departure, gap: Office has no modal side panel |
| AlertDialog, ConfirmationModal, TextConfirmDialog, Dialog (modality.mdx:31-58) | FluentDialog: ModernDialog through DialogHelper, FileListDialog, LicenseActivationDialog; MessageBox is the kept fallback (Xadd-in/mbiXaddin/Infrastructure/UI/FluentDialog.cs:1-19; Xadd-in/mbiXaddin/Infrastructure/UI/DialogHelper.cs:64-69; MBIXADDIN_GLOBAL_MAPPING.md:341, :352) | S; the MessageBox fallback is P, drawn by Windows |
| Sonner toast (apps/design-system/content/docs/components/sonner.mdx@86c813ec:61-74) | None. Transient: the Excel status bar (Xadd-in/mbiXaddin/Infrastructure/UI/StatusBarService.cs:100-144). Persistent: the notifications menu (Xadd-in/mbiXaddin/UI/Notifications/NotificationUi.cs:144-211) | N → §4 DC-C5; the status bar and the menu are P |
| NavMenu and page titles (apps/design-system/content/docs/ui-patterns/navigation.mdx@86c813ec:10-37) | Ribbon tabs, groups and menus (Xadd-in/mbiXaddin/mbiXRibbon.Designer.cs:35-86) | P: Office draws the ribbon; Supabase governs its words |
| Table, Data Table, Data Grid (apps/design-system/content/docs/ui-patterns/tables.mdx@86c813ec:10-70) | Excel ListObject output (Xadd-in/mbiXaddin/Infrastructure/Engines/WorksheetRenderer.cs:353); DataGridView and ListView previews (dev) | S in panes; P for the ListObject, which Excel draws |

### 5.2 Layout

Source: apps/design-system/content/docs/ui-patterns/layout.mdx@86c813ec.

| Rule | Task pane | Dialog | Ribbon | Cls |
|---|---|---|---|---|
| Build pages from PageContainer, optional PageBreadcrumbs and PageNav, PageHeader when a title block helps, and PageSection (:6, :150-156) | One view is one page: an optional header, then titled sections. Today each view hand-builds its TableLayoutPanels, e.g. the update view's status sheet (Xadd-in/mbiXaddin/UI/TaskPane/Views/UpdateRequiredView.cs:1-21, :76-105) | Not a page: title, body, footer (§4) | — | S |
| Breadcrumbs first, sub-navigation directly under them, and a parent with sub-navigation drops its header (:12-22) | Views are flat and shown one at a time, so there is nothing to crumb. A view with sub-views puts its switcher top left, first under Office's caption, as the ETL inspector's 'Console' and 'Info' do (Xadd-in/mbiXaddin/UI/TaskPane/Views/EtlInspectorView.cs:52) (dev) | — | Office's tab, group and control are the hierarchy | S, not applied (gap: no hierarchy); P on the ribbon |
| Width by content: `small` 768, `default` 1200, `full`; `small` for settings and forms (:23-31; packages/ui-patterns/src/PageContainer/index.tsx@86c813ec:9-19) | 420 px, 350 for the update view, and the user can drag it (TaskPaneManager.cs:53, :303-304; Xadd-in/mbiXaddin/Infrastructure/Update/UpdateService.cs:660-662). Every view is narrower than `small`, so every view follows `small`: one column, vertical fields | Fixed per dialog (§4 DC-C10) | — | S; departure, gap: Office owns the pane width |
| PageHeader meta only when it helps (:33-36) | The update view's heading repeats the one enabled control, 'Critical Update' (Xadd-in/mbiXaddin/Core/UI/RibbonButtonView.cs:486-506): it helps. A list with a filter row needs none | — | — | S |
| Put actions where the user already looks; a list's actions sit at the right of its filter row (:37-47) | Data Explorer keeps 'Export to Sheet' in its toolbar beside the table picker (Xadd-in/mbiXaddin/UI/TaskPane/Views/DataExplorerPanel.cs:81-117) (dev) | Footer | A run shows its state on the control that started it, as label and ScreenTip (RibbonButtonView.cs:22-53). The status bar sits at the far edge of the window, which is why the owner wanted every click answered by a dialog (Xadd-in/mbiXaddin/Core/UI/CommandDialogCopy.cs:19-25) | S |
| Several sections and no header title: label each with PageSectionTitle and PageSectionDescription (:49-52) | The update view's 'WHAT'S NEW' label (RibbonButtonView.cs:530); words in §6 | FileListDialog's collapsible header (Xadd-in/mbiXaddin/Infrastructure/UI/FileListDialog.cs:221-264) | Group labels are Office's section titles; their case is DC-W1 | S; P on the ribbon |
| Patterns: settings single column at `small` (:58-72); list with a filter row and a table (:84-106); detail with horizontal sections (:108-110); `full` for logs and code (:122-124); mixed child widths (:136-138) | Settings and detail views follow `small`; a list view follows the list pattern (Data Explorer) | — | — | S. `full` lands on the log viewer's own 1400 × 820 window (Xadd-in/mbiXaddin/UI/TaskPane/Views/LogViewerPanel.cs:1603-1619) (dev) |

### 5.3 Modality

Source: apps/design-system/content/docs/ui-patterns/modality.mdx@86c813ec.

| Rule | Task pane | Dialog | Ribbon | Cls |
|---|---|---|---|---|
| Modal elements interrupt, so use them sparingly: to confirm, to collect an ephemeral form, to slow the user before a destructive action (:6-12) | Never modal | A dialog also answers every click on the five state buttons, success and 'nothing to do' included: the owner's decision of 2026-08-08 (CommandDialogCopy.cs:19-25) | — | S; departure, owner preference → DC-P4 |
| Dialogs for short, focused tasks; sheets for longer forms and detailed views (:19, :64-66) | Takes the sheet's jobs (multi-field forms, settings, detailed views) without being modal | Short tasks only; licence activation is one (Xadd-in/mbiXaddin/Infrastructure/UI/LicenseActivationDialog.cs:156-290) | — | S; departure, gap: Office has no modal side panel |
| The header and the confirm button repeat the entry point's action; no subtitle or admonition unless needed; clear labels and working keys (:25-27) | — | CommandDialogCopy titles carry the action, e.g. 'Couldn't check for updates' (CommandDialogCopy.cs:178-191). Broken by DialogHelper's default titles 'Information', 'Error', 'Warning', 'Success', 'Confirm' (Xadd-in/mbiXaddin/Infrastructure/UI/DialogHelper.cs:79-89, :117) and by 'Notification' on every notice (Xadd-in/mbiXaddin/UI/Notifications/NotificationUi.cs:316-318) | — | S |
| AlertDialog for a critical confirmation in one short paragraph, TextConfirmDialog for highly destructive actions, ConfirmationModal for extra context, Dialog for bespoke flows (:31-58) | — | Only ShowConfirm with MessageBox button sets (DialogHelper.cs:112-120; Xadd-in/mbiXaddin/Infrastructure/UI/ModernDialog.cs:284-288) | — | S → §4 DC-C12 |
| Sheets slide in from the right, group header, sections and footer, and are modal (:67-68, :74) | Docked right by default (TaskPaneManager.cs:304); the user can move it; never modal. Header, sections and footer still shape the view | — | — | P: Office owns docking and modality; Supabase governs the view's structure |
| Dirty form dismissal: keep every way out; clean closes at once; dirty asks, 'Keep editing' or 'Discard changes'; Cancel goes through the same guard; never block route changes (:80-99) | No view holds edits today. Whether Office lets a pane's close be cancelled is unresolved; until then a pane form saves as it goes or lives in a dialog | Escape and the close button already pass through one hook, OnCloseRequested (Xadd-in/mbiXaddin/Infrastructure/UI/FluentDialog.cs:11, :55, :67): the guard goes there. A click outside buzzes instead of dismissing (FluentDialog.cs:12-14, :76-77) | — | S; the outside click is G: Windows disables a modal dialog's owner window, so a click on it never closes the dialog (the buzz hooks exactly that click, FluentDialog.cs:12-14) |

### 5.4 Forms

Source: apps/design-system/content/docs/ui-patterns/forms.mdx@86c813ec.

| Rule | Task pane | Dialog | Ribbon | Cls |
|---|---|---|---|---|
| Page forms: PageSection and Card, FormItemLayout `flex-row-reverse` (:8-10). Side panels: `horizontal` when wide, `vertical` at `sm` or below (:19-21, :49-52) | 420 px is narrow, so `vertical`: label row, control, error, description, 8 px apart (packages/ui-patterns/src/form/Layout/FormLayout.tsx@86c813ec:46, :96, :118-122). `flex-row-reverse` needs a control column of 50 % (FormLayout.tsx:247-251) | `vertical`; the licence dialog places its captions by hand (LicenseActivationDialog.cs:154-170, :216) | The region drop-down is Office's | S; P on the ribbon |
| Field arrays: one row per value or pair; validation in the schema or a shared helper, never in the row component; a custom row for mixed controls (:30-43) | None today. Row rules live in Core, shared with ingestion, as ValidationOrchestrator already shares SmartConverter (Xadd-in/mbiXaddin/Core/Validation/ValidationOrchestrator.cs:28-37) | Same | — | S |
| Always FormItemLayout (:47). FormControl (:54) and form ids (:64) are react-hook-form wiring | One shared label, control, error and description layout (§4.2) | Same | — | S; FormControl and form ids web-specific |
| Cards group a form's sections; actions sit in CardFooter (:56) | The update view's facts card (Xadd-in/mbiXaddin/UI/TaskPane/Views/UpdateRequiredView.cs:140-153) with the install button under it | Footer | — | S |
| Dirty state: Cancel appears, and Save enables, only once something changed (:58) | Applies to the first editable view | Applies to the first editable dialog | — | S |
| Feedback by scope: field errors beside the field, a failed submit near the actions, a toast only for non-blocking work or when the surface has gone (:60) | §5.11 | §5.11 | §5.11 | S |
| Loading on the submit button: spinner, disabled, label kept (:62; packages/ui/src/components/Button/Button.tsx@86c813ec:212, :257-265) | The install button disables and reads 'Installing…' (UpdateRequiredView.cs:227-229); its words are §6 W2 | Same rule | State buttons disable and show a loading label, e.g. 'Syncing Data...' (RibbonButtonView.cs:167, :380-381) | S |

### 5.5 Empty states

Source: apps/design-system/content/docs/ui-patterns/empty-states.mdx@86c813ec.

| Rule | Task pane | Dialog | Ribbon | Cls |
|---|---|---|---|---|
| An empty state says nothing is there and, ideally, offers an action (:6) | 'No data tables found.' offers nothing (DataExplorerPanel.cs:254-256) (dev) | The plan picker: 'No plans available — see our website' (LicenseActivationDialog.cs:389-394) | The notifications menu stays visible, greyed, with ScreenTip 'No notifications' and a SuperTip saying when it lights up (NotificationUi.cs:157-169); no action is needed | S |
| Two cases: initial (nothing yet) and zero results (after a search or filter) (:12-15) | Data Explorer has only the initial case; the log viewer's filter gives zero results, 'No entries match the current filter.' (LogViewerPanel.cs:1275) (dev) | — | — | S |
| Mind the path to an empty state and its layout shift; it usually follows a loading state (:17-19, :35) | Data Explorer hides its content while it loads, then brings it back (DataExplorerPanel.cs:386-393): keep the frame and swap the content | — | The first-run reveal re-flows the ribbon once (§3 DC-M11) | S |
| Presentational: a first meeting with a feature, EmptyStatePresentational, active language such as 'Create a vector bucket' (:21-27, :66-68) | A first-use view: a title that prompts the action, a description of why, one button | — | — | S |
| Informational and zero-result states keep the data's presentation: a Table shows one row, the header dulled and no hover (:29-45) | Keep the grid's headers and show one message line inside the grid's bounds | — | — | S |
| Studio's NoSearchResults and NoFilterResults (:47-50; apps/studio/components/ui/NoSearchResults.tsx@86c813ec:12-40) | The log viewer's zero results gains 'Reset filter' (dev) | — | — | S |
| Data Grid with zero results: a prominent title, description and illustration (:52-58) | Grids are (dev) only | — | — | S |
| Missing route: a centred Admonition, 'Unable to find bucket', and 'Head back' (:60-64) | — | — | A dynamic item whose table has no download address opens a warning titled 'Not Available' that names an internal key and a sheet column (Xadd-in/mbiXaddin/UI/Commands/ActionRouter.cs:270-274) | S for the words; P: the ribbon has no inline surface, so a dialog carries it |
| EmptyStatePresentational for presentational states; custom components for the rest (:66-70) | One shared state host for every view → DC-P5 | — | — | S |

### 5.6 Tables

Source: apps/design-system/content/docs/ui-patterns/tables.mdx@86c813ec. The Future section (:72-83) sets no rule.

| Rule | Task pane | Dialog | Ribbon and sheet | Cls |
|---|---|---|---|---|
| Choose by complexity, interactivity, amount and context: Table for static display; Data Table for sort, filter, pagination and row actions; Data Grid for virtualization, resizing and spreadsheet-like editing (:8, :12-34) | DataGridView previews are Tables: read-only, at most 200 rows (DataExplorerPanel.cs:36, :366-368) (dev) | FileListDialog's file manifest is a Table (FileListDialog.cs:59-127) | The sheet is the Data Grid: export writes an Excel ListObject with AutoFilter and a frozen header (WorksheetRenderer.cs:353, :460; Xadd-in/mbiXaddin/Infrastructure/Engines/ExportEngine.cs:645) | S in panes and dialogs; P for the sheet, where Supabase governs the header, empty and truncation words |
| Table: a fixed, known number of mostly read-only rows (:36-44) | The problems list of §5.9 | — | — | S |
| Data Table: pagination, complex sort, filter or search, row selection; no virtualization yet (:46-62) | The log viewer filters in memory and does not sort (Xadd-in/docs/design-system/MBIXADDIN_UI_AUDIT.md:356) (dev) | — | — | S |
| Data Grid only for virtualization, column resizing or cell editing (:64-70) | Never rebuilt in a pane: the user is sent to the sheet | — | Excel | P |

### 5.7 Navigation

Source: apps/design-system/content/docs/ui-patterns/navigation.mdx@86c813ec.

| Rule | Task pane | Dialog | Ribbon | Cls |
|---|---|---|---|---|
| NavMenu: a horizontal list of related views in one page context; choosing one changes the URL (:10-12) | A view's sub-views use three mechanisms today: label tabs, a TabControl and a page picker (EtlInspectorView.cs:52; Xadd-in/mbiXaddin/UI/TaskPane/Views/SchemaGuidePanel.cs:30-101; Xadd-in/mbiXaddin/UI/TaskPane/Views/UserGuideView.cs:17-87; MBIXADDIN_GLOBAL_MAPPING.md:134) → §4 DC-C6. In place of a URL, the pane keeps each view by key (Xadd-in/mbiXaddin/UI/TaskPane/HostControl.cs:23-33) | — | Tabs are Office's | S; departure, gap: no URL; P on the ribbon |
| Skip To Content, for apps with header and sidebar chrome (:14-16) | No such chrome | — | Office owns keyboard access to the ribbon | S, not applicable; P on the ribbon |
| Titles most specific first, Entity \| Section \| Surface \| Project \| Org \| Supabase (:18-27); page names in title case (apps/design-system/content/docs/copywriting.mdx@86c813ec:128-130) | Office draws one caption per pane, 'mbiX add-in', given when the pane is created (TaskPaneManager.cs:52, :302), so the view names itself in its first line | The dialog title is the action, not a page title (§5.3) | The tab is the destination | S; P for the pane caption. The log viewer's 'MBI — Log Viewer' becomes 'Log Viewer \| mbiX add-in' (LogViewerPanel.cs:1607) (dev) |
| One title formatter; no titles assembled ad hoc (:29-37) | Every caption composes from Identity.Product, 'mbiX add-in' (Xadd-in/mbiXaddin/Core/Identity.cs:39); the log viewer hard-codes 'MBI' (LogViewerPanel.cs:1607) | — | — | S; Studio's helper names are web-specific |

### 5.8 Flow: a long-running command started from the ribbon

Worked on the Data button (splitbtnData, Xadd-in/mbiXaddin/UI/Commands/DataCommand.cs) and on an export picked from a ribbon menu (Xadd-in/mbiXaddin/UI/Commands/ActionRouter.cs → ExportEngine).

| Stage | Supabase | Xadd-in today | Proposal | Cls |
|---|---|---|---|---|
| Start | Button `loading`: a spinner replaces the left icon, the button disables, the label stays (apps/design-system/content/docs/ui-patterns/forms.mdx@86c813ec:62; packages/ui/src/components/Button/Button.tsx@86c813ec:212, :257-265). The loading label is verb-ing + object + '...' (apps/design-system/content/docs/copywriting.mdx@86c813ec:174-191) | The Data button reads 'Syncing Data...', disabled, ScreenTip 'Synchronization in Progress' (Xadd-in/mbiXaddin/Core/UI/RibbonButtonView.cs:167, :380-381). An export changes nothing on the menu and holds Excel's UI thread until done (Xadd-in/mbiXaddin/Infrastructure/Engines/ExportEngine.cs:202-212), up to 100,000 rows (ExportEngine.cs:74) | Every run shows its loading label on the control that started it. A menu closes once its item is clicked, so an export says 'Exporting {table}...' in the status bar | S; the status bar is P |
| Progress | A known total: SonnerProgress, with the message, a whole percentage in mono, a determinate Progress bar and a description (packages/ui/src/components/shadcn/ui/sonner-progress.tsx@86c813ec:16-46). No total: a spinner or LoadingLine (packages/ui/src/components/LoadingLine/LoadingLine.tsx@86c813ec:3-17) | Status bar 'mbiX add-in > Sync \| Metadata \| [■■■■□□□□□□] 40% \| …', for user-started scopes only (Xadd-in/mbiXaddin/Infrastructure/UI/StatusBarService.cs:100-110, :210-245). Export reports no progress: ExportEngine never touches the status bar | The status bar carries SonnerProgress's parts as text: message, percentage, bar; no percentage when the total is unknown | P: Excel draws it; the words are S |
| Cancel | Silent. SonnerProgress has an unnamed `action` slot (sonner-progress.tsx:19, :42); the upload example offers no cancel (apps/design-system/registry/default/example/sonner-upload.tsx@86c813ec:5-83) | No user cancel: the sync's cancellation source is cancelled only on Dispose (Xadd-in/mbiXaddin/UI/Commands/DataCommand.cs:167, :594-599), so 'Sync cancelled.' (DataCommand.cs:256-266) runs only at shutdown | → DC-P1 | N |
| Success | A toast confirms a finished operation whose surface has gone (apps/design-system/content/docs/components/sonner.mdx@86c813ec:63-64); success words name what happened (copywriting.mdx:89-106) | The status bar holds the outcome for 3 s (StatusBarService.cs:320-340), the label becomes 'Data Updated' (RibbonButtonView.cs:174), and a modal 'Update complete' dialog lists counts (DataCommand.cs:399-413) | Keep all three (DC-P4 A); fix the words (§6) | S; departure, owner preference (Xadd-in/mbiXaddin/Core/UI/CommandDialogCopy.cs:19-25) |
| Failure | Never only a toast; a blocking state shows inline as an Admonition or ErrorDisplay (sonner.mdx:66-74); error words say what went wrong, then how to fix it (copywriting.mdx:64-87) | A 'Couldn't sync your data' dialog with the raw exception text (DataCommand.cs:285; CommandDialogCopy.cs:182-191); label 'Sync Failed', ScreenTip 'Last sync failed — click to retry' (RibbonButtonView.cs:408). The status line 'Sync Failed \| {message}' never draws: it is written after the scope has closed, and the bar draws only inside a scope or its done state (DataCommand.cs:282-283; StatusBarService.cs:215, :346-348) | Dialog and label stay. The cause in plain words, the raw text in the log only (§6.1). Fix or delete the dead status write, with a test that a failure line draws | S |
| Partial | Be specific about the problem (copywriting.mdx:75-80) | Label 'Sync Failed' over ScreenTip 'Partial — 3 failed' (RibbonButtonView.cs:427-428) | A partial run gets its own label, e.g. 'Partly synced' (case per DC-W1) | S |
| Busy click | The loading Button is disabled (Button.tsx:212) | Ignored with a log line (DataCommand.cs:141-147); a click inside the throttle window gets 'Just a moment' (DataCommand.cs:153-159; CommandDialogCopy.cs:230-235) | Keep | S |
| Background run | A toast is for non-blocking work (sonner.mdx:63) | Background scopes never reach the status bar (StatusBarService.cs:102-110) | Keep | S |

Edge cases to test: Excel in cell-edit mode rejects the status write and the next refresh retries (StatusBarService.cs:197-207); two scopes with one name join instead of stacking (StatusBarService.cs:113-131); a network drop mid-run must not strand the licence lane in Running (DataCommand.cs:206-216); Excel closing mid-run cancels through Dispose (DataCommand.cs:594-599); a 100,000-row export with no progress at all (ExportEngine.cs:74, :202-212).

### 5.9 Flow: validating data and reporting problems row by row

| Stage | Supabase | Xadd-in today | Proposal | Cls |
|---|---|---|---|---|
| A check on one cell as it is typed | FieldError beside the field, `role=alert` (packages/ui/src/components/shadcn/ui/field.tsx@86c813ec:102-217); `aria-invalid` on the control (apps/design-system/content/docs/components/field.mdx@86c813ec:76, :164-176) | Excel Data Validation on exported columns: min and max as a warning, lists as stop or warning, ErrorTitle the column header (Xadd-in/mbiXaddin/Infrastructure/Engines/ExportEngine.cs:858-950) | Keep it native; fix the words (§6 W10) | P: Excel draws the alert; the words are S |
| One home for the rules | Repeated-row validation lives in the schema or a shared helper, not in the row component (apps/design-system/content/docs/ui-patterns/forms.mdx@86c813ec:41; apps/design-system/content/docs/fragments/key-value-field-array.mdx@86c813ec:38-47) | ValidationOrchestrator checks raw rows with the SmartConverter ingestion uses (Xadd-in/mbiXaddin/Core/Validation/ValidationOrchestrator.cs:12-37, :259-300) | Any user-facing check reads the same rules (DRY) | S |
| Problems after a whole-sheet check | A partly filled row is flagged on its missing cell and every duplicate is marked (packages/ui-patterns/src/form/KeyValueFieldArray/validation.ts@86c813ec:35-121); many rows go in a Table (apps/design-system/content/docs/ui-patterns/tables.mdx@86c813ec:36-44). No page covers checking a whole sheet | Rejected rows go to the log only (ValidationOrchestrator.cs:283-300); no Release surface shows them | → DC-P2 | N |
| Problem words | What is wrong, then the fix, specifically (apps/design-system/content/docs/copywriting.mdx@86c813ec:64-80) | Log text written for authors, e.g. 'Fix this cell in the Google Sheet and re-sync.' (ValidationOrchestrator.cs:292-294) | User-facing: '{Column} is empty. Enter a value.' | S |
| Nothing wrong | Zero results keep the data's presentation (apps/design-system/content/docs/ui-patterns/empty-states.mdx@86c813ec:37-45) | — | The list keeps its columns and shows one row, 'No problems found' | S |
| Stale results | Clear stale feedback when the user retries (apps/design-system/content/docs/ui-patterns/connect-interstitials.mdx@86c813ec:228-232) | — | A re-run replaces the list; editing a flagged cell does not silently drop its row | S |
| Accessibility | `aria-invalid` only (field.mdx:164-176) | — | WCAG 2.2 SC 3.3.1 Error Identification and SC 3.3.3 Error Suggestion: each problem names its cell and suggests the fix | G |

Edge cases to test: thousands of problems (cap the list, keep the count); filtered or hidden rows; row numbers that shift after an insert (re-check the cell before selecting it); merged cells; Arabic-Indic and European digits, which SmartConverter already reads (ValidationOrchestrator.cs:28-37).

### 5.10 Flow: confirming before overwriting a worksheet

| Stage | Supabase | Xadd-in today | Proposal | Cls |
|---|---|---|---|---|
| When to ask | A modal slows the user before a destructive action (apps/design-system/content/docs/ui-patterns/modality.mdx@86c813ec:10-12) | Release exports never overwrite: a name clash gets ' (n)' (Xadd-in/mbiXaddin/Infrastructure/Engines/ExportEngine.cs:1313-1319; Xadd-in/mbiXaddin/Infrastructure/Engines/WorksheetRenderer.cs:156-177, :286-297). Data Explorer deletes a same-named sheet with Excel's alerts off (Xadd-in/mbiXaddin/UI/TaskPane/Views/DataExplorerPanel.cs:495; WorksheetRenderer.cs:84, :171-174, :259-261) (dev). `RenderToSheet(entityKey, sheet)` clears whatever sheet it is handed (ExportEngine.cs:150-156) | → DC-P3 | S |
| Which dialog | AlertDialog: one short paragraph, no lists, always a Cancel, Escape cancels, no dismissal by clicking outside (modality.mdx:33, :40; apps/design-system/content/docs/components/alert-dialog.mdx@86c813ec:96-112). TextConfirmDialog only for highly destructive actions (modality.mdx:46) | ShowConfirm with Yes and No (Xadd-in/mbiXaddin/Infrastructure/UI/DialogHelper.cs:112-120) | The AlertDialog shape (§4 DC-C12 A) | S |
| Words | A question that names the action, then its consequence, in the active voice (apps/design-system/content/docs/copywriting.mdx@86c813ec:193-209); labels describe outcomes (apps/design-system/content/docs/fragments/confirmation-modal.mdx@86c813ec:68); Cancel stays non-destructive (modality.mdx:97) | — | 'Replace the Rates sheet?' / 'A sheet named Rates already exists. Replacing it deletes everything on it.' / [Replace sheet] `danger` · [Cancel] `default`, which holds Enter (§4 DC-C1 A) | S |
| Async action | AlertDialog stays open with a loading action and shows a failure inline (alert-dialog.mdx:102-105, :113, :122-130) | ModernDialog has no async action | Close first, then write: the write runs on Excel's UI thread anyway (DataExplorerPanel.cs:428-438) | S; departure, gap |
| Blocked | A blocked state is explained where it happens (sonner.mdx@86c813ec:71-72) | A workbook with protected structure is refused up front, with an actionable message (WorksheetRenderer.cs:44-52, :164-167; DataExplorerPanel.cs:406-412) | Keep; title it 'Can't add a sheet' instead of 'Export' (§6) | S |

Edge cases to test: the name match ignores case (WorksheetRenderer.cs:273); names are sanitized and cut to 31 characters, and clashes to 27 + ' (n)', so two tables can aim at one sheet (WorksheetRenderer.cs:286-297); the matching sheet is the only visible sheet, is protected, or is being edited; Excel's own delete prompt never shows, because the fast-write scope turns DisplayAlerts off (WorksheetRenderer.cs:84, :261).

### 5.11 Flow: success and failure feedback

| Situation | Supabase | Ribbon | Task pane | Dialog | Sheet | Cls |
|---|---|---|---|---|---|---|
| A field or cell must change | FormMessage or FieldError beside it (apps/design-system/content/docs/ui-patterns/forms.mdx@86c813ec:60; apps/design-system/content/docs/components/sonner.mdx@86c813ec:68) | — | Under the control, in `text-destructive` | Under the control | Excel's validation alert | S; P in the sheet |
| An action failed and the user retries where they are | Destructive text near the actions, `role="alert"`, cleared on retry (sonner.mdx:69-70; apps/design-system/content/docs/ui-patterns/connect-interstitials.mdx@86c813ec:214-216, :228-232) | Label and ScreenTip carry the fix: 'Update check failed — click to retry' (Xadd-in/mbiXaddin/Core/UI/RibbonButtonView.cs:595) | A strip above the view's buttons | Inline in the body (apps/design-system/content/docs/components/alert-dialog.mdx@86c813ec:113) | — | S |
| The surface is blocked or has materially changed | Admonition or ErrorDisplay, inline (sonner.mdx:71-72; connect-interstitials.mdx:217-219; apps/design-system/content/docs/fragments/error-display.mdx@86c813ec:7-11) | Locked labels such as 'Data Locked', and the update view (RibbonButtonView.cs:473-506) | A strip at the top of the view; an Admonition always stacks below 448 px (packages/ui-patterns/src/Admonition/Admonition.tsx@86c813ec:47, :61-69, :104) | — | — | S |
| Finished, nothing to act on, surface gone | A toast (sonner.mdx:63-64) | The status bar's done state, 3 s (Xadd-in/mbiXaddin/Infrastructure/UI/StatusBarService.cs:320-340) | — | — | — | N → §4 DC-C5 |
| Worth reading later, not worth an interruption | No pattern | The notifications menu (Xadd-in/mbiXaddin/UI/Notifications/NotificationUi.cs:157-171) | — | — | — | N → §4 DC-C5 |
| The answer to a click on a ribbon command | A toast or the label (sonner.mdx:63) | Label and status bar | — | A dialog on all five commands (Xadd-in/mbiXaddin/Core/UI/CommandDialogCopy.cs:19-25) | — | S; departure, owner preference → DC-P4 |
| The output was cut short | Pragmatic: acknowledge limits (apps/design-system/content/docs/copywriting.mdx@86c813ec:15) | — | — | — | A banner in the sheet (Xadd-in/mbiXaddin/Infrastructure/Engines/ExportEngine.cs:300-305, :1081-1092) | S |

### 5.12 Flow: empty, loading and error states

| State | Supabase | Ribbon | Task pane | Dialog | Gap today | Cls |
|---|---|---|---|---|---|---|
| Loading | Say what is loading (apps/design-system/content/docs/copywriting.mdx@86c813ec:174-191); keep the layout (apps/design-system/content/docs/ui-patterns/empty-states.mdx@86c813ec:19, :35); a spinner over content dimmed to 40 % (packages/ui/src/components/Loading/Loading.tsx@86c813ec:6-33) or a ShimmeringLoader in place (apps/design-system/content/docs/ui-patterns/connect-interstitials.mdx@86c813ec:246-248) | Loading label, disabled | The content stays, dimmed, with 'Loading {table}...' (spinner: §3 DC-M6) | The action button's loading label | Data Explorer swaps its content for '●  Loading...' (Xadd-in/mbiXaddin/UI/TaskPane/Views/DataExplorerPanel.cs:123-129, :386-393) (dev) | S |
| Empty, first time | What is missing, how to add it, with the action (copywriting.mdx:156-172); presentational or informational (empty-states.mdx:21-33); the message in `text-foreground` over `text-foreground-lighter` (apps/design-system/registry/default/example/empty-state-initial-state-informational.tsx@86c813ec:6-28) | Greyed control with a SuperTip that explains (Xadd-in/mbiXaddin/UI/Notifications/NotificationUi.cs:163-169) | 'No tables yet. Sync your data to download them.' with the action | — | 'No data tables found.' offers no action (DataExplorerPanel.cs:256); an empty table is reported in IndianRed, an error colour (DataExplorerPanel.cs:300-302) | S |
| Zero results | 'No results found', the search echoed, 'Reset filter' (apps/studio/components/ui/NoSearchResults.tsx@86c813ec:12-40) | — | Log viewer: add 'Reset filter' (Xadd-in/mbiXaddin/UI/TaskPane/Views/LogViewerPanel.cs:1275) (dev) | — | No reset action | S |
| Error | ErrorDisplay: title, the message in mono, troubleshooting, a support link (packages/ui-patterns/src/ErrorDisplay/ErrorDisplay.tsx@86c813ec:45-85; apps/design-system/content/docs/fragments/error-display.mdx@86c813ec:7-11) | Label and ScreenTip | A strip: plain title, cause, [Try again] | Inline in the body (apps/design-system/content/docs/components/alert-dialog.mdx@86c813ec:113) | A failed query binds an empty table and reads as 'Table is empty' (DataExplorerPanel.cs:299-302, :369-373) | S |
| Missing target | A centred Admonition with 'Head back' (empty-states.mdx:60-64) | 'Not Available' warning (Xadd-in/mbiXaddin/UI/Commands/ActionRouter.cs:270-274) | — | — | The title names no object | S |
| State changes announced | No rule at the pin | — | Announce loading, empty and error changes to assistive technology | — | Not studied | G: WCAG 2.2 SC 4.1.3 Status Messages, the source the sibling product names (ScrapeX/docs/DESIGN-SYSTEM-SOURCES.md:217) |

### 5.13 The first-run 'Setup' group: states

The owner asked in this run for a separate group that shows during the first install and disappears afterwards, instead of changing an existing group. Its id is `grpFirstRunSetup`, holding `btnFirstRunSetup` (§7 R7). §4 DC-C11 places it, last on the RateX tab, and §3 DC-M11 times its exit; this table gives its states. The right-hand column is the recommendation of DC-C11 A with DC-P6 A, which §9 merges with DC-M11 A.

| Moment | Supabase analogue | Today | Proposed | Cls |
|---|---|---|---|---|
| Fresh install, ribbon loads | Studio's building state: a 'Setting up project' badge with a 12 px spinner, what is happening, 'This may take a few minutes' (apps/studio/components/layouts/ProjectLayout/BuildingState.tsx@86c813ec:63-84) | No local icon set, so every other group is hidden, the icon button's siblings too, and the icon button is captioned (Xadd-in/mbiXaddin/Core/UI/BootPresentation.cs:47-66; Xadd-in/mbiXaddin/mbiXRibbon.cs:315-372) | Only the 'Setup' group shows. Its large button reads 'Setting up... [■■■■□□□□□□] 40%'; ScreenTip 'Set up mbiX add-in'; SuperTip 'Downloading the icons the add-in needs. This happens once.' | S; the separate group is owner preference (this run) |
| Progress | A whole-number percentage (packages/ui/src/components/shadcn/ui/sonner-progress.tsx@86c813ec:34-37) | One bar for the whole first run, on the label (Xadd-in/mbiXaddin/Core/UI/RibbonButtonView.cs:745-759) | The same bar; the group label stays 'Setup' in every state (apps/design-system/content/docs/ui-patterns/connect-interstitials.mdx@86c813ec:266) | S; the text bar is P (Office draws the label) |
| Success: Succeeded or UpToDate | The progress row swaps to a check and 'complete' (apps/design-system/registry/default/example/sonner-upload.tsx@86c813ec:36-45) | Every group returns (BootPresentation.cs:76-88) | The group hides and the rest shows in one update (§3 DC-M11 A). It never shows again while an icon set exists (BootPresentation.cs:66) | S |
| Failure, or Cached with no icon set | A 'partially completed setup' stays on screen as an Admonition (connect-interstitials.mdx:217-219); error words say what failed and what to do (:228-230) | Every group returns with blank placeholders; the icon button reads 'Icon Sync Failed' or 'Cached Icons' (RibbonButtonView.cs:662-664) | Every group returns and 'Setup' stays: 'Retry setup', ScreenTip 'Set up mbiX add-in', SuperTip 'Couldn't download the icons: {cause}. The rest of the add-in works. Click to try again.' | S → DC-P6 |
| Offline | Error words say what failed and what to do next (connect-interstitials.mdx:228-230) | As failure | 'Retry setup'; SuperTip 'No internet connection. Setup finishes when you're back online.', the owner's one offline warning (Xadd-in/mbiXaddin/Core/UI/CommandDialogCopy.cs:23-25, :86-99), which a click opens | S → DC-P6 |
| 30 s backstop | Silent | Every group returns even if downloads continue (BootPresentation.cs:33-38, :78) | Every group returns; 'Setup' keeps its bar until a terminal state, then hides (a second re-flow, on the slow path only; as the last group on the tab it moves no group to its left) | N → DC-P6 |
| Next launch, still no icon set | Silent | Reduced again, keyed on the manifest (BootPresentation.cs:47-66) | 'Setup' again: 'first time' means 'until an icon set exists' | N → DC-P6 |
| Required update pending | Silent | The update lock outranks the first-run caption (RibbonButtonView.cs:735-740), but 'Critical Update' sits in group2, hidden until the reveal | The full ribbon returns at once, so 'Critical Update' can be reached (§4 DC-C11 A's edge) | N → §4 DC-C11 |

### 5.14 Decision candidates

Each candidate lists its options with effort, risk, impact and maintenance; the recommended option comes first.

#### DC-P1 · Cancelling a long ribbon run

Supabase names no cancel for long work (sonner-progress.tsx@86c813ec:19, :42; sonner-upload.tsx@86c813ec:5-83). The sync awaits off Excel's UI thread, so Excel stays usable while the Data button reads 'Syncing Data...' (Xadd-in/mbiXaddin/UI/Commands/DataCommand.cs:174-232). Exports hold the UI thread with no progress, up to 100,000 rows (ExportEngine.cs:74, :202-212).

| Option | Effort | Risk | Impact | Maintenance |
|---|---|---|---|---|
| **A.** No cancel for the sync. Make the code honest: the 'cancelled by the user' branch runs only at shutdown, so its log and status words change (DataCommand.cs:256-266, :594-599). Read the per-phase timings the export already logs (ExportEngine.cs:279-319) for one export at the 100,000-row cap before deciding on export progress | Small | Low | DataCommand words only | Low |
| B. Cancel where the run started: while a sync runs, the Data split button's menu offers 'Cancel sync'; the run stops between tables; the status bar says 'Sync cancelled' | Medium: a checkpoint in SyncManager, tests for a half-synced cache | Medium: whether each table's write is atomic is unverified | DataCommand, SyncManager, the ribbon menu | Medium |
| C. A modal progress dialog with Cancel for any run longer than a few seconds | Medium | Medium: it blocks Excel during work that leaves Excel usable today; Supabase keeps modals for decisions (modality.mdx@86c813ec:6-12) | Every command | Medium |

Why A: Excel stays usable during a sync, so a cancel buys little and risks a half-written cache; explicit beats clever. The export freeze is the real long-run problem, and it needs a measurement first. **Before:** on a slow line the Data button stays on 'Syncing Data...', disabled, for as long as the server takes, and on shutdown the log would say the user cancelled. **After A:** the same wait with Excel usable; the shutdown path logs that Excel closed; one export at the cap, read from the existing phase log, shows whether it freezes Excel long enough to earn its own progress.

#### DC-P2 · Where row-by-row problems appear

Supabase gives the parts (an error on the cell itself, a flagged missing cell, every duplicate marked, a Table for many rows) but no page for checking a whole sheet. Xadd-in checks every raw row at ingestion and logs rejections only (ValidationOrchestrator.cs:259-300).

| Option | Effort | Risk | Impact | Maintenance |
|---|---|---|---|---|
| **A.** A 'Problems' view in the task pane: a Table of Row, Column and Problem; a count line; clicking a row selects the cell; one 'No problems found' row when clean; a re-run replaces the list | Medium: one view, rules read from Core | Low: rows shift after edits, so the cell is re-checked before it is selected | One new view | Medium |
| B. Mark problems in the sheet: a status column, or cell notes | Low to medium | Medium: it writes into the user's table, collides with ListObject columns and must be removable | Export and sheet code | Low |
| C. One dialog that lists every problem | Low | Medium: AlertDialog takes one paragraph and no lists (alert-dialog.mdx@86c813ec:109); long lists are unreadable | DialogHelper | Low |

Why A: it is Supabase's own set (inline error, Table, zero-results row), non-modal, and leaves the sheet untouched; DRY with ingestion's rules. **Before:** an author leaves Unit empty on row 23 of T_MATERIAL_PRICES, the case ValidationOrchestrator.cs:977 documents; the sync rejects the row and logs it, no Release user sees it, and the table holds one row fewer. **After A:** the Problems view lists 'Row 23 · Unit · Unit is empty. Enter a unit.', and a click selects the cell to fix.

#### DC-P3 · Overwriting a worksheet

| Option | Effort | Risk | Impact | Maintenance |
|---|---|---|---|---|
| **A.** Never replace: every export path adds ' (n)' on a clash, as the Release export already does; Data Explorer passes `replaceExisting: false` (DataExplorerPanel.cs:495) | Small: one argument, one test | Low: extra sheets pile up | Data Explorer (dev) | Low: one rule |
| B. Ask first, with an AlertDialog-shaped confirm when the sheet exists: 'Replace the Rates sheet?' / 'A sheet named Rates already exists. Replacing it deletes everything on it.' / [Replace sheet] `danger`, [Cancel] | Small to medium: needs §4 DC-C12's outcome buttons | Low | Both export paths | Low |
| C. Keep today's mix: the Release export appends, Data Explorer deletes silently with Excel's alert off | None | High: a user's own sheet that shares a table's name, in any case, is deleted without a word (WorksheetRenderer.cs:273) | — | Two rules |

Why A: one rule for every path, and no question needed; B is kept for a future 'refresh this sheet' command, where replacing is the point. **Before:** a tester annotates the sheet an earlier Data Explorer export created, T_MATERIAL_PRICES; exporting the table again deletes that sheet and the notes with it, Excel's own prompt suppressed (WorksheetRenderer.cs:84, :259-261). **After A:** the new export lands on 'T_MATERIAL_PRICES (1)' and the notes stay.

#### DC-P4 · The answer to a click on a ribbon command

| Option | Effort | Risk | Impact | Maintenance |
|---|---|---|---|---|
| **A.** Keep the owner's rule of 2026-08-08: a click on any of the five commands ends in a dialog, also when nothing changed; label and status bar update as well; background runs stay silent | None | Low: more interruptions than Supabase's 'sparingly' (modality.mdx@86c813ec:6-12) | — | Low |
| B. Supabase's scope rule: success and 'nothing to do' show on the label, the ScreenTip and the status bar only; dialogs for failures to act on and for confirmations (sonner.mdx@86c813ec:61-74) | Small: five commands; CommandDialogCopyTests | Medium: the dead click the owner hit in live testing returns (CommandDialogCopy.cs:23-25, :209-212) | Five commands | Low |
| C. A dialog only when something changed or failed; 'nothing to do' answered by label and status bar | Small | Medium: two rules to explain, and a click on 'Latest Icon Set' changes nothing near the pointer | Five commands | Medium |

Why A: departure reason, owner preference, recorded in CommandDialogCopy.cs:19-25 before Supabase became the reference on 2026-11-28. The sibling product ranks Supabase above prior decisions (ScrapeX/docs/DESIGN-SYSTEM-SOURCES.md:203); Xadd-in has no such rule, so the owner confirms or reverses this one. **Before and after A:** a click on 'Latest Icon Set' opens 'You're up to date' / 'Your icons are current (version …). Checked: 42 icons.' (CommandDialogCopy.cs:113-123). Under B, the outcome shows for 3 s in the status bar at the window's bottom edge (StatusBarService.cs:335-337) and the label does not change.

#### DC-P5 · One state host for task-pane views

| Option | Effort | Risk | Impact | Maintenance |
|---|---|---|---|---|
| **A.** One shared host: loading (content stays, dimmed, 'Loading {thing}...'), empty (title, description, optional action), error (title, cause, [Try again]). Each view passes its words; every view gets the three state tests | Medium | Low | Data Explorer, log viewer, update view, future views | Low: DRY |
| B. Per-view fixes: Data Explorer's failure-as-empty, a neutral colour for empty, a named loading label | Small | Low | Data Explorer | Medium: drift returns |
| C. Nothing | None | Medium: a failed read keeps reading as an empty table | — | — |

Why A: Supabase separates the states (empty-states.mdx@86c813ec:12-15; sonner.mdx@86c813ec:71-72), and one host keeps every view separating them the same way. **Before:** a query that throws is caught, an empty table is bound, and the info line says 'Table is empty. No data to display.' in IndianRed (DataExplorerPanel.cs:299-302, :369-373). **After A:** 'Couldn't read T_MATERIAL_PRICES' with the cause and [Try again]; a table that really is empty says 'No rows yet. Sync your data to fill this table.' in neutral text.

#### DC-P6 · The 'Setup' group when setup does not finish

Owner preference in this run's request: a separate group during the first install, gone afterwards. Open: what it does on failure, on Cached (repository unreachable), offline, and at the 30 s backstop.

| Option | Effort | Risk | Impact | Maintenance |
|---|---|---|---|---|
| **A.** Hide it on success only (Succeeded, UpToDate). On failure, Cached, offline or the backstop, the rest of the ribbon returns and 'Setup' stays: 'Retry setup' after a failure, the bar while downloads continue | Small to medium: a second exit rule; cases in Xadd-in/tests/UI.Tests/BootPresentationTests.cs | Low; a second re-flow on the slow path | Ribbon boot code, IconButtonView | Low |
| B. Hide it at any terminal icon state and at the backstop, as the ribbon reveals today (BootPresentation.cs:76-93); the failure shows only on the icon button inside the restored ribbon ('Icon Sync Failed', RibbonButtonView.cs:664); the next launch shows setup again, since no icon set exists (BootPresentation.cs:47-66) | Small | Medium: a failed setup looks like a finished one with blank icons | Ribbon boot code | Low |
| C. As B, plus a notice 'Setup didn't finish' in the notifications menu | Small | Medium: the notice sits behind a menu most users never open | NotificationUi | Low |

Why A: Supabase keeps a 'partially completed setup' on screen as an Admonition rather than a passing message (connect-interstitials.mdx@86c813ec:217-219) and keeps the title static while the body changes (:266); the group still disappears for good once an icon set exists. §4 DC-C11 A now carries this exit, and §9 merges the two with DC-M11. **Before:** a first install behind a proxy that blocks the icon repository: after 30 s every group returns with blank squares, and 'Icon Sync Failed' sits in a group the user has never seen. **After A:** every group returns and 'Setup' stays with 'Retry setup', whose tip says the icons could not be downloaded and the rest of the add-in works; once the proxy allows it, one click finishes setup and the group is gone.

### 5.15 Unresolved

- Whether a custom task pane's caption can change after creation; TaskPaneManager.cs:302 sets it once.
- Whether Office raises a cancellable event before a task pane closes; without one, a pane form cannot ask 'Discard changes?'.
- Whether Excel repaints the status bar while ScreenUpdating is off, which an export turns off (ExportEngine.cs:274-275); this decides whether an export can show progress at all.
- How long a 100,000-row export holds Excel's UI thread (ExportEngine.cs:74): not measured here; the export already logs its per-phase timings (ExportEngine.cs:279-319), so one run at the cap answers it.
- Whether Excel's Undo can bring back a sheet the add-in deleted; the overwrite words avoid the claim until it is checked.
- Whether a split button's menu can stay enabled while its button half is disabled (DC-P1 B), and whether SyncManager writes each table atomically.
- How a WinForms pane announces a state change to assistive technology (WCAG 2.2 SC 4.1.3): not studied.

## 6. Words

Source: apps/design-system/content/docs/copywriting.mdx@86c813ec, Supabase's one copy guide, plus the copy rules on the modality, confirmation, toast, interstitial, accessibility and keyboard-shortcut pages. Xadd-in already writes in a voice the owner chose, "professional like Android or Windows": short sentence-case titles that state the outcome, factual second person, contractions, no exclamation marks, no apology, no marketing (Xadd-in/mbiXaddin/Core/UI/CommandDialogCopy.cs:13-17). That agrees with Supabase on every point Supabase states; Supabase says nothing about contractions.

**Where Xadd-in's words live.** C# literals and Core/UI constants; both .resx files hold only the template's sample entries, so there is no localisation layer (Xadd-in/mbiXaddin/Properties/Resources.resx:20-25; Xadd-in/mbiXaddin/mbiXRibbon.resx:20-25). Menu labels and tips also come from data authored in Google Sheets (Xadd-in/mbiXaddin/UI/Commands/RibbonControlService.cs:486-489, :1290-1308). Words already have tests: one phrase may not mean two things on buttons seen together (Xadd-in/tests/UI.Tests/LabelVocabularyTests.cs:9-23), and CommandDialogCopyTests and RequiredUpdateCopyTests pin the dialog words. A ribbon control carries three texts, a label, a ScreenTip (the tip's bold line) and a SuperTip (the body under it), each cut at 1,024 characters (Xadd-in/mbiXaddin/UI/Commands/RibbonButtonApplier.cs:90-110; Xadd-in/mbiXaddin/Core/UI/RibbonButtonView.cs:59-85, :749-750). Office draws all three (P); Supabase governs the words.

### 6.1 Every copywriting rule, applied

In this table a bare `:N` points into copywriting.mdx unless the row names another Supabase file.

| Rule | Ribbon labels, ScreenTips, SuperTips | Dialog titles and buttons | Errors and confirmations | Cls |
|---|---|---|---|---|
| Voice: direct, action-oriented, technical without jargon, pragmatic (:6-15) | No developer words on Release surfaces: a user's sync shows the scope 'Refreshing metadata...' (Xadd-in/mbiXaddin/Infrastructure/Services/Sync/SyncManager.cs:418) and 'Verifying license credentials with secure server...' (Xadd-in/mbiXaddin/UI/Commands/DataCommand.cs:200) | The voice note already says this (CommandDialogCopy.cs:13-17) | The cause in words, not 'Details: {ex.Message}' (Xadd-in/mbiXaddin/UI/Commands/ActionRouter.cs:412-415) | S |
| Buttons are verbs and name the outcome: 'Create table', not 'Table creation'; 'Delete project', not 'Remove' (:17-29) | A call to action is verb + object: 'Check for updates', 'Get reference files'. State labels ('Data Updated') are states, because the ribbon has no other status slot → DC-W3 | 'Send' names neither what nor where (Xadd-in/mbiXaddin/Infrastructure/UI/LicenseActivationDialog.cs:290) → 'Send request'. ModernDialog's fixed OK, Yes and No cannot name outcomes (Xadd-in/mbiXaddin/Infrastructure/UI/ModernDialog.cs:284-288) → §4 DC-C12 | The body explains what [Yes] and [No] do (Xadd-in/mbiXaddin/Infrastructure/Update/UpdateService.cs:540-543) instead of buttons that say it | S; state labels, departure, gap → DC-W3 |
| The primary names the action, never 'Submit'; the secondary reads 'Cancel' (:31-36); an acknowledgement closes with 'Close' (apps/design-system/registry/default/example/alert-dialog-close-only.tsx@86c813ec:21-28) | — | 'Install update' with 'Cancel'. Information dialogs keep 'OK', because the kept MessageBox fallback can say nothing else (Xadd-in/docs/design-system/MBIXADDIN_GLOBAL_MAPPING.md:352) | — | S; 'OK', departure, gap |
| Labels name the field; descriptions state constraints; present tense (:38-62) | SuperTips are descriptions: 'The add-in will sync automatically when you're back online' (DataCommand.cs:475-476) → 'Syncs automatically when you're back online' | 'Choose a plan' is an instruction (LicenseActivationDialog.cs:216) → 'Plan'; 'Device ID (HWID)' (:169) → 'Device ID' | Excel validation messages state the constraint (§5.9) | S |
| Errors say what went wrong, then how to fix it (:64-73) | 'Update check failed — click to retry' does both (RibbonButtonView.cs:595) | CommandDialogCopy.Failed: the title carries the action, the body the cause, then 'Try again in a moment.' (CommandDialogCopy.cs:182-191) | 'An unexpected error occurred while checking for updates. Please try again later.' is the guide's bad example (Xadd-in/mbiXaddin/mbiXRibbon.cs:1147) → W5 | S |
| Be specific: 'Password must be at least 8 characters', not 'Invalid input' (:75-80) | 'Sync Failed' over a partial run (RibbonButtonView.cs:427-428) | — | A 29-digit lower bound in a validation alert (W10) | S |
| No blame, no apology (:82-87) | — | No 'Sorry' or 'Oops' in Xadd-in's C#; the voice note bans apology (CommandDialogCopy.cs:16) | — | S |
| Success says what happened, briefly: 'Changes saved', 'Backup restored' (:89-106) | 'Data Updated' does; 'Synchronized' says nothing specific (RibbonButtonView.cs:177) | 'Update complete' (CommandDialogCopy.cs:165) is the guide's 'Operation completed' → '{Thing} updated': 'Data updated', 'Icons updated' | — | S |
| Tooltips say why, not what, in one sentence at most (:108-124) | ScreenTips repeat the label in title case: 'Add-in Up to Date', 'Action Required: Critical Update' (RibbonButtonView.cs:597-601). The Data SuperTip is a report with an uppercased headline and a rule of dashes (DataCommand.cs:515-545) → DC-W3 | The copy icon's ToolTip 'Copy Device ID' (LicenseActivationDialog.cs:209) names what it does; right for an icon-only control's name | — | S; the SuperTip report, departure, gap → DC-W3 |
| Title case for page names in navigation and document titles (:128-130) | Tab names are destinations: 'RateX', 'Repository', 'Egypt', 'GCC' (Xadd-in/mbiXaddin/mbiXRibbon.Designer.cs:188, :432, :632, :645) | Window captions: 'Log Viewer \| mbiX add-in' (§5.7) | — | S |
| Page descriptions are declarative fragments without a full stop (:132-138) | — | A view's description line, when it has one | — | S |
| Sentence case for section labels and headings; headings name the thing, not the task (:140-154) | Group labels 'Third Parties', 'Hydrocarbon and Energy Hub', 'Codes Library' (mbiXRibbon.Designer.cs:282, :297, :455) → DC-W1 | 'Subscription active' and 'Subscription Expired', seven lines apart (Xadd-in/mbiXaddin/UI/Commands/SubscriptionCommand.cs:176, :183); 'WHAT'S NEW' (RibbonButtonView.cs:530) → 'What's new'; 'License Security' and 'Update Check' name features (Xadd-in/mbiXaddin/Infrastructure/Security/LicenseService.cs:448; mbiXRibbon.cs:1146) | — | S |
| Empty states say what is missing, then how to add it, with the action (:156-172) | 'No notifications', with a SuperTip saying when it lights up (Xadd-in/mbiXaddin/UI/Notifications/NotificationUi.cs:163-169) | 'No plans available — see our website' (LicenseActivationDialog.cs:394) → 'No plans to show', the 'Visit website' button beside it being the action | — | S |
| Loading says what is happening, with the action's verb: 'Save changes' → 'Saving changes...' (:174-191) | 'Check for Updates' → 'Checking Updates...' (W1); 'Loading Data...' (RibbonButtonView.cs:166) | 'Installing…' and 'Loading plans…' use '…' where Supabase's examples use '...' (apps/design-system/registry/default/example/copy-loading-states.tsx@86c813ec:25-33); '●  Loading...' → 'Loading {table}...', 'Exporting...' → 'Exporting {table}...' (Xadd-in/mbiXaddin/UI/TaskPane/Views/DataExplorerPanel.cs:125, :415) (dev) | — | S |
| Confirmations state the consequence, never a bare 'Are you sure?', in the active voice (:193-209) | — | — | 'Excel is Running' and 'Unsaved Work Detected' (W6, W7); 'Automatic restart could not be completed.' (Xadd-in/mbiXaddin/UI/Commands/UpdateCommand.cs:420-421) → 'Excel couldn't restart.' | S |
| No marketing words ('Easily', 'Powerful'), no vague verbs ('Manage', 'Handle') (:211-227) | 'with secure server' (DataCommand.cs:200) adds nothing | — | — | S |
| Sentence case for all UI text; product names spelled one way (:229-235) | Ribbon case → DC-W1 | The product reads 'mbiX add-in' (Xadd-in/mbiXaddin/Core/Identity.cs:39), 'mbiX Add-in' (LicenseActivationDialog.cs:550) and 'MBI' (Xadd-in/mbiXaddin/UI/TaskPane/Views/LogViewerPanel.cs:1607) → Identity.Product everywhere, the owner's own rule (CommandDialogCopy.cs:26-28) | — | S |
| Bold only when needed; inline code for technical terms; no italics; no '!' unless critical (:237-242) | Ribbon and WinForms text has no bold or code runs, so technical terms stay plain words. Notification rows carry cross and triangle marks as characters (NotificationUi.cs:294-297), where Supabase draws state with StatusIcon (packages/ui/src/components/StatusIcon.tsx@86c813ec:9-27) | No '!': the account card dropped its exclamation mark (SubscriptionCommand.cs:166-169) | — | S; inline code, departure, gap |
| The checklist: an action verb, specific, finishable without reading more, no marketing, sentence case, one sentence (:244-253) | Becomes assertions beside LabelVocabularyTests: sentence case, no '!', loading labels end with '...'; the same check runs on labels authored in the data, at sync time | The same assertions over CommandDialogCopy | — | S |
| The header and the confirm button repeat the entry point's action (apps/design-system/content/docs/ui-patterns/modality.mdx@86c813ec:25) | — | 'Notification' titles every notice (NotificationUi.cs:316-318) → the notice's own title; 'Export' titles every Data Explorer message (DataExplorerPanel.cs:410, :425, :464, :472) (dev) | — | S |
| 'Keep editing' returns, 'Discard changes' discards, and Cancel is never destructive (modality.mdx:89-97; apps/studio/components/ui-patterns/Dialogs/DiscardChangesConfirmationDialog.tsx@86c813ec:29-33) | — | For the first editable form: 'Discard changes?' with [Discard changes] `danger` and [Keep editing] | — | S |
| Confirm and cancel labels describe each outcome (apps/design-system/content/docs/fragments/confirmation-modal.mdx@86c813ec:68) | — | — | Blocked by fixed captions (ModernDialog.cs:284-288) → §4 DC-C12 | S |
| Toast error copy is specific and gives the next step (apps/design-system/content/docs/components/sonner.mdx@86c813ec:74) | A failed run's status line: 'Data sync failed: {cause}', the guide's '{what} failed: {cause}' shape (:80, :87). Today 'Sync Failed' and the raw message, a line that never draws (§5.8) | — | — | S |
| Titles and primary actions follow Verb → Thing; the title stays the same across states; 'sign in', not 'login' (apps/design-system/content/docs/ui-patterns/connect-interstitials.mdx@86c813ec:262-268) | The 'Setup' group keeps its label while its button changes (§5.13) | The licence dialog's 'This device isn't activated yet' (LicenseActivationDialog.cs:156) → 'Activate mbiX add-in', with 'Send request' as its primary | — | S |
| Icon-only controls get an accessible name; a dialog's close is 'Close' (apps/design-system/content/docs/accessibility.mdx@86c813ec:133-169; packages/ui/src/components/shadcn/ui/dialog.tsx@86c813ec:122) | — | The painted close needs the name 'Close'; the copy icon's is 'Copy Device ID'; missing names are known debt (MBIXADDIN_GLOBAL_MAPPING.md:270) | — | S |
| Shortcuts render as 'Ctrl S', in an accessory slot, never inside a label (apps/design-system/content/docs/components/keyboard-shortcut.mdx@86c813ec:9-11, :25-60) | None exist; ribbon KeyTips are Office's | — | — | S; KeyTips P |
| 'Set up' is the verb; 'Setting up …' is a live status beside a spinner (:144; apps/studio/components/layouts/ProjectLayout/BuildingState.tsx@86c813ec:69-77) | 'Setting Up mbiX...' (RibbonButtonView.cs:687) → 'Setting up...' in the 'Setup' group (W3). The noun is one word, 'Setup'; Supabase spells the noun both ways | — | 'Retry setup' after a failure (§5.13) | S |

### 6.2 Words Supabase leaves open

| Topic | Supabase | Xadd-in today | Cls |
|---|---|---|---|
| US or UK spelling | No rule; its UI strings use US forms, 'Create new organization' (apps/design-system/content/docs/ui-patterns/connect-interstitials.mdx@86c813ec:198), while its prose mixes 'color' and 'colour' (apps/design-system/content/docs/accessibility.mdx@86c813ec:77) | Labels say 'License' (RibbonButtonView.cs:144-145), tips and dialogs 'licence' (RibbonButtonView.cs:392-393; DataCommand.cs:384). Across mbiXaddin's C# string literals, logs included: 83 'license' against 17 'licence' | N → DC-W2 |
| Dates, times and numbers | No rule; the code ships three date formats (apps/design-system/content/docs/ui-patterns/charts.mdx@86c813ec:208; packages/ui-patterns/src/TimestampInfo/index.tsx@86c813ec:57-68) | About 15 format calls in five shapes, among them 'dd MMM, hh:mm tt' (DataCommand.cs:481; UpdateCommand.cs:440), 'yyyy-MM-dd HH:mm' (NotificationUi.cs:312), 'HH:mm' (NotificationUi.cs:297), 'dd MMMM yyyy' (SubscriptionCommand.cs:355), 'dd MMM, HH:mm' (DataExplorerPanel.cs:332). These follow the thread culture, so on an ar-SA machine an expiry date can come out in the Umm al-Qura calendar inside an English sentence; EtlStyles already guards this with the invariant culture (Xadd-in/mbiXaddin/UI/TaskPane/EtlStyles.cs:826-841) | N → DC-W2 |
| Copy feedback | No rule; components disagree, 'Copy' → 'Copied' held 1000 to 3000 ms (packages/ui-patterns/src/DataInputs/Input.tsx@86c813ec:49-58) | The copy icon flashes, with no words (LicenseActivationDialog.cs:534) | N → DC-W2 |
| Arabic and bilingual text | No i18n page; NavMenu fixes `dir='ltr'` (packages/ui/src/components/NavMenu/index.tsx@86c813ec:15-40) | Group labels 'English \| Arabic' and two Arabic-only labels (mbiXRibbon.Designer.cs:470, :591, :622); ModernDialog mirrors Arabic text but keeps English captions (Xadd-in/mbiXaddin/Infrastructure/UI/DialogHelper.cs:71-73; ModernDialog.cs:284-288) | N → DC-W2 |

### 6.3 Ten strings that break a rule

Each row breaks an S rule of §6.1, so these rows are examples, not classified rows. All ten reach a Release user.

| # | Where | Current | Rule broken | Corrected |
|---|---|---|---|---|
| W1 | Xadd-in/mbiXaddin/Core/UI/RibbonButtonView.cs:462, :466 | 'Checking Updates...' while the idle label reads 'Check for Updates' | Match the action verb (copywriting.mdx@86c813ec:186-191); sentence case (:231) | 'Checking for updates...', idle 'Check for updates'. Each label is also an icon key, so the rename waits on DC-W1 |
| W2 | RibbonButtonView.cs:463, :553-554 | 'Installing Update...' on the ribbon; the pane's 'Install Update' button turns into 'Installing…' | One state, one name; the loading label repeats verb and object and ends '...' (copywriting.mdx@86c813ec:186-191; apps/design-system/registry/default/example/copy-loading-states.tsx@86c813ec:25-33) | 'Installing update...' on both; the button 'Install update' |
| W3 | RibbonButtonView.cs:687, :758 | 'Setting Up mbiX... [■■■■□□□□□□] 40%' | Sentence case, 'Set up authentication' (copywriting.mdx@86c813ec:144); the product name spelled one way (:233-235; Xadd-in/mbiXaddin/Core/Identity.cs:39) | In the 'Setup' group: 'Setting up... [■■■■□□□□□□] 40%', ScreenTip 'Set up mbiX add-in'. If it stays in 'mbiX add-in': 'Setting up mbiX add-in...' |
| W4 | RibbonButtonView.cs:930 (family :910-991) | 'Get Assets', 'Assets Ready', 'Checking Assets...', '3 Assets Updated' | The owner's own rule, 'Reference files, never assets' (Xadd-in/mbiXaddin/Core/UI/CommandDialogCopy.cs:29-30); technical without jargon (copywriting.mdx@86c813ec:14) | 'Get reference files', 'Reference files ready', 'Checking reference files...', '3 files updated'. These icons key on states, not labels (RibbonButtonView.cs:822-832), so nothing else moves |
| W5 | Xadd-in/mbiXaddin/mbiXRibbon.cs:1146-1147 | Title 'Update Check'; body 'An unexpected error occurred while checking for updates. Please try again later.' | The guide's bad examples, 'An error occurred' and 'Something went wrong. Please try again.' (copywriting.mdx@86c813ec:70-73); a title that names the feature (:148-154) | Through CommandDialogCopy.Failed: 'Couldn't check for updates' / 'mbiX add-in couldn't check for updates. {cause} Try again in a moment.' |
| W6 | Xadd-in/mbiXaddin/UI/Commands/UpdateCommand.cs:352-356 | 'Unsaved Work Detected' / 'You have new unsaved workbooks that will be lost if you continue. Would you like to save them before restarting?' [Yes] [No]: Yes stops, No restarts, and Enter answers No | State the consequence and name the action (copywriting.mdx@86c813ec:193-209); labels describe outcomes (apps/design-system/content/docs/fragments/confirmation-modal.mdx@86c813ec:68); Cancel stays non-destructive (apps/design-system/content/docs/ui-patterns/modality.mdx@86c813ec:97) | 'Restart Excel without saving?' / 'Restarting now closes the new workbooks you haven't saved, and loses what is in them.' / [Restart without saving] `danger` · [Cancel], which holds Enter |
| W7 | Xadd-in/mbiXaddin/Infrastructure/Update/UpdateService.cs:539-544 | 'Excel is Running' over a body that lists '[Yes] Force close… [No] Proceed anyway… [Cancel] Abort' | AlertDialog takes one paragraph and no lists (apps/design-system/content/docs/components/alert-dialog.mdx@86c813ec:109); labels describe outcomes (confirmation-modal.mdx@86c813ec:68); sentence case | 'Close the other Excel windows?' / 'Other Excel windows are open. Closing them loses their unsaved work; installing with them open can fail.' / [Close them and update] `danger` · [Update anyway] · [Cancel] (as §4 DC-C12) |
| W8 | Xadd-in/mbiXaddin/Infrastructure/Security/LicenseService.cs:446-448 | Title 'License Security'; body 'Unable to verify license: {error} Please check your internet connection.' | A title that names a feature (copywriting.mdx@86c813ec:148-154); a fix that must fit the cause, and here a raw error (:64-80) | Through CommandDialogCopy.Failed: 'Couldn't verify your license' / 'mbiX add-in couldn't verify your license. {cause, in words} Try again in a moment.' |
| W9 | Xadd-in/mbiXaddin/UI/Commands/ActionRouter.cs:412-415 | Title 'Export Failed'; body "Failed to export '{key}' to Excel. Details: {ex.Message}", where {key} is an internal 'ENTITY\|VIEW' key | Technical without jargon (copywriting.mdx@86c813ec:14); what went wrong, then the fix (:64-73); sentence case (:231) | 'Couldn't export Material prices' / '{cause, in words}. {next step}', e.g. 'The workbook is protected. Unprotect it, then export again.' The table's display name, never its key |
| W10 | Xadd-in/mbiXaddin/Infrastructure/Engines/ExportEngine.cs:889-901 | 'Value must be between -79228162514264337593543950335 and 100.' when only a maximum is set, because the missing bound falls back to decimal.MinValue | Be specific about the problem: 'Maximum 255 characters', 'Password must be at least 8 characters' (copywriting.mdx@86c813ec:54, :79) | 'Must be 100 or less' (maximum only), 'Must be 0 or more' (minimum only), 'Must be from 0 to 100' (both). The alert's title already names the column (ExportEngine.cs:900) |

### 6.4 Decision candidates

#### DC-W1 · Case on the ribbon

Supabase uses sentence case for all UI text and title case only for page names in navigation and document titles (copywriting.mdx@86c813ec:128-130, :140-146, :229-232). Xadd-in's ribbon uses title case ('Check for Updates', 'Up to Date', 'Third Parties'), plus designer defaults the runtime overwrites ('add-in Version', 'icon Version', mbiXRibbon.Designer.cs:333, :339). Every state label is also its icon's key in icons_map.json, and an unknown key silently shows the default icon (RibbonButtonView.cs:136-140). The sibling product bars Office from governing anything Supabase covers (ScrapeX/docs/DESIGN-SYSTEM-SOURCES.md:260).

| Option | Effort | Risk | Impact | Maintenance |
|---|---|---|---|---|
| **A.** Sentence case for every group label, control label, ScreenTip and SuperTip; title case only for tab names, which are destinations. First move the icon lookup off the label onto explicit state keys, as the first-run caption, the asset button and the notifications menu already do (RibbonButtonView.cs:695, :810-832), then rename | Medium: icons_map.json keys, LabelVocabularyTests, StateIconCoverageTests | Medium, held by StateIconCoverageTests (Xadd-in/tests/Icon.Tests/StateIconCoverageTests.cs:11-22). The manifest is downloaded (Xadd-in/mbiXaddin/Core/UI/BootPresentation.cs:7-8), so if older installs read the same file, its old keys stay until they update | Four state buttons, Designer labels, the icon manifest | Lower: words change without touching icons |
| B. Title case on the ribbon only, sentence case everywhere else. It would match Office's own commands, by observation: no Office source was opened | Small: fix the odd defaults | Low | Designer | Low, but two rules |
| C. Leave as is | None | Low | — | Mixed case stays |

Why A: Supabase covers case, so a departure needs a reason, and the only one on offer, "match Office", is unsourced. Decoupling icons from words is also what the owner's DRY rule asks for. **Before:** the update button reads 'Check for Updates', then 'Checking Updates...', two phrasings in title case, and renaming either would blank its icon. **After A:** 'Check for updates', then 'Checking for updates...', and the icon follows the state, not the words.

#### DC-W2 · House rules where Supabase is silent

Spelling, dates and times, copy feedback, and Arabic text (§6.2).

| Option | Effort | Risk | Impact | Maintenance |
|---|---|---|---|---|
| **A.** One named source per gap: US spelling, as Supabase's UI strings and Xadd-in's labels already lean ('license'); one invariant English date and time formatter in Core/UI with one date shape and one time shape (today's majority is 'dd MMM, hh:mm tt'), Gregorian with English month names as EtlStyles already does; 'Copy' → 'Copied', the majority form in Supabase's components; 'English \| Arabic' only where the data itself is bilingual, with no translation layer until one is asked for | Small to medium: about 17 'licence' literals, about 15 date format calls (several of them dev), a formatter and its tests | Low: tests pin some of these words (CommandDialogCopyTests, RequiredUpdateCopyTests) | Core/UI copy, five commands | Low: one formatter |
| B. UK spelling ('licence', as the dialogs and SyncManager tell the user), with the same formatter | Small to medium: about 83 literals, many of them logs | Low | Labels, which are icon keys (DC-W1) | Low |
| C. Leave it to each call site | None | Medium: an ar-SA machine can print an Umm al-Qura expiry date in an English sentence (SubscriptionCommand.cs:352-355) | — | Drift |

Why A: one source of truth per kind of word, and the calendar edge is already solved once, in EtlStyles.cs:826-841. **Before:** the account card prints 'Expires: …' in the thread culture's calendar, while the update button's tip says 'dd MMM, hh:mm tt' and a notification row '[HH:mm]'. **After A:** one formatter gives the same English, Gregorian date and time everywhere, whatever the Windows locale.

#### DC-W3 · What ScreenTips and SuperTips say

Supabase: a tooltip says why, in one sentence (copywriting.mdx@86c813ec:108-124), and a button names its action (:17-36). Xadd-in's state buttons put the state in the label (RibbonButtonView.cs:22-53), the ScreenTip repeats it in title case (RibbonButtonView.cs:587-606), and the Data SuperTip is a report: an uppercased headline, 35 dashes, and 'SOURCE BREAKDOWN:' columns aligned with spaces (DataCommand.cs:505-545).

| Option | Effort | Risk | Impact | Maintenance |
|---|---|---|---|---|
| **A.** Label = the state, kept because the ribbon has no other status slot. ScreenTip = the command, verb + object ('Sync data'). SuperTip = one sentence of state and next step, then at most a few counts in sentence case ('3 sources updated, 12 unchanged'), no uppercase headings. Departure from 'one sentence', gap: hovering is the only way to read the last result without running again, since a click starts a new run | Medium: four views, the SuperTip builders, tests | Low | RibbonButtonView, DataCommand, IconCommand, UpdateCommand, SubscriptionCommand | Low |
| B. Supabase to the letter: one sentence everywhere; the counts only in the click's dialog, which already lists them (DataCommand.cs:399-413) | Small | Low | Same | Lowest: counts in one place |
| C. As today | None | Low | — | The report drifts from the labels |

Why A: the counts are worth a hover, and everything else follows Supabase. **Before:** after a sync, hovering the Data button shows 'DATA UPDATED', a row of dashes and space-aligned columns that line up only in a monospaced font. **After A:** ScreenTip 'Sync data'; SuperTip 'Updated 2 minutes ago. 3 sources updated, 12 unchanged. Click to sync again.'

### 6.5 Unresolved

- Office's own ribbon case: no Office source was opened, so DC-W1 B rests on observation only.
- Whether Excel's thread culture follows the Windows regional format; the Umm al-Qura edge in DC-W2 depends on it.
- Arabic dialogs: ModernDialog mirrors Arabic text but keeps English captions; whether any Release dialog shows Arabic text is not established.
- The tab name 'RateX' against the product name 'mbiX add-in' (mbiXRibbon.Designer.cs:188; Identity.cs:39): which one the user is meant to know.
- Whether a dialog should show the raw error at all, as ErrorDisplay does in a mono block (packages/ui-patterns/src/ErrorDisplay/ErrorDisplay.tsx@86c813ec:45-85), or keep it in the log.
- Whether the owner's vocabulary decisions of 2026-08-08 (CommandDialogCopy.cs:19-30) stand as owner preferences now that Supabase is the single reference; DC-P4 asks about one of them.
