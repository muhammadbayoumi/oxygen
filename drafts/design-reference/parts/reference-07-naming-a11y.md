## 7. Naming and code organization

This section is the naming authority for the reference. The other sections use Supabase's own names: CSS custom properties (`--muted-foreground`), component types (`AlertDialog`), prop values (`variant="danger"`, `size="tiny"`) and animation names. §7.8 says how each becomes a C# name in Xadd-in, and §7.10 is the lookup table every other section defers to for C# names. §7.1–§7.7 record what Supabase does at the pin; §7.8–§7.12 propose Xadd-in's counterpart. Nothing is decided: the choices the evidence leaves open are DC-N1 to DC-N5 (§7.13), and nothing is built before the owner approves.

**Classes.** **S** Supabase covers it. **G** Supabase is silent and a named source covers it: a platform guideline, or Xadd-in's own written or coded convention, cited. **N** no source is chosen yet, so it is a decision candidate. **P** Office or Windows owns it (Xadd-in/docs/design-system/MBIXADDIN_GLOBAL_MAPPING.md:324-343), and the row says what Supabase still governs.

### 7.1 Supabase's taxonomy

| Element | Supabase at the pin | What the port takes | Cls |
|---|---|---|---|
| Three tiers | Atoms are single-purpose primitives on shadcn/ui, imported from `ui`. Fragments are ready-made composites (dialogs, empty states, forms, layout, navigation, data viz), imported from `ui-patterns`. UI patterns are guideline pages for whole sections (apps/design-system/content/docs/components/introduction.mdx@86c813ec:6-10; apps/design-system/content/docs/fragments/introduction.mdx@86c813ec:6-10; apps/design-system/content/docs/ui-patterns/introduction.mdx@86c813ec:6-17) | Atoms = owner-drawn WinForms primitives. Fragments = composed dialogs and panes. Patterns = guideline pages under Xadd-in/docs/design-system | S |
| One word, three meanings | `ui-patterns` names the fragment package, the guideline docs section and a Studio folder (apps/design-system/content/docs/fragments/introduction.mdx@86c813ec:10; apps/design-system/content/docs/ui-patterns/introduction.mdx@86c813ec:2-3; apps/design-system/content/docs/ui-patterns/modality.mdx@86c813ec:104) | Two words: "fragment" for code, "pattern" for guideline pages | S |
| Docs and code disagree | 59 atom, 26 fragment and 9 pattern docs; the patterns index lists 6 of the 9; carousel and pagination have no implementation; the InfoTooltip doc imports from `ui`, but the file is in ui-patterns (apps/design-system/content/docs/ui-patterns/introduction.mdx@86c813ec:10-15; apps/design-system/registry/examples.ts@86c813ec:304-339; packages/ui-patterns/src/info-tooltip.tsx@86c813ec:41). 44 of 59 atom docs still show shadcn's `@/components/ui/…` path (apps/design-system/content/docs/components/button.mdx@86c813ec:13) | Names come from packages/ui and packages/ui-patterns, never from a doc snippet | S |
| Ownership | Components are copied, not installed, and a component's design is kept apart from its implementation (apps/design-system/content/docs/index.mdx@86c813ec:16-20) | Xadd-in owns its port. No Supabase code ships; values are transcribed and attributed (§7.12) | S |

### 7.2 Files and exports

| Element | Supabase at the pin | Cls |
|---|---|---|
| shadcn atoms | One kebab-case file exporting a PascalCase family that shares the root: alert-dialog.tsx exports AlertDialog, AlertDialogTrigger … AlertDialogCancel (packages/ui/src/components/shadcn/ui/alert-dialog.tsx@86c813ec:388-399) | S |
| Supabase-authored atoms | A PascalCase folder with Name.tsx and an index barrel, `export * from './Button'` (packages/ui/src/components/Button/index.tsx@86c813ec:1). A legacy duplicate says so in JSDoc and names its successor (packages/ui/src/components/shadcn/ui/text-area.tsx@86c813ec:8) | S |
| Fragments | PascalCase folders with index.tsx, or Name/Name.tsx with Name.constants.ts and Name.types.ts beside it; a family shares a folder (Dialogs/ConfirmationModal.tsx); no root barrel (apps/design-system/registry/fragments.ts@86c813ec:10-27; packages/ui-patterns/src/Admonition/Admonition.constants.ts@86c813ec:1-3) | S |
| Exports | Named exports; forwardRef parts set displayName (packages/ui/src/components/Button/Button.tsx@86c813ec:275-277). Studio's README forbids default exports (apps/studio/components/README.md@86c813ec:38), yet 209 of 1,745 Studio files keep one | S |
| Compound parts | An internal XRoot exported as X; slots carry the parent's prefix (PageHeaderTitle, PageHeaderAside) and mark themselves with a kebab-case `data-slot` (packages/ui-patterns/src/PageHeader/index.tsx@86c813ec:44-65,270-280) | S |
| Constants | SCREAMING_SNAKE_CASE: DIALOG_PADDING_Y_SMALL, SIZE_VARIANTS, TYPE_TO_VARIANT (packages/ui/src/components/shadcn/ui/dialog.tsx@86c813ec:11-15; packages/ui/src/components/Button/Button.tsx@86c813ec:8; packages/ui-patterns/src/Admonition/Admonition.constants.ts@86c813ec:3-14) | S |
| Icons | A kebab-case SVG becomes a PascalCase component: my-new-icon.svg → MyNewIcon (apps/design-system/content/docs/icons.mdx@86c813ec:54,79) | S |
| Sidecars | A component with coupled constants, utils or types gets a folder: Name.tsx, Name.constants.ts, Name.utils.ts, Name.types.ts, index; otherwise one file (apps/studio/components/README.md@86c813ec:13-27) | S |
| Feature code | Studio's interfaces/ is organised by feature, 54 folders. Files are <Verb><Object><Kind> or <Object><Kind> (CreateBucketModal.tsx, NewBucketButton.tsx) with feature sidecars (Storage.constants.ts). Kind suffixes across Studio: Modal 84, Dialog 46, Button 46, Panel 40, Form 38, Sheet 30 (apps/studio/components/README.md@86c813ec:7-8; apps/studio/components/interfaces/Storage@86c813ec, directory listing) | S |

### 7.3 Props

| Element | Supabase at the pin | Port note | Cls |
|---|---|---|---|
| The style axis is `variant` | primary · default · secondary · outline · dashed · link · text · danger · warning (packages/ui/src/components/Button/Button.tsx@86c813ec:29-95). `type` is the HTML button type, default 'button' (:200); the comment about `htmlType` is stale (:173-174) | the axis is `Variant` | S |
| Planned renames | danger may become destructive, text may become ghost, and default may become the default value (apps/design-system/content/docs/components/button.mdx@86c813ec:52-106) | DC-N2 | S |
| "default" means three things | Button's `default` is the neutral bordered style, but a Button with no variant renders `primary` (Button.tsx@86c813ec:38-44,193). The shadcn Button's `default` is the brand fill and also its default (packages/ui/src/components/shadcn/ui/button.tsx@86c813ec:15,29-32). Alert and Badge use `default` for neutral (packages/ui/src/components/shadcn/ui/alert.tsx@86c813ec:16-17; packages/ui/src/components/shadcn/ui/badge.tsx@86c813ec:11) | In C#, a member named `Default` always means the neutral style; a control's default value is set explicitly (R3) | S |
| Size names | Supabase-authored parts spell sizes out: tiny · small · medium · large · xlarge, with xxlarge and xxxlarge in Button's icon map; shadcn parts abbreviate (default · sm · lg · icon), and Sheet adds xl · xxl · full (Button.tsx@86c813ec:126-133; packages/ui/src/components/shadcn/ui/dialog.tsx@86c813ec:78-88; packages/ui/src/components/shadcn/ui/sheet.tsx@86c813ec:77-85). Defaults: Button tiny, Input small, Dialog medium, AlertDialog small (Button.tsx@86c813ec:192; packages/ui/src/components/shadcn/ui/input.tsx@86c813ec:31; packages/ui/src/components/shadcn/ui/alert-dialog.tsx@86c813ec:132-142) | the spelled-out vocabulary only | S |
| Behaviour props | `loading` puts a spinner in the left slot, forces disabled and hides iconRight; `icon` fills the left slot; `iconRight`; `block` (full width); `rounded`; `asChild`; `disabled` is also a style (Button.tsx@86c813ec:97-112,180-186,206-214,242-267). `iconLeft` alone renders nothing, because the slot renders only when loading or icon is set (:208) | port Loading, Icon, IconRight, Block; drop iconLeft | S |
| Intent words | Button says danger; Alert, Badge and ConfirmationModal say destructive. ConfirmationModal maps default · destructive · warning onto Button primary · danger · warning. Admonition takes `type` with 8 values that collapse onto Alert's 3 variants (alert.tsx@86c813ec:16-20; packages/ui-patterns/src/Dialogs/ConfirmationModal.tsx@86c813ec:152-154; packages/ui-patterns/src/Admonition/Admonition.constants.ts@86c813ec:3-12) | each enum keeps its own component's words (DC-N2) | S |
| Open state | Legacy fragments take `visible` with onConfirm / onCancel; Radix atoms take `open` with onOpenChange (ConfirmationModal.tsx@86c813ec:21-35; apps/design-system/content/docs/ui-patterns/modality.mdx@86c813ec:112-117) | WinForms owns modality: ShowDialog and DialogResult, so there is no open prop to port. Supabase still governs which dialog type is used (§4 DC-C12) and its words | P |
| Events and label props | Events are mostly on<Event>, with handle<Event> exceptions (packages/ui-patterns/src/CodeBlock/CodeBlock.tsx@86c813ec:86-87). Text props end in Label in the dialog fragments (confirmLabel, cancelLabel, confirmLabelLoading) and in Text in SidePanel (ConfirmationModal.tsx@86c813ec:27-31; packages/ui/src/components/SidePanel/SidePanel.tsx@86c813ec:37-40) | C# events follow .NET (an `EventHandler` named for what happened). Label properties end in `Label`: ConfirmLabel, CancelLabel, ConfirmLabelLoading | S |
| Booleans | `loading` and `isLoading` both exist; Dialog takes `hideClose` while Sheet takes `showClose` (dialog.tsx@86c813ec:97; sheet.tsx@86c813ec:160-165) | one affirmative name per concept, as .NET's guidelines ask: `Loading`, `ShowClose` | S |

### 7.4 The variant mechanism

| Element | Supabase at the pin | WinForms counterpart | Cls |
|---|---|---|---|
| cva | `cva(base, {variants, defaultVariants, compoundVariants})` in 19 files of packages/ui and 5 of ui-patterns; prop types come from `VariantProps<typeof x>`; Sheet crosses side × size with compoundVariants (Button.tsx@86c813ec:3-13; sheet.tsx@86c813ec:67-158) | one enum per axis, and one style table per component keyed by those enums. The table is the only place a variant's colours and sizes live | S |
| One shared size map | SIZE_VARIANTS is spread into Button, Input, Select and MultiSelect (Button.tsx@86c813ec:100-102; input.tsx@86c813ec:12-27; packages/ui/src/components/shadcn/ui/select.tsx@86c813ec:31-39) | one `ControlSize` height table shared by the button and the field shells | S |
| Exported helpers | `buttonVariants` styles a link as a button; `alertVariants` serves custom wrappers (apps/design-system/content/docs/components/button.mdx@86c813ec:22-29; apps/design-system/content/docs/components/alert.mdx@86c813ec:36) | the style table is public, so another control can paint as a button | S |
| Constant names | 40 cva constants: 20 camelCase xVariants, 16 PascalCase XVariants, 4 others (input.tsx@86c813ec:12; packages/ui/src/components/TreeView/TreeView.tsx@86c813ec:25; packages/ui/src/components/shadcn/ui/navigation-menu.tsx@86c813ec:46) | no majority to follow, so C# names the table `<Component>Styles` | S, departure (gap) |
| Where defaults live | shadcn atoms use defaultVariants. Button's defaultVariants block sits inside `variants`, so cva ignores it; the real defaults come from destructuring: size 'tiny', variant 'primary' (Button.tsx@86c813ec:113-119,192-193) | every control states its default; none relies on an enum's zero value | S |
| Other mechanisms | a lookup map (TYPE_TO_VARIANT), conditional cn(), and data-* hooks such as data-size and data-[state=open] (Admonition.constants.ts@86c813ec:3-12; Button.tsx@86c813ec:225) | lookup tables carry over; data-* has no WinForms analogue | S |
| The caller's class wins | `cn(variants, className)`: className comes last and wins, locked by a regression test (Button.tsx@86c813ec:230; apps/studio/components/ui/CodeEditor/CodeEditor.test.tsx@86c813ec:10-13) | no per-call colour override: a view chooses a variant, never a colour (§7.11) | S, departure (study-backed: §7.11 counts 61 colour constructors and 193 CSS colours in view code, which is how per-call overrides accumulate) |

### 7.5 The token-naming grammar

| Element | Supabase at the pin | Port rule | Cls |
|---|---|---|---|
| The grammar the docs teach | Primitives background, foreground, border, brand, warning, destructive. foreground DEFAULT, -light, -lighter, -muted; background -surface-100/200/300, -alternative, -overlay, -control, -button; border -secondary, -alternative, -overlay, -control, -strong, -stronger, -button, -button-hover; brand, warning and destructive steps 200–600 plus DEFAULT (apps/design-system/content/docs/tailwind-classes.mdx@86c813ec:14-21,31,87-190) | not used for new names (next row) | S |
| Those names are legacy | compat.css calls them backwards-compatibility aliases: "Nothing new should reference them", and entries are deleted as callers move (packages/ui/build/css/source/compat.css@86c813ec:1-11). foreground-light → muted-foreground; foreground-lighter and foreground-muted → tertiary-foreground; surface-100 → card; border-strong and border-control → input; border-button-hover → border-stronger (:15-55) | C# names follow the semantic tokens | S |
| The semantic grammar | A role and its ink, in pairs: background/foreground, card, popover, primary, secondary, tertiary, muted, accent, warning, destructive and info, each with a -foreground; plus field, control-raised, border, input, ring, border-{destructive, warning, info, brand} and border-control-hover (packages/ui/build/css/source/semantic.css@86c813ec:144-266) | the C# member set (§7.10) | S |
| Compat-only tokens | --border-overlay and --border-stronger have formulas only in compat.css (compat.css@86c813ec:45-53) | kept under those names: no semantic name exists for them | S |
| -default, -hover, steps | -default marks the DEFAULT member and is dropped from the utility (`--brand-default` → `bg-brand`); -hover marks hover; steps run 200–600 (packages/ui/build/css/themes/light.css@86c813ec:37-59; packages/config/css/theme.css@86c813ec:62-81) | the C# name keeps the suffix (BrandDefault), so `--primary` and brand never blur. light.css comments `--warning-default` out (:48), so no WarningDefault member exists | S |
| Shorthands | text-muted, bg-surface-100 and border-strong come from Tailwind v4 namespaces (--text-color-*, --background-color-*, --border-color-*). The documented bare `bg-surface` is never generated (tailwind-classes.mdx@86c813ec:43-51; theme.css@86c813ec:297-357) | not ported: one C# name per token | S |
| Radix scales | `--color-{hue}-{100…1200}`; `scale` is slate in light and gray in dark. color-usage.mdx's `--colors-{name}{1..12}` matches no file (packages/config/css/colors.css@86c813ec:1-30; apps/design-system/content/docs/color-usage.mdx@86c813ec:75-78) | not ported until a chart needs one | S |
| Deprecated names | --color-border-* used outside borders is "discouraged and deprecated"; bare `bg` is only an alias of bg-default (theme.css@86c813ec:322-335; packages/config/css/utilities.css@86c813ec:7-14) | not ported | S |
| Typography names | heading-title, heading-subSection, text-subTitle, text-code-inline mix kebab and camel; text-default is both a type style and a colour (packages/config/typography.css@86c813ec:2-51; theme.css@86c813ec:353) | C# type roles take the size step names (TextXs …); §2.4 maps them | S |
| Stale doc claims | tokens are said to be exported from Figma by packages/ui/internals/tokens, which does not exist, and written as hsl(--background-default), while the pin uses oklch (tailwind-classes.mdx@86c813ec:23,70) | read the CSS, not the prose | S |

### 7.6 Composition and reuse

| Element | Supabase at the pin | Xadd-in counterpart | Cls |
|---|---|---|---|
| Folder roles | layouts/ holds page structure; interfaces/ holds components coupled to one interface; ui/ holds components reused across pages (apps/studio/components/README.md@86c813ec:5-11). There is no import-direction rule, and 60 ui/ files import interfaces/ | Infrastructure/UI (reused), UI/TaskPane/Views (one interface each), HostControl and TaskPaneManager (layout) | S |
| Component template | `interface ComponentAProps` and a named export (README.md@86c813ec:29-42) | public API carries XML doc comments (Xadd-in/mbiXaddin/GUIDE/mbiXaddin — Conventions & Coding Rules.md:636) | S |
| Wrappers keep the public name | TextConfirmModalWrapper.tsx exports TextConfirmModal, which adds a feature flag (apps/studio/components/ui/TextConfirmModalWrapper.tsx@86c813ec:3-7) | in C# the file name equals the type name, so a wrapper takes a name of its own | S, departure (study-backed: UpdateRequiredView.cs holds class SimpleUpdateView, Xadd-in/mbiXaddin/UI/TaskPane/Views/UpdateRequiredView.cs:33) |
| Use the shared fragment | FormItemLayout over hand-composed fields; Admonition over Alert, "if in doubt, stick with Admonition"; DiscardChangesConfirmationDialog with no custom wrapper (apps/design-system/content/docs/ui-patterns/forms.mdx@86c813ec:47; apps/design-system/content/docs/fragments/admonition.mdx@86c813ec:16; apps/design-system/content/docs/fragments/confirmation-modal.mdx@86c813ec:65) | DialogHelper stays the one way into a dialog; Rule 8's IRibbonItemDescriptor is the same rule for ribbon items (Conventions & Coding Rules.md:420-464) | S |
| One focus recipe | prefer focus-ring and focus-inset to copied class stacks (apps/design-system/content/docs/accessibility.mdx@86c813ec:32,79) | one focus painter that every owner-drawn control calls (§8.5) | S |
| When not to share | Data Table has no shared component, because its composition depends on the use case (apps/design-system/content/docs/ui-patterns/tables.mdx@86c813ec:60-70) | the wrong abstraction is a finding too (Xadd-in/mbiXaddin/GUIDE/DRY.md:232; ScrapeX/CLAUDE.md:26-33) | S |

### 7.7 Test conventions

| Element | Supabase at the pin | Xadd-in counterpart | Cls |
|---|---|---|---|
| Where tests live | Name.test.tsx beside Name.tsx: 7 in packages/ui, 25 in ui-patterns, 325 in Studio; 3 of 49 shadcn atoms have one (packages/ui/src/components/Button/Button.test.tsx@86c813ec:5) | tests/<Area>.Tests projects, xUnit 2.9.2 on net8 (Xadd-in/tests/UI.Tests/UI.Tests.csproj:4,13); pure sources are file-linked in, because the VSTO project cannot be referenced (Xadd-in/tests/TESTING.md:37-58) | S, departure (gap: a net48 VSTO project cannot sit beside its tests) |
| Stack and naming | vitest, @testing-library/react and user-event; `describe('#Button')` with `it('should …')` beside plain behaviour sentences (Button.test.tsx@86c813ec:1-3,21-22; packages/ui-patterns/src/Dialogs/ConfirmationModal.test.tsx@86c813ec:7-23) | xUnit methods named as behaviour sentences (Xadd-in/tests/Core.Tests/FakeAsyncGuardTests.cs:143,176) | S |
| Find controls by role and name | `getByRole('button', {name: 'Discard changes'})` (ConfirmationModal.test.tsx@86c813ec:23) | the WinForms counterpart reads AccessibilityObject.Role and Name: DC-A6 | S |
| Hand-typed lists drift | Button.test.tsx's TYPES includes 'alternative', which buttonVariants does not define (Button.test.tsx@86c813ec:8-19) | enumerate the enum (Enum.GetValues), never a typed list | S |
| Regression tests | they cite the PR behind them and lock the behaviour (CodeEditor.test.tsx@86c813ec:5-13) | watch the test fail first; guard every guard (Xadd-in/tests/TESTING.md:9-35,60-74) | S |

### 7.8 Naming rules for Xadd-in

Xadd-in has no written naming rule. The Conventions guide holds ten coding rules and a checklist, and its only naming items are "Magic strings in SystemConstants" and XML docs on public API (Xadd-in/mbiXaddin/GUIDE/mbiXaddin — Conventions & Coding Rules.md:9-22,636-637). MASTER INSTRUCTION asks each reviewed file for a naming-and-location check (Xadd-in/mbiXaddin/GUIDE/MASTER INSTRUCTION.md:269-275). The code shows the cost: one role carries three names, DialogTheme `Body`, ViewerTheme `Text` and EtlStyles `Text` (Xadd-in/mbiXaddin/Infrastructure/UI/DialogTheme.cs:56; Xadd-in/mbiXaddin/UI/TaskPane/Views/LogViewerPanel.cs:75; Xadd-in/mbiXaddin/UI/TaskPane/EtlStyles.cs:30). The rules below would fill that gap.

| # | Rule | Source | Cls |
|---|---|---|---|
| R1 | PascalCase for types, members and enum values. A Supabase name is transliterated word by word: `--muted-foreground` → MutedForeground, `xlarge` → XLarge, DIALOG_PADDING_Y_SMALL → DialogPaddingYSmall. A spacing half-step keeps Tailwind's digits: `py-1.5` → Spacing.Step1_5, a deliberate exception to .NET's no-underscore rule so the name maps back one to one | .NET Framework Design Guidelines, capitalization conventions; XLarge as spelled by System.Web.UI.WebControls.FontSize | G |
| R2 | A token member is named after Supabase's semantic custom property, never after a legacy alias; the two compat-only tokens keep their compat names | packages/ui/build/css/source/compat.css@86c813ec:4-7,45-53; packages/ui/build/css/source/semantic.css@86c813ec:144-266 | S |
| R3 | One enum per Supabase prop, named `<Component><Prop>` (ButtonVariant, AlertVariant, BadgeVariant, AdmonitionType), plus `ControlSize` for the shared SIZE_VARIANTS and `DialogSize` for dialog widths. Members are Supabase's values in source order. No control relies on an enum's zero value: each sets its Supabase default (Button tiny, Input small) and a test asserts it | Button.tsx@86c813ec:8,29-95,192-193; input.tsx@86c813ec:31; dialog.tsx@86c813ec:78-88; ScrapeX's per-control default test (ScrapeX/tests/test_the_control_heights_are_supabases_sizes.py:297) | S |
| R4 | An owner-drawn control's class name is the Supabase component type plus a prefix | DC-N3 | N |
| R5 | Feature classes are <Object><Kind> or <Verb><Object><Kind>, with the kind as suffix: Dialog, View, Command, Service, Builder. One public type per file, and the file is named after it | Studio's feature naming (apps/studio/components/interfaces/Storage@86c813ec, directory listing); Xadd-in's suffixes, from the class names in Infrastructure/UI and UI/TaskPane/Views; UpdateRequiredView.cs holds SimpleUpdateView (Xadd-in/mbiXaddin/UI/TaskPane/Views/UpdateRequiredView.cs:33) | S |
| R6 | Private fields are `_camelCase` with a control-type prefix: `_btnExport`, `_lblInfo`, `_cmbTable` | Xadd-in's code (Xadd-in/mbiXaddin/UI/TaskPane/Views/DataExplorerPanel.cs:42-50) | G |
| R7 | Ribbon ids keep their type prefixes: tab, grp, btn, mnu, dd, tgl, splitbtn, sep. The Designer Name is also the CONTROL_KEY, the icons_map ControlName and the Icons/<folder>. The defaults group1 … group11 are renamed in a PR of their own. The first-run group the owner asked for on 2026-11-29 is `grpFirstRunSetup`, holding `btnFirstRunSetup`, after the state flag `AddinState.IsFirstRunSetup`; it has no _SYS_RIBBON_CONTROLS row and no icons_map entry, because it shows before either exists | Xadd-in/mbiXaddin/mbiXRibbon.Designer.cs:37-104; Xadd-in/mbiXaddin/GUIDE/[GUIDE] Document Library.md:142-155; Conventions & Coding Rules.md:658-670; Xadd-in/mbiXaddin/Core/AddinState.cs:133 | P (Office draws the Ribbon; Supabase governs its words, in §6) |
| R8 | Magic strings live in SystemConstants. A Supabase constant becomes a PascalCase static member of its token or style class | Conventions & Coding Rules.md:637; dialog.tsx@86c813ec:11-15 | S |
| R9 | Every file opens with the FILE / NAMESPACE banner and 3 to 5 lines on what it does, its role and why it exists. The token file's banner names the notice that pins its values, never the SHA itself | Xadd-in/mbiXaddin/Infrastructure/UI/DialogTheme.cs:1-9; Xadd-in/mbiXaddin/GUIDE/MASTER INSTRUCTION.md:277-281 | G |
| R10 | Comments are written in English | Xadd-in/mbiXaddin/GUIDE/[Guide] Claude.md:66 | G |

### 7.9 Folder layout under mbiXaddin/

Proposed; DC-N1 decides the token placement.

| Folder | Holds | Supabase tier | Tested in | Cls |
|---|---|---|---|---|
| Core/UI/DesignSystem/ (new) | ThemeColors.cs (colour roles, one instance per theme); DesignMetrics.cs (Spacing, Radius, TypeScale, ControlHeights, DialogWidths, motion durations and curves); Variants.cs (the enums); `<Component>Styles` tables. Pure: System.Drawing.Color and nothing from WinForms or VSTO | tokens: packages/ui/build/css, packages/config/css | file-linked into tests/UI.Tests, as BootPresentation already is (Xadd-in/tests/UI.Tests/UI.Tests.csproj:49; Xadd-in/tests/TESTING.md:37-58) | S |
| Infrastructure/UI/ (exists) | Owner-drawn atoms and fragments: the button, the dialog base, the alert dialog, FileListDialog. DialogTheme keeps only WinForms work: Scale, fonts, RoundRect, DWM chrome | atoms and fragments | a WinForms test project (DC-A6) | S |
| UI/TaskPane/Views/ (exists) | Feature views; a view reads tokens and style tables and writes no literal | interfaces | the literal guard (§7.11) | S |
| UI/Commands/ (exists) | Ribbon commands; their words come from Core/UI copy classes | — | UI.Tests | G (Xadd-in's layout: Xadd-in/mbiXaddin/UI/Commands/IconCommand.cs:327-338; Xadd-in/mbiXaddin/Core/UI/CommandDialogCopy.cs:13-30) |
| docs/design-system/ (exists) | Guideline pages (patterns), this reference, and the notice that pins Supabase (DC-N5) | UI patterns | the citation test (§7.12) | S |
| tests/UI.Tests/DesignSystem/ (new) | ThemeColorsTests (formulas, §2 DC-F9), ContrastTests (§8.2 and §8.3), DesignLiteralGuardTests with literals-frozen.json, SupabasePinTests; the WCAG ratio helper lives here, its only caller | — | — | G (Xadd-in/tests/TESTING.md:60-74) |

### 7.10 Lookup table: Supabase name → C# name

Proposed names; DC-N1 to DC-N3 can change the containers, not the member grammar.

| Supabase | C# | Replaces today | Cls |
|---|---|---|---|
| `--background` · `--foreground` · `--foreground-contrast` | ThemeColors.Background · Foreground · ForegroundContrast | DialogTheme.Surface, FooterSurface, Body; ViewerTheme.Background, Text; EtlStyles Bg, Text | S |
| `--card` · `--popover` · `--secondary` | Card · Popover · Secondary | EtlStyles Card; plan-picker list | S |
| `--muted` · `--accent` · `--tertiary` (translucent) | Muted · Accent · Tertiary, stored as ARGB | ViewerTheme.SurfaceAlt, SidebarHover, RowSelected; DialogTheme.SelectionBg, ButtonSecondaryHover | S |
| `--muted-foreground` · `--tertiary-foreground` | MutedForeground · TertiaryForeground | DialogTheme.Label, TextMuted; ViewerTheme.TextMuted, TextFaint | S |
| `--field` · `--control-raised` | Field · ControlRaised (ARGB) | DialogTheme.FieldFill | S |
| `--primary` · `--primary-foreground` · `--ring` | Primary · PrimaryForeground · Ring (ARGB) | DialogTheme.AccentPrimary; ViewerTheme.AccentExcelGreen (§2 DC-F1) | S |
| `--warning` · `--destructive` · `--info` and each `-foreground` | Warning, WarningForeground, Destructive, DestructiveForeground, Info, InfoForeground | AccentWarn, AccentError, AccentQuestion; LvlWarn, LvlError, LvlInfo; EtlStyles Warning, Error, Primary | S |
| `--border` · `--input` · `--border-control-hover` | Border · Input · BorderControlHover (ARGB) | HairLine, WindowBorder, RowSeparator, FieldBorder, ButtonSecondaryBorder; ViewerTheme.Border, BorderStrong | S |
| `--border-overlay` · `--border-stronger` (compat-only) | BorderOverlay · BorderStronger (ARGB) | — | S |
| `--border-warning` · `-destructive` · `-info` · `-brand` | BorderWarning · BorderDestructive · BorderInfo · BorderBrand (ARGB) | EtlStyles alert borders | S |
| `--brand-default` · `--brand-link` · `--brand-200` … `-600` | BrandDefault · BrandLink · Brand200 … Brand600 | EtlStyles Success | S |
| `--warning-200` … `-600` · `--destructive-default` · `--destructive-200` … `-600` | Warning200 … Warning600 · DestructiveDefault · Destructive200 … Destructive600 | ViewerTheme.RowWarnBg, RowErrorBg; EtlStyles badge pairs | S |
| SIZE_VARIANTS tiny … xlarge | `enum ControlSize { Tiny, Small, Medium, Large, XLarge }` with ControlHeights 26 · 34 · 38 · 42 · 50 px (§2.10) | DialogTheme.ButtonHeight 28 | S |
| Dialog size tiny … xxxlarge | `enum DialogSize { Tiny, Small, Medium, Large, XLarge, XXLarge, XXXLarge }` with DialogWidths | ModernDialog's fixed widths | S |
| Button `variant` | `enum ButtonVariant { Primary, Default, Secondary, Outline, Dashed, Link, Text, Danger, Warning }` (DC-N2) | FluentButton.IsPrimary | S |
| Alert and ConfirmationModal `variant` · Badge `variant` · Admonition `type` · StatusIcon | AlertVariant { Default, Destructive, Warning } · BadgeVariant { Default, Warning, Success, Destructive, Secondary } · AdmonitionType (8 values) · StatusIconVariant { Info, Critical, Warning, Check } | MessageBoxIcon severity mapping | S |
| rounded-xs · -sm · -md · -lg · -full | Radius.Xs · Sm · Md · Lg · Full (2 · 4 · 6 · 8 · pill) | FluentButton radius 5; focus radius 3 | S |
| Tailwind spacing step n | Spacing.Step{n}, n × 4 px (Step1_5 = 6). Never a private scale: ScrapeX's `--sp-5` is 24px where Supabase's `p-5` is 20px (ScrapeX/design/tokens.css:288-296) | DialogTheme.ButtonSpacing; ModernDialog padding 24 | S |
| text-xs · -sm · -base · -lg · -xl · -2xl | TypeScale.TextXs · TextSm · TextBase · TextLg · TextXl · Text2Xl | DialogTheme.FontLabel, FontBody, FontTitle | S |
| `duration-200` · `ease-out` · animation names | Motion.Duration200 · Easing.EaseOut · the keyframe name in PascalCase (`fade-in` → FadeIn); §3 owns which exist | FluentDialog fade timers | S |
| Button · Dialog · AlertDialog · InputGroup · Select · Tabs · Badge · Admonition · StatusIcon | the prefixed class names of DC-N3 (option A: MbiButton, MbiDialog, MbiAlertDialog, MbiInputGroup for §4 DC-C9's field shell, MbiSelect for the plan picker …) | FluentButton, FluentDialog, ModernDialog; the HWID field host and the plan picker in LicenseActivationDialog | N |
| Input · Select (native) · Checkbox · RadioGroup · Table · Tabs (native) | TextBox · ComboBox (DropDownList) · CheckBox · RadioButton · DataGridView or ListView · TabControl | — | P (Windows draws them; Supabase governs labels, words, spacing and grouping) |
| `buttonVariants`, `alertVariants` | ButtonStyles, AlertStyles: per variant, size and state, the token for fill, border, text and icon | FluentButton's inline colour picks | S |

### 7.11 One source of truth for tokens, and the guard that holds it

**The rule.** A view writes no colour and no size. It names a token, a style table entry or a variant. Literal values exist only in Core/UI/DesignSystem. That is Supabase's own reason for tokens: retheme from one place without editing hundreds of files (apps/design-system/content/docs/theming.mdx@86c813ec:24-30). It is also the owner's DRY rule, "every important piece of knowledge should have a clear single source of truth" (Xadd-in/mbiXaddin/GUIDE/DRY.md:18), and DialogTheme already claims the role in a comment that nothing enforces (Xadd-in/mbiXaddin/Infrastructure/UI/DialogTheme.cs:5-9).

**What a scan finds today** in the 36 non-Designer .cs files under Infrastructure/UI and UI/, comments blanked first (computed with the shapes below):

| Shape | Count | Where | Cls |
|---|---|---|---|
| `Color.FromArgb(` | 61 | DialogTheme 19, LogViewerPanel 25, EtlInspectorView 10, ModernDialog 3, SchemaGuidePanel 3, FluentDialog 1 | S, departure (gap: no token layer yet) |
| `Color.<Name>` (Transparent and Empty allowed) | 11 | FluentButton 3, EtlInspectorView 2, LogViewerPanel 2, four files with 1 | S, departure (gap) |
| CSS colours inside strings (hex, `rgb(`, `rgba(`) | 193 | EtlStyles 164, EtlInfoBuilder 28, SchemaGuidePanel 1 | S, departure (gap) |
| `Scale(<number>)` | 134 | LicenseActivationDialog 55, FileListDialog 31, UpdateRequiredView 29, ModernDialog 9, FluentDialog 7, DialogTheme 3 | S, departure (gap) |
| `new Padding(<number>` · `new Size(<number>` · `Width/Height = <number>` | 25 · 3 · 40 | the task-pane views | S, departure (gap) |
| `new Font(…, <number>` | 38 | SchemaGuidePanel 7, LogViewerPanel 8, LicenseActivationDialog 8, DialogTheme 5, and four more files | S, departure (gap) |

**The guard**, modelled on three tests that already work:

| Test (xUnit, tests/UI.Tests/DesignSystem) | Does | Modelled on | Cls |
|---|---|---|---|
| No_view_gains_a_colour_or_size_literal | Scans Infrastructure/UI and UI/ after blanking comments; counts each shape per file; fails when a count exceeds literals-frozen.json, and prints the new table in the message | ScrapeX/tests/test_every_value_is_one_supabase_uses.py:33-41; comment blanking from Xadd-in/tests/Core.Tests/FakeAsyncGuardTests.cs:91-133 | G |
| The_frozen_list_only_shrinks | Fails when a count fell but the file was not lowered, so a removed literal cannot come back | ScrapeX/tests/test_every_value_is_one_supabase_uses.py:43-51 | G |
| The_scanner_finds_every_shape_it_hunts | A sample holding each shape must be caught; `&#9679;` (an HTML entity in EtlStyles), an issue number in a comment, Color.Transparent and SystemColors.Window must not | ScrapeX/tests/test_vendor.py:460-491; Xadd-in/tests/Core.Tests/FakeAsyncGuardTests.cs:175-196 | G |
| The_scan_reads_the_add_in | Fails when the project root is not found or fewer files than expected are read, so the guard never passes on nothing | Xadd-in/tests/Core.Tests/FakeAsyncGuardTests.cs:145-148 | G |

Edges the scope must name:
- **Exempt files.** Core/UI/DesignSystem (the tokens). `*.Designer.cs`, which the designers generate (HostControl's AutoScaleDimensions, Xadd-in/mbiXaddin/UI/TaskPane/HostControl.Designer.cs:14-15). Infrastructure/Engines/ExportEngine.cs, whose colours are worksheet output, a separate surface. IconService's `currentColor` → `#000000` swap, which belongs to the icon pipeline (Xadd-in/mbiXaddin/Infrastructure/Icon/IconService.cs:1385; §2 DC-F7).
- **Allowed in views.** `Color.Transparent` and `Color.Empty`, which are sentinels, not colours. `SystemColors.*`, the audit's native adapter (Xadd-in/docs/design-system/MBIXADDIN_UI_AUDIT.md:696-698) and the high-contrast palette (§8.8).
- **The IE inspector.** It has no CSS variables (Xadd-in/docs/design-system/MBIXADDIN_UI_AUDIT.md:893), so EtlStyles must format hex from ThemeColors at build-string time. Its 164 literals leave by that route, not by an exemption.
- **Three-digit hex.** ScrapeX's pattern skips an all-decimal triple such as `#333`, to spare issue numbers, and says so (ScrapeX/tests/test_vendor.py:425-447). Xadd-in's comments are blanked before the scan, so it can catch every triple.
- **Scaled sizes.** `Scale(16)` becomes `Scale(Spacing.Step4)`. Fonts stay in points, never scaled (Xadd-in/mbiXaddin/Infrastructure/UI/DialogTheme.cs:77-78).

### 7.12 The pin, recorded once

Today Xadd-in's repository never names Supabase and holds no pin. ScrapeX records the pin once, `Commit 86c813ec03e340ffbe4aeb97cd0c5bee7a0ead94 (2026-08-28)` in design/supabase.NOTICE.txt (ScrapeX/design/supabase.NOTICE.txt:20). `pinned_commit()` parses that line, the tools import it, and the tests fail when a reading or a citation names another commit (ScrapeX/tools/read_supabase_tokens.py:129-134; ScrapeX/tests/test_every_value_is_one_supabase_uses.py:53-60; ScrapeX/tests/test_the_design_docs_cite_supabase_at_the_pin.py:133). Xadd-in has the same pattern for its version: "One number, one place" in Directory.Build.props, which VersionConsistencyTests reads and every consumer must derive from (Xadd-in/Directory.Build.props:3-4,40-42; Xadd-in/tests/Core.Tests/VersionConsistencyTests.cs:44-50,86-95). That test also explains why it checks instead of generating code: a generator step in the VSTO publish pipeline is riskier (:20-23).

Readers of the pin, whichever file holds it (DC-N5):

| Reader | Asserts | Cls |
|---|---|---|
| SupabasePinTests | exactly one 40-hex commit in the pin file | G (Xadd-in/tests/Core.Tests/VersionConsistencyTests.cs:44-50) |
| The citation test | every `@<hex>` in docs/design-system/*.md and in Core/UI/DesignSystem comments is a prefix of the pin | G (ScrapeX's citation guard, ScrapeX/tests/test_the_design_docs_cite_supabase_at_the_pin.py:133-158) |
| ThemeColorsTests | the reading the constants were checked against carries the same commit | G (ScrapeX's provenance guard, ScrapeX/tests/test_the_provenance_markers_say_who_owns_each_value.py:256) |
| Study tooling | ScrapeX's checkout tool fetches by full SHA into ~/.cache/scrapex/supabase-<sha12> (ScrapeX/tools/checkout_supabase_pin.py:33,52-55); a Xadd-in study passes the SHA it read from the pin file | G |

### 7.13 Decision candidates

Effort, risk, impact and maintenance are judged against Xadd-in as it stands. Each names one recommendation; the owner decides.

**DC-N1. Where the tokens live, and under which names.**

| Option | Effort | Risk | Impact | Maintenance |
|---|---|---|---|---|
| A. New pure ThemeColors, DesignMetrics and Variants in Core/UI/DesignSystem under Supabase's semantic names. DialogTheme keeps only WinForms work and reads them; ViewerTheme is deleted; EtlStyles builds its CSS from ThemeColors | medium: DialogTheme has 221 references in 7 files, ViewerTheme 102 in 1, EtlStyles 236 in 5 (most are helpers, not colours) | low, if moved file by file under the literal guard | the tokens become testable in net8; one vocabulary | one table; §2 DC-F9's formula test |
| B. Rename DialogTheme's members in place and point ViewerTheme and EtlStyles at it | small to medium | DialogTheme calls Graphics.FromHwnd (Xadd-in/mbiXaddin/Infrastructure/UI/DialogTheme.cs:35-43), so it cannot be linked into the net8 tests: the tokens stay untested | one vocabulary | a token change is untestable |
| C. Keep the three palettes and write Supabase's names in comments, as ScrapeX did | small | name traps: ScrapeX's `--muted` is text where Supabase's is a surface, and its `--accent` is the brand where Supabase's is a neutral overlay (ScrapeX/design/tokens.css:110-217) | none | three places to change |

Recommended: **A**, because it meets TESTING.md's "extract the decision, then test the decision" (Xadd-in/tests/TESTING.md:37-58) and the owner's single source of truth.
Before → after: today a hover grey lives in four places under four names: DialogTheme.ButtonSecondaryHover #F0F0F0, ViewerTheme.SidebarHover #EAEAEA, EtlStyles #F5F5F5 and #EBEBEB (Xadd-in/mbiXaddin/Infrastructure/UI/DialogTheme.cs:110; Xadd-in/mbiXaddin/UI/TaskPane/Views/LogViewerPanel.cs:70; Xadd-in/mbiXaddin/UI/TaskPane/EtlStyles.cs:90,114). After: every hover reads ThemeColors.Light.Accent, which composites to #f3f3f3 on the canvas, and a dark Excel gets #1e1f1e from the same name.

**DC-N2. Variant names where Supabase disagrees with itself.**

| Option | Effort | Risk | Impact | Maintenance |
|---|---|---|---|---|
| A. Each enum takes its own component's values at the pin: ButtonVariant.Danger and .Text; AlertVariant.Destructive. `Default` is neutral wherever it appears; defaults are explicit | small | two words for one intent, as at the pin | names grep straight back to Button.tsx and alert.tsx | a rename at a later pin is mechanical |
| B. The docs' planned names now: Destructive and Ghost for the button | small | names that no file renders at the pin (apps/design-system/content/docs/components/button.mdx@86c813ec:80-98) | one word per intent | must track whether the rename lands |
| C. One shared Intent enum (Default, Warning, Destructive) beside a style-only ButtonVariant | medium | a structure Supabase does not have | fewer enums | a mapping of our own to maintain |

Recommended: **A**: explicit, one to one with the pin.
Before → after: FluentButton has only `IsPrimary` (Xadd-in/mbiXaddin/Infrastructure/UI/FluentButton.cs:24), and ModernDialog makes its first button primary (Xadd-in/mbiXaddin/Infrastructure/UI/ModernDialog.cs:239), so 'Excel is Running' paints its force-close [Yes] in the accent fill (Xadd-in/mbiXaddin/Infrastructure/Update/UpdateService.cs:539-544). After: the call reads `Variant = ButtonVariant.Danger`, the style table gives destructive-300 with --foreground text (18.61:1 in light), and an omitted Size is Tiny because the button's constructor says so, not because Tiny is the enum's zero.

**DC-N3. Class names for owner-drawn controls.** Supabase's stems collide with WinForms: Button and Label exactly; Checkbox and Tooltip differ from CheckBox and ToolTip only in case; Switch exists in System.Diagnostics.

| Option | Effort | Risk | Impact | Maintenance |
|---|---|---|---|---|
| A. A product prefix on Supabase's type: MbiButton, MbiDialog, MbiAlertDialog, then MbiInputGroup, MbiSelect, MbiTabs, MbiBadge, MbiAdmonition, MbiStatusIcon only when built. Feature classes keep their names; task-pane views end in View; file equals type | small: FluentButton has 14 references in 5 files, FluentDialog 8 in 4, ModernDialog 11 in 5 | low | the stem names the Supabase type, the prefix says "ours, owner-drawn" | none |
| B. Supabase's names verbatim in a DesignSystem namespace | small | `Button` collides with System.Windows.Forms.Button in every file that imports both | exact names | aliases in every such file |
| C. Keep FluentButton, FluentDialog and ModernDialog | none | "Fluent" names Microsoft's design system while the code follows Supabase | none | a mapping to remember |

Recommended: **A**, explicit over clever. Mbi follows the project's own mbiXaddin and mbiXRibbon.
Before → after: a reader of LicenseActivationDialog meets FluentButton and has to look up that it is Supabase's Button. After: MbiButton with `Variant = ButtonVariant.Default`, and the Supabase source is one search away.

**DC-N4. How strict the literal guard is at the start.**

| Option | Effort | Risk | Impact | Maintenance |
|---|---|---|---|---|
| A. The frozen list (§7.11): today's per-file counts may only fall | small: four tests and one JSON file | low | every new literal fails at once; old ones leave as files are touched | lower the JSON when a count falls |
| B. Zero tolerance after a one-off migration of all 505 literals | large | high: one PR across 14 files and the inspector CSS | immediate | none |
| C. Colours only for now | small | sizes keep drifting: 134 Scale(<number>) calls | partial | low |

Recommended: **A**, ScrapeX's tested route (#699).
Before → after: a PR adds `Color.FromArgb(255, 249, 231)` to LogViewerPanel today and nothing notices. After: the guard fails with "LogViewerPanel.cs FromArgb 26 > 25" and the message names ThemeColors.Warning200.

**DC-N5. Where the pin is recorded.**

| Option | Effort | Risk | Impact | Maintenance |
|---|---|---|---|---|
| A. docs/design-system/supabase.NOTICE.txt with ScrapeX's structure: a `Commit <sha>` line, the files read, the licence texts and a statement of changes. It is the one place, it travels with the add-in as content, and the §7.12 readers parse it | small | low; whether shipping it is required is a legal reading (ScrapeX takes the cautious one, ScrapeX/design/supabase.NOTICE.txt:71-84) | attribution and pin in one file, as in ScrapeX | a re-pin edits one line, and the tests list what else to reopen |
| B. A `<supabasePin>` property in Directory.Build.props, read like addinVersion, with a notice that carries no SHA | small | the notice and the pin can drift apart | Xadd-in's own pattern | two files to keep in step |
| C. Only the `@86c813ec` citations in the docs | none | nothing checks them; a re-pin leaves stale citations | none | manual |

Recommended: **A**: one file that is both pin and attribution, as ScrapeX's notice is; ScrapeX also carries it into every distribution and fails the build when a copy goes missing (ScrapeX/design/supabase.NOTICE.txt:10-20).
Before → after: today the pin exists only in ScrapeX and in this draft. After A, moving to a newer Supabase commit edits one line, and SupabasePinTests then lists every token constant and every document citation still naming 86c813ec.

## 8. Accessibility, measured

Supabase's own minimum is a four-line checklist: keyboard-focusable controls, everything announceable by a screen reader, legible and scalable text, usable on smaller and older devices (apps/design-system/content/docs/accessibility.mdx@86c813ec:13-20). It states no contrast target. The shorthand colours are only called "contrast-checked" (apps/design-system/content/docs/color-usage.mdx@86c813ec:6), so the bar here is WCAG 2.2 AA (G), measured against Supabase's own values. Where Office or Windows draws a surface, the host's behaviour stands and the row says what Supabase still governs. Classes are as in §7.

### 8.1 Method

- **Ratios.** WCAG 2 relative luminance on 8-bit hex. Every colour is computed from Supabase's formulas (packages/ui/build/css/source/semantic.css@86c813ec:144-266, with the inputs of packages/ui/build/css/themes/light.css@86c813ec:1-26 and packages/ui/build/css/themes/dark.css@86c813ec:1-13) by §2's method: OKLCH → sRGB, clipped, rounded half up. A translucent token is composited over the plate beneath from unrounded channels. The recomputed tokens equal §2's values, including the dark brand/10 fill behind T34 and T37 (#172720).
- **Thresholds.** SC 1.4.3: 4.5:1 for text, 3:1 for large text, which is at least 18 pt, or 14 pt bold. The type steps proposed in §2 (DC-F4: 9 to 11.25 pt regular) are all normal text. SC 1.4.11: 3:1 for the parts that identify a control or its state, for focus indicators and for meaningful icons. A disabled control is exempt from both.
- **Plates.** The canvas (`--background`) is the Dialog plate (packages/ui/src/components/shadcn/ui/dialog.tsx@86c813ec:72). Menus sit on `--secondary` and Sheets on `--popover` (packages/ui/src/components/shadcn/ui/dropdown-menu.tsx@86c813ec:87; packages/ui/src/components/shadcn/ui/sheet.tsx@86c813ec:63). In light, card, popover and secondary all clamp to #ffffff.

### 8.2 Text pairs

Ratio, then foreground · plate hex where a composite is involved. **fail** marks a ratio under the row's threshold.

| # | Text on plate | Where at the pin | Light | Dark | Cls |
|---|---|---|---|---|---|
| T1 | foreground on background | body text; Dialog | 20.28 | 15.99 | S |
| T2 | foreground on card | Card (packages/ui/src/components/shadcn/ui/card.tsx@86c813ec:10) | 20.62 | 15.14 | S |
| T3 | foreground on popover | Sheet | 20.62 | 14.67 | S |
| T4 | foreground on secondary | menus, Select content, toasts (packages/ui/src/components/shadcn/ui/sonner.tsx@86c813ec:29-47) | 20.62 | 14.19 | S |
| T5 | foreground on accent over secondary | highlighted menu item (dropdown-menu.tsx@86c813ec:105) | 18.92 (#f5f5f5) | 12.51 (#282a29) | S |
| T6 | foreground on field | Input value (packages/ui/src/components/shadcn/ui/input.tsx@86c813ec:14) | 19.76 (#fafafa) | 16.26 (#111211) | S |
| T7 | muted-foreground on background | text-foreground-light: dialog and Alert descriptions (packages/ui/src/components/shadcn/ui/alert-dialog.tsx@86c813ec:226-253) | 9.28 | 9.80 | S |
| T8 | muted-foreground on card | Badge default on surface-75 (packages/ui/src/components/shadcn/ui/badge.tsx@86c813ec:8-22) | 9.44 | 9.28 | S |
| T9 | muted-foreground on secondary | menu body text (dropdown-menu.tsx@86c813ec:87) | 9.44 | 8.70 | S |
| T10 | muted-foreground on field | read-only Input (input.tsx@86c813ec:14-15) | 9.04 | 9.96 | S |
| T11 | tertiary-foreground on background | text-foreground-lighter: captions, inactive Tabs (packages/ui/src/components/shadcn/ui/tabs.tsx@86c813ec:29) | 5.40 | 6.52 | S |
| T12 | tertiary-foreground on card | Card description (card.tsx@86c813ec:41) | 5.49 | 6.18 | S |
| T13 | tertiary-foreground on secondary | menu label, toast description (dropdown-menu.tsx@86c813ec:167; sonner.tsx@86c813ec:29-47) | 5.49 | 5.79 | S |
| T14 | tertiary-foreground on field | Input placeholder (input.tsx@86c813ec:14-15) | 5.26 | 6.63 | S |
| T15 | tertiary-foreground on control-raised | Select placeholder (packages/ui/src/components/shadcn/ui/select.tsx@86c813ec:50) | 5.40 | 6.23 (#181918) | S |
| T16 | foreground-contrast on foreground | secondary Button: text-background on bg-foreground (packages/ui/src/components/Button/Button.tsx@86c813ec:45-50) | 20.28 | 15.99 | S |
| T17 | primary-foreground on primary | ink on `--primary` (semantic.css@86c813ec:161-170) | 10.19 | 9.12 | S |
| T18 | warning-foreground on warning | ink on the warning fill (semantic.css@86c813ec:227-237) | 6.92 | 10.65 | S |
| T19 | destructive-foreground on destructive | ink on the destructive fill | 5.67 | 8.60 | S |
| T20 | info-foreground on info | ink on the info fill | 5.15 | 7.34 | S |
| T21 | warning as text on background | text-warning, "sparingly" (color-usage.mdx@86c813ec:10) | **2.89 fail** (#ca8a10) | 9.67 | S, departure proposed (study-backed: DC-A1) |
| T22 | destructive as text on background | text-destructive | 5.80 | 7.82 | S |
| T23 | info as text on background | text-info | 5.23 | 6.67 | S |
| T24 | brand-default as text on background | text-brand | **1.96 fail** (#3fcf8e) | 9.25 | S |
| T25 | brand-link on background | "the green text that meets contrast" (apps/design-system/content/docs/typography.mdx@86c813ec:15) | 4.67 (#0a844e) | 8.12 | S |
| T26 | brand-600 on background | Button link variant (Button.tsx@86c813ec:66) | 5.15 | 11.76 | S |
| T27 | foreground on brand-400 · dark brand-500 | primary Button (Button.tsx@86c813ec:30-37) | 13.07 | 6.48 | S |
| T28 | foreground on destructive-300 · dark -400 | danger Button (Button.tsx@86c813ec:80-87) | 18.61 | 11.70 | S |
| T29 | foreground on warning-300 · dark -400 | warning Button (Button.tsx@86c813ec:88-95) | 18.81 | 11.30 | S |
| T30 | foreground on destructive-200 | Alert destructive, error toast (packages/ui/src/components/shadcn/ui/alert.tsx@86c813ec:13-27; sonner.tsx@86c813ec:50-54) | 20.21 | 15.66 | S |
| T31 | muted-foreground on destructive-200 | Alert destructive description | 9.25 | 9.60 | S |
| T32 | foreground on warning-200 | Alert warning, warning toast | 19.97 | 14.74 | S |
| T33 | muted-foreground on warning-200 | Alert warning description | 9.14 | 9.04 | S |
| T34 | foreground on the Admonition success fill | brand-400/15 in light, brand/10 in dark (packages/ui-patterns/src/Admonition/Admonition.tsx@86c813ec:48-51) | 18.91 (#e8f9f1) | 13.49 (#172720) | S |
| T35 | warning-600 on warning/10 | Badge warning, 9px uppercase (badge.tsx@86c813ec:8-22) | **2.73 fail** (#dc7b18 · #f8f2e6) | 5.79 | S, departure proposed (study-backed: DC-A1) |
| T36 | destructive on destructive/10 | Badge destructive | 5.02 | 6.72 | S |
| T37 | brand-600 on brand/10 | Badge success | 4.82 (#eaf9f2) | 9.92 | S |
| T38 | foreground on accent over background | text Button hover, selected row (Button.tsx@86c813ec:73-79) | 18.59 (#f3f3f3) | 14.32 | S |
| T39 | muted-foreground at 60% over secondary | DropdownMenuShortcut, opacity-60 on the menu's text colour (dropdown-menu.tsx@86c813ec:87,186) | **3.19 fail** (#909090) | **4.02 fail** (#7d7e7d) | S |
| T40 | foreground at 50% over background | any disabled control, opacity-50 (Button.tsx@86c813ec:107-108) | 3.88, exempt | 4.77, exempt | S |

### 8.3 Icon, border and focus pairs (3:1)

| # | Graphic on plate | Where at the pin | Light | Dark | Cls |
|---|---|---|---|---|---|
| N1 | border over background | hairlines and separators; owes 3:1 only where it alone marks a boundary | 1.19 (#e9e9e9) | 1.20 | S |
| N2 | input over field, against background | Input boundary, border-control (input.tsx@86c813ec:14) | **1.44 fail** (#d5d5d5) | **1.38 fail** (#2e2f2f) | S |
| N3 | input over control-raised | Select trigger boundary, border-strong (select.tsx@86c813ec:50) | **1.39 fail** | **1.52 fail** | S |
| N4 | border-overlay | menu and popover frame (dropdown-menu.tsx@86c813ec:87) | 1.39 | 1.42 | S |
| N5 | border-stronger | highlighted border, Button hover border | 1.55 | 1.62 | S |
| N6 | border-control-hover over field | Input hover and focus border (input.tsx@86c813ec:14) | **2.13 fail** (#b0b0b0) | **2.27 fail** | S |
| N7 | border-control-hover | default Button hover border (Button.tsx@86c813ec:41) | 2.06 | 2.32 | S |
| N8 | ring over background | focus-ring (packages/config/css/utilities.css@86c813ec:184-198) | **1.47 fail** (#98e3c0) | 3.55 (#2e7a57) | S |
| N9 | ring over card | focus-ring on a card | **1.48 fail** | 3.51 | S |
| N10 | ring over secondary | focus-inset in menus and lists (utilities.css@86c813ec:200-208) | **1.48 fail** | 3.38 | S |
| N11 | tertiary-foreground on the default Button fill | default, outline and text Button icons (Button.tsx@86c813ec:137-143) | 5.40 | 6.18 | S |
| N12 | brand-600 on brand-400 · dark brand-500 | primary Button icon (Button.tsx@86c813ec:136) | 3.32 | 4.76 | S |
| N13 | destructive on destructive-300 · -400 | danger Button icon (Button.tsx@86c813ec:144) | 5.33 | 5.73 | S |
| N14 | warning on warning-300 · -400 | warning Button icon (Button.tsx@86c813ec:145) | **2.68 fail** | 6.84 | S, departure proposed (study-backed: DC-A1) |
| N15 | tertiary-foreground on control-raised | Select chevron (select.tsx@86c813ec:62) | 5.40 | 6.23 | S |
| N16 | tertiary-foreground on background | an icon tinted like text (apps/design-system/content/docs/icons.mdx@86c813ec:12-20) | 5.40 | 6.52 | S |
| N17 | warning on background | bare warning StatusIcon (packages/ui/src/components/StatusIcon.tsx@86c813ec:91-96) | **2.89 fail** | 9.67 | S, departure proposed (study-backed: DC-A1) |
| N18 | destructive-600 on background | bare critical StatusIcon (StatusIcon.tsx@86c813ec:65-70) | 5.19 | 6.08 | S |
| N19 | warning-600 tile against background | warning tiles of StatusIcon, Alert and Admonition (alert.tsx@86c813ec:13-27) | **2.997 fail**; 3.05 on #ffffff | 6.93 | S, departure proposed (study-backed: DC-A1) |
| N20 | warning-200 glyph on the warning-600 tile | the same tiles | **2.95 fail** | 6.39 | S, departure proposed (study-backed: DC-A1) |
| N21 | destructive-200 glyph on the destructive-600 tile | critical tiles | 5.17 | 5.96 | S |
| N22 | foreground-contrast on tertiary-foreground | Info StatusIcon tile (StatusIcon.tsx@86c813ec:39-44) | 5.40 | 6.52 | S |
| N23 | success glyph on its tile | white on bg-brand; dark brand-link on brand-500/50 (packages/ui-patterns/src/Admonition/AdmonitionIcons.tsx@86c813ec:15-27) | **1.99 fail** | 5.55 | S, departure proposed (study-backed: DC-A1) |
| N24 | foreground on background | active Tabs underline (tabs.tsx@86c813ec:29); checked Checkbox fill (packages/ui/src/components/shadcn/ui/checkbox.tsx@86c813ec:24) | 20.28 | 15.99 | S |
| N25 | Checkbox border at rest | (checkbox.tsx@86c813ec:20-24) | **1.41 fail** (#d7d7d7) | **1.48 fail** | S |
| N26 | brand-default on background | Switch on track (packages/ui/src/components/shadcn/ui/switch.tsx@86c813ec:10) | **1.96 fail** | 9.25 | S |
| N27 | white thumb on brand-default | Switch on thumb (switch.tsx@86c813ec:26) | **1.99 fail** | **2.00 fail** | S |
| N28 | accent on background | Switch off track | **1.09 fail** | **1.12 fail** | S |
| N29 | tertiary-foreground on accent | Switch off thumb on its track (switch.tsx@86c813ec:26) | 4.95 | 5.84 | S |
| N30 | primary on background | RadioGroup border and dot (packages/ui/src/components/shadcn/ui/radio-group.tsx@86c813ec:31,37) | **1.99 fail** | 9.12 | S |
| N31 | foreground at 20% over background | Dialog close X at rest: opacity-20 on Studio's body text colour (dialog.tsx@86c813ec:117; apps/studio/styles/globals.css@86c813ec:193-198) | **1.59 fail** (#cbcbcb) | **1.77 fail** | S, departure proposed (study-backed: §8.4) |
| N32 | foreground at 70% over popover | Sheet close X at rest (sheet.tsx@86c813ec:184) | 8.19 | 7.77 | S |

### 8.4 What fails, and what Xadd-in shows today

Dark passes every text pair except the menu shortcut (T39). Its failures are graphics: every control boundary (N2–N7, N25, N28), the Switch thumb (N27) and the dimmed close X (N31). Light fails all of those, and three groups more:
- **The warning hue** as text or as a glyph on a light plate, light only: T21, T35, N14, N17, N19, N20 → DC-A1.
- **Green as text or as a small graphic on white**, light only: T24, N23, N26, N30. text-brand-link (T25) is Supabase's own fix for text. Xadd-in draws no Switch or RadioGroup of its own (they stay native, P); a success glyph would follow DC-A1's rule with `--primary-foreground` on `--primary` (T17, 10.19:1).
- **The focus ring**, light only: N8–N10 → §2 DC-F5 and §4 DC-C8.
- **Every control boundary**, both themes: N2–N7, N25, N28. No Supabase border reaches 3:1; §2 DC-F5 covers it.
- **The close X at rest**, both themes: N31. §4 DC-C4 option A rests it in `text-foreground-lighter`, the legacy name of `--tertiary-foreground` (5.40:1 light, 6.52:1 dark): a Supabase token in a different composition, a study-backed departure.
- **Menu shortcut text**, both themes: T39. It matters only once a menu shows shortcuts; none does today.

Today's Xadd-in pairs (light only; computed) and the Supabase pair that would replace each:

| Today | Ratio | Supabase pair | Ratio | Via | Cls |
|---|---|---|---|---|---|
| Warning dialog title #F0A400 on #FFFFFF (Xadd-in/mbiXaddin/Infrastructure/UI/ModernDialog.cs:184-187; Xadd-in/mbiXaddin/Infrastructure/UI/DialogTheme.cs:118) | **2.10** | foreground on background | 20.28 | DC-A1, §2 DC-F4 | S |
| Warning primary button: white on #F0A400 (Xadd-in/mbiXaddin/Infrastructure/UI/FluentButton.cs:103) | **2.10** | warning Button: foreground on warning-300 | 18.81 | DC-N2 | S |
| DialogTheme.TextMuted #787878 on white, and on FieldFill #F7F7F7 (DialogTheme.cs:58,62) | **4.42**, **4.12** | tertiary-foreground on background, on field | 5.40, 5.26 | §7.10 | S |
| ViewerTheme.TextFaint #969696 (Xadd-in/mbiXaddin/UI/TaskPane/Views/LogViewerPanel.cs:77) | **2.96** | tertiary-foreground | 5.40 | §7.10 | S |
| EtlStyles Muted #A0A0A0 on the #FFFFFF card (Xadd-in/mbiXaddin/UI/TaskPane/EtlStyles.cs:29) | **2.61** | tertiary-foreground on card | 5.49 | §7.10 | S |
| LvlWarn #F0A400 text (LogViewerPanel.cs:85); EtlStyles warning text #C67F00 (EtlStyles.cs:159,170,281) | **2.10**; **3.26** | warning words in foreground, beside a warning glyph | 20.28 | DC-A1 | S |
| Schema Guide priorities 'U' #B49614 and 'I' #D78214 (Xadd-in/mbiXaddin/UI/TaskPane/Views/SchemaGuidePanel.cs:184-185) | **2.87**, **2.96** | the letter in foreground; the hue moves to a fill (DC-A1) | 20.28 | DC-A1 | S |
| IndianRed #CD5C5C (Xadd-in/mbiXaddin/UI/TaskPane/Views/DataExplorerPanel.cs:302) | **3.98** | destructive as text | 5.80 | §7.10 | S |
| Body #323232 | 12.82 | foreground | 20.28 | §7.10 | S |
| Secondary button border #CCCCCC; window border #D8D8D8 (DialogTheme.cs:109,53) | 1.61; 1.43 | input; border | 1.39; 1.19 | §2 DC-F5 | S |
| Close glyph #828282 (DialogTheme.cs:113) | 3.84 | X at rest: 1.59 Supabase-exact, 5.40 at tertiary-foreground | — | §4 DC-C4 | S, departure (study-backed) |
| Primary focus: a white dotted ring on #217346 (FluentButton.cs:97-101) | 5.82 | ring over background | **1.47** | §2 DC-F5, §4 DC-C8 | S |

### 8.5 Focus visibility

| Element | Supabase at the pin | WCAG 2.2 and platform | Xadd-in today | Cls |
|---|---|---|---|---|
| When it shows | `:focus-visible` only, so a click shows no ring (accessibility.mdx@86c813ec:71,75) | WinForms' `ShowFocusCues`, which turns on once the user starts using the keyboard (Windows keyboard cues) | drawn whenever the button is Focused, mouse or keyboard (Xadd-in/mbiXaddin/Infrastructure/UI/FluentButton.cs:97) | S (the WinForms mechanism is G) |
| One indicator | one shared colour for every variant; primary, danger and warning do not change it (accessibility.mdx@86c813ec:77) | — | two indicators: a white dotted ring inside primary buttons, a 2px accent border on secondary ones (FluentButton.cs:97-101,111-112) | S |
| Never removed without a replacement | (accessibility.mdx@86c813ec:76) | SC 2.4.7 Focus Visible (AA) | owner-drawn list rows draw no focus (Xadd-in/mbiXaddin/Infrastructure/UI/LicenseActivationDialog.cs:419-437; LogViewerPanel.cs:1534-1550). WinForms marks the focused row with DrawItemState.Focus, and a token-coloured focus-inset can be drawn there | S |
| Contrast | ring N8–N10 | SC 1.4.11 (3:1); SC 2.4.13 Focus Appearance (AAA): an area at least a 2px perimeter, changing 3:1 between states | — | S (decided in §2 DC-F5 and §4 DC-C8) |
| Never animated | (accessibility.mdx@86c813ec:78) | — | drawn instantly | S |
| Not hidden by other content | — | SC 2.4.11 Focus Not Obscured (Minimum) (AA) | the plan list opens as a ToolStripDropDown over the dialog, and focus moves into it (LicenseActivationDialog.cs:309-344) | G |
| Native controls | — | TextBox, ComboBox and DataGridView draw their own focus | standard controls | P (Supabase still governs: never remove an indicator) |

### 8.6 Keyboard paths

| Path | Supabase at the pin | Platform | Xadd-in today | Cls |
|---|---|---|---|---|
| Reach | every interactive element reachable; anything a mouse does, a keyboard does (accessibility.mdx@86c813ec:24,107) | SC 2.1.1 Keyboard (A), SC 2.4.3 Focus Order (A); WinForms tabs through TabStop controls in TabIndex order | 0 TabIndex assignments, so the order is creation order (grep; Xadd-in/docs/design-system/MBIXADDIN_GLOBAL_MAPPING.md:272,357) | S |
| Activation | Enter and Space activate, with preventDefault (accessibility.mdx@86c813ec:94-100) | a WinForms Button takes Space, and Enter as AcceptButton | the plan picker (a Panel) and the inspector tabs (Labels) handle Click only (LicenseActivationDialog.cs:219-231; Xadd-in/mbiXaddin/UI/TaskPane/Views/EtlInspectorView.cs:151-169) | S |
| Mouse-only controls | — | — | the painted close X is hit-tested on mouse down only; CopyIconButton and the HWID box have TabStop = false (Xadd-in/mbiXaddin/Infrastructure/UI/FluentDialog.cs:326-331; LicenseActivationDialog.cs:197,642-654) | S → DC-A4, §4 DC-C4, DC-C6 |
| Dismissal | Dialog closes on Escape or outside click; AlertDialog only through Cancel, Action or Escape (apps/design-system/content/docs/components/dialog.mdx@86c813ec:13-15; apps/design-system/content/docs/components/alert-dialog.mdx@86c813ec:96-100) | Form.CancelButton | FluentDialog maps Escape through KeyPreview (FluentDialog.cs:50,55); LicenseActivationDialog sets AcceptButton and CancelButton (:302-303) | S |
| Default and first focus | Radix's defaults, not in the checkout | Form.AcceptButton answers Enter | ModernDialog focuses the default button, the first button by default (ModernDialog.cs:106,239,256): Yes in 'Excel is Running' | G → §4 DC-C1 |
| Radio groups | Tab enters once; arrows move; Space selects (accessibility.mdx@86c813ec:111-115) | native RadioButtons in one container behave this way | none today | P (Supabase governs the labels and the grouping) |
| Tabs | Supabase leaves the model to Radix; ScrapeX names WAI-ARIA APG Tabs as the source (ScrapeX/docs/DESIGN-SYSTEM-SOURCES.md:218) | TabControl: Ctrl+Tab and the arrows | the inspector's Labels → §4 DC-C6 | G (the native tab control's keyboard model, as in §4.3; a native TabControl itself is P, and Supabase governs the tab words and the underline recipe) |
| Skip ahead | skip links and jump-to shortcuts for long content (accessibility.mdx@86c813ec:117-125) | no WinForms counterpart; Office moves between its regions with F6 (to verify for task panes) | the Log Viewer's search box | G |
| Ribbon | — | Alt or F10 shows KeyTips; Office draws them, and a tab or control can carry a KeyTip | no KeyTip anywhere, Designer or code (grep; Xadd-in/mbiXaddin/mbiXRibbon.Designer.cs) | P (Supabase governs the labels the KeyTips sit on) → DC-A5 |
| Dialog access keys | silent (web) | Windows convention: an underlined access key; WinForms reads `&` in Text | none: no `&` in any label (grep) | G → DC-A5 |
| Task pane entry | — | Office owns the pane frame and the move into it | native controls inside | P (Supabase governs everything drawn inside the pane) |

### 8.7 AccessibleName and AccessibleRole

Supabase's rules: a meaningful icon gets `aria-label`; a purely visual one gets `aria-hidden`, but never a focusable element (accessibility.mdx@86c813ec:143-159). Button hides its icon container, so its name is its text (Button.tsx@86c813ec:217). An icon-only control carries words: the Dialog close button's sr-only "Close" (dialog.tsx@86c813ec:122). Visual scaffolding gets sr-only text (accessibility.mdx@86c813ec:161-169). Alert has `role="alert"` (alert.tsx@86c813ec:37). Tests find controls by role and name (packages/ui-patterns/src/Dialogs/ConfirmationModal.test.tsx@86c813ec:23). The WinForms counterparts are Control.AccessibleName, AccessibleDescription and AccessibleRole; a custom AccessibleObject (CreateAccessibilityInstance) for painted parts; and AccessibilityNotifyClients when a name or state changes (G: .NET Framework 4.8 WinForms accessibility). Xadd-in sets none of them (grep), and the audit lists them as debt (MBIXADDIN_GLOBAL_MAPPING.md:270,358).

| Control | Today | Role → name | Cls |
|---|---|---|---|
| FluentButton, a Button | PushButton with its Text as name, from Button (FluentButton.cs:22) | unchanged; an icon-only button gets an AccessibleName | S |
| CopyIconButton, a Control with TabStop = false (LicenseActivationDialog.cs:642-654) | no role, no name, unreachable | PushButton named with its label (its words belong to §6) → §4 DC-C13, into which DC-A4 is merged | S |
| Plan picker, a Panel with a Click handler (LicenseActivationDialog.cs:219-231) | no role, unreachable | ComboBox, its value the chosen plan, on the owner-drawn picker → §4 DC-C13 (DC-A4 merged) | S |
| Painted close X (FluentDialog.cs:190-209) | no accessible object | if an X stays (§4 DC-C4), a PushButton named "Close", as Supabase does | S |
| ModernDialog's title and message, painted with TextRenderer (ModernDialog.cs:184-197); Form.Text unset (grep) | a screen reader gets only the focused button's name | Supabase renders them as text parts, AlertDialogTitle and AlertDialogDescription (alert-dialog.tsx@86c813ec:226-253) → DC-A2 | S |
| FileListDialog's file table, painted with DrawString (Xadd-in/mbiXaddin/Infrastructure/UI/FileListDialog.cs:253-288,325-326) | rows not exposed | a native ListView in Details view → DC-A2 | S |
| Owner-drawn ListBox rows: plan list, Log Viewer sidebar (LicenseActivationDialog.cs:311-319; LogViewerPanel.cs:1495-1499) | the ListBox exposes its own items (to verify that each item's name carries what the row draws: price, level) | List and ListItem | P (Supabase governs what each row says) |
| Inspector tab Labels (EtlInspectorView.cs:151-169) | static text | PageTab in a PageTabList, or TabControl → §4 DC-C6 | S |
| Colour-only status: Log Viewer level colours, inspector status dots (LogViewerPanel.cs:84-87; EtlStyles.cs:203-214) | colour alone | a word or glyph beside the colour (SC 1.4.1; MBIXADDIN_GLOBAL_MAPPING.md:275) | G |
| Ribbon controls; icon-only social buttons with ShowLabel = false (mbiXRibbon.Designer.cs:394-426) | Office exposes each control's Label (to verify that a hidden label is still read) | — | P (Supabase governs the words) |
| The ribbon's text progress bar `[■■■■□□□□□□] 40%` in the first-run label and tip (Xadd-in/mbiXaddin/Core/UI/RibbonButtonView.cs:92-128,687) | a screen reader may read every glyph (to verify) | the name carries words and the percent; the bar is decoration. A loading label is verb-ing + object (apps/design-system/content/docs/copywriting.mdx@86c813ec:174-191) | P (Supabase governs the words) |
| Announcements | the inspector's alerts carry role='alert' (EtlStyles.cs:560); ModernDialog plays a system sound per severity (ModernDialog.cs:108-118) | WinForms' UI Automation notifications arrived in .NET Framework 4.8 behind compatibility switches; whether they are on inside Excel's add-in domain is to verify | G |

### 8.8 Windows high-contrast mode

| Element | Source | Proposed behaviour | Xadd-in today | Cls |
|---|---|---|---|---|
| Supabase | silent: no forced-colours handling. ScrapeX records it as a gap to study against CSS Color Adjustment (ScrapeX/docs/DESIGN-SYSTEM-SOURCES.md:214) | the source is Windows' contrast themes | — | G |
| Detection | `SystemInformation.HighContrast`, and `SystemEvents.UserPreferenceChanged` when it changes (.NET Framework 4.8) | read when a dialog opens or a pane activates, like §2 DC-F2's theme read | nothing checks it (grep) | G |
| Palette | Windows contrast themes give colour pairs: Window and WindowText, Highlight and HighlightText, GrayText for disabled, HotTrack for links, ButtonFace and ButtonText | one solid SystemColors palette for every owner-drawn surface → DC-A3 | fixed light colours on every custom surface | N |
| Translucent tokens | contrast themes are solid colours | no alpha: muted, accent, the border alphas and the ring all map to solid pairs | — | G |
| Native controls and SystemColors panes | Windows draws them in the theme (Xadd-in/docs/design-system/MBIXADDIN_UI_AUDIT.md:696-698) | keep | DataExplorerPanel, SchemaGuidePanel, UserGuideView | P (Supabase governs layout, type, spacing, words) |
| Ribbon | Office draws the ribbon in the theme; custom images are drawn as given (to verify) | the label carries the meaning, so an icon that fades loses nothing (apps/design-system/content/docs/icons.mdx@86c813ec:6-10) | 16 and 32px custom images | P (Supabase governs the icon-and-label pairing) |
| IE inspector | how MSHTML treats author colours under a contrast theme is to verify | its CSS is built from the same palette as everything else (DC-A3) | fixed CSS colours | N |

### 8.9 Text size, DPI and target size

| Element | Supabase and WCAG | Xadd-in today | Cls |
|---|---|---|---|
| Text that scales | "legible and scalable" (accessibility.mdx@86c813ec:19); SC 1.4.4 Resize Text (AA) | fonts in points follow display DPI (Xadd-in/mbiXaddin/Infrastructure/UI/DialogTheme.cs:77-78). Layout scales once per process by the primary screen's DPI (:35-43); task panes and the Log Viewer use raw pixels; no per-monitor DPI (MBIXADDIN_GLOBAL_MAPPING.md:276). Whether WinForms in Excel follows Windows' separate "Text size" setting is unverified | G |
| Target size | Supabase gives the Dialog close X an invisible 24px extension (dialog.tsx@86c813ec:118; packages/config/tailwind-plugins/hit-area.css@86c813ec:31-50) and table actions 8px (apps/design-system/content/docs/components/table.mdx@86c813ec:197); SC 2.5.8 Target Size (Minimum) (AA) asks 24 × 24 | at 96 DPI the close box is 28 × 28 (FluentDialog.cs:95-99), the copy button 34 × 26 (LicenseActivationDialog.cs:148,186,204), dialog buttons 84 × 28 (DialogTheme.cs:104-105): all pass | S |

### 8.10 Decision candidates

**DC-A1. The warning hue in the light theme.** Supabase's warning family fails in light wherever the hue is text or a glyph on a light plate: T21 2.89, T35 2.73, N14 2.68, N17 2.89, N19 2.997, N20 2.95. Dark passes all of them at 5.79 or more. Supabase's own on-fill pair passes in both themes (T18: 6.92 light, 10.65 dark).

| Option | Effort | Risk | Impact | Maintenance |
|---|---|---|---|---|
| A. Compose from Supabase's own pairs in light: warning words in `--foreground` or `--muted-foreground`; the hue only as a fill (a `--warning` tile, the warning-200 to -400 plates); any glyph on a warning fill in `--warning-foreground`. A success glyph takes the same rule: `--primary-foreground` on `--primary` (10.19:1). Dark stays Supabase-exact | small: the warning entries of the style tables | low | every warning message, badge and icon passes | one rule, held by ContrastTests (DC-A6) |
| B. ScrapeX's mandate: the icon in warning-600, the words in foreground (ScrapeX/docs/DESIGN-SYSTEM-SOURCES.md:244) | small | on Xadd-in's dialog plate (#fdfdfd) the icon reads 2.997:1, under 3:1; ScrapeX measured 3.05:1 on white | the same as ScrapeX | low |
| C. Supabase exact | none | light fails at 2.68–2.95 | none | none |

Recommended: **A**. It keeps every value Supabase's and changes only the composition. That is the rule ScrapeX's design process writes down: a base value that fails WCAG is not quietly replaced; first find a composition that keeps it (ScrapeX/.claude/skills/design-the-experience/SKILL.md:98-103).
Before → after: today a warning ModernDialog paints its title #F0A400 on white (2.10:1) and its first button white on #F0A400 (2.10:1). After A: the title is #030303 on #fdfdfd (20.28:1); a --warning tile #ca8a10 carries a #080503 triangle (6.92:1); the warning button reads #030303 on warning-300 #fff4d5 (18.81:1). In dark: the tile is #f2af48 with the same glyph ink (10.65:1), and the button text is #edefee on warning-400 #4a2900 (11.30:1).

**DC-A2. Text a screen reader cannot reach.**

| Option | Effort | Risk | Impact | Maintenance |
|---|---|---|---|---|
| A. Real text: Form.Text = the title, so the window has a name; the message in a token-painted, read-only Label; FileListDialog's table as a native ListView in Details view, styled from tokens | medium | ModernDialog's measured layout (wrapping, RTL, icon column) must be re-tested | the title, message and rows are exposed the way the MessageBox fallback exposes them | native controls |
| B. Keep painting; Form.Text = the title, AccessibleDescription = the message, and a custom AccessibleObject per painted row | small to medium | custom accessible objects need their own bounds, navigation and tests | the same reach, if the objects are right | custom accessibility code |
| C. Form.Text only | small | the message and the table stay unreachable | partial | none |

Recommended: **A**: native text is what assistive technology reads most reliably, and the classic MessageBox (MBIXADDIN_GLOBAL_MAPPING.md:341) already proves the path.
Before → after: today, when 'Excel is Running' opens, a screen reader can reach only the focused [Yes] button. The title and the three-way explanation are paint (ModernDialog.cs:184-197; Xadd-in/mbiXaddin/Infrastructure/Update/UpdateService.cs:539-544). After A, the dialog's name is its title and its message is static text, as with the native box. The exact Narrator speech is to verify.

**DC-A3. Behaviour under a Windows contrast theme.**

| Option | Effort | Risk | Impact | Maintenance |
|---|---|---|---|---|
| A. When HighContrast is on, every owner-drawn surface paints from one SystemColors palette instance: Background → Window; Foreground and both lighter text tiers → WindowText (GrayText only when disabled); Border, Input, BorderControlHover → WindowText; a primary fill → Highlight with HighlightText; Ring → a 2px Highlight; status → WindowText plus the icon and word; links → HotTrack; no alpha. The inspector's CSS is built from the same palette | medium: one palette builder and its tests | medium: any surface that bypasses ThemeColors keeps fixed colours (the §7.11 guard closes that) | dialogs follow the user's chosen theme | one more palette instance |
| B. Under high contrast, route alerts to the native MessageBox fallback (DialogHelper's Classic mode, MBIXADDIN_GLOBAL_MAPPING.md:352) and leave the rest | small | the licence and file-list dialogs have no native fallback | partial | low |
| C. Today: fixed light colours | none | the theme is ignored | none | none |

Recommended: **A**.
Before → after: under Windows' Night sky contrast theme, ModernDialog today paints #FFFFFF with #323232 text and a severity-accent button (#217346 for information: Xadd-in/mbiXaddin/Infrastructure/UI/DialogTheme.cs:117), ignoring the user's colours. After A it paints Window and WindowText, the primary button in Highlight and HighlightText, and a 2px Highlight focus ring.

**DC-A4. Keyboard reach for the controls §4 DC-C4 and DC-C6 do not cover.** This candidate first recommended a native ComboBox for the plan picker, where §4 DC-C13 keeps the owner-drawn picker; the editor re-opened the code and merged the two in §4 DC-C13 (§9). The picker's list is already a native ListBox that takes focus when the popup opens and answers Enter and Escape (LicenseActivationDialog.cs:309-344), so keeping the owner-drawn closed box costs only its tab stop, its opening keys and an accessible role, not a re-implemented combo box. The audit's native list keeps existing ComboBoxes native; it does not ask for owner-drawn ones to be converted (MBIXADDIN_GLOBAL_MAPPING.md:326-332; MBIXADDIN_UI_AUDIT.md:1114).

| Option | Effort | Risk | Impact | Maintenance |
|---|---|---|---|---|
| A. The plan picker stays owner-drawn and becomes a tab stop with the combo-box keys (Alt+Down or F4 opens; the list's arrows, Enter and Escape already work) and AccessibleRole ComboBox, its value the chosen plan. The copy button becomes the icon-only button variant: a tab stop, Space and Enter, PushButton with a name. The HWID box becomes a read-only tab stop, so Ctrl+C works | small to medium | low: one accessible object for the closed box, tested by role and name (DC-A6) | the licence dialog works from the keyboard alone, and keeps its look | low |
| B. The plan picker becomes a native ComboBox (DropDownList, owner-drawn items); copy button and HWID box as in A | small to medium | medium: the closed box takes Windows' frame and arrow; whether it keeps two lines at 40px under owner-draw is to verify | the same reach; the dialog's look changes | lower: native combo |
| C. Keep them mouse-only | none | a keyboard user cannot pick a plan | none | none |

Recommended: **A**, as §4 DC-C13.
Before → after: today Tab in the licence dialog ('This device isn't activated yet', LicenseActivationDialog.cs:155) visits only the 'Visit website…' link, Cancel and Send, so the plan cannot be chosen and the device ID cannot be copied without a mouse (LicenseActivationDialog.cs:197,231,260,653). After A, Tab also visits the device ID, the copy button (Space copies) and the plan picker (Alt+Down opens it, the arrows choose, Enter commits), in an order set by TabIndex, and Narrator reads the picker as a combo box with the chosen plan as its value (to verify).

**DC-A5. Keyboard shortcuts: Ribbon KeyTips and dialog access keys.**

| Option | Effort | Risk | Impact | Maintenance |
|---|---|---|---|---|
| A. Explicit KeyTips on the custom tabs and every Release control, `btnFirstRunSetup` included while it shows, kept in one Core/UI table with a uniqueness test per tab. Access keys (`&`) on dialog buttons, except those Enter and Escape already answer; FluentButton's painted text hides the underline until keyboard cues show | small to medium | a clash with a built-in KeyTip on the same tab (to verify); the length limit (1–3 characters) to verify | the same letters on every machine, written down | one table and its test |
| B. Office's automatic KeyTips and no access keys, as today | none | automatic letters may shift when grpFirstRunSetup appears and leaves (to verify) | none | none |
| C. A KeyTip for btnFirstRunSetup only | small | the rest stays undocumented | partial | low |

Recommended: **A**.
Before → after: today a keyboard user reaches a RateX control through letters Office assigns, which the add-in neither documents nor tests; during first run the setup button has no KeyTip of its own. After A, the first-run button has a fixed KeyTip while it shows, and every Release control keeps one letter sequence whether or not the setup group is present.

**DC-A6. How accessibility is tested.** Supabase tests by role and name (ConfirmationModal.test.tsx@86c813ec:23). Xadd-in's UI.Tests is net8 and cannot load WinForms (Xadd-in/tests/UI.Tests/UI.Tests.csproj:4). SyncDb.Tests already runs on net48 on the windows-2022 CI runner (Xadd-in/tests/SyncDb.Tests/SyncDb.Tests.csproj:4; Xadd-in/.github/workflows/ci.yml:35,55).

| Option | Effort | Risk | Impact | Maintenance |
|---|---|---|---|---|
| A. Two layers. In UI.Tests (net8): ContrastTests asserts every §8.2 and §8.3 pair against its threshold or a recorded departure, using the pure ThemeColors. In a new net48 WinForms project: each owner-drawn control is created and its AccessibilityObject Role and Name asserted, the counterpart of getByRole | medium | WinForms tests need an STA thread on the hosted runner (to verify) | names, roles and contrast cannot regress silently | moderate |
| B. A source guard only: every Control subclass under Infrastructure/UI sets AccessibleRole, and every icon-only use sets AccessibleName | small | proves presence, not correctness | partial | low |
| C. A manual Narrator and Accessibility Insights pass per release | small each time | regressions between passes | low | per release |

Recommended: **A**, in line with TESTING.md's rule that a test must be seen failing (Xadd-in/tests/TESTING.md:9-35).
Before → after: today nothing would notice if the copy button lost its accessible name, because it never had one (LicenseActivationDialog.cs:642-654). After A, a test creates the button and fails unless Role is PushButton and Name is its label. In light, a later palette change that put text-warning on the canvas fails ContrastTests at 2.89:1.

### 8.11 Unresolved

- SIZE_VARIANTS lives in packages/ui/src/lib/constants.ts, outside the sparse checkout. ControlSize's heights rest on §2.10's corroboration, and whether xxlarge and xxxlarge belong to it is unknown (Button.tsx@86c813ec:8,126-133).
- Whether `System.Drawing.Color` compiles in UI.Tests as net8.0 without the -windows target. A build answers it before DC-N1 is planned.
- Narrator's behaviour, all to verify on Windows 11 with Excel 365: ribbon controls with ShowLabel = false; the `■`/`□` progress glyphs in a ribbon label; AccessibleDescription on a borderless Form.
- Office's automatic KeyTips: how they are assigned, whether they shift when grpFirstRunSetup appears and leaves, the KeyTip length limit, and whether VSTO exposes a KeyTip on a RibbonGroup.
- Custom ribbon images under a Windows contrast theme; MSHTML author colours under a contrast theme.
- How keyboard focus enters and leaves a VSTO custom task pane (F6, Ctrl+Space), and whether Tab stays inside the pane.
- Whether .NET Framework 4.8's UI Automation notification and live-region support is switched on in Excel's add-in AppDomain.
- Whether Windows' Text size setting reaches WinForms dialogs hosted in Excel.
- Whether shipping the Supabase notice in the ClickOnce payload is required. ScrapeX ships its notice on the cautious reading (ScrapeX/design/supabase.NOTICE.txt:71-84); this is not legal advice.
