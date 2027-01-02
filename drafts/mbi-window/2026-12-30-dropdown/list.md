# The list behind the dropdown

The two crops supplied by the owner on 2026-12-30 show a 224 by 152 px popup with five 28 px
rows and a narrower Look list. The first popup shares its button's trailing edge and leaves a
6 px gap. Each row sits 6 px inside the popup, including the border. The 14 px outer corner
follows the 8 px row corner and that inset. The check spans about 14 px. The owner asked to
preserve its existing colour, so its two strokes inherit the row's text colour.

The page loads `web/controls/list.css` and `web/controls/list.js` together. The script imports
`web/controls/place.js` from the same folder. The window supplies the row sizes and viewport
margin. Its single shadow at line 20 of the sheet below has an 8 px drop and a 24 px blur.
The page supplies its colour as `--list-shadow` because no pack has a shadow role.

- Xadd-in@28b493c9b3f0af7b285334b0ce11130d2c526c23:platform/mbi.window.web/app/src/controls/list.js:16
- Xadd-in@28b493c9b3f0af7b285334b0ce11130d2c526c23:platform/mbi.window.web/app/src/controls/list.css:1
- Xadd-in@28b493c9b3f0af7b285334b0ce11130d2c526c23:platform/mbi.window.web/app/src/controls/place.js:1

Supabase's overlay opens in 300 ms with `cubic-bezier(0.16, 1, 0.3, 1)`. The window's
sheet uses that time and curve for the list in Supabase's packs, as does `web/looks/list.css`.

- supabase/supabase@86c813ec03e340ffbe4aeb97cd0c5bee7a0ead94:packages/config/css/animations.css:21
- Xadd-in@28b493c9b3f0af7b285334b0ce11130d2c526c23:platform/mbi.window.web/app/src/looks/list.css:7

For Clay and mbi, `web/controls/list.css` uses the 400 ms opening time and
`cubic-bezier(0, 0, 0, 1)` curve of Fluent's menu. All packs use the menu's 10 px slide.

- microsoft/fluentui@d0836b9c2607ef5ba8da3b776af48780aa419478:packages/react-components/react-menu/library/src/components/Menu/MenuSurfaceMotion.ts:9-10,21
- microsoft/fluentui@d0836b9c2607ef5ba8da3b776af48780aa419478:packages/tokens/src/global/durations.ts:10
- microsoft/fluentui@d0836b9c2607ef5ba8da3b776af48780aa419478:packages/tokens/src/global/curves.ts:8

`web/looks/button.css` gives the rows their corners. `web/looks/list.css` follows the
window's sheet for the contrast theme's ring and hidden colour patch. Only the current
row takes the system highlight. The check still marks the chosen row when the pointer moves away.

The button list uses this width as a minimum within the viewport. Editors keep the start
edge and width of their field or table cell. Choosing by pointer reveals the value, while
moving by keyboard also draws a focus ring. The selected row keeps the check in both cases.

## The owner's choice

`today-and-new/` is the page that showed the owner the window's list beside this one, in five looks, with what
builds it. It is in Arabic. `index.html` is the page and `page.png` its picture. On 2027-01-02 the owner
chose from it: «الجديدة زي ما هي (موصى به)».
