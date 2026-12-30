# The list behind the dropdown

The two crops supplied by the owner on 2026-12-30 show a 224 by 152 px popup with five 28 px
rows and a narrower Look list. The first popup shares its button's trailing edge and leaves a
6 px gap. Each row sits 6 px inside the popup, including the border. The 14 px outer corner
follows the 8 px row corner and that inset. The check spans about 14 px. The owner asked to
preserve its existing colour, so its two strokes inherit the row's text colour.

The source of the list, its row metrics, motion and the viewport margin is the window at
these pinned lines. The page supplies its shadow and the pack's roles.

- Xadd-in@28b493c9b3f0af7b285334b0ce11130d2c526c23:platform/mbi.window.web/app/src/controls/list.js:16
- Xadd-in@28b493c9b3f0af7b285334b0ce11130d2c526c23:platform/mbi.window.web/app/src/controls/list.css:1
- Xadd-in@28b493c9b3f0af7b285334b0ce11130d2c526c23:platform/mbi.window.web/app/src/controls/place.js:1

The button list uses this width as a minimum within the viewport. Editors keep the start
edge and width of their field or table cell. Choosing by pointer reveals the value, while
moving by keyboard also draws a focus ring. The selected row keeps the check in both cases.
