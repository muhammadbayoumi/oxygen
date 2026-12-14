"""Builds the mbi-window parts map: a labelled sketch of the window, the Settings window and
the pop-ups, a table of the parts, and a table of every button with its scope (fixed in every
product, or per product) and its state (active, or inactive until decided).

usage: python -I build_parts_page.py <svg dir> <out index.html> [<out buttons.md>]
The optional third path receives the buttons table as Markdown, for the record.
The SVGs are untrusted downloads: only whitelisted shapes with numeric or path-data values
are copied into the page; anything else stops the build.
"""
import html
import re
import sys
from pathlib import Path

svg_dir, out = (Path(a) for a in sys.argv[1:3])
md_out = Path(sys.argv[3]) if len(sys.argv) > 3 else None
LSHA = "3c3f548ec1fffe0bd9d0d9661250e9559d586bf0"
e = html.escape
FIX, PER, ON, OFF = "fixed", "per", "on", "off"
OK = "ok"  # a piece the owner approved after its review; True marks one still proposed

# Pieces: (code, name, Arabic name, what it holds, review state: False, True for proposed, or OK)
PARTS = [
    ("A", "Title bar", "شريط العنوان", "The strip across the top, 44 high as in Claude. Dragging it moves the window. While the side pane is open, the pane's header takes the strip's right part.", False),
    ("A1", "Sidebar header", "رأس القائمة الجانبية", "As in Claude: menu, sidebar toggle, back, forward, and the mode switch at the end. No mark or name.", OK),
    ("A2", "Page header", "رأس الصفحة", "As in Claude's newer pictures: the page title, whose {cd} opens the title menu (G1); then the page's main action, Share and the Activity panel toggle. No path and no More: Claude's newer top row has neither. It ends where the side pane begins; the side pane toggle moves to D1.", OK),
    ("A3", "Window controls", "أزرار النافذة", "Minimize, maximize or restore, close, in Windows' own glyphs, 46 wide each as in Claude. Desktop only.", False),
    ("B", "Sidebar", "القائمة الجانبية", "Three states: expanded, icons only, hidden.", False),
    ("B1a", "Top block", "الكتلة العليا", "As in Claude: a block of fixed items at the top (New, Search, Projects, Artifacts, Plugins in Claude), then More.", OK),
    ("B1b", "Groups", "المجموعات", "Groups under small headings that fold: {cd} open, {cr} folded. As the roles set, a group for each module holds its pages, and one group holds the tools. An item may have children and a sign at the end of its row.", OK),
    ("B2", "Account button", "زر الحساب", "As in Claude: avatar, name · plan, and a chevron {cd}. It opens the account menu (G4). The same in every product.", OK),
    ("C", "Main area", "المنطقة الرئيسية", "The open section's page. Claude's main area holds the conversation and its message box instead.", False),
    ("C1", "Page", "الصفحة", "The section's content: banners, cards, tables, an empty state while nothing is open.", False),
    ("D", "Side pane", "اللوحة الجانبية", "Beside the page, shown or closed. As in Claude, it runs the full height of the window when open, and its header takes the top row between A2 and A3.", False),
    ("D1", "Pane header", "رأس اللوحة", "In the top row, as in Claude: the open tabs (an icon and a label each; the open one is a raised pill; a long label fades out), {cd} beside some kinds of tab (the pictures show it beside an Artifacts tab only), + to open a tab (G5), the move button (G6), and the side pane toggle just before A3. No Close button.", OK),
    ("D2", "Tab toolbar", "شريط أدوات التبويب", "A row under the top row that belongs to the open tab, as in Claude: the tab's title, whose {cd} opens the tab's menu (G1), and the tab's own buttons. The mock-up's caption, such as \"Selected row · 3\", becomes the title.", OK),
    ("D3", "Pane body", "محتوى اللوحة", "The open tab's content.", False),
    ("D4", "Pane edge", "حافة اللوحة", "The line between the page and the pane, the full height of the window. Drag it to make the pane wider or narrower; the pictures do not show the drag.", OK),
    ("D5", "Activity panel", "لوحة النشاط", "A second panel on the right, opened by its button in A2 (Ctrl+Shift+A in Claude). It sits under the top row, which runs on above it. In Claude it shows the session: where it runs, how much context it has used, and what it made. Here, as its role says, it shows each running job with its progress and Cancel, then what the job made; which jobs there are is per product.", OK),
    ("E", "Status line", "سطر الحالة", "A line along the bottom of the main area only, as Claude's line under its message box; not a strip across the window. The sidebar's bottom keeps B2, and the side pane runs to the window's bottom.", False),
    ("E1", "Status message", "رسالة الحالة", "At the start of the line: Ready, Loading, and the result of the last action. Retry sits beside a status that can be retried, such as Waiting for Excel.", OK),
    ("E2", "Indicators", "المؤشرات", "At the end of the line, where Claude shows the model, the effort, the permission mode and a ring: here the window's look, theme and direction, fixed in every product, then the data source and the product's own, per product.", OK),
    ("F", "Settings window", "نافذة الإعدادات", "Opens over the window, which dims behind it. In Claude about 1,026 by 581 in a 1,280 by 672 window, centred, with rounded corners.", False),
    ("F1", "Settings header", "رأس الإعدادات", "The title at the start and Close at the end, 44 high, as in Claude.", False),
    ("F2", "Settings navigation", "تنقل الإعدادات", "As in Claude: Search, then the sections in groups split by short lines, the open one a grey pill. Claude's own sections stay, inactive and per product: Account, Billing, Usage; Your Claude, Capabilities, Notifications, Privacy, Wellbeing beside Appearance; Plugins, Code. Ours: Appearance, Accessibility, Language, then Window at the end, where Claude has Desktop app, and About after it, as in the mock-up.", OK),
    ("F3", "Settings content", "محتوى الإعدادات", "As in Claude: headings that split the page, then rows of a title (with a small tag when needed, such as Claude's Local only), a description under it, and the control at the end: a button, a switch, a list or a text box. The rows are the mock-up's: Look, Theme, the fonts and Density, Motion and Contrast, Banners, Language, and the Window section's.", OK),
    ("G", "Menus and dialogs", "القوائم والنوافذ المنبثقة", "Small layers that open over the window.", False),
    ("G1", "Title menu", "قائمة العنوان", "Opens from {cd} beside a title, as in Claude: the page title's in A2, or the open tab's in D2. A muted line first (in Claude, when it was updated), then the actions in groups split by lines, Delete last in red. What it lists is per product.", OK),
    ("G2", "Confirm dialog", "نافذة التأكيد", "Before an action that cannot be undone: a title, one line of text, Cancel and the action. No picture of Claude's yet.", False),
    ("G3", "Tooltip", "التلميح", "Names an icon button on hover or keyboard focus and, as in Claude, gives its shortcut after the name in grey: a near-black box just under the button.", OK),
    ("G4", "Account menu", "قائمة الحساب", "Opens from B2, as in Claude: who is signed in, then Settings, Usage, Language, Help, Send feedback; Upgrade plan, Get apps and extensions; the product's own; Log out.", OK),
    ("G5", "Tab menu", "قائمة التبويبات", "Opens from + in D1, as in Claude: the kinds of tab a product offers, each with its shortcut.", OK),
    ("G6", "Move menu", "قائمة النقل", "Opens from the move button in D1, as in Claude: move this tab to the left, right, top or bottom; Expand; Open in new window.", OK),
    ("G7", "App menu", "قائمة التطبيق", "Opens from Menu in A1, as in Claude: File, Edit, View, Go and Help, each opening a submenu that no picture shows.", OK),
]

# Buttons: (piece, button, glyphs, scope, state, scope set by the owner, note)
BUTTONS = [
    ("A1", "Menu", "menu", FIX, OFF, False, "Opens the app menu (G7), as in Claude. Inactive until we decide what G7's submenus hold."),
    ("A1", "Sidebar toggle", "panel-left", FIX, ON, False, "Moves here from A2, as in Claude."),
    ("A1", "Back", "chevron-left", FIX, ON, False, ""),
    ("A1", "Forward", "chevron-right", FIX, ON, False, ""),
    ("A1", "Mode switch (Chat | Code in Claude)", "messages-square code-xml", PER, OFF, False, ""),
    ("G7", "File, Edit, View, Go, Help", "chevron-right", FIX, OFF, False, "The same five in every product, as in Claude; each opens a submenu that no picture shows. Help is also in G4."),
    ("A2", "Page title", "chevron-down", FIX, ON, False, "Its {cd} opens the title menu (G1), as the session title's does in Claude. No path: Claude shows the title alone."),
    ("A2", "The page's main action", "", PER, ON, False, "Such as Open. The page's other actions move to the title menu (G1)."),
    ("A2", "Share", "upload", PER, OFF, False, "An icon alone in the newer pictures (17 to 21); icon and label in the earlier ones (1 to 14)."),
    ("A2", "Activity panel toggle", "list", FIX, ON, False, "Opens D5; Ctrl+Shift+A in Claude."),
    ("G1", "When it was updated", "", PER, ON, False, "A muted line, not a button. Here, when the page's data was loaded."),
    ("G1", "The page's own actions", "", PER, ON, False, "Each product's, moved here from A2."),
    ("G1", "Share, Export, Open in web", "upload arrow-down-to-line external-link", PER, OFF, False, "Claude's first group in an artifact's menu."),
    ("G1", "Pin, Install as app, Rename, Duplicate", "pin laptop pencil copy", PER, OFF, False, "Install as app carries a Beta tag in Claude."),
    ("G1", "Add to project, Refresh, Details, Give feedback", "archive rotate-cw info megaphone", PER, OFF, False, "Add to project and Details open submenus {cr}."),
    ("G1", "Delete", "trash-2", PER, OFF, False, "Last, alone, in red."),
    ("G2", "Cancel", "", FIX, ON, False, "The same in every product."),
    ("G2", "The action", "", PER, ON, False, "Named by the button that asks, with its confirm text."),
    ("A3", "Minimize, maximize or restore, close", "", FIX, ON, False, "Windows' own glyphs; desktop only."),
    ("B1a", "New", "plus", PER, OFF, False, ""),
    ("B1a", "Search", "search", PER, OFF, False, ""),
    ("B1a", "Projects", "archive", PER, OFF, False, "Carries a Beta tag in Claude."),
    ("B1a", "Artifacts", "layers-2", PER, OFF, False, ""),
    ("B1a", "Plugins", "unplug", PER, OFF, False, ""),
    ("B1a", "More", "ellipsis", FIX, ON, False, "Shows the items that do not fit."),
    ("B1b", "Fold or open a group", "chevron-down chevron-right", FIX, ON, False, ""),
    ("B1b", "A group for each module, holding its pages, and a group for the tools", "", PER, ON, False, "RebarX's first: a group named RebarX, holding Piles and its pages."),
    ("B1b", "Child items and end-of-row signs", "", PER, ON, False, "A count, a warning or a merged mark, when a product needs them."),
    ("B2", "Account button", "chevron-down", FIX, ON, True, "Opens G4. Where nobody signs in, as in the ScrapeX Console, it shows the product's mark and name."),
    ("G4", "Who is signed in", "", PER, ON, False, "A line, not a button: the user, or the product when there is no user."),
    ("G4", "Settings", "settings", FIX, ON, True, "Opens F. Ctrl+, as in Claude."),
    ("G4", "Usage", "gauge", PER, OFF, True, "A product may drop it, change its job, hide it, or put another button in its place."),
    ("G4", "Language", "globe", FIX, ON, True, "Opens Settings at Language."),
    ("G4", "Help", "circle-help chevron-right", FIX, OFF, True, "Opens a submenu; what it holds is to decide."),
    ("G4", "Send feedback", "message-circle", PER, OFF, False, ""),
    ("G4", "Upgrade plan", "circle-arrow-up", PER, OFF, False, ""),
    ("G4", "Get apps and extensions", "monitor-smartphone", PER, OFF, False, ""),
    ("G4", "The product's own", "", PER, ON, False, "Where a product's own buttons go in the account menu, by the owner's answer of 2026-12-12 (Xadd-in#267, issuecomment-7651630187)."),
    ("G4", "Log out", "log-out", PER, OFF, False, "Only where a product has sign-in."),
    ("D1", "Tabs", "", FIX, ON, False, "An icon and a label each; the open one is a raised pill. The kinds a product offers come from G5."),
    ("D1", "Chevron beside a tab", "chevron-down", PER, OFF, False, "Beside an Artifacts tab in the pictures (18 to 20), not beside Files or Background tasks (17). What it opens does not show."),
    ("D1", "Open a tab", "plus", FIX, ON, False, "Opens G5."),
    ("D1", "Move", "maximize-2", FIX, OFF, False, "Opens G6."),
    ("D1", "Side pane toggle", "panel-right", FIX, ON, False, "Moves here from A2. It sits just before A3 and stays there when the pane is closed. It replaces the old Close button."),
    ("D2", "Tab title", "chevron-down", PER, ON, False, "Such as \"Selected row · 3\". Its {cd} opens the tab's menu (G1), as an artifact's title does in Claude."),
    ("D2", "The tab's own buttons", "", PER, ON, False, "28 by 28, as in Claude. Its Files tab has collapse all, tree view and more; an artifact has comments, with {cd}, and Share."),
    ("D5", "Each running job, then what it made", "", PER, ON, False, "RebarX's first: writing the bar schedule, then the sheet it wrote."),
    ("D5", "Cancel, on a running job", "x", FIX, ON, False, ""),
    ("D5", "Open what it made", "external-link", PER, ON, False, "RebarX: the sheet it wrote."),
    ("G5", "The product's kinds of tab", "", PER, ON, False, "RebarX's: Issues, Details and Help. Drawing waits, inactive."),
    ("G5", "Changes", "diff", PER, OFF, False, "Ctrl+Shift+D in Claude."),
    ("G5", "Browser", "globe", PER, OFF, False, "Ctrl+Shift+B in Claude."),
    ("G5", "Files", "folder", PER, OFF, False, "Ctrl+Shift+F in Claude."),
    ("G5", "Terminal", "terminal", PER, OFF, False, "Ctrl+` in Claude."),
    ("G5", "Side chat", "messages-square", PER, OFF, False, "Ctrl+; in Claude."),
    ("G5", "Artifacts", "layers-2", PER, OFF, False, ""),
    ("G6", "Move this tab to the left, right, top or bottom", "panel-left panel-right panel-top panel-bottom", FIX, OFF, False, ""),
    ("G6", "Expand", "maximize-2", FIX, OFF, False, "Ctrl+Shift+\\ in Claude."),
    ("G6", "Open in new window", "app-window", FIX, OFF, False, ""),
    ("E1", "Retry, beside a status that can be retried", "rotate-cw", PER, ON, False, "Xadd-in: Waiting for Excel."),
    ("E2", "Look, theme, direction", "", FIX, ON, False, "Text for now. Whether each opens a picker, as in Claude, is asked with part 6 (Xadd-in#306)."),
    ("E2", "Data source, and the product's own", "", PER, ON, False, "Such as the workbook's state or the count of issues."),
    ("F1", "Close", "x", FIX, ON, False, ""),
    ("F2", "Search settings", "search", FIX, ON, False, ""),
    ("F2", "Account, Billing, Usage", "user credit-card gauge", PER, OFF, False, "Claude's first group. Only where a product has sign-in; Usage as in G4."),
    ("F2", "Appearance", "palette", FIX, ON, False, ""),
    ("F2", "Accessibility, Language", "accessibility globe", FIX, ON, False, "Ours: Claude's list has neither."),
    ("F2", "Your Claude, Capabilities, Notifications, Privacy, Wellbeing", "concierge-bell briefcase bell shield heart", PER, OFF, False, "Claude's, beside Appearance. Your Claude takes the product's name."),
    ("F2", "The product's own sections", "", PER, ON, False, "In their own group before Window, where Claude has Plugins and Code."),
    ("F2", "Plugins, Code", "unplug code-xml", PER, OFF, False, "Claude's third group."),
    ("F2", "Window", "app-window", FIX, ON, False, "At the end, where Claude has Desktop app; About follows it."),
    ("F2", "About", "info", FIX, ON, False, "The version and the licences."),
    ("F3", "Theme: System, Light, Dark", "monitor sun moon", FIX, ON, False, ""),
    ("F3", "Row controls: button, switch, list, text box", "chevron-down", FIX, ON, False, "As in Claude. Its switch is 36 by 20 and blue (#257DE0) when on, the blue of the Activity panel's meter. You chose this blue for Clay's switches and meters; its dark-theme value is not measured yet."),
    ("F3", "Look: Clay, Mint", "", FIX, ON, False, "Both looks ship in Oxygen v0.1.0 (oxygen#9)."),
    ("F3", "Interface font, Headings font, Code and log font, Density", "", FIX, OFF, False, "Inactive until Oxygen holds the values each may take. Fonts come with its families, after colour (oxygen#9)."),
    ("F3", "Motion: System, Reduce · Contrast: System, More", "", FIX, OFF, False, "Inactive until Oxygen holds motion and the raised contrast. No choice overrides Windows' own setting."),
    ("F3", "Banners: Stay until closed, Close after 8 s", "", FIX, ON, False, "8 seconds is the mock-up's value. The first choice keeps a banner until it is closed."),
    ("F3", "Language: English, العربية", "", FIX, ON, False, "The direction follows the language. The window translates its own words, and each product its own."),
    ("F3", "Sidebar at start, Side pane at start, Reset", "", FIX, ON, False, "The Window section. Side pane at start sets whether the pane is open when the window opens; each page still names the tab it shows."),
]

# The role of each part, asked for on 2026-12-08: (code, name, Arabic name, role, Arabic role,
# what goes in it, what never goes in it, RebarX's first version, what it rests on, review state)
ROLES = [
    ("A", "Title bar", "شريط العنوان",
     "Getting around, this page, and the window", "التنقل، وهذه الصفحة، والنافذة",
     "A1: the app menu, the sidebar toggle, back and forward through the pages visited, and the mode switch. "
     "A2: the open page's title, whose {cd} opens the page's other actions (G1); one main action; Share; the Activity panel toggle. "
     "A3: minimize, maximize, close.",
     "The page's content. A second action beside the main one: the page's other actions wait in its title menu (G1).",
     "Write schedule is the main action; Export DXF joins the title menu when it comes.",
     "Claude's top row (issuecomment-7491745282, -7493599090, -7491561757). StationX's design put the title and a row of actions in a header under it (design-shell 5.4); here they move up into A2.",
     OK),
    ("B", "Sidebar", "القائمة الجانبية",
     "Where I can go", "إلى أين أذهب",
     "B1a: entries for the whole product that are not pages, such as New and Search. "
     "B1b: a group for each module, holding its pages, and a group for the tools; a page's row may show its count of errors. "
     "B2: who is signed in, and the account menu (G4).",
     "A page's content or actions. Settings, which open from the account menu.",
     "A group named RebarX, holding Piles and its pages; the other elements join it later.",
     "Claude's sidebar (issuecomment-7491745282, -7492255666). StationX's design: sections in groups, with counts from the checks (design-shell 5.3).",
     OK),
    ("C", "Main area", "المنطقة الرئيسية",
     "What I am working on, one page at a time", "ما أعمل عليه، صفحة واحدة في كل مرة",
     "The open page: its tables, fields and check results; its banners, such as a read-only file or Excel busy; its empty and loading states; and under it, the status line (E).",
     "Navigation. A second page beside the first: a view that helps goes in a side-pane tab (D).",
     "Six input tables: Settings, PileTypes, LongitudinalZones, SpiralZones, RingZones and Piles, each column's unit in its header.",
     "Claude's main area holds the conversation. StationX's design: the centre body and its blocks, such as the table editor (design-shell 5.4).",
     OK),
    ("D", "Side pane", "اللوحة الجانبية",
     "What helps with this page, one tab each", "ما يساعدني في هذه الصفحة، كل عرض في تبويب",
     "Tabs a product supplies, each a view beside the page; the open tab's title and own buttons (D2), and its content (D3). "
     "Each page names the tab it opens with, or none. The side pane toggle opens and closes it, and its edge (D4) sets its width.",
     "The page's own editing, which stays in C. Background work, which goes to D5.",
     "Issues, the list of findings, where a click selects the cell an issue points to; Details; Help. Drawing waits, inactive, until it is decided.",
     "Claude's side pane (issuecomment-7492881276). StationX's design: tabs, each section naming its tab (design-shell 5.5).",
     OK),
    ("D5", "Activity panel", "لوحة النشاط",
     "What is running, and what it made", "ما الذي يعمل الآن، وما الذي أنتجه",
     "Background work and its results: a calculation, a write to Excel, an export, each with its progress, Cancel, and what it produced. "
     "In Claude it shows the session: where it runs, how much context it has used, and what it made.",
     "A view of the page's data: Details stays a side-pane tab.",
     "Writing the bar schedule: its progress, then the sheet it wrote.",
     "Claude's Activity panel (issuecomment-7492881276). StationX's design gave progress with Cancel to the status bar (design-shell 5.6); here its detail moves to D5, and the line keeps a few words.",
     OK),
    ("E", "Status line", "سطر الحالة",
     "Whether all is well, in one line under the page", "هل كل شيء على ما يرام، في سطر واحد تحت الصفحة",
     "E1: Ready, Loading, the last action's result, a few words on what is running, Waiting for Excel with Retry. "
     "E2: the look, theme, direction and data source, and a product's own, such as the workbook's state or the count of errors.",
     "A long message, which goes in a banner in C or in D5.",
     "Ready, or a write's result in a few words; the count of issues.",
     "Claude's line under its message box (issuecomment-7493876517, approved). StationX's status bar items (design-shell 5.6) fold into E1, E2 and D5.",
     OK),
    ("F", "Settings window", "نافذة الإعدادات",
     "How I want the app, apart from any project", "كيف أريد التطبيق، بعيدًا عن أي مشروع",
     "Appearance (the look, theme, fonts, density, motion and contrast), Accessibility, Language and Window, fixed; a product's own sections, per product.",
     "A project's data, or a page's own options, which stay on the page.",
     "Nothing of its own.",
     "Claude's Settings (issuecomment-7490619724, -7493599090).",
     OK),
    ("G", "Menus and dialogs", "القوائم والنوافذ المنبثقة",
     "More, when asked", "المزيد عند الطلب",
     "A page's or tab's actions beyond its main one (G1); a confirmation before what cannot be undone (G2); a button's name and shortcut (G3); "
     "the account (G4); the kinds of tab (G5); moving a tab (G6); the app menu (G7).",
     "Anything I need to see while I work, which stays in C or E.",
     "Export DXF, later, in the title menu.",
     "Claude's menus (issuecomment-7492255666, -7492881276, -7493599090).",
     OK),
]
ROLE = {r[0]: r for r in ROLES}

# What the roles change, each waiting for the owner's yes or no: (title, what changes)
DECISIONS = [
    ("The page's header moves into the top row.",
     "StationX's design drew a header under the top row: the title, a subtitle and a row of actions (design-shell 5.4). "
     "As in Claude, A2 now holds the title and one main action, and the page's other actions wait in its title menu (G1)."),
    ("Show drawings goes.",
     "StationX's design showed it while the side pane was closed (design-shell 5.4 and 5.5). "
     "The side pane toggle opens the pane on the tab the page names, so one button does the job."),
    ("The live subtitle goes.",
     "StationX's design wrote counts such as \"1 error · 2 differences\" under the title (design-shell 5.4). "
     "A page's count sits on its row in B1b instead, and the open page's in E2."),
    ("The status bar's items find new homes.",
     "StationX's design drew a status bar across the window (design-shell 5.6). With E a line under the page: "
     "the workbook's state and the counts go to E2; the message, and a few words on what is running, to E1; "
     "progress with Cancel, and what an action made, to D5."),
    ("D5 is activity; findings and Details are side-pane tabs.",
     "The mock-up's Details tab stays a side-pane tab, where RebarX asks for it: this answers the question the parts left open. "
     "RebarX reports each data problem as an issue, with a severity and what it stops (Xadd-in#231, issuecomment-7507993291). "
     "A list of them that stays in sight, where a click selects the cell an issue points to, is a view that helps with the page: a side-pane tab, Issues, which RebarX's pages open with. "
     "The issues could have gone in Details or in D5; D5 is proposed for activity alone."),
    ("A group for each module.",
     "The mock-up's sidebar had one group named Modules, listing StationX and Price analysis. "
     "As RebarX asks, each module becomes a group holding its pages, and the tools keep a group of their own."),
]

# Supabase at the pin and Microsoft's guidance beside each role, as the owner's rule asks of
# every Xadd-in study: (code, what Supabase says, what Microsoft says, how it sits with the role)
COMPARE = [
    ("A1", "A button toggles the sidebar (sidebar.mdx:1057-1061). Studio's corner holds its organization, project and branch switchers. No back, forward or mode switch.",
     "A menu button toggles the navigation pane, with a back button at its top left [NV]. Back only: forward and a mode switch are not described [BACK]. A title bar's icon opens the system menu [TBD].",
     "The toggle and back agree. Forward and the mode switch are Claude's alone. The app menu (G7) keeps its own Menu button, apart from any icon."),
    ("A2", "One primary button; actions that are related but distinct go in an overflow menu (button.mdx:124-128). Actions sit where the user is already looking (layout.mdx:37-47).",
     "A command bar keeps the most important commands visible and moves the rest to its overflow as the width runs out, about four at 320 wide [CB]. A frequent command gets its own button [MENU].",
     "Supabase matches one main action; Microsoft would show as many as fit. Neither has a title whose {cd} opens actions: in Studio a chevron beside a name switches project."),
    ("A3", "None: Supabase is a web product.",
     "The caption buttons' corner is the system's: nothing interactive under it. Empty title-bar space drags the window, and a double-click maximizes it [TBD]. The title-bar APIs work with WinForms [TBC].",
     "Agrees. It is the drawn title bar's checklist."),
    ("B1a", "The sidebar's sticky top slot; its example is a workspace switcher (sidebar.mdx:543-560). Studio puts Search in its top header.",
     "The pane may hold the app's search [NV]. Fluent's Nav has a slot for search or a primary button [F-NAV].",
     "Agrees."),
    ("B1b", "Groups fold inside a Collapsible, and a badge shows a count (sidebar.mdx:665-741, 999-1021). Studio's groups do not fold; Advisors shows a dot.",
     "Headers label groups; nested items fold, two levels at most [NV]. A count badge is for what needs attention, never for critical errors [IB].",
     "Agrees on folding groups and counts. An error that stops the work belongs in a banner on the page (C); the row's count only points to it."),
    ("B2", "The sidebar footer's example is a user menu: Account, Billing, Sign out (sidebar.mdx:589-644). Studio puts its avatar menu top right.",
     "Account and Help may sit in the pane's footer, and Settings is its own item, pinned last [NV][SET]. Or a person picture beside the caption buttons [TBD].",
     "The place agrees. Microsoft keeps Settings out of the account menu; you set it there."),
    ("C", "A page is a container, breadcrumbs, a header and sections, its width chosen by its content (layout.mdx:6-31). Data Grid for spreadsheet-like editing (tables.mdx:28-32).",
     "The content area shows one page at a time [NV][NAVB]. App-wide status goes in an inline InfoBar [INFOBAR], and a message bar sits under the commands [F-MB].",
     "Agrees: one page, with its banners inline at its top."),
    ("D", "Sheets are side panels, on the right unless there is a strong reason, and modal by default (modality.mdx:62-74). Studio's right pane resizes and shows one panel at a time, each with its own header button: no tabs.",
     "Fluent's inline drawer holds supplemental content beside the page, and one button opens and closes it [F-DRW]. Tabs suit related views; a dropdown when space is narrow [F-TAB].",
     "Agrees on the role, the toggle and the side. Tabs: Fluent has them; Studio uses buttons instead."),
    ("D5", "No such panel: progress toasts, and running queries in a sheet where each can be stopped (sonner.mdx:110-112).",
     "Progress toasts for what the user started, and a notification centre on the right [F-TOAST][F-DRW]. Stop or Cancel for long work [PB].",
     "The content agrees. A docked panel for it is Claude's alone."),
    ("E", "No status bar for the window: app notices go in a top banner. The table editor's footer sits under its grid only, with paging and the record count (Footer.tsx:29-44).",
     "Only the Windows 7 guide covers status bars: at the bottom of a primary window, for state and background progress, never a second toolbar [SB]. WinUI and Fluent 2 have none.",
     "Under the page matches Supabase's footer; Windows 7 ties the bar to the window. Its Retry, and any indicator that can be clicked, need care."),
    ("F", "Settings are a page: one column, small width (layout.mdx:23-27, 57-60). Studio's account settings are a full page with a grouped side menu.",
     "WinUI: a settings page that fills the window, its changes applied at once, its entry pinned at the bottom of the pane [SET]. Only the Windows 7 guide uses a modal options window [PW].",
     "A window over the main one sides with Claude and Windows 7; Supabase and WinUI use a page."),
    ("G", "An alert dialog for what cannot be undone, and typed confirmation for the most destructive (modality.mdx:33-46). Overflow menus hold extra actions, and a tooltip says why.",
     "Confirm only what cannot be undone and costs much; otherwise offer Undo [CONF][DF]. Icon buttons need tooltips [TT]; a menu's dangerous items go last [F-MENU].",
     "Agrees. Microsoft adds Undo over routine confirmations; Supabase adds typed confirmation."),
]
# Where they disagree, with each other or with a role: (title, text)
COMPARE_NOTES = [
    ("One main action, or as many as fit (A2).",
     "Supabase shows one primary button and puts the rest in a menu; Microsoft shows as many as fit before its overflow. The roles follow Supabase and Claude. Under Microsoft's way, A2 would show a page's frequent actions while they fit, and G1 would keep the rest."),
    ("The chevron beside a title (A2, D2).",
     "In Claude it opens the page's actions; in Supabase's Studio a chevron beside a name switches to another organization or project. Neither source gives it Claude's meaning, so it rests on Claude alone."),
    ("Errors in the sidebar (B1b).",
     "Microsoft keeps critical errors out of count badges: a count is for what needs attention. So an error that stops the work shows as a banner on the page, and the row's count points to it."),
    ("The status line (E).",
     "You approved it as a line under the page, which matches Supabase's footer under its grid. The Windows 7 guide ties the bar to the window and keeps it from becoming a second toolbar. Open: whether E's items open what they report, as Claude's do, or only show it."),
    ("Settings as a window (F).",
     "As in Claude and the mock-up you approved, Settings opens over the window. Supabase and WinUI use a page that fills it. Only the Windows 7 guide has a modal options window, and that one waits for OK; Claude's applies each change at once."),
    ("Back and forward (A1).", "Microsoft describes back only. Forward is Claude's."),
    ("Where the sidebar hides.",
     "Claude hides it at a content width of 700 (measured). WinUI shows icons only from 641 to 1,007 and a menu button at 640 and below [NV][BRK]; Fluent's web Nav becomes an overlay at 640 and has no icon rail [F-NAV]; Supabase's rail becomes a sheet below 768 (use-mobile.tsx:3). The roles follow Claude's 700."),
    ("Two notes on the sources.",
     "Four of Microsoft's pages here, status bars and the options window among them, are the Windows 7 guide, never brought up to date. And Supabase documents Ctrl+B for its sidebar while its own code has the shortcut commented out (sidebar.mdx:393-397 against sidebar.tsx:92-103); Claude's Ctrl+B is still to measure."),
]
# Microsoft's pages, by key: (key, URL, the date the page shows)
COMPARE_SOURCES = [
    ("NV", "https://learn.microsoft.com/en-us/windows/apps/develop/ui/controls/navigationview", "2026-10-02"),
    ("BRK", "https://learn.microsoft.com/en-us/windows/apps/design/layout/screen-sizes-and-breakpoints-for-responsive-design", "2026-07-13"),
    ("NAVB", "https://learn.microsoft.com/en-us/windows/apps/design/basics/navigation-basics", "2025-04-15"),
    ("BACK", "https://learn.microsoft.com/en-us/windows/apps/develop/ui/navigation/navigation-history-and-backwards-navigation", "2026-09-19"),
    ("TBD", "https://learn.microsoft.com/en-us/windows/apps/design/basics/titlebar-design", "2024-07-31"),
    ("TBC", "https://learn.microsoft.com/en-us/windows/apps/develop/title-bar", "2026-10-13"),
    ("CB", "https://learn.microsoft.com/en-us/windows/apps/develop/ui/controls/command-bar", "2026-10-13"),
    ("MENU", "https://learn.microsoft.com/en-us/windows/apps/develop/ui/controls/menus-and-context-menus", "2026-10-13"),
    ("IB", "https://learn.microsoft.com/en-us/windows/apps/develop/ui/controls/info-badge", "2026-02-28"),
    ("INFOBAR", "https://learn.microsoft.com/en-us/windows/apps/develop/ui/controls/infobar", "2026-02-25"),
    ("TT", "https://learn.microsoft.com/en-us/windows/apps/develop/ui/controls/tooltips", "2026-02-25"),
    ("DF", "https://learn.microsoft.com/en-us/windows/apps/develop/ui/controls/dialogs-and-flyouts/", "2026-10-14"),
    ("SET", "https://learn.microsoft.com/en-us/windows/apps/design/app-settings/guidelines-for-app-settings", "2026-04-15"),
    ("SB", "https://learn.microsoft.com/en-us/windows/win32/uxguide/ctrl-status-bars", "2021-06-04, Windows 7 guide"),
    ("PB", "https://learn.microsoft.com/en-us/windows/win32/uxguide/progress-bars", "2021-11-17, Windows 7 guide"),
    ("CONF", "https://learn.microsoft.com/en-us/windows/win32/uxguide/mess-confirm", "2021-08-26, Windows 7 guide"),
    ("PW", "https://learn.microsoft.com/en-us/windows/win32/uxguide/win-property-win", "2021-02-09, Windows 7 guide"),
    ("F-NAV", "https://fluent2.microsoft.design/components/web/react/core/nav/usage", "no date shown"),
    ("F-DRW", "https://fluent2.microsoft.design/components/web/react/core/drawer/usage", "no date shown"),
    ("F-TAB", "https://fluent2.microsoft.design/components/web/react/core/tablist/usage", "no date shown"),
    ("F-MENU", "https://fluent2.microsoft.design/components/web/react/core/menu/usage", "no date shown"),
    ("F-TOAST", "https://fluent2.microsoft.design/components/web/react/core/toast/usage", "no date shown"),
    ("F-MB", "https://fluent2.microsoft.design/components/web/react/core/messagebar/usage", "no date shown"),
]

ALLOWED = {
    "path": {"d"}, "circle": {"cx", "cy", "r"}, "line": {"x1", "y1", "x2", "y2"},
    "rect": {"x", "y", "width", "height", "rx", "ry"}, "polyline": {"points"}, "polygon": {"points"},
    "ellipse": {"cx", "cy", "rx", "ry"},
}
NUM = re.compile(r"-?(?:\d+\.?\d*|\.\d+)(?:[eE][-+]?\d+)?")
PATHD = re.compile(r"[MmLlHhVvCcSsQqTtAaZz0-9eE.,\s+\-]+")
POINTS = re.compile(r"[0-9eE.,\s+\-]+")
ATTR = re.compile(r'([\w:-]+)="([^"]*)"')
ROOT = {"viewBox": "0 0 24 24", "fill": "none", "stroke": "currentColor", "stroke-width": "2",
        "stroke-linecap": "round", "stroke-linejoin": "round"}


def shapes(path):
    text = path.read_text(encoding="utf-8")
    m = re.fullmatch(r"\s*<svg\b([^>]*)>(.*)</svg>\s*", text, re.S)
    if not m:
        sys.exit(f"{path}: not one svg element")
    root = dict(ATTR.findall(m.group(1)))
    for k, v in ROOT.items():
        if root.get(k) != v:
            sys.exit(f"{path}: root {k}={root.get(k)!r}")
    body, pos, kept_all = m.group(2), 0, []
    for em in re.finditer(r"<(\w+)\b([^>]*?)/>", body):
        if body[pos:em.start()].strip():
            sys.exit(f"{path}: unexpected content")
        pos = em.end()
        tag, raw = em.group(1), em.group(2)
        if tag not in ALLOWED or ATTR.sub("", raw).strip():
            sys.exit(f"{path}: <{tag}> not allowed")
        kept = []
        for k, v in ATTR.findall(raw):
            if k == "fill" and v in ("currentColor", "none"):
                kept.append(f'fill="{v}"')
                continue
            if k not in ALLOWED[tag]:
                sys.exit(f"{path}: attribute {k} on {tag}")
            check = PATHD if k == "d" else POINTS if k == "points" else NUM
            if not check.fullmatch(v):
                sys.exit(f"{path}: bad value for {k}")
            kept.append(f'{k}="{v}"')
        kept_all.append(f"<{tag} {' '.join(kept)}/>")
    if body[pos:].strip():
        sys.exit(f"{path}: trailing content")
    return "".join(kept_all)


GLYPHS = sorted({g for b in BUTTONS for g in b[2].split()} | {"chevron-down", "chevron-right"})
symbols = "".join(
    f'<symbol id="l-{n}" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" '
    f'stroke-linecap="round" stroke-linejoin="round">{shapes(svg_dir / "lucide" / (n + ".svg"))}</symbol>'
    for n in GLYPHS)


def ic(n, cls="i"):
    return f'<svg class="{cls}" aria-hidden="true"><use href="#l-{n}"/></svg>'


def b(n, scope=FIX, state=ON):
    cls = "b" + (" per" if scope == PER else "") + (" off" if state == OFF else "")
    return f'<span class="{cls}">{ic(n)}</span>'


def row(n, label, scope, state, extra=""):
    cls = "it" + (" per" if scope == PER else "") + (" off" if state == OFF else "")
    return f'<span class="{cls}">{ic(n)}<span>{e(label)}</span>{extra}</span>'


def review_mark(state):
    """The mark a piece carries: proposed while it waits for the owner, approved once they said yes."""
    if state is True:
        return '<em class="prop">proposed</em>'
    if state == OK:
        return '<em class="apr">approved</em>'
    return ""


def tag(code):
    return f'<b class="tag">{code}</b>' + review_mark(STATE.get(code, False))


def p(code):
    return f'data-p="{code}"'


def fmt(text):
    """Escapes text, then swaps the {cd} and {cr} tokens for the chevrons they name."""
    return e(text).replace("{cd}", ic("chevron-down", "i inl")).replace("{cr}", ic("chevron-right", "i inl"))


STATE = {c: ch for c, *_, ch in PARTS}
CAPS = ('<span class="cap"><svg viewBox="0 0 16 16" aria-hidden="true"><path d="M3 8h10"/></svg></span>'
        '<span class="cap"><svg viewBox="0 0 16 16" aria-hidden="true"><rect x="3.5" y="3.5" width="9" height="9" rx="1"/></svg></span>'
        '<span class="cap"><svg viewBox="0 0 16 16" aria-hidden="true"><path d="M4 4l8 8M12 4l-8 8"/></svg></span>')

window = f"""
<div class="win" role="img" aria-label="Sketch of the mbi-window parts">
 <div class="r a1" {p('A1')}>{tag('A1')}{b('menu', FIX, OFF)}{b('panel-left')}{b('chevron-left')}{b('chevron-right')}<span class="grow"></span><span class="sw per off">{ic('messages-square')}{ic('code-xml')}</span></div>
 <div class="r a2" {p('A2')}>{tag('A2')}<span class="tt2"><b>A page</b>{ic('chevron-down')}</span><span class="grow"></span><span class="act per">Open</span>{b('upload', PER, OFF)}{b('list')}</div>
 <div class="side">
  <div class="r col b1a" {p('B1a')}>{tag('B1a')}<div class="list">{row('plus', 'New', PER, OFF)}{row('search', 'Search', PER, OFF)}{row('archive', 'Projects', PER, OFF, '<span class="beta">Beta</span>')}{row('layers-2', 'Artifacts', PER, OFF)}{row('unplug', 'Plugins', PER, OFF)}{row('ellipsis', 'More', FIX, ON)}</div></div>
  <div class="r col b1b" {p('B1b')}>{tag('B1b')}<div class="list"><span class="gh">StationX{ic('chevron-down')}</span><span class="it sel per"><i class="ph"></i><span>A page</span></span><span class="it per"><i class="ph"></i><span>Another page</span><span class="cnt">2</span></span><span class="gh">Price analysis{ic('chevron-right')}</span><span class="gh">Tools{ic('chevron-down')}</span><span class="it per"><i class="ph"></i><span>Log</span></span><span class="it per"><i class="ph"></i><span>ETL</span><span class="cnt">1</span></span><span class="gh">Recent{ic('chevron-right')}</span></div></div>
  <div class="r b2" {p('B2')}>{tag('B2')}<span class="av">U</span><span>User · Plan</span><span class="grow"></span>{ic('chevron-down')}</div>
 </div>
 <div class="r c1" {p('C1')}>{tag('C1')}<div class="sk-page"><i class="sk bn"></i><span class="cards"><i class="sk"></i><i class="sk"></i></span><i class="sk ln"></i><i class="sk ln"></i><i class="sk ln"></i><i class="sk ln s"></i></div></div>
 <div class="pane">
  <div class="r d4" {p('D4')}>{tag('D4')}</div>
  <div class="ptop">
   <div class="r d1" {p('D1')}>{tag('D1')}<span class="tabs2"><span class="tab per"><i class="ph"></i>Console</span><span class="tab sel per"><i class="ph"></i>Details</span></span>{b('chevron-down', PER, OFF)}{b('plus')}<span class="grow"></span>{b('maximize-2', FIX, OFF)}{b('panel-right')}</div>
   <div class="r a3" {p('A3')}>{tag('A3')}{CAPS}</div>
  </div>
  <div class="r d2" {p('D2')}>{tag('D2')}<span class="per ttl">Selected row · 3{ic('chevron-down', 'i inl')}</span><span class="grow"></span><span class="b per"><i class="ph"></i></span><span class="b per"><i class="ph"></i></span></div>
  <div class="r d3" {p('D3')}>{tag('D3')}<div class="sk-page"><i class="sk ln"></i><i class="sk ln s"></i><i class="sk ln"></i><i class="sk ln s"></i></div></div>
 </div>
 <div class="sb">
  <div class="r e1" {p('E1')}>{tag('E1')}<span>Ready</span></div>
  <div class="r e2" {p('E2')}><i class="ph"></i><span><i class="dot"></i>Clay · System · LTR</span>{tag('E2')}</div>
 </div>
</div>"""

settings = f"""
<div class="set" role="img" aria-label="Sketch of the Settings window parts">
 <div class="r f1" {p('F1')}>{tag('F1')}<b>Settings</b><span class="grow"></span>{b('x')}</div>
 <div class="fb">
  <div class="r col f2" {p('F2')}>{tag('F2')}<div class="list"><span class="srch">{ic('search')}Search settings</span>
   {row('user', 'Account', PER, OFF)}{row('credit-card', 'Billing', PER, OFF)}{row('gauge', 'Usage', PER, OFF)}<hr>
   <span class="it sel">{ic('palette')}<span>Appearance</span></span>{row('accessibility', 'Accessibility', FIX, ON)}{row('globe', 'Language', FIX, ON)}
   {row('concierge-bell', 'Your product', PER, OFF)}{row('briefcase', 'Capabilities', PER, OFF)}{row('bell', 'Notifications', PER, OFF)}{row('shield', 'Privacy', PER, OFF)}{row('heart', 'Wellbeing', PER, OFF)}<hr>
   <span class="it per"><i class="ph"></i><span>The product's own</span></span>{row('unplug', 'Plugins', PER, OFF)}{row('code-xml', 'Code', PER, OFF)}<hr>
   {row('app-window', 'Window', FIX, ON)}{row('info', 'About', FIX, ON)}</div></div>
  <div class="r f3" {p('F3')}>{tag('F3')}<div class="rows"><b class="h">Appearance</b>
   <span class="row"><span class="rt"><span>Look</span><small>Clay or Mint</small></span><span class="cards2"><span class="card on">Clay</span><span class="card">Mint</span></span></span>
   <span class="row"><span class="rt"><span>Theme</span><small>System follows Excel, or Windows</small></span><span class="seg"><span class="sel">{ic('monitor')}System</span><span>{ic('sun')}Light</span><span>{ic('moon')}Dark</span></span></span>
   <span class="row off"><span class="rt"><span>Interface font</span><small>The look's own, or the system's</small></span><span class="pick">Default · the look's{ic('chevron-down')}</span></span>
   <span class="row per"><span class="rt"><span>A setting <span class="beta">tag</span></span><small>What it does, in one line</small></span><span class="tg"><i></i></span></span></div></div>
 </div>
</div>"""

account_menu = (
    f'<div class="r o col g4" {p("G4")}>{tag("G4")}<div class="menu am">'
    '<small class="who per">user@example.com</small>'
    f'{row("settings", "Settings", FIX, ON, "<kbd>Ctrl+,</kbd>")}'
    f'{row("gauge", "Usage", PER, OFF)}'
    f'{row("globe", "Language", FIX, ON)}'
    f'{row("circle-help", "Help", FIX, OFF, ic("chevron-right", "i end"))}'
    f'{row("message-circle", "Send feedback", PER, OFF)}<hr>'
    f'{row("circle-arrow-up", "Upgrade plan", PER, OFF)}'
    f'{row("monitor-smartphone", "Get apps and extensions", PER, OFF)}<hr>'
    '<span class="it per"><i class="ph"></i><span>The product\'s own</span></span><hr>'
    f'{row("log-out", "Log out", PER, OFF)}</div></div>')

tab_menu = (
    f'<div class="r o col g5" {p("G5")}>{tag("G5")}<div class="menu">'
    '<span class="it per"><i class="ph"></i><span>Details</span></span>'
    '<span class="it per"><i class="ph"></i><span>Console</span></span>'
    '<span class="it per"><i class="ph"></i><span>Help</span></span><hr>'
    f'{row("diff", "Changes", PER, OFF, "<kbd>Ctrl+Shift+D</kbd>")}'
    f'{row("globe", "Browser", PER, OFF, "<kbd>Ctrl+Shift+B</kbd>")}'
    f'{row("folder", "Files", PER, OFF, "<kbd>Ctrl+Shift+F</kbd>")}'
    f'{row("terminal", "Terminal", PER, OFF, "<kbd>Ctrl+`</kbd>")}<hr>'
    f'{row("messages-square", "Side chat", PER, OFF, "<kbd>Ctrl+;</kbd>")}'
    f'{row("layers-2", "Artifacts", PER, OFF)}</div></div>')

move_menu = (
    f'<div class="r o col g6" {p("G6")}>{tag("G6")}<div class="menu">'
    '<small class="mlab">Move this tab to</small>'
    f'<span class="places off">{ic("panel-left")}{ic("panel-right")}{ic("panel-top")}{ic("panel-bottom")}</span><hr>'
    f'{row("maximize-2", "Expand", FIX, OFF, "<kbd>Ctrl+Shift+&#92;</kbd>")}<hr>'
    f'{row("app-window", "Open in new window", FIX, OFF)}</div></div>')

BETA = '<span class="beta">Beta</span>'
title_menu = (
    f'<div class="r o col g1" {p("G1")}>{tag("G1")}<div class="menu">'
    '<small class="who per">Loaded 3 minutes ago</small>'
    '<span class="it per"><i class="ph"></i><span>The page\'s own actions</span></span><hr>'
    f'{row("upload", "Share", PER, OFF)}{row("arrow-down-to-line", "Export", PER, OFF)}{row("external-link", "Open in web", PER, OFF)}<hr>'
    f'{row("pin", "Pin", PER, OFF)}{row("laptop", "Install as app", PER, OFF, BETA)}'
    f'{row("pencil", "Rename", PER, OFF)}{row("copy", "Duplicate", PER, OFF)}'
    f'{row("archive", "Add to project", PER, OFF, ic("chevron-right", "i end"))}{row("rotate-cw", "Refresh", PER, OFF)}'
    f'{row("info", "Details", PER, OFF, ic("chevron-right", "i end"))}{row("megaphone", "Give feedback", PER, OFF)}<hr>'
    f'<span class="it per off dn">{ic("trash-2")}<span>Delete</span></span></div></div>')

app_menu = (
    f'<div class="r o col g7" {p("G7")}>{tag("G7")}<div class="menu">'
    + "".join(f'<span class="it off"><span>{n}</span>{ic("chevron-right", "i end")}</span>' for n in ("File", "Edit", "View", "Go", "Help"))
    + '</div></div>')

overlays = f"""
<div class="ovl">
 {app_menu}
 {title_menu}
 {account_menu}
 <div class="r o col g2" {p('G2')}>{tag('G2')}<div class="dlg"><b>Stop the run?</b><small>Rows already loaded stay.</small><span class="btns"><span class="act">Cancel</span><span class="act dn">Stop</span></span></div></div>
 <div class="r o col g3" {p('G3')}>{tag('G3')}<div class="tipw">{b('list')}<span class="tip">Activity panel<kbd>Ctrl+Shift+A</kbd></span></div></div>
 {tab_menu}
 {move_menu}
</div>"""

activity = f"""
<div class="awin" role="img" aria-label="Sketch of the window with the Activity panel open">
 <div class="atop">
  <div class="r a2" {p('A2')}>{tag('A2')}<span class="tt2"><b>A page</b>{ic('chevron-down')}</span><span class="grow"></span><span class="act per">Open</span>{b('upload', PER, OFF)}<span class="b prs">{ic('list')}</span>{b('panel-right')}</div>
  <div class="r a3" {p('A3')}>{tag('A3')}{CAPS}</div>
 </div>
 <div class="r c1" {p('C1')}>{tag('C1')}<div class="sk-page"><i class="sk bn"></i><i class="sk ln"></i><i class="sk ln"></i><i class="sk ln s"></i></div></div>
 <div class="r col d5" {p('D5')}>{tag('D5')}<div class="list">
  <small class="sec">Running</small>
  <span class="it per"><span>A job</span><span class="meter"><i></i></span>{ic('x')}</span>
  <span class="it per"><span>Another job</span><span class="meter"><i></i></span>{ic('x')}</span>
  <hr>
  <small class="sec">What it made</small>
  <span class="it per"><i class="ph"></i><span>A result</span>{ic('external-link', 'i end')}</span>
  <span class="it per"><i class="ph"></i><span>Another result</span>{ic('external-link', 'i end')}</span>
 </div></div>
</div>"""

def t0(code):
    """A bare tag: the roles map marks review states in its table, not on the map."""
    return f'<b class="tag">{code}</b>'


def rl(en, ar, ex=""):
    x = f'<small class="rx">{fmt(ex)}</small>' if ex else ""
    return f'<span class="rq">{e(en)}</span><span class="ra" lang="ar" dir="rtl">{e(ar)}</span>{x}'


def rr(code, ex=""):
    r = ROLE[code]
    return rl(r[3], r[4], ex)


def rp(code, text):
    """A piece inside a part, named on the roles map."""
    return f'<span class="rp"><b class="tag">{code}</b>{e(text)}</span>'


roles_map = f"""
<div class="rmap" role="img" aria-label="The role of each part of the window">
 <div class="r col rr ra1" {p('A')}>{t0('A1')}{rl('Getting around', 'التنقل')}</div>
 <div class="r col rr ra2" {p('A')}>{t0('A2')}{rl('This page: its title and its main action', 'هذه الصفحة: عنوانها وإجراؤها الرئيسي', 'RebarX: Write schedule')}</div>
 <div class="r col rr rd1" {p('D')}>{t0('D1')}{rl("The pane's tabs", 'تبويبات اللوحة')}</div>
 <div class="r col rr ra3" {p('A')}>{t0('A3')}{rl('The window', 'النافذة')}</div>
 <div class="r col rr rb" {p('B')}>{t0('B')}{rr('B', 'RebarX: a group holding Piles and its pages; more elements later')}{rp('B1a', 'Entries for the whole product: New, Search')}{rp('B1b', 'A group for each module, holding its pages; one for the tools')}{rp('B2', 'Who is signed in, and the account menu')}</div>
 <div class="r col rr rc" {p('C')}>{t0('C')}{rr('C', 'RebarX: six input tables, each unit in its column header')}{rp('C1', 'Tables, fields, check results, banners, empty and loading states')}</div>
 <div class="r col rr rd" {p('D')}>{t0('D')}{rr('D', 'RebarX: Issues, Details, Help; Drawing inactive for now')}{rp('D2', "The open tab's title and its own buttons")}{rp('D3', "The tab's content")}{rp('D4', 'Its edge sets its width')}</div>
 <div class="r col rr re" {p('E')}>{t0('E')}{rr('E')}</div>
</div>"""

roles_activity = f"""
<div class="rmap2" role="img" aria-label="The role of the Activity panel">
 <div class="r col rr ra2" {p('A')}>{t0('A2')}{rl('This page', 'هذه الصفحة')}</div>
 <div class="r col rr ra3" {p('A')}>{t0('A3')}{rl('The window', 'النافذة')}</div>
 <div class="r col rr rc" {p('C')}>{t0('C')}{rr('C')}</div>
 <div class="r col rr rd5" {p('D5')}>{t0('D5')}{rr('D5', 'RebarX: writing the bar schedule, then the sheet it wrote')}</div>
 <div class="r col rr re" {p('E')}>{t0('E')}{rr('E')}</div>
</div>"""

role_rows = []
for code, name, ar, en, arl, holds, never, ex, rests, st in ROLES:
    role_rows.append(
        f'<tr {p(code)}><td><b class="tag">{code}</b>{review_mark(st)}<br><b>{e(name)}</b><br><span lang="ar" dir="rtl">{e(ar)}</span></td>'
        f'<td><b>{e(en)}</b><br><span lang="ar" dir="rtl">{e(arl)}</span></td>'
        f'<td>{fmt(holds)}<br><span class="mute2">In RebarX\'s first version:</span> {fmt(ex)}</td>'
        f'<td>{fmt(never)}</td><td class="src">{fmt(rests)}</td></tr>')

decision_notes = "".join(f'<p class="note"><em class="apr">approved</em> <b>{e(t)}</b> {fmt(x)}</p>' for t, x in DECISIONS)

compare_band = ""
if COMPARE:
    compare_rows = "".join(
        f'<tr {p(c)}><td><b class="tag">{c}</b></td><td>{fmt(s)}</td><td>{fmt(m)}</td><td>{fmt(v)}</td></tr>'
        for c, s, m, v in COMPARE)
    compare_band = (
        '<h2 id="compare" style="margin-top:22px">How Supabase and Microsoft divide the same window</h2>'
        '<p class="mute">Your rule for Xadd-in\'s studies: set Microsoft\'s guidance beside each Supabase reference, and show where they differ. '
        'Supabase is read at 86c813ec, the pin Oxygen holds; Microsoft\'s pages carry the date each was last updated.</p>'
        '<div class="scroll"><table class="stack"><colgroup><col style="width:7%"><col style="width:33%"><col style="width:33%"><col style="width:27%"></colgroup>'
        '<thead><tr><th>Part</th><th>Supabase</th><th>Microsoft</th><th>Beside the role</th></tr></thead><tbody>'
        f'{compare_rows}</tbody></table></div>'
        '<h2 id="disagree" style="margin-top:22px">Where they disagree</h2>'
        + "".join(f'<p class="note"><b>{e(t)}</b> {fmt(x)}</p>' for t, x in COMPARE_NOTES)
        + '<p class="mute" style="margin-top:14px">Supabase\'s files are in its design system or Studio at 86c813ec. Microsoft\'s pages: '
        + "; ".join(f'[{k}] <a href="{e(u)}">{e([s for s in u.split("//", 1)[1].split("/")[1:] if s and s != "usage"][-1])}</a> ({e(d)})' for k, u, d in COMPARE_SOURCES)
        + '.</p>')

part_rows = []
for code, name, ar, holds, changed in PARTS:
    if len(code) == 1:
        part_rows.append(f'<tr class="grp" {p(code)}><th colspan="4"><span class="gc">{code}</span> {e(name)} · <span lang="ar" dir="rtl">{e(ar)}</span> <small>{fmt(holds)}</small></th></tr>')
    else:
        part_rows.append(f'<tr {p(code)}><td><b class="tag">{code}</b>{review_mark(changed)}</td><td>{e(name)}</td><td lang="ar" dir="rtl">{e(ar)}</td><td>{fmt(holds)}</td></tr>')

btn_rows = []
for piece, label, glyphs, scope, state, owner, note in BUTTONS:
    g = " ".join(f'<span class="gl">{ic(n)}<code>{e(n)}</code></span>' for n in glyphs.split()) or '<span class="mute2">none</span>'
    sc = ("Fixed" if scope == FIX else "Per product") + (" · you said" if owner else "")
    st = "Active" if state == ON else "Inactive"
    btn_rows.append(
        f'<tr {p(piece)}><td><b class="tag">{piece}</b>{review_mark(STATE.get(piece, False))}</td><td>{e(label)}</td><td>{g}</td>'
        f'<td><span class="chip {scope}">{e(sc)}</span></td><td><span class="chip {state}">{st}</span></td><td>{fmt(note)}</td></tr>')

n_on = sum(1 for x in BUTTONS if x[4] == ON)
n_off = len(BUTTONS) - n_on
n_fix = sum(1 for x in BUTTONS if x[3] == FIX)
n_sub = sum(1 for c, *_ in PARTS if len(c) > 1)
n_grp = sum(1 for c, *_ in PARTS if len(c) == 1)

# Sizes for part 3 of Xadd-in's milestone 2, proposed on 2026-12-09 and approved by the owner the same day. CSS px at 100 % scale; each part's
# width counts its 1 px edge. Claude's figures were measured that day in Claude 18.57950.1 for Windows,
# at 150 % display scale, by resizing its window (issuecomment-7483940503 has the method).
SZ_K = 0.4          # the drawings' scale
SZ_TOP = 45         # the top row, 44, and its line
SZ_E = 40           # the status line under the page
SZ_FLOOR = 320      # the page's floor: WCAG 2.2's reflow width
SZ_PANE_MIN = 280   # the side pane at its narrowest; with the floor, the window's minimum width
SZ_ACT = 320        # the Activity panel
SZ_ACT_SHOW = 1040  # the Activity panel shows at this width and wider
SZ_SIDE_HIDE = 700  # the sidebar hides at this width and narrower


def sz_layout(w, side, pane=0, act=False):
    """(sidebar, page, pane, activity) at window width w, by the approved rules."""
    a = SZ_ACT if act and not pane and w >= SZ_ACT_SHOW else 0
    s = side if w > SZ_SIDE_HIDE and w - side - pane - a >= SZ_FLOOR else 0
    d = max(SZ_PANE_MIN, min(pane, w - s - a - SZ_FLOOR)) if pane else 0
    return s, w - s - d - a, d, a


def sz_sketch(caption, w, h, side=0, pane=0, act=False, claude=None):
    """One window drawn to scale. claude=(sidebar, page, pane) draws Claude's measured widths instead."""
    s, c, d, a = (claude[0], claude[1], claude[2], 0) if claude else sz_layout(w, side, pane, act)
    k = SZ_K

    def box(cls, x, y, bw, bh, label):
        return (f'<i class="{cls}" style="left:{x * k:.1f}px;top:{y * k:.1f}px;width:{bw * k:.1f}px;height:{bh * k:.1f}px">'
                f'{label}</i>')

    a1 = s if s else 135  # with the sidebar hidden, A1 is menu, toggle, back and forward, ending about 135 in
    zones = [box("za", 0, 0, w - d, SZ_TOP, ""), box("za1", 0, 0, a1, SZ_TOP, "A1")]
    if s:
        zones.append(box("zb", 0, SZ_TOP, s, h - SZ_TOP, f"B {s}"))
    zones.append(box("zc", s, SZ_TOP, c, h - SZ_TOP - SZ_E, f"C {c}"))
    zones.append(box("ze", s, h - SZ_E, c, SZ_E, f"E {SZ_E}"))
    if d:
        zones.append(box("zd", s + c, 0, d, h, f"D {d}"))
    if a:
        zones.append(box("zd5", s + c, SZ_TOP, a, h - SZ_TOP, f"D5 {a}"))
    mark = '<em class="clm">Claude, measured</em>' if claude else '<em class="apr">approved</em>'
    return (f'<figure class="sz"><div class="szw" style="width:{w * k:.1f}px;height:{h * k:.1f}px">{"".join(zones)}</div>'
            f'<figcaption>{mark} {caption}</figcaption></figure>')


SIZE_SKETCHES = [  # (group title, [(caption, width, height, how it is drawn)])
    ("The Activity panel hides by itself as the window narrows", [
    ("<b>1,280 × 672,</b> the Activity panel open: the page takes the rest.", 1280, 672, dict(side=280, act=True)),
    ("<b>1,040:</b> the Activity panel still shows; Claude's did here.", 1040, 672, dict(side=280, act=True)),
    ("<b>1,030:</b> it hides by itself, as Claude's did, and its button stays.", 1030, 672, dict(side=280, act=True)),
    ]),
    ("The one change from Claude: a side pane open at 701", [
    ("<b>701, a side pane open:</b> Claude keeps its sidebar, and the page is 91 wide (2026-12-07).", 701, 672, dict(claude=(357, 91, 252))),
    ("<b>701, a side pane open:</b> the page keeps 320 or more, so the sidebar hides; its toggle stays in A1.", 701, 672, dict(side=357, pane=280)),
    ]),
    ("The sidebar hidden, and the minimum size", [
    ("<b>700:</b> the sidebar hides, as in Claude; A1 keeps menu, toggle, back and forward, and the mode switch goes.", 700, 672, dict(side=280)),
    ("<b>600 × 400,</b> the minimum, a side pane open: the pane at 280 and the page at its floor, 320.", 600, 400, dict(side=280, pane=320)),
    ]),
]

# (size, Claude as measured, Supabase at 86c813ec, Microsoft, approved). Trusted HTML, written here.
SIZES = [
    ("The minimum size",
     "600 × 400. At 400 high every part stays: the top row, the sidebar with its account row, the message box and the line under it; the conversation scrolls.",
     "A web app, so no window minimum. Its sidebar turns into a sheet under 768 wide (<code>use-mobile.tsx:3</code>).",
     "Width classes: small up to 640, medium 641 to 1,007, large from 1,008 [BRK]. The Windows App SDK lets an app set a minimum and recommends no value [OPMIN]; UWP kept one between 192 × 48 and 500 × 500 [MINSIZE].",
     "600 × 400, as Claude. It is the side pane at its narrowest, 280, plus the page's floor, 320. At 200 % it is 1,200 × 800 pixels, which fits a 1,920 × 1,080 display, your profile's check; and it fits half a screen beside Excel: half of 1,920 × 1,080 at 150 % is 640 wide."),
    ("The page's floor",
     "None. With a side pane open just above 700, the page was 91 wide (2026-12-07).",
     "None. A page picks its width by its content: small, default or full (<code>layout.mdx:23-29</code>).",
     "None for a page. The navigation pane goes to icons under 1,008 and behind a menu button under 641, which gives the page the room [NV].",
     "320, WCAG 2.2's reflow width (1.4.10, Level AA): content works at 320 wide without scrolling both ways, and a table may scroll both ways. WCAG2ICT applies it to software as written. As the window narrows: the Activity panel hides under 1,040, as Claude's; the sidebar hides at 700, as Claude's, or sooner where the page would fall under 320; then a side pane narrows, down to 280. Dragging an edge stops at the floor."),
    ("The status line's height",
     "40, from the message box's bottom edge to the window's bottom, with the text's middle 20 above the bottom (39.3 and 19.3 measured).",
     "40: the table editor's footer is <code>min-h-10 h-10</code>, with a line along its top (<code>GridFooter.tsx:9</code>).",
     "WinUI has no status bar, and the Windows 7 guide sets no height [SB].",
     "40, its text centred, where Claude and Supabase agree. At the minimum height the page keeps 315 between the top row and the line, more than WCAG's 256 for content that scrolls sideways. Whether a line runs along its top, as in Supabase but not in Claude, goes with the colours (part 4)."),
    ("A1 when the sidebar hides",
     "Shown at 702, hidden at 700: the menu, the sidebar toggle, back and forward keep their places; the mode switch goes; the page's title moves up to follow forward. Not measured: what the toggle does then.",
     "Under 768 the trigger stays, and the sidebar opens as a sheet over the page (<code>sidebar.tsx:88-90, 187-202</code>).",
     "Under 641 the menu button stays at the top left, beside back, and the pane opens over the page [NV].",
     "As Claude. The toggle then opens the sidebar over the page, dimming it, as Supabase and Microsoft do, until Claude's toggle is measured."),
    ("The Activity panel",
     "320 wide, under the top row, on the right. It pushes the page, which narrows: 678 at 1,280, 498 at 1,100. It hides by itself under about 1,035: shown at 1,040 and gone at 1,030, in the same session, with the sidebar at 281. It was showing again once the window was back at full width.",
     "No such panel. Studio shows one right-hand panel at a time: opening one closes the other (<code>sidebar-manager-state.tsx:18, 85-108</code>).",
     "Progress in toasts for what the user started, and a notification centre on the right [F-TOAST][F-DRW].",
     "As Claude: 320, under the top row, pushing the page, hidden under 1,040. With a side pane open: one at a time, as Supabase, until Claude is measured with both open."),
]

SIZE_SOURCES_SUPA = [
    ("use-mobile.tsx", "packages/ui/src/components/hooks/use-mobile.tsx"),
    ("layout.mdx", "apps/design-system/content/docs/ui-patterns/layout.mdx"),
    ("GridFooter.tsx", "apps/studio/components/ui/GridFooter.tsx"),
    ("sidebar.tsx", "packages/ui/src/components/shadcn/ui/sidebar.tsx"),
    ("sidebar-manager-state.tsx", "apps/studio/state/sidebar-manager-state.tsx"),
]
SIZE_SOURCES = [
    ("BRK", "https://learn.microsoft.com/en-us/windows/apps/design/layout/screen-sizes-and-breakpoints-for-responsive-design", "2026-07-13"),
    ("NV", "https://learn.microsoft.com/en-us/windows/apps/develop/ui/controls/navigationview", "2026-10-02"),
    ("OPMIN", "https://learn.microsoft.com/en-us/windows/windows-app-sdk/api/winrt/microsoft.ui.windowing.overlappedpresenter.preferredminimumwidth", "2026-07-28"),
    ("MINSIZE", "https://learn.microsoft.com/en-us/uwp/api/windows.ui.viewmanagement.applicationview.setpreferredminsize", "2017-02-08"),
    ("SB", "https://learn.microsoft.com/en-us/windows/win32/uxguide/ctrl-status-bars", "2021-06-04, Windows 7 guide"),
    ("F-TOAST", "https://fluent2.microsoft.design/components/web/react/core/toast/usage", "no date shown"),
    ("F-DRW", "https://fluent2.microsoft.design/components/web/react/core/drawer/usage", "no date shown"),
]
SUPA_PIN = "86c813ec03e340ffbe4aeb97cd0c5bee7a0ead94"

size_rows = "".join(
    f'<tr><th scope="row">{e(t)}</th><td>{cl}</td><td>{su}</td><td>{ms}</td><td>{pr}</td></tr>'
    for t, cl, su, ms, pr in SIZES)
sizes_band = (
    '<section class="band" id="sizes" style="padding-top:0">'
    '<h2>The sizes, approved</h2>'
    '<p class="mute">Part 3 of the build, how the width is shared, takes four sizes: the minimum size and the page\'s floor, '
    'the status line\'s height, where A1 goes when the sidebar hides, and how the Activity panel sits. Each was measured in '
    'Claude 18.57950.1 for Windows on 2026-12-09, at 150 % display scale, by resizing its window and putting it back. '
    'You approved them the same day, the floor included: <span lang="ar" dir="rtl">«موافق على المقاسات وحد 320»</span>. '
    'Supabase at 86c813ec and Microsoft\'s guidance stand beside each, as your rule for Xadd-in\'s studies asks. '
    'Widths are in CSS px at 100 % and count each part\'s 1 px edge. The windows below are drawn to scale, at 0.4.</p>'
    + "".join(f'<h3 class="szh">{e(title)}</h3><div class="scroll"><div class="szs">'
              + "".join(sz_sketch(cap, w, h, **kw) for cap, w, h, kw in group) + '</div></div>'
              for title, group in SIZE_SKETCHES)
    + '<p class="note"><em class="apr">approved</em> <b>The one change from Claude: a floor for the page.</b> '
    'Claude lets the page shrink to 91 wide when a side pane is open just above 700, too narrow for a table. '
    'Here the page keeps 320, WCAG 2.2\'s reflow width, and the sidebar hides instead, as it does anyway at 700. '
    'Everything else on this page follows Claude.</p>'
    '<div class="scroll" style="margin-top:14px"><table class="stack"><colgroup><col style="width:11%"><col style="width:22%">'
    '<col style="width:20%"><col style="width:20%"><col style="width:27%"></colgroup>'
    '<thead><tr><th>Size</th><th>Claude, measured</th><th>Supabase</th><th>Microsoft</th><th>Approved</th></tr></thead><tbody>'
    f'{size_rows}</tbody></table></div>'
    '<h2 style="margin-top:22px">Not measured yet</h2>'
    '<p class="note"><b>The side pane and the Activity panel together.</b> No picture shows both open. With the Activity panel '
    'open in your Claude window, open the side pane with the button at the top right, beside the window controls, and I will '
    'capture what Claude does with the two. Until then they take turns, as in Supabase.</p>'
    '<p class="note"><b>What needs a press or a drag in Claude:</b> what the sidebar toggle does at 700 or narrower; what Ctrl+B '
    'leaves, a rail of icons or nothing; the sidebar\'s default width; and how narrow and how wide the sidebar\'s edge and the '
    'side pane\'s edge can be dragged.</p>'
    '<p class="note"><b>Which Windows text-size setting the window follows,</b> which your design profile also asks the shell\'s '
    'design to propose (section 4). Not studied yet.</p>'
    '<p class="note"><b>A measurement that differs from the sizes above</b> comes back to you before it changes anything.</p>'
    '<p class="mute" style="margin-top:14px">Supabase\'s files at 86c813ec: '
    + "; ".join(f'<a href="https://github.com/supabase/supabase/blob/{SUPA_PIN}/{pth}">{e(n)}</a>' for n, pth in SIZE_SOURCES_SUPA)
    + '. Microsoft\'s pages: '
    + "; ".join(f'[{k_}] <a href="{e(u)}">{e([x for x in u.split("//", 1)[1].split("/")[1:] if x and x != "usage"][-1])}</a> ({e(d_)})'
                for k_, u, d_ in SIZE_SOURCES)
    + '. W3C: <a href="https://www.w3.org/TR/WCAG22/#reflow">WCAG 2.2, 1.4.10 Reflow</a> (Recommendation, 12 December 2024); '
    '<a href="https://www.w3.org/TR/wcag2ict-22/">WCAG2ICT</a>, which applies it to software as written (Group Note, 11 December 2025).</p>'
    '</section>')

legend = (f'<div class="legend"><span>{b("settings")} Fixed: the same in every product</span>'
          f'<span>{b("gauge", PER)} Per product: a product may change it and its icon, hide it, drop it, or put another button in its place</span>'
          f'<span>{b("circle-help", FIX, OFF)} Inactive until we decide</span>'
          '<span><em class="apr">approved</em> You said yes</span></div>')

page = f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>mbi-window parts</title>
<meta name="claude:search" content="A labelled map of the mbi-window shell: windows drawn to scale at the widths where its panels hide, a map of what each region of the window is for, a sketch of the window, its Settings window and its pop-up layers, each part tagged with a letter and number, then a table of the parts with English and Arabic names and a table of every button, marked fixed in every product or per product, and active or inactive until decided. It works like an architect's plan or an exploded diagram with callouts.">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Literata:opsz,wght@7..72,400;7..72,600&family=Noto+Naskh+Arabic:wght@400;600&display=swap" rel="stylesheet">
<style>
/* VOICE: a plan sheet for a build: plain, exact, every part findable at a glance.
   IDEA: an architect's floor plan, the window drawn in thin ink with a tag on every room.
   PICTURE: the window sketch with its buttons in place, inactive ones greyed, per-product ones dashed.
   COLOUR and TYPE: white ground and ink; carmine tags; prussian for names and proposals; Literata, Noto Naskh for Arabic.
   LAYOUT: modest title, legend, the sketches, the parts table, the buttons table. */
:root{{color-scheme:light dark;--bg:light-dark(#ffffff,#0f1217);--ink:light-dark(#10131a,#e6e8ee);--mute:light-dark(#596070,#9ca3b4);--line:light-dark(#cdd1d9,#3a404c);--soft:light-dark(#f2f3f6,#1a1e26);--tag:light-dark(#c1121f,#ff8f97);--hi:light-dark(#fdecee,#3a1c20);--acc:light-dark(#0b4f8a,#8bbcec);--ok:light-dark(#1d6b3a,#7fd39b)}}
:root[data-theme=light]{{color-scheme:light}}:root[data-theme=dark]{{color-scheme:dark}}
*{{box-sizing:border-box;min-width:0}}
body{{margin:0;background:var(--bg);color:var(--ink);font:16px/1.55 Literata,Georgia,serif;overflow-x:clip}}
[lang=ar]{{font-family:'Noto Naskh Arabic',Literata,serif}}
.band{{padding:clamp(20px,3vw,40px) max(5vw,16px)}}
h1{{font-weight:600;font-size:clamp(28px,4vw,42px);line-height:1.08;text-wrap:balance;margin:0 0 14px;max-width:24ch}}
h2{{font-weight:600;font-size:24px;line-height:1.2;margin:0 0 6px}}
.lead{{font-size:17px;max-width:72ch;margin:0 0 8px}}.mute{{color:var(--mute);font-size:14px;max-width:80ch;margin:0 0 12px}}
.scroll{{overflow-x:auto;padding:4px 2px 10px}}
.tag{{flex:none;font:600 11px/1 Literata,serif;color:var(--tag);background:var(--hi);border:1px solid var(--tag);border-radius:4px;padding:3px 4px}}
.prop,.apr{{flex:none;font:italic 11px/1 Literata,serif;color:var(--acc);border:1px solid var(--acc);border-radius:999px;padding:2px 6px;margin-left:4px}}.apr{{color:var(--ok);border-color:var(--ok)}}
.legend{{display:flex;flex-wrap:wrap;gap:8px 22px;font-size:14px;max-width:1240px;margin:6px 0 0}}.legend>span{{display:flex;align-items:center;gap:8px}}
.i{{width:16px;height:16px;flex:none}}.i.end{{margin-left:auto}}
.b{{display:inline-grid;place-items:center;width:24px;height:24px;border-radius:6px;flex:none}}
.per{{outline:1.5px dashed var(--mute);outline-offset:1px;border-radius:6px}}
.off{{opacity:.38}}
.r{{position:relative;display:flex;align-items:center;gap:6px;padding:6px 10px;border:0 solid var(--line);transition:background-color .15s,box-shadow .15s}}
.r.on,tr.on>*{{background:var(--hi)}}.r.on{{box-shadow:inset 0 0 0 2px var(--tag)}}
.grow{{flex:1}}
.r.col{{flex-wrap:wrap;align-content:flex-start;row-gap:6px}}.r.col>.list,.r.col>.menu,.r.col>.dlg,.r.col>.tipw{{flex:1 0 100%}}
.i.inl{{width:14px;height:14px;vertical-align:-2px;margin:0 1px}}
.win{{width:1256px;height:620px;border:1.5px solid var(--ink);border-radius:10px;display:grid;grid-template-columns:290px minmax(0,1fr) 546px;grid-template-rows:44px minmax(0,1fr) 30px;overflow:hidden;font-size:13px}}
.win>.a1{{grid-row:1;grid-column:1;border-bottom-width:1px}}.win>.a2{{grid-row:1;grid-column:2;border-bottom-width:1px}}.win>.side{{grid-row:2/4;grid-column:1}}.win>.c1{{grid-row:2;grid-column:2}}.win>.pane{{grid-row:1/4;grid-column:3}}
.a1{{border-right-width:1px;gap:4px}}
.sw{{display:inline-flex;gap:6px;padding:3px 6px}}
.tt2{{display:inline-flex;align-items:center;gap:4px}}
.act{{border:1px dashed var(--line);border-radius:6px;padding:2px 10px;font-size:12px}}.act.per{{border-color:transparent}}
.a3{{justify-content:flex-end;gap:0;padding-right:0}}.a3 .tag{{margin-right:auto}}
.cap{{width:40px;height:30px;display:grid;place-items:center}}.cap svg{{width:14px;height:14px;fill:none;stroke:currentColor;stroke-width:1}}
.side{{display:flex;flex-direction:column;border-right:1px solid var(--line)}}
.b1a,.b1b{{align-items:flex-start}}.b1a{{padding-bottom:10px}}.b1b{{flex:1}}.b2{{border-top-width:1px;padding-top:8px;padding-bottom:8px}}
.list{{display:grid;gap:3px;flex:1}}
.gh{{display:flex;align-items:center;gap:4px;font-size:11px;color:var(--mute);padding:6px 8px 1px}}.gh .i{{width:12px;height:12px}}
.it{{display:flex;align-items:center;gap:8px;padding:3px 8px;border-radius:6px}}.it.sel{{background:var(--soft)}}
.beta{{font-size:10px;background:var(--soft);border-radius:999px;padding:0 6px;color:var(--mute)}}
.cnt{{margin-left:auto;font-size:11px;color:var(--mute)}}
.ph{{width:14px;height:14px;border:1.2px dashed var(--mute);border-radius:50%;flex:none}}
.av{{width:20px;height:20px;border-radius:50%;background:var(--acc);color:var(--bg);display:grid;place-items:center;font-size:11px;font-weight:600;flex:none}}
.c1{{grid-row:2;align-items:flex-start}}
.sk-page{{flex:1;display:grid;gap:8px}}.sk{{display:block;background:var(--soft);border-radius:6px;height:14px}}
.sk.bn{{height:26px}}.cards{{display:grid;grid-template-columns:1fr 1fr;gap:8px}}.cards .sk{{height:64px}}.sk.s{{width:60%}}
.pane{{position:relative;display:flex;flex-direction:column;border-left:1px solid var(--line)}}
.d4{{position:absolute;left:-1px;top:0;bottom:0;width:20px;padding:0;border-left:2px dashed var(--tag);z-index:1;align-items:center}}.d4 .tag{{margin-left:4px}}
.ptop{{display:flex;height:44px;flex:none;border-bottom:1px solid var(--line)}}.ptop .d1{{flex:1;gap:4px;padding-left:24px}}.ptop .a3,.atop .a3{{flex:none;padding-left:8px}}
.d2{{color:var(--mute);font-size:12px;padding-left:28px;border-bottom-width:1px;height:38px;flex:none;gap:4px}}.ttl{{padding:1px 6px;color:var(--ink)}}.d3{{flex:1;align-items:flex-start;padding-left:28px}}
.tabs2{{display:flex;gap:4px;align-items:center}}.tab{{display:flex;align-items:center;gap:6px;padding:3px 10px;border-radius:7px;border:1px solid transparent;font-size:12.5px}}.tab.sel{{flex:none;border-color:var(--line);background:var(--bg);box-shadow:0 1px 3px rgb(0 0 0 / .14)}}.tab:not(.sel){{overflow:hidden;white-space:nowrap;-webkit-mask-image:linear-gradient(90deg,#000 60%,transparent);mask-image:linear-gradient(90deg,#000 60%,transparent)}}
.b.prs{{background:var(--soft)}}
.awin{{width:820px;height:340px;border:1.5px solid var(--ink);border-radius:10px;display:grid;grid-template-columns:minmax(0,1fr) 320px;grid-template-rows:44px minmax(0,1fr);overflow:hidden;font-size:13px}}
.atop{{grid-column:1/-1;display:flex;border-bottom:1px solid var(--line)}}.atop .a2{{flex:1}}.awin>.c1{{grid-row:2;grid-column:1}}.awin>.d5{{grid-row:2;grid-column:2;border-left:1px solid var(--line)}}
.d5 .list{{gap:2px}}.sec{{font-size:11px;color:var(--mute);padding:6px 8px 2px}}.nt{{margin-left:auto;font-size:11px;color:var(--mute)}}.d5 hr{{border:0;border-top:1px solid var(--line);margin:4px 0;width:100%}}
.meter{{margin-left:auto;width:36px;height:6px;border-radius:3px;background:var(--soft);overflow:hidden}}.meter i{{display:block;width:41%;height:100%;background:var(--acc)}}
.sb{{grid-row:3;grid-column:2;display:flex;justify-content:space-between;font-size:12px;color:var(--mute)}}.sb .per{{padding:1px 4px}}.sb span{{white-space:nowrap}}
.dot{{display:inline-block;width:7px;height:7px;border-radius:50%;background:var(--acc);margin-right:6px}}
.set{{width:760px;border:1.5px solid var(--ink);border-radius:14px;display:grid;grid-template-rows:44px auto;overflow:hidden;font-size:13px}}
.f1{{border-bottom-width:1px}}.fb{{display:grid;grid-template-columns:220px minmax(0,1fr)}}
.f2{{align-items:flex-start;border-right-width:1px}}.f3{{align-items:flex-start}}.f2 .list{{gap:2px}}.f2 hr{{border:0;border-top:1px solid var(--line);margin:4px 8px;width:auto}}
.rt{{display:grid;line-height:1.3}}.rt small{{color:var(--mute);font-size:11.5px}}
.tg{{width:30px;height:17px;border-radius:999px;background:var(--acc);position:relative;flex:none}}.tg i{{position:absolute;right:2px;top:2px;width:13px;height:13px;border-radius:50%;background:var(--bg)}}
.srch{{display:flex;align-items:center;gap:8px;background:var(--soft);border-radius:6px;padding:5px 8px;color:var(--mute);margin-bottom:6px}}
.rows{{flex:1;display:grid;gap:12px}}.rows .h{{font-weight:600}}
.row{{display:flex;justify-content:space-between;align-items:center;gap:12px;border-bottom:1px solid var(--line);padding-bottom:10px}}
.cards2{{display:flex;gap:8px}}.card{{width:64px;height:38px;border:1px solid var(--line);border-radius:8px;display:grid;place-items:center}}.card.on{{border:1.5px solid var(--ink)}}
.seg{{display:inline-flex;border:1px solid var(--line);border-radius:8px;overflow:hidden}}.seg span{{display:flex;align-items:center;gap:5px;padding:4px 9px}}.seg .sel{{background:var(--soft)}}
.pick{{display:inline-flex;align-items:center;gap:8px;background:var(--soft);border-radius:6px;padding:4px 10px}}
.ovl{{display:flex;flex-wrap:wrap;gap:16px;margin-top:16px;align-items:flex-start}}
.o{{border:1.5px solid var(--ink);border-radius:10px;align-items:flex-start;width:210px;min-height:118px;font-size:13px}}
.g1{{width:290px}}.g4{{width:300px}}.g5{{width:280px}}.g6{{width:250px}}.g7{{width:170px}}
.mlab{{font-size:11px;color:var(--mute);padding:4px 8px 0}}.menu>.places{{display:flex;gap:14px;padding:6px 8px}}
.menu{{display:grid;gap:2px;border:1px solid var(--line);border-radius:8px;padding:4px;flex:1}}.menu>span{{padding:4px 8px;border-radius:6px}}
.menu hr{{border:0;border-top:1px solid var(--line);margin:3px 6px;width:auto}}
.who{{color:var(--mute);padding:4px 8px;font-size:12px}}
kbd{{margin-left:auto;font:12px Literata,serif;color:var(--mute)}}
.dlg{{display:grid;gap:4px;flex:1}}.dlg small{{color:var(--mute)}}.btns{{display:flex;gap:6px;justify-content:flex-end;margin-top:6px}}.dn{{border-color:var(--tag);color:var(--tag)}}
.tipw{{display:grid;justify-items:start;gap:6px}}.tip{{display:inline-flex;align-items:center;background:var(--ink);color:var(--bg);border-radius:6px;padding:3px 10px;font-size:12px}}.tip kbd{{margin-left:10px;color:light-dark(#a3a9b8,#4f5665)}}
table{{border-collapse:collapse;width:100%;max-width:1240px;font-size:15px}}
th,td{{text-align:start;vertical-align:top;padding:8px 10px;border-bottom:1px solid var(--line)}}
thead th{{font-size:13px;color:var(--mute);font-weight:400}}
tr.grp th{{padding-top:22px;font-weight:600;font-size:17px}}tr.grp small{{display:block;font-weight:400;font-size:14px;color:var(--mute)}}
.gc{{color:var(--tag)}}
.gl{{display:inline-flex;align-items:center;gap:5px;margin:0 10px 4px 0;color:var(--acc)}}.gl .i{{color:var(--ink)}}
.chip{{display:inline-block;font-size:13px;border-radius:999px;padding:1px 9px;border:1px solid var(--line);white-space:nowrap}}
.chip.fixed{{border-color:var(--ink)}}.chip.per{{border-style:dashed;outline:0}}.chip.on{{color:var(--ok);border-color:var(--ok)}}.chip.off{{opacity:1;color:var(--mute)}}
.mute2{{color:var(--mute)}}
code{{font-size:13px;overflow-wrap:anywhere}}
.note{{border-left:3px solid var(--tag);padding:2px 0 2px 14px;max-width:80ch}}
.rmap{{width:1180px;height:480px;border:1.5px solid var(--ink);border-radius:10px;display:grid;grid-template-columns:260px minmax(0,1fr) 300px 150px;grid-template-rows:96px minmax(0,1fr) 88px;overflow:hidden;font-size:13px}}
.rmap2{{width:840px;height:400px;border:1.5px solid var(--ink);border-radius:10px;display:grid;grid-template-columns:minmax(0,1fr) 320px;grid-template-rows:96px minmax(0,1fr) 88px;overflow:hidden;font-size:13px}}
.rr{{align-items:baseline;gap:2px 8px;padding:10px 12px}}.rr>.rq{{flex:1 1 0}}.rr>.ra,.rr>.rx{{flex:1 0 100%}}
.rq{{font-weight:600;font-size:15px;line-height:1.3}}.ra{{font-size:15px;line-height:1.55;color:var(--acc)}}.rx{{color:var(--mute);font-size:12px}}
.rmap>.ra1{{grid-row:1;grid-column:1;border-right-width:1px;border-bottom-width:1px}}.rmap>.ra2{{grid-row:1;grid-column:2;border-bottom-width:1px}}
.rmap>.rd1{{grid-row:1;grid-column:3;border-left-width:1px;border-bottom-width:1px}}.rmap>.ra3{{grid-row:1;grid-column:4;border-bottom-width:1px}}
.rmap>.rb{{grid-row:2/4;grid-column:1;border-right-width:1px}}.rmap>.rc{{grid-row:2;grid-column:2}}.rmap>.re{{grid-row:3;grid-column:2;border-top-width:1px}}.rmap>.rd{{grid-row:2/4;grid-column:3/5;border-left-width:1px}}
.rmap2>.ra2{{grid-row:1;grid-column:1;border-bottom-width:1px}}.rmap2>.ra3{{grid-row:1;grid-column:2;border-bottom-width:1px}}
.rmap2>.rc{{grid-row:2;grid-column:1}}.rmap2>.re{{grid-row:3;grid-column:1;border-top-width:1px}}.rmap2>.rd5{{grid-row:2/4;grid-column:2;border-left-width:1px}}
td.src{{font-size:13px;color:var(--mute)}}
.rp{{flex:1 0 100%;display:flex;gap:8px;align-items:center;font-size:12.5px;margin-top:8px}}.ra+.rp,.rx+.rp{{margin-top:14px}}
.szh{{font-weight:600;font-size:17px;margin:18px 0 4px}}.szs{{display:flex;flex-wrap:wrap;gap:22px 28px;align-items:flex-start}}.sz{{margin:0;display:grid;gap:6px;max-width:540px;font-size:13px}}.sz figcaption{{color:var(--mute);line-height:1.45}}.sz figcaption b{{color:var(--ink);font-weight:600}}
.szw{{position:relative;border:1.5px solid var(--ink);border-radius:8px;overflow:hidden;background:var(--bg)}}.szw>i{{position:absolute;display:flex;align-items:center;justify-content:center;font:600 11px/1.1 Literata,serif;color:var(--ink);border:0 solid var(--line);overflow:hidden;white-space:nowrap}}
.szw>.za{{border-bottom-width:1px}}.szw>.za1{{color:var(--tag);justify-content:flex-start;padding-left:6px}}.szw>.zb{{background:var(--soft);border-right-width:1px}}.szw>.ze{{border-top:1px dashed var(--line);color:var(--mute)}}.szw>.zd{{background:var(--soft);border-left-width:1px}}.szw>.zd5{{background:var(--hi);border-left-width:1px}}
.clm{{flex:none;font:italic 11px/1 Literata,serif;color:var(--mute);border:1px solid var(--mute);border-radius:999px;padding:2px 6px}}
@media(max-width:600px){{table{{font-size:13px}}.stack thead{{display:none}}.stack tr{{display:grid;padding-block:10px}}.stack td{{display:flow-root;border:0;padding:3px 0;padding-inline-start:8em;text-align:start}}.stack td::before{{content:attr(data-l);float:inline-start;width:7.5em;margin-inline-start:-8em;white-space:normal}}.stack td:empty{{display:none}}}}
@media(prefers-reduced-motion:reduce){{.r{{transition:none}}}}
</style>
<script>new MutationObserver(()=>{{for(const c of document.querySelectorAll('.stack td:not([data-l])')){{let i=0,p=c;while(p=p.previousElementSibling)i+=p.colSpan;c.dataset.l=c.closest('table').rows[0].cells[i]?.textContent||''}}}}).observe(document,{{childList:true,subtree:true}})</script>
</head>
<body>
<svg width="0" height="0" style="position:absolute" aria-hidden="true">{symbols}</svg>
<header class="band">
<h1>mbi-window in {n_grp} parts and {n_sub} pieces, each with a code to point at</h1>
<p class="lead">Newest, the list of buttons: on 2026-12-12 you accepted every recommendation on it, so every piece you reviewed now reads <em class="apr">approved</em>, and the buttons table below is the final list. Before it, the window's sizes for part 3 of the build, measured in Claude on 2026-12-09 and approved by you the same day. Then the role of each part, which you approved on 2026-12-08: what each part is for, what goes in it and what never does, and what that changes from StationX's design. Then your reviews, each piece now <em class="apr">approved</em>: A1, B1 and B2 against Claude's sidebar, with the account menu as G4; part D against Claude's side pane, with the Activity panel as D5 and the pane's two menus as G5 and G6; and now the rest, from your earlier pictures: A2, the status line E, Settings F, the title menu G1, the tooltip G3, and Claude's app menu as G7. You approved E, the status line, so its pieces now read <em class="apr">approved</em>, and you chose Claude's blue for Clay's switches and meters. Every button shows whether it is fixed in every product or decided per product, and whether it works now or waits, inactive, until we decide.</p>
<p class="mute">The sizes are drawn to scale in their own section; the other sketches are not. Dashed circles stand for each product's own icons. Point at a piece, or at a row of a table, to light up both. The window sketch is about 1,250 wide: in a narrow pane, scroll it sideways.</p>
{legend}
</header>
{sizes_band}
<section class="band" id="roles" style="padding-top:0">
<h2>The role of each part</h2>
<p class="mute">You asked to agree on how the window divides what it shows: what each part is for. You approved every role and the six changes on 2026-12-08, so each reads <em class="apr">approved</em>; as you said, any of them can change later. RebarX's first version, as drafted on Xadd-in#231, is the example throughout.</p>
<div class="scroll">{roles_map}</div>
<h2 style="margin-top:22px">When the Activity panel is open</h2>
<div class="scroll">{roles_activity}</div>
<p class="note"><b>How the width is shared,</b> as measured in Claude (issuecomment-7483940503). The top row is 44 high. The sidebar's width is the user's, set by dragging; its default is not measured yet, and it hides by itself when the window's content is 700 wide or less. A tool's pane is 320 wide; an artifact's pane is 407 at a window width of 1,100 and 280 at 1,000 and below, while the main area narrows instead. The main area takes the rest, and Claude lets it shrink to 91 wide, too narrow for a table; the sizes above give it a floor of 320, which you approved. Claude's window will not narrow below 600 by 400 (measured 2026-12-09).</p>
<div class="scroll" style="margin-top:14px"><table class="stack"><colgroup><col style="width:12%"><col style="width:18%"><col style="width:32%"><col style="width:19%"><col style="width:19%"></colgroup><thead><tr><th>Part</th><th>Its role</th><th>What goes in it</th><th>What never goes in it</th><th>Rests on</th></tr></thead><tbody>
{"".join(role_rows)}
</tbody></table></div>
<h2 style="margin-top:22px">What the roles change</h2>
{decision_notes}
{compare_band}
</section>
<section class="band" style="padding-top:0;padding-inline:max(2vw,12px)">
<h2>The window</h2>
<div class="scroll">{window}</div>
<h2 style="margin-top:22px">When the Activity panel is open</h2>
<p class="mute">In Claude's picture it is open while the side pane is closed. It sits under the top row, which runs on above it to the window controls; the side pane toggle keeps its place.</p>
<div class="scroll">{activity}</div>
<h2 style="margin-top:22px">The Settings window, and the pop-ups</h2>
<div class="scroll">{settings}{overlays}</div>
</section>
<section class="band">
<h2>Changes from the approved mock-up</h2>
<p class="note"><b>Approved on 2026-12-07.</b> The mock-up drew a separate window frame above the window: the mark, the window's title and the window controls. Here it joins the title bar, as in Claude: the window controls sit at the right end of A (A3), and the window's title stays where Windows shows it, in the taskbar and Alt+Tab.</p>
<p class="note"><b>Approved on 2026-12-07.</b> The mock-up drew a status bar across the whole window. Claude has none: its sidebar ends with the account button, its side pane runs to the window's bottom, and only the main area has a line, under its message box (the model, the effort, the permission mode and a ring). So E is that line, along the bottom of the main area only, with the same message and indicators. Your words: <span lang="ar" dir="rtl">«نعم، سطر كما في Claude»</span>.</p>
<h2 style="margin-top:22px">Two sets of Claude pictures</h2>
<p class="note">Your pictures 1 to 14 and 17 to 21 show two versions of Claude's window. In the earlier one, the top row held Terminal, Changes, Browser, Files and More beside Share; an artifact opened in a pane of its own, with a Close button; and Share had a label. In the newer one, those tools open as tabs from + in the side pane (G5), the side pane toggle closes the pane, and Share is an icon alone. This page follows the newer version. The earlier More menu also held Plan and Keep awake for this session, which no newer picture shows.</p>
</section>
<section class="band">
<h2>The parts</h2>
<div class="scroll"><table class="stack"><thead><tr><th>Code</th><th>Part</th><th>الجزء</th><th>What it holds</th></tr></thead><tbody>
{"".join(part_rows)}
</tbody></table></div>
<p class="mute" style="margin-top:14px">States, as in the mock-up: the sidebar is expanded, icons only, or hidden; the side pane and the Activity panel are each shown or closed. In a narrow window the sidebar opens as a drawer over the page and the side pane covers the page, with the page dimmed behind. Settings and the confirm dialog open over the window, which dims behind them.</p>
</section>
<section class="band">
<h2>Every button: {n_fix} fixed, {len(BUTTONS) - n_fix} per product; {n_on} active, {n_off} inactive</h2>
<p class="mute">Glyphs from Lucide 0.436.0 at <a href="https://github.com/lucide-icons/lucide/tree/{LSHA}/icons">lucide-icons/lucide@{LSHA[:7]}</a>; the window controls are Windows' own. "You said" marks a scope you set yourself: the account button, and Settings, Language, Help and Usage in its menu. You accepted every other scope as recommended on 2026-12-12, with the list of buttons.</p>
<div class="scroll"><table class="stack"><thead><tr><th>Piece</th><th>Button</th><th>Glyph</th><th>Scope</th><th>Now</th><th>Note</th></tr></thead><tbody>
{"".join(btn_rows)}
</tbody></table></div>
<p class="mute" style="margin-top:14px">Not drawn yet, because no picture shows them: what the submenus of G7 and of Help in G4 hold, the title menu of a Claude session, how Claude's confirm dialog (G2) looks (its two buttons are in the list), and Settings' other pages. Each joins, inactive, when a picture shows it.</p>
</section>
<script>
{{
const all = [...document.querySelectorAll('[data-p]')];
function light(code, on) {{ for (const el of all) if (el.dataset.p === code) el.classList.toggle('on', on); }}
for (const el of all) {{
  el.addEventListener('mouseenter', () => light(el.dataset.p, true));
  el.addEventListener('mouseleave', () => light(el.dataset.p, false));
}}
}}
</script>
</body>
</html>
"""
out.parent.mkdir(parents=True, exist_ok=True)
out.write_text(page, encoding="utf-8", newline="\n")
print(f"wrote {out}: {n_grp} parts, {n_sub} pieces, {len(BUTTONS)} buttons ({n_on} active, {n_off} inactive), {len(GLYPHS)} glyphs, {len(page)} chars")

if md_out:
    def cell(text):
        return text.replace("|", r"\|").replace("{cd}", "⌄").replace("{cr}", "›")
    lines = ["| Piece | Button | Lucide glyph | Scope | Now | Note |", "|---|---|---|---|---|---|"]
    for piece, label, glyphs, scope, state, owner, note in BUTTONS:
        g = ", ".join(f"`{n}`" for n in glyphs.split()) or "none"
        sc = ("Fixed" if scope == FIX else "Per product") + (" (owner)" if owner else "")
        st = "Active" if state == ON else "Inactive"
        lines.append(f"| {piece} | {cell(label)} | {g} | {sc} | {st} | {cell(note)} |")
    md_out.write_text("\n".join(lines) + "\n", encoding="utf-8", newline="\n")
    print(f"wrote {md_out}: {len(BUTTONS)} rows")
