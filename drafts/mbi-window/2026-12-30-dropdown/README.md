# A dropdown for a button or a field

The [list measurements](list.md) set the shape and placement of the popup. The button
and the optional chevron on a field both open this list with the same check colour.

The control comes from the window at the following pin. The original list, button and field
entry points are preserved.

- Xadd-in@28b493c9b3f0af7b285334b0ce11130d2c526c23:platform/mbi.window.web/app/src/controls/dropdown.js:31
- Xadd-in@28b493c9b3f0af7b285334b0ce11130d2c526c23:platform/mbi.window.web/app/src/controls/dropdown.js:176
- Xadd-in@28b493c9b3f0af7b285334b0ce11130d2c526c23:platform/mbi.window.web/app/src/controls/dropdown.css:1
- Xadd-in@28b493c9b3f0af7b285334b0ce11130d2c526c23:platform/mbi.window.web/app/src/controls/held.js:1

## Using the component

Take the six files under `web/dropdown/` together. Load `list.css` and `dropdown.css` after the
page's button and input styles. The page supplies the pack's CSS variables, its shadow colour
through `--list-shadow` and its own translated words. The markup and calls are in
[`dropdown.html`](../../../tests/web/js/dropdown.html).

`putDropDownOn` opens at the end of the button and accommodates wider values and narrower
screens. `putListOnBox` keeps the list against the start of the field or table cell. Both
reveal the chosen row on opening. Its check inherits the text colour. The row under the pointer
has a lighter treatment and only keyboard navigation draws a focus ring. Filtering preserves
the list's width and the side on which it opened.
